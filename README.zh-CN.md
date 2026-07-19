# Vibe Coding Rules

[English](README.md) | **简体中文**

一个用于规范驱动、纪律化 AI 辅助编码的极简 GitHub 模板。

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

## 默认流程

```text
想法 -> 产品增量 -> 确认 -> 产品规格与 MVP 技术设计
     -> 垂直切片 -> 验证 -> PR -> main -> 反馈
```

模板不会创建空的产品、源码、测试或文档树。产品确认后，Agent 可以创建已填写的英文
权威产品规格和当前 MVP 技术设计，并同步对应中文翻译。后续需求更新现有有效文档，不
创建 `v2` 或 `final` 副本。

经过批准的仓库初始化可以建立初始 `main`。之后的实质修改默认每个内聚目标使用一个
独立分支和 PR。当前文档描述已接受状态，Commit 保存快照，PR 记录原因、评审和验证。

GitHub Template 复制的是创建时快照；模板后续更新不会自动同步到已有仓库。
