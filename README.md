# TravelMate AI
### Malaysia Travel & Tourism Chatbot · CSC649 Group Project

<p align="center">
  <img src="https://img.shields.io/badge/Project-CSC649-0f766e?style=for-the-badge" alt="CSC649 project"/>
  <img src="https://img.shields.io/badge/Frontend-React%20%2B%20Vite-2563eb?style=for-the-badge" alt="React and Vite"/>
  <img src="https://img.shields.io/badge/API-FastAPI-059669?style=for-the-badge" alt="FastAPI"/>
  <img src="https://img.shields.io/badge/AI-Google%20Gemini-7c3aed?style=for-the-badge" alt="Google Gemini"/>
</p>

TravelMate is a conversational travel assistant prototype for people exploring Malaysia. It combines a custom tourism Question-and-Answer (Q&A) dataset, TF-IDF information retrieval and Google Gemini response generation. The prototype focuses on five destinations: Kuala Lumpur, Melaka, Penang, Langkawi and Cameron Highlands.

> **Project boundary:** TravelMate provides general information for learning and trip planning. It does not make bookings, sell tickets, verify live prices, provide live weather or guarantee current opening hours.

---

## 1. Live application

| Component | Link |
|---|---|
| **Web application** | https://travelmate-ai-mdsb4.vercel.app |
| Backend API | https://travelmate-api-nwen.onrender.com |
| API health check | https://travelmate-api-nwen.onrender.com/health |
| Interactive API documentation | https://travelmate-api-nwen.onrender.com/docs |

The backend is hosted on Render's free instance and may take additional time to wake after inactivity. Gemini generation requires a valid server-side API key and an available model. If AI generation is unavailable, the API can fall back to the dataset-only response path.

## 2. Project problem and objectives

### Problem
Travellers often need introductory information about attractions, local activities, transport options and practical travel preparation. General web searches can return scattered information, while a small FAQ page may not match the wording used by every traveller.

### Objectives
1. Develop a conversational interface for common Malaysia travel questions.
2. Build and use a custom Q&A dataset covering selected Malaysian destinations.
3. Apply TF-IDF and cosine similarity to retrieve relevant reference answers.
4. Integrate a generative AI model to formulate natural-language responses using retrieved context.
5. Evaluate basic functionality, retrieval behaviour and user experience through documented tests and peer review.

## 3. Main features

- Responsive React + Vite web chat interface.
- Five destination cards and quick-start questions.
- Custom CSV dataset with **49 Q&A pairs**.
- TF-IDF vectorisation using unigrams and bigrams; cosine-similarity ranking.
- Google Gemini integration with retrieved Q&A context.
- Dataset-only fallback when generation is unavailable.
- FastAPI endpoints for chat, health and feedback.
- Supabase storage for chat logs and feedback, subject to configuration.
- Automated Python tests and frontend production build through GitHub Actions.

## 4. Dataset

The current dataset is stored in `data/travel_dataset.csv`.

| Destination / topic | Coverage |
|---|---|
| Kuala Lumpur | Attractions, transport, history and family activities |
| Melaka | Heritage, Jonker Street, food and travel from Kuala Lumpur |
| Penang | George Town, street art, Penang Hill and transport |
| Langkawi | Beaches, SkyCab, island activities and local transport |
| Cameron Highlands | Tea estates, packing, hiking and road/coach travel |
| General Malaysia travel | Entry checks, currency, safety, responsible travel and planning |

The CSV has two required columns: `Question` and `Answer`. Dataset content is a prototype knowledge base, not a live or fully verified tourism directory. See [Dataset sources and verification notes](data/SOURCES.md).

## 5. System architecture

```mermaid
flowchart TD
    U[Traveller] --> W[React + Vite web app]
    W --> API[FastAPI chat API]
    API --> RET[TF-IDF retrieval]
    RET <--> CSV[(49-pair Q&A CSV)]
    RET --> CTX[Retrieved reference context]
    CTX --> AI[Google Gemini API]
    AI --> OUT[Assistant response]
    API --> DB[(Supabase chat logs and feedback)]
    OUT --> W
```

**Request flow:** the user submits a question; the API retrieves up to three relevant dataset entries; the retrieved context is supplied to Gemini; the response and retrieval metadata are returned to the frontend. If Gemini is not configured or fails, the dataset-only path may be used.

See [Architecture](docs/architecture.md) for component details.

## 6A. Model and retrieval configuration

| Setting | Current implementation |
|---|---|
| LLM provider | Google Gemini API |
| Default model ID | `gemini-2.5-flash` (overridable using `GEMINI_MODEL`) |
| Prompt context | User question plus retrieved Question/Answer references |
| TF-IDF n-grams | `(1, 2)` (unigrams and bigrams) |
| Stop words | English |
| Retrieval top-k | 3 |
| Dataset-only threshold | Best similarity score 0.08 and lexical coverage 0.60 |
| Generation parameters | No explicit temperature, top-p or max-output-token override in current code; SDK/model defaults apply |

The current implementation uses the Google GenAI Python SDK. Gemini is enabled only when `GEMINI_API_KEY` is configured on the backend. The prompt tells the model to use retrieved context, avoid unsupported live claims, and direct users to official sources when the context is insufficient. If generation raises an error, the API logs the failure and falls back to dataset-only mode.

## 6B. Generative AI use and academic integrity

This project is classified as **Tahap 3 – Kolaborasi Hibrid (31–60%)** in the supplied CSC649 brief. Generative AI tools, including ChatGPT, were used as assistance for selected coding, debugging, documentation and presentation-drafting tasks. The group remains responsible for reviewing, testing, understanding and explaining all submitted work. GitHub history must represent each member's own technical contribution; AI assistance does not replace individual commits, peer review or understanding of the code.

Each member must complete the FSKM GenAI declaration at https://kbg-pelajar-fskm.web.app and follow the lecturer's instructions. See [GenAI use statement](docs/genai-use.md).

## 6. Technology stack

| Layer | Technology | Purpose |
|---|---|---|
| Frontend | React, Vite, CSS | User interface and chat interaction |
| Backend | Python, FastAPI, Uvicorn | HTTP API and request validation |
| Retrieval | scikit-learn TF-IDF, cosine similarity | Find relevant Q&A records |
| Generative AI | Google Gemini API | Natural-language response generation |
| Data | CSV, pandas | Custom travel Q&A knowledge base |
| Persistence | Supabase PostgreSQL | Chat and feedback logging |
| Hosting | Vercel, Render, Supabase | Deployment and managed services |
| Collaboration / QA | GitHub, GitHub Actions, pytest | Source control and automated checks |

A Streamlit demonstration file is retained under `app/` as an earlier prototype; the currently deployed public interface is the React application under `web/`.

## 7. Repository structure

```text
travelmate_ai_chatbot/
├── api/                    # FastAPI application
├── app/                    # Earlier Streamlit prototype
├── data/
│   ├── travel_dataset.csv  # 49 custom Q&A pairs
│   ├── README.md
│   └── SOURCES.md          # Source and verification log
├── docs/
│   ├── architecture.md
│   ├── project-scope.md
│   ├── testing-plan.md
│   ├── test-results-template.md
│   ├── peer-review-template.md
│   ├── presentation-outline.md
│   ├── demo-script.md
│   ├── contribution-evidence.md
│   └── deployment.md
├── src/                    # Retrieval and Gemini logic
├── tests/                  # Automated and manual test assets
├── web/                    # React frontend
├── .github/workflows/      # CI workflow
├── .env.example
├── requirements.txt
└── README.md
```

## 8. Run locally

### Requirements
- Python 3.11
- Node.js 20 or later
- npm

### Backend
```bash
python -m venv .venv
# Windows PowerShell:
.venv\\Scripts\\Activate.ps1
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
uvicorn api.main:app --reload
```

The API is available at `http://localhost:8000`; interactive API docs are at `http://localhost:8000/docs`.

### Frontend
Open a second terminal:
```bash
cd web
npm install
```

Create `web/.env.local`:
```env
VITE_API_URL=http://localhost:8000
```

Then run:
```bash
npm run dev
```

Open the local Vite URL shown in the terminal (normally `http://localhost:5173`).

### Optional services
- Set `GEMINI_API_KEY` on the backend host or in a local, untracked environment file.
- Set `GEMINI_MODEL` to a model currently available to the API key and account.
- Configure Supabase variables only when chat logging is required.
- Never place Gemini secrets in `VITE_*` variables, frontend code, screenshots or Git commits.

See [Deployment guide](docs/deployment.md).

## 9. Testing and evaluation

The `tests/` folder contains committed example questions, expected keyword checks, API tests and a runnable retrieval smoke-test script.

Run the automated suite:
```bash
python -m pytest -q
python tests/run_sample_evaluation.py
```

Build the frontend:
```bash
cd web
npm install
npm run build
```

GitHub Actions runs both checks on pushes and pull requests. The test plan includes standard questions, typo/paraphrase probes, out-of-scope questions, API validation and feedback. Human UX peer review is documented separately.

**Do not treat planned tests as completed results.** Record actual outcomes, test date, environment and evidence in [Test results template](docs/test-results-template.md). No accuracy, pass-rate, latency or user-satisfaction figure is claimed in this README until it has been measured.

## 10. Repository structure (CSC649 requirement mapping)

| Required path | TravelMate implementation |
|---|---|
| `README.md` | Project summary, team table, setup, architecture, dataset, model, limitations and GenAI use |
| `data/` | Custom CSV dataset and provenance/verification notes |
| `src/` | Retrieval, chatbot orchestration and Gemini API integration |
| `app/` | Earlier Streamlit UI prototype (retained for reference) |
| `web/` | Current React + Vite production frontend |
| `api/` | FastAPI backend endpoints |
| `tests/` | Sample questions, expected keywords, automated API and dataset tests, evaluation script |
| `docs/` | Architecture, deployment, testing, demo, contribution and GenAI documentation |
| `requirements.txt` | Python dependencies |
| `.gitignore` / `.env.example` | Secret exclusion and environment-variable template |

The brief names `app/` as the frontend folder. TravelMate retains the original Streamlit prototype there while the current deployed React frontend is in `web/`; this is documented rather than silently moving files and breaking the deployment configuration.

## 11. Demonstration and presentation

- [2–4 minute demo script](docs/demo-script.md)
- [16–25 slide presentation outline](docs/presentation-outline.md)
- [Peer-review form](docs/peer-review-template.md)
- [GitHub collaboration evidence checklist](docs/contribution-evidence.md)

The final submission should include the actual recording/demo link, presentation file, all four verified member names/photos/roles/usernames, real peer-review results and GitHub evidence. Templates in this repository are preparation aids; they are not substitutes for evidence that must be collected by the group.

## 12. Team

| Member | GitHub username | Proposed project role |
|---|---|---|
| MUHAMAD DAHNIAL BIN MOHD TAHIR | [DahnialTahir97](https://github.com/DahnialTahir97) | Project Leader / Backend & AI Integration |
| MOHAMAD SYAKIR BIN NOR AZMI | [syakirazmi](https://github.com/syakirazmi) | Frontend Developer |
| WAN ABDUL HAKIM BIN WAN MAHYUDDIN | [wan-hakim](https://github.com/wan-hakim) | Backend Developer |
| **Fourth member — verify before submission** | **Add actual username** | Dataset & Documentation (proposed) |

The fourth member's identity and username must be completed by the group. Confirm every name, username, role and photo with the group before the final slide submission. The role labels above are project role assignments, not proof of each member's contribution. Use actual GitHub commits and pull requests as contribution evidence.

## 13. Limitations and future improvements

### Current limitations
- Dataset is limited to 49 curated Q&A pairs and five named destinations plus general travel topics.
- TF-IDF uses English stop words; Malay and code-switched queries may retrieve poorly.
- Retrieval quality depends on wording overlap and dataset coverage.
- Gemini output depends on model availability, quota, network access and retrieved context.
- No live integrations for weather, transport status, ticketing, bookings, prices or attraction opening status.
- Peer-review scores and real-world factual coverage have not been independently established by this repository.

### Future work
- Expand and independently verify the dataset with dated official sources.
- Add multilingual retrieval and better query normalisation.
- Add retrieval evaluation using labelled questions and precision/recall metrics.
- Improve conversation context and source display.
- Add live integrations only where reliable official APIs are available.
- Conduct structured usability testing with representative users.

## 14. Safety, privacy and responsible use

Do not submit passport numbers, payment details or other sensitive personal information. Do not rely on TravelMate for emergency instructions, legal/visa decisions or time-critical travel information. Verify important details through official providers and authorities.

---

**Repository:** https://github.com/DahnialTahir97/travelmate_ai_chatbot  
**Course:** CSC649 Special Topic in Computer Science  
**Project:** TravelMate AI — Malaysia Travel & Tourism Chatbot
