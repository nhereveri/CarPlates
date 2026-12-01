---
name: code-review
description: Review changed Swift code against CarPlates architecture and coding-standards rules. Use after code changes or before merge.
---

# Code review

1. Determine scope: changed files (`git diff` and untracked files) or the paths the user gave.
2. Delegate to the `code-reviewer` agent with that scope. It reads `architecture.md` and `coding-standards.md` and fixes local violations.
3. If it reports findings needing a design decision, a new directory, a dependency or an ADR, delegate those to the `architect` agent.
4. If the change touches auth, network, storage, permissions or input handling, also run the `security-audit` skill.
5. Report: verdict, fixes applied, open findings by impact.

Do not add tests or change behavior during review.
