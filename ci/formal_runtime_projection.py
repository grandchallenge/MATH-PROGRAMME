#!/usr/bin/env python3
"""Separate ordinary policy controls from hosted formal replay input trees.

Only the ephemeral Actions checkout is pruned, after pinned dependency setup.
Never mutate a local or shared checkout. Nested Lake/external Git repositories
are preserved. The source commit is recorded before removing root Git history.
"""
from __future__ import annotations

import json
import os
from pathlib import Path
import re
import shutil
import subprocess

POLICY_ONLY_FILES = frozenset({
    ".github/workflows/ci.yml",
    "governance/policy_impact_gating.json",
    "ci/validate_workflow_coverage.py",
    "ci/validate_workflow_coverage_v2.py",
    "ci/validate_workflow_coverage_v3.py",
    "ci/validate_workflow_coverage_audit.py",
    "ci/test_workflow_coverage.py",
    "ci/test_workflow_coverage_v2.py",
    "ci/validate_workflow_semantics.py",
    "ci/test_workflow_semantics.py",
})
RECEIPT = ".formal-validation/runtime-projection.json"
SHA40 = re.compile(r"[0-9a-f]{40}")


def expected_head(env=None):
    env = os.environ if env is None else env
    event = env.get("GITHUB_EVENT_NAME")
    if event in {"pull_request", "merge_group"}:
        payload = json.loads(Path(env["GITHUB_EVENT_PATH"]).read_text())
        head = (payload["pull_request"]["head"]["sha"] if event == "pull_request"
                else payload["merge_group"]["head_sha"])
    else:
        head = env.get("GITHUB_SHA", "")
    if not SHA40.fullmatch(head) or head == "0" * 40:
        raise RuntimeError("formal runtime source identity unavailable")
    return head


def verify_projection(root: Path, head: str) -> dict:
    if (root / ".git").exists() or (root / ".git").is_symlink():
        raise RuntimeError("formal runtime must not retain parent Git history")
    if any((parent / ".git").exists() for parent in root.parents):
        raise RuntimeError("formal runtime must not inherit ancestor Git history")
    if any((root / p).exists() or (root / p).is_symlink() for p in POLICY_ONLY_FILES):
        raise RuntimeError("formal runtime retains policy-only input")
    record = json.loads((root / RECEIPT).read_text())
    expected = {"schema_version": 1, "source_commit": head,
                "excluded_policy_files": sorted(POLICY_ONLY_FILES),
                "parent_git_history": "ABSENT", "status": "FORMAL_RUNTIME_PROJECTED"}
    if record != expected:
        raise RuntimeError("formal runtime projection receipt identity mismatch")
    return record


def prepare_hosted_projection(root: Path) -> dict | None:
    if os.environ.get("GITHUB_ACTIONS") != "true":
        return None
    root = root.resolve()
    workspace = Path(os.environ["GITHUB_WORKSPACE"]).resolve()
    if os.environ.get("RUNNER_ENVIRONMENT") != "github-hosted" or os.environ.get("GITHUB_REPOSITORY") != "grandchallenge/MATH-PROGRAMME":
        raise RuntimeError("formal projection requires the governed GitHub-hosted repository runner")
    if root != workspace or not root.is_dir():
        raise RuntimeError("formal runtime projection requires the exact ephemeral Actions workspace")
    head = expected_head()
    dotgit = root / ".git"
    if dotgit.is_symlink() or not dotgit.is_dir():
        raise RuntimeError("formal runtime projection requires a fresh standalone Git checkout")
    got = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip()
    if got != head:
        raise RuntimeError("formal runtime checkout identity mismatch")
    # Preflight all removal paths before changing the checkout.
    receipt = root / RECEIPT
    if receipt.is_symlink() or receipt.parent.is_symlink():
        raise RuntimeError("formal runtime receipt path is symlinked")
    for rel in POLICY_ONLY_FILES:
        path = root / rel
        if any(parent.is_symlink() for parent in path.parents if parent != root and root in parent.parents):
            raise RuntimeError("formal runtime projection refuses symlinked control directory")
        if path.exists() and not (path.is_symlink() or path.is_file()):
            raise RuntimeError("formal runtime projection refuses unexpected control directory")
    for rel in POLICY_ONLY_FILES:
        path = root / rel
        if path.is_symlink() or path.is_file():
            path.unlink()
    # This is an ephemeral checkout, not a shared checkout. Nested dependency
    # repositories remain intact; the formal runtime needs only their pins.
    shutil.rmtree(dotgit)
    receipt.parent.mkdir(exist_ok=True)
    receipt.write_text(json.dumps({
        "schema_version": 1, "source_commit": head,
        "excluded_policy_files": sorted(POLICY_ONLY_FILES),
        "parent_git_history": "ABSENT", "status": "FORMAL_RUNTIME_PROJECTED",
    }, sort_keys=True) + "\n")
    return verify_projection(root, head)
