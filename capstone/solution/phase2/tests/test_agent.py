from helpdesk.agent import run_agent
from helpdesk.llm import LLM, Settings
from helpdesk.tools import calculator, run_tool


def fake() -> LLM:
    return LLM(Settings(model="fake", base_url=None, api_key="x", mock=True))


def test_agent_calculates() -> None:
    assert "731" in run_agent("What is 17 * 43?", fake()).answer


def test_calculator_refuses_code() -> None:
    assert calculator("__import__('os')").startswith("Error:")
    assert calculator("9**9**9").startswith("Error:")


def test_unknown_tool_is_text_not_a_crash() -> None:
    assert run_tool("delete_files", "{}").startswith("Error:")


def test_step_limit() -> None:
    assert run_agent("What is 2 + 2?", fake(), max_steps=1).stopped_by_limit
