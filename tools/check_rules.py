#!/usr/bin/env python3
"""Validate authority links and reject project-specific leakage in the template."""

from __future__ import annotations

import json
from pathlib import Path

from rulekit.manifest import load_ruleset


ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    failures: list[str] = []
    ruleset = load_ruleset(ROOT)
    agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    authority = (ROOT / "CLAUDE.md").read_text(encoding="utf-8")
    translation = (ROOT / "CLAUDE.zh-CN.md").read_text(encoding="utf-8")
    project = (ROOT / "PROJECT.md").read_text(encoding="utf-8")
    if "`CLAUDE.md`" not in agents or "`PROJECT.md`" not in agents:
        failures.append("AGENTS.md does not declare the authority chain")
    if "`UNCONFIGURED`" not in agents:
        failures.append("AGENTS.md does not gate unconfigured project bootstrap")
    required_headings = (
        "## 2. Default Collaboration Rules",
        "## 3. Reusable Architecture Contract",
        "## 4. Vibe-Coding Execution Protocol",
        "## 5. Testing and Delivery Contract",
        "## 6. Project-Specific Authority",
    )
    for heading in required_headings:
        if heading not in authority:
            failures.append(f"missing authority heading: {heading}")
    if "Status: `UNCONFIGURED`" not in project:
        failures.append("PROJECT.md seed must start unconfigured")
    if "marked `CONFIGURED`" not in authority:
        failures.append("CLAUDE.md does not require explicit project configuration")
    for forbidden in (
        "OpenZLAgent",
        "ZLAgent",
        "Guiness",
        "Xiaomi-GUI",
        "AndroidWorld",
    ):
        if forbidden.casefold() in (authority + translation).casefold():
            failures.append(
                f"project-specific term leaked into generic authority: {forbidden}"
            )
    if "面向人的中文翻译" not in translation:
        failures.append("Chinese translation does not declare its non-authority role")
    print(
        json.dumps(
            {
                "ok": not failures,
                "ruleset_version": ruleset.ruleset_version,
                "failures": failures,
            },
            ensure_ascii=False,
            sort_keys=True,
        )
    )
    return 0 if not failures else 1


if __name__ == "__main__":
    raise SystemExit(main())
