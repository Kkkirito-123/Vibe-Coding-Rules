---
name: "deliver-change"
description: "Use to deliver an approved substantive feature, refactor, multi-file fix, dependency or schema change, or batch edit through implementation, integrated validation, final review, and guide synchronization. Do not use for raw requirements, first bootstrap, one localized slice, read-only work, post-hoc guide synchronization, or publishing."
---

# Deliver Change

Turn one approved change contract into the smallest verified vertical slice.
This Skill owns checkpoints and integration evidence; the coding stage follows
`$implement-change`.

## Workflow

1. Read the root and applicable nested `AGENTS.md`, the approved change contract
   or specification, Git status, owning implementation, contracts, tests, and
   relevant documentation. Preserve unrelated work.
2. Check the contract contains the goal, users or stakeholders, MVP, non-goals,
   expected scope, acceptance criteria, and risks. If approval is missing or a
   material decision is unresolved, stop and use `$define-requirement` or read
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
   slice with the approved contract for drift; do not re-ask about unchanged
   scope. Integrate the result and preserve its evidence before the next slice.
   Mark slice evidence as still valid, invalidated by integration, or superseded
   by a broader check; never reuse invalidated evidence.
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
9. Use `$sync-project-guide` or read
   `.agents/skills/sync-project-guide/SKILL.md`. Require explicit guide and
   README update decisions based on durable and user-facing facts.
10. Report `DELIVERED`, `PARTIAL`, or `BLOCKED` truthfully using the root handoff
   envelope. Include the final criterion-to-component-to-evidence trace, files,
   validation results, guide decision, discoveries, unverified areas, remaining
   risk, and exact next route. Do not publish unless the user separately
   authorizes the exact external Git actions.

## Task State

Use structured task state only for complex or multi-session work. Prefer an
existing Issue, PR, specification, or tracker. Each item should contain only an
identifier, goal, source, scope, dependencies, status, and acceptance evidence;
do not duplicate the same status in several Markdown files.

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
assumptions, unverified areas, remaining risks, and any reusable rule justified
by repeated evidence.
