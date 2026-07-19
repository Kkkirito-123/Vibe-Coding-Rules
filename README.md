# Vibe Coding Rules

**English** | [简体中文](README.zh-CN.md)

A technology-neutral ruleset for evidence-driven AI coding. The generated rules
do not require a particular target-project stack. The optional local rulekit
requires Python 3.9 or newer; creating a repository through GitHub Template does
not require the target project to use Python.

The template keeps the collaboration contract small enough to reuse while
preserving the important engineering boundaries: one authority per concern,
inward dependencies, thin entrypoints, adapters at external edges, explicit side
effects, evidence-based acceptance, and verifiable delivery.

## Authority chain

```text
AGENTS.md  -> mandatory entry pointer
CLAUDE.md  -> generic English authority
PROJECT.md -> project-specific authority, subordinate to CLAUDE.md
*.zh-CN.md -> human-facing translation only
```

Put product-specific facts in `PROJECT.md`. Change the reusable `CLAUDE.md`
baseline only through an intentional, reviewed ruleset upgrade.

## Create a GitHub repository from the template

```bash
gh repo create my-project \
  --private \
  --template Kkkirito-123/vibe-coding-rules \
  --clone
```

Then complete `PROJECT.md` before substantive implementation.

## Create a local project rules directory

From a clone of this repository:

```bash
python3 tools/rules_init.py new /path/to/new-project --dry-run
python3 tools/rules_init.py new /path/to/new-project
```

`new` requires a nonexistent target and creates the three managed rule files plus
an unconfigured, project-owned `PROJECT.md`.

## Install into an existing repository

```bash
python3 tools/rules_init.py install /path/to/existing-project --dry-run
python3 tools/rules_init.py install /path/to/existing-project
```

The default performs a complete conflict check before writing, uses atomic
replacement per file, and attempts rollback if a later write fails:

- missing managed files are created;
- identical managed files are skipped;
- a different managed file blocks the entire operation before any write;
- an existing `PROJECT.md` is always treated as project-owned and left unchanged;
- symlinks, directories, and special files at managed paths are rejected.

Explicit replacement is available only with an automatic backup:

```bash
python3 tools/rules_init.py install /path/to/project --replace-existing
```

Backups are written under `.vibe-rules-backup/` in the target repository. Existing
repositories should ignore that path and review or remove backups after a
successful migration so they are not committed accidentally.
Rulekit never performs a Markdown merge because merging authority files cannot be
made safely implicit.

## Verify managed rules

```bash
python3 tools/rules_init.py verify /path/to/project
python3 tools/rules_init.py verify /path/to/project --json
```

Exit codes:

| Code | Meaning |
| --- | --- |
| `0` | success, identical, or safe dry-run |
| `1` | filesystem, manifest, or internal error |
| `2` | CLI argument error |
| `3` | conflict or unsafe target |
| `4` | verify found a missing or changed managed file |

## Validate this template

```bash
python3 tools/check_rules.py
python3 -m unittest discover -s tests -p "test_*.py"
```

The GitHub workflow runs the same checks on Python 3.9 and the latest Python.
The automation has no third-party Python dependencies and invokes no shell,
network, Git, or provider API.

Rulekit automates rule inheritance only. It does not initialize Git, choose a
technology stack, or generate product source and feature modules.

## Important template limitation

GitHub templates copy a snapshot when a repository is created. Later updates to
this template do not automatically flow into repositories already created from
it. Use `rules_init.py verify` to detect baseline drift and perform reviewed,
explicit updates; continuous upstream synchronization is intentionally outside
the first version.
