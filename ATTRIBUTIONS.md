# Attributions and Source Register / 来源与归属清单

This repository's original implementation and prose are licensed under the
[MIT License](LICENSE). This register records external material consulted for
interoperability and design evidence. It does not relicense any third-party
work or imply endorsement by its owner.

本仓库的原创实现与文字采用 [MIT License](LICENSE)。本清单记录为兼容性和设计依据而查阅的
外部来源；它不会重新许可任何第三方作品，也不表示上游作者对本项目的认可。

Apart from standard license notices reproduced for their intended purpose, no
third-party source code, image, or substantial expressive passage is vendored
in this repository. Unless an entry says otherwise, the relationship is
reference-only: general methods or published interface facts were independently
implemented. Source names and trademarks remain the property of their
respective owners.

除为预定用途收录的标准许可证声明外，本仓库未内嵌第三方源代码、图片或实质性表达段落。
除非条目另有说明，所有来源均仅作参考：本项目独立实现通用方法或公开接口事实。来源名称和
商标归各自权利人所有。

## Documentation and interoperability references / 文档与兼容性参考

### OpenAI Codex documentation

- Sources: [AGENTS.md guidance](https://developers.openai.com/codex/guides/agents-md)
  and [Codex Skills](https://developers.openai.com/codex/skills).
- Use: Agent-instruction discovery, Skill routing, and progressive disclosure.
- Status: public product documentation; no open-source license for the website
  content is relied upon. No documentation text or code is included.

### OpenAI Skill Creator

- Source: [Skill Creator and `openai.yaml` reference](https://github.com/openai/skills/tree/49f948faa9258a0c61caceaf225e179651397431/skills/.system/skill-creator).
- Use: Skill directory structure, metadata field names, and validation
  expectations.
- License: [Apache-2.0](https://github.com/openai/skills/blob/49f948faa9258a0c61caceaf225e179651397431/skills/.system/skill-creator/LICENSE.txt).
- Status: interoperable formats and independently authored repository files;
  no upstream script, asset, or instructional body is included.

### Anthropic Claude Code documentation

- Source: [Claude Code project memory](https://code.claude.com/docs/en/memory).
- Use: the thin `CLAUDE.md` import adapter.
- Status: public product documentation; no open-source license for the website
  content is relied upon. No documentation text or code is included.

### Agent Skills specification

- Source: [Agent Skills specification](https://agentskills.io/specification),
  repository revision
  [`38a2ff82958a`](https://github.com/agentskills/agentskills/tree/38a2ff82958afee88dadf4831509e6f7e9d8ef4e).
- Use: portable Skill frontmatter and directory conventions.
- License: [Apache-2.0](https://github.com/agentskills/agentskills/blob/38a2ff82958afee88dadf4831509e6f7e9d8ef4e/LICENSE).
- Status: specification-compatible independent implementation; no upstream
  source file is included.

## Automation dependencies / 自动化依赖

### actions/checkout

- Source: [actions/checkout at `3d3c42e5aac5`](https://github.com/actions/checkout/tree/3d3c42e5aac5ba805825da76410c181273ba90b1),
  released as `v7.0.1` when adopted.
- Use: check out this repository in GitHub Actions validation jobs.
- License: [MIT](https://github.com/actions/checkout/blob/3d3c42e5aac5ba805825da76410c181273ba90b1/LICENSE),
  copyright GitHub, Inc. and contributors.
- Status: remotely executed Action pinned to an immutable commit; no upstream
  source file is included in this repository.

### actions/setup-python

- Source: [actions/setup-python at `5fda3b95a4ea`](https://github.com/actions/setup-python/tree/5fda3b95a4ea91299a34e894583c3862153e4b97),
  released as `v7.0.0` when adopted.
- Use: provide the pinned Python runtime for GitHub Actions validation jobs.
- License: [MIT](https://github.com/actions/setup-python/blob/5fda3b95a4ea91299a34e894583c3862153e4b97/LICENSE),
  copyright GitHub, Inc. and contributors.
- Status: remotely executed Action pinned to an immutable commit; no upstream
  source file is included in this repository.

## Engineering-practice references / 工程实践参考

### Google Engineering Practices

- Source: [Small CL guidance](https://google.github.io/eng-practices/review/developer/small-cls.html),
  repository revision
  [`3bb3ec25b3b0`](https://github.com/google/eng-practices/tree/3bb3ec25b3b0199f4940b1aa75f0ac5c5753301c).
- Use: focused changes and reviewability.
- License: [CC-BY-3.0](https://github.com/google/eng-practices/blob/3bb3ec25b3b0199f4940b1aa75f0ac5c5753301c/LICENSE).
- Status: concepts only; no guide text is included.

### Microsoft Engineering Fundamentals Playbook

- Source: [Pull-request guidance](https://microsoft.github.io/code-with-engineering-playbook/code-reviews/pull-requests/),
  repository revision
  [`016770e43d8a`](https://github.com/microsoft/code-with-engineering-playbook/tree/016770e43d8a75be87b98c000c049f07c4a6e6f8).
- Use: risk-based review and evidence practices.
- License: documentation is
  [CC-BY-4.0](https://github.com/microsoft/code-with-engineering-playbook/blob/016770e43d8a75be87b98c000c049f07c4a6e6f8/LICENSE);
  repository code has a separate
  [MIT notice](https://github.com/microsoft/code-with-engineering-playbook/blob/016770e43d8a75be87b98c000c049f07c4a6e6f8/LICENSE-CODE).
- Status: documentation concepts only; no project code or guide text is
  included.

## Agent-workflow references / Agent 工作流参考

### AI Agents in Depth and Hermes experiment

- Source: [AI Agents in Depth at `060c42d5373a6b281771acbe3d11d48e76ff6978`](https://github.com/bojieli/ai-agent-book/tree/060c42d5373a6b281771acbe3d11d48e76ff6978), especially the
  [Hermes self-evolution task](https://github.com/bojieli/ai-agent-book/blob/060c42d5373a6b281771acbe3d11d48e76ff6978/chapter8/hermes-self-evolution/task.md).
- Use: task contracts, exact verification requirements, evidence reporting, and
  explicit completion or blocker conditions.
- License: [Apache-2.0](https://github.com/bojieli/ai-agent-book/blob/060c42d5373a6b281771acbe3d11d48e76ff6978/LICENSE).
- Status: design reference only; this repository independently rewrites the
  method and includes no Hermes task or report text.

### OpenGUI

- Source: [Core-Mate/OpenGUI](https://github.com/Core-Mate/OpenGUI/tree/7cf28b90866459e74300869766896f953761dd60).
- Use: concise repository-specific architecture and runtime-fact mapping.
- License: [Business Source License 1.1](https://github.com/Core-Mate/OpenGUI/blob/7cf28b90866459e74300869766896f953761dd60/LICENSE),
  with `Additional Use Grant: None`, Change Date `2030-04-29`, and Change
  License `Apache-2.0` for the audited revision.
- Status: design reference only; no OpenGUI code, text, asset, or production
  functionality is included.

### DeerFlow

- Source: [bytedance/deer-flow](https://github.com/bytedance/deer-flow/tree/1a1c5def0da35e8347009fe1fed8e0e2321b0ede).
- Use: root/module guidance layering and deterministic boundary checks.
- License: [MIT](https://github.com/bytedance/deer-flow/blob/1a1c5def0da35e8347009fe1fed8e0e2321b0ede/LICENSE),
  copyright ByteDance Ltd. and/or its affiliates and DeerFlow Authors.
- Status: design reference only; no source file is included.

### Tencent Technology Engineering article

- Source: [“AI代码生成率94%：我们用一个 Skill 跑通需求开发全流程”](https://mp.weixin.qq.com/s/mGGIbFyF4U1PrBJVdfgcvg).
- Use: staged narrowing, checkpoints, failure classification, evidence chains,
  and selective cross-session state.
- License: no public reuse license was identified for the article.
- Status: reference-only summary; no article text, screenshot, image, or code is
  included.

### obra/superpowers

- Source: [obra/superpowers](https://github.com/obra/superpowers/tree/d884ae04edebef577e82ff7c4e143debd0bbec99).
- Use: reusable workflow and checkpoint patterns.
- License: [MIT](https://github.com/obra/superpowers/blob/d884ae04edebef577e82ff7c4e143debd0bbec99/LICENSE),
  copyright Jesse Vincent.
- Status: concepts only; no source file is included.

### addyosmani/agent-skills

- Source: [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/2fbfa004a0192529bc997d103fc12f19a3804aab).
- Use: reusable Skill composition and coding-workflow patterns.
- License: [MIT](https://github.com/addyosmani/agent-skills/blob/2fbfa004a0192529bc997d103fc12f19a3804aab/LICENSE),
  copyright Addy Osmani.
- Status: concepts only; no source file is included.

### multica-ai/andrej-karpathy-skills

- Source: [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills/tree/2c606141936f1eeef17fa3043a72095b4765b9c2).
- Use: simplicity, surgical-change, and goal-driven coding discipline.
- License status: the audited
  [README declares MIT](https://github.com/multica-ai/andrej-karpathy-skills/blob/2c606141936f1eeef17fa3043a72095b4765b9c2/README.md#license),
  but that revision contains no standalone root license text. This is a
  community interpretation, not an official Andrej Karpathy repository.
- Status: concepts only; no quote, source file, or project rule is included.

## Maintenance rule / 维护规则

Before publishing a change that copies or modifies third-party code, prose,
images, prompts, schemas beyond interoperability facts, or other protected
material:

1. record the exact source revision and copied or modified files;
2. verify that the source license permits the intended use and distribution;
3. preserve every required copyright, license, attribution, change, and NOTICE
   statement in the correct scope;
4. confirm compatibility with this repository's MIT License; and
5. remove or independently rewrite the material when permission is absent or
   compatibility is unresolved.

发布复制或修改第三方代码、文字、图片、Prompt、超出兼容性事实的 Schema 或其他受保护材料
之前，必须记录精确来源和文件，核验许可范围，保留所需版权、许可证、归属、修改及 NOTICE
声明，确认与本仓库 MIT License 兼容；无法确认时必须移除或独立重写。
