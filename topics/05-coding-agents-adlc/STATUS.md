# Topic 5: Coding agents and the ADLC. Status

**Status: approved**

## Gate checklist (from plan.md section 4c)

- [x] Overview covers every PDF bullet: forms (IDE, extension, terminal), harness vs model, the free OpenCode route, be the boss, AGENTS.md and progressive disclosure, practices (`/clear`, phased plan, commits, repo as memory), permission modes, MCP with Playwright, the ADLC, Harness/Harden/Humans, review even when tests pass, and the FDE role (three disciplines, two kinds of experience).
- [x] `check.py` passes against the reference solution (22 checks). The reference is built as a real git repo by `lab/solution/build_reference.py`: an initial commit, an AGENTS.md commit and three `Phase N:` commits.
- [x] `check.py` fails against the unmodified starter (19 checks fail, exit code 1).
- [x] The mechanical parts are really run, not mocked: the hidden acceptance test runs the learner's code and starts its server; ruff, mypy (strict) and pytest run on the reference; the hook command is executed in a copy of the repo, once clean (exit 0) and once with an injected failing test (exit 2).
- [x] Builds on earlier topics: the same 36 tickets; the plan/harness/permissions ideas from Topic 2 are the basis of the hook; measure-first from Topic 3; the FDE challenge draws on Topics 2 to 4.
- [ ] **Lab not run with a real coding agent.** No Claude Code or OpenCode session was driven here, so LAB.md's agent-facing steps (plan mode keys, `claude mcp add`, OpenCode config, how Zen's free models are offered) are written from knowledge and not verified. Please do one real run.
- [ ] **Facts to confirm on a real run:** `Stop` hook semantics (exit code 2 blocks, `stop_hook_active` in the stdin JSON, `$CLAUDE_PROJECT_DIR` is set) and that the hook runs under Git Bash on Windows (check.py runs it through `bash -c`); the Playwright MCP command (`npx @playwright/mcp@latest`); the OpenCode config shape; the Claude Code permission-mode names and the Shift+Tab shortcut; what OpenCode Zen currently offers free.
- [ ] **Limits of the automated check:** `check.py` cannot tell whether the review in `REVIEW.md` is honest, whether the agent drifted from the plan, or whether the FDE brief is good. LAB.md says so. The OpenCode route only checks a verify script, not a true hook.
- [ ] Not built, by design: no Python packages in `setup/requirements.txt` beyond `pytest`, `ruff`, `mypy`; Node.js is a prerequisite for the browser step and is not checked by `verify.py`.
- [ ] Approved by you.

## Review notes

(Add notes here. Set status to `approved` or `revise`.)
