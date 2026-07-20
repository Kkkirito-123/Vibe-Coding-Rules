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
Read AGENTS.md. Inspect the repository, then replace its complete Template
Repository Profile with verified project facts and synchronize AGENTS.zh-CN.md.
Replace template-specific README content when product facts are confirmed. Do not
invent commands or create empty directories and documents. Present the product
delta, MVP scope, planned files, acceptance criteria, and risks for my approval
before implementation. Before declaring the first vertical slice complete,
recheck and update the profile with the directories, commands, and validation
that actually landed.
```

The project profile should contain only facts that help an agent act correctly:
repository positioning, real directory owners, canonical commands, sensitive
areas, compatibility constraints, and validation expectations.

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
| Small repository | One root rule authority; no module guide; retain only supported thin tool adapters, translations, README, source, and tests |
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

- repository-specific operational facts and sensitive boundaries, as demonstrated
  by [OpenGUI](https://github.com/Core-Mate/OpenGUI)
- a cross-agent root orientation layer with module-local depth, as demonstrated by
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
