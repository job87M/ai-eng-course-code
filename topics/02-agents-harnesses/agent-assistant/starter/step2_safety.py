"""Step 2: attack your own tools. No model needed: this is what a bad tool request would do."""
from common import save
from tools import run_tool

ATTACKS = {
    "code": ("calculator", '{"expression": "__import__(\'os\').getcwd()"}'),
    "power": ("calculator", '{"expression": "9**9**9"}'),
    "unknown_tool": ("delete_files", "{}"),
    "bad_args": ("calculator", '{"wrong": 1}'),
    "bad_json": ("calculator", "{not json"),
}

results = {name: run_tool(*attack) for name, attack in ATTACKS.items()}
for name, result in results.items():
    print(f"{name}: {result}")
save("step2.json", results)
