# Reusable AI Coding Repository Guide

## 1. Authority and Scope

This file is the single source of truth for generic AI collaboration rules in
this repository. `AGENTS.md` is only a thin entry pointer. `PROJECT.md`, when
present, owns project-specific facts and is subordinate to this contract. Files
ending in `.zh-CN.md` are human-facing translations and are not operational
authority.

The repository root is canonical. Approved English authority files define
intended constraints and boundaries. Source code and executable tests are
evidence of current behavior, not permission to override those constraints. If
authority and executable behavior conflict, report the mismatch and stop before
making the disputed assumption. Generated output, old comments, local runtime
state, and historical notes are not authority. If a `ROADMAP.md` exists, it is
authoritative only for the delivery stages and migrations in its declared scope.

These rules are technology-neutral. Adapt names to the project, but preserve the
ownership, dependency, safety, evidence, and validation boundaries below. Do not
create empty architecture layers merely to match an example.

## 2. Default Collaboration Rules

- Reply to the user in Chinese unless they request another language.
- Read existing implementation, tests, configuration, and authority files before
  writing code. Do not design from filenames or assumptions alone.
- Keep each change focused on one explicit objective. Do not silently expand the
  product scope or add adjacent capabilities.
- Before a new feature, refactor, project initialization, deletion, dependency
  change, batch edit, global configuration change, or schema migration, present a
  Chinese plan and wait for user confirmation.
- Read-only inspection, focused tests, explanations, and obvious small bug fixes
  may proceed directly when they do not broaden scope.
- Preserve user work. Never overwrite, revert, delete, stage, commit, or publish
  unrelated changes.
- Prefer reversible steps. External writes, messages, releases, repository
  creation, and other material side effects require explicit user authority.
- Every implementation change requires proportionate verification. State clearly
  when a path could not be verified.
- English authority changes and their `.zh-CN.md` translations must be updated in
  the same documentation change.

Required plan fields:

```text
本次目标
用户 / 干系人
MVP 范围
不做什么
预计文件结构或改动范围
验收标准
风险与取舍
```

Required completion report fields:

```text
改了什么
改了哪些文件
如何验证
发现的问题
剩余风险
可沉淀的新规则
```

## 3. Reusable Architecture Contract

### 3.1 Structural invariants

- Every state, lifecycle, decision, and acceptance concern present in the project
  has exactly one authoritative owner. An integration may add a view, adapter, or
  policy, but not a parallel source of truth or completion authority. In AI/agent
  projects this applies explicitly to task state, runtime, planning, memory, the
  agent loop, and acceptance.
- Every module has one primary reason to change. Split by ownership, dependency,
  protocol, or test boundary rather than by an arbitrary line-count threshold.
- Dependencies point from entrypoints and infrastructure toward stable contracts.
  Domain-neutral contracts and policies do not import UI code, provider SDKs, or
  concrete storage implementations. Composition roots wire implementations.
- In model-backed or AI/agent systems, model output is a proposal, not truth.
  Observable state and explicit acceptance evidence determine progress and
  completion.
- External variability stays at the edge. Provider payloads, model grammar,
  device protocols, storage engines, and third-party runtimes live behind adapters.
- Permission, failure, evidence, recovery, observability, and usage boundaries are
  designed before implementation, not appended as incidental logging afterward.

### 3.2 Concern ownership

| Concern | Default owner | Must not own |
| --- | --- | --- |
| User, API, UI, CLI, or channel interaction | interface, `gateway/`, or `app/` | domain truth, provider grammar |
| Use-case coordination and composition | application service or composition root | provider-specific parsing |
| Business rules, contracts, and policies | domain or capability core | UI and concrete SDK clients |
| Runtime lifecycle or workflow orchestration | application/runtime owner | presentation state |
| External service, model, device, or format | owning capability's `adapters/` | global decision authority |
| Bounded external action | capability port plus permission/side-effect policy | global lifecycle control |
| Durable state and schema | persistence or `storage/` | domain planning or presentation logic |
| Read-only inventory and status | facade, query model, or projection | writes and hidden execution |
| Traces, evaluation, health, support evidence | `observability/` or `evals/` | production acceptance override |
| Vendored upstream source | pinned `third_party/` root or isolated process | repository rules and domain truth |

### 3.3 Dependency direction

```text
interface / UI / API / CLI
        -> application services / use cases
        -> domain or capability-core contracts and policies
        -> ports for external capabilities

adapters / infrastructure -> implement ports
composition root -> wires concrete implementations
facades / query models -> read authoritative state
vendored third-party code -> isolated behind an adapter or process boundary
```

The equivalent pattern is valid in object-oriented, functional, service-oriented,
frontend, backend, mobile, desktop, data, and agent projects. Names may change;
the dependency direction must not.

### 3.4 Reusable capability slice

```text
<source-root>/
  <capability>/
    public-entry                   language-appropriate exports or package surface
    contracts                      feature-facing values/protocols, when needed
    service or use-case            thin application coordination
    policy                         pure configurable decisions, when needed
    adapters/
      registry                     explicit supported implementation selection
      <provider>/                  provider payload/parser/client modules
  runtime/                         only when a real lifecycle owner is needed
  persistence/                     storage implementations behind ports
  observability/                   trace, health, evaluation, support evidence
<test-root>/                       tests named for the owning boundary
third_party/                       only for pinned vendored upstream source
```

Use only files and folders justified by a real boundary. Feature-local adapters
stay beside the owning feature. Move them to a shared layer only when a real
shared owner exists. Do not create `common/`, `shared/`, or `utils/` dumping
grounds.

Split provider prompt construction, payload translation, media handling,
coordinate conversion, response parsing, and transport clients when they have
independent reasons to change. Generic relays, windows, controllers, and runtimes
must not absorb provider-specific behavior.

### 3.5 Implementation rules

- When a capability crosses a real boundary, define its smallest stable contract
  and pure policies first, implement edge adapters second, wire them in one
  composition root third, and expose entrypoints last.
- When implementations are selectable or provider-specific, use an explicit
  registry or typed profile. Reject unknown identifiers; do not scatter provider
  `if/elif` or `switch` branches through generic controllers.
- Keep configuration typed and validate it at ingress. Secrets stay in approved
  environment or in-memory boundaries and out of argv, source, manifests, logs,
  traces, screenshots, fixtures, and result artifacts.
- When safety or correctness depends on an action, permission, response,
  identity, freshness claim, or evidence, validation fails closed. A safe wait,
  rejection, or explicit unknown state is preferable to invented success or a
  guessed action.
- Work that must survive interruption persists checkpoints and, when audit or
  replay semantics require it, append-only events. Recovery uses durable state
  rather than hidden process memory.
- Externally visible side effects declare permission and idempotency semantics.
  Use read-before-write where applicable and an outbox or explicit
  uncertain-outcome state when retry or recovery could duplicate the action.
- Vendored third-party source stays pristine and pinned. Integrate it through
  documented interfaces, a process/network boundary, or an integrity-bound
  runtime copy. Package-manager dependencies use reviewed constraints and a
  committed lockfile when the ecosystem supports one.
- Record the identities, failures, evidence, and resource usage relevant to the
  project's actual runtime without recording secrets. Comparative tests freeze
  every variable not intentionally under test.
- Expose intentional public imports through the owning package surface. Private
  helpers remain private and do not become accidental cross-layer APIs.

### 3.6 Required architecture gate

Before coding a feature or refactor, answer:

```text
capability and single owner
applicable authoritative state, lifecycle, memory, and acceptance owners or N/A with reason
existing extension seam and dependency direction
external dependencies, secrets, permissions, and side effects
planned files and public API
success, rejection, failure, recovery, and evidence tests
explicit non-goals and deferred capabilities
```

If this gate reveals a second source of truth, reversed dependency, or new
cross-layer authority, stop and revise the design before implementation.

### 3.7 Reusable anti-patterns

- one file combining UI, orchestration, provider client, parser, persistence, and
  evaluation
- direct provider SDK calls scattered across business logic
- an AI/agent integration introducing a parallel planner, memory store, task store, or agent loop
- model prose, process exit, or UI counters used as completion proof
- silent fallback after malformed, unsafe, stale, or identity-mismatched input
- magic thresholds presented as industry standards instead of configurable,
  observable, calibration-required engineering defaults
- edits to pinned upstream source when an adapter can express the change
- folders or abstractions created without an owner, consumer, or executable test

## 4. Vibe-Coding Execution Protocol

### Before coding

1. Restate the objective and explicit non-goals.
2. Locate the current owner, truth source, lifecycle, and extension seam.
3. Inspect the owning code, public contracts, focused tests, and relevant docs.
4. Classify external dependencies, secrets, permissions, side effects, and data
   retention.
5. Present the required plan and acceptance criteria; wait when confirmation is
   required.

### During coding

1. Complete the smallest vertical slice from contract to verification.
2. Keep orchestration thin and provider-specific logic at the edge.
3. Preserve backward compatibility unless an approved migration says otherwise.
4. Add success, rejection, failure, and recovery behavior together.
5. Stop when new authority, scope, destructive action, or user choice is required.

### After coding

1. Run focused tests and architecture boundary checks.
2. Run the repository's full quality gate when available.
3. Inspect the final diff for secrets, generated artifacts, unrelated changes, and
   accidental public APIs.
4. Update authority documentation only when behavior or boundaries changed.
5. Report outcomes, verification evidence, discovered issues, remaining risks,
   and the next reusable rule.

## 5. Testing and Delivery Contract

- Tests mirror the owning boundary, not the internal file that happened to change.
- Contract and policy tests cover deterministic behavior without external systems.
- Adapter tests cover payload translation, malformed input, provider errors, and
  safe fallback behavior.
- Lifecycle tests cover restart, retry, cancellation, timeout, duplicate delivery,
  partial failure, and recovery when those states are in scope.
- Architecture tests enforce dependency direction and prevent forbidden imports.
- Comparative evaluation records the evaluator identity and freezes non-test
  variables.
- A passing focused test is not a substitute for the full quality gate.
- Never claim a path was tested when it was only inspected, mocked, or simulated.

## 6. Project-Specific Authority

`PROJECT.md` owns the project name, purpose, stakeholders, technology stack,
entrypoints, source/test roots, applicable state owners, quality command,
sensitive paths, and delivery constraints. Before the first substantive
implementation it must be marked `CONFIGURED`, and no applicable required field
may remain `UNSET`. A concern that does not apply is recorded as `N/A` with a
reason. The supplied automation creates the safe unconfigured seed; the agent
then completes it from inspected evidence and user-confirmed choices.

For an established repository, derive project facts from code and tests and ask
only when an unknown choice would materially change the result. Project-specific
rules may specialize this contract but may not silently weaken it. Every approved
exception records its owner, reason, risk, validation, and removal or review
condition.
