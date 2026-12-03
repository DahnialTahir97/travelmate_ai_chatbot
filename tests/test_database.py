"""Unit tests for TravelMate's Neon PostgreSQL persistence helpers.

These tests mock psycopg connections, so they do not require a live Neon
database or use production credentials.
"""
import pytest

from api import database


class FakeConnection:
    """Small context-manager fake that records SQL execution."""

    def __init__(self):
        self.executed = []
        self.closed = False

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.closed = True
        return False

    def execute(self, query, params=None):
        self.executed.append((query, params))


@pytest.fixture
def neon_connection(monkeypatch):
    """Provide a fake connection and capture psycopg connection arguments."""
    connection = FakeConnection()
    connect_calls = []

    def fake_connect(database_url, connect_timeout):
        connect_calls.append(
            {"database_url": database_url, "connect_timeout": connect_timeout}
        )
        return connection

    monkeypatch.setenv(
        "DATABASE_URL",
        "postgresql://test-user:test-password@localhost/testdb",
    )
    monkeypatch.setattr(database.psycopg, "connect", fake_connect)

    return connection, connect_calls


def test_check_database_returns_false_without_database_url(monkeypatch):
    monkeypatch.delenv("DATABASE_URL", raising=False)

    def unexpected_connect(*args, **kwargs):
        pytest.fail("A database connection should not be attempted without DATABASE_URL")

    monkeypatch.setattr(database.psycopg, "connect", unexpected_connect)

    assert database.check_database() is False


def test_check_database_executes_health_query(neon_connection):
    connection, connect_calls = neon_connection

    assert database.check_database() is True

    assert len(connect_calls) == 1
    assert connect_calls[0]["database_url"].startswith("postgresql://test-user:")
    assert connect_calls[0]["connect_timeout"] == 5
    assert connection.executed == [("SELECT 1", None)]
    assert connection.closed is True


def test_check_database_returns_false_when_connection_fails(monkeypatch):
    monkeypatch.setenv("DATABASE_URL", "postgresql://invalid/does-not-exist")

    def failed_connect(*args, **kwargs):
        raise OSError("database is unavailable")

    monkeypatch.setattr(database.psycopg, "connect", failed_connect)

    assert database.check_database() is False


def test_insert_chat_log_writes_expected_values(neon_connection):
    connection, _ = neon_connection
    payload = {
        "session_id": "session-123",
        "user_message": "How do I get around Kuala Lumpur?",
        "assistant_message": "You can use rail, buses and taxis.",
        "retrieval_score": 0.875,
        "model_name": "gemini-2.5-flash",
        "mode": "gemini",
    }

    assert database.insert_chat_log(payload) is True

    assert len(connection.executed) == 1
    query, params = connection.executed[0]
    assert "INSERT INTO public.chat_logs" in " ".join(query.split())
    assert params == (
        "session-123",
        "How do I get around Kuala Lumpur?",
        "You can use rail, buses and taxis.",
        0.875,
        "gemini-2.5-flash",
        "gemini",
    )
    assert connection.closed is True


def test_insert_chat_log_returns_false_when_database_fails(monkeypatch):
    monkeypatch.setenv("DATABASE_URL", "postgresql://invalid/does-not-exist")

    def failed_connect(*args, **kwargs):
        raise OSError("database is unavailable")

    monkeypatch.setattr(database.psycopg, "connect", failed_connect)

    assert database.insert_chat_log(
        {
            "session_id": "session-123",
            "user_message": "Question",
            "assistant_message": "Answer",
            "retrieval_score": 0.5,
            "model_name": None,
            "mode": "dataset",
        }
    ) is False


def test_insert_feedback_writes_expected_values(neon_connection):
    connection, _ = neon_connection
    payload = {
        "session_id": "session-456",
        "rating": 5,
        "comment": "Very useful travel suggestions.",
    }

    assert database.insert_feedback(payload) is True

    assert len(connection.executed) == 1
    query, params = connection.executed[0]
    assert "INSERT INTO public.chat_feedback" in " ".join(query.split())
    assert params == (
        "session-456",
        5,
        "Very useful travel suggestions.",
    )
    assert connection.closed is True


def test_insert_feedback_returns_false_when_database_fails(monkeypatch):
    monkeypatch.setenv("DATABASE_URL", "postgresql://invalid/does-not-exist")

    def failed_connect(*args, **kwargs):
        raise OSError("database is unavailable")

    monkeypatch.setattr(database.psycopg, "connect", failed_connect)

    assert database.insert_feedback(
        {
            "session_id": "session-456",
            "rating": 4,
            "comment": "Good experience.",
        }
    ) is False
