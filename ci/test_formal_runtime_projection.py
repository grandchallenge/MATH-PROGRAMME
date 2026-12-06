#!/usr/bin/env python3
"""Regression tests for actual hosted formal-input separation."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

import formal_runtime_projection as projection


class RuntimeProjectionTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(prefix="gcl-formal-projection-test-")
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        self.git("init", "-q")
        self.git("config", "user.email", "formal-gate@example.invalid")
        self.git("config", "user.name", "Formal Gate Test")
        for rel in projection.POLICY_ONLY_FILES:
            file = self.root / rel
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_text("print('UNAUTHORIZED_POLICY_RUNTIME')\n")
        (self.root / "proof.lean").write_text("theorem example : True := trivial\n")
        self.git("add", ".")
        self.git("commit", "-qm", "fixture")
        self.head = self.git("rev-parse", "HEAD")
        self.env = {
            "GITHUB_ACTIONS": "true", "GITHUB_WORKSPACE": str(self.root),
            "GITHUB_EVENT_NAME": "workflow_dispatch", "GITHUB_SHA": self.head,
            "GITHUB_REPOSITORY": "grandchallenge/MATH-PROGRAMME",
            "RUNNER_ENVIRONMENT": "github-hosted",
        }

    def git(self, *args):
        return subprocess.check_output(["git", *args], cwd=self.root, text=True).strip()

    def test_exact_projection_blocks_fragmented_subprocess_and_git_history(self):
        nested = self.root / "external" / "MATHCERT"
        nested.mkdir(parents=True)
        subprocess.run(["git", "init", "-q", str(nested)], check=True)
        expected_blob = self.git("hash-object", "proof.lean")
        with patch.dict(os.environ, self.env, clear=False):
            record = projection.prepare_hosted_projection(self.root)
        self.assertEqual(record["source_commit"], self.head)
        self.assertTrue((nested / ".git").is_dir())
        self.assertFalse((self.root / ".git").exists())
        self.assertEqual(self.git("hash-object", "proof.lean"), expected_blob)
        command = [sys.executable, "ci/" + "validate_workflow_" + "semantics.py"]
        result = subprocess.run(command, cwd=self.root, capture_output=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertNotIn(b"UNAUTHORIZED_POLICY_RUNTIME", result.stdout)
        history = subprocess.run(["git", "show", "HEAD:ci/validate_workflow_semantics.py"],
                                 cwd=self.root, capture_output=True)
        self.assertNotEqual(history.returncode, 0)
        self.assertEqual(projection.verify_projection(self.root, self.head), record)
        with self.assertRaisesRegex(RuntimeError, "identity mismatch"):
            projection.verify_projection(self.root, "f" * 40)
        file = self.root / "ci/validate_workflow_semantics.py"
        file.write_text("print('restored control')")
        with self.assertRaisesRegex(RuntimeError, "retains policy-only"):
            projection.verify_projection(self.root, self.head)

    def test_local_and_wrong_head_do_not_mutate(self):
        with patch.dict(os.environ, {"GITHUB_ACTIONS": "false"}, clear=False):
            self.assertIsNone(projection.prepare_hosted_projection(self.root))
        with patch.dict(os.environ, {**self.env, "GITHUB_SHA": "f"*40}, clear=False):
            with self.assertRaisesRegex(RuntimeError, "checkout identity mismatch"):
                projection.prepare_hosted_projection(self.root)
        self.assertEqual(self.git("rev-parse", "HEAD"), self.head)
        self.assertTrue(all((self.root/p).is_file() for p in projection.POLICY_ONLY_FILES))

    def test_other_repository_runner_or_workspace_rejected(self):
        for overrides in (
            {"GITHUB_REPOSITORY": "another/repo"},
            {"RUNNER_ENVIRONMENT": "self-hosted"},
            {"GITHUB_WORKSPACE": str(self.root.parent)},
        ):
            with patch.dict(os.environ, {**self.env, **overrides}, clear=False):
                with self.assertRaises(RuntimeError):
                    projection.prepare_hosted_projection(self.root)
            self.assertTrue((self.root / ".git").is_dir())

    def test_event_identity_uses_candidate_not_pr_merge_sha(self):
        event = self.root / "event.json"
        for name, payload in (
            ("pull_request", {"pull_request": {"head": {"sha": self.head}}}),
            ("merge_group", {"merge_group": {"head_sha": self.head}}),
        ):
            event.write_text(json.dumps(payload))
            self.assertEqual(projection.expected_head({
                **self.env, "GITHUB_EVENT_NAME": name,
                "GITHUB_EVENT_PATH": str(event), "GITHUB_SHA": "f"*40,
            }), self.head)

    def test_symlinked_control_directory_preflight(self):
        directory = self.root / "ci"
        moved = self.root / "ci-original"
        directory.rename(moved)
        directory.symlink_to(moved, target_is_directory=True)
        with patch.dict(os.environ, self.env, clear=False):
            with self.assertRaisesRegex(RuntimeError, "symlinked control directory"):
                projection.prepare_hosted_projection(self.root)
        self.assertTrue((self.root / ".git").is_dir())
        self.assertTrue((moved / "validate_workflow_semantics.py").is_file())


if __name__ == "__main__":
    unittest.main()
