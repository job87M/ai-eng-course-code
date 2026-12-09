from notesbot.answer import answer_question
from notesbot.store import load_chunks, retrieve


def test_loads_chunks() -> None:
    assert len(load_chunks()) == 6


def test_retrieves_the_right_chunk() -> None:
    best = retrieve("deleted accounts restored", load_chunks())[0]
    assert "21 days" in best["text"]


def test_answer_names_its_source() -> None:
    assert "support.md" in str(answer_question("deleted accounts restored", load_chunks())["sources"])
