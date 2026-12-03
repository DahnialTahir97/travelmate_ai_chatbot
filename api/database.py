"""Neon PostgreSQL persistence for TravelMate chat and feedback."""
import logging
import os
import psycopg

logger = logging.getLogger("travelmate.database")


def _connect():
    """Open a short-lived connection using a server-side DATABASE_URL."""
    database_url = os.getenv("DATABASE_URL")
    if not database_url:
        raise RuntimeError("DATABASE_URL is not configured")
    return psycopg.connect(database_url, connect_timeout=5)


def check_database() -> bool:
    """Return whether Neon is configured and accepts a simple query."""
    if not os.getenv("DATABASE_URL"):
        return False
    try:
        with _connect() as connection:
            connection.execute("SELECT 1")
        return True
    except Exception:
        logger.exception("Neon database health check failed")
        return False


def insert_chat_log(payload: dict) -> bool:
    """Insert a chat exchange without blocking the chatbot if Neon is unavailable."""
    try:
        with _connect() as connection:
            connection.execute(
                """INSERT INTO public.chat_logs
                   (session_id, user_message, assistant_message,
                    retrieval_score, model_name, mode)
                   VALUES (%s, %s, %s, %s, %s, %s)""",
                (
                    payload["session_id"], payload["user_message"],
                    payload["assistant_message"], payload.get("retrieval_score"),
                    payload.get("model_name"), payload.get("mode"),
                ),
            )
        return True
    except Exception:
        logger.exception("Could not save chat log to Neon")
        return False


def insert_feedback(payload: dict) -> bool:
    """Insert user feedback into Neon."""
    try:
        with _connect() as connection:
            connection.execute(
                """INSERT INTO public.chat_feedback
                   (session_id, rating, comment)
                   VALUES (%s, %s, %s)""",
                (payload["session_id"], payload["rating"], payload.get("comment")),
            )
        return True
    except Exception:
        logger.exception("Could not save feedback to Neon")
        return False
