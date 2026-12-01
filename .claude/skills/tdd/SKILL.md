---
name: tdd
description: Build or change CarPlates logic test-first (red, green, refactor) with Swift Testing. Use when the user asks for TDD or a test-first workflow.
---

# TDD

Optional workflow; the testing rule allows tests after the feature. Follow `.claude/rules/testing.md`.

1. Define the behavior in one sentence and its protocol boundaries (fakes for external effects).
2. Red: delegate to the `test-engineer` agent to write one failing test for the behavior and run it; confirm it fails for the right reason.
3. Green: write the minimum production code to pass. Follow `architecture.md` and `coding-standards.md`.
4. Run the suite via `test-engineer`; all tests must pass.
5. Refactor with tests green; then run the `code-review` skill.
6. Repeat per behavior, one test at a time.

Never write production code before a failing test in this workflow.
