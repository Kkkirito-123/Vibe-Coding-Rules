# Vibe Coding Rules

[English](README.md) | **简体中文**

一套用于规范化 AI 辅助开发的个人跨 Agent 工程标准。把它作为 GitHub Template 使用，可以让
每个新项目从同一套边界、需求检查点、交付流程和证据规则开始，并在 `AGENTS.md` 中写入项目
真实的当前架构。

这套规范采用自适应原则：小任务保持轻量；只有复杂度和长期价值确有依据时，才增加持久规格、
模块指南、脚本或平台门禁。

## 运行模型

```text
新仓库
  -> 初始需求分级 -> 确认范围
  -> 检查真实代码并初始化项目指南
  -> 在 AGENTS.md 中维护当前架构

实质修改
  -> 定义需求 -> 一次确认
  -> 交付有边界的切片 -> 验证 -> 审查完整 Diff
  -> 分别决定是否更新 Agent 指南与 README
  -> 只有明确授权后才发布
```

`AGENTS.md` 是持久规则权威和当前运行地图。可复用流程位于 `.agents/skills/`，按需加载；
确定性规则包检查位于 `scripts/`。

## 仓库地图

```text
AGENTS.md             英文跨 Agent 权威和当前模板地图
AGENTS.zh-CN.md       面向人的中文翻译
CLAUDE.md             Claude Code 对 AGENTS.md 的轻量导入
README.md             英文使用指南和设计依据
README.zh-CN.md       中文使用指南
LICENSE               本仓库原创内容的 MIT 许可条款
ATTRIBUTIONS.md        已审计的外部来源与许可证清单
.agents/skills/       六个仓库级工作流 Skill
.github/workflows/    对 PR 和 main 分支推送执行只读验证
scripts/              规则包的标准库验证和回归测试
.gitignore            最小本地文件保护
```

模板不包含应用运行时、框架、生成源码树、固定文档层级、必须 PR 流程或指定应用架构。

## 创建仓库

```bash
gh repo create my-project \
  --private \
  --template Kkkirito-123/Vibe-Coding-Rules \
  --clone
```

GitHub Template 是创建时的快照；模板后续更新不会自动修改已经创建的仓库。

## 首次初始化

开始实质开发前，把下面这段话交给编码 Agent：

```text
阅读 AGENTS.md。先对我的初始需求分级并定义范围，提交目标、用户或干系人、MVP、非目标、
预计文件范围、验收标准、假设、验证方式和风险，等待我确认。确认后，检查真实仓库并执行
bootstrap-repository 工作流。保留核心工程契约和仓库 Skills，删除仅供模板使用的文字，用经过
验证的当前产品定位、高层架构和主要流程、目录职责、标准命令、边界、敏感运行事实和验证方式
替换模板地图。没有内容或未经验证的章节直接省略。第一个垂直切片宣布完成前，再次检查并同步
指南。
```

Codex 可以原生调用 `$define-requirement` 和 `$bootstrap-repository`。客户端不能发现仓库 Skill
时，应在 `AGENTS.md` 路由后读取对应的 `.agents/skills/<name>/SKILL.md`。

## 需求与 PRD 策略

不会为每个需求自动生成 PRD。

| 等级 | 典型工作 | 所需产物 |
| --- | --- | --- |
| L0 — 无需需求审批 | 查询、只读审查、不要求修复的诊断、纯机械式小修复，或目标明确且不跨越高影响边界的局部低风险行为修复 | 不生成 PRD；直接遵循核心契约，行为修复可使用 `$implement-change` |
| L1 — 变更契约 | 普通功能、重构、多文件修复、常规 patch/minor 依赖升级、行为不变的 lockfile 维护或其他实质修改 | 对话内简明契约和一次用户确认；依赖工作仍需风险分级验证 |
| L2 — 持久规格 | 跨服务或跨会话工作；API 或 Schema 变化；新增/删除生产依赖；major/核心运行时升级；影响安全、许可证、成本、兼容性或迁移的依赖变化；权限、破坏性或高成本变化 | 复用已有 Issue/规格/设计；没有时，只有路径和范围获批后才创建 |

每个 L1 或 L2 契约都包含目标、用户或干系人、MVP、非目标、预计范围、可观察验收标准、风险、
假设和验证方式。只有范围或重大风险变化时才再次确认。

## 仓库 Skill

| Skill | 使用时机 |
| --- | --- |
| `$define-requirement` | 对尚未批准或存在歧义的实质需求分级，并判断是否需要持久规格 |
| `$bootstrap-repository` | 首次获批检查仓库，用经过验证的项目事实替换模板上下文 |
| `$deliver-change` | 编排已批准的实质修改，完成实现、验证、最终审查和指南同步 |
| `$implement-change` | 以最小、手术式修改实现一个已明确边界的编码切片 |
| `$sync-project-guide` | 检查目标范围内的全部 Git 变化，分别判断是否同步 Agent 指南和面向用户的 README；只读检查不得编辑 |
| `$publish-change` | 预检并执行明确授权的 Commit、Push 或 PR 动作；修改尚未就绪时停止 |

`$publish-change` 禁止隐式调用。完成实现不代表获得外部写入权限。

## 个人工程原则

- 从真实上下文开始：编辑前阅读所属实现、契约、测试、文档、规则和 Git 状态。
- 先建立边界，再写代码：一个目标、明确非目标、可观察成功条件、预计范围和已知风险。
- 优先小而完整的垂直切片，不一次构造大型推测性方案。
- 保持手术式修改：不顺手重构、不大范围格式化、不建立未使用抽象、不提前“通用化”，也不在
  没有当前需求时增加依赖。
- 验证强度与风险匹配。先跑聚焦检查，再跑适当的完整门禁；不得把 Mock 或静态证据冒充端到端
  结果。
- 审查完整 Diff 及其上下文，而不只检查测试是否为绿色。
- 把权限、失败、证据和可追踪性作为明确边界；停止无效重复，如实报告不确定性。
- 代码变化时同步当前架构和长期运行事实；不要把指南写成 Changelog 或 TODO 列表。
- 保护用户工作；破坏性或外部动作必须单独获得明确授权。
- 只根据反复出现的真实摩擦改进规范，不追求假想的全面性。

## 保持架构最新

代码改变目录或归属、服务拓扑、主要流程或入口、依赖方向、公共协议、兼容或安全边界、标准
命令、配置来源或优先级、重要默认值、数据或存储归属、Schema 或迁移责任、仓库工作流、
Agent 或 Skill 路由、关键质量门、生成代码归属、许可证或分发边界，或 Agent 修改前必须知道
的运行事实时，必须在同一修改中更新所有受影响的所属 `AGENTS.md`；仓库级事实还要同步根指南。

内部重构或小修复没有改变这些事实时，`$sync-project-guide` 返回带理由的
`GUIDE_NO_UPDATE`，并为 README 单独决策。授权范围内完成修改后输出 `GUIDE_UPDATED` /
`README_UPDATED`；只读检查或超出授权范围但发现需要更新时输出 `GUIDE_UPDATE_REQUIRED` /
`README_UPDATE_REQUIRED`；无需变化时输出 `GUIDE_NO_UPDATE` / `README_NO_UPDATE`。同一修改
可以影响两类文件。只有长期细节无法再放入导航指南时才建立更深的架构文档。

## 按证据扩展

| 项目状态 | 只增加有依据的内容 |
| --- | --- |
| 小型仓库 | 一份简洁的根级权威、实际支持的薄适配器、源码和测试 |
| 标准产品 | 为已批准的长期决策增加已填写的产品规格或技术设计 |
| 大型仓库或 Monorepo | 只为命令、技术、所有权、架构或风险确有差异的子树增加模块级 `AGENTS.md` |
| 重复且复杂的操作 | 一个标准脚本、Package Command 或 `Makefile` 目标 |
| 跨多个 PR 的长期项目 | 一份不会和其他载体重复状态的持久跟踪器 |

需求池属于 Issue 或选定的跟踪器；当前修改证据属于 Diff、检查、Commit 和使用时的 PR；可执行
行为属于源码和测试。

## 验证本规范

```bash
python3 scripts/test_validate_rules.py
python3 scripts/validate-rules.py --template
python3 scripts/validate-rules.py
```

Windows PowerShell 把 `python3` 替换为 `py -3`。验证器需要 Python 3 和 Git，但不需要第三方
Python 包。模板模式检查模板采用文件、Skill Frontmatter 与 UI 元数据的准确层级、Skill 路由及
保留双语文件的引用集合一致性、可发布的根级与模块指南、仓库内本地 Markdown 链接、轻量
`CLAUDE.md` 导入、整个规则包内容中的常见凭证模式、规则文件的 staged/worktree 一致性，以及
staged 与 unstaged Git 空白错误。一旦暂存了任意规则变化，其他可发布规则变化也必须全部暂存；
验证器不会把 index 与工作区混合状态认证为一个完整快照。它不宣称能验证翻译语义完全一致，也
不会发起网络请求；外部来源的当前内容重要时需要单独检查。

GitHub Actions 会通过 `.github/workflows/validate.yml`，对每个 Pull Request 和推送到 `main`
的修改执行相同的三项检查，并只授予仓库内容读取权限。引用的 GitHub 官方 Actions 固定到
不可变提交，并记录在 `ATTRIBUTIONS.md`。

初始化替换模板专属 README 后，派生项目使用便携核心检查：

```bash
python3 scripts/validate-rules.py
```

## 跨 Agent 兼容

- Codex 原生发现 `.agents/skills/` 中的仓库 Skill。
- Claude Code 读取 `CLAUDE.md`，由它导入同一份 `AGENTS.md`。Claude 的原生 Skill 路径不同，
  因此本模板通过 `AGENTS.md` 显式路由文件，不维护第二套 Skill 正文。
- 其他客户端可以读取 `AGENTS.md` 及路由到的 `SKILL.md` 来执行同一文件协议；未验证时不宣称
  支持原生发现。

这样可以保持一个权威工作流正文，避免不同客户端之间发生漂移。

## 设计依据

这是独立撰写的个人规范，只吸收通用方法，不复制上游项目文字或代码：

- [OpenAI Codex `AGENTS.md` 指南](https://developers.openai.com/codex/guides/agents-md)、
  [Codex Skills](https://developers.openai.com/codex/skills)、[Claude Code 项目记忆](https://code.claude.com/docs/en/memory)
  和开放的 [Agent Skills 规范](https://agentskills.io/specification)，用于确定权威、适配器和渐进
  加载模型。
- [Google Engineering Practices](https://google.github.io/eng-practices/review/developer/small-cls.html)
  与 Microsoft 公开的 [Engineering Fundamentals Playbook](https://microsoft.github.io/code-with-engineering-playbook/code-reviews/pull-requests/)
  用于提炼小范围修改、可审查性和风险分级证据；这些是公开指南，不代表每个内部团队的强制
  政策。
- [OpenGUI](https://github.com/Core-Mate/OpenGUI) 提供简洁、项目专属的架构和运行事实地图参考；
  [DeerFlow](https://github.com/bytedance/deer-flow) 提供根级/模块级分层和确定性边界检查参考。
- 腾讯技术工程介绍的[端到端 Skill 工作流](https://mp.weixin.qq.com/s/mGGIbFyF4U1PrBJVdfgcvg)
  用于提炼逐步收敛、检查点、失败分类、证据链和按需跨会话状态。
- 社区项目 [obra/superpowers](https://github.com/obra/superpowers)、
  [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) 和
  [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills)
  用于研究工作流与编码纪律；最后一个是社区整理，并非 Andrej Karpathy 官方仓库。

以上所有来源的完整清单、固定版本、许可证状态、使用范围和纳入判断统一维护在
[`ATTRIBUTIONS.md`](ATTRIBUTIONS.md)。

## 许可证与归属

本仓库原创实现与文字采用 [MIT License](LICENSE)，版权声明为
`Copyright (c) 2026 Kkkirito-123`。复制或分发全部或实质性部分时必须保留该版权和许可声明。

外部作品继续受各自条款约束，不会被本仓库重新许可为 MIT。除标准许可证声明外，本仓库未
内嵌第三方源代码、图片或实质性表达段落；所有研究来源、核验版本、许可证状态和仅作参考的
边界见 [`ATTRIBUTIONS.md`](ATTRIBUTIONS.md)。以后若复制或修改第三方材料，发布前必须完成
兼容性审查并保留全部必需声明。
