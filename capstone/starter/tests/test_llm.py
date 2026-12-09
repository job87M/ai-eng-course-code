from helpdesk.llm import LLM, Settings


def test_fake_model_counts_tokens() -> None:
    llm = LLM(Settings(model="fake", base_url=None, api_key="x", mock=True))
    assert llm.chat([{"role": "user", "content": "hello"}]).text
    assert llm.input_tokens > 0
