"""TravelMate REST API: TF-IDF retrieval, optional Gemini generation and Supabase logging."""
import os, time, uuid, json, logging, urllib.request, urllib.error
from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from src.chatbot import answer_question
from src.retrieval import TravelRetriever

logger = logging.getLogger("travelmate.api")

ROOT = Path(__file__).resolve().parents[1]
app = FastAPI(title="TravelMate API", version="1.0.0", description="Malaysia travel and tourism assistant")
origins = ["*"]  # Public demo API; allow the deployed Vercel frontend and local testing.
app.add_middleware(CORSMiddleware, allow_origins=origins, allow_credentials=False, allow_methods=["*"], allow_headers=["*"])
retriever = TravelRetriever(ROOT / "data" / "travel_dataset.csv")

class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=2000)
    session_id: str | None = None
    history: list[dict] = Field(default_factory=list, max_length=12)

class FeedbackRequest(BaseModel):
    session_id: str = Field(min_length=1, max_length=100)
    rating: int = Field(ge=1, le=5)
    comment: str | None = Field(default=None, max_length=1000)

def supabase_insert(table: str, payload: dict):
    url, key = os.getenv("SUPABASE_URL"), os.getenv("SUPABASE_PUBLISHABLE_KEY")
    if not url or not key:
        return False
    data = json.dumps(payload).encode()
    req = urllib.request.Request(f"{url}/rest/v1/{table}", data=data, method="POST",
        headers={"apikey": key, "Authorization": f"Bearer {key}", "Content-Type":"application/json", "Prefer":"return=minimal"})
    try:
        with urllib.request.urlopen(req, timeout=5) as response:
            return response.status in (200, 201, 204)
    except Exception:
        return False

@app.get("/")
def root():
    return {"name":"TravelMate API","version":"1.0.0","docs":"/docs"}

@app.get("/health")
def health():
    return {"status":"ok","dataset_pairs":len(retriever.data),"gemini_enabled":bool(os.getenv("GEMINI_API_KEY"))}

@app.post("/api/chat")
def chat(body: ChatRequest):
    question = body.message.strip()
    if not question:
        raise HTTPException(422, "Message cannot be empty.")
    sid = body.session_id or str(uuid.uuid4())
    started = time.perf_counter()
    use_llm = bool(os.getenv("GEMINI_API_KEY"))
    ai_error = None
    try:
        response, matches = answer_question(question, retriever, use_llm=use_llm)
    except Exception as exc:
        # Log the real Gemini failure instead of silently hiding it.
        logger.exception("Gemini generation failed; falling back to dataset mode")
        ai_error = f"{type(exc).__name__}: {str(exc)[:300]}"
        response, matches = answer_question(question, retriever, use_llm=False)
        use_llm = False
    latency = int((time.perf_counter() - started) * 1000)
    best_score = matches[0]["score"] if matches else 0.0
    supabase_insert("chat_logs", {"session_id":sid,"user_message":question,"assistant_message":response,
        "retrieval_score":best_score,"model_name":os.getenv("GEMINI_MODEL","gemini-2.5-flash") if use_llm else None,
        "mode":"gemini" if use_llm else "dataset"})
    return {"session_id":sid,"answer":response,"mode":"gemini" if use_llm else "dataset",
        "retrieval_score":round(best_score,4),"latency_ms":latency,
        "sources":[{"question":m["question"],"score":round(m["score"],4)} for m in matches],
        "ai_error": ai_error}

@app.post("/api/feedback")
def feedback(body: FeedbackRequest):
    ok = supabase_insert("chat_feedback", body.model_dump())
    return {"accepted":ok,"message":"Thank you for your feedback." if ok else "Feedback endpoint is not configured."}
