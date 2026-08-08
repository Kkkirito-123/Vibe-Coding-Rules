# AI Coding Agent 稳定仓库规则

本文件是配置为读取它的 Coding Client 的稳定仓库权威规则。Codex 原生读取
`AGENTS.md`；`CLAUDE.md` 为 Claude Code 导入同一权威文件。其他客户端必须
建立并验证显式路由。`ARCHITECTURE.md` 是当前事实地图，`TASK.md` 是当前
L1/L2 工作契约，`AGENTS.zh-CN.md` 是面向人类的中文阅读版。

## 1. 权威与优先级

- 进入仓库前先读本指南，再读取控制目标文件的最近一级 `AGENTS.md`。局部指南
  可以细化局部事实，但不能削弱根级安全、权限或发布边界。
- `AGENTS.md` 负责稳定规则和路由；`ARCHITECTURE.md` 负责已验证的当前仓库事实；
  已批准的 `TASK.md` 负责当前目标、范围、验收和检查点。任何文件都不能覆盖更安全
  的根级规则。
- 源码和可执行测试是当前行为证据。已批准的 Task 是预期行为证据。两者发生重大
  漂移时必须报告。
- 不得把假设、临时进度或历史细节写成 `AGENTS.md` 或 `ARCHITECTURE.md` 的事实。

## 2. 渐进式读取与恢复

按以下顺序读取，只加载当前路由需要的内容：

```text
1. 根级和最近一级 AGENTS.md
2. 用 Skill 名称和描述进行路由
3. 只加载被选中的 Skill 正文
4. L1/L2 工作读取准确的 CONTRACT_REF 和 ARCHITECTURE_REF
5. 读取归属源码、测试、配置、文档和 Git 状态
```

- L0 查询和准确的低风险检查可以在读取相关规则与源码后结束，不要机械加载
  Task 或完整架构地图。
- L1/L2 默认使用 `TASK.md`。如果使用其他已批准任务位置，交接必须提供准确的
  `CONTRACT_REF`；不得扫描仓库并猜测。
- Bootstrap 或实现前读取相关 `ARCHITECTURE_REF`。用源码和可执行测试修正过时的
  架构事实，再路由到 `$sync-project-guide`。
- 上下文压缩、会话恢复或连续性不确定时，重新读取本指南、准确 Task、准确
  Architecture 引用、最新检查点和 Git 状态。任一来源缺失，或 revision、范围、
  批准状态不一致时必须停止。

## 3. 初始化模板

本仓库是可复用的 GitHub Template。对派生仓库进行首次批准初始化时，如果初始范围
仍需批准，先使用 `$define-requirement`，再使用 `$bootstrap-repository`。

Bootstrap 必须：

1. 在描述项目之前检查真实仓库；
2. 保留本稳定工作契约、Skill 路由、证据边界、架构同步规则和发布边界；
3. 用已验证的项目事实替换 `ARCHITECTURE.md` 中的模板事实；
4. 让 `AGENTS.md` 专注于稳定规则，不在其末尾追加项目地图；
5. 保持 `CLAUDE.md` 为轻量导入，并保留项目实际使用的 Skills；
6. 保留适用的许可证和归属声明；
7. 在第一个垂直切片落地后重新检查并同步 Architecture。

不得虚构命令、所有者、模块、路径、未来目录或验证结果。架构文档中没有用处的
章节应省略。面向用户的安装和行为放入 README。

## 4. 核心工作契约

- 除非用户要求其他语言，默认用中文回复。使用 UTF-8；源码标识符、API 名称和测试
  名称遵循代码库语言。
- 一次只服务一个明确目标。修改前读取归属实现、契约、测试、相关文档和 Git 状态。
- 保留用户无关的现有工作。不得覆盖、回滚、删除、发布或重新格式化无关改动。
- 新功能、重构、删除、依赖或 Schema 修改、批量修改、全局配置变更及其他高影响
  工作，必须先展示目标、用户/干系人、MVP、非目标、范围、验收、验证方式和风险，
  等待批准后再执行。
- L1/L2 实现必须具备准确 `CONTRACT_REF`、正数 `CONTRACT_REVISION`、相等的
  `APPROVED_REVISION` 和已确认批准。批准只适用于该 revision；实质变化会使其失效。
- L1/L2 默认契约文件是 `TASK.md`。更新已批准 Task 及其中文翻译属于工作流状态，
  不代表获得了修改批准范围外产品文件的权限。
- 创建新文件前，必须将它映射到批准范围和验收标准或有界切片。新增持久模块、入口、
  所有权、命令、接口、数据边界或风险边界时还必须同步 Architecture。
- 如果歧义会改变用户行为、公共契约、成本、安全或范围，展示选项并请求决定。否则
  使用最小可逆假设并报告。
- 优先采用解决批准问题所需的最小完整改动。不得添加推测功能、抽象、兼容层、依赖
  或未来扩展。
- 不得在源码、参数、fixture、日志、截图、清单或报告中暴露凭据、私有端点、个人
  数据或机密内容。
- 区分权限、实现、环境、验证路径和工具失败。相同失败最多重复三次。
- 只能声明实际运行过的检查，并区分静态、Mock、构建、集成、Provider、设备和端到端
  证据。

## 5. 通过 Skills 路由工作

可复用工作流位于 `.agents/skills/`，使用渐进式披露。会话开始时用每个 Skill 的
`name` 和 `description` 路由；只有命中范围后才加载完整英文 `SKILL.md`。没有原生
发现能力的客户端只读取被选中的文件。

```text
未批准或有歧义的变更 -> $define-requirement -> 批准

首次模板初始化 -> $bootstrap-repository -> 架构检查点
已批准的实质交付 -> $deliver-change
  -> $implement-change -> 集成验证 -> $sync-project-guide
一个准确的低风险切片 -> $implement-change -> 同步决策
只涉及指南、架构或 README -> $sync-project-guide

明确的 Commit / Push / PR 权限 -> $publish-change
```

- `$define-requirement` 对工作分级并产出最新完整契约，不为每个任务生成 PRD。
- `$bootstrap-repository` 在保留稳定规则的同时，把模板上下文替换为 Architecture 中
  的真实项目事实。
- `$deliver-change` 负责已批准实质工作的有界切片、Task 检查点、集成证据和最终审查。
- `$implement-change` 执行一个有界编码切片，在范围或安全升级时停止。
- `$sync-project-guide` 独立判断 Guide、Architecture 和 README；只读模式绝不编辑。
- `$publish-change` 只执行明确授权的准确外部 Git 动作。完成实现不会获得发布权限。

## 6. Task 与交接协议

已批准的 L1/L2 工作必须使用 `TASK.md`；没有活动任务的模板或仓库保持 `IDLE`。
控制字段为 `TASK_ID`、`STATUS`、`CONTRACT_REF`、`CONTRACT_REVISION`、
`APPROVED_REVISION`、`APPROVAL`、`ARCHITECTURE_REF` 和 `EXTERNAL_REF`。

- `ACTIVE` 和 `COMPLETE` 必须已确认批准且 revision 相等。
- `BLOCKED` 会停止实现，并写明阻塞原因和下一路由。
- 实质需求变化只在新的完整契约获批准后递增 revision；不得静默修改旧契约。
- 检查点只包含当前切片、映射到验收编号的证据、未验证行为、阻塞原因和一个下一动作，
  不复制完整契约或原始日志。
- 一个分支或工作树只能有一个活动 Task。并发工作必须提供准确引用，不能依赖全仓库发现。
- 完成时把最终证据保存在交付报告、PR 或选定跟踪器中，再在关闭任务前将 Task 和翻译
  恢复为 `IDLE`。

工作流交接或完成时报告：

```text
STATUS
OBJECTIVE
SCOPE
APPROVAL
CONTRACT_REF
CONTRACT_REVISION
ARCHITECTURE_REF
EVIDENCE
UNVERIFIED
REMAINING_RISK
NEXT_ROUTE
```

从未进入仓库 Skill 的 L0 工作不需要此格式。

## 7. 将长期事实放入正确文件

先问：“下一个 Agent 在安全修改相关区域前是否必须知道这个事实？”然后使用最窄的归属：

- 稳定权限、安全、路由和停止条件 -> `AGENTS.md`；
- 当前布局、所有权、流程、命令、配置、数据、协议、安全、生成代码、许可证或运行时事实
  -> `ARCHITECTURE.md`；
- 当前目标、范围、批准、验收、切片、阻塞和证据 -> `TASK.md`；
- 面向用户的安装、使用和采用方式 -> README；
- 长期证据和历史 -> Issue、PR、报告或选定跟踪器。

普通文件变化、实现细节、临时进度和未来计划不更新 AGENTS 或 Architecture。只有子树确实
拥有不同技术、命令、所有权、架构或风险时，才增加局部指南。

`$sync-project-guide` 分别报告三个独立决定：
`GUIDE_UPDATED` / `GUIDE_UPDATE_REQUIRED` / `GUIDE_NO_UPDATE`，
`ARCHITECTURE_UPDATED` / `ARCHITECTURE_UPDATE_REQUIRED` /
`ARCHITECTURE_NO_UPDATE`，以及
`README_UPDATED` / `README_UPDATE_REQUIRED` / `README_NO_UPDATE`。

## 8. 证据与发布边界

- 修改前定义可观察成功条件。先运行聚焦检查，再运行适合风险的完整门禁。
- 在上下文中审查每一行和完整 Diff，包括行为、测试、文档、安全、兼容性、生成产物和范围漂移。
- 只读检查和本地验证不授予外部写入或破坏性操作权限。
- Commit、Push、PR、Merge、Release、Tag、Force Push、删除分支和修改 Issue 等动作，
  按适用情况分别需要明确授权。
- 不得把 Mock、静态分析或合理推测升级为 Provider、数据库、设备、集成或端到端结果。

## 9. 验证本规范

```text
python3 scripts/test_validate_rules.py
python3 scripts/validate-rules.py --template
python3 scripts/validate-rules.py
```

Windows 中，如果 `python` 指向 Python 3，可以替代 `python3`。验证器只使用标准库和 Git，
检查双语规则表面与本地链接，不发起网络请求。Windows `core.autocrlf` 造成
`LICENSE` 与 `CLAUDE.md` 已知精确换行误报时，以 LF 工作区或 CI 为准。

本模板不承诺 Prompt 规则能够强迫客户端在上下文压缩后重新读取文件。它提供持久来源、
revision 检查、检查点和停止条件；若要在 Agent 决策循环之外强制执行，仍需要平台 Hook 或 Harness。
