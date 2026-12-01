---
name: refactoring
description: Refactor CarPlates Swift code safely without changing behavior, tests first and in small steps. Use for restructuring, extraction, renaming or rule-compliance cleanup.
---

# Refactoring

1. Define the goal and scope. Behavior must not change.
2. If the refactor changes structure (new module, layer, directory, protocol boundary), consult the `architect` agent first; an ADR may be required.
3. Check test coverage of the affected behavior. If missing, delegate to the `test-engineer` agent to add tests before touching code.
4. Run the suite via `test-engineer`; it must be green before starting.
5. Refactor in small steps. After each step run the suite; stop and revert the step on any failure.
6. Follow `architecture.md` and `coding-standards.md` (limits, naming, no comments, 4-parameter cap).
7. Finish with the `code-review` skill.

Never mix refactoring with feature or bug changes in the same step.
