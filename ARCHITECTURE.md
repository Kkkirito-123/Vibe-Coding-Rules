# Current Architecture

This file is the verified current-fact map for the repository. It describes
what exists now so an Agent can locate ownership safely. It is not a backlog,
task contract, checkpoint log, or changelog.

## Positioning and Flow

This repository is a cross-agent personal engineering standard packaged as a
GitHub template. It contains no application runtime, framework, or prescribed
application architecture.

```text
template snapshot
  -> requirement classification and approval
  -> verified repository bootstrap
  -> project-specific Architecture and stable AGENTS rules
  -> bounded delivery -> validation -> guide synchronization
  -> optional explicitly authorized publication
```

`AGENTS.md` owns stable permissions, safety boundaries, reading order, Skill
routing, and stop conditions. `TASK.md` owns the current approved L1/L2
contract and recovery checkpoint. This document owns the current repository
map. The English files are execution authority; adjacent Chinese files are
human-facing translations.

## Repository Map

```text
AGENTS.md             Stable English cross-agent authority
AGENTS.zh-CN.md       Human-facing Chinese translation of AGENTS.md
ARCHITECTURE.md       Verified current architecture and repository map
ARCHITECTURE.zh-CN.md Chinese translation of the architecture map
TASK.md               Current task contract and recovery checkpoint
TASK.zh-CN.md         Chinese translation of the current task state
CLAUDE.md             Thin Claude Code import of AGENTS.md
README.md             English adoption guide and design rationale
README.zh-CN.md       Chinese adoption guide
LICENSE               MIT terms for this repository's original work
ATTRIBUTIONS.md       External-source, license, and inclusion-scope register
.agents/skills/       Six English-authoritative workflow Skills and translations
.github/workflows/    Read-only GitHub Actions validation
scripts/              Standard-library validator and regression tests
.gitignore            Minimal local-file protection
```

## Workflow Ownership

The six Skills are workflow routes, not a mandatory six-step pipeline:

- `$define-requirement` classifies work and obtains approval for L1/L2 work.
- `$bootstrap-repository` replaces template facts with verified project facts.
- `$deliver-change` coordinates approved substantive work and checkpoints.
- `$implement-change` performs one bounded coding slice.
- `$sync-project-guide` independently synchronizes durable facts and user-facing
  documentation.
- `$publish-change` performs only explicitly authorized external Git actions.

At session start, clients route from Skill metadata. They load only the body of
the selected Skill. L1/L2 work then reads the exact `CONTRACT_REF` Task and its
`ARCHITECTURE_REF` before editing. No client may infer a task file by scanning
the repository.

## Quality and Distribution Boundaries

- The template does not impose a framework, fixed documentation tree, universal
  TDD, mandatory pull requests, or automatic PRD generation.
- Source and executable tests are current-behavior evidence. Configuration,
  scripts, and documentation establish supporting facts; unverified claims do
  not become architecture facts.
- The root MIT license applies to this repository's original work. External
  sources and independently applicable terms remain recorded in
  `ATTRIBUTIONS.md`.
- Repository validation requires Python 3 and Git, with no third-party Python
  package. CI runs the validator regression tests plus template and portable
  validation with read-only repository permissions.

## Validation Commands

```text
python3 scripts/test_validate_rules.py
python3 scripts/validate-rules.py --template
python3 scripts/validate-rules.py
```

On Windows, `python` can replace `python3` when it points to Python 3. A local
Windows checkout with automatic CRLF conversion can produce the known exact
line-ending false positives for `LICENSE` and `CLAUDE.md`; LF workspaces and CI
are authoritative for the full validator result.
