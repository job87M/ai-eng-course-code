"""Bonus: a web GUI. It only calls the modules you already built and adds no logic of its own.

    python -m helpdesk.gui
"""
from typing import Any

import gradio as gr

from helpdesk.agent import run_agent
from helpdesk.answer import answer_question
from helpdesk.evaluate import evaluate, load_golden
from helpdesk.llm import LLM, Settings
from helpdesk.memory import Conversation
from helpdesk.retrieval import load_chunks


def new_llm() -> LLM:
    return LLM(Settings.from_env())  # one per request, so token counts do not mix between users


def ask(question: str) -> str:
    if not question.strip():
        return "Type a question first."
    try:
        answer, sources = answer_question(question, new_llm(), load_chunks())
    except Exception as e:  # show the failure, for example a model server that is not running
        return f"Error: {e}"
    notes = "\n\n".join(sources) or "none"
    return f"{answer.answer}\n\nConfidence: {answer.confidence}\n\nNotes used:\n{notes}"


def agent(task: str) -> str:
    if not task.strip():
        return "Type a task first."
    try:
        result = run_agent(task, new_llm())
    except Exception as e:
        return f"Error: {e}"
    calls = "\n".join(f"{c['name']}({c['arguments']}) -> {c['result']}" for c in result.tool_calls)
    limit = "\n\nStopped at the step limit." if result.stopped_by_limit else ""
    return f"{result.answer}\n\nTool calls:\n{calls or 'none'}{limit}"


def chat(message: str, history: list[dict[str, Any]]) -> tuple[list[dict[str, Any]], str]:
    """Returns the new history and an empty string to clear the text box. History is per browser session."""
    if not message.strip():
        return history, ""
    conversation = Conversation(new_llm())
    conversation.history = list(history)
    try:
        conversation.ask(message)
    except Exception as e:
        failed = [{"role": "user", "content": message}, {"role": "assistant", "content": f"Error: {e}"}]
        return [*history, *failed], ""
    return conversation.history, ""


def score() -> str:
    try:
        r = evaluate(new_llm(), load_golden())
    except Exception as e:
        return f"Error: {e}"
    return (f"accuracy: {r['accuracy']:.2f} (closed-book baseline {r['baseline_accuracy']:.2f}, n={r['n']})\n"
            f"tokens: {r['input_tokens']} in, {r['output_tokens']} out\n"
            f"avg seconds: {r['avg_seconds']:.2f}\nwrong ids: {r['wrong']}")


def build_app() -> gr.Blocks:
    settings = Settings.from_env()
    mode = " (fake model)" if settings.mock else ""
    app = gr.Blocks(title="helpdesk")
    with app:
        gr.Markdown(f"# helpdesk\nModel: `{settings.model}`{mode}")
        with gr.Tab("Ask"):
            question = gr.Textbox(label="Question about the team's notes")
            answer_box = gr.Textbox(label="Answer", lines=8)
            question.submit(ask, question, answer_box)
            gr.Button("Ask", variant="primary").click(ask, question, answer_box)
        with gr.Tab("Agent"):
            task = gr.Textbox(label="Task", placeholder="What is 17 * 43?")
            result_box = gr.Textbox(label="Result and tool calls", lines=8)
            task.submit(agent, task, result_box)
            gr.Button("Run", variant="primary").click(agent, task, result_box)
        with gr.Tab("Chat"):
            window = gr.Chatbot(label="Remembers the last 6 messages")
            message = gr.Textbox(label="Message")
            # The Chatbot is only the display. The State holds the plain history sent to the model.
            history = gr.State([])
            message.submit(chat, [message, history], [history, message]).then(lambda h: h, history, window)
        with gr.Tab("Evaluate"):
            report = gr.Textbox(label="Golden set report", lines=5)
            gr.Button("Run the evaluation").click(score, None, report)
    return app


if __name__ == "__main__":
    build_app().launch(server_name="127.0.0.1", inbrowser=True)  # this machine only: there is no login
