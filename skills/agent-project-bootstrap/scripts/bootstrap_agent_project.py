#!/usr/bin/env python3
"""Bootstrap a repository around a shared .agent control plane."""

from __future__ import annotations

import argparse
import subprocess
from datetime import date
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Create managed .agent files, bridge files, and optionally initialize git."
    )
    parser.add_argument(
        "--repo",
        default=".",
        help="Target repository path. Defaults to the current directory.",
    )
    parser.add_argument(
        "--project-name",
        help="Human-readable project name. Defaults to the repo directory name.",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Overwrite managed files instead of keeping existing ones.",
    )
    return parser.parse_args()


def run_git(repo: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", "-C", str(repo), *args],
        check=False,
        text=True,
        capture_output=True,
    )


def ensure_git_repo(repo: Path) -> str:
    existing = run_git(repo, "rev-parse", "--is-inside-work-tree")
    if existing.returncode == 0:
        return "existing"

    init_main = run_git(repo, "init", "-b", "main")
    if init_main.returncode == 0:
        return "initialized"

    init_plain = run_git(repo, "init")
    if init_plain.returncode != 0:
        message = init_plain.stderr.strip() or init_plain.stdout.strip() or "git init failed"
        raise RuntimeError(message)

    branch = run_git(repo, "branch", "-M", "main")
    if branch.returncode != 0:
        message = branch.stderr.strip() or branch.stdout.strip() or "git branch -M main failed"
        raise RuntimeError(message)
    return "initialized"


def write_file(path: Path, content: str, force: bool) -> str:
    path.parent.mkdir(parents=True, exist_ok=True)
    existed = path.exists()
    if existed and not force:
        return "kept"
    path.write_text(content.rstrip() + "\n", encoding="utf-8")
    return "updated" if existed else "created"


def bridge_content() -> str:
    return """# Agent Bridge

Read `.agent/Agent.md` first.

This file is only a thin entry point. Keep durable instructions in `.agent/`.
"""


def managed_templates(project_name: str, today: str) -> dict[str, str]:
    return {
        ".agent/Agent.md": f"""# {project_name} Agent Entry

This is the canonical instruction entry point for Codex, Claude, and any other AI
agent working in this repository.

## Loading order
1. Read this file.
2. Read `.agent/index.md`.
3. Read `.agent/Design.md` when the task affects UX, UI, naming, tone, or other durable style choices.
4. Read `.agent/Git.md` and `.agent/GitHub.md` before changing repo workflow or collaboration settings.
5. Append a task entry to `.agent/Worklog.md` before closing the task.

## Start-of-task rules
- Use `.agent/index.md` first to locate files and understand architecture.
- Avoid full-tree scans unless the index is missing or clearly stale.
- Ask before making load-bearing architecture changes or when multiple designs have meaningful trade-offs.

## End-of-task rules
- Update `.agent/index.md` after structural changes, new commands, or new entry points.
- Update `.agent/Design.md` when the task establishes a lasting style rule.
- Append a brief log entry to `.agent/Worklog.md` with validation, unfinished work, possible bugs, and next steps.

## Managed docs
- `.agent/Design.md`
- `.agent/index.md`
- `.agent/Worklog.md`
- `.agent/Git.md`
- `.agent/GitHub.md`

## Bootstrap metadata
- Created: {today}
""",
        ".agent/Design.md": f"""# Design Rules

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
- {today} - Bootstrap created - Replace placeholders with real project guidance.
""",
        ".agent/index.md": f"""# Project Index - {project_name}

> Cached architecture map. Read this first and scan the tree only for files this map points to.
> Last synced: bootstrap only ({today})

## 1. Overview
Describe what the project does and its current shape.

## 2. Stack and commands
- Language / runtime:
- Install:
- Build:
- Test:
- Typecheck / lint:
- Run:

## 3. Architecture and invariants
Document layering, ownership boundaries, and rules that should not be broken.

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
""",
        ".agent/Worklog.md": f"""# Worklog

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
### YYYY-MM-DD - Task title
- Scope:
- Files:
- Validation:
- Unfinished work:
- Possible bugs / risks:
- Next steps:

## Entries
### {today} - Initial bootstrap
- Scope: Created the shared .agent control plane and bridge files.
- Files: `.agent/*`, `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.github/copilot-instructions.md`
- Validation: Bootstrap script completed without errors.
- Unfinished work: Fill the placeholders in `.agent/index.md` and `.agent/Design.md`.
- Possible bugs / risks: Existing project-specific guidance may still need manual merge.
- Next steps: Review the generated docs, connect the repository to a private GitHub repo, and start using `.agent/index.md` before each task.
""",
        ".agent/Git.md": """# Git Standards

## Branches
- Use `feat/<name>` for features, `fix/<name>` for bug fixes, `chore/<name>` for maintenance, and `docs/<name>` for documentation-only work.

## Commits
- Prefer `type(scope): summary`.
- Keep commits purposeful and reviewable.

## Validation
- Define observable test points before implementation.
- Run the relevant checks before integration.

## Integration
- Rebase onto `main` before merge when the project uses linear history.
- Prefer fast-forward merges for completed work.

## Documentation upkeep
- Update `.agent/index.md` after structural changes.
- Append `.agent/Worklog.md` before closing the task.
""",
        ".agent/GitHub.md": """# GitHub Standards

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
""",
        "AGENTS.md": bridge_content(),
        "CLAUDE.md": bridge_content(),
        "GEMINI.md": bridge_content(),
        ".github/copilot-instructions.md": bridge_content(),
    }


def main() -> int:
    args = parse_args()
    repo = Path(args.repo).expanduser().resolve()
    if not repo.exists():
        raise SystemExit(f"Repository path does not exist: {repo}")
    if not repo.is_dir():
        raise SystemExit(f"Repository path is not a directory: {repo}")

    project_name = args.project_name or repo.name
    today = date.today().isoformat()

    git_state = ensure_git_repo(repo)
    statuses: list[tuple[str, str]] = []
    for relative_path, content in managed_templates(project_name, today).items():
        status = write_file(repo / relative_path, content, args.force)
        statuses.append((relative_path, status))

    print(f"Repository: {repo}")
    print(f"Project name: {project_name}")
    print(f"Git: {git_state}")
    for relative_path, status in statuses:
        print(f"{status:>8}  {relative_path}")

    print("\nNext steps:")
    print("1. Replace placeholders in .agent/index.md and .agent/Design.md with real project details.")
    print("2. Merge any existing agent instructions into .agent/ and keep bridge files thin.")
    print("3. Connect the repo to a private GitHub repository unless the project should be public.")
    print("4. Read .agent/index.md before each future task and append .agent/Worklog.md after each task.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
