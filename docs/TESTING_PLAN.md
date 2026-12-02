# TravelMate AI — Testing Plan

This document records the test scenarios required for the CSC649 TravelMate AI project. Run the automated regression tests with:

```bash
pip install -r requirements.txt
pytest -q
```

## Automated regression coverage

The test suite in `tests/test_travelmate_testing.py` checks:

- A known destination question returns a dataset-mode response.
- Empty, missing and oversized chat messages are rejected by API validation.
- Invalid feedback ratings are rejected.
- A session ID can be reused across consecutive chat requests.
- Unpredictable wording, spelling mistakes, informal/slang wording, emotional tone and emoji inputs do not crash retrieval.
- Out-of-domain questions receive the dataset fallback when Gemini is disabled.
- Blank retrieval queries return no matches.
- The health endpoint reports the dataset status.

## Behavioural test matrix

| Area | Example input / action | What to verify | Current limitation to record |
|---|---|---|---|
| Unpredictable user language | "Where can I chill this weekend?" | Relevant destination result or safe clarification | Relevance must be manually scored; no guarantee from TF-IDF |
| Typos | "best activites in Langkawi" | Useful match or safe fallback | Misspellings are not corrected automatically |
| Slang / broken grammar | "weh nak jalan mana kat penang" | No crash; useful answer if supported | English TF-IDF may not understand Malay slang |
| Multi-turn | Ask about Melaka, then "What about food there?" using same session and history | Follow-up uses prior context | Current API accepts history but backend chat handler does not use it to build context |
| Emotional tone | "I'm stressed, my trip plan is a mess" | Calm, respectful and useful response | No dedicated emotion or sentiment handling is implemented |
| Edge cases | Empty input, very long input, irrelevant question, emoji-only input | Validation or safe fallback; no server crash | Add observed HTTP status and output to test log |
| Accuracy | Known dataset questions | Compare answer with source Q&A | Requires manual expected-answer review |
| Reliability | Repeat identical request and inspect errors | Stable status and response shape | Repeat/load testing still required |
| UX | Test on desktop and mobile | Readability, navigation and feedback usability | Requires human peer review |
| Scalability / performance | Send concurrent requests and record latency/errors | Response time and error rate under load | No load-test result is claimed by this plan |

## Results log

Do not mark a scenario as passed until `pytest` or the corresponding manual test has actually been run and its output recorded. Record date, environment, input, expected result, actual result, status and notes.

| Test group | Status |
|---|---|
| Automated regression suite | Pending execution in target environment |
| Manual language and emotional-tone review | Pending |
| Multi-turn context behaviour | Known limitation; implementation required |
| Mobile / peer review | Pending |
| Load and performance testing | Pending |

## Important interpretation

A test that verifies the application does not crash is not proof that the answer is accurate or relevant. Retrieval quality, emotional appropriateness, multi-turn context and scalability require separate evaluation. Never report performance metrics or pass rates without measured results.
