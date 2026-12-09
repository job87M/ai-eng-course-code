"""Check Lab 2A. From the lab folder: python check.py [starter|solution]"""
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
    maths, clock = s1["maths"], s1["time"]
    need(any(c["name"] == "calculator" and c["result"] == "731" for c in maths["calls"]), "the agent used the calculator and got 731")
    need("731" in maths["answer"].replace(",", ""), "the final answer states 731")
    need(any(c["name"] == "get_current_time" for c in clock["calls"]), "the agent used the clock tool")
    need(2 <= maths["steps"] <= 5, "the loop ran more than once and stayed within the step limit")
s2 = load("step2.json")
if s2:
    for name, result in s2.items():
        need(result.startswith("Error:"), f"attack '{name}' was refused with an Error string")
done()
