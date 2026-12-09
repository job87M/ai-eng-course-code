"""Step 2: the model is stateless. Memory is history that YOU send again."""
import sys

from common import MODEL, get_client, save

client = get_client()
history: list[dict] = []


def chat(message: str) -> str:
    # TODO: append the user message to history, send the WHOLE history as input,
    #       append the assistant's reply to history, and return the reply.
    raise SystemExit("TODO: finish chat() in step2_memory.py")


if "--chat" in sys.argv:
    while (q := input("You: ").strip()).lower() not in {"quit", "exit", "q"}:
        print("Model:", chat(q))
    raise SystemExit

without_history = client.responses.create(model=MODEL, input="What is my name?").output_text
chat("Hi! My name is Ada.")
with_history = chat("What is my name?")
print("Without history:", without_history)
print("With history:   ", with_history)
save("step2.json", {"without_history": without_history, "with_history": with_history, "messages": len(history)})
