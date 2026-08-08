# Stable Repository Rules for AI Coding Agents

This file is the stable repository authority for coding clients configured to
read it. Codex reads `AGENTS.md` natively; `CLAUDE.md` imports it for Claude
Code. Other clients require an explicit, verified route. `ARCHITECTURE.md` is
the current-facts map and `TASK.md` is the current L1/L2 work contract.
`AGENTS.zh-CN.md` is the human-facing Chinese translation.

## 1. Authority and Precedence

- Read this guide before repository work, then read the closest nested
  `AGENTS.md` governing the files in scope. A nested guide may refine local
  facts but may not weaken root safety, permission, or publication boundaries.
- `AGENTS.md` owns stable rules and routing. `ARCHITECTURE.md` owns verified
  current repository facts. An approved `TASK.md` owns the current objective,
  scope, acceptance, and checkpoint. None of these files can override a safer
  root rule.
- Source and executable tests are evidence of current behavior. An approved
  Task is evidence of intended behavior. Report material drift between them.
- Do not turn assumptions, temporary progress, or historical detail into
  `AGENTS.md` or `ARCHITECTURE.md`.

## 2. Progressive Reading and Recovery

Use this order and load only what the current route needs:

```text
1. root and closest AGENTS.md
2. Skill name and description for routing
3. selected Skill body only
4. exact CONTRACT_REF and ARCHITECTURE_REF for L1/L2 work
5. owning source, tests, configuration, documentation, and Git state
```

- L0 queries and exact low-risk inspection may stop after the relevant rules
  and source context; do not load Task or the full architecture map by habit.
- L1/L2 work uses `TASK.md` by default. The handoff must provide an exact
  `CONTRACT_REF` when another approved task location is used; never scan the
  repository and guess.
- Before Bootstrap or implementation, read the relevant `ARCHITECTURE_REF`.
  Use the source and executable tests to correct stale architecture facts, then
  route the correction to `$sync-project-guide`.
- After context reduction, session resume, or uncertain continuity, reread
  this guide, the exact Task, the exact Architecture reference, the latest
  checkpoint, and Git status. Stop if any source is missing or if revision,
  scope, or approval disagrees.

## 3. Bootstrap This Template

This repository is a reusable GitHub template. For an approved first bootstrap
of a derived repository, use `$define-requirement` when the initial scope needs
approval, then `$bootstrap-repository`.

Bootstrap must:

1. inspect the real repository before describing it;
2. preserve this stable working contract, Skill routing, evidence boundary,
   architecture-sync rule, and publication boundary;
3. replace template facts in `ARCHITECTURE.md` with verified project facts;
4. keep `AGENTS.md` focused on stable rules instead of appending a project map;
5. keep `CLAUDE.md` as a thin import and retain the Skills used by the project;
6. preserve applicable license and attribution notices; and
7. re-inspect the first landed vertical slice and synchronize Architecture.

Do not invent commands, owners, modules, paths, future directories, or
validation results. Omit empty architecture sections. Keep user-facing setup
and behavior in README files.

## 4. Core Working Contract

- Reply in Chinese unless the user requests another language. Use UTF-8; source
  identifiers, API names, and test names follow the codebase's language.
- Serve one explicit objective at a time. Read the owning implementation,
  contracts, tests, relevant documentation, and Git state before editing.
- Preserve unrelated user work. Do not overwrite, roll back, delete, publish,
  or reformat unrelated changes.
- Before a feature, refactor, deletion, dependency or schema change, batch edit,
  global configuration change, or other high-impact work, present the goal,
  users or stakeholders, MVP, non-goals, expected scope, acceptance criteria,
  validation, and risks, then wait for approval.
- L1/L2 implementation requires an exact `CONTRACT_REF`, a positive
  `CONTRACT_REVISION`, `APPROVED_REVISION` equal to it, and confirmed approval.
  Approval applies only to that revision. A material change invalidates it.
- The default L1/L2 contract file is `TASK.md`. Updating the approved Task and
  its Chinese translation is workflow state, not permission to modify product
  files outside the approved scope.
- Before creating a file, map it to the approved scope and an acceptance
  criterion or bounded slice. A new durable module, entry point, ownership,
  command, interface, data boundary, or risk boundary also requires
  Architecture synchronization.
- When ambiguity changes user-visible behavior, public contracts, cost,
  security, or scope, expose the alternatives and request a decision. Otherwise
  use the smallest reversible assumption and report it.
- Prefer the smallest coherent change. Do not add speculative features,
  abstractions, compatibility layers, dependencies, or future-proofing.
- Never expose credentials, private endpoints, personal data, or confidential
  content in source, arguments, fixtures, logs, screenshots, manifests, or
  reports.
- Distinguish permission, implementation, environment, validation-path, and
  tool failures. Do not repeat a materially identical failed attempt more than
  three times.
- Claim only checks that actually ran and distinguish static, mocked, build,
  integration, provider, device, and end-to-end evidence.

## 5. Route Work Through Skills

Reusable workflows live under `.agents/skills/` and use progressive disclosure.
At session start, route with each Skill's `name` and `description`; load the
full English `SKILL.md` only after its scope matches the task. A client without
native discovery reads only the selected file.

```text
unapproved or ambiguous change -> $define-requirement -> approval

first template bootstrap -> $bootstrap-repository -> architecture checkpoint
approved substantive delivery -> $deliver-change
  -> $implement-change -> integrated validation -> $sync-project-guide
one exact low-risk slice -> $implement-change -> sync decision
guide, architecture, or README only -> $sync-project-guide

explicit Commit / Push / PR authority -> $publish-change
```

- `$define-requirement` classifies work and produces the latest complete
  contract. It does not create a PRD for every task.
- `$bootstrap-repository` replaces template context with verified project facts
  in Architecture while retaining the stable rules.
- `$deliver-change` owns bounded slices, Task checkpoints, integration evidence,
  and final review for approved substantive work.
- `$implement-change` performs one bounded coding slice and stops on scope or
  safety escalation.
- `$sync-project-guide` makes independent Guide, Architecture, and README
  decisions; check-only mode never edits.
- `$publish-change` performs only the exact external Git actions explicitly
  authorized. Completion never grants publication authority.

## 6. Task and Handoff Protocol

`TASK.md` is required for approved L1/L2 work and stays `IDLE` for a template or
repository with no active task. Its control fields are `TASK_ID`, `STATUS`,
`CONTRACT_REF`, `CONTRACT_REVISION`, `APPROVED_REVISION`, `APPROVAL`,
`ARCHITECTURE_REF`, and `EXTERNAL_REF`.

- `ACTIVE` and `COMPLETE` require confirmed approval and equal revisions.
- `BLOCKED` stops implementation and names the blocker and next route.
- A material requirement change increments the revision only in the newly
  approved complete contract; do not silently edit the old contract in place.
- Checkpoints contain one current slice, evidence mapped to acceptance IDs,
  unverified behavior, blocker, and one next action. They do not duplicate the
  full contract or raw logs.
- One branch or Worktree has one active Task. Concurrent work must provide an
  exact reference and must not rely on repository-wide discovery.
- On completion, preserve final evidence in the delivery report, PR, or chosen
  tracker, then restore the Task and translation to `IDLE` before closing it.

At workflow handoff or completion, report:

```text
STATUS
OBJECTIVE
SCOPE
APPROVAL
CONTRACT_REF
CONTRACT_REVISION
ARCHITECTURE_REF
EVIDENCE
UNVERIFIED
REMAINING_RISK
NEXT_ROUTE
```

L0 work that never enters a repository Skill does not need this envelope.

## 7. Keep Durable Facts in the Right File

Ask: “Must the next Agent know this fact before safely editing the affected
area?” Then use the narrowest owner:

- stable permissions, safety, routing, and stop conditions -> `AGENTS.md`;
- current layout, ownership, flow, commands, configuration, data, protocol,
  security, generated-code, license, or runtime facts -> `ARCHITECTURE.md`;
- current goal, scope, approval, acceptance, slice, blocker, and evidence ->
  `TASK.md`;
- user-facing setup, usage, and adoption -> README;
- long-term evidence and history -> Issue, PR, report, or chosen tracker.

Ordinary file changes, implementation trivia, temporary progress, and future
plans do not update AGENTS or Architecture. Add nested guides only when a
subtree has genuinely distinct technology, commands, ownership, architecture,
or risk.

`$sync-project-guide` reports three independent decisions:
`GUIDE_UPDATED` / `GUIDE_UPDATE_REQUIRED` / `GUIDE_NO_UPDATE`,
`ARCHITECTURE_UPDATED` / `ARCHITECTURE_UPDATE_REQUIRED` /
`ARCHITECTURE_NO_UPDATE`, and
`README_UPDATED` / `README_UPDATE_REQUIRED` / `README_NO_UPDATE`.

## 8. Evidence and Publication Boundaries

- Define observable success before editing. Run focused checks first, then the
  appropriate broader quality gate.
- Review every changed line and complete Diff in context, including behavior,
  tests, documentation, security, compatibility, generated artifacts, and
  scope drift.
- Read-only inspection and local validation do not grant external-write or
  destructive authority.
- Commit, Push, PR, Merge, Release, Tag, Force Push, branch deletion, and Issue
  changes require their own explicit authorization as applicable.
- Do not claim a provider, database, device, integration, or end-to-end result
  from mocks, static analysis, or plausible output.

## 9. Validate This Standard

```text
python3 scripts/test_validate_rules.py
python3 scripts/validate-rules.py --template
python3 scripts/validate-rules.py
```

On Windows, `python` can replace `python3` when it points to Python 3. The
validator uses only the standard library and Git, checks the bilingual rule
surface and local links, and makes no network requests. An LF workspace or CI
is authoritative when Windows `core.autocrlf` causes the known exact line-ending
false positives for `LICENSE` and `CLAUDE.md`.

The template does not promise that a prompt rule can force a client to reread
files after context compression. It provides explicit durable sources,
revision checks, checkpoints, and stop conditions; platform Hooks or a Harness
would be required for enforcement outside the Agent's decision loop.
