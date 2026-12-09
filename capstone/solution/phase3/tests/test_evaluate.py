from helpdesk.evaluate import evaluate, load_golden
from helpdesk.llm import LLM, Settings


def test_retrieval_beats_closed_book() -> None:
    llm = LLM(Settings(model="fake", base_url=None, api_key="x", mock=True))
    report = evaluate(llm, load_golden(), price_in=1.0, price_out=2.0)
    assert report["accuracy"] > report["baseline_accuracy"]
    assert report["cost_per_1000"] > 0
