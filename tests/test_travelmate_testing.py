"""Regression tests for TravelMate retrieval and API edge cases."""
from fastapi.testclient import TestClient

from api.main import app, retriever
from src.chatbot import answer_question

client = TestClient(app)


def test_known_destination_question_returns_grounded_dataset_answer(monkeypatch):
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    monkeypatch.setattr("api.main.insert_chat_log", lambda payload: True)
    response = client.post(
        "/api/chat",
        json={"message": "What activities are popular in Langkawi?"},
    )
    assert response.status_code == 200
    payload = response.json()
    assert payload["answer"]
    assert payload["mode"] == "dataset"
    assert payload["sources"]
    assert payload["database_saved"] is True
    assert "Langkawi" in payload["answer"] or "beaches" in payload["answer"]


def test_empty_message_is_rejected():
    response = client.post("/api/chat", json={"message": "   "})
    assert response.status_code == 422


def test_missing_message_is_rejected():
    response = client.post("/api/chat", json={})
    assert response.status_code == 422


def test_oversized_message_is_rejected():
    response = client.post("/api/chat", json={"message": "a" * 2001})
    assert response.status_code == 422


def test_invalid_feedback_rating_is_rejected():
    response = client.post(
        "/api/feedback",
        json={"session_id": "test-session", "rating": 6},
    )
    assert response.status_code == 422


def test_session_id_is_reused_across_requests(monkeypatch):
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    monkeypatch.setattr("api.main.insert_chat_log", lambda payload: True)
    session_id = "travelmate-multiturn-test"
    first = client.post(
        "/api/chat",
        json={"message": "What is famous in Melaka?", "session_id": session_id},
    )
    second = client.post(
        "/api/chat",
        json={
            "message": "What about food there?",
            "session_id": session_id,
            "history": [
                {"role": "user", "content": "What is famous in Melaka?"},
                {"role": "assistant", "content": first.json()["answer"]},
            ],
        },
    )
    assert first.status_code == 200
    assert second.status_code == 200
    assert first.json()["session_id"] == session_id
    assert second.json()["session_id"] == session_id
    # Session continuity is checked; history-aware generation remains a known limitation.


def test_unusual_language_inputs_do_not_crash_retrieval():
    samples = [
        "whats fun in Langkawi??",
        "langkawi best activites pls",
        "weh nak jalan mana kat penang",
        "I am frustrated, my trip plan is a mess",
        "😤 where can I go in Kuala Lumpur!!!",
    ]
    for message in samples:
        matches = retriever.search(message, top_k=3)
        assert isinstance(matches, list)
        assert len(matches) <= 3


def test_irrelevant_question_uses_safe_dataset_fallback():
    answer, matches = answer_question(
        "Explain quantum entanglement in particle physics",
        retriever=retriever,
        use_llm=False,
    )
    assert answer
    assert "couldn't find" in answer.lower()
    assert isinstance(matches, list)


def test_blank_retrieval_query_returns_no_matches():
    assert retriever.search("   ") == []


def test_health_endpoint_reports_dataset_status(monkeypatch):
    monkeypatch.setattr("api.main.check_database", lambda: False)
    response = client.get("/health")
    assert response.status_code == 200
    payload = response.json()
    assert payload["status"] == "ok"
    assert payload["dataset_pairs"] >= 30
    assert payload["database"] == "unavailable"
