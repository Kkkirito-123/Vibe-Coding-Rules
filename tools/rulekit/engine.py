"""Planning, installation, replacement backup, rollback, and verification."""

from __future__ import annotations

import os
from dataclasses import dataclass
from enum import Enum
from pathlib import Path

from .filesystem import (
    atomic_write,
    create_backup_root,
    digest_bytes,
    digest_file,
    regular_file_kind,
)
from .manifest import Ruleset


class RulekitError(RuntimeError):
    """Base error for safe rule installation."""


class TargetError(RulekitError):
    """Target directory is missing, unsafe, or invalid for the requested mode."""


class ConflictError(RulekitError):
    """Existing authority files differ and explicit replacement was not approved."""


class Action(str, Enum):
    CREATE = "CREATE"
    SKIP_IDENTICAL = "SKIP_IDENTICAL"
    SKIP_PROJECT_OWNED = "SKIP_PROJECT_OWNED"
    CONFLICT = "CONFLICT"
    UNSAFE_CONFLICT = "UNSAFE_CONFLICT"


@dataclass(frozen=True)
class PlanItem:
    relative_path: str
    managed: bool
    action: Action
    source_sha256: str
    target_sha256: str | None = None
    target_kind: str = "missing"


@dataclass(frozen=True)
class InstallPlan:
    source_root: Path
    target_root: Path
    create_target: bool
    ruleset_version: str
    items: tuple[PlanItem, ...]

    @property
    def has_conflicts(self) -> bool:
        return any(item.action is Action.CONFLICT for item in self.items)

    @property
    def has_unsafe_conflicts(self) -> bool:
        return any(item.action is Action.UNSAFE_CONFLICT for item in self.items)


@dataclass(frozen=True)
class ApplyResult:
    changed_files: tuple[str, ...]
    backup_root: Path | None = None


@dataclass(frozen=True)
class Verification:
    ok: bool
    items: tuple[PlanItem, ...]


def build_plan(
    source_root: Path,
    target_root: Path,
    ruleset: Ruleset,
    *,
    create_target: bool,
) -> InstallPlan:
    source = source_root.resolve(strict=True)
    expanded = target_root.expanduser()
    target = Path(os.path.abspath(expanded))
    _validate_target(target, create_target=create_target)

    items: list[PlanItem] = []
    for relative in ruleset.managed_files:
        items.append(_plan_file(source, target, relative, managed=True))
    for relative in ruleset.seed_files:
        items.append(_plan_file(source, target, relative, managed=False))
    return InstallPlan(
        source_root=source,
        target_root=target,
        create_target=create_target,
        ruleset_version=ruleset.ruleset_version,
        items=tuple(items),
    )


def apply_plan(plan: InstallPlan, *, replace_existing: bool = False) -> ApplyResult:
    _validate_plan_freshness(plan)
    if plan.has_unsafe_conflicts:
        raise ConflictError("unsafe target entries cannot be replaced")
    if plan.has_conflicts and not replace_existing:
        raise ConflictError("managed rule files differ; no files were changed")

    created_root = False
    if plan.create_target:
        plan.target_root.mkdir(parents=False, exist_ok=False)
        created_root = True

    writable = tuple(
        item
        for item in plan.items
        if item.action is Action.CREATE
        or (item.action is Action.CONFLICT and item.managed and replace_existing)
    )
    backup_root: Path | None = None
    originals: dict[str, tuple[bytes, int] | None] = {}
    changed: list[str] = []
    try:
        conflicts = tuple(item for item in writable if item.action is Action.CONFLICT)
        if conflicts:
            backup_root = create_backup_root(plan.target_root)
            for item in conflicts:
                destination = plan.target_root / item.relative_path
                data = destination.read_bytes()
                mode = destination.stat().st_mode & 0o777
                atomic_write(backup_root / item.relative_path, data, mode=mode)

        for item in writable:
            destination = plan.target_root / item.relative_path
            if item.target_kind == "regular":
                originals[item.relative_path] = (
                    destination.read_bytes(),
                    destination.stat().st_mode & 0o777,
                )
            else:
                originals[item.relative_path] = None
            source_data = (plan.source_root / item.relative_path).read_bytes()
            changed.append(item.relative_path)
            atomic_write(destination, source_data)
            if digest_file(destination) != digest_bytes(source_data):
                raise RulekitError(f"post-write digest mismatch: {item.relative_path}")
    except BaseException:
        _rollback(plan.target_root, changed, originals)
        if created_root:
            _remove_created_tree_if_empty(plan.target_root)
        raise
    return ApplyResult(changed_files=tuple(changed), backup_root=backup_root)


def verify_target(
    source_root: Path,
    target_root: Path,
    ruleset: Ruleset,
) -> Verification:
    plan = build_plan(
        source_root,
        target_root,
        ruleset,
        create_target=False,
    )
    managed = tuple(item for item in plan.items if item.managed)
    return Verification(
        ok=all(item.action is Action.SKIP_IDENTICAL for item in managed),
        items=managed,
    )


def _validate_target(target: Path, *, create_target: bool) -> None:
    if target == Path(target.anchor):
        raise TargetError("filesystem root cannot be a rulekit target")
    kind = regular_file_kind(target)
    if create_target:
        if kind != "missing":
            raise TargetError("new target must not already exist")
        parent_kind = regular_file_kind(target.parent)
        if parent_kind != "directory":
            raise TargetError("new target parent must be an existing directory")
        return
    if kind != "directory":
        raise TargetError("install/verify target must be an existing real directory")


def _validate_plan_freshness(plan: InstallPlan) -> None:
    root_kind = regular_file_kind(plan.target_root)
    expected_root_kind = "missing" if plan.create_target else "directory"
    if root_kind != expected_root_kind:
        raise TargetError("target root changed after planning")
    for item in plan.items:
        destination = plan.target_root / item.relative_path
        current_kind = regular_file_kind(destination)
        if current_kind != item.target_kind:
            raise ConflictError(f"target changed after planning: {item.relative_path}")
        if current_kind == "regular" and digest_file(destination) != item.target_sha256:
            raise ConflictError(
                f"target content changed after planning: {item.relative_path}"
            )


def _plan_file(
    source_root: Path,
    target_root: Path,
    relative: str,
    *,
    managed: bool,
) -> PlanItem:
    source = source_root / relative
    source_digest = digest_file(source)
    destination = target_root / relative
    kind = regular_file_kind(destination)
    if kind == "missing":
        action = Action.CREATE
        target_digest = None
    elif kind == "regular":
        target_digest = digest_file(destination)
        if not managed:
            action = Action.SKIP_PROJECT_OWNED
        elif target_digest == source_digest:
            action = Action.SKIP_IDENTICAL
        else:
            action = Action.CONFLICT
    else:
        action = Action.UNSAFE_CONFLICT
        target_digest = None
    return PlanItem(
        relative_path=relative,
        managed=managed,
        action=action,
        source_sha256=source_digest,
        target_sha256=target_digest,
        target_kind=kind,
    )


def _rollback(
    target_root: Path,
    changed: list[str],
    originals: dict[str, tuple[bytes, int] | None],
) -> None:
    errors: list[str] = []
    for relative in reversed(changed):
        destination = target_root / relative
        original = originals[relative]
        try:
            if original is None:
                destination.unlink(missing_ok=True)
            else:
                data, mode = original
                atomic_write(destination, data, mode=mode)
        except OSError as exc:
            errors.append(f"{relative}: {exc}")
    if errors:
        raise RulekitError("rollback failed: " + "; ".join(errors))


def _remove_created_tree_if_empty(target_root: Path) -> None:
    backup = target_root / ".vibe-rules-backup"
    if backup.exists():
        for root, directories, files in os.walk(backup, topdown=False):
            current = Path(root)
            for name in files:
                (current / name).unlink(missing_ok=True)
            for name in directories:
                (current / name).rmdir()
        backup.rmdir()
    try:
        target_root.rmdir()
    except OSError:
        pass
