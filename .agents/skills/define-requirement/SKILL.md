---
name: "define-requirement"
description: "Use before implementing an unapproved or ambiguous feature, refactor, multi-file change, dependency or schema change, destructive action, or other high-impact work that needs a bounded contract and approval. Do not use for read-only work, diagnosis without implementation, an exact localized low-risk fix, or work with an approved change contract."
---

# Define Requirement

Turn a raw request into the smallest decision-ready change contract. Decide how
much specification is justified; do not make a permanent PRD the price of every
small change.

## Optional Unknowns Discovery

Use this mode only for complex, unfamiliar, failure-prone, or materially
uncertain L1/L2 work. Do not use it for L0 work or an explicitly low-risk task
whose relevant facts are already clear.

1. Inspect the source, tests, configuration, and authoritative documentation
   before asking about repository facts that can be verified locally.
2. Keep unresolved items in the conversation using this compact record; do not
   create a permanent ledger:

   ```text
   UNKNOWN: the missing fact or decision
   IMPACT: why it changes scope, architecture, security, or acceptance
   EVIDENCE: what was inspected or what is still missing
   STATE: unresolved | assumed | accepted
   ```

3. Ask one blocking question at a time, explaining why its answer matters. Ask
   non-blocking questions together only when there are at most three.
4. Move to `READY_FOR_APPROVAL` only after every material unknown is resolved,
   stated as a reversible assumption, or explicitly accepted by the user.
   Remain `NEEDS_INPUT` while a blocking unknown is unresolved.

## Workflow

1. Read the root and applicable nested `AGENTS.md`. Inspect only enough existing
   implementation, contracts, tests, documentation, and task context to avoid
   planning from fiction. Do not edit implementation during requirement
   definition.
2. Classify the request:
   - **L0 — no requirement approval:** read-only work, diagnosis without a
     requested fix, a trivial mechanical repair, or a localized low-risk repair
     whose intended behavior, target, and success check are already clear. It
     must not cross a security, permission, public-contract, data-integrity,
     dependency, migration, destructive, or other high-impact boundary. Use the
     core contract directly for read-only or mechanical work and
     `$implement-change` for the behavioral repair; no PRD or full change
     contract is required.
   - **L1 — change contract:** a normal feature, refactor, multi-file fix,
     routine patch or minor dependency update, behavior-neutral lockfile
     maintenance, or other substantive change that needs one explicit approval
     before delivery. Keep the contract in the conversation by default; all
     dependency work still receives risk-based validation.
   - **L2 — durable specification:** cross-service or multi-session work, public
     API or schema changes, adding or removing a production dependency, a major
     or core-runtime upgrade, dependency changes with security, license, cost,
     compatibility, or migration effects, permission changes, data migration,
     destructive behavior, expensive providers, several stakeholders, or a
     decision that needs long-lived ownership.
   For L0, report `ROUTE_L0` with the exact direct route and stop this workflow;
   no approval artifact is required.
3. Resolve only material ambiguity. When interpretations would change user
   behavior, public contracts, cost, security, or scope, use Unknowns Discovery
   when its conditions apply; list the alternatives and request a decision.
   Otherwise state the smallest reversible assumption. When this workflow was
   entered because an active requirement changed, compare it with the previous
   approved contract, report only the material delta, preserve unchanged facts,
   increment `CONTRACT_REVISION`, and return approval to `pending`.
4. Produce the change contract:
   - `CONTRACT_REF`: the current conversation for short L1 work, or the existing
     Issue, PR, specification, design, or tracker for durable work
   - `CONTRACT_REVISION`: start at `1` and increment for every material contract
     change; never reuse approval from an earlier revision
   - goal
   - users or stakeholders
   - MVP
   - non-goals
   - expected file or component scope
   - approval state
   - observable acceptance criteria
   - risks and trade-offs
   - assumptions, open decisions, and validation approach
5. Decide the artifact:
   - L0: no requirement artifact
   - L1: conversation contract unless the repository already has an approved
     source of truth that must be updated
   - L2: propose the existing Issue, specification, design, or tracker to update;
     if none exists, propose a path and contents, then wait for approval before
     creating it
6. Present the latest complete contract as `READY_FOR_APPROVAL`, or report
   `NEEDS_INPUT` with only the blocking decisions. Approval applies only to that
   latest complete revision: an ambiguous acknowledgement or permission to keep
   inspecting is not approval. Record approval against `CONTRACT_REVISION`; do
   not start implementation until the user explicitly confirms that revision.
7. After approval, persist an L2 specification only when that artifact was part
   of the approved scope. If the user asked only for requirements or a PRD,
   report the artifact and stop. Otherwise route the approved objective without
   widening it:
   - first template bootstrap -> `$bootstrap-repository`
   - guide or README synchronization only -> `$sync-project-guide`
   - one localized low-risk coding slice -> `$implement-change`
   - substantive end-to-end implementation -> `$deliver-change`
   Read the corresponding `.agents/skills/<name>/SKILL.md` when native discovery
   is unavailable. Approval here never grants publication authority.

## Durable Specification Minimum

When L2 genuinely requires a persistent artifact, include the confirmed current
state, target behavior, users and scenarios, functional and non-functional
acceptance criteria, public interfaces or data effects, permission and security
boundaries, rollout or migration, rollback or recovery, risks, and unresolved
decisions. Reuse the repository's existing format and location; do not impose a
universal filename.

## Boundaries

- Do not invent product decisions, users, metrics, owners, architecture, paths,
  or commands.
- Do not write code, install dependencies, modify schemas, or perform external
  actions while approval is pending.
- Do not infer implementation authorization from approval to write a
  requirements-only artifact.
- Do not create empty PRDs, `TECH_SPEC.md`, `subtasks.json`, timelines, or
  documentation trees for possible future use.
- A user request to implement is not approval of choices that have not yet been
  exposed when repository rules require a plan checkpoint.

## Completion Evidence

At handoff or completion, report the root handoff envelope. Use `ROUTE_L0`,
`READY_FOR_APPROVAL`, or `NEEDS_INPUT` as `STATUS`; record whether approval is
`not-required`, `pending`, or `confirmed`; include the classification, contract
or blocking decisions, any material unknown records and their final states,
sources inspected, assumptions, proposed durable artifact if any, and the exact
`NEXT_ROUTE`. For L1 or L2, also include `CONTRACT_REF` and
`CONTRACT_REVISION`.
