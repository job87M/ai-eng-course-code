# FDE brief: Northwind Rentals support team (invented customer)

## Problem and success measure
New support staff interrupt senior staff to ask about refund limits, reply times and account recovery. The team
lead wants those questions answered from the team's own notes, correctly at least 9 times in 10 on a set of real
questions that the team writes, and answered with "I don't know" when the notes are silent.

## Model
Start with a small open-weight model on a machine the customer owns, because the notes are internal. The measured
numbers are in docs/MODEL_CHOICE.md. Move to a hosted model only if the team's own questions show the local one
falls short, and only after the provider passes the customer's security review.

## Agent and harness
Most questions need one retrieval and one model call, with no agent. The agent mode adds two tools, note search
and a calculator that accepts arithmetic only. Neither tool changes anything, so no approval step is needed yet.
Any future tool that moves money or edits accounts needs a human approval enforced in code, and a log of each call.
The loop stops after five model calls.

## How we build and check it
A coding agent builds it in phases, with one commit per phase. A hook blocks the agent from finishing while lint,
type checks or tests fail. A named engineer reads every diff before it reaches the team.

## Risks and what we do not know
The test set is small and written by us, not by the customer, so its accuracy says little about real questions.
Word matching misses plurals and synonyms; embeddings may be needed. Wrong answers can look confident, and the
confidence field has not been shown to mean anything. Whoever can edit the notes can steer the answers. We do not
yet know how fast the model is on the customer's hardware, or who will keep the notes up to date.
