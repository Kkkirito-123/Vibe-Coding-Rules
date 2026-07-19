"""Command-line interface for new, install, and verify operations."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Sequence

from .engine import (
    ConflictError,
    PlanItem,
    RulekitError,
    TargetError,
    apply_plan,
    build_plan,
    verify_target,
)
from .manifest import ManifestError, load_ruleset


EXIT_OK = 0
EXIT_ERROR = 1
EXIT_CONFLICT = 3
EXIT_DRIFT = 4
SOURCE_ROOT = Path(__file__).resolve().parents[2]


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="rules-init",
        description="Safely create, install, or verify reusable repository rules.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)
    for command in ("new", "install"):
        child = subparsers.add_parser(command)
        child.add_argument("target", type=Path)
        child.add_argument("--dry-run", action="store_true")
        child.add_argument("--json", action="store_true", dest="json_output")
        if command == "install":
            child.add_argument("--replace-existing", action="store_true")
    verify = subparsers.add_parser("verify")
    verify.add_argument("target", type=Path)
    verify.add_argument("--json", action="store_true", dest="json_output")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        ruleset = load_ruleset(SOURCE_ROOT)
        if args.command == "verify":
            verification = verify_target(SOURCE_ROOT, args.target, ruleset)
            _emit(
                verification.items,
                json_output=args.json_output,
                result="verified" if verification.ok else "drift",
                version=ruleset.ruleset_version,
            )
            return EXIT_OK if verification.ok else EXIT_DRIFT

        plan = build_plan(
            SOURCE_ROOT,
            args.target,
            ruleset,
            create_target=args.command == "new",
        )
        if args.dry_run:
            result = (
                "safe"
                if not (plan.has_conflicts or plan.has_unsafe_conflicts)
                else "blocked"
            )
            _emit(
                plan.items,
                json_output=args.json_output,
                result=result,
                version=ruleset.ruleset_version,
            )
            return EXIT_OK if result == "safe" else EXIT_CONFLICT
        applied = apply_plan(
            plan,
            replace_existing=getattr(args, "replace_existing", False),
        )
        _emit(
            plan.items,
            json_output=args.json_output,
            result="installed",
            version=ruleset.ruleset_version,
            changed=applied.changed_files,
            backup_root=applied.backup_root,
        )
        return EXIT_OK
    except (ConflictError, TargetError) as exc:
        _emit_error(str(exc), json_output=getattr(args, "json_output", False))
        return EXIT_CONFLICT
    except (ManifestError, RulekitError, OSError) as exc:
        _emit_error(str(exc), json_output=getattr(args, "json_output", False))
        return EXIT_ERROR


def _emit(
    items: Sequence[PlanItem],
    *,
    json_output: bool,
    result: str,
    version: str,
    changed: Sequence[str] = (),
    backup_root: Path | None = None,
) -> None:
    rows = [
        {
            "path": item.relative_path,
            "managed": item.managed,
            "action": item.action.value,
            "source_sha256": item.source_sha256,
            "target_sha256": item.target_sha256,
        }
        for item in items
    ]
    if json_output:
        print(
            json.dumps(
                {
                    "ok": result in {"safe", "installed", "verified"},
                    "result": result,
                    "ruleset_version": version,
                    "items": rows,
                    "changed_files": list(changed),
                    "backup_root": str(backup_root) if backup_root else None,
                },
                ensure_ascii=False,
                sort_keys=True,
            )
        )
        return
    for row in rows:
        print(f"{row['action']:<18} {row['path']}")
    if backup_root:
        print(f"BACKUP            {backup_root}")
    print(f"RESULT            {result}")


def _emit_error(message: str, *, json_output: bool) -> None:
    if json_output:
        print(
            json.dumps(
                {"ok": False, "error": message}, ensure_ascii=False, sort_keys=True
            )
        )
    else:
        print(f"ERROR             {message}")


__all__ = ["build_parser", "main"]
