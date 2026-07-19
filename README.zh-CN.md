# Vibe Coding Rules

[English](README.md) | **简体中文**

这是一套面向证据驱动 AI 编码、产物与目标项目技术栈无关的规则。可选的本地 Rulekit
需要 Python 3.9 或更高版本；通过 GitHub Template 创建仓库，不代表目标项目必须使用
Python。

模板提炼并保留以下工程精髓：每种关注点只有一个权威、依赖向内、入口层保持轻薄、外部
变化位于 adapter 边缘、副作用显式管理、验收依赖证据、交付结果可以验证。

## 权威链

```text
AGENTS.md  -> 必须读取的薄入口
CLAUDE.md  -> 英文通用权威
PROJECT.md -> 项目专属权威，优先级低于 CLAUDE.md
*.zh-CN.md -> 仅面向人的翻译
```

产品专属事实写入 `PROJECT.md`。只有经过有意审查的 ruleset 升级才能修改通用
`CLAUDE.md` 基线。

## 从模板创建 GitHub 仓库

```bash
gh repo create my-project \
  --private \
  --template Kkkirito-123/vibe-coding-rules \
  --clone
```

开始实质开发前，先填写 `PROJECT.md`。

## 自动创建本地规则目录

在本模板仓库的 clone 中执行：

```bash
python3 tools/rules_init.py new /path/to/new-project --dry-run
python3 tools/rules_init.py new /path/to/new-project
```

`new` 只接受不存在的目标，并创建三个受管理规则文件及一个待配置、归项目所有的
`PROJECT.md`。

## 给已有仓库安装规则

```bash
python3 tools/rules_init.py install /path/to/existing-project --dry-run
python3 tools/rules_init.py install /path/to/existing-project
```

默认会在写入前完成全部冲突检查，每个文件使用原子替换；后续写入失败时会尝试回滚：

- 缺失的受管理文件会被创建；
- 内容完全相同的文件会跳过；
- 任一受管理文件内容不同时，写入前整体停止；
- 已存在的 `PROJECT.md` 始终归项目所有，不会覆盖；
- 受管理路径是软链接、目录或特殊文件时拒绝操作。

只有显式要求并自动备份后才允许替换：

```bash
python3 tools/rules_init.py install /path/to/project --replace-existing
```

备份保存在目标仓库的 `.vibe-rules-backup/`。已有仓库应忽略该路径，并在成功迁移后审查
或删除备份，避免误提交。Rulekit 不自动合并 Markdown，因为权威文件的合并不能安全地
隐式完成。

## 验证受管理规则

```bash
python3 tools/rules_init.py verify /path/to/project
python3 tools/rules_init.py verify /path/to/project --json
```

退出码：

| 代码 | 含义 |
| --- | --- |
| `0` | 成功、完全一致或 dry-run 可安全执行 |
| `1` | 文件系统、manifest 或内部错误 |
| `2` | CLI 参数错误 |
| `3` | 文件冲突或不安全目标 |
| `4` | verify 发现受管理文件缺失或变化 |

## 验证模板自身

```bash
python3 tools/check_rules.py
python3 -m unittest discover -s tests -p "test_*.py"
```

GitHub workflow 会在 Python 3.9 和最新版 Python 上执行相同检查。自动化工具没有第三方
Python 依赖，也不会调用 shell、网络、Git 或 provider API。

Rulekit 只自动化规则继承，不负责初始化 Git、选择技术栈或生成产品源码和 feature 模块。

## 模板的重要限制

GitHub Template 在创建仓库时复制一个快照；模板后续更新不会自动进入已经创建的仓库。
可以用 `rules_init.py verify` 检测基础规则漂移，再进行人工审查后的显式更新。持续上游同步
不属于第一版范围。
