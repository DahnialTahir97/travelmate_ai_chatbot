# Live Demonstration Script (2–4 minutes)

**Target duration:** approximately 3 minutes.  
**Presenter:** assign a group member before recording.  
**Important:** use the live deployed site and capture the actual result. Do not record a scripted answer as if it came from the running system.

## Before recording
- Open the deployed frontend and check that the API is awake.
- Confirm the backend health endpoint.
- Confirm whether the header indicates Gemini AI or dataset mode.
- Use the same questions in the script; if a response fails, show the limitation honestly.
- Hide browser tabs, personal data, API keys and private dashboards.

## Suggested narration and actions

### 0:00–0:25 — Introduction
**Say:**  
“Assalamualaikum and hello. Our project is TravelMate AI, a Malaysia travel and tourism chatbot developed for CSC649. It helps users explore selected Malaysian destinations and get introductory travel information through a conversational interface.”

**Show:** landing page, project name and destination cards.

### 0:25–0:55 — Destination selection
**Say:**  
“The current prototype covers Kuala Lumpur, Melaka, Penang, Langkawi and Cameron Highlands. Each destination card provides a quick way to start a relevant question.”

**Show:** click one destination card and show the exact question sent.

### 0:55–1:40 — Chatbot demonstration
**Say:**  
“Users can also type their own questions. TravelMate retrieves relevant information from our custom Q&A dataset. When Gemini is available, the retrieved information is passed as context to generate a natural-language response.”

**Show:** ask one supported question, then a second question in a different topic or language. Show the actual response and mode label.

### 1:40–2:15 — Technical explanation
**Say:**  
“The frontend is built with React and Vite. FastAPI handles chat requests. TF-IDF and cosine similarity retrieve up to three relevant records from our 49-pair CSV dataset. Gemini is used for response generation, while Neon PostgreSQL stores chat and feedback records.”

**Show:** architecture diagram in README or repository files; optionally show API health without exposing environment variables.

### 2:15–2:40 — Testing and limitations
**Say:**  
“We prepared automated tests and a manual test plan for standard questions, typos, out-of-scope questions and error handling. TravelMate does not provide live prices, bookings, weather or transport schedules, so users should verify time-sensitive information with official providers.”

**Show:** test results only if executed; show test plan or GitHub Actions status.

### 2:40–3:00 — Closing
**Say:**  
“This prototype demonstrates how retrieval and generative AI can support a focused travel assistant. Future improvements include a larger verified dataset, better multilingual retrieval and usability evaluation. Thank you.”

## Recording evidence
- Save the final 2–4 minute video to the location required by the lecturer.
- Add the accessible recording link to the README and presentation.
- Test the link using a viewer account before submission.
- Keep the actual video URL below; do not invent one.

**Recording URL:** _Add the group's actual accessible video link here._
