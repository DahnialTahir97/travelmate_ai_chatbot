# Dataset Preparation and Processing

## 1. Dataset format
The project stores its custom Q&A corpus in `data/travel_dataset.csv`. Each record contains:
- `Question`: a natural-language question representing a likely traveller query.
- `Answer`: a concise general-information response.

## 2. Current coverage
There are 49 Q&A records covering five destination areas (Kuala Lumpur, Melaka, Penang, Langkawi and Cameron Highlands) and general Malaysia travel topics.

## 3. Preparation workflow
1. Define the travel topics and destination scope.
2. Draft question-and-answer pairs in plain language.
3. Store records in a two-column CSV file.
4. Check that the CSV header is correct and each question and answer is non-empty.
5. Load the questions with pandas and build the TF-IDF matrix.
6. Retrieve the top three candidate records for each user query using cosine similarity.
7. Supply retrieved answers as reference context to Gemini when generation is enabled.
8. Review weak matches and update the dataset based on documented test findings.

## 4. Preprocessing and retrieval
The current implementation uses scikit-learn's `TfidfVectorizer` with:
- `ngram_range=(1, 2)`: unigram and bigram features.
- `stop_words="english"`: English stop-word removal.
- cosine similarity: ranks the query against stored questions.
- top-k retrieval: returns up to three non-zero matches.

This implementation is lexical. It does not use embeddings or a multilingual semantic search model. Malay and mixed Malay-English questions may therefore perform less consistently.

## 5. Quality assurance
Automated checks verify the expected columns, current row count, non-empty fields, unique questions and successful retriever loading. Factual source verification is a separate manual activity recorded in [SOURCES.md](../data/SOURCES.md).

## 6. Known limitations and next steps
- Expand Malay and code-switched query coverage.
- Add more paraphrases and spelling variants, then evaluate retrieval.
- Verify every factual answer against an exact official source page.
- Record source URL, access date and correction history.
- Version the dataset when content changes and re-run all tests.
