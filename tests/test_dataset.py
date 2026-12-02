import csv
from pathlib import Path

from src.retrieval import TravelRetriever

ROOT = Path(__file__).resolve().parents[1]


def test_dataset_has_required_schema_and_minimum_rows():
    with (ROOT / "data" / "travel_dataset.csv").open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    assert len(rows) >= 30
    assert rows
    assert {"Question", "Answer"}.issubset(rows[0])
    assert all(row["Question"].strip() and row["Answer"].strip() for row in rows)


def test_sample_questions_retrieve_relevant_dataset_entries():
    retriever = TravelRetriever(ROOT / "data" / "travel_dataset.csv")
    with (ROOT / "tests" / "sample_questions.csv").open(encoding="utf-8", newline="") as handle:
        cases = list(csv.DictReader(handle))
    assert len(cases) >= 5
    for case in cases:
        matches = retriever.search(case["question"], top_k=3)
        assert matches, f'No retrieval match for {case["id"]}: {case["question"]}'
