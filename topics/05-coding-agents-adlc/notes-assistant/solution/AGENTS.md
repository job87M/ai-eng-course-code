# notesbot: working rules

- Tests: `python -m pytest -q`. Full check: `python scripts/verify.py`. Run: `python -m notesbot "question"`.
- Run the full check before saying a task is done.
- Add a test for every behaviour change. No new dependencies.
- Commit after each phase with a message starting `Phase N:`.
- Module layout: [docs/architecture.md](docs/architecture.md).
