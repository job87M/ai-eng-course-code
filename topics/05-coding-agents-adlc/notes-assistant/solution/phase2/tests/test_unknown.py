from notesbot.__main__ import main
from notesbot.answer import answer_question
from notesbot.store import load_chunks


def test_says_it_does_not_know_without_calling_the_model() -> None:
    def fail(question: str, context: str) -> str:
        raise AssertionError("model was called")

    assert answer_question("zebra migration", load_chunks(), fail) == {"answer": "I don't know.", "sources": []}


def test_cli_rejects_unknown_source() -> None:
    assert main(["refunds", "--source", "nope.md"]) == 2
