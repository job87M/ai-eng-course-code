# helpdesk: working rules

- Tests: `python -m pytest -q`. Full check: `python scripts/verify.py`. Run: `python -m helpdesk ask "question"`.
- Run the full check before saying a task is done.
- Add a test for every behaviour change. No new dependencies.
- Do not edit `helpdesk/llm.py` or `data/`.
- Commit after each phase with a message starting `Phase N:`.
- Module layout: [docs/architecture.md](docs/architecture.md).
