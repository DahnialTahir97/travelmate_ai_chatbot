"""Lightweight dataset/retrieval evaluation using the committed sample questions CSV.

Run from the repository root:
    python tests/run_sample_evaluation.py
This checks retrieval coverage and keyword overlap; it is not an LLM accuracy benchmark.
"""
from __future__ import annotations

import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.retrieval import TravelRetriever  # noqa: E402


def main() -> int:
    sample_path = ROOT / "tests" / "sample_questions.csv"
    retriever = TravelRetriever(ROOT / "data" / "travel_dataset.csv")
    rows = list(csv.DictReader(sample_path.open(encoding="utf-8", newline="")))

    passed = 0
    print(f"TravelMate sample retrieval evaluation: {len(rows)} cases")
    for row in rows:
        matches = retriever.search(row["question"], top_k=3)
        expected = [word.strip().lower() for word in row["expected_keywords"].split(";")]
        retrieved_text = " ".join(
            f'{item["question"]} {item["answer"]}' for item in matches
        ).lower()
        hits = [word for word in expected if word in retrieved_text]
        ok = bool(matches) and len(hits) >= 1
        passed += int(ok)
        print(
            f'{row["id"]}: {"PASS" if ok else "FAIL"} '
            f'(matches={len(matches)}, keyword_hits={len(hits)}/{len(expected)}) '
            f'| {row["question"]}'
        )

    rate = (passed / len(rows) * 100) if rows else 0.0
    print(f"Result: {passed}/{len(rows)} passed ({rate:.1f}%).")
    print("Note: this is a simple retrieval smoke test, not a measure of generated-answer accuracy.")
    return 0 if rows and passed == len(rows) else 1


if __name__ == "__main__":
    raise SystemExit(main())
