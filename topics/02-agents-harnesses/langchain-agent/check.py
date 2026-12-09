"""Check Lab 2B. From the lab folder: python check.py [starter|solution]"""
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
    need(bool(s1.get("answer", "").strip()), "the chain returned text")
s2 = load("step2.json")
if s2:
    need("multiply" in s2["maths"]["calls"], "the agent called multiply")
    need("731" in s2["maths"]["answer"].replace(",", ""), "the agent answered 731")
    need("get_current_time" in s2["time"]["calls"], "the agent called the clock")
s3 = load("step3.json")
if s3:
    a, b, d = s3["single_tokens"], s3["agent_tokens"], s3["decision"]
    need(a > 0 and b > 0, "both approaches were measured")
    need(len(d.split()) >= 15 and str(a) in d and str(b) in d, f"your decision cites both token counts ({a} and {b})")
done()
