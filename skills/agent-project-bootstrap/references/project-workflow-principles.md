# Project Workflow Principles

This is the distilled operating model inherited from `project-module-workflow`.
Use it after bootstrap for regular development tasks.

## 1. Index First

Read `.agent/index.md` before scanning the repository. Refresh it only when it is
missing or stale.

## 2. Ask On Load-Bearing Ambiguity

Do not guess when the task touches architecture, ownership boundaries, invariants,
or there are two materially different designs.

## 3. One Unit Of Work, One Branch

Use a dedicated feature or fix branch for each meaningful change.

## 4. Define Observable Test Points Up Front

Before implementation, state the concrete signals that will prove the change works.
Use automated tests where possible and a short manual checklist where not.

## 5. Green Before Integration

A change is not done because it compiles. It is done when the relevant checks pass
and the intended behavior has been verified.

## 6. Rebase, Then Refresh The Map

When integrating, prefer linear history. After structural changes, update
`.agent/index.md` so the next task inherits the new map instead of rediscovering it.

## 7. Close The Loop In The Worklog

Before ending the task, append `.agent/Worklog.md` with what changed, how it was
validated, what remains unfinished, and what risks still exist.
