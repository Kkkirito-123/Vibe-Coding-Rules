"""Validated ruleset manifest loading."""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any


EXPECTED_MANAGED_FILES = ("AGENTS.md", "CLAUDE.md", "CLAUDE.zh-CN.md")
EXPECTED_SEED_FILES = ("PROJECT.md",)


class ManifestError(ValueError):
    """Raised when the local ruleset manifest is unsafe or malformed."""


@dataclass(frozen=True)
class Ruleset:
    schema_version: int
    ruleset_version: str
    managed_files: tuple[str, ...]
    seed_files: tuple[str, ...]

    @property
    def all_files(self) -> tuple[str, ...]:
        return self.managed_files + self.seed_files


def load_ruleset(source_root: Path) -> Ruleset:
    manifest_path = source_root / "ruleset.json"
    if manifest_path.is_symlink() or not manifest_path.is_file():
        raise ManifestError("ruleset.json must be a regular file")
    try:
        raw: Any = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise ManifestError("ruleset.json could not be read") from exc
    if not isinstance(raw, dict):
        raise ManifestError("ruleset.json must contain an object")
    if set(raw) != {
        "schema_version",
        "ruleset_version",
        "managed_files",
        "seed_files",
    }:
        raise ManifestError("ruleset.json fields do not match schema version 1")
    if raw["schema_version"] != 1:
        raise ManifestError("unsupported ruleset schema version")
    version = raw["ruleset_version"]
    if not isinstance(version, str) or not version.strip():
        raise ManifestError("ruleset version must be a non-empty string")
    managed = _validated_file_list(raw["managed_files"], "managed_files")
    seeds = _validated_file_list(raw["seed_files"], "seed_files")
    if managed != EXPECTED_MANAGED_FILES:
        raise ManifestError(
            "managed file allowlist does not match the rulekit contract"
        )
    if seeds != EXPECTED_SEED_FILES:
        raise ManifestError("seed file allowlist does not match the rulekit contract")
    for relative in managed + seeds:
        source = source_root / relative
        if source.is_symlink() or not source.is_file():
            raise ManifestError(f"ruleset source must be a regular file: {relative}")
    return Ruleset(
        schema_version=1,
        ruleset_version=version,
        managed_files=managed,
        seed_files=seeds,
    )


def _validated_file_list(value: Any, field_name: str) -> tuple[str, ...]:
    if not isinstance(value, list) or not value:
        raise ManifestError(f"{field_name} must be a non-empty array")
    result: list[str] = []
    for item in value:
        if not isinstance(item, str) or not item:
            raise ManifestError(f"{field_name} entries must be non-empty strings")
        path = Path(item)
        if path.is_absolute() or len(path.parts) != 1 or path.name in {".", ".."}:
            raise ManifestError(f"unsafe ruleset path: {item}")
        if item in result:
            raise ManifestError(f"duplicate ruleset path: {item}")
        result.append(item)
    return tuple(result)
