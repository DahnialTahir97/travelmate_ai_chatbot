"""TravelMate REST API with TF-IDF retrieval, optional Gemini and Neon logging."""
import logging
import os
import time
import uuid
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from api.database import check_database, insert_chat_log, insert_feedback
from src.chatbot import answer_question
from src.retrieval import TravelRetriever

logger = logging.getLogger("travelmate.api")
ROOT = Path(__file__).resolve().parents[1]
app = FastAPI(title="TravelMate API", version="1.1.0",
              description="Malaysia travel and tourism assistant")

origins = [item.strip() for item in os.getenv("CORS_ORIGINS", "*").split(",") if item.strip()]
app.add_middleware(
    CORSMiddleware, allow_origins=origins or ["*"], allow_credentials=False,
    allow_methods=["*"], allow_headers=["*"]
)
retriever = TravelRetriever(ROOT / "data" / "travel_dataset.csv")


class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=2000)
    session_id: str | None = None
    history: list[dict] = Field(default_factory=list, max_length=12)


class FeedbackRequest(BaseModel):
    session_id: str = Field(min_length=1, max_length=100)
    rating: int = Field(ge=1, le=5)
    comment: str | None = Field(default=None, max_length=1000)


@app.get("/")
def root():
    return {"name": "TravelMate API", "version": "1.1.0", "docs": "/docs"}


@app.get("/health")
def health():
    database_connected = check_database()
    return {
        "status": "ok",
        "dataset_pairs": len(retriever.data),
        "gemini_enabled": bool(os.getenv("GEMINI_API_KEY")),
        "database": "connected" if database_connected else "unavailable",
    }


@app.post("/api/chat")
def chat(body: ChatRequest):
    question = body.message.strip()
    if not question:
        raise HTTPException(422, "Message cannot be empty.")

    session_id = body.session_id or str(uuid.uuid4())
    started = time.perf_counter()
    use_llm = bool(os.getenv("GEMINI_API_KEY"))
    ai_error = None
    try:
        response, matches = answer_question(question, retriever, use_llm=use_llm)
    except Exception as exc:
        logger.exception("Gemini generation failed; falling back to dataset mode")
        ai_error = f"{type(exc).__name__}: {str(exc)[:300]}"
        response, matches = answer_question(question, retriever, use_llm=False)
        use_llm = False

    latency = int((time.perf_counter() - started) * 1000)
    best_score = matches[0]["score"] if matches else 0.0
    database_saved = insert_chat_log({
        "session_id": session_id,
        "user_message": question,
        "assistant_message": response,
        "retrieval_score": best_score,
        "model_name": os.getenv("GEMINI_MODEL", "gemini-2.5-flash") if use_llm else None,
        "mode": "gemini" if use_llm else "dataset",
    })
    return {
        "session_id": session_id,
        "answer": response,
        "mode": "gemini" if use_llm else "dataset",
        "retrieval_score": round(best_score, 4),
        "latency_ms": latency,
        "sources": [{"question": item["question"], "score": round(item["score"], 4)}
                    for item in matches],
        "ai_error": ai_error,
        "database_saved": database_saved,
    }


@app.post("/api/feedback")
def feedback(body: FeedbackRequest):
    accepted = insert_feedback(body.model_dump())
    return {
        "accepted": accepted,
        "message": "Thank you for your feedback." if accepted
                   else "Feedback could not be saved. Please try again later.",
    }
