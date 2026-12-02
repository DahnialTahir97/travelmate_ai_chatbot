# TravelMate Dataset

## File
- `travel_dataset.csv`
- Format: UTF-8 CSV
- Required columns: `Question`, `Answer`
- Current size: 49 Q&A pairs

## Coverage
The dataset covers Kuala Lumpur, Melaka, Penang, Langkawi, Cameron Highlands and general Malaysia travel guidance. Topics include attractions, transport, local food, trip preparation, safety, responsible tourism and service limitations.

## How it is used
`src/retrieval.py` loads the Question column, applies TF-IDF with unigram and bigram features, and ranks candidate questions using cosine similarity. The top retrieved Question/Answer pairs are supplied to Gemini as reference context when generation is enabled.

## Data quality rules
- Every row must have a non-empty question and answer.
- Questions should be distinct and written as natural user queries.
- Answers should be concise, factual and explicit about time-sensitive uncertainty.
- Do not include live prices, current opening hours or availability unless verified at the time and clearly dated.
- Keep the CSV header exactly as `Question,Answer`.

## Limitations
The dataset is a small prototype corpus, not an exhaustive Malaysia travel knowledge base. English-centric TF-IDF retrieval may perform poorly on Malay, code-switching, typos and semantically similar paraphrases. Gemini generation does not make unverified dataset facts authoritative.

See [SOURCES.md](SOURCES.md) for source notes and verification records, and [../docs/testing-plan.md](../docs/testing-plan.md) for evaluation cases.
