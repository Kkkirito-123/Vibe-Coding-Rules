# 当前架构

本文件是仓库当前已验证事实的地图，帮助 Agent 安全定位所有权。它不是
待办列表、任务契约、检查点日志或变更日志。

## 项目定位与流程

本仓库是一套封装为 GitHub Template 的跨 Agent 个人工程标准，不包含应用
运行时、固定框架或预设的应用架构。

```text
模板快照
  -> 需求分级与批准
  -> 验证仓库并完成初始化
  -> 项目 Architecture 与稳定 AGENTS 规则
  -> 有界交付 -> 验证 -> 指南同步
  -> 可选的明确授权发布
```

`AGENTS.md` 负责稳定权限、安全边界、读取顺序、Skill 路由和停止条件。
`TASK.md` 负责当前已批准的 L1/L2 契约和恢复检查点。本文件负责当前仓库
地图。英文文件是执行权威，相邻中文文件面向人类阅读。

## 仓库地图

```text
AGENTS.md             稳定的英文跨 Agent 权威规则
AGENTS.zh-CN.md       AGENTS.md 的中文阅读版
ARCHITECTURE.md       已验证的当前架构和仓库地图
ARCHITECTURE.zh-CN.md 架构地图的中文阅读版
TASK.md               当前任务契约和恢复检查点
TASK.zh-CN.md         当前任务状态的中文阅读版
CLAUDE.md             对 AGENTS.md 的轻量 Claude Code 导入
README.md             英文采用指南和设计说明
README.zh-CN.md       中文采用指南
LICENSE               本仓库原创内容的 MIT 条款
ATTRIBUTIONS.md       外部来源、许可证和收录范围清单
.agents/skills/       六个英文权威工作流 Skill 及其翻译
.github/workflows/    只读 GitHub Actions 验证
scripts/              标准库验证器和回归测试
.gitignore            最小本地文件保护
```

## 工作流归属

六个 Skill 是工作流路由，不是必须依次执行的六步流水线：

- `$define-requirement` 对任务分级并为 L1/L2 获取批准。
- `$bootstrap-repository` 用真实项目事实替换模板事实。
- `$deliver-change` 协调已批准的实质变更和检查点。
- `$implement-change` 执行一个有界编码切片。
- `$sync-project-guide` 独立同步长期事实和面向用户的文档。
- `$publish-change` 只执行明确授权的外部 Git 动作。

会话开始时，客户端依据 Skill 元数据进行路由，只加载被选中 Skill 的正文。
之后 L1/L2 工作读取准确的 `CONTRACT_REF` Task 及其
`ARCHITECTURE_REF`，再开始修改。任何客户端都不得通过扫描仓库猜测任务文件。

## 质量与分发边界

- 模板不强制框架、固定文档树、统一 TDD、必须 Pull Request 或自动生成 PRD。
- 源码和可执行测试是当前行为证据；配置、脚本和文档提供辅助事实；未经验证
  的说法不能成为架构事实。
- 根 MIT 许可证适用于本仓库原创内容。外部来源及其独立适用条款继续记录在
  `ATTRIBUTIONS.md` 中。
- 仓库验证需要 Python 3 和 Git，不需要第三方 Python 包。CI 在只读仓库权限下
  运行验证器回归测试、模板验证和便携验证。

## 验证命令

```text
python3 scripts/test_validate_rules.py
python3 scripts/validate-rules.py --template
python3 scripts/validate-rules.py
```

Windows 中，如果 `python` 指向 Python 3，可以替代 `python3`。启用自动 CRLF
转换的 Windows 工作区可能会让 `LICENSE` 和 `CLAUDE.md` 出现已知的精确换行误报；
完整验证以 LF 工作区和 CI 结果为准。
