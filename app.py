from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from services.retriever import retrieve_chunks
from services.llm import generate_answer


def main():
    while True:
        question = input("Enter your question (or type 'exit' to quit): ").strip()
        if question.lower() in {"exit", "quit", "q"}:
            print("Goodbye!")
            break

        if not question:
            print("Please enter a question.")
            continue

        context = retrieve_chunks(question)
        answer = generate_answer(question, context)
        print(f"Answer: {answer}")


if __name__ == "__main__":
    main()