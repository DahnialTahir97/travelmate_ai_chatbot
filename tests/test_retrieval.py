from src.retrieval import TravelRetriever

def test_dataset_has_at_least_30_pairs():
    retriever = TravelRetriever()
    assert len(retriever.data) >= 30

def test_retrieval_finds_langkawi_topic():
    retriever = TravelRetriever()
    results = retriever.search("What beaches can I visit in Langkawi?")
    assert results
    assert (
        "Langkawi" in results[0]["question"]
        or "Langkawi" in results[0]["answer"]
    )

def test_empty_question_returns_no_results():
    retriever = TravelRetriever()
    assert retriever.search("   ") == []

def test_unknown_words_give_low_coverage():
    retriever = TravelRetriever()
    assert retriever.coverage("Can I visit Tokyo?") < 0.6
    assert retriever.coverage("Apa tempat menarik di Langkawi?") < 0.6

def test_known_question_has_enough_coverage():
    retriever = TravelRetriever()
    assert retriever.coverage("What beaches can I visit in Langkawi?") >= 0.6
