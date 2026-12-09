# Course 1 code labs

The projects from `course-code/` (01 to 05), adapted to the [Course 1](../course1/README.md) topics and lab format. Each lab has `LAB.md`, `starter/`, `check.py` and `solution/`. The originals are unchanged.

| Order | Lab | Course 1 topic | Adapted from | Needs |
|---|---|---|---|---|
| 1 | [Hello, AI](topics/01-llms/hello-ai/LAB.md) | 1: LLMs | `01_hello-ai`, extended | OpenAI key |
| 2A | [Agent assistant](topics/02-agents-harnesses/agent-assistant/LAB.md) | 2: Agents and harnesses | `04_agent-assistant` | OpenAI key |
| 2B | [LangChain agent](topics/02-agents-harnesses/langchain-agent/LAB.md) | 2: Agents and harnesses | `05_langchain-appendix` | OpenAI key |
| 3 | [RAG evaluation](topics/03-model-selection-cost/rag-eval/LAB.md) | 3: Model selection and cost | `03_rag-assistant` | OpenAI and OpenRouter keys |
| 4 | [Research assistant](topics/04-open-weight-local/research-assistant/LAB.md) | 4: Open-weight and local models | `02_research-assistant` | Ollama |
| 5 | [Notes assistant](topics/05-coding-agents-adlc/notes-assistant/LAB.md) | 5: Coding agents and the ADLC | the RAG app, cut down | a coding agent, git |

Use the shared [setup](../setup/README.md); there are no new packages. Keys go in `aCourses/.env`. Labs 1 to 4 also run offline with `LAB_MOCK=1` (invented answers and numbers).

After the labs, an optional [capstone](capstone/README.md) joins all five into one small service.

## What changed from course-code
- The hello script now goes on to model calls, memory, tokens and structured output; Rich is dropped.
- One shared environment and `.env`, instead of a `uv` project per folder.
- Each lab has TODOs, a checker and a reference solution.
- `eval()` calculator replaced by one that allows only arithmetic.
- `langchain-classic` agent replaced by `create_agent`.
- Chroma, Gradio and FastAPI dropped from the RAG app; retrieval is plain Python.
- Research assistant answers are validated, retried once, and compared across local models.
