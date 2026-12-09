import argparse

from notesbot.answer import answer_question
from notesbot.store import load_chunks


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="notesbot")
    parser.add_argument("question")
    args = parser.parse_args(argv)
    result = answer_question(args.question, load_chunks())
    print(result["answer"])
    print("Sources:", result["sources"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
