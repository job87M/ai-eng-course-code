"""The command line. Hosted or local is a setting, not a code change (Lab 4)."""
import argparse

from helpdesk.agent import run_agent
from helpdesk.answer import answer_question
from helpdesk.evaluate import evaluate, load_golden
from helpdesk.llm import LLM, Settings
from helpdesk.memory import Conversation
from helpdesk.retrieval import load_chunks


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="helpdesk")
    parser.add_argument("--model")
    parser.add_argument("--base-url")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("ask").add_argument("question")
    commands.add_parser("agent").add_argument("task")
    commands.add_parser("chat")
    score = commands.add_parser("eval")
    score.add_argument("--price-in", type=float, default=0.0)
    score.add_argument("--price-out", type=float, default=0.0)
    args = parser.parse_args(argv)

    llm = LLM(Settings.from_env(args.model, args.base_url))
    print(f"model={llm.settings.model} base_url={llm.settings.base_url or 'openai'} mock={llm.settings.mock}")
    if args.command == "ask":
        answer, sources = answer_question(args.question, llm, load_chunks())
        print(f"{answer.answer}\nconfidence: {answer.confidence} | chunks used: {len(sources)}")
    elif args.command == "agent":
        result = run_agent(args.task, llm)
        for call in result.tool_calls:
            print(f"tool: {call['name']}({call['arguments']})")
        print(result.answer)
    elif args.command == "chat":
        conversation = Conversation(llm)
        while (text := input("You: ").strip()).lower() not in {"quit", "exit", "q"}:
            print("Assistant:", conversation.ask(text))
    else:
        r = evaluate(llm, load_golden(), args.price_in, args.price_out)
        print(f"accuracy: {r['accuracy']:.2f} (closed-book baseline {r['baseline_accuracy']:.2f}, n={r['n']})")
        print(f"tokens: {r['input_tokens']} in, {r['output_tokens']} out | ${r['cost_per_1000']:.4f} per 1,000")
        print(f"avg seconds: {r['avg_seconds']:.2f} | wrong ids: {r['wrong']}")
    return 0
