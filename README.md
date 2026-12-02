# TravelMate AI — Malaysia Travel & Tourism Chatbot

TravelMate is a CSC649 group project that answers common Malaysia travel questions using a custom tourism Q&A dataset, TF-IDF retrieval and optional Google Gemini generation.

## Live demo
- **Frontend (Vercel):** https://travelmate-ai-mdsb4.vercel.app
- **Backend API (Render):** https://travelmate-api-nwen.onrender.com
- **API health:** https://travelmate-api-nwen.onrender.com/health
- **API documentation:** https://travelmate-api-nwen.onrender.com/docs

> The Render service may take a short time to wake up on its free plan. The Gemini API is optional; without a configured key, the chatbot runs in dataset mode. The app does not provide live ticket prices, bookings or live weather.

## Team members
| Name | GitHub username | Role |
|---|---|---|
| MUHAMAD DAHNIAL BIN MOHD TAHIR | DahnialTahir97 | Project Leader / Backend & AI Integration |
| MOHAMAD SYAKIR BIN NOR AZMI | syakirazmi | Frontend Developer |
| WAN ABDUL HAKIM BIN WAN MAHYUDDIN | wan-hakim | Backend Developer |
| To be confirmed | To be confirmed | Dataset & Documentation |

Please replace the final placeholder with the fourth member's real name and GitHub username before submission. Each member should make their own meaningful commits and pull requests.

## Features
- Responsive React + Vite chat interface.
- Malaysia travel dataset covering Kuala Lumpur, Melaka, Penang, Langkawi and Cameron Highlands.
- TF-IDF (unigrams and bigrams) with cosine-similarity retrieval.
- Optional Gemini model generation, grounded in retrieved dataset references.
- Dataset-only fallback mode when Gemini is not configured or unavailable.
- FastAPI backend with health endpoint and API documentation.
- Supabase logging for chat interactions and user ratings, protected by Row Level Security.
- Test plan covering typos, informal language, broken grammar, multi-turn conversation, frustration, out-of-domain questions and API failures.

## Architecture
```text
React + Vite (Vercel)
        |
        v
FastAPI (Render) ---> TF-IDF retrieval ---> Custom CSV dataset
        |                    |
        |                    +-----------> Gemini API (optional)
        |
        +-------------------------------> Supabase PostgreSQL
                                          chat_logs / chat_feedback
```

## Technologies
Python 3.11+, FastAPI, Streamlit legacy demo, React, Vite, scikit-learn, pandas, Google Gemini API, Supabase PostgreSQL, Render, Vercel and GitHub Actions.

## Run locally

### Backend
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
uvicorn api.main:app --reload
```

### Frontend
```bash
cd web
npm install
# Create .env.local with VITE_API_URL=http://localhost:8000
npm run dev
```

Open the Vite URL shown in the terminal (normally http://localhost:5173).

### Optional Gemini setup
Set `GEMINI_API_KEY` as a server-side environment variable. Never put the key in frontend variables, source code, GitHub commits or screenshots. Set `GEMINI_MODEL` if using a different supported model.

### Supabase
The project uses a separate Supabase project named `travelmate-db`. The schema is applied through the migration history. Public API roles can submit records only; RLS prevents public reads. Do not expose a service-role key.

## Testing
```bash
python -m pytest -q
```
See [docs/testing-plan.md](docs/testing-plan.md). Do not claim test metrics until the test suite and peer testing have actually been run and recorded. The slide test table should distinguish automated tests from human UX peer review.

## Repository evidence
Use the GitHub **Insights → Contributors** graph, **Pull requests**, and the project board for real collaboration evidence. Link 2–3 meaningful commits or PRs per member in the final slides. Do not attribute another member's commits to someone else.

## Limitations
- Dataset covers five destinations and general travel guidance only.
- No live ticketing, reservation, weather, transport schedule or attraction-status integrations.
- Retrieval may miss typos, Malay-English code-switching and paraphrases not represented in the dataset.
- Gemini responses depend on a valid API key, model availability and external service access.
- Conversation logging is best-effort; the chatbot remains usable if Supabase is not configured.

## Documentation
- [Project scope](docs/project-scope.md)
- [Architecture](docs/architecture.md)
- [Testing plan](docs/testing-plan.md)
- [Deployment notes](docs/deployment.md)
- [Dataset sources and notes](data/SOURCES.md)
