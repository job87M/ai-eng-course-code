import pytest

pytest.importorskip("gradio")

from helpdesk import gui  # noqa: E402


@pytest.fixture(autouse=True)
def fake_model(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("LLM_MOCK", "1")


def test_ask_shows_the_answer_and_notes() -> None:
    assert "30 minutes" in gui.ask("When do password reset links expire?")


def test_chat_keeps_history_per_call() -> None:
    history, box = gui.chat("My name is Ada", [])
    history, box = gui.chat("What is my name?", history)
    assert "Ada" in history[-1]["content"] and box == ""
