# System Architecture

## 1. Overview
The deployed system uses a React + Vite frontend, a FastAPI service, a custom CSV knowledge base, TF-IDF retrieval, Google Gemini generation and Neon PostgreSQL for chat and feedback persistence.

## 2. Architecture diagram

```mermaid
flowchart TD
    U[Traveller] --> UI[React + Vite on Vercel]
    UI -->|POST /api/chat| API[FastAPI on Render]
    API --> RET[TravelRetriever]
    RET -->|TF-IDF + cosine similarity| CSV[(data/travel_dataset.csv)]
    CSV --> RET
    RET --> CTX[Top retrieved Q&A context]
    CTX --> GEN[Gemini model API]
    GEN --> RESP[Generated answer]
    API -->|INSERT chat logs| DB[(Neon PostgreSQL)]
    UI -->|POST /api/feedback| API
    API -->|INSERT feedback| DB
    RESP --> UI
```

## 3. Components

| Component | File / service | Responsibility |
|---|---|---|
| Web interface | `web/src/App.jsx`, `web/src/style.css` | Destination cards, chat, suggested prompts, feedback |
| API | `api/main.py` | Health, chat and feedback endpoints; validation and CORS |
| Persistence | `api/database.py` | Neon connection, health check and parameterized inserts |
| Chat orchestration | `src/chatbot.py` | Retrieval and dataset-only or Gemini response |
| Retrieval | `src/retrieval.py` | CSV loading, TF-IDF, cosine similarity and lexical coverage |
| Generative model | `src/model.py` | Google Gemini API integration |
| Knowledge base | `data/travel_dataset.csv` | 49 Q&A pairs |
| Database | Neon PostgreSQL | Chat logs and feedback |

## 4. Chat request sequence
1. The user submits a question in the React frontend.
2. Frontend sends JSON to `POST /api/chat`.
3. FastAPI validates the request and assigns/uses a session identifier.
4. `TravelRetriever` ranks up to three Q&A records using TF-IDF and cosine similarity.
5. If Gemini is enabled, retrieved records are included as reference context.
6. Gemini generates a response; if generation fails, the dataset-only fallback is used.
7. The API attempts to save the exchange to Neon. A database outage does not block the chatbot response.
8. The API returns the answer, retrieval metadata and a `database_saved` indicator.

## 5. Retrieval method
- Input corpus: the Question column in the CSV.
- Text representation: TF-IDF with unigram and bigram features.
- Similarity: cosine similarity.
- Output: up to three records with question, answer and score.
- Dataset-only mode uses lexical coverage to avoid unrelated answers.

**Important:** This is lexical retrieval, not semantic embedding search. Malay-English code-switching, typos and paraphrases may not retrieve a good record.

## 6. Generative AI
Gemini receives the user question and retrieved Q&A references. The prompt instructs the model not to invent live prices, schedules, availability, opening hours or real-time facts. Configure the model through `GEMINI_MODEL`; availability depends on Google's model catalogue, account access and quota.

## 7. Data persistence
Neon stores:
- `public.chat_logs`: session ID, user message, assistant response, retrieval score, model, mode and timestamp.
- `public.chat_feedback`: session ID, 1–5 rating, optional comment and timestamp.

The Render backend reads `DATABASE_URL`. Keep the connection string server-side; never place it in frontend `VITE_*` variables or commit it to GitHub. Logging is best-effort: the API still returns the chatbot answer if Neon is temporarily unavailable, and reports `database_saved: false`.

## 8. Deployment
- Frontend: Vercel, project root `web/`.
- Backend: Render, repository root.
- Database: Neon PostgreSQL.
- Source control and automated checks: GitHub and GitHub Actions.

See [deployment.md](deployment.md).
