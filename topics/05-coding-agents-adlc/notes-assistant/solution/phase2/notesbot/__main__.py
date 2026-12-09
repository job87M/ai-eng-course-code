import argparse
import sys

from notesbot.answer import answer_question
from notesbot.store import load_chunks


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="notesbot")
    parser.add_argument("question")
    parser.add_argument("--source", help="only use this file from data/")
    args = parser.parse_args(argv)
    try:
        result = answer_question(args.question, load_chunks(), source=args.source)
    except ValueError as e:
        print(e, file=sys.stderr)
        return 2
    print(result["answer"])
    print("Sources:", result["sources"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
