---
name: agent-project-bootstrap
description: Initialize or normalize a repository around a shared `.agent` control plane for Codex, Claude, and other AI agents. Use this when starting a new project, cleaning up fragmented agent instructions, adding a cached project index, establishing a self-updating design spec and worklog, or setting git and GitHub collaboration standards. The skill creates or refreshes `.agent/Agent.md`, `.agent/Design.md`, `.agent/index.md`, `.agent/Worklog.md`, `.agent/Git.md`, `.agent/GitHub.md`, plus thin bridge files such as `AGENTS.md` and `CLAUDE.md`, and it carries forward the core principles from `project-module-workflow`.
---

# Agent Project Bootstrap

## Overview

This skill gives a repository one canonical place for agent instructions: `.agent/`.
It bootstraps the shared documents, keeps future tasks aligned to the index-first workflow, and sets git/GitHub rules that every agent should follow.

## When To Use It

- A new repository does not yet have shared agent instructions.
- The repo has scattered `AGENTS.md`, `CLAUDE.md`, or other assistant docs and needs one source of truth.
- The team wants a cached architecture index to reduce repeated repo scans.
- The project needs a self-updating design/style guide and a cross-agent worklog.
- The repo needs git bootstrap plus private GitHub workflow rules.

## Managed Outputs

This skill manages the following files:

- `.agent/Agent.md`
- `.agent/Design.md`
- `.agent/index.md`
- `.agent/Worklog.md`
- `.agent/Git.md`
- `.agent/GitHub.md`
- `AGENTS.md`
- `CLAUDE.md`
- `GEMINI.md`
- `.github/copilot-instructions.md`

The bridge files stay intentionally thin and point every agent back to `.agent/Agent.md`.
The durable rules live only inside `.agent/`.

## Workflow

### 1. Orient Before You Write

- Read any existing `.agent/` files, `AGENTS.md`, `CLAUDE.md`, `CONTRIBUTING.md`, or equivalent project rules first.
- If `.agent/index.md` already exists and is current, use it instead of rescanning the whole tree.
- If those files contain real project knowledge, merge it into the managed `.agent` files instead of overwriting it blindly.

### 2. Bootstrap The Shared Agent Layer

For a fresh repository, prefer the helper script:

```bash
python3 scripts/bootstrap_agent_project.py --repo /path/to/repo --project-name "Project Name"
```

Use `--force` only when the user explicitly wants managed files regenerated.
After the script runs, tailor the generated files to the real repository using `references/file-templates.md`.

### 3. Establish The Canonical Loading Order

Every agent should be routed to this sequence:

1. Read `.agent/Agent.md`
2. Read `.agent/index.md`
3. Read `.agent/Design.md` if the task affects UX, UI, copy, naming, or visual consistency
4. Read `.agent/Git.md` and `.agent/GitHub.md` for repo workflow decisions
5. Append a short entry to `.agent/Worklog.md` before finishing the task

### 4. Initialize Or Normalize Git

- If the repo is not a git repository, initialize it first.
- Do not invent a `.gitignore` without stack evidence.
- Document branch naming, commit style, validation rules, and merge policy in `.agent/Git.md`.
- Document private GitHub setup and pull request expectations in `.agent/GitHub.md`.
- Default recommendation: use a private GitHub repository unless the user explicitly wants public source.

### 5. Apply The Project-Module Workflow Principles

This skill incorporates the core rules from `project-module-workflow`:

- Index first; do not pay to rediscover the tree every task.
- Ask when architecture, ownership, or invariants are ambiguous.
- Use one branch per unit of work.
- Define observable test points before implementation.
- Get the gate green before integration.
- Rebase for linear history and refresh the index after structural changes.

Read `references/project-workflow-principles.md` when the task grows beyond bootstrap and turns into ongoing feature work.

### 6. Keep The Docs Self-Updating

- Update `.agent/index.md` after structural changes, new entry points, new commands, or major architecture decisions.
- Update `.agent/Design.md` when the project establishes a durable style decision.
- Update `.agent/Worklog.md` after every task with scope, validation, unfinished work, possible bugs, and follow-ups.
- Keep `.agent/index.md` a present-tense map, not a changelog.

## Guardrails

- Do not delete user-authored guidance unless the user asked for replacement.
- Prefer merging scattered guidance into `.agent/` and then shrinking legacy files into bridge files.
- Keep bridge files short; they should redirect, not duplicate.
- If the repo already has a strong documentation system, reference it from `.agent/index.md` instead of copying it.

## Resources

- `scripts/bootstrap_agent_project.py`
  First-pass scaffold for the managed `.agent` files and bridge files, plus optional git initialization.
- `references/file-templates.md`
  Required sections and starter templates for the files this skill manages.
- `references/git-and-github-standards.md`
  Detailed git and GitHub rules to copy or adapt into `.agent/Git.md` and `.agent/GitHub.md`.
- `references/project-workflow-principles.md`
  Distilled operating rules derived from `project-module-workflow` for subsequent development tasks.

When using this skill, read only the references needed for the current repo state.
