# Vibe Coding Rules

[English](README.md) | **简体中文**

> [!IMPORTANT]
>
> 一套用于规范化 AI 辅助开发的个人跨 Agent 工程标准。把它作为 GitHub Template 使用，可以让
> 每个新项目从同一套边界、需求检查点、交付流程和证据规则开始，并在 `AGENTS.md` 与
> `ARCHITECTURE.md` 中记录项目真实的当前事实。
>
> **2026-08-08 更新：拆分稳定规则、架构和活动任务**
>
> 实践中发现，长时间任务在需求新增或变化、上下文压缩以及持续新增文件时，容易逐渐脱离原始
> 目标。现在 `AGENTS.md` 只保留稳定规则、权限、路由和停止条件；`ARCHITECTURE.md` 保存已验证
> 的当前事实；`TASK.md` 保存活动的已批准契约和恢复检查点。revision 检查会在任务与最新需求
> 不一致时停止实现。这是持久协议，不是平台 Harness；客户端仍需在规定检查点重新读取来源。

这套规范采用自适应原则：小任务保持轻量；只有复杂度和长期价值确有依据时，才增加持久规格、
模块指南、脚本或平台门禁。

## 运行模型

```text
新仓库
  -> 初始需求分级 -> 确认范围
  -> 检查真实代码并初始化 ARCHITECTURE.md
  -> 在 AGENTS.md 中维护稳定路由和安全规则

实质修改
  -> 定义需求 -> 一次确认
  -> 将已批准的 L1/L2 契约写入 TASK.md
  -> 每个切片或恢复前读取 TASK.md + ARCHITECTURE.md
  -> 交付有边界的切片 -> 验证 -> 审查完整 Diff
  -> 分别决定是否更新 Guide、Architecture 和 README
  -> 只有明确授权后才发布
```

`AGENTS.md` 是稳定权威规则；`ARCHITECTURE.md` 是已验证的当前事实地图；`TASK.md` 是当前
L1/L2 契约和恢复检查点。可复用流程位于 `.agents/skills/`，采用渐进式披露：先根据 `name`
和 `description` 路由，只在命中后加载所选英文 `SKILL.md` 正文。确定性规则包检查位于 `scripts/`。

## 仓库地图

```text
AGENTS.md             英文稳定跨 Agent 权威规则
AGENTS.zh-CN.md       面向人的中文翻译
ARCHITECTURE.md       已验证的当前架构和仓库地图
ARCHITECTURE.zh-CN.md 中文架构翻译
TASK.md               当前 L1/L2 契约和恢复检查点
TASK.zh-CN.md         中文任务翻译
CLAUDE.md             Claude Code 对 AGENTS.md 的轻量导入
README.md             英文使用指南和设计依据
README.zh-CN.md       中文使用指南
LICENSE               本仓库原创内容的 MIT 许可条款
ATTRIBUTIONS.md        已审计的外部来源与许可证清单
.agents/skills/       六个英文权威工作流 Skill 及相邻的中文人类可读译文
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
预计文件范围、验收标准、假设、验证方式和风险，等待我确认。确认后，将已批准契约写入 TASK.md，
再检查真实仓库并执行 bootstrap-repository 工作流。保留核心工程契约和仓库 Skills，删除仅供模板
使用的文字，用经过验证的当前产品定位、高层架构和主要流程、目录职责、标准命令、边界、敏感
运行事实和验证方式替换 ARCHITECTURE.md。让 AGENTS.md 只保留稳定规则。没有内容或未经验证的
章节直接省略。第一个垂直切片宣布完成前，再次检查并同步 Architecture。
```

Codex 可以原生调用 `$define-requirement` 和 `$bootstrap-repository`。客户端不能发现仓库 Skill
时，只应在 `AGENTS.md` 路由命中后读取对应的 `.agents/skills/<name>/SKILL.md`。每个相邻的
`SKILL.zh-CN.md` 都是面向人的译文，不参与路由和执行。

## 需求与 PRD 策略

不会为每个需求自动生成 PRD。

| 等级 | 典型工作 | 所需产物 |
| --- | --- | --- |
| L0 — 无需需求审批 | 查询、只读审查、不要求修复的诊断、纯机械式小修复，或目标明确且不跨越高影响边界的局部低风险行为修复 | 不生成 PRD；直接遵循核心契约，行为修复可使用 `$implement-change` |
| L1 — 变更契约 | 普通功能、重构、多文件修复、常规 patch/minor 依赖升级、行为不变的 lockfile 维护或其他实质修改 | 对话中形成完整契约，批准后写入准确的 `TASK.md` 引用；依赖工作仍需风险分级验证 |
| L2 — 持久规格 | 跨服务或跨会话工作；API 或 Schema 变化；新增/删除生产依赖；major/核心运行时升级；影响安全、许可证、成本、兼容性或迁移的依赖变化；权限、破坏性或高成本变化 | 持久化已批准的 Task 契约；Issue/规格/设计作为外部证据，需要时只有路径和范围获批后才创建 |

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

## 请求如何经过 Skills

Skills 是路由，不是必须逐项执行的检查表。任务只加载并遵循当前阶段需要的工作流，不会按顺序
运行全部六个 Skill。

### 案例一：询问程序

```text
“这个模块做什么？不要修改。”
  -> 读取 AGENTS.md
  -> 分级为 L0 只读工作
  -> 检查源码、测试和文档
  -> 直接回答；无需进入仓库 Skill
```

### 案例二：修复一个明确的低风险 Bug

```text
“修复这个函数收到 null 参数时崩溃的问题。”
  -> 确认目标、行为和成功检查均准确
  -> $implement-change
  -> 运行聚焦回归检查
  -> 分别作出 Guide 和 README 同步决定
```

如果检查发现需要新增依赖、修改公共 API 或 Schema、超出允许范围、削弱测试，或引入新的安全
与数据完整性决策，`$implement-change` 必须停止，并把工作路由回 `$define-requirement` 或进入
`$deliver-change`。

### 案例三：交付普通功能或重构

```text
“给这个应用增加用户登录。”
  -> $define-requirement
  -> 使用 READY_FOR_APPROVAL 提交目标、用户、MVP、非目标、范围、
     验收标准、验证方式和风险
  -> 用户明确批准一次
  -> $deliver-change
       -> 每个有边界切片使用 $implement-change
       -> 集成验证并审查完整 Diff
       -> $sync-project-guide
  -> 最终交付报告
```

当前契约只设置一次批准检查点。除非范围、用户可见行为、公共契约、成本、安全或重大风险发生
变化，否则 Agent 不会在 Skill 之间重复请求确认。L1/L2 契约批准后写入准确的 `CONTRACT_REF`
Task，每个切片只更新恢复检查点。最终证据形成后将 Task 标记完成，再恢复为 `IDLE`；长期历史
保留在 PR、报告或跟踪器中。

### 案例三点一：上下文压缩后的恢复

```text
恢复会话或不确定连续性
  -> 读取 AGENTS.md
  -> 读取准确的 CONTRACT_REF 和 ARCHITECTURE_REF
  -> 读取最新检查点和 Git 状态/Diff
  -> 比较 revision、批准状态、范围和当前请求
  -> 全部一致才继续；否则 BLOCKED -> $define-requirement
```

不得凭记忆重建缺失目标，也不得从新增文件猜测任务。

### 案例三点二：实现期间需求变化

```text
新增行为、范围、验收、成本、安全或重大风险要求
  -> 停止当前切片
  -> 将 Task 标为 BLOCKED 并报告差异
  -> $define-requirement -> 新完整 revision -> 明确批准
  -> 更新 Task，再通过 $deliver-change 继续
```

### 案例四：处理高影响修改

API 或 Schema 变化、迁移、生产依赖变化、权限、破坏性行为及其他 L2 工作，先使用
`$define-requirement` 复用或建立持久规格，其中包括发布和恢复决定。批准后由
`$deliver-change` 负责实现和集成证据。

特殊路径保持独立：首次批准的模板初始化使用 `$bootstrap-repository`；只涉及 Guide 或 README
的任务使用 `$sync-project-guide`；Commit、Push 或 PR 只有在这些准确动作获得单独授权后才使用
`$publish-change`。

## 复杂任务的额外保护

以下机制只在任务存在明显不确定性、故障或较高风险时启用。普通查询和小修改不会因此增加
额外流程。

### 需求不清楚：先确认再开发

例如增加登录功能时，`$define-requirement` 会先检查现有用户体系和项目实现，再确认登录方式、
会话期限和账号找回等关键需求。影响功能范围的问题确认后，才会进入开发。

### 故障原因不清楚：先定位再修复

例如程序因空值崩溃时，`$implement-change` 会先复现问题并追踪数据来源，通过最小检查验证原因，
然后修复真正的故障点并增加回归测试。无法确认原因时，不会提交猜测性修改。

### 高风险修改：增加独立审查

涉及支付、安全、权限、数据结构或公共接口时，`$deliver-change` 会在实现和验证后增加一次独立
审查，重点检查需求覆盖、风险和验证证据。发现严重问题后，必须先修复，或由用户明确决定是否
接受风险。

## Skills 如何交接工作

Skill 的“通信”是结构化交接，不是文件之间进行隐式对话。当前工作流把已批准目标、范围、状态
和证据交给下一个命中的工作流。交接或完成时报告：

| 字段 | 含义 |
| --- | --- |
| `STATUS` | 当前工作流结果，例如 `IMPLEMENTED`、`BLOCKED` 或 `DELIVERED` |
| `OBJECTIVE` | 当前追求的单一结果 |
| `SCOPE` | 允许的文件、组件和明确排除项 |
| `APPROVAL` | `not-required`、`pending` 或 `confirmed` |
| `EVIDENCE` | 实际执行的检查及其能够证明的内容 |
| `UNVERIFIED` | 当前证据未覆盖的行为 |
| `REMAINING_RISK` | 当前阶段结束后的已知剩余风险 |
| `NEXT_ROUTE` | 下一个 Skill 或直接完成路径 |

对正在进行的 L1 或 L2 工作，交接还要携带 `CONTRACT_REF`、`CONTRACT_REVISION` 和
`ARCHITECTURE_REF`。批准属于该修订版，而不是笼统的需求主题。完整契约保留在准确的 Task
文件中；Issue、PR、规格、设计或跟踪器保存外部证据和历史，不重复活动状态。

一个局部修复的交接示例：

```text
STATUS: IMPLEMENTED
OBJECTIVE: 防止 null 输入导致解析器崩溃
SCOPE: 解析器参数验证及其聚焦回归测试
APPROVAL: not-required
EVIDENCE: 聚焦回归测试已通过
UNVERIFIED: 未运行完整端到端测试套件
REMAINING_RISK: 解析器参数验证之外没有已知行为变化
NEXT_ROUTE: $sync-project-guide
```

从未进入仓库 Skill 的简单 L0 问题不需要该交接格式。

## 长时间任务如何保持对齐

`AGENTS.md` 是稳定的项目指南，不是当前功能需求池或任务日志。每个已批准的 L1/L2 交付都使用
一份准确 Task，默认是根级 `TASK.md`。它保存完整契约和最新检查点：当前切片、允许范围、依赖、
状态、验收证据、阻塞项和一个下一动作。Issue、PR、规格、设计或跟踪器可以保存历史，但不能在
执行期间替代本地 Task。

当用户新增需求，或改变行为、范围、验收、成本、安全或重大风险时，当前批准立即失效。正在
进行的实现停止，报告差异，并路由到 `$define-requirement` 生成下一份完整修订版。不改变契约
的澄清无需重新批准。

创建新文件前，必须把它映射到已批准的组件范围和当前验收标准或有边界的切片。普通实现文件
不写入 `AGENTS.md` 或 `ARCHITECTURE.md`；只有当前长期事实发生变化时才更新 Architecture。
上下文压缩或会话恢复后，Agent 重新读取 `AGENTS.md`、准确 Task、准确 Architecture 引用和
Git 状态。必要来源不可用，或修订版与范围不再一致时，停止并返回 `$define-requirement`，不得
凭记忆重建需求。

## 当前工作流保证

- 渐进式披露：先根据每个 Skill 的简短 `name` 和 `description` 路由，然后只加载命中的英文
  `SKILL.md` 正文。
- 一个执行权威：英文 `SKILL.md` 定义行为；相邻的 `SKILL.zh-CN.md` 是同步的人类可读译文。
- 显式转移：每个工作流都有如实的完成状态和准确下一路由；`$implement-change` 会停止，而
  不是静默扩大范围。
- 保留证据：`$deliver-change` 把验收标准映射到组件和检查，不复用因集成而失效的证据。
- 低扰动指南：只有下一个 Agent 在安全编辑相关区域前必须知道某项事实时，
  `$sync-project-guide` 才记录它。
- 有边界的发布：一次请求可以授权多个明确列出的发布动作，但不得推断未列出的 Commit、
  Push、PR、Merge、Release 或 Force Push 权限。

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
的运行事实时，必须在同一修改中更新所有受影响的 `ARCHITECTURE.md`；稳定规则变化才更新
所属 `AGENTS.md`。

内部重构或小修复没有改变这些事实时，`$sync-project-guide` 分别返回
`GUIDE_NO_UPDATE`、`ARCHITECTURE_NO_UPDATE` 和 README 决策。授权范围内完成修改后输出相应的
`*_UPDATED`；只读检查或超出授权范围但发现需要更新时输出相应的 `*_UPDATE_REQUIRED`；无需变化
时输出相应的 `*_NO_UPDATE`。Task 进度不是 Guide 或 Architecture 更新。只有长期细节无法再
放入当前地图时才建立更深的架构文档。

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

- Codex 原生发现 `.agents/skills/` 中作为英文权威的 `SKILL.md`；相邻的 `SKILL.zh-CN.md` 是
  面向人的中文译文。
- Claude Code 读取 `CLAUDE.md`，由它导入同一份 `AGENTS.md`。Claude 的原生 Skill 路径不同，
  因此本模板通过 `AGENTS.md` 显式路由文件，不维护第二套客户端专属的可执行 Skill 正文。
- 其他客户端可以读取 `AGENTS.md` 及路由到的 `SKILL.md` 来执行同一文件协议；未验证时不宣称
  支持原生发现。

这样可以保持一个可执行工作流权威，同时保留同步的中文人类可读译文。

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
- [AI Agents in Depth](https://github.com/bojieli/ai-agent-book/tree/060c42d5373a6b281771acbe3d11d48e76ff6978)
  的 Hermes 实验提供任务契约、验证要求和明确停止条件的参考；本项目只独立吸收方法，不复制
  Hermes 的任务文件或报告内容。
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
