# AGENTS.md

`CLAUDE.md` is the single source of truth for AI collaboration rules in this
repository. All agents must read it before taking repository actions.

Rules:

- Repository architecture, file-creation rules, change scope, and validation
  requirements are defined by the root `CLAUDE.md`.
- `CLAUDE.zh-CN.md` is the human-facing Chinese translation. If it conflicts with
  the English authority, follow `CLAUDE.md` and fix the translation.
- A subtree may add a local `CLAUDE.md` only for real subtree-specific details; it
  may not weaken or reverse the root rules.
- Source code and executable tests describe current behavior. If they conflict
  with authority, report the conflict instead of silently choosing a side.
- Local secrets, generated output, caches, and runtime data are never authority.
