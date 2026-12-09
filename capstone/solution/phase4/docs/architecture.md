# Architecture

- `llm.py`: the only place that talks to a model.
- `retrieval.py`, `answer.py`: answers from the notes.
- `memory.py`: chat history with a budget.
- `tools.py`, `agent.py`: the tool loop.
- `evaluate.py`: score and cost.
- `cli.py`: the command line.
