---
name: run-evals
description: Run CarPlates agent evals from evals/ and report pass/fail per case. Use after changing rules, agents or skills, or on request.
---

# Run evals

Cases live in `evals/<category>/<case>/` (see `evals/README.md`).

1. Select cases: all, or those matching the category or case name the user gave.
2. For each case:
   1. Copy `input/` to `evals/.runs/<category>/<case>/`.
   2. Read `agent` from `expected.md`; delegate to that agent with a scope of the copied files and a request to review or audit them. Do not reveal `expected.md`.
   3. Delegate to the `eval-judge` agent with the `expected.md` path, the agent's full response and the working-copy path.
3. Run independent cases in parallel.
4. Delete `evals/.runs/` when done.
5. Report a table: case, result, failure reasons; then totals per category.

A failed case means a rule, agent or skill needs fixing, or a new `regression/` case is warranted. Never edit `expected.md` to make a case pass.
