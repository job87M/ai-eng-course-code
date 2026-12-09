"""Check Lab 1. From the lab folder: python check.py [starter|solution]"""
import json
import sys
from pathlib import Path

folder = Path(__file__).resolve().parent / (sys.argv[1] if len(sys.argv) > 1 else "starter")
out = folder / "output"
failures = []


def need(cond, msg):
    print(("[pass] " if cond else "[FAIL] ") + msg)
    if not cond:
        failures.append(msg)


def load(name):
    p = out / name
    need(p.exists(), f"output/{name} exists (run its step script first)")
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


def done():
    if failures:
        print(f"\n{len(failures)} problem(s). Fix them and re-run the step scripts.")
        sys.exit(1)
    print("\nAll checks passed. Now do the reflection questions in LAB.md.")

s1 = load("step1.json")
if s1:
    need(bool(s1.get("greeting")) and bool(s1.get("reply", "").strip()), "the greeting loaded and the model replied")
s2 = load("step2.json")
if s2:
    need("ada" not in s2["without_history"].lower(), "without history, the model does not know the name")
    need("ada" in s2["with_history"].lower(), "with history, the model knows the name is Ada")
    need(s2["messages"] == 4, "history holds both user messages and both replies")
s3 = load("step3.json")
if s3:
    t, a = s3["tiktoken_count"], s3["api_input_tokens"]
    need(5 <= t <= 60 and abs(a - t) <= max(20, 0.5 * t), f"your token count ({t}) is close to the API's ({a})")
s4 = load("step4.json")
if s4:
    need(s4["fields"] == ["rationale", "category"], "rationale comes before category")
    need(s4["category"] == "billing" and bool(s4["rationale"]), "the double charge is classified as billing, with a reason")
done()
