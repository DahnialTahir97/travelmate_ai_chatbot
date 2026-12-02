# TravelMate AI
### Malaysia Travel & Tourism Chatbot | CSC649 Group Project

<p align="center">
  <img src="https://img.shields.io/badge/CSC649-Group%20Project-0f766e?style=for-the-badge" alt="CSC649 group project"/>
  <img src="https://img.shields.io/badge/Frontend-React%20%2B%20Vite-2563eb?style=for-the-badge" alt="React and Vite"/>
  <img src="https://img.shields.io/badge/Backend-FastAPI-059669?style=for-the-badge" alt="FastAPI"/>
  <img src="https://img.shields.io/badge/LLM-Google%20Gemini-7c3aed?style=for-the-badge" alt="Google Gemini"/>
</p>

**TravelMate AI is a domain-specific chatbot that helps users explore Malaysian destinations by answering travel questions using a custom Q&A dataset, information retrieval and a Large Language Model (LLM).**

---

## 1. Team

| No. | Name | GitHub username | Role |
|---:|---|---|---|
| 1 | MUHAMAD DAHNIAL BIN MOHD TAHIR | [@DahnialTahir97](https://github.com/DahnialTahir97) | Project Leader |
| 2 | MOHAMAD SYAKIR BIN NOR AZMI | [@syakirazmi](https://github.com/syakirazmi) | Frontend Developer |
| 3 | WAN ABDUL HAKIM BIN WAN MAHYUDDIN | [@wan-hakim](https://github.com/wan-hakim) | Backend Developer / Model Integrator |
| 4 | **Fourth member – complete with verified details** | **GitHub username – to be added** | Domain Specialist |

> Confirm all four names, usernames and roles with the group before submission. The fourth member's details are intentionally left as a placeholder rather than inventing personal information. GitHub commit history and pull requests should be used to demonstrate each member's actual technical contribution.

## 2. Domain and custom dataset

**Selected domain:** Malaysia travel and tourism.

TravelMate currently covers:
- Kuala Lumpur
- Melaka
- Penang
- Langkawi
- Cameron Highlands
- General Malaysia travel guidance

**Dataset:** [`data/travel_dataset.csv`](data/travel_dataset.csv) contains **49 custom question-and-answer pairs** in CSV format with two columns: `Question` and `Answer`.

The dataset was prepared as an original educational prototype. It contains no personal data. Source starting points and the current verification log are documented in [`data/SOURCES.md`](data/SOURCES.md). A source URL listed there does not mean every dataset answer has already been independently verified.

**Preprocessing and preparation**
1. Store each knowledge item as a Question and Answer pair in UTF-8 CSV format.
2. Check that question and answer fields are present and non-empty.
3. Convert the questions into TF-IDF features using unigram and bigram terms.
4. Compare the user's query with dataset questions using cosine similarity.
5. Pass the retrieved Q&A context to Gemini when the API is configured.

See [Dataset notes](data/README.md).

## 3. Problem statement and objectives

### Problem statement
Travellers may need introductory information about destinations, attractions, transport and trip preparation. General search results can be scattered, while fixed FAQ pages may not match the wording of a user's question. TravelMate provides a single conversational interface focused on selected Malaysian destinations.

### Objectives
1. Develop a user-friendly chatbot interface for Malaysia travel questions.
2. Prepare and use a custom tourism dataset with at least 30 Q&A pairs.
3. Apply TF-IDF and cosine similarity to retrieve relevant dataset information.
4. Integrate an LLM API to generate natural-language answers using retrieved context.
5. Test the chatbot's retrieval, response behaviour and basic functionality.

## 4. Architecture

```mermaid
flowchart TD
    U[Traveller] --> UI[React + Vite Frontend]
    UI --> API[FastAPI Backend]
    API --> RET[TF-IDF Retrieval]
    RET <--> CSV[(Custom CSV Dataset - 49 Q&A)]
    RET --> CTX[Retrieved Q&A Context]
    CTX --> GEM[Google Gemini API]
    GEM --> ANS[Generated Answer]
    API --> DB[(Supabase - optional chat and feedback logs)]
    ANS --> UI
```

**System flow**
1. The user enters a travel question in the web interface.
2. The frontend sends the question to the FastAPI backend.
3. The retrieval component ranks relevant questions from the custom CSV dataset.
4. Up to three retrieved Q&A records are used as context for Gemini.
5. The backend returns the response and retrieval metadata to the frontend.
6. Chat and feedback records may be stored in Supabase when configured.

Implementation details are available in [`docs/architecture.md`](docs/architecture.md).

## 5. Model and API details

| Item | Implementation |
|---|---|
| LLM provider | Google Gemini API |
| Model | `gemini-2.5-flash` by default; configurable using `GEMINI_MODEL` |
| API integration | Google GenAI Python SDK |
| Retrieval method | TF-IDF vectorisation and cosine similarity |
| TF-IDF features | Unigrams and bigrams: `ngram_range=(1, 2)` |
| Stop words | English |
| Retrieved context | Up to 3 relevant Q&A records |
| Similarity / fallback checks | Dataset-only fallback checks the best similarity and lexical coverage |
| Generation parameters | No explicit temperature, top-p or maximum output-token override is set in the current code; provider/model defaults apply |

**Why Gemini?** The Gemini API provides hosted LLM generation without requiring the group to host a large language model locally. The selected Flash model is intended for responsive conversational use. TF-IDF retrieval connects the model to the group's custom travel dataset rather than relying only on general model knowledge.

Gemini generation requires `GEMINI_API_KEY` to be configured on the backend. Never expose this key in frontend code or commit it to GitHub. If generation is unavailable, the backend can use its dataset-only fallback response path.

## 6. How to run the project

### Requirements
- Python 3.11
- Node.js 20 or later
- npm

### Clone the repository
```bash
git clone https://github.com/DahnialTahir97/travelmate_ai_chatbot.git
cd travelmate_ai_chatbot
```

### Configure the backend
Create and activate a virtual environment, then install dependencies:

```bash
python -m venv .venv
# Windows PowerShell
.venv\\Scripts\\Activate.ps1
# macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt
```

Create a local `.env` file based on [`.env.example`](.env.example). Add your own Gemini API key if you want to enable LLM generation:

```env
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-2.5-flash
```

Start the API:

```bash
uvicorn api.main:app --reload
```

The backend runs at `http://localhost:8000`. API documentation is available at `http://localhost:8000/docs`.

### Configure and run the frontend

Open another terminal:

```bash
cd web
npm install
```

Create `web/.env.local`:

```env
VITE_API_URL=http://localhost:8000
```

Start the frontend:

```bash
npm run dev
```

Open the local URL displayed by Vite, normally `http://localhost:5173`.

### Run tests

From the repository root:

```bash
python -m pytest -q
python tests/run_sample_evaluation.py
```

To build the frontend:

```bash
cd web
npm install
npm run build
```

## 7. Live application and demo

| Service | URL |
|---|---|
| TravelMate web application | https://travelmate-ai-mdsb4.vercel.app |
| Backend API | https://travelmate-api-nwen.onrender.com |
| Backend health check | https://travelmate-api-nwen.onrender.com/health |
| Interactive API documentation | https://travelmate-api-nwen.onrender.com/docs |

**Demo recording (2–4 minutes):** Add the group's actual recording link here before submission. The recording has not been published in this repository yet.

**Demo preparation:** [`docs/demo-script.md`](docs/demo-script.md)

The Render free service may take time to wake after inactivity. TravelMate provides general travel information only; it does not provide live booking, ticket prices, transport status, weather or guaranteed opening hours.

## 8. Limitations

- The dataset currently contains 49 Q&A pairs and does not cover every Malaysian destination or travel question.
- TF-IDF retrieval relies partly on word overlap. Malay, mixed-language queries, typos and paraphrases may not retrieve the intended record.
- The dataset is a prototype and its content requires further verification against exact official sources.
- Gemini responses depend on API availability, model access, network connection and usage quota.
- The chatbot does not connect to live booking, ticketing, transport, weather or attraction systems.
- Multi-turn conversation context and answer accuracy require further testing; a successful API response does not by itself prove factual correctness.

## 9. GenAI use

This project follows **Tahap 3 – Kolaborasi Hibrid (31–60%)**, as stated in the CSC649 project brief. Generative AI tools were used as assistance for selected coding, debugging, documentation and presentation preparation. Group members are responsible for reviewing, testing, understanding and explaining all submitted work.

AI assistance does not replace each member's own technical contribution, meaningful GitHub commits, pull-request reviews or ability to explain their work. Each member must complete the FSKM GenAI declaration at https://kbg-pelajar-fskm.web.app, following the lecturer's instructions.

See [`docs/genai-use.md`](docs/genai-use.md).

## 10. Repository contents

```text
travelmate_ai_chatbot/
├── api/                  # FastAPI endpoints
├── app/                  # Earlier Streamlit prototype
├── data/                 # Custom Q&A dataset and source notes
├── docs/                 # Architecture, testing, demo and project documentation
├── src/                  # Chatbot, retrieval and Gemini integration
├── tests/                # API tests, dataset tests and sample evaluation
├── web/                  # React + Vite frontend
├── .github/workflows/    # GitHub Actions checks
├── .env.example          # Environment variable template (no real keys)
├── .gitignore            # Excludes local secrets and generated files
├── requirements.txt      # Python dependencies
└── README.md
```

## 11. Project documentation

- [Architecture](docs/architecture.md)
- [Deployment guide](docs/deployment.md)
- [Testing plan](docs/testing-plan.md)
- [Test results template](docs/test-results-template.md)
- [Peer-review template](docs/peer-review-template.md)
- [GitHub contribution evidence checklist](docs/contribution-evidence.md)
- [Presentation outline](docs/presentation-outline.md)
- [Demo script](docs/demo-script.md)
- [Dataset notes](data/README.md)
- [Dataset sources and verification notes](data/SOURCES.md)

---

**Course:** CSC649 – Special Topics in Computer Science  
**Project:** TravelMate AI – Malaysia Travel & Tourism Chatbot  
**Repository:** https://github.com/DahnialTahir97/travelmate_ai_chatbot
