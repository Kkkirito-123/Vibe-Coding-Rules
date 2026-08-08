---
name: "implement-change"
description: "Use when: implementing one approved bounded coding slice or an exact localized low-risk behavior fix with a clear success check. Do not use when: delivering complete features, refactors, multi-file work, requirements, read-only work, guide sync, or publishing."
---

# Implement Change

Produce the least code that satisfies one bounded objective while preserving
unrelated behavior and user work.

## Preconditions

Require a single goal, observable success condition, allowed scope, and known
compatibility or safety boundaries. If any missing decision would materially
change behavior or scope, stop and return to `$define-requirement`; do not guess.
For approved L1 or L2 work, require the current exact `CONTRACT_REF`,
`CONTRACT_REVISION`, `APPROVED_REVISION` equal to it, confirmed approval, and
`ARCHITECTURE_REF`. Read the Task and relevant Architecture before editing.

## Optional Root-Cause Debugging Mode

Use this mode for a bug, failing test, failing build, or unexpected behavior.
Keep the investigation bounded by the approved objective and do not guess when
the failure cannot be reproduced or localized.

```text
capture the complete error, reproduction steps, recent changes, and environment
  -> trace the call or data flow to the real source
  -> state falsifiable root-cause hypotheses
  -> run the smallest diagnostic that distinguishes them
  -> fix the source rather than the symptom
  -> add a regression check and rerun the original reproduction
```

Record the leading hypothesis and the diagnostic evidence in Completion
Evidence. If the issue remains unlocalized after bounded investigation, report
`PARTIAL` or `BLOCKED` with the missing evidence instead of applying a
speculative fix.

## Workflow

1. Read the root and closest `AGENTS.md`, Git status, the owning implementation,
   tests, and relevant documentation. For L1 or L2, read the exact Task at
   `CONTRACT_REF`, its `ARCHITECTURE_REF`, and the current approved contract.
   Identify unrelated local work that must remain untouched. For L1 or L2 after
   context reduction, session resume, or uncertain continuity, recheck the Task
   reference, both revisions, approval, architecture reference, latest
   checkpoint, and Git Diff before editing.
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
   decision. Otherwise take the smallest reversible path. Treat a user request
   that changes behavior, scope, acceptance, cost, security, or material risk as
   a contract delta: for approved L1/L2 work, set the exact Task to
   `STATUS: BLOCKED`; do not implement it under the current approval, and route
   to `$define-requirement`. A clarification that leaves the contract unchanged
   may continue.
5. Before creating a file, map it to the approved component scope and a current
   acceptance criterion or bounded slice. Stop before widening the change when
   implementation would require a new
   dependency, public API or schema change, work outside the allowed scope, a
   weakened test, generated-code edits without an identified source of truth, or
   a security or data-integrity risk that is not covered by the contract. Report
   `BLOCKED`: route to `$define-requirement` when approval or a material decision
   is missing, or to `$deliver-change` when an approved objective now needs
   coordinated slices and integrated validation. Report the exact unmet Task or
   Architecture boundary.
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
    discoveries, and unverified areas to the calling workflow. For L1/L2, update
    only the current checkpoint in the exact Task after the slice result is
    known; do not rewrite the approved contract for ordinary progress. When this
    Skill was invoked directly, also apply the root guide-sync rule: use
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
unverified behavior, remaining risk, and—when debugging—the leading root-cause
hypothesis plus diagnostic evidence. Include, when invoked directly, the guide
and README sync decisions. For approved L1 or L2 work, include `CONTRACT_REF`,
`CONTRACT_REVISION`, and `ARCHITECTURE_REF`. A `BLOCKED` result must identify
`$define-requirement` or `$deliver-change` as `NEXT_ROUTE` and state the exact
unmet boundary.
