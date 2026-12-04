# TravelMate API Usage Guide

This guide documents the HTTP endpoints implemented in `api/main.py`.

## Base URL

For the deployed service:

```text
https://travelmate-ai-chatbot-819q.onrender.com
```

For local development, use `http://localhost:8000`.

You can also open the interactive FastAPI documentation at `/docs`.

## 1. Health check

**Request**

```http
GET /health
```

**Example**

```bash
curl https://travelmate-ai-chatbot-819q.onrender.com/health
```

**Response fields**

| Field | Meaning |
|---|---|
| `status` | API status |
| `dataset_pairs` | Number of loaded dataset records |
| `gemini_enabled` | Whether `GEMINI_API_KEY` is configured |
| `database` | `connected` or `unavailable` |

A database status of `unavailable` does not by itself mean the chat endpoint is unavailable. Chat answers can still be returned when a database save fails.

## 2. Send a chat message

**Request**

```http
POST /api/chat
Content-Type: application/json
```

**Example**

```bash
curl -X POST https://travelmate-ai-chatbot-819q.onrender.com/api/chat \
  -H "Content-Type: application/json" \
  -d '{
    "message": "What activities are popular in Langkawi?",
    "session_id": "demo-session-001",
    "history": []
  }'
```

The request fields are:

| Field | Required | Description |
|---|---|---|
| `message` | Yes | Question text, 1–2,000 characters |
| `session_id` | No | Reuse an ID to associate requests with one chat session. If omitted, the API creates one. |
| `history` | No | Optional list of prior message objects; maximum 12 entries |

**Response fields**

| Field | Meaning |
|---|---|
| `session_id` | Session identifier used for the request |
| `answer` | TravelMate's answer |
| `mode` | `gemini` or `dataset` |
| `retrieval_score` | Score of the top retrieved dataset match |
| `latency_ms` | Time spent generating the answer, in milliseconds |
| `sources` | Retrieved dataset questions and their scores |
| `ai_error` | Gemini failure detail when fallback is used; otherwise `null` |
| `database_saved` | Whether the chat exchange was saved to Neon |

The answer, session ID, scores and latency vary by request. A failed database save does not prevent the API from returning the answer.

**Current limitation:** the API accepts the `history` field, but the current backend does not use it to ground follow-up answers. Reusing a `session_id` associates records with the same session; it does not provide conversational memory.

## 3. Submit feedback

**Request**

```http
POST /api/feedback
Content-Type: application/json
```

**Example**

```bash
curl -X POST https://travelmate-ai-chatbot-819q.onrender.com/api/feedback \
  -H "Content-Type: application/json" \
  -d '{
    "session_id": "demo-session-001",
    "rating": 5,
    "comment": "The answer was helpful."
  }'
```

| Field | Required | Description |
|---|---|---|
| `session_id` | Yes | Session identifier, 1–100 characters |
| `rating` | Yes | Integer from 1 to 5 |
| `comment` | No | Optional comment, up to 1,000 characters |

The response contains:

- `accepted`: whether the feedback was saved.
- `message`: confirmation or failure message.

## Validation and troubleshooting

- Invalid or missing required fields are rejected by FastAPI request validation, normally with HTTP 422.
- If Gemini is not configured, the API uses dataset mode.
- If Gemini generation fails, the backend logs the failure and attempts a dataset-mode fallback.
- If Neon is unavailable, chat and feedback saves may fail; check the `database_saved` or `accepted` response fields.
- For the complete endpoint schema, open `https://travelmate-ai-chatbot-819q.onrender.com/docs`.

Never include API keys or the Neon `DATABASE_URL` in requests, screenshots or public documentation.
