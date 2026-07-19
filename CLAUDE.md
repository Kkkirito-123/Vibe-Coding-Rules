# Repository Guide for AI Coding

## 1. Authority

This file is the single source of truth for repository-wide AI collaboration.
`AGENTS.md` is only the entry pointer. `CLAUDE.zh-CN.md` is a human-facing
translation and is not operational authority.

Approved English rules define intended constraints. Source code and executable
tests are evidence of current behavior. If they conflict, report the mismatch and
stop before making the disputed assumption.

## 2. Working Rules

- Reply to the user in Chinese unless another language is requested.
- Use UTF-8. Keep source identifiers, code comments, API names, and test names in
  English unless language is part of runtime behavior.
- Read the owning implementation, public contracts, tests, and relevant rules
  before editing.
- Keep each change focused on one explicit objective. Do not add adjacent features
  without approval.
- Preserve user work. Never overwrite, revert, delete, stage, or publish unrelated
  changes.
- Before a new feature, refactor, deletion, dependency change, batch edit, global
  configuration change, schema migration, or new top-level directory, present a
  plan and wait for confirmation.
- A plan states: goal, users, MVP, non-goals, file scope, acceptance criteria, and
  risks/tradeoffs.
- Every code change requires proportionate verification. Say explicitly when a
  path could not be tested.

## 3. File and Directory Discipline

Before creating a file or directory, answer all four questions:

1. Which existing capability owns it?
2. Why can the current owner not hold the change cleanly?
3. Who imports, calls, reads, or maintains it?
4. Which test or validation proves its purpose?

If those answers are unclear, do not create it.

- Fit new work into an existing owner before adding a directory.
- Do not create a new top-level directory without explicit approval.
- Do not use `common/`, `shared/`, `utils/`, or `misc/` as dumping grounds.
- Do not create `docs/`, `plans/`, `reports/`, or temporary-note trees for one-off
  work. Put durable user guidance in README and durable agent rules here.
- Give every module one owner and one primary reason to change.
- Split code by responsibility, dependency, protocol, or test boundary—not by an
  arbitrary line-count target.
- Keep public exports intentional and language-appropriate. Do not expose internal
  helpers accidentally.
- Delete apparently unused code only after checking imports, dependency injection,
  configuration, runtime registration, and tests.

## 4. Architecture Boundaries

Use this dependency direction when the corresponding concerns exist:

```text
interface / UI / API / CLI
        -> application / use cases
        -> domain or capability contracts
        <- adapters / infrastructure
```

- Names may vary; ownership and dependency direction may not.
- Do not create empty layers merely to match the diagram.
- Interfaces translate input and output; they do not own business truth.
- Application code coordinates use cases; it does not contain provider grammar.
- Core contracts and policies do not import UI code, provider SDKs, or concrete
  persistence implementations.
- Adapters isolate external services, models, devices, storage engines, and wire
  formats.
- One composition root wires concrete implementations.
- Each state, lifecycle, and completion decision has one authoritative owner.
- Read models, facades, and status views do not perform hidden writes.
- In AI systems, model output is a proposal; observable state and explicit
  evidence determine completion.
- Vendored third-party source stays pinned and isolated. Package dependencies use
  reviewed constraints and lockfiles when supported.

## 5. Code Standards

- Prefer explicit, cohesive, unsurprising code over clever abstraction.
- Add abstractions only for a real boundary or repeated behavior—not anticipated
  future reuse.
- Keep orchestration thin. Move provider-specific parsing and payload conversion
  to the owning adapter.
- Validate typed configuration and external input at ingress.
- Reject unknown implementation or provider identifiers; avoid scattered
  `if/elif` or `switch` branches in generic controllers.
- Preserve error context. Do not swallow exceptions or convert failure into false
  success.
- Comments explain intent, constraints, or non-obvious tradeoffs; they do not
  narrate obvious syntax.
- Preserve compatibility unless an approved migration defines the break and
  rollback path.

## 6. Safety and Side Effects

- Never put credentials or private endpoints in source, argv, fixtures, logs,
  screenshots, manifests, or result artifacts.
- Validate permissions and scope before external writes or irreversible actions.
- Use read-before-write where applicable.
- When retry can duplicate an external action, define idempotency and an explicit
  uncertain-outcome or recovery state.
- Fail closed when identity, permission, freshness, action, or evidence cannot be
  validated.
- Logs and support artifacts must be useful without exposing secrets or user data.

## 7. Testing and Validation

- Tests mirror the owning capability, not the internal file that happened to
  change.
- Cover success and relevant rejection, failure, timeout, retry, and recovery
  behavior.
- Use architecture tests when dependency direction is important enough to protect.
- Do not claim real-device, network, provider, or end-to-end validation when only
  a mock or static inspection ran.
- Run focused checks first, then the repository's full quality gate when one
  exists.
- Inspect the final diff for secrets, generated files, unrelated edits, accidental
  public APIs, and whitespace errors.

## 8. Documentation and Language

- This template maintains English and Simplified Chinese only.
- README is for users; CLAUDE is for AI collaboration rules. Do not duplicate
  detailed product documentation across both.
- Keep English authority and its Chinese translation synchronized.
- Update documentation only when behavior, public interfaces, setup, or repository
  boundaries change.
- Do not create a new document when an existing authoritative section is the
  correct owner.

## 9. Delivery

A completion report states:

- what changed
- which files changed
- how it was verified
- discovered issues
- remaining risks
- one reusable rule, if a real new lesson was found

Completion comes from evidence, not model prose, process exit alone, or UI
counters. Keep commits and pull requests small enough to review as one coherent
change.

## 10. Project-Specific Rules

Add only confirmed project-specific facts here: repository positioning, directory
owners, canonical commands, sensitive areas, and compatibility constraints. Keep
this section short. If facts can be derived from code and tests, inspect them; ask
the user only when an unknown choice would materially change the result.
