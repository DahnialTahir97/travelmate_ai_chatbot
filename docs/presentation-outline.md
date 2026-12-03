# CSC649 Presentation Outline (20 slides)

The current user-provided requirements request 16–25 slides. The uploaded CSC649 brief specifies 15–20 slides. This 20-slide plan fits both ranges.

| Slide | Title | Required content |
|---:|---|---|
| 1 | Project title and team | TravelMate AI; CSC649; all four verified names, photos, roles and GitHub usernames |
| 2 | Selected domain | Malaysia tourism domain, intended users, five supported destinations |
| 3 | Problem statement and objectives | User problem, motivation and measurable project objectives |
| 4 | Custom dataset overview | CSV file, 49 Q&A pairs, Question/Answer schema, destination coverage |
| 5 | Dataset examples | Actual examples from the CSV, including questions and concise answers |
| 6 | Dataset preprocessing | pandas loading, required columns, TF-IDF n-grams, English stop words, cosine similarity, top-k=3 |
| 7 | Chatbot architecture | Dataset, retrieval, Gemini API, FastAPI, UI and Neon PostgreSQL chat and feedback logging |
| 8 | Model and API details | Gemini API, default model gemini-2.5-flash, selection rationale, prompt context, retrieval settings and SDK defaults |
| 9 | System flow diagram | User query → API → TF-IDF → retrieved Q&A → Gemini/fallback → UI |
| 10 | User interface design | Actual deployed frontend screenshots; landing page, destination cards, chat and feedback |
| 11 | Sample interaction: good response | Supported query, actual response screenshot, explain why relevant |
| 12 | Sample interaction: bad / weak response | Out-of-scope, typo or live-data probe; show actual result and explain limitation |
| 13 | Test case table | Test ID, input, expected output, actual output, pass/fail and evidence |
| 14 | UX peer review | Review method, 1–5 rating criteria, number of reviewers and anonymised comments |
| 15 | Evaluation summary | Functional pass rate, retrieval hit rate, latency and UX ratings; report actual sample sizes |
| 16 | Teamwork and GitHub evidence | Contributors graph, PR list, Project board, issue tracking, teammate reviews |
| 17 | Member contribution table | Each of four members' actual work and links to 2–3 key commits/PRs |
| 18 | Challenges and limitations | Dataset coverage, lexical retrieval, language limitations, API dependency, no live data |
| 19 | Future improvements | Verified data expansion, multilingual retrieval, embeddings, context and UX improvements |
| 20 | Conclusion, reflection and demo | What was achieved, member learning, live demo or 2–4 minute video link |

## Slide evidence rules

- Use actual screenshots from the deployed application, not mock UI labelled as a real screenshot.
- The good/bad interactions must be captured from actual runs. If used as an example probe before testing, label it illustrative.
- Do not invent test results, peer-review scores, accuracy, latency or sample sizes. Mark untested cases as Not tested.
- The model code defaults to `gemini-2.5-flash`; retrieval uses `ngram_range=(1, 2)`, `stop_words="english"`, `top_k=3`; no explicit temperature, top-p or max-output-token overrides are set.
- For GitHub evidence, use the real Contributors graph, pull request list, Project board and actual commit/PR links. Do not fabricate contributions.
- Include the actual 2–4 minute recording link in both the slides and README.
- All four group members' names must appear on the first slide.
