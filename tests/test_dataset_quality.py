"""Basic structural and content checks for the custom Q&A dataset."""
import pandas as pd

from src.retrieval import DEFAULT_DATASET, TravelRetriever


def test_dataset_has_expected_columns_and_49_pairs():
    data = pd.read_csv(DEFAULT_DATASET).fillna("")
    assert list(data.columns) == ["Question", "Answer"]
    assert len(data) == 49


def test_dataset_has_no_blank_questions_or_answers():
    data = pd.read_csv(DEFAULT_DATASET).fillna("")
    assert data["Question"].astype(str).str.strip().ne("").all()
    assert data["Answer"].astype(str).str.strip().ne("").all()


def test_dataset_questions_are_unique():
    data = pd.read_csv(DEFAULT_DATASET)
    normalized = data["Question"].astype(str).str.strip().str.casefold()
    assert normalized.is_unique


def test_retriever_loads_dataset():
    retriever = TravelRetriever()
    assert len(retriever.data) == 49
    assert retriever.matrix.shape[0] == 49
