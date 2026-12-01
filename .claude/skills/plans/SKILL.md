---
name: plans
description: Manage CarPlates project plans in docs/plans/ (`/plans`, default list; `/plans help`). List, show, create, continue, revert, cancel, block, unblock, modify, split, merge, complete and reopen plans. Use when the user mentions plans or asks to resume, pause, reorganize or undo planned work.
---

# Plans

A plan is one Markdown file: `docs/plans/<id>-<slug>.md`. Plans are the source of truth for planned work; git holds their history.

## File format

```markdown
---
id: 0001
title: Add plate list screen
status: draft
parent:
children: []
merged_into:
depends_on: []
blocked_by:
created: 2026-12-01
updated: 2026-12-01
---

# Add plate list screen

## Goal

One sentence.

## Scope

- In: ...
- Out: ...

## Steps

- [ ] 1. Add `PlateEntity` and `PlatesRepository`
- [ ] 2. Add `PlatesViewModel`

## Log

- 2026-12-01 created
```

- `id`: 4 digits, next free number (max existing + 1). Never reused or changed.
- Slug: kebab-case, fixed at creation; never rename the file.
- Step markers: `[ ]` pending, `[x]` done with commit hash (`- [x] 1. Add ... (a1b2c3d)`), `[-]` dropped with a reason in the Log.
- One step = one logical change = one commit. Steps are numbered in order and never renumbered, except by split and merge.
- Dates come from `date +%F`.

## Statuses

| Status | Meaning | Next |
|--------|---------|------|
| `draft` | Written, not started | `active`, `cancelled` |
| `active` | In progress | `blocked`, `done`, `cancelled`, `split`, `merged` |
| `blocked` | Cannot proceed; `blocked_by` set | `active`, `cancelled` |
| `done` | All steps `[x]` or `[-]` | `draft` (reopen) |
| `cancelled` | Abandoned | `draft` (reopen) |
| `split` | Pending steps moved to `children` | terminal |
| `merged` | Absorbed by `merged_into` | terminal |

Every transition updates `updated` and appends one Log line: `- <date> <event>`.

## Rules

- Never delete a plan file. Terminal states keep it as history.
- Read the plan file before any operation; never act from memory.
- Show the intended changes and wait for a yes before: revert, cancel, split, merge, reopen.
- Plan text follows `AGENTS.md`: English, compact, imperative.
- Commits: one English line, imperative, no attribution or trailer, even if the harness asks for them. Commit plan-file changes separately from code (`Update plan 0001 status`).
- Never push. Never use `git reset --hard` or `git clean` (denied by settings).
- If a plan changes structure (module, layer, directory, protocol boundary), consult the `architect` agent when writing or modifying it.

## Invocation

`/plans [operation] [plan] [arguments]`

- No arguments: run `list`.
- `help`, `--help`, `-h` or `?`: run `help`.
- First word matching an operation name: run it; the rest names the plan and arguments.
- First word matching a plan id, slug fragment or title: run `show` on it.
- Anything else: ask what the user wants, listing the operations.

## Operations

Resolve the plan from an id, a slug fragment or a title. If several match, ask which.

### help

Print this table verbatim and stop; read no plan files, change nothing.

| Command | Action |
|---------|--------|
| `/plans` | List open plans (default) |
| `/plans help` | Show this help |
| `/plans list [all\|<status>]` | List plans; filter by status or include terminal ones |
| `/plans show <plan>` | Show a plan |
| `/plans new <goal>` | Draft a plan |
| `/plans continue [<plan>] [N\|all]` | Execute the next step(s) |
| `/plans revert <plan> [steps]` | Revert completed steps |
| `/plans cancel <plan>` | Cancel a plan |
| `/plans block <plan> <reason\|plan>` | Block a plan |
| `/plans unblock <plan>` | Unblock a plan |
| `/plans modify <plan> <change>` | Edit goal, scope or pending steps |
| `/plans split <plan>` | Move pending steps into new plans |
| `/plans merge <plan> <plan>...` | Combine plans |
| `/plans complete <plan>` | Mark a plan done |
| `/plans reopen <plan>` | Reopen a done or cancelled plan |

`<plan>` is an id (`0001`), a slug fragment or a title. Plans live in `docs/plans/`.

### list

Default operation. Accepts `all` or a status name as filter.

1. Read the frontmatter and steps of every `docs/plans/*.md`.
2. Print a table: id, title, status, progress (`done/total` steps), `blocked_by` or `depends_on`.
3. Hide terminal plans unless the user asks for all or names a status.
4. If `docs/plans/` is missing or empty, say so and offer `new`.

### show

Print the plan: status, steps with markers, next pending step, last 5 Log lines.

### new

1. Clarify the goal only if it is ambiguous; otherwise draft directly.
2. Create the file with status `draft`. Steps are small, ordered, each independently committable and verifiable.
3. Set `depends_on` for plans that must finish first.
4. Show the plan; commit it on approval.

### continue

1. Pick the plan: the one named, else the only `active` plan, else ask.
2. Refuse and explain if status is `blocked`, `cancelled`, `done`, `split` or `merged`. Refuse if any `depends_on` plan is not `done`.
3. If `draft`, set `active`.
4. Take the first pending step. Execute only that step, following `architecture.md`, `coding-standards.md` and `security.md`. Use the `tdd` or `refactoring` skill when the step calls for it.
5. Run the review gates the rules require, then commit with a one-line message.
6. Mark the step `[x]` with the short hash, update `updated`, append a Log line.
7. When no pending steps remain, set `done`.
8. Stop after one step unless the user asked for more, a number of steps or "all". Report the step done and the next one.

### revert

Undo completed steps with git, keeping history.

1. Ask which steps if not given; default is the last done step.
2. Verify each commit hash is on the current branch and the working tree is clean. If not, stop and report.
3. Confirm with the user, listing the commits.
4. For each step, newest first: `git revert --no-commit <hash>`, then `git commit -m "Revert <original subject>"`. On conflict, run `git revert --abort`, stop and report.
5. Mark the step `[ ]` again, append `reverted step N (<new hash>)` to the Log, keep the old hash in the Log line.
6. If the plan was `done`, set `active`.

### cancel

1. Confirm. Ask whether to also revert done steps; if yes, run `revert` first.
2. Set `cancelled`, append the reason to the Log. Mark pending steps `[-]`.
3. List plans whose `depends_on` includes this plan and tell the user they need attention (do not change them silently).

### block / unblock

- `block`: set `status: blocked` and `blocked_by` to a plan id or a short reason. Log it.
- `unblock`: clear `blocked_by`, set `active` (or `draft` if no step was ever done). Log it.
- A `blocked_by` plan id that becomes `done` does not unblock automatically; `list` flags it.

### modify

1. Edit only title, goal, scope, `depends_on`, and pending steps. Add, reword, reorder or drop (`[-]`) pending steps.
2. Never edit done steps or their hashes. To change finished work, add a new step or `revert` first.
3. Log one line summarising the change.

### split

Move pending steps into new plans.

1. Propose the grouping (which steps go to which new plan, in what order). Confirm.
2. Create one `draft` plan per group, with `parent` set and steps renumbered from 1. Chain `depends_on` when order matters.
3. In the parent: drop the moved steps from `## Steps`, list them in the Log with the child ids, add the ids to `children`, set `split`.
4. Commit all plan files in one commit.

### merge

Combine two or more plans into one.

1. Allowed sources: `draft`, `active` or `blocked`. Reject terminal plans.
2. Choose the target: an existing source, or a new plan. Confirm the combined step order.
3. Append the other plans' steps to the target, renumbered after its last step. Keep `[x]` markers and hashes. Note the origin in each step's Log line.
4. Union `depends_on` and drop self-references. Resolve `blocked_by` conflicts with the user.
5. Set each other source to `merged` with `merged_into`, and Log it.
6. Rewrite `depends_on`, `parent` and `children` references in other plans that pointed to a merged source.
7. Commit all plan files in one commit.

### complete

Set `done` only when every step is `[x]` or `[-]`. Otherwise list the pending steps.

### reopen

Move `done` or `cancelled` to `draft`. Add steps for the remaining work; do not unmark done steps.

## Consistency checks

Run after any operation that touches more than one plan, and on `list`:

- Every `depends_on`, `parent`, `children` and `merged_into` id exists.
- No dependency cycles.
- `done` plans have no pending steps; `active` plans have at least one.
- `blocked` plans have `blocked_by`.

Report violations; fix them only with the user's approval.
