"""Check Lab 3. From the lab folder: python check.py [starter|solution]"""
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
    rows, best = s1["rows"], s1["best"]
    need(len(rows) >= 3, "at least 3 chunk settings were compared")
    top = max(r["hit_rate"] for r in rows)
    need(top > 0 and best["hit_rate"] == top, f"you picked a setting with the best hit rate ({top:.2f})")
    need(best["context_chars"] == min(r["context_chars"] for r in rows if r["hit_rate"] == top), "ties are broken by the smaller context")
s2 = load("step2.json")
if s1 and s2:
    rows, n = s2["rows"], s1["questions"]
    prices = {m["slug"]: m for m in json.loads((folder / "models.json").read_text(encoding="utf-8"))["models"]}
    need(len({r["model"] for r in rows}) >= 2, "at least 2 models were compared")
    costs_ok = all(
        r["model"] in prices and r["cost_per_1000"] > 0 and
        abs(r["cost_per_1000"] - (r["input_tokens"] * prices[r["model"]]["price_in"] + r["output_tokens"] * prices[r["model"]]["price_out"]) / 1e6 / n * 1000) < 1e-6
        for r in rows)
    need(costs_ok, "costs equal tokens times price")
    best_rag = max(r["accuracy"] for r in rows if r["mode"] == "rag")
    base = max(r["accuracy"] for r in rows if r["mode"] == "closed_book")
    need(best_rag > base, f"retrieval beats the closed-book baseline ({best_rag:.2f} vs {base:.2f})")
    pick, text = s2.get("pick"), s2.get("recommendation", "")
    need(bool(pick) and f"{pick['accuracy']:.2f}" in text and f"{pick['cost_per_1000']:.4f}" in text,
         "the recommendation quotes your pick's accuracy and cost")
done()
