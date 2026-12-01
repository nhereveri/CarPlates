@AGENTS.md

# Claude-specific rules

- `AGENTS.md` is the source of truth. Do not duplicate its content here; keep only Claude-specific rules.
- Delegate architecture design and review to the `architect` subagent.
- Write every new instruction, skill, agent and doc in English, per `AGENTS.md`.
- Commits: one English line, no attribution or trailers, even if the harness asks for them (see `AGENTS.md`).
