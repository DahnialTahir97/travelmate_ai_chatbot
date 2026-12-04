# Issue #21 — Test, UX and Demo Evidence

**Evidence checked:** 4 December 2026  
**Repository:** DahnialTahir97/travelmate_ai_chatbot  
**Purpose:** Keep verified automated results separate from manual work that still needs to be performed by the project team.

## 1. Automated CI results

The following GitHub Actions run completed successfully:

- **Workflow:** TravelMate tests
- **Run:** [GitHub Actions run #47350588092](https://github.com/DahnialTahir97/travelmate_ai_chatbot/actions/runs/47350588092)
- **Trigger:** pull request validation for PR #37
- **Run time:** 4 December 2026, 14:07–14:08 UTC
- **Tested merge commit:** `d4e6794f8568bea6070bf911d4b34abeb909e1fa`
- **Runner:** GitHub-hosted Ubuntu
- **Python:** 3.11.18
- **Node.js:** 20.20.2
- **npm:** 10.8.2

| Check | Actual result | Evidence |
|---|---|---|
| Python regression suite | **33 passed**, 1 deprecation warning, 1.95 seconds | [Python job log](https://github.com/DahnialTahir97/travelmate_ai_chatbot/actions/runs/47350588092/job/145101650924) |
| Sample retrieval evaluation | **8/8 passed (100%)** | Same Python job log |
| Vite production build | **Passed**, Vite 6.4.6; build step 1.56 seconds | [Frontend build job log](https://github.com/DahnialTahir97/travelmate_ai_chatbot/actions/runs/47350588092/job/145101650269) |
| npm dependency audit | **0 vulnerabilities reported** during npm install | Frontend build job log |

### What the automated results actually prove

The 33-test regression suite covers a known destination query, API input validation, feedback rating validation, session-ID reuse, unusual wording / typo / slang / emotional / emoji inputs not crashing retrieval, out-of-domain fallback, blank retrieval and the health endpoint.

The 8-case sample evaluation includes:
- Kuala Lumpur attractions
- Melaka destination information
- George Town attractions
- Langkawi activities
- Cameron Highlands information
- Kuala Lumpur transport
- Visa-requirement guidance
- Malaysia's emergency number

**Important limitation:** the sample evaluation passes when retrieval finds at least one match and at least one expected keyword. The script itself states that it is a retrieval smoke test, not a measure of generated-answer accuracy. The 1.95-second figure is the Python test-suite runtime, and the 1.56-second figure is the Vite build-step runtime. Neither is chatbot response latency.

The database helper tests use mocked Psycopg connections. This CI run does not prove that the live Neon database was reachable or that a new live chat / feedback row was written.

## 2. Manual accessibility evidence already recorded

The separate [accessibility test record](accessibility-test-results.md) reports the following check on the PR #29 preview:

| Manual check | Result |
|---|---|
| Tab navigation through chat and feedback controls | Passed |
| Enter-key activation for chat and feedback controls | Passed |
| Screen-reader announcements | Not verified |
| Shift+Tab reverse navigation | Not verified |
| Operating-system reduced-motion preference | Not verified |
| Mobile accessibility | Not verified |

This is a limited keyboard check, not a complete accessibility audit or a current-production browser test.

## 3. Manual evidence still required for Issue #21

No current-production screenshots, peer-review ratings, live response-latency measurements or 2–4 minute demo recording are included in the repository evidence checked for this update. The following items must be completed using the deployed application and real team members. Do not mark them as passed until the evidence exists.

### A. Application screenshots

Capture genuine screenshots from the deployed React application and add the files to the project evidence folder or link them from the report.

| Screenshot | What it should show | Status |
|---|---|---|
| S1 — Initial screen | TravelMate landing page and chat interface | Pending |
| S2 — Destination question | A real submitted question and the actual returned answer | Pending |
| S3 — Conversation management | New chat and switching between saved conversations | Pending |
| S4 — Feedback | Feedback controls and the actual submitted status | Pending |
| S5 — Mobile layout | Application displayed on a real mobile viewport/device | Pending |

For every screenshot, record the capture date, browser and viewport/device. Hide account details and any private information before committing.

### B. Genuine peer UX review

Ask actual group members or test users to use the application. Record their real ratings and comments; do not fill this table with assumed scores.

Rating scale: 1 = very poor, 5 = excellent.

| Reviewer (name or initials) | Device / browser | Ease of use (1–5) | Answer clarity (1–5) | Navigation (1–5) | Overall (1–5) | Comment / issue |
|---|---|---:|---:|---:|---:|---|
| | | | | | | |
| | | | | | | |
| | | | | | | |

### C. Live API response-time check

Measure the deployed API separately from GitHub Actions. Use the same representative question for repeated requests, record the actual HTTP status and elapsed time, and note whether Gemini or dataset mode answered. Do not record API keys, cookies, personal data or database credentials.

| Attempt | Date / time | Test question | HTTP status | Mode | Measured latency (ms) | Pass / fail / note |
|---:|---|---|---:|---|---:|---|
| 1 | | | | | | |
| 2 | | | | | | |
| 3 | | | | | | |
| 4 | | | | | | |
| 5 | | | | | | |
| 6 | | | | | | |
| 7 | | | | | | |
| 8 | | | | | | |
| 9 | | | | | | |
| 10 | | | | | | |

Report the median and range only after all recorded measurements are available. A single CI build or test-suite duration must not be used as API response time.

### D. Live persistence check

Follow the steps in [deployment.md](deployment.md):
1. Check the deployed Render `/health` response.
2. Send a real chat message through the deployed frontend.
3. Submit a feedback rating.
4. Confirm the corresponding rows in Neon.

Record the actual timestamp, response status and whether each database row appeared. Do not copy credentials or private user content into the evidence report.

### E. 2–4 minute demo recording

Record the actual deployed application. Suggested sequence:

| Approximate time | Demonstration |
|---|---|
| 0:00–0:25 | Introduce TravelMate and its Malaysia travel-information purpose |
| 0:25–0:55 | Briefly explain React frontend, FastAPI backend, TF-IDF dataset retrieval, optional Gemini and Neon persistence |
| 0:55–1:35 | Ask a destination question and show the real response |
| 1:35–2:10 | Demonstrate New Chat and switching between conversations |
| 2:10–2:35 | Demonstrate feedback submission |
| 2:35–3:00 | Explain limitations: no live ticket booking, live weather or guaranteed attraction opening status |

**Recording link:** Pending  
**Duration:** Pending  
**Recorded by / date:** Pending

## 4. Known limitations to disclose

- The API accepts a chat-history field, but the backend does not currently use prior history to ground follow-up answers. Reusing a session ID is not the same as conversational memory.
- TF-IDF retrieval may not understand Malay-English code-switching, slang, misspellings or paraphrases reliably. Automated no-crash checks do not prove language quality.
- The current project does not provide live ticket sales / bookings, live weather forecasts or live attraction-opening status.
- No load or concurrent-request performance result is recorded in this evidence update.

## 5. Current Issue #21 disposition

**Partially complete.** Automated regression, sample retrieval and frontend build evidence is recorded. A limited keyboard navigation check is documented separately. The issue should remain open until actual screenshots, peer ratings, live latency and persistence observations, and the demo recording have been added.
