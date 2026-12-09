"""Step 1: the original hello-ai (a greeting from .env), then your first model call."""
from common import GREETING, MODEL, get_client, save

print(GREETING + "!")
client = get_client()
# TODO: call client.responses.create(model=MODEL, input=...), asking the model to reply to GREETING
response = None
if response is None:
    raise SystemExit("TODO: make the call in step1_hello.py")

print(response.output_text)
save("step1.json", {"greeting": GREETING, "reply": response.output_text})
