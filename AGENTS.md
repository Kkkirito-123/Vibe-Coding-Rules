# Repository Guide for AI Coding Agents

This file is the repository-wide source of truth for Codex, Claude Code, Kimi
Code, and other coding agents. `CLAUDE.md` imports it for Claude Code.

## 1. Bootstrap This Template

This repository is a reusable GitHub template. For the first approved bootstrap
of a repository created from it:

1. Inspect the root, manifests, source, tests, CI, scripts, documentation, and
   Git status before describing the project.
2. Rewrite this entire file as a concise, project-specific guide. Do not append a
   project profile to the template rules or retain sections that do not help an
   agent work in the real repository.
3. Record only verified current facts. Omit headings with no useful content; do
   not invent commands, architecture, owners, or future directories.
4. Keep `CLAUDE.md` as the thin import of this authority. Synchronize only the
   translations and tool adapters the project actually keeps.
5. Replace template-specific README content with the real product overview and
   quick start when those facts are confirmed.
6. Before the first vertical slice is complete, inspect the landed code again and
   update the guide with the architecture, directories, commands, boundaries,
   and validation that now exist.

A project guide may contain the following sections when they are useful:

- repository positioning and users
- high-level architecture and the main request, data, or execution flow
- a directory map with clear module responsibilities
- canonical development, test, build, and run commands
- dependency, protocol, compatibility, security, or open-source boundaries
- sensitive areas and runtime facts that are easy to miss
- validation expectations and links to justified module guides

The list is a menu, not a required outline. Prefer a short accurate guide like a
small project's operational map over a generic engineering handbook.

## 2. Minimal Working Contract

- Read the root guide and any nearer `AGENTS.md` before acting in its subtree.
- Treat source and executable tests as current behavior, and approved
  specifications or designs as intended behavior. Report material drift.
- Reply in Chinese unless the user requests another language. Use UTF-8 and keep
  source identifiers, API names, and test names in the language the codebase uses.
- Read the owning implementation, contracts, tests, and relevant documentation
  before editing. Preserve unrelated user work.
- Before a feature, refactor, deletion, dependency or schema change, batch edit,
  global configuration change, or other high-impact change, present the goal,
  users, MVP, non-goals, file scope, acceptance criteria, and risks for approval.
- Never expose credentials or private endpoints. Validate external-write and
  irreversible-action scope before acting.
- Run focused checks and the existing broader quality gate when appropriate.
  Report what was and was not actually validated.

## 3. Keep Architecture Current

`AGENTS.md` describes how the repository works now; it is not a changelog,
backlog, or copy of every implementation detail. Update the relevant root or
module guide in the same change when code changes any of these facts:

- top-level layout, module ownership, service topology, or primary entry points
- the main request, data, event, or agent execution flow
- dependency direction, public contracts, protocols, or compatibility rules
- canonical setup, development, build, migration, or validation commands
- security boundaries, sensitive areas, generated-code ownership, or runtime
  behavior that an agent must know to edit safely

Do not churn the guide for an internal refactor or small bug fix that leaves
those facts unchanged. Update `README.md` for user-facing setup or behavior.
Create a deeper architecture document only when durable detail cannot fit the
orientation guide; link to it instead of duplicating it.

## 4. Scale by Evidence

- **Small repository:** keep one concise root `AGENTS.md`; do not create module
  guides or a fixed documentation tree.
- **Standard product:** add a populated product specification or technical design
  only when an approved decision needs durable ownership.
- **Large repository or monorepo:** keep the root as an orientation layer. Add a
  local `AGENTS.md` only for a subtree with distinct commands, technology,
  architecture, ownership, or risk.
- Add scripts, a `Makefile`, a roadmap, or decision records only when they make
  repeated work or long-lived coordination materially more reproducible.

Backlogs belong in Issues or the selected tracker; current change evidence belongs
in diffs, commits, and pull requests when used; executable behavior belongs in
source and tests; runtime progress belongs in durable application state.

## 5. Delivery Baseline

- Keep each change focused on one approved objective. One approval covers the
  ordinary work listed in that plan unless scope or material risk changes.
- Add tests in proportion to risk and existing project practice; do not impose
  universal TDD or claim real-device, provider, database, or end-to-end validation
  from mocks or static inspection.
- A scoped branch and pull request are recommended for completed features,
  refactors, and other substantive changes, but are not mandatory when the user
  approves direct delivery. Equivalent diff review and validation still apply.
- Inspect the final diff for secrets, generated files, unrelated edits,
  compatibility breaks, accidental public APIs, and whitespace errors.
- Report what changed, which files changed, validation, discoveries, remaining
  risks, and any genuinely reusable lesson.

## 6. This Template Repository

This repository contains guidance and translations only. It has no runtime,
framework, generated source tree, or mandatory architecture style.

```text
AGENTS.md          Cross-agent English authority and bootstrap contract
AGENTS.zh-CN.md    Human-facing Chinese translation
CLAUDE.md          Thin Claude Code import of AGENTS.md
README.md          English adoption guide
README.zh-CN.md    Chinese adoption guide
.gitignore         Minimal local-file protection
```

Validation for this template is Markdown review, path and link checks,
`git diff --check`, and secret and scope inspection.
