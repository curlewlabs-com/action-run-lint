"""Tests that the judge a caller with its own parser uses is importable from
the package root, and takes a parsed action with its path relative to the
repository root, as the README says."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from action_run_lint import judge


class TheRoot(unittest.TestCase):
    def test_judge_judges_a_parsed_action(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            script = root / "save" / "run.sh"
            script.parent.mkdir()
            script.write_text("#!/bin/sh\n")
            script.chmod(0o755)
            action = {
                "runs": {
                    "using": "composite",
                    "steps": [
                        {"run": '"$GITHUB_ACTION_PATH/run.sh"', "shell": "sh"},
                        {"run": "echo ${{ inputs.x }}", "shell": "sh"},
                    ],
                }
            }
            findings = judge(root, "save/action.yml", action)
        self.assertEqual(
            [(f.path, f.step) for f in findings],
            [("save/action.yml", "step 2"), ("save/action.yml", "step 2")],
        )


if __name__ == "__main__":
    unittest.main()
