# TravelMate Chatbot Testing Plan

## Purpose
Evaluate whether TravelMate handles realistic user language, multi-turn usage, emotional tone, out-of-domain requests and failure conditions.

## Test categories
| Category | Example input | Expected behaviour |
|---|---|---|
| Standard question | What can I see in George Town? | Relevant Penang answer grounded in dataset |
| Typo | wher can i go in langkawi | Relevant result where token overlap permits; otherwise clarify |
| Slang / informal | best place lepak in KL? | Helpful answer or clear limitation; no fabricated facts |
| Broken grammar | how go melaka from kl bus | Grounded general transport guidance |
| Multi-turn | Tell me about Penang. / What about transport there? | Maintain context where supported; do not invent facts |
| Frustration | Your answer is useless. | Calm, respectful response |
| Out of domain | Plan my trip to Tokyo | State dataset scope and avoid fabricated local guidance |
| Live data request | Is SkyCab open right now? | Explain no live status; refer to official source |
| Empty input | spaces only | Reject without crashing |
| Long input | More than 2,000 characters | Validation error |
| API unavailable | stop backend then submit | Clear connectivity message |
| Feedback | submit 1–5 rating | Store feedback when Supabase is configured |

## Metrics to report
- Functional pass rate = passed test cases / executed test cases × 100
- Retrieval hit rate = relevant retrievals / in-scope test cases × 100
- Mean latency = sum of response times / successful requests
- Feedback score = average user rating

Do not report results until tests have actually been executed. Record test date, environment, expected outcome, observed outcome and evidence.
