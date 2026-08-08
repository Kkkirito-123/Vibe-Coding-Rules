---
name: "deliver-change"
description: "Use when: delivering an approved substantive feature, refactor, multi-file, dependency/schema, or batch change through checkpoints, implementation, integration validation, review, and guide sync. Do not use when: defining requirements, first bootstrap, one localized slice, read-only work, guide-only sync, or publishing."
---

# Deliver Change

Turn one approved change contract into the smallest verified vertical slice.
This Skill owns checkpoints and integration evidence; the coding stage follows
`$implement-change`.

## Workflow

1. Read the root and applicable nested `AGENTS.md`, the exact Task at
   `CONTRACT_REF`, its `ARCHITECTURE_REF`, Git status, owning implementation,
   contracts, tests, and relevant documentation. Preserve unrelated work. After
   context reduction, session resume, or uncertain continuity, reread the exact
   Task, Architecture, latest checkpoint, and Git state before continuing.
2. Check the Task contains the goal, users or stakeholders, MVP, non-goals,
   expected scope, acceptance criteria, risks, `CONTRACT_REF`,
    `CONTRACT_REVISION`, `APPROVED_REVISION` equal to `CONTRACT_REVISION`,
    `ARCHITECTURE_REF`, and confirmed approval applies to that revision. If the Task is missing, approval is
   missing, the checkpoint refers to another revision, or a material decision
   is unresolved, stop and use `$define-requirement` or read
   `.agents/skills/define-requirement/SKILL.md`.
3. Before slicing an L2 change, confirm that public-interface and data effects,
   permission and security boundaries, compatibility, migration and rollout,
   and rollback or recovery are resolved or explicitly inapplicable. Return to
   `$define-requirement` when a material item is still open.
4. Build a trace from each acceptance criterion to the likely component,
   behavioral change, and validation evidence. Split large work into the fewest
   independently verifiable vertical slices; do not split one shared interface
   across uncoordinated workers. Keep the trace concise and replace planned
   components or checks with the actual implementation and evidence as work
   progresses.
5. For each slice, use `$implement-change` or read
   `.agents/skills/implement-change/SKILL.md`. At the checkpoint, compare the
   slice, current user request, and Git Diff with the approved contract revision
   for drift; do not re-ask about unchanged scope. A material requirement delta
   blocks the slice. Set the exact Task to `STATUS: BLOCKED`, preserve the old
   approved contract, and route to `$define-requirement` for a revised complete
   contract. Integrate an in-scope result and preserve its evidence before the
   next slice.
   Mark slice evidence as still valid, invalidated by integration, or superseded
   by a broader check in the Task checkpoint; never reuse invalidated evidence.
6. Validate the integrated change in proportion to risk. Reuse valid slice
   evidence and rerun only checks invalidated by integration or required by the
   broader repository gate:
   - compare observable behavior with every acceptance criterion
   - run focused tests or checks first, then the repository's appropriate broader
     lint, type, build, test, migration, integration, or runtime gate
   - record each check, result, what it proves, and what it does not prove
   - distinguish static, mocked, build, integration, provider, device, and
     end-to-end evidence
7. Classify failures before retrying:
   - implementation failure: correct the code or test within scope
   - validation-path or environment failure: correct the check or report the
     unavailable dependency
   - tool failure: repair it only when within the approved scope, otherwise
     report it separately
   Stop after three materially identical failed attempts and preserve the
   evidence rather than looping.
8. Review the complete Diff and every changed file in context. Check user
   behavior, design, unnecessary complexity, edge cases, tests, documentation,
   security, credentials, permissions, compatibility, generated artifacts,
   unrelated edits, and accidental public APIs.
9. Apply the independent review gate when the change is L2, affects security,
   permissions, or data integrity, changes a public API or schema, crosses
   modules, or the user explicitly requests review. Do not use this gate for L0
   work or an explicitly low-risk slice.
   - Give the reviewer only the Diff or artifact under review, the approved
     contract, acceptance criteria, and current validation evidence.
   - Do not provide private reasoning or a conclusion that asks the reviewer to
     confirm it.
   - Classify findings as `Critical`, `Major`, or `Minor`. Fix every `Critical`
     or `Major` finding, or stop for an explicit contract or risk decision; after
     a fix, rerun the checks affected by that finding.
   - If independent review is unavailable, perform a clean-context self-review
     and mark the independent evidence as `UNVERIFIED`.
10. Use `$sync-project-guide` or read
    `.agents/skills/sync-project-guide/SKILL.md`. Require explicit guide and
    README update decisions based on durable and user-facing facts.
11. Before reporting completion, map final evidence to every acceptance ID, set
   the Task to `COMPLETE`, record the final handoff, then restore the Task and
   its Chinese translation to `IDLE` after the evidence is preserved. Report
   `DELIVERED`, `PARTIAL`, or `BLOCKED` truthfully using the root handoff
   envelope. Include the final criterion-to-component-to-evidence trace, files,
   validation results, guide decision, discoveries, unverified areas, remaining
   risk, and exact next route. Do not publish unless the user separately
   authorizes the exact external Git actions.

## Task State

Use the exact approved Task for every L1/L2 delivery. Keep the goal and
non-goals in its contract. A checkpoint should contain only an identifier,
`CONTRACT_REF`, `CONTRACT_REVISION`, current slice, allowed scope, dependencies,
status, acceptance evidence, blocker, and one next action; do not duplicate the
same state in another Markdown file. An Issue, PR, specification, or tracker is
an external evidence reference, not a reason to create a second local Task.

## Boundaries

- Do not expand the approved objective, overwrite user work, expose credentials,
  or perform destructive or external writes without authority.
- Ask again only when scope, product behavior, public contracts, cost, security,
  or material risk changes beyond the approved plan.
- Keep semantic decisions with the agent and repeatable deterministic checks in
  existing scripts or quality gates.
- Parallelize only independent work. The primary agent remains responsible for
  resolving overlaps and validating the integrated result.

## Completion Evidence

Report the root handoff envelope with `DELIVERED`, `PARTIAL`, or `BLOCKED` as
`STATUS`, plus the final requirement-to-component-to-evidence trace, files
changed, fresh checks, final review findings, guide and README sync decisions,
assumptions, unverified areas, remaining risks, independent-review gate and
findings, `CONTRACT_REF`, `CONTRACT_REVISION`, `ARCHITECTURE_REF`, and any
reusable rule justified by repeated evidence.
