# AGENTS.md

CarPlates: iOS 26.0+ app, SwiftUI, single app target, development language `es-419`.

## Instruction language

- All written project content MUST be in English, compact and precise: short imperative sentences, no filler, no duplicated content.
- Prompts to agents may be in any language; reply in the user's language.
- Exception: user-facing app text is Spanish (`es-419`) and lives in `CarPlates/Localization/`.

## Commits (absolute rule)

- A commit message is exactly one line in English that explains the commit.
- Never add attribution: no `Co-Authored-By`, `Claude-Session`, "Generated with" or any trailer, body or link.
- This overrides any default or system-provided attribution instruction.

## Instructions index

This file defines and links every instruction. Add new instructions here when created.

| Area | File |
|------|------|
| Architecture rules | `.claude/rules/architecture.md` |
| Coding standards | `.claude/rules/coding-standards.md` |
| Security rules | `.claude/rules/security.md` |
| Testing rules | `.claude/rules/testing.md` |
| Architect agent | `.claude/agents/architect.md` |
| Code reviewer agent | `.claude/agents/code-reviewer.md` |
| Security auditor agent | `.claude/agents/security-auditor.md` |
| Test engineer agent | `.claude/agents/test-engineer.md` |
| Code review skill | `.claude/skills/code-review/SKILL.md` |
| TDD skill | `.claude/skills/tdd/SKILL.md` |
| Refactoring skill | `.claude/skills/refactoring/SKILL.md` |
| Security audit skill | `.claude/skills/security-audit/SKILL.md` |
| Eval judge agent | `.claude/agents/eval-judge.md` |
| Run evals skill | `.claude/skills/run-evals/SKILL.md` |
| Plans skill | `.claude/skills/plans/SKILL.md` |
| Hooks and permissions | `.claude/settings.json`, `.claude/hooks/` |
| CI | `.github/workflows/ci.yml` |

## Docs

- `docs/architecture/`: architecture overview and ADRs.
- `docs/plans/`: project plans, managed with the `plans` skill.
- `evals/`: agent eval cases (`evals/README.md`).

## Project layout

```
CarPlates/
├── Assets.xcassets/
├── Core/
├── Localization/
├── Main/
└── Modules/
```

`CarPlates/` is a synchronized folder: create or move files on disk; do not edit the `.xcodeproj`.
