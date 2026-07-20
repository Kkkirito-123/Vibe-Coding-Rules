# Vibe Coding Rules

**English** | [简体中文](README.zh-CN.md)

A minimal, adaptive GitHub template for disciplined AI-assisted development.
It starts small, records verified repository facts, and adds specifications,
module guides, scripts, or roadmaps only when the project actually needs them.

## Files

```text
AGENTS.md          Cross-agent English authority
AGENTS.zh-CN.md    Human-facing Chinese translation
CLAUDE.md          Claude Code import of AGENTS.md
README.md          English introduction
README.zh-CN.md    Chinese introduction
.gitignore         Minimal local-file protection
```

The template contains no runtime, framework, generated source tree, mandatory
documentation hierarchy, or fixed architecture style.

## Create a Repository

```bash
gh repo create my-project \
  --private \
  --template Kkkirito-123/vibe-coding-rules \
  --clone
```

GitHub templates are snapshots. Later updates to this template do not
automatically modify repositories that were already created from it.

## First Bootstrap

Give the coding agent this instruction before substantive work:

```text
Read AGENTS.md and inspect the repository. Present the product delta, users, MVP,
non-goals, planned files, acceptance criteria, and risks for my approval. After
approval, rewrite the complete AGENTS.md as a concise project-specific guide using
only verified current facts; do not append a profile to the template rules or
retain irrelevant sections. Include the real high-level architecture, main flow,
directory responsibilities, commands, boundaries, and validation only when they
exist. Keep CLAUDE.md as the thin @AGENTS.md import and synchronize only the
translations the project keeps. Replace template README content when product
facts are confirmed. Do not invent commands or create empty directories or
documents. Before declaring the first vertical slice complete, inspect the landed
code again and update the guide with what actually exists.
```

The resulting guide should be an operational map, not a generic handbook. Choose
only the sections that help an agent work safely in the repository:

```text
Repository Positioning
High-Level Architecture / Main Flow
Repository Map
Canonical Commands
Architecture / Compatibility / Security Boundaries
Sensitive Areas and Runtime Truths
Validation
Module Guide Links
```

Omit any section that has no useful verified content.

## Keep Architecture Current

Update the relevant root or module `AGENTS.md` in the same change when code changes
the repository layout or ownership, service topology, primary flow or entry point,
dependency direction, public protocol, compatibility or security boundary,
canonical command, or validation requirement.

Do not update it for an internal refactor or small bug fix that leaves those facts
unchanged. Update `README.md` for user-facing setup or behavior. Add a deeper
architecture document only when durable detail no longer fits the orientation
guide, and link to it instead of duplicating it.

## Adaptive Workflow

```text
idea -> product delta -> approval -> bootstrap or design when needed
     -> working vertical slice -> validation -> pull request -> merge -> feedback
```

- A small documented-behavior fix does not require a new PRD.
- A user-visible feature starts with a concise product delta and updates active
  specifications or technical design only when durable ownership is needed.
- Public API, schema, security, permission, expensive-provider, and core-stack
  changes require explicit technical approval and a migration or rollback path.
- After bootstrap, a scoped branch and pull request are recommended for completed
  features and other substantive changes. They are not mandatory when the project
  or user approves direct delivery; the same diff review and validation still
  apply.

## Grow by Evidence

| Project state | Add only what is justified |
| --- | --- |
| Small repository | One concise root rule authority; no module guide; retain only supported thin tool adapters, translations, README, source, and tests |
| Standard product | Populated product or technical design documents for approved durable decisions |
| Large repository or monorepo | Module-level `AGENTS.md` for independently owned subtrees with distinct commands, technology, architecture, or risk |
| Repeated complex operations | A canonical `Makefile`, package script, or `scripts/` entry point |
| Long-lived multi-PR program | One roadmap whose status is not duplicated elsewhere |

Do not automatically create a fixed `docs/` tree, status/TODO files, ADR folders,
or scripts. Backlogs belong in Issues or the selected tracker; current change
evidence belongs in diffs and commits, with pull requests used when helpful;
executable behavior belongs in code and tests; runtime progress belongs in
durable application state.

## Design Influences

This template adopts three useful patterns without copying any project wholesale:

- concise repository-specific architecture, operational facts, and sensitive
  boundaries, as demonstrated by [OpenGUI](https://github.com/Core-Mate/OpenGUI)
- a cross-agent root orientation layer, thin `CLAUDE.md` import, and module-local
  depth for genuinely large repositories, as demonstrated by
  [DeerFlow](https://github.com/bytedance/deer-flow)
- Kimi Code-style durable, AI-readable project knowledge and reproducible
  commands, applied progressively instead of pre-creating a large-project
  document tree

The result is a shared guide that can support a new MVP and continue scaling as
the repository gains real modules, owners, commands, and risks.

## Upstream License References

These projects were reviewed as design references; this template does not vendor
or copy their source code.

- **OpenGUI:** [Business Source License 1.1](https://github.com/Core-Mate/OpenGUI/blob/main/LICENSE),
  with no Additional Use Grant, a Change Date of 2030-04-29, and Apache License
  2.0 as the Change License. Consult the official license before production or
  commercial use.
- **DeerFlow:** [MIT License](https://github.com/bytedance/deer-flow/blob/main/LICENSE).

These upstream licenses govern their respective projects. They do not license
this template or replace a separate root `LICENSE` decision for this repository.
The summaries above are informational; the linked official license text controls.
