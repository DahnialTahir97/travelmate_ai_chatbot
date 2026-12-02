# Deployment

## Architecture
- React + Vite frontend: Vercel (root directory: web)
- FastAPI backend: Render (repository root)
- PostgreSQL logging: Supabase project travelmate-db
- Retrieval: TF-IDF + cosine similarity over data/travel_dataset.csv
- Optional generation: Google Gemini API

## Render environment
Set GEMINI_API_KEY (optional), GEMINI_MODEL, SUPABASE_URL, SUPABASE_PUBLISHABLE_KEY and CORS_ORIGINS. Set CORS_ORIGINS to the exact deployed Vercel origin.

## Vercel environment
Set VITE_API_URL to the Render API base URL, without a trailing slash.

## Secrets
Never commit API keys, service-role keys, database passwords or .env files. The publishable key is designed for client use; database RLS limits anonymous access to INSERT only.
