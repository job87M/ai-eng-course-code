"""Step 1: how much memory should each model need?"""
from common import MODELS, save


def estimate_gb(params_b: float, bits: int, overhead_gb: float = 0.5) -> float:
    return params_b * bits / 8 + overhead_gb


rows = [{**m, "estimate_gb": round(estimate_gb(m["params_b"], m["bits"]), 2)} for m in MODELS]
for r in rows:
    print(f"{r['tag']:20} about {r['estimate_gb']} GB")
save("step1.json", {"rows": rows})
