from helpdesk.answer import answer_question
from helpdesk.llm import LLM, Settings
from helpdesk.memory import Conversation
from helpdesk.retrieval import load_chunks


def fake() -> LLM:
    return LLM(Settings(model="fake", base_url=None, api_key="x", mock=True))


def test_answer_uses_the_notes() -> None:
    answer, sources = answer_question("When do password reset links expire?", fake(), load_chunks())
    assert "30 minutes" in answer.answer and sources


def test_unknown_question_does_not_call_the_model() -> None:
    llm = fake()
    answer, sources = answer_question("zebra migration", llm, load_chunks())
    assert answer.answer == "I don't know." and sources == [] and llm.input_tokens == 0


def test_conversation_remembers() -> None:
    chat = Conversation(fake())
    chat.ask("My name is Ada")
    assert "Ada" in chat.ask("What is my name?")


def test_conversation_is_trimmed() -> None:
    chat = Conversation(fake(), max_messages=2)
    chat.ask("My name is Ada")
    chat.ask("hello")
    assert len(chat.history) == 2 and "Ada" not in chat.ask("What is my name?")
