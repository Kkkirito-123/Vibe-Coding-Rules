# Vibe Coding Rules

[English](README.md) | **简体中文**

一个用于规范 AI 辅助编码的极简 GitHub 模板。

它只提供一个薄入口和一个权威规则文件，重点约束：职责归属明确、少建文件、依赖方向稳定、
修改安全、验证有证据。

## 文件

```text
AGENTS.md          AI 入口
CLAUDE.md          英文权威
CLAUDE.zh-CN.md    中文翻译
README.md          英文说明
README.zh-CN.md    中文说明
.gitignore         最小本地文件保护
```

## 创建新仓库

```bash
gh repo create my-project \
  --private \
  --template Kkkirito-123/vibe-coding-rules \
  --clone
```

GitHub Template 会把这些文件复制到新仓库，不强制引入 runtime、framework、代码生成器或
预设项目目录。

开始实质开发前，只把已经确认的项目目录所有者、标准命令和敏感区域补充到
`CLAUDE.md` 最后一节。保持规则链简短，默认不创建额外的计划或文档目录。

GitHub Template 复制的是创建时快照；模板后续更新不会自动同步到已有仓库。
