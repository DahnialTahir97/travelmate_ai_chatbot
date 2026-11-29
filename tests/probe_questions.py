"""Print dataset-only answers for manual backend testing."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.chatbot import answer_question

QUESTIONS = [
    "Can I visit Tokyo?",
    "Apa tempat menarik di Langkawi?",
    "What can I do in Johor Bahru?",
    "What is Melaka famous for?",
    "Which beaches are nice in Langkawi?",
]

for question in QUESTIONS:
    answer, matches = answer_question(question, use_llm=False)
    print("QUESTION:", question)
    print("ANSWER:", answer)
    if matches:
        print("MATCHED:", matches[0]["question"])
        print("SCORE:", round(matches[0]["score"], 2))
    else:
        print("MATCHED: none")
    print("-" * 60)
