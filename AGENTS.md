# Repository Guide for AI Coding Agents

This file is the repository-wide source of truth for Codex, Claude Code, Kimi
Code, and other coding agents. `CLAUDE.md` imports it for Claude Code.

## 1. Authority and Bootstrap

- Read this file before repository actions. A nearer `AGENTS.md` may add
  subtree-specific commands or constraints but may not weaken root rules.
- `AGENTS.zh-CN.md` is the human-facing Chinese translation. Keep it synchronized;
  this English file remains operational authority.
- Source and executable tests show current behavior. Approved specifications and
  designs show intended behavior. Report drift instead of silently choosing one.
- Secrets, generated output, caches, and runtime data are never authority.

For the first approved bootstrap of a repository created from this template:

1. Inspect the root, manifests, source, tests, CI, scripts, docs, and Git status.
2. Replace the complete **Template Repository Profile** below with verified
   project positioning, owners, commands, material architecture boundaries,
   sensitive areas, compatibility constraints, and validation expectations.
3. Replace template-specific README content with the real product overview and
   quick start. Keep only the languages and tool adapters the project supports.
4. Do not invent choices or create empty trees. Before the first vertical slice
   is complete, recheck and record the directories, commands, and validation that
   actually landed.

## 2. Core Working Contract

- Reply in Chinese unless the user requests another language. Use UTF-8; keep
  source identifiers, code comments, API names, and test names in English unless
  language is part of runtime behavior.
- Read the owning implementation, contracts, tests, and relevant rules before
  editing. Keep one change focused on one approved objective.
- Preserve user work. Do not overwrite, revert, delete, stage, or publish
  unrelated changes.
- Before a feature, refactor, deletion, dependency or schema change, batch edit,
  global configuration change, new top-level directory, or other high-impact
  change, present a plan and wait for approval.
- The plan states the goal, users or stakeholders, MVP, non-goals, file scope,
  acceptance criteria, and risks or tradeoffs. One approval covers ordinary work
  listed in that plan; ask again only when scope or material risk changes.
- Never expose credentials or private endpoints in source, command arguments,
  fixtures, logs, screenshots, manifests, or results. Validate permission and
  scope before external writes or irreversible actions.

## 3. Adaptive Workflow

| Change | Required path |
| --- | --- |
| Explanation or diagnosis | Inspect and report evidence; do not mutate state. |
| New repository or product | Confirm problem, users, MVP, non-goals, acceptance, assumptions, and risks; bootstrap; deliver one working vertical slice. |
| Small behavior-restoring fix | Establish expected behavior from an approved specification, failing test, stable reproduction, or explicit user acceptance; fix and run focused checks. |
| User-visible feature or internal refactor | Confirm scope and invariants; update active authority when needed; implement a vertical slice; run regression checks. |
| Public API, schema, permission, security, expensive provider, or core-stack change | Obtain separate technical approval with migration, recovery, or rollback evidence. |

- Use a time-boxed proof of concept only when feasibility is genuinely unknown;
  treat it as evidence, not production architecture.
- Create product or technical documents only when approved intent or decisions
  need durable ownership. Keep them current; do not create `v2` or `final` copies.
- A behavior-restoring bug does not need a new PRD unless its authority is wrong
  or ambiguous.

## 4. Information and File Ownership

| Information | Default owner |
| --- | --- |
| User value, setup, and quick start | `README.md` |
| Agent orientation, commands, boundaries, and validation | `AGENTS.md` |
| Approved product intent or current MVP design | A populated specification or design, only when needed |
| Backlog and discussion | Issues or the selected tracker |
| Change and review evidence | Diff and commit; branch and PR when used |
| Multi-PR delivery stages | One roadmap, only for a long-lived program |
| Runtime progress | Durable state, events, or checkpoints—not Markdown TODOs |
| Executable behavior | Source and tests |

Before a new top-level directory, public boundary, or non-obvious file, identify
its owner, consumer, reason existing owners cannot hold it, and validation.
Ordinary source and test files already covered by an approved plan do not require
separate user-facing justification.

- Do not pre-create a fixed `docs/` tree, status/TODO files, ADR folders, scripts,
  or tests merely because a large-project guide lists them.
- Do not duplicate shared rules in `AGENTS.md`, `.cursorrules`, `.ai-rules`, and
  README. Add a tool-specific file only for behavior the shared authority cannot
  express.
- Keep schemas, enums, and protocol facts executable where possible. Do not turn
  `common/`, `shared/`, `utils/`, or `misc/` into dumping grounds.

## 5. Implementation and Validation

- Derive the repository's real architecture; do not force a generic clean,
  hexagonal, layered, microservice, or other preset layout.
- Give each module one primary owner and reason to change. Preserve established
  dependency direction and public contracts. Add abstractions only for real
  boundaries or repeated behavior.
- Validate typed configuration and untrusted input at ingress. Preserve error
  context; never convert failure into false success. Define idempotency or an
  uncertain-outcome recovery path for retryable side effects.
- In AI systems, model output is a proposal; observable state and explicit
  evidence determine completion. Keep vendored third-party source pinned and
  isolated when practical.
- Discover canonical project commands instead of inventing a universal toolchain.
  Add tests in proportion to risk and existing practice; do not impose universal
  TDD, but require executable evidence for changed behavior when feasible.
- Run focused checks, then the existing full quality gate when appropriate. Never
  claim real-device, network, provider, database, or end-to-end validation from
  mocks or static inspection alone.
- Inspect the final diff for secrets, generated files, unrelated edits,
  compatibility breaks, accidental public APIs, and whitespace errors.

## 6. Git and Delivery

- Start substantive work from an up-to-date default branch and keep each change
  or review unit focused on one objective.
- A scoped branch and PR are recommended for completed features and substantive
  changes, but are not mandatory when the project or user approves direct
  delivery. Direct delivery still requires equivalent diff review and validation.
- When a PR is used, keep revisions for the same objective on its source branch;
  use Draft PR for early discussion or unfinished gates.
- Keep the default branch runnable. Prefer squash merge unless project rules say
  otherwise. Never rewrite shared history without approval and a recovery plan.

A completion report states what changed, which files changed, validation,
discoveries, remaining risks, and any genuinely reusable lesson. Completion comes
from evidence, not model prose, process exit alone, or UI counters.

## 7. Scale Only When Needed

- **Small repository:** maintain one root rule authority; no module guide. Keep
  only supported thin tool adapters, translations, README, source, and tests.
- **Standard product:** add populated product or technical design only for durable
  approved intent or decisions.
- **Large repository or monorepo:** add local `AGENTS.md` only for an independently
  owned subtree with distinct commands, technology, architecture, or risk. Keep
  the root as an orientation layer and depth near its owner.
- Add a `Makefile`, package script, `scripts/`, or roadmap only when it makes
  repeated commands or multi-PR delivery materially more reproducible.

## 8. Template Repository Profile

This repository is a reusable GitHub template for adaptive AI-assisted
development. It contains guidance and translations only; it has no runtime,
framework, generated tree, or mandatory technology stack.

- `AGENTS.md` is the English cross-agent authority.
- `AGENTS.zh-CN.md` is its synchronized Chinese translation.
- `CLAUDE.md` imports the shared authority for Claude Code.
- `README.md` and `README.zh-CN.md` explain adoption.
- Validation is Markdown review, path/link checks, `git diff --check`, and secret
  and scope inspection.

Replace this entire profile with verified project facts during the first approved
bootstrap of a derived repository.
