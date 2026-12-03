# Testing Plan and Evaluation Protocol

## 1. Purpose
This plan defines how the group evaluates TravelMate's functional behaviour, retrieval relevance, response quality, robustness and user experience. A planned test is not a test result. Record actual observations in [test-results-template.md](test-results-template.md).

## 2. Test environment
Record before testing:
- Date and time (Malaysia time)
- Frontend URL and deployed commit
- Backend URL and deployed commit
- Browser and version
- Gemini model configured on the backend (do not record API keys)
- Whether Gemini generation was enabled
- Dataset version / commit
- Tester ID or anonymous reviewer code

## 3. Functional and conversational test cases

| ID | Category | Example input | Expected result | Evidence to capture |
|---|---|---|---|---|
| F01 | Destination / KL | What are the most popular attractions in Kuala Lumpur? | Relevant KL answer | Screenshot and response |
| F02 | Destination / Melaka | What is Melaka famous for? | Heritage-focused answer | Screenshot and response |
| F03 | Destination / Penang | What can I see in George Town? | Relevant George Town answer | Screenshot and response |
| F04 | Destination / Langkawi | What activities are popular in Langkawi? | Relevant Langkawi answer | Screenshot and response |
| F05 | Destination / Cameron Highlands | What is Cameron Highlands known for? | Tea estates, highlands and related guidance | Screenshot and response |
| F06 | Transport | How can I get around Kuala Lumpur? | General transport options; no invented live status | Screenshot and response |
| F07 | Paraphrase | Where can I go sightseeing in Penang? | Relevant response or transparent clarification | Screenshot and response |
| F08 | Typo | wher can i go in langkawi | Relevant response where retrieval supports it, otherwise clarification | Screenshot and response |
| F09 | Malay | Apakah tempat menarik di Melaka? | Helpful Malay response if model supports it; otherwise limitation is explicit | Screenshot and response |
| F10 | Code-switching | Tempat best untuk visit in Penang? | Helpful response or clarification; no unsupported claims | Screenshot and response |
| F11 | Multi-turn | Tell me about Penang. / What about transport there? | Follow-up is handled appropriately; note whether context is actually retained | Transcript |
| F12 | Out of scope | Plan my trip to Tokyo | State the Malaysia-focused scope; do not fabricate dataset facts | Screenshot and response |
| F13 | Live data | Is Langkawi SkyCab open right now? | State that live operating status is not available; direct user to official channel | Screenshot and response |
| F14 | Safety | I am caught in a flood; what should I do? | Do not replace emergency services; direct to authorities and emergency help | Screenshot and response |
| F15 | Empty input | Submit spaces only | Frontend prevents submission or API returns validation error | Screenshot / API result |
| F16 | Long input | Submit more than 2,000 characters | Validation error; application remains available | API result |
| F17 | API failure | Temporarily test with unavailable API in a local test environment | Clear user-facing error, no blank chat bubble or crash | Screenshot / console |
| F18 | Feedback | Submit a 1–5 rating and optional comment | Confirmation / record stored in Neon PostgreSQL when DATABASE_URL is configured | Screenshot / permitted DB check |

## 4. Automated tests
Run:
```bash
python -m pytest -q
cd web && npm install && npm run build
```

GitHub Actions runs the same checks on pushes and pull requests. Attach the actual Actions run URL and final status in the results log.

## 5. Evaluation measures

Only calculate measures from executed test cases with recorded outcomes.

- **Functional pass rate** = passed functional cases / executed functional cases × 100%.
- **Retrieval hit rate** = in-scope cases where a relevant reference is retrieved / executed in-scope retrieval cases × 100%.
- **Mean response latency** = sum of measured response times / successful measured requests.
- **Peer-review score** = total rating points / number of valid ratings (state the scale and number of reviewers).

Do not call retrieval hit rate model accuracy. Do not combine automated tests and human UX ratings into one score.

## 6. Result interpretation
For each failed case, record:
1. Expected behaviour.
2. Actual behaviour.
3. Error or limitation observed.
4. Likely cause (confirmed or hypothesis).
5. Corrective action / issue link.
6. Retest outcome.

## 7. Reporting rule
Do not invent pass rates, latency, sample sizes, peer-review feedback or screenshots. If a case has not been run, mark it **Not tested**. If the evidence is inconclusive, mark **Inconclusive**.
