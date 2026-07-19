# Vibe Coding Rules

**English** | [简体中文](README.zh-CN.md)

A minimal GitHub template for disciplined AI-assisted coding.

It provides one thin entry file and one authoritative rule file. The rules focus
on clear ownership, minimal file creation, stable dependency direction, safe
changes, and evidence-based validation.

## Files

```text
AGENTS.md          AI entry pointer
CLAUDE.md          English authority
CLAUDE.zh-CN.md    Chinese translation
README.md          English introduction
README.zh-CN.md    Chinese introduction
.gitignore         Minimal local-file protection
```

## Create a Repository

```bash
gh repo create my-project \
  --private \
  --template Kkkirito-123/vibe-coding-rules \
  --clone
```

GitHub Template copies these files into the new repository. No runtime, framework,
code generator, or project directory layout is imposed.

Before substantive work, add only confirmed project-specific directory owners,
commands, and sensitive areas to the final section of `CLAUDE.md`. Keep the rule
chain short and do not create extra planning or documentation trees by default.

GitHub templates are snapshots. Later template updates do not automatically flow
into repositories already created from it.
