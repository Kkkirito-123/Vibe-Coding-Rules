---
name: "implement-change"
description: "Use to implement one approved bounded coding slice, or directly for an exact localized low-risk behavior fix with a clear success check. Do not use for complete features, refactors, multi-file delivery, raw requirements, read-only work, guide synchronization, or publishing."
---

# Implement Change

Produce the least code that satisfies one bounded objective while preserving
unrelated behavior and user work.

## Preconditions

Require a single goal, observable success condition, allowed scope, and known
compatibility or safety boundaries. If any missing decision would materially
change behavior or scope, stop and return to `$define-requirement`; do not guess.

## Workflow

1. Read the root and closest `AGENTS.md`, Git status, the owning implementation,
   contracts, tests, and relevant documentation. Identify unrelated local work
   that must remain untouched.
2. Establish the behavioral baseline before editing:
   - reproduce the bug or run the closest existing test when practical
   - for new behavior, state the observable before-and-after condition
   - record any environment limitation that prevents a trustworthy baseline
3. Locate the smallest justified change point by narrowing from component to
   candidate files, symbols and tests, call or data flow, and finally the owning
   behavior. Search with repository-native tools; do not choose a file from its
   name alone.
4. State assumptions that affect the implementation. If two reasonable
   interpretations remain and lead to materially different behavior, stop for a
   decision. Otherwise take the smallest reversible path.
5. Stop before widening the change when implementation would require a new
   dependency, public API or schema change, work outside the allowed scope, a
   weakened test, generated-code edits without an identified source of truth, or
   a new security or data-integrity decision. Report `BLOCKED`: route to
   `$define-requirement` when approval or a material decision is missing, or to
   `$deliver-change` when an approved objective now needs coordinated slices and
   integrated validation.
6. Implement the bounded slice using existing patterns:
   - write straightforward code before introducing an abstraction
   - preserve public behavior and compatibility unless the contract changes it
   - avoid unrequested options, fallback paths, dependencies, refactors,
     formatting, renames, and future-proofing
   - modify neighboring code only when required for correctness
   - remove only dead code or artifacts created by this change
7. Add or update focused tests in proportion to risk and project practice. For a
   bug, prefer a regression check that fails before the fix and passes after it
   when feasible; do not impose universal TDD where another form of evidence is
   more appropriate.
8. Run the narrowest useful check after the slice. Classify a failure as
   implementation, environment, validation-path, or tool failure before
   retrying. Stop after three materially identical failures instead of widening
   scope by trial and error.
9. Review every changed line in context. Confirm that each line maps to the
   bounded objective, no unrelated behavior changed, and tests would detect the
   intended regression where applicable.
10. Return the changed files, focused checks and results, assumptions,
   discoveries, and unverified areas to the calling workflow. When this Skill
   was invoked directly, also apply the root guide-sync rule: use
   `$sync-project-guide` if durable or user-facing facts may have changed, or
   record `GUIDE_NO_UPDATE` and `README_NO_UPDATE` with reasons.

## Boundaries

- Do not broaden the objective, overwrite user work, expose credentials, or
  perform destructive or external actions without separate authority.
- Do not silence an error, weaken a test, or add a permissive fallback merely to
  obtain a green result.
- Do not claim provider, database, device, integration, or end-to-end validation
  from mocks, static analysis, or plausible output.
- Prefer comments that explain a non-obvious reason or invariant; make ordinary
  behavior clear in the code itself.

## Completion Evidence

At handoff or completion, report the root handoff envelope with `IMPLEMENTED`,
`PARTIAL`, or `BLOCKED` as `STATUS`. Include the baseline, files changed, focused
checks and fresh results, assumptions, deviations from the expected scope,
unverified behavior, remaining risk, and—when invoked directly—the guide and
README sync decisions. A `BLOCKED` result must identify `$define-requirement` or
`$deliver-change` as `NEXT_ROUTE` and state the exact unmet boundary.
