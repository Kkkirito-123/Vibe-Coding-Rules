from __future__ import annotations

import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / "tools"
sys.path.insert(0, str(TOOLS))

from rulekit.cli import EXIT_CONFLICT, EXIT_DRIFT, EXIT_OK, main  # noqa: E402


class RulekitCliTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.base = Path(self.temporary.name)

    def test_new_json_output_is_machine_readable_and_idempotently_verifiable(
        self,
    ) -> None:
        target = self.base / "含 空格 project"
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            exit_code = main(["new", str(target), "--json"])

        payload = json.loads(output.getvalue())
        self.assertEqual(exit_code, EXIT_OK)
        self.assertTrue(payload["ok"])
        self.assertEqual(payload["result"], "installed")

        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            verify_code = main(["verify", str(target), "--json"])
        self.assertEqual(verify_code, EXIT_OK)
        self.assertTrue(json.loads(output.getvalue())["ok"])

    def test_dry_run_has_zero_filesystem_effect(self) -> None:
        target = self.base / "dry-run"
        with contextlib.redirect_stdout(io.StringIO()):
            exit_code = main(["new", str(target), "--dry-run"])

        self.assertEqual(exit_code, EXIT_OK)
        self.assertFalse(target.exists())

    def test_existing_new_target_and_verify_drift_have_stable_exit_codes(self) -> None:
        target = self.base / "existing"
        target.mkdir()
        with contextlib.redirect_stdout(io.StringIO()):
            new_code = main(["new", str(target)])
            verify_code = main(["verify", str(target)])

        self.assertEqual(new_code, EXIT_CONFLICT)
        self.assertEqual(verify_code, EXIT_DRIFT)


if __name__ == "__main__":
    unittest.main()
