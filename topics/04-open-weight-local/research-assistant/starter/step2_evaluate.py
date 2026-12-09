"""Step 2: validity, accuracy and speed of the assistant on each local model."""
from assistant import ask
from common import BASE_URL, MODELS, QUESTIONS, save

rows = []
for m in MODELS:
    replies = [(q, *ask(q["question"], m["tag"])) for q in QUESTIONS]
    seconds = round(sum(s for _, _, s in replies) / len(replies), 2)
    # TODO: valid = share with a validated answer; accuracy = share whose .answer contains must_contain
    valid, accuracy = 0.0, 0.0
    rows.append({"model": m["tag"], "valid": valid, "accuracy": accuracy, "avg_seconds": seconds})
    print(f"{m['tag']:20} valid={valid:.2f} acc={accuracy:.2f} {seconds}s")

# TODO: pick a row; quote its accuracy (2 decimals) and avg_seconds, and say when you would use a hosted model.
pick, recommendation = None, ""
save("step2.json", {"base_url": BASE_URL, "rows": rows, "pick": pick, "recommendation": recommendation})
