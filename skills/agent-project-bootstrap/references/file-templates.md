# Managed File Templates

Use these templates as a baseline when creating or refreshing the files managed by
`agent-project-bootstrap`. Adapt the content to the real repository; do not leave
placeholders in a production repo unless the information is genuinely unknown.

## `.agent/Agent.md`

Purpose: the canonical entry point for every AI agent in the repository.

Required sections:

- Project purpose in 1-2 lines
- Canonical loading order
- Start-of-task rules
- End-of-task rules
- Managed documents list

Starter template:

```md
# <Project Name> Agent Entry

This is the canonical instruction entry point for Codex, Claude, and any other AI
agent working in this repository.

## Loading order
1. Read this file.
2. Read `.agent/index.md`.
3. Read `.agent/Design.md` when the task affects UX, UI, naming, tone, or other
   durable style choices.
4. Read `.agent/Git.md` and `.agent/GitHub.md` before changing repo workflow or
   collaboration settings.
5. Append a task entry to `.agent/Worklog.md` before closing the task.

## Start-of-task rules
- Use `.agent/index.md` first to locate files and understand architecture.
- Avoid full-tree scans unless the index is missing or clearly stale.
- Ask before making load-bearing architecture changes or when multiple designs have
  meaningful trade-offs.

## End-of-task rules
- Update `.agent/index.md` after structural changes, new commands, or new entry points.
- Update `.agent/Design.md` when the task establishes a lasting style rule.
- Append a brief log entry to `.agent/Worklog.md` with validation, unfinished work,
  possible bugs, and next steps.

## Managed docs
- `.agent/Design.md`
- `.agent/index.md`
- `.agent/Worklog.md`
- `.agent/Git.md`
- `.agent/GitHub.md`
```

## `.agent/Design.md`

Purpose: the shared style system for the project. It must update itself whenever a
task creates a lasting style decision.

Required sections:

- Self-update rule
- Product tone and naming conventions
- UI or API design language
- Interaction/layout rules
- Exceptions or decision log

Starter template:

```md
# Design Rules

This file is self-updating. Whenever a task introduces a durable style, naming,
layout, interaction, or content rule, record the decision here before closing the task.

## Product tone and naming
- Tone:
- Primary terminology:
- Terms to avoid:

## Visual or interface language
- Layout principles:
- Component behavior:
- Accessibility expectations:

## Engineering-facing style rules
- Frontend patterns:
- API or schema naming style:
- Documentation voice:

## Decision log
- <Date> - <Decision> - <Why it exists>
```

## `.agent/index.md`

Purpose: the project's cached architecture map. This is the main token-saving file.

Required sections:

- Last synced marker
- Overview
- Stack and commands
- Architecture and invariants
- Module map
- Navigation shortcuts
- Conventions
- Status / roadmap

Starter template:

```md
# Project Index - <Project Name>

> Cached architecture map. Read this first and scan the tree only for files this map
> points to.
> Last synced: <git short SHA or "bootstrap only"> (<date>)

## 1. Overview
<What the project does and its current shape.>

## 2. Stack and commands
- Language / runtime:
- Install:
- Build:
- Test:
- Typecheck / lint:
- Run:

## 3. Architecture and invariants
<Layering, ownership boundaries, and rules that should not be broken.>

## 4. Module map
| Path | Responsibility | Key entry points | Depends on |
|------|----------------|------------------|------------|
| `<path>` | `<role>` | `<entry>` | `<deps>` |

## 5. Navigation
- To change <behavior>, start at:
- To add <feature>, mirror:
- Tests live in:
- Config and environment files:

## 6. Conventions
- Side effects / IO:
- Naming:
- Branching:
- Commit style:

## 7. Status / roadmap
- Done:
- In progress:
- Next:
```

## `.agent/Worklog.md`

Purpose: shared operational memory across agent tasks.

Required sections:

- Logging rules
- Active risks or open threads
- Reusable entry template
- Task entries

Starter template:

```md
# Worklog

Append one short entry for every agent task. Record:
- scope
- files changed
- validation performed
- unfinished work
- possible bugs or risks
- recommended next steps

## Active risks
- None recorded yet.

## Entry template
### <YYYY-MM-DD> - <Task title>
- Scope:
- Files:
- Validation:
- Unfinished work:
- Possible bugs / risks:
- Next steps:

## Entries
### <YYYY-MM-DD> - Initial bootstrap
- Scope:
- Files:
- Validation:
- Unfinished work:
- Possible bugs / risks:
- Next steps:
```

## `.agent/Git.md`

Purpose: repo-local git standards.

Required sections:

- Branch strategy
- Commit message style
- Verification expectations
- Integration policy
- Index/worklog maintenance rule

Starter template:

```md
# Git Standards

## Branches
- Use `feat/<name>` for features, `fix/<name>` for bug fixes, `chore/<name>` for maintenance,
  and `docs/<name>` for documentation-only work.

## Commits
- Prefer `type(scope): summary`.
- Keep commits purposeful and reviewable.

## Validation
- Define observable test points before implementation.
- Run the relevant checks before integration.

## Integration
- Rebase onto `main` before merge when the project uses a linear history.
- Prefer fast-forward merges for completed work.

## Documentation upkeep
- Update `.agent/index.md` after structural changes.
- Append `.agent/Worklog.md` before closing the task.
```

## `.agent/GitHub.md`

Purpose: repo-local GitHub collaboration rules.

Required sections:

- Privacy default
- Remote setup
- Pull request expectations
- Branch protection expectations

Starter template:

```md
# GitHub Standards

## Privacy default
- New repositories should be private by default unless the user explicitly wants public source.

## Remote setup
- Preferred: `gh repo create <repo-name> --private --source=. --remote=origin`
- Manual alternative:
  1. Create a private GitHub repository.
  2. Run `git remote add origin <url>`.
  3. Push the default branch.

## Pull requests
- Summarize user-visible impact, validation, and residual risks.
- Include screenshots or recordings for UI changes.

## Protection
- Protect `main`.
- Avoid force-pushing shared branches unless the team explicitly allows it.
```

## Bridge files

Keep bridge files short and identical in spirit. They should redirect to `.agent/Agent.md`
instead of duplicating rules.

Recommended bridge content:

```md
# Agent Bridge

Read `.agent/Agent.md` first.

This file is only a thin entry point. Keep durable instructions in `.agent/`.
```
