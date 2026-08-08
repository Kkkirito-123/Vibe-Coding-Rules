---
name: "sync-project-guide"
description: "Use when: checking or synchronizing AGENTS.md, ARCHITECTURE.md, or README for changed stable rules, durable facts, or user-facing behavior, including after delivery or bootstrap. Do not use when: handling temporary status, changelogs, future plans, or unchanged surfaces."
---

# Sync Project Guide

Keep stable `AGENTS.md` rules, verified `ARCHITECTURE.md` facts, and user-facing
README content aligned without turning any of them into a changelog, backlog,
or implementation dump.

## Workflow

1. Establish the mode and exact file scope before editing:
   - `CHECK_ONLY`: inspect and report; do not modify files
   - `SYNC_AUTHORIZED`: an explicit update request or approved delivery/bootstrap
     contract authorizes only the named or plan-scoped guide and README files
   Then read Git status, the staged Diff, the unstaged Diff, the in-scope
   untracked files, the root and closest guides, the current Architecture, and
   the exact Task only when the active workflow requires it. Use source and
   executable tests for current behavior and an approved specification or Task
   for intended behavior; report material drift.
2. For each candidate fact, ask whether the next Agent must know it before safely
   editing the affected area. If not, it does not belong in `AGENTS.md` or
   `ARCHITECTURE.md`. Compare qualifying changes against these durable facts:
   - top-level layout, module ownership, service topology, or primary entry points
   - main request, data, event, or agent execution flow
   - dependency direction, public contracts, protocols, or compatibility rules
   - canonical setup, development, run, build, migration, or validation commands
   - configuration sources, precedence, or important defaults
   - data or storage ownership, schema boundaries, or migration responsibility
   - repository workflow, Agent or Skill routing, or critical quality gates
   - security boundaries, sensitive areas, generated-code ownership, or runtime
     behavior an agent must know before editing
   - license or distribution boundaries
3. Make three independent decisions; one change can require several surfaces:
   - no relevant change -> the applicable `*_NO_UPDATE` result
   - change found but editing is check-only or outside authorized scope -> the
     applicable `*_UPDATE_REQUIRED` result
   - change found and its files are authorized -> synchronize, then report the
     applicable `*_UPDATED` result
4. For an authorized stable-rule update, edit each closest `AGENTS.md` that
   owns the rule. For an authorized fact update, edit `ARCHITECTURE.md` or the
   closest justified architecture document. Update the root files for
   repository-wide topology, flow, workflow, routing, or quality facts. Replace
   stale statements and record verified current behavior. Add a module guide or
   architecture document only when a subtree has genuinely distinct commands,
   technology, ownership, architecture, or risk.
5. Synchronize every authorized retained human translation without changing the
   English authority. Keep `CLAUDE.md` as the exact thin import. Handle an
   authorized user-facing README update independently of the guide decision.
6. Do not update `TASK.md` in this Skill for ordinary progress; the active
   delivery workflow owns Task checkpoints. Report pre-existing or out-of-scope
   drift without repairing it. Never use a current sync task as authority for
   unrelated documentation cleanup.
7. Verify every mentioned path, entry point, and command against the repository.
   Inspect the guide Diff for stale claims, duplication, excessive detail, and
   conflicts with nearer rules.

## Boundaries

- Do not update a guide merely because files changed.
- Ordinary file changes, internal implementation details, and temporary progress
  are not durable facts by themselves. Active task state belongs in `TASK.md`.
- A request to check, review, or report is not edit authorization. Do not modify
  a file excluded by the approved scope even when it needs an update.
- Do not add implementation trivia, timestamps, commit SHAs, temporary progress,
  TODOs, release history, speculative directories, or complete dependency lists.
- Do not create a fixed documentation hierarchy for a small repository.
- A nearer guide may refine local facts but must not silently weaken root safety,
  permission, or publication boundaries.
- If evidence is insufficient, report the uncertainty and leave the guide
  unchanged rather than inventing a fact.

## Completion Evidence

At handoff or completion, report the root handoff envelope without inventing a
combined sync status. Put the independent `GUIDE_*`, `ARCHITECTURE_*`, and
`README_*` decisions in `STATUS`; identify the stable, durable, and user-facing
facts considered, list authorized guide, architecture, translation, and README
files changed, identify required but unauthorized updates, cite repository
evidence, and note remaining uncertainty. Include `ARCHITECTURE_REF` when a
fact-sync decision is in scope.
