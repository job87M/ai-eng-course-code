"""Run once after setup: python setup/verify.py"""
import os, sys

def main() -> int:
    ok = True
    for mod in ("openai", "pydantic", "tiktoken", "dotenv", "langchain", "langchain_openai", "matplotlib", "mcp", "langgraph"):
        try:
            __import__(mod)
            print(f"[ok]   import {mod}")
        except ImportError:
            print(f"[FAIL] import {mod}  ->  pip install -r setup/requirements.txt")
            ok = False
    if sys.version_info < (3, 11):
        print(f"[FAIL] Python {sys.version.split()[0]} is too old, need 3.11+")
        ok = False
    from dotenv import load_dotenv
    load_dotenv()
    if os.getenv("OPENAI_API_KEY"):
        print("[ok]   OPENAI_API_KEY is set")
    else:
        print("[warn] OPENAI_API_KEY not set. Labs still run with LAB_MOCK=1 (fake model).")
    if os.getenv("OPENROUTER_API_KEY"):
        print("[ok]   OPENROUTER_API_KEY is set")
    else:
        print("[warn] OPENROUTER_API_KEY not set (needed from Topic 3). LAB_MOCK=1 still works.")
    print("Setup looks good." if ok else "Fix the failures above.")
    return 0 if ok else 1

if __name__ == "__main__":
    raise SystemExit(main())
