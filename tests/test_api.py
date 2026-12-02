from fastapi.testclient import TestClient
from api.main import app

client = TestClient(app)

def test_health_reports_dataset():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"
    assert response.json()["dataset_pairs"] >= 30

def test_empty_message_is_rejected():
    response = client.post("/api/chat", json={"message": "   "})
    assert response.status_code == 422

def test_chat_returns_expected_contract(monkeypatch):
    monkeypatch.setattr("api.main.answer_question", lambda q, retriever, use_llm: ("A grounded answer.", [{"question":"Q","answer":"A","score":0.8}]))
    monkeypatch.setattr("api.main.supabase_insert", lambda table, payload: True)
    response = client.post("/api/chat", json={"message":"Tell me about Penang"})
    assert response.status_code == 200
    body = response.json()
    assert body["answer"] == "A grounded answer."
    assert body["mode"] == "dataset"
    assert body["retrieval_score"] == 0.8
    assert body["session_id"]

def test_feedback_validation():
    response = client.post("/api/feedback", json={"session_id":"abc","rating":6})
    assert response.status_code == 422
