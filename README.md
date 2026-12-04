# TravelMate AI
### Malaysia Travel & Tourism Chatbot | CSC649 Group Project

<p align="center">
  <img src="https://img.shields.io/badge/CSC649-Group%20Project-0f766e?style=for-the-badge" alt="CSC649 group project"/>
  <img src="https://img.shields.io/badge/Frontend-React%20%2B%20Vite-2563eb?style=for-the-badge" alt="React and Vite"/>
  <img src="https://img.shields.io/badge/Backend-FastAPI-059669?style=for-the-badge" alt="FastAPI"/>
  <img src="https://img.shields.io/badge/Database-Neon%20PostgreSQL-16a34a?style=for-the-badge" alt="Neon PostgreSQL"/>
  <img src="https://img.shields.io/badge/LLM-Google%20Gemini-7c3aed?style=for-the-badge" alt="Google Gemini"/>
</p>

**TravelMate AI is a domain-specific chatbot that helps users explore Malaysian destinations using a custom Q&A dataset, information retrieval and a Large Language Model (LLM).**

## 1. Team

| No. | Name | GitHub username | Recorded role |
|---:|---|---|---|
| 1 | MUHAMAD DAHNIAL BIN MOHD TAHIR | [@DahnialTahir97](https://github.com/DahnialTahir97) | Project Leader / Domain Specialist |
| 2 | MOHAMAD SYAKIR BIN NOR AZMI | [@syakirazmi](https://github.com/syakirazmi) | Frontend Developer |
| 3 | WAN ABDUL HAKIM BIN WAN MAHYUDDIN | [@wan-hakim](https://github.com/wan-hakim) | Backend Developer / Model Integrator |

**Team roster note:** The previous table repeated Dahnial under two roles. The current repository records identify three distinct GitHub accounts. The presentation outline requests four verified team members; confirm the fourth member's full name, GitHub username and role with the team before adding another row.

## 2. Domain and dataset

**Domain:** Malaysia travel and tourism.

TravelMate covers Kuala Lumpur, Melaka, Penang, Langkawi, Cameron Highlands and general Malaysia travel guidance.

`data/travel_dataset.csv` contains 49 custom question-and-answer pairs in `Question` and `Answer` columns. Source starting points and verification notes are in `data/SOURCES.md`.

## 3. Architecture

- **Frontend:** React + Vite on Vercel.
- **Backend:** FastAPI on Render.
- **Database:** Neon PostgreSQL for chat logs and feedback.
- **Retrieval:** TF-IDF with unigram/bigram features and cosine similarity.
- **LLM:** Google Gemini API (optional).
- **Knowledge base:** 49 curated Q&A pairs in CSV.

The backend attempts to save each chat exchange and submitted feedback to Neon using parameterized PostgreSQL queries through Psycopg. A temporary database outage does not prevent the chatbot from returning an answer.

## 4. Database tables

| Table | Purpose |
|---|---|
| `public.chat_logs` | Session ID, user question, assistant response, retrieval score, model, mode and timestamp |
| `public.chat_feedback` | Session ID, 1–5 rating, optional comment and timestamp |

Render connects to Neon using the server-side `DATABASE_URL`. Never place this connection string in frontend variables, commit it to GitHub or share it publicly.

## 5. Run locally

Requirements: Python 3.11, Node.js 20+ and npm.

```bash
git clone https://github.com/DahnialTahir97/travelmate_ai_chatbot.git
cd travelmate_ai_chatbot
python -m venv .venv
# Windows: .venv\\Scripts\\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

Create a local `.env` based on `.env.example`:

```env
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-2.5-flash
DATABASE_URL=your_neon_connection_string
CORS_ORIGINS=http://localhost:5173
```

Run the API:

```bash
uvicorn api.main:app --reload
```

In another terminal:

```bash
cd web
npm install
```

Create `web/.env.local`:

```env
VITE_API_URL=http://localhost:8000
```

Then run `npm run dev`.

## 6. Live application

| Service | URL |
|---|---|
| Website | https://travelmate-ai-mocha.vercel.app/ |
| Backend API | https://travelmate-ai-chatbot-819q.onrender.com |
| Health check | https://travelmate-ai-chatbot-819q.onrender.com/health |
| API docs | https://travelmate-ai-chatbot-819q.onrender.com/docs |

## 7. Testing

Run `python -m pytest -q` and `python tests/run_sample_evaluation.py`. See `docs/TESTING_PLAN.md` for the test plan, `docs/accessibility-test-results.md` for recorded manual keyboard checks, and `docs/api-usage.md` for API examples. Report test results only after execution.

## 8. Limitations

- The dataset contains 49 Q&A pairs and does not cover every Malaysian destination or travel question.
- TF-IDF relies on word overlap; Malay-English code-switching, typos and paraphrases may reduce retrieval quality.
- Dataset content requires further verification against official sources.
- Gemini depends on API availability, model access, network and quota.
- The chatbot does not provide live bookings, ticket prices, transport updates or real-time conditions.
- Conversation history is accepted by the API but is not yet used to ground follow-up answers.

## 9. Repository structure

```text
travelmate_ai_chatbot/
├── api/                  # FastAPI endpoints and Neon persistence
├── app/                  # Earlier Streamlit prototype
├── data/                 # Custom Q&A dataset and source notes
├── docs/                 # Architecture, testing and deployment docs
├── src/                  # Chatbot, retrieval and Gemini integration
├── tests/                # Automated tests and sample evaluation
├── web/                  # React + Vite frontend
├── .github/workflows/    # GitHub Actions checks
├── .env.example          # Environment variable template
├── requirements.txt      # Python dependencies
└── README.md
```

**Course:** CSC649 – Special Topics in Computer Science  
**Project:** TravelMate AI – Malaysia Travel & Tourism Chatbot  
**Repository:** https://github.com/DahnialTahir97/travelmate_ai_chatbot
