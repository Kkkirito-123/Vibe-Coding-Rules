# 当前任务

本文件是当前 L1/L2 任务的控制面。模板快照故意保持 `IDLE`。它不是日志：
只保留最新已批准契约和最新恢复检查点。

```text
TASK_ID: template-idle
STATUS: IDLE
CONTRACT_REF: TASK.md
CONTRACT_REVISION: 0
APPROVED_REVISION: 0
APPROVAL: not-required
ARCHITECTURE_REF: ARCHITECTURE.md
EXTERNAL_REF: none
```

## 契约

L1 或 L2 任务获得批准后，用一份完整契约替换空闲值。保留以下标题，并为
验收标准编号：

- 目标
- 用户 / 干系人
- MVP
- 非目标
- 范围内
- 范围外
- 验收标准（`AC-1`、`AC-2`……）
- 假设
- 风险与取舍

批准只适用于 `CONTRACT_REVISION`。目标、行为、范围、验收、成本、安全或重大
风险发生实质变化时，批准立即失效。递增 revision，并在实现前重新获得明确批准。

状态转换必须明确：`IDLE` -> `ACTIVE` 需要完整契约、明确批准以及相等的正数 revision；
实质需求或安全边界变化时必须从 `ACTIVE` -> `BLOCKED`；`BLOCKED` -> `ACTIVE` 需要新的
完整契约重新获得批准；所有验收标准都有最终证据后才能从 `ACTIVE` -> `COMPLETE`；最终
证据保存到外部记录后，才能从 `COMPLETE` -> `IDLE`。

活动任务示例（不是当前控制块）：如果任务是增加 `GET /health`，可使用
`STATUS` = `ACTIVE`、`CONTRACT_REVISION` = `1`、`APPROVED_REVISION` = `1`、
`APPROVAL` = `confirmed`、`CONTRACT_REF` = `TASK.md` 和
`ARCHITECTURE_REF` = `ARCHITECTURE.md`。其检查点应写明一个有界切片、`AC-1` 的证据、
一个未验证行为和一个下一动作。

## 恢复检查点

只保留当前执行状态：

- 当前切片
- 映射到验收编号的证据
- 未验证行为
- 阻塞原因，或 `none`
- 一个下一动作

上下文压缩或恢复会话后，重新读取 `AGENTS.md`、准确的 `CONTRACT_REF`、准确的
`ARCHITECTURE_REF`、本检查点和 Git 状态。如果来源缺失，或 revision 与范围不一致，
必须停止。完成时先把最终证据记录到外部交付记录，再在关闭任务前将本文件及英文文件
恢复为空闲控制块。

`TASK.md` 是面向 Agent 的英文执行权威。本文件是面向人类的中文翻译；控制块、
当前契约和检查点的含义必须与英文文件同步。
