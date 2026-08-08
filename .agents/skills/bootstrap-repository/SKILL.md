---
name: "bootstrap-repository"
description: "Use when: performing the first approved bootstrap of a repository from this template. Do not use when: the bootstrap is unapproved or the repository is already bootstrapped."
---

# Bootstrap Repository

Turn the generic template into an accurate operating map for the real repository
without discarding the reusable personal engineering baseline.

## Workflow

1. Require an approved bootstrap contract. If the scope is not yet approved, use
   `$define-requirement` or read
   `.agents/skills/define-requirement/SKILL.md`, present the decision-ready
   contract, and stop.
2. Read the root and applicable nested `AGENTS.md`, the approved `TASK.md`
   through its exact `CONTRACT_REF`, and the `ARCHITECTURE_REF`. Inspect Git
   status, manifests, source, tests, CI, scripts, and existing documentation
   before describing the project.
3. Rank evidence in this order: source, executable tests, and CI; manifests,
   configuration, and scripts; current documentation; then unverified claims.
   Prefer current executable evidence when sources conflict and report material
   drift. Label commands as either actually executed or discovered from the
   repository; do not run mutating setup, installation, or migration merely to
   verify a command.
4. Identify only verified facts that help an agent work safely:
   - repository positioning and users
   - high-level architecture and primary request, data, event, or execution flow
   - existing directories, entry points, and module responsibilities
   - canonical setup, development, run, build, migration, and validation commands
   - configuration sources, precedence, and important defaults
   - data and storage ownership, schema boundaries, and migration responsibility
   - repository workflow, Agent or Skill routing, and critical quality gates
   - dependency, protocol, compatibility, security, generated-code, license,
     distribution, or runtime boundaries
   - sensitive areas and runtime truths that are easy to miss
5. Rewrite `ARCHITECTURE.md` as one coherent verified project-facts document:
   - record project positioning, architecture, flow, directory responsibilities,
     commands, boundaries, and validation
   - omit headings with no useful verified content
   - do not put active requirements, checkpoints, progress, or changelog entries
     in Architecture
   Keep `AGENTS.md` focused on stable authority, routing, safety, and stop
   conditions. Do not append a project map to it.
6. Retain `.agents/skills/` as the repository workflow layer. Adapt a Skill only
   when a real project constraint requires it; do not delete the personal
   baseline merely because bootstrap is complete.
7. Keep `CLAUDE.md` as a thin import of the root authority. Synchronize retained
   translations without changing the English authority. Add a tool-native
   adapter only when the project uses and verifies it; do not duplicate Skill
   bodies across client-specific directories.
8. Preserve the root `LICENSE` copyright and permission notice for retained
   template material. Retain and update `ATTRIBUTIONS.md` while the copied rules
   package or its referenced interoperability and design sources remain in the
   project. A different project-wide license, additional copyright holder, or
   removal of a notice requires an explicit maintainer decision and a
   compatibility review; never present third-party work as relicensed by the
   derived project.
9. Replace template-specific README content with the real product overview and
   quick start after those facts are confirmed. Remove design-reference details
   that no longer describe retained material, but keep the README's current
   license and attribution links accurate.
10. Run available repository validation and inspect the final Diff. This template
   uses `python3 scripts/validate-rules.py --template`; after replacing its
   template-only adoption files, retain and document the portable
   `python3 scripts/validate-rules.py` mode plus the real project's quality
   gates. Use `$sync-project-guide` as the final checkpoint for the bootstrap
   changes within their approved file scope; bootstrap remains responsible for
   the integrated result. Keep the approved Task checkpoint current and restore
   the Task to `IDLE` only after final evidence is recorded. If no vertical slice
   exists yet, require the first delivery to re-inspect the landed implementation
   and run its normal Architecture sync checkpoint before completion.

## Boundaries

- Do not invent commands, architecture, owners, modules, future directories, or
  validation results.
- Do not create empty documentation trees, scripts, roadmaps, decisions, PRDs,
  or status files for possible future use.
- Preserve unrelated user work and never copy secrets, private endpoints,
  generated output, caches, or runtime data into guidance.
- Prefer a short operating map over a generic handbook. Add a module guide only
  for a subtree with distinct technology, commands, ownership, architecture, or
  risk.
- Put user-facing setup and behavior in `README.md`; keep stable Agent rules in
  `AGENTS.md`, current architecture facts in `ARCHITECTURE.md`, and active task
  state in the exact Task referenced by `CONTRACT_REF`.

## Completion Evidence

At handoff or completion, report the root handoff envelope with `BOOTSTRAPPED`,
`PARTIAL`, or `BLOCKED` as `STATUS`. Include `CONTRACT_REF`,
`CONTRACT_REVISION`, and `ARCHITECTURE_REF` for active work; list files changed,
facts established and their evidence strength, commands executed versus only
discovered, checks actually run, omitted sections, unverified areas, remaining
risks, and the next Architecture sync checkpoint.
