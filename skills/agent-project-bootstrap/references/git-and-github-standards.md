# Git And GitHub Standards

Use this reference when filling `.agent/Git.md` and `.agent/GitHub.md`, or when a
repository needs clear collaboration rules after bootstrap.

## Git

### Branch model

- `main` stays releasable.
- `feat/<name>` for feature work.
- `fix/<name>` for bug fixes.
- `chore/<name>` for maintenance and tooling.
- `docs/<name>` for documentation-only changes.

### Commits

- Prefer `type(scope): summary`.
- Keep each commit coherent enough to review independently.
- Do not mix unrelated changes only because they were nearby.

### Validation

- Define observable test points before implementation.
- Run the relevant local gate before integration.
- If a task cannot be fully automated, write a short manual verification procedure
  and record it in `.agent/Worklog.md` or the PR description.

### Integration

- Rebase onto `main` before merging when the team prefers linear history.
- Prefer fast-forward merges over merge bubbles.
- Do not rewrite shared history unless the team explicitly permits it.

### Documentation upkeep

- Treat `.agent/index.md` as a required artifact, not optional notes.
- After structural changes, sync the index in the same unit of work.
- After every task, append `.agent/Worklog.md`.

## GitHub

### Privacy

- Default to a private repository for new or internal projects.
- Make the repository public only when the user or team explicitly chooses that trade-off.

### Initial setup

Preferred when `gh` is available and authenticated:

```bash
gh repo create <repo-name> --private --source=. --remote=origin
git push -u origin main
```

Manual fallback:

```bash
git remote add origin <github-url>
git push -u origin main
```

### Pull requests

Each PR should state:

- what changed
- how it was validated
- known risks or incomplete items
- screenshots or recordings for UI changes

### Branch protection

- Protect `main`.
- Require status checks when the project has automation.
- Require PR review for shared repositories.

### Issues and planning

- Use issues for user-visible work, bugs, and follow-ups that outlive a single task.
- Mirror the short-term state in `.agent/Worklog.md`; do not rely on memory alone.
