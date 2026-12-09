"""Check Lab 4. From the lab folder: python check.py [starter|solution]"""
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
    need(all(abs(r["estimate_gb"] - (r["params_b"] * r["bits"] / 8 + 0.5)) < 0.01 for r in s1["rows"]), "estimates follow the memory formula")
sys.path.insert(0, str(folder))
try:
    from assistant import ResearchAnswer

    good = {"rationale": "r", "answer": "a", "confidence": "high", "sources_hint": "s"}
    ResearchAnswer.model_validate(good)
    try:
        ResearchAnswer.model_validate({**good, "confidence": "certain"})
        rejects = False
    except ValueError:
        rejects = True
    need(list(ResearchAnswer.model_fields) == list(good), "ResearchAnswer has the four fields, rationale first")
    need(rejects, "an unknown confidence value is rejected")
except Exception as e:
    need(False, f"assistant.py imports and validates ({e})")
s2 = load("step2.json")
if s2:
    rows, pick, text = s2["rows"], s2.get("pick"), s2.get("recommendation", "")
    need(len(rows) >= 2, "at least 2 local models were compared")
    need(max(r["valid"] for r in rows) >= 0.75, "at least one model returns valid JSON 75% of the time or more")
    need(max(r["accuracy"] for r in rows) >= 0.5, "at least one model answers half the questions or more")
    need(bool(pick) and f"{pick['accuracy']:.2f}" in text and str(pick["avg_seconds"]) in text,
         "the recommendation quotes your pick's accuracy and speed")
done()
