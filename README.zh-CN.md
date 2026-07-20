# Vibe Coding Rules

[English](README.md) | **简体中文**

一个用于规范化 AI 辅助开发的极简、自适应 GitHub Template。它从小规模开始，记录经过验证
的仓库事实，并且只在项目确有需要时增加规格、模块规则、脚本或路线图。

## 文件

```text
AGENTS.md          跨 Agent 英文权威
AGENTS.zh-CN.md    面向人的中文翻译
CLAUDE.md          Claude Code 对 AGENTS.md 的导入入口
README.md          英文介绍
README.zh-CN.md    中文介绍
.gitignore         最小本地文件保护
```

模板不包含运行时、框架、生成的源码树、强制文档层级或固定架构风格。

## 创建仓库

```bash
gh repo create my-project \
  --private \
  --template Kkkirito-123/vibe-coding-rules \
  --clone
```

GitHub Template 是创建时的快照；模板后续更新不会自动修改已经创建的仓库。

## 首次初始化

开始实质开发前，把下面这段话交给编码 Agent：

```text
阅读 AGENTS.md，检查当前仓库，然后用经过验证的项目事实替换完整的“模板仓库画像”，并同步
AGENTS.zh-CN.md。产品事实确认后替换模板专属 README 内容。不要虚构命令，不要创建空目录和
空文档。实现前先提交产品增量、MVP 范围、计划文件、验收标准和风险，等待我确认。第一个垂直
切片宣布完成前，用实际落地的目录、命令和验证方式重新检查并更新项目画像。
```

项目画像只包含能帮助 Agent 正确行动的事实：仓库定位、真实目录所有者、标准命令、敏感区域、
兼容性约束和验证要求。

## 自适应流程

```text
想法 -> 产品增量 -> 确认 -> 按需初始化或设计
     -> 可工作的垂直切片 -> 验证 -> PR -> 合并 -> 反馈
```

- 恢复已有文档行为的小修复不需要新建 PRD。
- 用户可见功能先确认简明产品增量；只有长期归属确有需要时才更新现有产品规格或技术设计。
- 公共 API、Schema、安全、权限、高成本 Provider 和核心技术栈变化，需要明确技术确认以及迁移
  或回滚路径。
- 首次初始化后，完成的功能和其他实质性修改建议使用范围明确的分支和 PR。项目或用户批准
  直接交付时不作强制要求，但仍需执行同等的 Diff 审查和验证。

## 按证据扩展

| 项目状态 | 只增加有依据的内容 |
| --- | --- |
| 小型仓库 | 一个根级规则权威，不创建模块级指南；只保留实际支持的薄工具入口、翻译、README、源码和测试 |
| 标准产品 | 为已批准的长期决策增加已填写的产品规格或技术设计 |
| 大型仓库或 Monorepo | 只为具有独立所有者、命令、技术栈、架构或风险的子树增加模块级 `AGENTS.md` |
| 重复且复杂的操作 | 一个标准 `Makefile`、Package Script 或 `scripts/` 入口 |
| 跨多个 PR 的长期项目 | 一个不会与其他状态来源重复的 Roadmap |

不自动创建固定 `docs/` 树、进度/TODO 文件、ADR 目录或脚本。需求池属于 Issue 或选定的任务
系统；当前修改证据属于 Diff 和 Commit，PR 在有帮助时使用；可执行行为属于代码和测试；运行
进度属于持久化应用状态。

## 设计参考

本模板吸收三类有效模式，但不完整复制任何项目：

- [OpenGUI](https://github.com/Core-Mate/OpenGUI) 展示的项目专属运行事实和敏感边界
- [DeerFlow](https://github.com/bytedance/deer-flow) 展示的跨 Agent 根导航与模块局部深度
- Kimi Code 风格的可持久化、AI 易读项目知识和可复现命令，但采用渐进方式，不提前创建大型
  项目文档树

最终得到的共享规则既能支持新 MVP，也能随着仓库出现真实模块、所有者、命令和风险而持续
扩展。

## 上游许可证参考

以下项目仅作为设计参考；本模板没有 Vendor 或复制它们的源码。

- **OpenGUI：**采用 [Business Source License 1.1](https://github.com/Core-Mate/OpenGUI/blob/main/LICENSE)，
  没有 Additional Use Grant，Change Date 为 2030-04-29，Change License 为 Apache License
  2.0。用于生产或商业用途前应查阅官方协议。
- **DeerFlow：**采用 [MIT License](https://github.com/bytedance/deer-flow/blob/main/LICENSE)。

这些上游许可证分别约束对应项目，不会自动成为本模板的许可证，也不能替代本仓库单独决定并
添加根 `LICENSE`。以上内容只是说明，具体权利与义务以链接中的官方协议原文为准。
