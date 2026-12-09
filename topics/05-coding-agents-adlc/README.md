# Topic 5: Coding agents and the ADLC

*Last verified: 2026-11-25. Coding agents change monthly. Commands, menu names, model names and free offers below were right when written; check each tool's own docs if something differs.*

## 1. Why this matters

Everything in the first four topics comes together here. A **coding agent** is the agent from Topic 2 (a model, tools and a loop) pointed at a code repository, with tools to read files, edit them, run commands and commit. It is also the tool a working AI engineer uses all day. Used well, it multiplies what one person can ship. Used carelessly, it produces confident, untested code that you are still accountable for. This topic is about being **the boss**: giving the agent clear instructions and guardrails, checking its work with evidence, and building the habits (and the automated checks) that make agent-written code safe to ship. It ends the week by naming the role this prepares you for: the forward deployed engineer.

## 2. Learning outcomes

After this topic you can:

1. Choose a form of coding agent (IDE, extension or terminal) and explain which part is the harness and which is the model.
2. Write a short `AGENTS.md` that uses progressive disclosure.
3. Run a coding agent with a phased plan, success criteria, frequent commits and `/clear` between phases.
4. Pick a permission mode for a task and say why it is safe.
5. Add an MCP server (Playwright) so the agent can check its own work in a browser.
6. Harden a project with a linter, type check and tests wired into a hook, so the agent cannot finish with failures.
7. Review an agent's diff and name what it got wrong.
8. Describe the FDE role: the three disciplines and the two kinds of experience.

## 3. Prerequisites

- **Topic 2:** an agent is a model plus a harness, and permissions, observability and human approval belong to the harness. Everything here is that idea applied to code.
- **Topic 3:** measure before you trust. Here the measuring is tests.
- Setup: Python 3.11+ and `git`. Re-run the install (it adds `pytest`, `ruff` and `mypy`). Node.js is needed for the Playwright MCP step.
- **A coding agent.** Either **Claude Code** (a Claude subscription or API credit) or **OpenCode** (free route, see 4.2). The lab works with either; the automated hook check is built for Claude Code, and there is a script route for OpenCode.
- No earlier lab output is needed, but the lab repo uses the same 36 support tickets you have been using since Topic 1.

## 4. Key concepts

### 4.1 Three forms of coding agent

**Definition.** The same idea comes in three shapes:

| Form | What it is | Examples |
|------|-----------|----------|
| **IDE** | A whole code editor built around an agent | Cursor |
| **Extension** | An add-on inside an editor you already use | GitHub Copilot |
| **Terminal** | An agent that runs in your command line, next to your tools | Claude Code, Codex, OpenCode |

**Analogy.** A power tool can be a bench machine (IDE), an attachment for a tool you own (extension) or a handheld you carry anywhere (terminal).

**Why the terminal form is used in this course.** It works on any project and any editor, it can run your tests, git and scripts directly, and it is easy to script. The skills transfer to the other two.

**Common mistake.** Choosing a form because of a demo. Choose by where you work and what the agent needs to run.

### 4.2 Harness and model, and the free route

**Definition.** Topic 2 said Agent = Model + Harness. A coding agent is exactly that. **Claude Code** is the **harness**: it supplies the loop, the file and shell tools, permissions, hooks and context management. **Claude Opus 5.5** (or another model you select) is the **model** inside it. You can often swap the model without changing the harness, and a better harness can make a weaker model more useful.

**Why it matters.** When the agent does something wrong, ask which half is at fault. Did the model misunderstand (try clearer instructions or a stronger model)? Or did the harness let it do something it should not have, or hide information it needed (change permissions, add a check, improve the context)? Most fixes are harness fixes.

**The free route.** **OpenCode** is an open-source terminal coding agent that works with many model providers. **OpenCode Zen** is its curated model service; it has offered some models at no cost. Free offers change, so check opencode.ai for what is free today. Cost then is not a barrier, and everything in this lab can be done with OpenCode.

**Analogy.** A race car and its driver. A great driver in a poor car loses; so does a poor driver in a great car.

**Common mistake.** Blaming the model for every failure, or assuming the most expensive model removes the need for checks.

### 4.3 Be the boss

**Definition.** You are accountable for what ships, not the agent. Treat it like a fast, tireless, overconfident junior colleague: give clear tasks, expect it to be wrong sometimes, and ask hard questions.

**What that looks like.**
- *Ask for evidence:* "Show me the test that proves this." "What did you run?" "What did you not check?"
- *Question the plan before the code:* "What could go wrong with this approach?" "What is the simplest version?"
- *Do not accept "done"*: ask for the command output.
- *Keep scope tight:* agents love to add extras. Say what is out of scope.

**Analogy.** A site manager who signs off the building. The contractors do the work, but the manager's name is on the certificate.

**Common mistake.** Treating confident language as correctness. Agents write "I have fixed the bug" whether or not they have.

### 4.4 AGENTS.md: short, with links to detail

**Definition.** `AGENTS.md` is a plain Markdown file at the root of a repo that tells any coding agent what it needs to know: how to build and test, the rules, and where to find more. Claude Code reads `CLAUDE.md`; a one-line `CLAUDE.md` containing `@AGENTS.md` makes it read the same file.

**Progressive disclosure.** Keep the file **short** (a screen or two) because it is loaded into the context on every run, and every line competes with the task. Put the always-needed rules inside, and put detail in other files that the agent opens **only when relevant**, linked from `AGENTS.md` ("Testing conventions: docs/testing.md").

```markdown
## Commands
- Test: `python -m pytest -q`
- Full check: `python scripts/verify.py`
## Rules
- Run the full check before saying a task is done.
## More detail (read when needed)
- Layout: [docs/architecture.md](docs/architecture.md)
```

**Analogy.** A new starter's one-page welcome sheet that points to the handbook, instead of handing them the whole handbook on day one.

**Common mistake.** A 500-line `AGENTS.md` of every preference you have ever had. The agent follows less of it, and it costs tokens on every call (Topic 3).

### 4.5 Working practices

**`/clear` often.** Context fills up and gets noisy (Topic 2's context engineering). Between unrelated pieces of work, clear it so the agent starts fresh with only `AGENTS.md` and what it reads.

**A plan in phases, with success criteria.** Before code, ask for a plan: small phases, each ending in something you can check ("Phase 1 is done when `filter_tickets` exists and these tests pass"). Review and edit the plan, then approve it.

**Frequent commits.** Commit after each phase that works. A commit is a save point: if phase three goes wrong you throw it away and keep phases one and two.

**The repo is the memory.** After `/clear` the agent remembers nothing but what is on disk. So write down decisions in files (`AGENTS.md`, `docs/`, the plan, commit messages). Tests are the best memory of all: they remember what the code must do.

**Analogy.** A climber placing anchors. Each phase is an anchor; a fall costs you one pitch, not the mountain.

**Common mistake.** One giant session, one giant request, one giant commit at the end. When it breaks you cannot tell where.

### 4.6 Permission modes

**Definition.** A coding agent can read, edit and run commands on your computer. A **permission mode** sets how much it may do without asking. In Claude Code the modes are:

| Mode | The agent may... | Use it when |
|------|------------------|-------------|
| **Manual** (default) | Do nothing risky without asking you first | You are learning, or the task is sensitive |
| **Accept edits** | Edit files freely; still asks before running commands | You trust the plan and will review the diff |
| **Plan** | Only read and plan. It cannot change anything | Start of every non-trivial task |
| **Auto** | Act on its own, with a safety layer that blocks clearly risky steps | A well-tested project, with your checks in place |
| **Bypass** | Do anything with no prompts | Only inside a disposable sandbox or container, never on a machine with data you care about |

**Analogy.** A new employee's access: first week, they ask before everything; later they work on their own; nobody gets the master key to the building on day one.

**Rule of thumb.** The more autonomy, the more you need the checks of 4.9 (tests, hooks) and a way to undo (git). Autonomy without guardrails is how an agent deletes the wrong folder.

**Common mistake.** Reaching for bypass because the prompts are annoying. Fix the prompts (allow specific safe commands) instead.

### 4.7 MCP: using someone else's tools

**Definition.** The **Model Context Protocol (MCP)** is a standard way to plug a tool server into an agent, so you do not write the tools yourself. The agent discovers the server's tools and calls them, as in Topic 2's tool calling, but the tools live in a separate program someone else maintains.

**Example: Playwright.** The Playwright MCP server lets an agent control a real browser: open a page, click, read what is on screen. The agent can then start your app and *check its own work* instead of guessing.

```json
{ "mcpServers": { "playwright": { "command": "npx", "args": ["@playwright/mcp@latest"] } } }
```

**Analogy.** USB for tools. Any device that follows the standard plugs into any computer.

**Safety.** An MCP server is code running on your machine, and its tool outputs enter the agent's context (Topic 2: outputs are untrusted text). Use servers from sources you trust, and keep the agent's permissions tight.

**Common mistake.** Installing many MCP servers "just in case". Each adds tool descriptions to the context. Add what the task needs.

### 4.8 The ADLC

**Definition.** The **ADLC** is the agent development lifecycle: the practice of building software when agents are part of the process. It covers two things that use the same habits:
1. **Building code *with* agents:** this lab (a coding agent writes your app).
2. **Building *agents*:** Topic 2 (you wrote one).

It is a loop like the older software lifecycle: plan, build, test, review, ship, observe, improve. What changes is that a non-human does much of the typing, so the *checks* and the *humans* carry more weight.

**Analogy.** Moving from hand-building cars to running a factory with robots. You do less welding and far more quality control.

**Common mistake.** Skipping the lifecycle because the agent is fast. Speed makes bad code arrive faster.

### 4.9 Harness, Harden, Humans

**Definition.** Three pillars for doing the ADLC safely.

| Pillar | Question | In this lab |
|--------|----------|-------------|
| **Harness** | Does the agent have a good platform? | `AGENTS.md`, permission mode, MCP, `/clear`, plan mode |
| **Harden** | Do automated checks catch its mistakes? | `ruff` (lint), `mypy` (types), `pytest` (tests), a **hook** that runs them |
| **Humans** | Are accountable people in the loop? | You approve the plan, read the diff, own the commit |

**Hooks.** A **hook** is a command the harness runs automatically at a point in the agent's life. In Claude Code a `Stop` hook runs when the agent thinks it is finished. If your command exits with code **2**, the agent is **blocked from stopping** and your command's error output goes back to it. So "run lint, types and tests, and exit 2 if any fail" means the agent *cannot* finish with failing checks. This is Topic 2's lesson again: the rule is enforced by code, not requested in the prompt.

```json
{ "hooks": { "Stop": [ { "hooks": [ { "type": "command",
    "command": "python \"$CLAUDE_PROJECT_DIR/scripts/verify.py\"" } ] } ] } }
```

(Without Claude Code, the same gate works as a script the agent is told to run, with you running it before every commit.)

**Analogy.** A factory line: the robots (harness) do the work, the inspection station (harden) rejects bad parts automatically, and a named person (humans) signs off the shipment.

**Common mistake.** A gate with no teeth, or one so noisy people disable it. Keep it fast and meaningful. Also guard against loops: the lab's script exits 0 if the harness says it has already blocked once.

### 4.10 Review the code, even when tests pass

**Definition.** Passing tests tell you the code does what the tests check. They do not tell you the tests check the right things, or that the code is safe, readable and in scope. A human reads the diff.

**What to look for.**
- *Security:* user input put into HTML or SQL without escaping; secrets in code.
- *Weak tests:* tests that cannot fail, check implementation details or were edited to pass.
- *Scope creep:* changes nobody asked for.
- *Over-engineering:* a framework where ten lines would do.
- *Silent changes:* deleted tests, loosened types, disabled lint rules.

**How.** Read `git diff` for each phase, ask the agent to explain anything you do not follow, and write down what you would change. The lab's `REVIEW.md` makes you do it.

**Analogy.** An editor reading a draft. The spell-checker (tests) passes it; the editor still finds the paragraph that is wrong.

**Common mistake.** Reading only the summary the agent writes. The summary describes what it meant to do.

### 4.11 The FDE role

**Definition.** A **forward deployed engineer (FDE)** is a customer-facing AI engineer: they work with a customer on the customer's real problem, build and deploy a working solution, and stay with it. It is what we used to call an AI solutions architect.

**Three disciplines** (you need all three, in different amounts at different times):

| Discipline | What it is | This week |
|-----------|------------|-----------|
| **AI Engineering** | Building with models and agents | Topics 1, 2 and 5 |
| **AI Architecture** | Choosing models, structure, cost and risk | Topics 3 and 4 |
| **Forward Deployed Engineering** | Working inside the customer's context to deliver | The brief in the challenge |

**Two kinds of experience** that make someone good at it:
1. **Solving business problems:** finding the customer's real need, setting success measures and accepting trade-offs.
2. **Delivering to customers:** shipping, handling security reviews, training users and supporting the result in the field.

**Analogy.** A doctor who visits the patient's home: expert knowledge, plus the judgement to fit the treatment to that household.

**How the week maps.** You can call a model (1), build an agent with a harness (2), choose a model on evidence and price it (3), decide local versus hosted (4) and direct a coding agent responsibly (5). An FDE does all of it for a particular customer, and explains the trade-offs in plain words. The challenge is to write that explanation.

**Common mistake.** Thinking the job is only the technology. Most failures in the field are about the problem, the data, the people or the process.

## 5. Worked example: adding a filter to a small web app

Starting point: `ticketdesk`, a tiny app that lists 36 support tickets on a web page. Goal: let users filter by category and by text, show how many tickets match, and reject unknown categories with HTTP 400.

1. **Prepare the repo.** `git init`, commit the starter. Create `AGENTS.md` (19 lines): commands, five rules, two links.
2. **Plan mode.** Start the agent in plan mode: "Plan this feature in three phases with success criteria. Do not write code." It proposes: Phase 1 `filter_tickets` in `store.py`, Phase 2 the form and count in `web.py`, Phase 3 hardening. You edit Phase 2 to add the 400 response, then approve.
3. **Phase 1.** Switch to accept-edits. The agent writes `filter_tickets` and five tests. It runs `pytest`: green. You read the diff and commit `Phase 1: filter_tickets ...`. Then `/clear`.
4. **Phase 2.** The agent reads `AGENTS.md` and `docs/architecture.md` (fresh context), adds the filter form, the "N tickets" count and the 400. You commit `Phase 2: ...`. `/clear`.
5. **Look at it for real.** With the Playwright MCP server configured, the agent starts the server, opens the page, selects "bug" and reports what it sees: "10 tickets shown." It was not just trusting its tests.
6. **Phase 3: harden.** Add `ruff` and `mypy` config, a `scripts/verify.py` that runs lint, types and tests and exits 2 on failure, and a `Stop` hook that runs it. Prove it: add a failing test and watch the agent get blocked with the error.
7. **Review.** Read the whole diff. You find the first draft interpolated the search text into the HTML without escaping (a security hole), an empty category string raised an error when "All" was selected, and two tests checked HTML attribute order. You write these in `REVIEW.md`, have them fixed, and commit.

Five decisions made it work: a short instructions file, a plan you approved, small commits, a gate that cannot be skipped, and a human who read the diff.

## 6. Glossary

| Term | Meaning |
|------|---------|
| Coding agent | An agent whose tools read, edit and run code in a repository. |
| IDE / extension / terminal | The three forms of coding agent. |
| Harness vs model | The code around the model, and the model inside it. |
| Be the boss | You are accountable: demand evidence, do not accept "done". |
| `AGENTS.md` | A short file telling agents how to work in a repo. |
| Progressive disclosure | Short instructions up front; detail in linked files read when needed. |
| `/clear` | Reset the agent's context between pieces of work. |
| Phase | A small step of a plan, ending in something checkable. |
| Success criteria | The specific checks that say a phase is done. |
| Permission mode | How much the agent may do without asking. |
| MCP | Model Context Protocol: a standard for plugging tool servers into agents. |
| Playwright | A tool (and MCP server) that controls a real browser. |
| ADLC | Agent development lifecycle: building with and building agents. |
| Harness, Harden, Humans | The platform, the automated checks and the accountable people. |
| Lint / type check | Automatic checks for style and bug patterns / for wrong types. |
| Hook | A command the harness runs at a set point; exit code 2 on `Stop` blocks finishing. |
| FDE | Forward deployed engineer: a customer-facing AI engineer. |
| AI Engineering / AI Architecture / FDE (discipline) | Building; designing and choosing; delivering in the customer's context. |

## 7. Quick check

1. In "Claude Code with Claude Opus 5.5", which part is the harness and which the model? *(Claude Code is the harness; Opus 5.5 is the model.)*
2. Why keep `AGENTS.md` short? *(It is loaded into context every run and competes with the task; put detail in linked files.)*
3. What do `/clear` and frequent commits have in common? *(Both make the repo, not the chat, the memory, and both limit the damage of a bad phase.)*
4. Which permission mode for the first step of a new, risky task? *(Plan mode: read and plan only.)*
5. When is bypass mode acceptable? *(Only in a disposable sandbox with nothing you care about.)*
6. What does a `Stop` hook that exits 2 do? *(Blocks the agent from finishing and returns the error output to it.)*
7. Tests pass. Why still read the diff? *(Tests check only what they check: security holes, weak tests, scope creep and deleted tests can all still pass.)*
8. Name the three FDE disciplines and the two kinds of experience. *(AI Engineering, AI Architecture, Forward Deployed Engineering; solving business problems and delivering to customers.)*

## 8. Further reading

- Claude Code docs: permission modes, hooks and MCP (docs.claude.com).
- OpenCode (opencode.ai): the free route and OpenCode Zen.
- AGENTS.md (agents.md): the convention and examples.
- Playwright MCP on GitHub (microsoft/playwright-mcp).
- Anthropic: *Building effective agents*.

## 9. Bridge

**Lab:** [`lab/LAB.md`](lab/LAB.md). You take a small web app, write its `AGENTS.md`, direct a coding agent through a phased plan, add Playwright MCP, harden it with a hook, and review the diff. The challenge is a one-page FDE brief that uses every topic from the week.

**After this topic** the week is done. The optional capstone joins all five topics in one project, and Courses 2 and 3 (AI Architect and Forward Deployed Engineer) build on the same habits: measure, harness, harden, and keep a human accountable.
