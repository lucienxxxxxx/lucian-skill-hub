# lucian-skill-hub

Public repository for Lucian's reusable Codex and multi-agent skills.

## Repository layout

- `skills/agent-project-bootstrap/`
  A skill that initializes a repository around a shared `.agent` control plane,
  unified agent entry files, self-updating design rules, a cached project index,
  a cross-agent worklog, and git/GitHub standards.

## Included skill

### `agent-project-bootstrap`

Use this skill when a repository needs:

- a canonical `.agent/` workspace
- unified entry points for Codex, Claude, and other agents
- a self-updating `Design.md`
- an architecture-first `index.md`
- a shared `Worklog.md`
- repo-local git and GitHub collaboration standards

Main files:

- `skills/agent-project-bootstrap/SKILL.md`
- `skills/agent-project-bootstrap/scripts/bootstrap_agent_project.py`
- `skills/agent-project-bootstrap/references/`

## Notes

- No open-source license file has been added yet.
- If you want this repository to be formally open source, add a license such as
  MIT, Apache-2.0, or GPL-3.0 before broad distribution.
