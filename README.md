# Vibe Coding Rules

**English** | [简体中文](README.zh-CN.md)

> [!IMPORTANT]
> A personal, cross-agent engineering standard for disciplined AI-assisted
> development. Use it as a GitHub template so every new project begins with the
> same boundaries, requirement checkpoints, delivery workflow, evidence rules,
> and an `AGENTS.md` plus `ARCHITECTURE.md` grounded in the project's real facts.
>
> **2026-08-08 update: separating stable rules, architecture, and active tasks**
>
> In practice, long-running tasks can drift when requirements are added or
> changed, context is reduced, or new files accumulate. `AGENTS.md` now keeps
> stable rules, permissions, routing, and stop conditions; `ARCHITECTURE.md`
> keeps verified current facts; and `TASK.md` keeps the active approved contract
> and recovery checkpoint. Revision checks stop implementation when the task no
> longer agrees with the latest request. This is a durable protocol, not a
> platform Harness: clients still need to reread the sources at the defined
> checkpoints.

The standard is intentionally adaptive: small work stays small; complex work
earns durable specifications, deeper guides, scripts, or platform gates only
when evidence justifies them.

## Operating Model

```text
new repository
  -> classify the initial requirement -> approve the scope
  -> inspect real code and bootstrap ARCHITECTURE.md
  -> keep stable routing and safety rules in AGENTS.md

substantive change
  -> define requirement -> approve once
  -> write approved L1/L2 contract to TASK.md
  -> read TASK.md + ARCHITECTURE.md before each slice or resume
  -> deliver bounded slices -> validate -> review the full Diff
  -> separate GUIDE, ARCHITECTURE, and README decisions
  -> publish only after explicit authorization
```

`AGENTS.md` is the stable authority. `ARCHITECTURE.md` is the verified current
fact map. `TASK.md` is the current L1/L2 contract and recovery checkpoint.
Reusable procedures live in `.agents/skills/` and use progressive disclosure:
routing starts from `name` and `description`, and only the selected English
`SKILL.md` body loads when needed. Deterministic package checks live in `scripts/`.

## Repository Map

```text
AGENTS.md             English stable cross-agent authority
AGENTS.zh-CN.md       Human-facing Chinese translation
ARCHITECTURE.md       Verified current architecture and repository map
ARCHITECTURE.zh-CN.md Chinese architecture translation
TASK.md               Current L1/L2 contract and recovery checkpoint
TASK.zh-CN.md         Chinese task translation
CLAUDE.md             Thin Claude Code import of AGENTS.md
README.md             English adoption guide and design rationale
README.zh-CN.md       Chinese adoption guide
LICENSE               MIT terms for this repository's original work
ATTRIBUTIONS.md        Audited external-source and license register
.agents/skills/       Six English-authoritative workflow Skills with adjacent
                      human-facing Chinese translations
.github/workflows/    Read-only validation for PRs and main-branch pushes
scripts/              Standard-library validation and regression tests
.gitignore            Minimal local-file protection
```

The template contains no application runtime, framework, generated source tree,
fixed documentation hierarchy, mandatory PR workflow, or prescribed application
architecture.

## Create a Repository

```bash
gh repo create my-project \
  --private \
  --template Kkkirito-123/Vibe-Coding-Rules \
  --clone
```

GitHub templates are snapshots. Later updates to this template do not
automatically modify repositories that were already created from it.

## First Bootstrap

Give the coding agent this instruction before substantive work:

```text
Read AGENTS.md. Classify and define my initial requirement, then present the
goal, users or stakeholders, MVP, non-goals, expected file scope, acceptance
criteria, assumptions, validation approach, and risks for approval. After I
approve, write the approved contract to TASK.md and run the
bootstrap-repository workflow. Preserve the core engineering contract and
repository Skills, remove template-only text, and replace ARCHITECTURE.md with
verified current product positioning, architecture and main flow, directory
responsibilities, canonical commands, boundaries, sensitive runtime facts, and
validation. Keep AGENTS.md limited to stable rules. Omit empty or unverified
sections. Recheck and synchronize Architecture before the first vertical slice
is declared complete.
```

Codex can invoke `$define-requirement` and `$bootstrap-repository` natively. A
client without repository Skill discovery should read the corresponding
`.agents/skills/<name>/SKILL.md` only when `AGENTS.md` routes to it. Each adjacent
`SKILL.zh-CN.md` is a human-facing translation, not a routing or execution source.

## Requirement and PRD Policy

PRDs are not generated automatically for every request.

| Level | Typical work | Required artifact |
| --- | --- | --- |
| L0 — no requirement approval | Query, read-only review, diagnosis without a fix, trivial mechanical repair, or a localized low-risk behavior fix with a clear target that crosses no high-impact boundary | No PRD; use the core contract directly or `$implement-change` for the behavior fix |
| L1 — change contract | Normal feature, refactor, multi-file fix, routine patch/minor dependency update, behavior-neutral lockfile maintenance, or other substantive change | Complete contract in conversation, then persist the approved revision in the exact `TASK.md` reference; dependency work still receives risk-based validation |
| L2 — durable specification | Cross-service or multi-session work; API or schema change; production dependency add/remove; major/core-runtime upgrade; dependency change affecting security, license, cost, compatibility, or migration; permission, destructive, or high-cost change | Persist the approved Task contract and reuse an existing Issue/spec/design as external evidence, or create one only after its path and scope are approved |

Every L1 or L2 contract covers the goal, users or stakeholders, MVP, non-goals,
expected scope, observable acceptance criteria, risks, assumptions, and
validation approach. Approval is requested again only if scope or material risk
changes.

## Repository Skills

| Skill | Use it when |
| --- | --- |
| `$define-requirement` | Classifying an unapproved or ambiguous substantive request and deciding whether a durable specification is justified |
| `$bootstrap-repository` | First approved inspection and replacement of template context with verified project facts |
| `$deliver-change` | Orchestrating an approved substantive change through implementation, validation, final review, and guide synchronization |
| `$implement-change` | Implementing one already bounded coding slice with minimal, surgical changes |
| `$sync-project-guide` | Inspecting all in-scope Git changes and deciding separately whether Agent guidance and user-facing README content need synchronization; check-only use never edits |
| `$publish-change` | Preflighting and performing explicitly authorized Commit, Push, or PR actions; it stops if the change is not ready |

`$publish-change` disables implicit invocation. Completing an implementation
never grants authority for an external write.

## How Requests Move Through Skills

Skills are routes, not a checklist. A task loads and follows only the workflow
needed for its current stage; it does not run all six Skills in sequence.

### Case 1: Ask About a Program

```text
"What does this module do? Do not modify it."
  -> read AGENTS.md
  -> classify as L0 read-only work
  -> inspect source, tests, and documentation
  -> answer directly; no repository Skill is required
```

### Case 2: Fix One Clear, Low-Risk Bug

```text
"Fix the crash when this function receives a null argument."
  -> establish that the target, behavior, and success check are exact
  -> $implement-change
  -> run the focused regression check
  -> make independent Guide and README sync decisions
```

If inspection reveals a dependency, public API or schema change, work outside
the allowed scope, weakened tests, or a new security or data-integrity decision,
`$implement-change` stops and routes the work back to `$define-requirement` or
into `$deliver-change`.

### Case 3: Deliver a Normal Feature or Refactor

```text
"Add user login to this application."
  -> $define-requirement
  -> READY_FOR_APPROVAL with goal, users, MVP, non-goals, scope,
     acceptance criteria, validation, and risks
  -> one explicit user approval
  -> $deliver-change
       -> $implement-change for each bounded slice
       -> integrated validation and complete Diff review
       -> $sync-project-guide
  -> final delivery report
```

For this L1/L2 route, the approved contract is written to the exact
`CONTRACT_REF` Task before coding. Each slice updates only the recovery
checkpoint. After a final evidence report, the Task is marked complete and
restored to `IDLE`; the PR, report, or tracker retains the long-term history.

### Case 3a: Resume After Context Reduction

```text
resume or uncertain continuity
  -> read AGENTS.md
  -> read exact CONTRACT_REF and ARCHITECTURE_REF
  -> read latest checkpoint and Git status/Diff
  -> compare revision, approval, scope, and current request
  -> continue only if all agree; otherwise BLOCKED -> $define-requirement
```

The Agent must not reconstruct a missing goal from memory or from new files.

### Case 3b: Requirement Changes During Implementation

```text
new behavior, scope, acceptance, cost, security, or material-risk request
  -> stop the current slice
  -> mark the Task BLOCKED and report the delta
  -> $define-requirement -> new complete revision -> explicit approval
  -> update Task and resume through $deliver-change
```

The approval checkpoint occurs once for the current contract. The Agent does not
request confirmation between Skills unless scope, user-visible behavior, public
contracts, cost, security, or material risk changes.

### Case 4: Handle a High-Impact Change

API or schema changes, migrations, production dependency changes, permissions,
destructive behavior, and other L2 work first use `$define-requirement` to reuse
or establish a durable specification, including rollout and recovery decisions.
After approval, `$deliver-change` owns implementation and integrated evidence.

Special routes remain independent: the first approved template setup uses
`$bootstrap-repository`; a Guide- or README-only task uses
`$sync-project-guide`; Commit, Push, or PR actions use `$publish-change` only
after those exact actions are separately authorized.

## Extra Safeguards for Complex Work

These safeguards activate only when a task has material uncertainty, a failure,
or elevated risk. They do not add steps to ordinary queries or small changes.

### Unclear Requirements: Confirm Before Implementation

When adding login support, `$define-requirement` first inspects the existing user
model and implementation, then confirms key requirements such as the login
method, session lifetime, and account recovery. Implementation begins only after
decisions that affect the feature scope are resolved.

### Unclear Failure: Find the Cause Before Fixing It

When a null value crashes the application, `$implement-change` first reproduces
the failure and traces the data source. It uses the smallest useful diagnostic
to confirm the cause, fixes the actual fault, and adds a regression test. If the
cause cannot be confirmed, it does not submit a speculative fix.

### High-Risk Change: Add Independent Review

For changes involving payments, security, permissions, data structures, or
public interfaces, `$deliver-change` adds an independent review after
implementation and validation. The review checks requirement coverage, risk,
and supporting evidence. Serious findings must be fixed or explicitly accepted
by the user before delivery continues.

## How Skills Hand Off Work

Skill "communication" is a structured handoff, not an implicit conversation
between files. The active workflow passes the approved objective, scope, state,
and evidence to the next routed workflow. At handoff or completion it reports:

| Field | Meaning |
| --- | --- |
| `STATUS` | Current workflow result, such as `IMPLEMENTED`, `BLOCKED`, or `DELIVERED` |
| `OBJECTIVE` | The single outcome being pursued |
| `SCOPE` | Allowed files, components, and explicit exclusions |
| `APPROVAL` | `not-required`, `pending`, or `confirmed` |
| `EVIDENCE` | Checks actually run and what they prove |
| `UNVERIFIED` | Behavior not covered by current evidence |
| `REMAINING_RISK` | Known residual risk after the current stage |
| `NEXT_ROUTE` | The next Skill or direct completion path |

For active L1 or L2 work, the handoff also carries `CONTRACT_REF`,
`CONTRACT_REVISION`, and `ARCHITECTURE_REF`. Approval belongs to that revision,
not to a topic in general. The full contract stays in the exact Task file;
Issue, PR, specification, design, or tracker entries hold external evidence and
history instead of duplicating the active state.

Example handoff from a localized fix:

```text
STATUS: IMPLEMENTED
OBJECTIVE: Prevent a null input from crashing the parser
SCOPE: Parser validation and its focused regression test
APPROVAL: not-required
EVIDENCE: Focused regression test passed
UNVERIFIED: Full end-to-end suite was not run
REMAINING_RISK: No known behavior change outside parser validation
NEXT_ROUTE: $sync-project-guide
```

Simple L0 questions that never enter a repository Skill do not need this
envelope.

## How Long Work Stays Aligned

`AGENTS.md` is the stable project guide, not the current feature backlog or task
log. Every approved L1/L2 delivery uses one exact Task file, defaulting to the
root `TASK.md`. It stores the contract and only the latest checkpoint: current
slice, allowed scope, dependencies, status, acceptance evidence, blocker, and
one next action. An external Issue, PR, specification, design, or tracker may
hold history, but it does not replace the local Task during execution.

When the user adds a requirement or changes behavior, scope, acceptance, cost,
security, or material risk, the current approval no longer applies. The active
implementation stops, reports the delta, and routes to `$define-requirement` for
the next complete revision. Clarifications that leave the contract unchanged do
not trigger another approval.

Before a new file is created, it must map to the approved component scope and a
current acceptance criterion or bounded slice. Ordinary implementation files do
not enter `AGENTS.md` or `ARCHITECTURE.md`; only durable current facts update
Architecture. After context reduction or session resume, the Agent rereads
`AGENTS.md`, the exact Task, the exact Architecture reference, and Git state
before continuing. If a required source is unavailable or the revision and
scope no longer agree, it stops and returns to `$define-requirement` instead of
reconstructing intent from memory.

## Current Workflow Guarantees

- **Progressive disclosure:** route from each Skill's short `name` and
  `description`, then load only the selected English `SKILL.md` body.
- **One execution authority:** English `SKILL.md` files define behavior;
  adjacent `SKILL.zh-CN.md` files are synchronized human-facing translations.
- **Explicit transitions:** every workflow has truthful completion states and an
  exact next route; `$implement-change` stops instead of silently widening scope.
- **Evidence preservation:** `$deliver-change` maps acceptance criteria to
  components and checks, and never reuses evidence invalidated by integration.
- **Low-churn guidance:** `$sync-project-guide` records a fact only when the next
  Agent must know it before safely editing the affected area.
- **Bounded publication:** one request may authorize several explicitly listed
  publication actions, but omitted Commit, Push, PR, merge, release, or
  force-push authority is never inferred.

## Personal Engineering Principles

- Start with verified context: read the owning implementation, contracts, tests,
  documentation, rules, and Git state before editing.
- Establish boundaries before code: one objective, explicit non-goals, observable
  success, expected scope, and known risks.
- Prefer a small coherent vertical slice over a large speculative solution.
- Keep changes surgical: no drive-by refactors, broad formatting, unused
  abstractions, future-proofing, or new dependencies without a current need.
- Match validation to risk. Run focused checks first, then the appropriate
  broader gate; never upgrade mock or static evidence into an end-to-end claim.
- Review the complete Diff in context, not only whether tests are green.
- Treat permissions, failures, evidence, and traceability as explicit
  boundaries. Stop bounded retries and report uncertainty honestly.
- Keep current architecture and durable operational facts synchronized with the
  same code change; do not turn guidance into a changelog or TODO list.
- Preserve user work and require explicit authorization for destructive or
  external actions.
- Improve the standard from repeated observed friction, not hypothetical
  completeness.

## Keep Architecture Current

Update every affected owning `AGENTS.md` in the same change when code alters
layout or ownership, service topology, primary flow or entry points, dependency
direction, public protocols, compatibility or security boundaries, canonical
commands, configuration sources or precedence, important defaults, data or
storage ownership, schema or migration responsibility, repository workflow,
Agent or Skill routing, critical quality gates, generated-code ownership,
license or distribution boundaries, or runtime facts an agent must know before
editing. Update the root too for repository-wide facts.

For an internal refactor or small fix that leaves those facts unchanged,
`$sync-project-guide` returns independent `GUIDE_NO_UPDATE`,
`ARCHITECTURE_NO_UPDATE`, and README decisions with reasons. Authorized edits
end as the corresponding `*_UPDATED` results; check-only or out-of-scope
findings end as the corresponding `*_UPDATE_REQUIRED` results. Task progress is
not a Guide or Architecture update. Add a deeper architecture document only
when durable detail no longer fits the current map.

## Grow by Evidence

| Project state | Add only what is justified |
| --- | --- |
| Small repository | One concise root authority, supported thin adapters, source, and tests |
| Standard product | Populated product or technical design documents for approved durable decisions |
| Large repository or monorepo | Module-level `AGENTS.md` only for subtrees with distinct commands, technology, ownership, architecture, or risk |
| Repeated complex operation | One canonical script, package command, or `Makefile` target |
| Long-lived multi-PR program | One durable tracker whose status is not duplicated elsewhere |

Backlogs belong in Issues or the chosen tracker; current-change evidence belongs
in Diffs, checks, commits, and PRs when used; executable behavior belongs in
source and tests.

## Validate This Standard

```bash
python3 scripts/test_validate_rules.py
python3 scripts/validate-rules.py --template
python3 scripts/validate-rules.py
```

On Windows PowerShell, replace `python3` with `py -3`. The validator requires
Python 3 and Git but no third-party Python package. Template mode checks template
adoption files, Skill frontmatter and exact UI metadata structure, Skill routes
and retained bilingual reference parity, publishable root and module guides,
repository-contained local Markdown links, the thin `CLAUDE.md` import, common
credential patterns across rules-package content, staged/worktree consistency
for rule files, and staged plus unstaged Git whitespace. Once any rule change is
staged, every other publishable rule change must be staged too; the validator
will not certify a mixed index/working-tree snapshot. It does not claim semantic
translation equivalence and makes no network requests; review external sources
separately when their current content matters.

GitHub Actions runs the same three checks from
`.github/workflows/validate.yml` for every pull request and push to `main` with
read-only repository permissions. The referenced official GitHub Actions are
pinned to immutable commits and recorded in `ATTRIBUTIONS.md`.

After bootstrap replaces template-only README content, derived projects use the
portable core check:

```bash
python3 scripts/validate-rules.py
```

## Cross-Agent Portability

- Codex discovers the English-authoritative `SKILL.md` files in
  `.agents/skills/`; adjacent `SKILL.zh-CN.md` files are human-facing translations.
- Claude Code reads `CLAUDE.md`, which imports the same `AGENTS.md`. Its native
  Skill path differs, so this template uses the explicit file routing in
  `AGENTS.md` instead of maintaining a second client-specific executable copy of
  every Skill.
- Other clients can follow the same file protocol by reading `AGENTS.md` and the
  routed `SKILL.md`. Native discovery is not assumed unless it has been verified.

This keeps one executable workflow authority while retaining synchronized
human-facing Chinese translations.

## Design Evidence

This is an independently written personal standard. It adopts general methods,
not upstream project text or code:

- [OpenAI Codex guidance for `AGENTS.md`](https://developers.openai.com/codex/guides/agents-md),
  [Codex Skills](https://developers.openai.com/codex/skills), [Claude Code
  project memory](https://code.claude.com/docs/en/memory), and the open [Agent
  Skills specification](https://agentskills.io/specification) informed the
  authority, adapter, and progressive-disclosure model.
- [Google Engineering Practices](https://google.github.io/eng-practices/review/developer/small-cls.html)
  and Microsoft's public [Engineering Fundamentals
  Playbook](https://microsoft.github.io/code-with-engineering-playbook/code-reviews/pull-requests/)
  informed focused changes, reviewability, and risk-based evidence. These are
  public guides, not claims about every internal team policy.
- [OpenGUI](https://github.com/Core-Mate/OpenGUI) informed the concise,
  repository-specific architecture and runtime-fact map;
  [DeerFlow](https://github.com/bytedance/deer-flow) informed root/module
  layering and deterministic boundary checks.
- [AI Agents in Depth](https://github.com/bojieli/ai-agent-book/tree/060c42d5373a6b281771acbe3d11d48e76ff6978)
  and its Hermes experiment informed the task-contract, verification, and
  explicit-stop-condition pattern. This repository independently applies the
  method and does not copy Hermes task or report text.
- Tencent Technology Engineering's [end-to-end Skill
  workflow](https://mp.weixin.qq.com/s/mGGIbFyF4U1PrBJVdfgcvg) informed staged
  narrowing, checkpoints, failure classification, evidence chains, and
  selective cross-session state.
- Community projects
  [obra/superpowers](https://github.com/obra/superpowers),
  [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills), and
  [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills)
  were reviewed for workflow and coding-discipline patterns. The last project is
  a community interpretation, not an official Andrej Karpathy repository.

The complete, revision-pinned source inventory, license status, usage scope,
and inclusion decision for every reference above are maintained in
[`ATTRIBUTIONS.md`](ATTRIBUTIONS.md).

## License and Attribution

The repository's original implementation and prose are licensed under the
[MIT License](LICENSE), copyright 2026 Kkkirito-123. Copies or substantial
portions must retain that copyright and permission notice.

External works remain under their own terms and are not relicensed under MIT.
Apart from standard license notices, no third-party source code, image, or
substantial expressive passage is vendored here. See
[`ATTRIBUTIONS.md`](ATTRIBUTIONS.md) for all researched sources, their audited
license status, and the exact reference-only boundary. Any future copied or
modified third-party material must receive a compatibility review and every
required notice before publication.
