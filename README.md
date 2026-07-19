# Vibe Coding Rules

**English** | [简体中文](README.zh-CN.md)

A minimal GitHub template for specification-driven, disciplined AI-assisted
coding.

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

## Default Workflow

```text
idea -> product delta -> approval -> product specification and MVP design
     -> vertical slice -> validation -> pull request -> main -> feedback
```

The template does not create empty product, source, test, or documentation trees.
After a product is confirmed, the agent may create populated English authority
documents and synchronized Chinese translations for the product specification and
current MVP technical design. Later requirements update the active documents
rather than creating `v2` or `final` copies.

An approved repository bootstrap may establish the initial `main`. Subsequent
substantive work uses one scoped branch and pull request per coherent objective by
default. Current documents describe the accepted state, commits preserve
snapshots, and pull requests record rationale, review, and validation.

GitHub templates are snapshots. Later template updates do not automatically flow
into repositories already created from it.
