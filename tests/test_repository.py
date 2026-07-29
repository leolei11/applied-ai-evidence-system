from __future__ import annotations

import csv
import subprocess
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class RepositoryTests(unittest.TestCase):
    def test_validator_passes(self) -> None:
        result = subprocess.run(
            ["python3", "scripts/validate.py"],
            cwd=ROOT,
            check=False,
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Validation passed.", result.stdout)

    def test_capability_matrix_has_seven_unique_domains(self) -> None:
        path = ROOT / "templates/capability-matrix.csv"
        with path.open(encoding="utf-8-sig", newline="") as handle:
            rows = list(csv.DictReader(handle))
        self.assertEqual(len(rows), 7)
        self.assertEqual(len({row["capability_domain"] for row in rows}), 7)

    def test_installer_preserves_existing_agents_file(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            workspace = Path(directory)
            agents = workspace / "AGENTS.md"
            agents.write_text("existing rules\n", encoding="utf-8")

            result = subprocess.run(
                [
                    "bash",
                    "scripts/install.sh",
                    "--workspace",
                    str(workspace),
                ],
                cwd=ROOT,
                check=False,
                capture_output=True,
                text=True,
            )

            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(agents.read_text(encoding="utf-8"), "existing rules\n")
            self.assertTrue(
                (workspace / "AGENTS.applied-ai-evidence.example.md").is_file()
            )
            self.assertTrue(
                (workspace / ".applied-ai-evidence/capability-matrix.csv").is_file()
            )
            self.assertTrue(
                (workspace / ".applied-ai-evidence/closeout-ledger.csv").is_file()
            )

    def test_daily_automation_runs_closeout_before_digest(self) -> None:
        prompt = (ROOT / "automations/daily-prompt.md").read_text(encoding="utf-8")
        rules = (ROOT / "AGENTS.example.md").read_text(encoding="utf-8")

        self.assertIn("Stage 1: scheduled closeout", prompt)
        self.assertIn("Stage 2: evidence daily", prompt)
        self.assertIn("Scheduled daily closeout", rules)
        self.assertNotIn("do not archive tasks", prompt.lower())


if __name__ == "__main__":
    unittest.main()
