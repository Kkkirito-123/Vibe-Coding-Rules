# 可复用 AI 编码仓库规则

> 本文件是面向人的中文翻译，不是 AI 的操作权威。若与 `CLAUDE.md` 冲突，以英文文件为准。

## 1. 权威与适用范围

`CLAUDE.md` 是本仓库通用 AI 协作规则的唯一事实源；`AGENTS.md` 只是薄入口。
`PROJECT.md` 存在时负责项目专属事实，但其优先级低于通用契约。`.zh-CN.md` 结尾的
文件仅面向人，不作为 AI 操作输入。

仓库根目录是正式事实源。经批准的英文权威文件定义预期约束和边界；源码与可执行测试是
当前行为的证据，但不能据此覆盖规则。如果权威文件与可执行行为冲突，必须报告差异并停止
作出有争议的假设。生成物、旧注释、本地运行状态与历史笔记都不是权威。如果存在
`ROADMAP.md`，它只在自身声明的交付阶段和迁移范围内具有权威。

这些规则与技术栈无关。目录和角色名称可以调整，但所有权、依赖、安全、证据与验证边界
必须保留。不得为了套模板而创建没有实际职责的空层。

## 2. 默认协作规则

- 默认用中文回复，除非用户要求其他语言。
- 写代码前先阅读现有实现、测试、配置和权威文件，不能只根据文件名或想象设计。
- 每次改动只服务一个明确目标，不静默扩大产品范围或增加相邻能力。
- 新功能、重构、项目初始化、删除、依赖变更、批量修改、全局配置变更或 schema 迁移前，
  必须提交中文计划并等待用户确认。
- 不扩大范围的只读检查、聚焦测试、解释和明显小 bug 修复可以直接进行。
- 保护用户工作；不得覆盖、回滚、删除、暂存、提交或发布无关改动。
- 优先可逆操作。外部写入、消息、发布、创建仓库等实质性副作用需要明确授权。
- 每项实现改动都需要与风险相称的验证；无法验证的路径必须明确说明。
- 英文权威文件与其 `.zh-CN.md` 翻译必须在同一次文档修改中同步。

计划必须包含：

```text
本次目标
用户 / 干系人
MVP 范围
不做什么
预计文件结构或改动范围
验收标准
风险与取舍
```

复盘必须包含：

```text
改了什么
改了哪些文件
如何验证
发现的问题
剩余风险
可沉淀的新规则
```

## 3. 可复用架构契约

### 3.1 结构不变量

- 项目中实际存在的每种状态、生命周期、决策和验收都只有一个权威所有者。集成可以增加
  view、adapter 或 policy，但不能增加平行事实源或完成判定权威。对于 AI/Agent 项目，
  该规则明确覆盖任务状态、runtime、规划、记忆、agent loop 和验收。
- 每个模块只保留一个主要变更原因。按所有权、依赖、协议或测试边界拆分，而不是采用任意
  行数阈值。
- 依赖从入口和基础设施指向稳定契约。领域无关的 contract 和 policy 不导入 UI、
  provider SDK 或具体存储实现；composition root 负责装配具体实现。
- 在模型驱动或 AI/Agent 系统中，模型输出只是建议，不是事实。进度和完成必须由可观察
  状态及明确验收证据决定。
- 外部变化留在边缘。provider payload、模型语法、设备协议、存储引擎和第三方 runtime
  位于 adapter 后面。
- 权限、失败、证据、恢复、可观测性和用量边界必须在实现前设计，不能事后补成附带日志。

### 3.2 职责所有权

| 关注点 | 默认所有者 | 不得拥有 |
| --- | --- | --- |
| 用户、API、UI、CLI 或渠道交互 | interface、`gateway/` 或 `app/` | 领域事实、provider 语法 |
| 用例协调与装配 | application service 或 composition root | provider 专用解析 |
| 业务规则、contract 与 policy | domain 或能力 core | UI 和具体 SDK client |
| runtime 生命周期或工作流编排 | application/runtime 所有者 | 展示状态 |
| 外部服务、模型、设备或格式 | 所属能力的 `adapters/` | 全局决策权威 |
| 有界外部动作 | 能力 port 及权限/副作用 policy | 全局生命周期控制 |
| 持久状态与 schema | persistence 或 `storage/` | 领域规划或展示逻辑 |
| 只读 inventory 和状态 | facade、query model 或 projection | 写入和隐式执行 |
| trace、评测、health、support evidence | `observability/` 或 `evals/` | 覆盖生产验收 |
| vendored 上游源码 | 固定的 `third_party/` 根或隔离进程 | 仓库规则和领域事实 |

### 3.3 依赖方向

```text
interface / UI / API / CLI
        -> application service / use case
        -> domain 或 capability-core contract 与 policy
        -> 外部能力 port

adapter / infrastructure -> 实现 port
composition root -> 装配具体实现
facade / query model -> 读取权威状态
vendored 第三方代码 -> 隔离在 adapter 或进程边界之后
```

该模式适用于面向对象、函数式、服务、前端、后端、移动端、桌面端、数据和 Agent 项目。
名称可以变化，依赖方向不能改变。

### 3.4 可复用能力切片

```text
<source-root>/
  <capability>/
    public-entry                   对应语言的公开导出或 package surface
    contracts                      需要时定义 feature-facing value/protocol
    service 或 use-case            薄 application 协调
    policy                         需要时定义纯、可配置决策
    adapters/
      registry                     显式选择受支持实现
      <provider>/                  provider payload/parser/client 模块
  runtime/                         只有存在真实生命周期所有者时才创建
  persistence/                     port 后面的存储实现
  observability/                   trace、health、评测、support evidence
<test-root>/                       按所属边界命名的测试
third_party/                       只存放固定的 vendored 上游源码
```

只创建真实边界需要的文件和目录。feature-local adapter 留在所属 feature 旁；只有存在
真实共享所有者时才提升到共享层。不得把 `common/`、`shared/` 或 `utils/` 变成杂物间。

如果 provider 的提示词构造、payload 转换、媒体处理、坐标换算、响应解析和 transport
client 有不同的变更原因，应拆成独立模块。通用 relay、window、controller 和 runtime
不得吸收 provider 专属行为。

### 3.5 实现规则

- 当能力确实跨越边界时，先定义最小稳定 contract 和纯 policy，再实现边缘 adapter，
  然后在唯一 composition root 装配，最后暴露入口。
- 当实现可选择或带 provider 差异时，通过显式 registry 或类型化 profile 选择。未知 ID
  必须拒绝；不得在通用 controller 中散布 provider `if/elif` 或 `switch` 分支。
- 配置必须有类型并在入口校验。secret 只进入批准的环境变量或进程内存边界，不得进入
  argv、源码、manifest、日志、trace、截图、fixture 或结果文件。
- 当安全性或正确性依赖 action、权限、response、identity、时效性或 evidence 时，校验
  失败必须 fail closed。安全等待、拒绝或显式 unknown 状态优于虚构成功或猜测动作。
- 必须在中断后继续的工作才需要持久化 checkpoint；需要审计或回放语义时保存
  append-only event。恢复必须来自持久状态，不能依赖进程内隐藏记忆。
- 对外可见副作用必须声明权限和幂等语义。适用时使用 read-before-write；只有重试或恢复
  可能重复动作时，才要求 outbox 或明确的“结果不确定”状态。
- vendored 第三方源码保持原样并固定版本，通过文档化接口、进程/网络边界或完整性绑定的
  runtime copy 集成。包管理器依赖应使用经审查的版本约束，并在生态支持时提交 lockfile。
- 在不记录 secret 的前提下，记录项目真实 runtime 所需要的 identity、failure、evidence
  和资源用量。对比实验冻结所有非实验变量。
- 通过所属 package surface 显式导出公共接口。私有 helper 保持私有，不得意外成为跨层 API。

### 3.6 必须通过的架构门

功能开发或重构前必须回答：

```text
能力名称及唯一所有者
适用的权威状态、生命周期、记忆和验收所有者；不适用时写 N/A 及原因
现有扩展接缝及依赖方向
外部依赖、secret、权限和副作用
计划文件及公开 API
成功、拒绝、失败、恢复和证据测试
明确不做什么及延后能力
```

如果发现第二事实源、反向依赖或新的跨层权威，必须先修正设计再写代码。

### 3.7 通用反模式

- 一个文件同时包含 UI、编排、provider client、parser、持久化和评测
- 在业务逻辑中散布 provider SDK 直连调用
- AI/Agent 集成顺手增加平行 planner、memory store、task store 或 agent loop
- 把模型文本、进程退出或界面计数当成完成证据
- 对格式错误、不安全、过期或 identity 不匹配的输入静默降级
- 把魔法阈值包装成行业标准，而不是标记为可配置、可观察、待校准的工程默认值
- adapter 足以表达变化时仍修改固定上游源码
- 没有 owner、consumer 或可执行测试就预先创建目录或抽象

## 4. Vibe Coding 执行协议

### 编码前

1. 重述目标与明确不做什么。
2. 找到当前所有者、事实源、生命周期和扩展接缝。
3. 阅读所属代码、公开契约、聚焦测试和相关文档。
4. 识别外部依赖、secret、权限、副作用和数据保留要求。
5. 提交规定的计划与验收标准；需要确认时等待用户。

### 编码中

1. 完成从 contract 到验证的最小垂直切片。
2. 保持编排层薄，把 provider 专属逻辑放在边缘。
3. 除非已有批准的迁移方案，否则保持向后兼容。
4. 同时实现成功、拒绝、失败和恢复行为。
5. 遇到新权威、范围扩大、破坏性动作或必须由用户选择的事项时停止并确认。

### 编码后

1. 运行聚焦测试和架构边界测试。
2. 存在仓库完整质量门时必须运行。
3. 检查最终 diff 中的 secret、生成物、无关改动和意外公共 API。
4. 只有行为或边界改变时才更新权威文档。
5. 报告结果、验证证据、发现的问题、剩余风险和可复用的新规则。

## 5. 测试与交付契约

- 测试按所属边界组织，不按碰巧修改的内部文件组织。
- contract 和 policy 测试在无外部系统时验证确定性行为。
- adapter 测试覆盖 payload 转换、错误输入、provider error 和安全降级。
- 生命周期测试按范围覆盖重启、重试、取消、超时、重复投递、部分失败和恢复。
- 架构测试强制依赖方向并阻止禁止的 import。
- 对比评测记录 evaluator identity 并冻结非实验变量。
- 聚焦测试通过不能替代完整质量门。
- 只检查、mock 或模拟过的路径不得宣称为真实测试。

## 6. 项目专属权威

`PROJECT.md` 负责项目名、用途、干系人、技术栈、入口、源码/测试根、适用的状态所有者、
质量命令、敏感路径和交付约束。第一次实质实现前必须标记为 `CONFIGURED`，且所有适用的
必填项都不能仍为 `UNSET`；确实不适用的关注点写为 `N/A + 原因`。随附工具只创建安全的
未配置种子，随后由 agent 根据检查证据和用户确认的选择完成配置。

对于已有仓库，应从代码和测试推导项目事实；只有未知选择会实质改变结果时才询问用户。
项目专属规则可以具体化通用契约，但不能静默削弱它。每项批准的例外都要记录 owner、原因、
风险、验证方式以及删除或复查条件。
