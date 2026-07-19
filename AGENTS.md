# AGENTS.md

`CLAUDE.md` is the single source of truth for AI collaboration, architecture,
implementation, validation, and delivery rules in this repository.

All agents must read `CLAUDE.md` completely before taking repository actions.
If `PROJECT.md` exists, read it next for project-specific facts. If either file
names another English authority file, read that file before work in its scope.
Files ending in `.zh-CN.md` are human-facing translations and must not be used as
operational authority.

`PROJECT.md` is subordinate to `CLAUDE.md`: it may specialize the generic rules
but may not silently weaken or reverse them.

If `PROJECT.md` is marked `UNCONFIGURED`, or an applicable required field remains
`UNSET`, only inspection, planning, and project-bootstrap work may proceed.
Configure it with inspected evidence and user-confirmed choices before
substantive implementation. A concern that genuinely does not apply may be
recorded as `N/A` with a reason; do not create an empty layer merely to fill a
field.

The repository root is canonical. Local secrets, generated runtime state, build
artifacts, and tool caches are never source or rule authority.
