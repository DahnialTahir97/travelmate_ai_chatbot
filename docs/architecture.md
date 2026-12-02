# System Architecture

## 1. Overview
The deployed system uses a React + Vite frontend, a FastAPI service, a custom CSV knowledge base, TF-IDF retrieval, Google Gemini generation and optional Supabase logging.

## 2. Architecture diagram

```mermaid
flowchart TD
    U[Traveller] --> UI[React + Vite on Vercel]
    UI -->|POST /api/chat| API[FastAPI on Render]
    API --> RET[TravelRetriever]
    RET -->|TF-IDF vectorisation + cosine similarity| CSV[(data/travel_dataset.csv)]
    CSV --> RET
    RET --> CTX[Top retrieved Q&A context]
    CTX --> GEN[Gemini model API]
    GEN --> RESP[Generated answer]
    API -->|best-effort insert| DB[(Supabase PostgreSQL)]
    RESP --> UI
    UI -->|POST /api/feedback| API
    API --> DB
```

## 3. Components

| Component | File / service | Responsibility |
|---|---|---|
| Web interface | `web/src/App.jsx`, `web/src/style.css` | Destination cards, chat, suggested prompts, feedback |
| API | `api/main.py` | Health, chat and feedback endpoints; validation and CORS |
| Chat orchestration | `src/chatbot.py` | Runs retrieval and chooses generation or dataset-only response |
| Retrieval | `src/retrieval.py` | Loads Q&A CSV, TF-IDF vectorisation, cosine similarity and lexical coverage |
| Generative model | `src/model.py` | Sends user question and retrieved context to configured Gemini model |
| Knowledge base | `data/travel_dataset.csv` | 49 Q&A pairs |
| Persistence | Supabase | Best-effort chat and feedback logging |

## 4. Chat request sequence
1. User submits a question in the React frontend.
2. Frontend sends a JSON request to `POST /api/chat`.
3. FastAPI validates the request and assigns/uses a session identifier.
4. `TravelRetriever` ranks up to three Q&A records using TF-IDF and cosine similarity.
5. If Gemini is enabled, retrieved records are included as reference context in the prompt.
6. Gemini generates a natural-language response. If generation fails, the current application may use its dataset-only fallback path.
7. API returns the answer, mode, latency and retrieval metadata.
8. The frontend renders the answer. Chat/feedback logging is best-effort and should not block the response.

## 5. Retrieval method
- Input corpus: the Question column in the CSV.
- Text representation: TF-IDF with unigram and bigram features.
- Similarity: cosine similarity between query vector and dataset question vectors.
- Output: up to three records with question, answer and similarity score.
- The lexical coverage check is used by the dataset-only path to avoid returning unrelated answers.

**Important:** This is lexical retrieval, not semantic embedding search. Similar meaning expressed with unrelated words, Malay-English code-switching or typos may not retrieve a good record.

## 6. Generative AI
The Gemini integration receives the user question and retrieved Q&A references. The prompt instructs the model not to invent live prices, schedules, availability, opening hours or other real-time facts. The model name is configured through `GEMINI_MODEL`; availability depends on Google's current model catalogue, account access and quota.

A configured API key only confirms that a key is present. It does not prove that the selected model is available or that generation succeeds. Verify actual responses and backend logs.

## 7. Data persistence
Supabase is used for chat logs and user feedback. Logging is best-effort. The public database policies are designed to restrict public roles to permitted inserts; never expose a service-role key in the frontend or repository.

## 8. Deployment
- Frontend: Vercel, project root `web/`.
- Backend: Render, repository root.
- Database/logging: Supabase.
- Source control and automated checks: GitHub and GitHub Actions.

See [deployment.md](deployment.md).
