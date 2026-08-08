# Current Task

This file is the current L1/L2 task control surface. It is intentionally
`IDLE` in the template snapshot. Do not use it as a log: keep only the latest
approved contract and the latest recovery checkpoint.

```text
TASK_ID: template-idle
STATUS: IDLE
CONTRACT_REF: TASK.md
CONTRACT_REVISION: 0
APPROVED_REVISION: 0
APPROVAL: not-required
ARCHITECTURE_REF: ARCHITECTURE.md
EXTERNAL_REF: none
```

## Contract

When an L1 or L2 task is approved, replace the idle values with one complete
contract. Keep these headings and use numbered acceptance criteria:

- Objective
- Users / Stakeholders
- MVP
- Non-goals
- In scope
- Out of scope
- Acceptance criteria (`AC-1`, `AC-2`, ...)
- Assumptions
- Risks and trade-offs

The approval applies only to `CONTRACT_REVISION`. A material change to the
objective, behavior, scope, acceptance, cost, security, or material risk
invalidates the approval. Increment the revision and obtain explicit approval
again before implementation.

State transitions are explicit: `IDLE` -> `ACTIVE` requires a complete contract,
confirmed approval, and equal positive revisions; `ACTIVE` -> `BLOCKED` is
required when a material requirement or safety boundary changes; `BLOCKED` ->
`ACTIVE` requires a newly approved complete revision; `ACTIVE` -> `COMPLETE`
requires final evidence for every acceptance criterion; and `COMPLETE` -> `IDLE`
is allowed only after that evidence is preserved externally.

Illustrative active-task example (not the current control block): a task adding
`GET /health` would use `STATUS` = `ACTIVE`, `CONTRACT_REVISION` = `1`,
`APPROVED_REVISION` = `1`, `APPROVAL` = `confirmed`, `CONTRACT_REF` = `TASK.md`,
and `ARCHITECTURE_REF` = `ARCHITECTURE.md`. Its checkpoint would name one
bounded slice, evidence for `AC-1`, one unverified behavior, and one next action.

## Recovery Checkpoint

Keep only the current execution state:

- Current slice
- Evidence mapped to acceptance-criterion IDs
- Unverified behavior
- Blocker, or `none`
- One next action

After context reduction or session resume, read `AGENTS.md`, the exact
`CONTRACT_REF`, the exact `ARCHITECTURE_REF`, this checkpoint, and Git status.
Stop if a source is missing or the revision and scope disagree. On completion,
record the final evidence externally, then restore this file and its Chinese
translation to the idle control block before the task is closed.

`TASK.zh-CN.md` is the human-facing Chinese translation. Keep its control block
and current contract/checkpoint meaning synchronized with this file.
