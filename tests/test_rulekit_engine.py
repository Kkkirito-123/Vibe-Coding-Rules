from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / "tools"
sys.path.insert(0, str(TOOLS))

from rulekit.engine import (  # noqa: E402
    Action,
    ConflictError,
    TargetError,
    apply_plan,
    build_plan,
    verify_target,
)
from rulekit.filesystem import atomic_write as real_atomic_write  # noqa: E402
from rulekit.manifest import ManifestError, load_ruleset  # noqa: E402


class RulekitEngineTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.base = Path(self.temporary.name)
        self.ruleset = load_ruleset(ROOT)

    def test_new_plan_is_dry_and_apply_creates_rules_and_project_contract(self) -> None:
        target = self.base / "new-project"
        plan = build_plan(ROOT, target, self.ruleset, create_target=True)

        self.assertFalse(target.exists())
        self.assertTrue(all(item.action is Action.CREATE for item in plan.items))

        result = apply_plan(plan)

        self.assertEqual(set(result.changed_files), set(self.ruleset.all_files))
        self.assertTrue(verify_target(ROOT, target, self.ruleset).ok)
        self.assertEqual(
            (target / "PROJECT.md").read_bytes(),
            (ROOT / "PROJECT.md").read_bytes(),
        )

    def test_conflict_aborts_before_creating_any_missing_file(self) -> None:
        target = self.base / "existing"
        target.mkdir()
        (target / "CLAUDE.md").write_text("project rules\n", encoding="utf-8")
        plan = build_plan(ROOT, target, self.ruleset, create_target=False)

        with self.assertRaises(ConflictError):
            apply_plan(plan)

        self.assertFalse((target / "AGENTS.md").exists())
        self.assertFalse((target / "CLAUDE.zh-CN.md").exists())
        self.assertEqual(
            (target / "CLAUDE.md").read_text(encoding="utf-8"),
            "project rules\n",
        )

    def test_existing_project_contract_is_never_replaced(self) -> None:
        target = self.base / "existing"
        target.mkdir()
        local_project = "# Local Project\n"
        (target / "PROJECT.md").write_text(local_project, encoding="utf-8")
        plan = build_plan(ROOT, target, self.ruleset, create_target=False)

        project_item = next(
            item for item in plan.items if item.relative_path == "PROJECT.md"
        )
        self.assertIs(project_item.action, Action.SKIP_PROJECT_OWNED)

        apply_plan(plan)
        self.assertEqual(
            (target / "PROJECT.md").read_text(encoding="utf-8"), local_project
        )

    def test_explicit_replacement_creates_backup_then_matches_source(self) -> None:
        target = self.base / "existing"
        target.mkdir()
        original = b"local authority\n"
        (target / "CLAUDE.md").write_bytes(original)
        plan = build_plan(ROOT, target, self.ruleset, create_target=False)

        result = apply_plan(plan, replace_existing=True)

        self.assertIsNotNone(result.backup_root)
        assert result.backup_root is not None
        self.assertEqual((result.backup_root / "CLAUDE.md").read_bytes(), original)
        self.assertTrue(verify_target(ROOT, target, self.ruleset).ok)

    def test_symlink_at_managed_path_is_always_unsafe(self) -> None:
        target = self.base / "existing"
        target.mkdir()
        outside = self.base / "outside.md"
        outside.write_text("outside\n", encoding="utf-8")
        (target / "CLAUDE.md").symlink_to(outside)
        plan = build_plan(ROOT, target, self.ruleset, create_target=False)

        item = next(item for item in plan.items if item.relative_path == "CLAUDE.md")
        self.assertIs(item.action, Action.UNSAFE_CONFLICT)
        with self.assertRaises(ConflictError):
            apply_plan(plan, replace_existing=True)
        self.assertEqual(outside.read_text(encoding="utf-8"), "outside\n")

    def test_target_created_after_plan_blocks_write(self) -> None:
        target = self.base / "new-project"
        plan = build_plan(ROOT, target, self.ruleset, create_target=True)
        target.mkdir()
        marker = target / "user-file.txt"
        marker.write_text("keep\n", encoding="utf-8")

        with self.assertRaises(TargetError) as caught:
            apply_plan(plan)

        self.assertIn("changed after planning", str(caught.exception))
        self.assertEqual(marker.read_text(encoding="utf-8"), "keep\n")
        self.assertFalse((target / "AGENTS.md").exists())

    def test_partial_write_failure_rolls_back_every_changed_file(self) -> None:
        target = self.base / "existing"
        target.mkdir()
        plan = build_plan(ROOT, target, self.ruleset, create_target=False)
        calls = 0

        def flaky_write(path: Path, data: bytes, *, mode: int = 0o644) -> None:
            nonlocal calls
            calls += 1
            real_atomic_write(path, data, mode=mode)
            if calls == 2:
                raise OSError("injected failure")

        with patch("rulekit.engine.atomic_write", side_effect=flaky_write):
            with self.assertRaises(OSError):
                apply_plan(plan)

        for relative in self.ruleset.all_files:
            self.assertFalse((target / relative).exists())

    def test_manifest_rejects_path_escape_before_install(self) -> None:
        source = self.base / "source"
        source.mkdir()
        for relative in self.ruleset.all_files:
            (source / relative).write_text("x\n", encoding="utf-8")
        manifest = {
            "schema_version": 1,
            "ruleset_version": "1.0.0",
            "managed_files": ["AGENTS.md", "../CLAUDE.md", "CLAUDE.zh-CN.md"],
            "seed_files": ["PROJECT.md"],
        }
        (source / "ruleset.json").write_text(json.dumps(manifest), encoding="utf-8")

        with self.assertRaises(ManifestError):
            load_ruleset(source)


if __name__ == "__main__":
    unittest.main()
