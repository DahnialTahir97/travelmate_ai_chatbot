from fastapi.testclient import TestClient
from api.main import app

client = TestClient(app)


def test_health_reports_dataset_and_database(monkeypatch):
    monkeypatch.setattr("api.main.check_database", lambda: True)
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"
    assert response.json()["dataset_pairs"] >= 30
    assert response.json()["database"] == "connected"


def test_empty_message_is_rejected():
    response = client.post("/api/chat", json={"message": "   "})
    assert response.status_code == 422


def test_chat_returns_expected_contract(monkeypatch):
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    monkeypatch.setattr(
        "api.main.answer_question",
        lambda q, retriever, use_llm: (
            "A grounded answer.",
            [{"question": "Q", "answer": "A", "score": 0.8}],
        ),
    )
    monkeypatch.setattr("api.main.insert_chat_log", lambda payload: True)
    response = client.post("/api/chat", json={"message": "Tell me about Penang"})
    assert response.status_code == 200
    body = response.json()
    assert body["answer"] == "A grounded answer."
    assert body["mode"] == "dataset"
    assert body["retrieval_score"] == 0.8
    assert body["session_id"]
    assert body["database_saved"] is True


def test_feedback_is_saved(monkeypatch):
    monkeypatch.setattr("api.main.insert_feedback", lambda payload: True)
    response = client.post(
        "/api/feedback",
        json={"session_id": "abc", "rating": 5, "comment": "Helpful"},
    )
    assert response.status_code == 200
    assert response.json()["accepted"] is True


def test_feedback_validation():
    response = client.post("/api/feedback", json={"session_id": "abc", "rating": 6})
    assert response.status_code == 422
