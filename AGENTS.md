# Repository Guide for AI Coding Agents

This file is the shared repository authority for coding clients configured to
read it. Codex reads `AGENTS.md` natively; `CLAUDE.md` imports it for Claude
Code. Other clients require an explicit, verified route. `AGENTS.zh-CN.md` is
the human-facing Chinese translation.

## 1. Authority and Context

- Read this guide before repository work, then read the closest nested
  `AGENTS.md` that governs the files in scope. A local guide may add or refine
  subtree rules; weakening a root safety, permission, or publication boundary
  requires an explicit maintainer decision.
- Treat source and executable tests as evidence of current behavior. Treat an
  approved product specification or technical design as intended behavior and
  report material drift between the two.
- Keep guidance concrete and current. Record verified paths, commands,
  architecture, constraints, and runtime facts; do not preserve assumptions as
  repository truth.

## 2. Bootstrap This Template

This repository is a reusable GitHub template. For the first approved bootstrap
of a repository created from it, use `$define-requirement` when the initial scope
still needs approval, then use `$bootstrap-repository`.

During bootstrap:

1. Inspect the real repository before describing it.
2. Preserve the working contract, Skill routing, architecture-sync rule, and
   evidence boundaries in this guide unless the maintainer explicitly approves a
   project-specific change to them.
3. Remove template-only bootstrap text and replace the current-template section
   with a concise project operating map. Do not append a project profile to an
   unchanged template or retain irrelevant sections.
4. Keep `CLAUDE.md` as a thin import, retain the repository Skills, and
   synchronize only the translations or tool adapters the project actually uses.
5. Preserve the existing `LICENSE` notice for retained template material and
   retain or update `ATTRIBUTIONS.md` while its referenced design or
   interoperability sources remain relevant. A project-wide license change
   requires an explicit maintainer decision and a compatibility review.
6. Before the first vertical slice is complete, inspect the landed code again and
   update the guide with the architecture, directories, commands, boundaries,
   and validation that now exist.

A project operating map may contain, only when useful:

- repository positioning and users
- high-level architecture and the primary request, data, event, or agent flow
- existing directories, entry points, and module responsibilities
- canonical setup, run, build, test, and migration commands
- configuration sources, precedence, and important defaults
- data and storage ownership, schema boundaries, and migration responsibility
- repository workflow, Agent or Skill routing, and critical quality gates
- dependency, protocol, compatibility, security, generated-code, or license
  and distribution boundaries
- sensitive areas and runtime truths that are easy to miss
- risk-based validation and justified module-guide links

Omit empty headings. Prefer a short accurate map over a generic handbook.

## 3. Core Working Contract

- Reply in Chinese unless the user requests another language. Use UTF-8; source
  identifiers, API names, and test names follow the codebase's language.
- Serve one explicit objective at a time. Read the owning implementation,
  contracts, tests, relevant documentation, and Git state before editing.
- Preserve unrelated user work. Do not overwrite, roll back, delete, publish, or
  reformat unrelated changes without explicit authorization.
- Before a feature, refactor, deletion, dependency or schema change, batch edit,
  global configuration change, or other high-impact work, present the goal,
  users or stakeholders, MVP, non-goals, expected file scope, acceptance
  criteria, and risks, then wait for approval. One approval covers ordinary work
  in that plan; ask again only when scope or material risk changes.
- For active L1 or L2 work, bind implementation to the latest complete contract
  through `CONTRACT_REF` and `CONTRACT_REVISION`. Approval applies only to that
  revision. A new requirement or a material change to behavior, scope,
  acceptance, cost, security, or risk invalidates the current approval: stop,
  report the delta, and route through `$define-requirement` before editing it.
- Before creating a file, confirm that it is inside the approved component scope
  and serves a current acceptance criterion or bounded slice. A new file alone
  does not require a Guide update; a new durable module, entry point, ownership,
  command, interface, data, or risk boundary does.
- When ambiguity changes user-visible behavior, public contracts, cost, security,
  or scope, expose the interpretations and request a decision. Otherwise use the
  smallest reversible assumption and report it.
- Prefer the smallest coherent change that solves the approved problem. Do not
  add speculative features, abstractions, compatibility layers, dependencies, or
  documentation for possible future use.
- Never expose credentials, private endpoints, personal data, or confidential
  content in source, command arguments, fixtures, logs, screenshots, manifests,
  or reports.
- **Permission boundary:** read-only inspection and local validation do not grant
  authority for destructive operations or external writes. Verify the exact
  target and authorization first.
- **Error boundary:** distinguish implementation failures from environment,
  validation-path, and tool failures. Do not hide errors or repeat a materially
  identical failed attempt more than three times.
- **Evidence boundary:** claim only checks that actually ran. Distinguish static,
  mocked, build, integration, provider, device, and end-to-end evidence.
- **Trace boundary:** retain useful command results, decisions, and external
  identifiers in the task report or existing tracker; do not create permanent
  status files for routine work.

## 4. Route Work Through Repository Skills

Reusable workflows live under `.agents/skills/` and use progressive disclosure.
At session start, route with each Skill's `name` and `description`; load the full
`SKILL.md` only after its scope matches the task. Do not preload every Skill
body:

```text
unapproved or ambiguous change -> $define-requirement -> approval

route by approved objective:
  first template bootstrap -> $bootstrap-repository -> sync checkpoint
  substantive delivery -> $deliver-change
    -> $implement-change -> validation and final review -> $sync-project-guide
  one localized low-risk slice -> $implement-change -> sync decision
  guide or README only -> $sync-project-guide

reviewed local result + separately authorized Commit / Push / PR -> $publish-change
```

- `$define-requirement` classifies a request and creates the approval contract.
  It does not automatically create a PRD for every task.
- `$bootstrap-repository` replaces template context with verified project facts
  while retaining the personal engineering baseline.
- `$deliver-change` orchestrates an approved substantive change end to end.
- `$implement-change` performs a bounded coding slice with simple, surgical,
  goal-driven implementation discipline.
- `$sync-project-guide` decides separately whether current Agent guidance and
  user-facing README content must change. A check-only request reports required
  updates without editing; an approved workflow edits only its authorized files.
- `$publish-change` performs only the exact Commit, Push, or PR actions explicitly
  authorized by the user; it must not trigger implicitly.

At a workflow handoff or completion, report `STATUS`, `OBJECTIVE`, `SCOPE`,
`APPROVAL` (`not-required`, `pending`, or `confirmed`), `EVIDENCE`, `UNVERIFIED`,
`REMAINING_RISK`, and `NEXT_ROUTE`. This handoff envelope is not required for
simple L0 work that does not enter a repository Skill. For active L1 or L2 work,
also report `CONTRACT_REF` and `CONTRACT_REVISION`; do not copy the full contract
into every handoff.

Simple queries, read-only reviews, diagnosis without implementation, and trivial
mechanical fixes may follow the core contract directly. A localized low-risk
behavioral fix with a clear target and success check may use
`$implement-change` without a requirement-approval or end-to-end delivery
workflow only when it does not cross a security, permission, public-contract,
data-integrity, dependency, migration, destructive, or other high-impact
boundary. A client without native Skill discovery must read only the routed
`.agents/skills/<skill-name>/SKILL.md`, not every Skill body. If a Skill is
missing or unreadable, report that fact and follow the core contract; never claim
the Skill ran. An initially unclear bug may be inspected read-only first;
after inspection, use the low-risk direct route only if all its conditions are
proven, otherwise use `$define-requirement`.

## 5. Keep Architecture Current

`AGENTS.md` describes how the repository works now; it is not a changelog,
backlog, or implementation dump. Active requirements, approval revisions, slice
progress, blockers, and acceptance evidence belong in the approved contract or
checkpoint, not in `AGENTS.md`. Update every owning guide affected by the same
change when code changes any durable fact below; update the root too when the
fact is repository-wide:

- top-level layout, module ownership, service topology, or primary entry points
- the main request, data, event, or agent execution flow
- dependency direction, public contracts, protocols, or compatibility rules
- canonical setup, development, build, migration, or validation commands
- configuration sources, precedence, or important defaults
- data or storage ownership, schema boundaries, or migration responsibility
- repository workflow, Agent or Skill routing, or critical quality gates
- security boundaries, sensitive areas, generated-code ownership, or runtime
  behavior an agent must know to edit safely
- license or distribution boundaries

An internal refactor, formatting change, or small fix that leaves those facts
unchanged should produce `GUIDE_NO_UPDATE` with a reason, not documentation
churn. Make an independent README decision. Authorized changes end as
`GUIDE_UPDATED` / `README_UPDATED`; a check-only or out-of-scope finding ends as
`GUIDE_UPDATE_REQUIRED` / `README_UPDATE_REQUIRED`; unchanged surfaces end as
`GUIDE_NO_UPDATE` / `README_NO_UPDATE`. One change may affect both surfaces. Add
a deeper architecture document only when durable detail no longer fits the
orientation guide, and link to it instead of duplicating it.

## 6. Evidence-Based Delivery and Scaling

- Keep each change to one independently understandable, verifiable, and
  recoverable objective. Separate broad refactors or formatting from behavior
  changes when mixing them would obscure review.
- Define observable success before editing. For a bug, reproduce the failure or
  establish the best available baseline when practical.
- Add or update tests in proportion to risk and existing project practice. Run
  focused checks first, then the appropriate broader quality gate.
- Review every changed line in context before completion. Check user behavior,
  design, complexity, edge cases, tests, documentation, security, secrets,
  compatibility, generated files, and scope drift.
- Use structured cross-session state only for complex work that needs it. Prefer
  an existing Issue, PR, specification, or tracker over parallel TODO files.
  Keep the goal in the approved contract; a checkpoint needs only the contract
  reference and revision, current slice, allowed scope, dependencies, status,
  acceptance evidence, blocker, and next action. After context reduction,
  session resume, or uncertain continuity, reread the rules, current contract,
  latest checkpoint, and Git state; stop if a required source is unavailable or
  if their revisions or scopes disagree.
- Add module guides, scripts, a `Makefile`, specifications, decision records, or
  roadmaps only after repeated work or durable coordination proves the need.
- A scoped branch and PR are recommended for substantive work, but are not a
  universal requirement when the maintainer approves direct delivery. Platform
  protections should enforce mandatory checks where required.
- Final reports state what changed, files changed, checks and results,
  discoveries, unverified areas, remaining risks, and reusable rules supported
  by evidence.

## 7. This Template Repository

### Positioning and Flow

This repository is a cross-agent personal engineering standard packaged as a
GitHub template. It contains no application runtime or prescribed application
architecture.

```text
template snapshot
  -> requirement classification and approval
  -> verified repository bootstrap
  -> project-specific AGENTS.md operating map
  -> bounded delivery -> validation -> architecture sync
  -> optional explicitly authorized publication
```

### Repository Map

```text
AGENTS.md             English cross-agent authority and current template map
AGENTS.zh-CN.md       Human-facing Chinese translation
CLAUDE.md             Thin Claude Code import of AGENTS.md
README.md             English adoption guide and design rationale
README.zh-CN.md       Chinese adoption guide
LICENSE               MIT terms for this repository's original work
ATTRIBUTIONS.md        External-source, license, and inclusion-scope register
.agents/skills/       English-authoritative workflows with adjacent
                      human-facing Chinese translations
.github/workflows/    Read-only GitHub Actions validation for PRs and main
scripts/              Standard-library validation and regression tests
.gitignore            Minimal local-file protection
```

### Boundaries and Validation

- The template does not impose a framework, fixed documentation tree, universal
  TDD, mandatory PR workflow, or automatic PRD generation.
- This repository's original work is available under the root MIT `LICENSE`.
  External sources and their independently applicable terms are recorded in
  `ATTRIBUTIONS.md`; they are not relicensed by this repository. Copies or
  substantial portions of retained template material must preserve the MIT
  copyright and permission notice.
- Run `python3 scripts/validate-rules.py --template` after changing this
  template. The validator needs Python 3 and Git, but no third-party Python
  package. When changing the validator, first run
  `python3 scripts/test_validate_rules.py`. Also review external links when their
  content matters; validation intentionally makes no network requests.
- `.github/workflows/validate.yml` runs the regression tests plus template and
  portable validation for pull requests and pushes to `main`, using read-only
  repository permissions. Run the same checks locally before publication.
