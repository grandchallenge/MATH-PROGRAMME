#!/usr/bin/env python3
"""Fail-closed impact classifier for Programme policy shards.

Formal validation has its own material-closure router in ci/formal_validation.py.
This module classifies only the policy DAG. Unknown policy paths still force the
complete policy shard set.
"""
from __future__ import annotations

import argparse
import fnmatch
import json
import os
import re
import subprocess
import sys
from pathlib import Path
from typing import Iterable

import jsonschema

import policy_audit
import formal_validation as formal
import math_markdown_gate as math_source
from math_publication_gate import selected_pages

ROOT = Path(__file__).resolve().parents[1]
CONTROL_PATH = ROOT / "governance/policy_impact_gating.json"
CONTROL_SCHEMA = ROOT / "schemas/policy_impact_gating.schema.json"
REGISTRY_PATH = ROOT / "governance/policy_shard_registry.json"
REGISTRY_SCHEMA = ROOT / "schemas/policy_shard_registry.schema.json"
CONTRACT_MANIFEST_PATH = ROOT / "governance/contract_test_manifest.json"
COMPONENT_DIR = ROOT / "governance/policy_components"
COMPONENT_SCHEMA = ROOT / "schemas/policy_component_manifest.schema.json"
ZERO_SHA = "0" * 40
SHA40 = re.compile(r"[0-9a-f]{40}")
ALL_SHARDS = (
    "core",
    "fixtures",
    "cmdg",
    "oz",
    "administrative",
    "campaigns",
    "contracts",
    "docs",
    "repository-regression",
)
FULL_FANOUT_PATHS = {
    ".github/workflows/ci.yml",
    ".github/workflows/formal-validation.yml",
    ".github/workflows/cmdg-formal-lane-replay.yml",
    ".github/workflows/cmdg-postmerge.yml",
    "ci/formal_validation.py",
    "ci/test_formal_validation.py",
    "ci/policy_impact.py",
    "ci/policy_audit.py",
    "ci/test_policy_impact.py",
    "ci/validate_policy_reachability.py",
    "ci/test_policy_reachability.py",
    "ci/validate_repository_execution.py",
    "ci/test_repository_execution.py",
    "ci/validate_workflow_semantics.py",
    "ci/test_workflow_semantics.py",
    "governance/formal_validation_registry.json",
    "schemas/formal_validation_registry.schema.json",
    "governance/policy_impact_gating.json",
    "schemas/policy_impact_gating.schema.json",
    "schemas/policy_impact_gating.schema.json",
    "governance/policy_shard_registry.json",
    "schemas/policy_shard_registry.schema.json",
    "governance/contract_test_manifest.json",
    "schemas/policy_component_manifest.schema.json",
    "governance/cmdg_workflow_impact_gating.json",
    "schemas/cmdg_workflow_impact_gating.schema.json",
}
CONTROL_PLANE_PATHS = {
    "ci/run_unittest_modules.py",
    "ci/run_policy_shard.py",
}


class ImpactError(RuntimeError):
    pass


def load_json(path: Path) -> dict:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ImpactError(f"expected object: {path}")
    return value


def normalize_paths(paths: Iterable[str]) -> list[str]:
    out: list[str] = []
    for raw in paths:
        path = str(raw).replace("\\", "/")
        if path.startswith("./"):
            path = path[2:]
        if (
            not path
            or path.startswith("/")
            or path == ".."
            or path.startswith("../")
            or "/../" in path
            or path.endswith("/..")
        ):
            raise ImpactError(f"unsafe changed path: {raw!r}")
        out.append(path)
    return sorted(set(out))


def matches_root(path: str, root: str) -> bool:
    root = root.rstrip("/")
    return path == root or path.startswith(root + "/")


def contract_test_paths() -> set[str]:
    data = load_json(CONTRACT_MANIFEST_PATH)
    if data.get("manifest_id") != "MP-CONTRACT-TEST-MANIFEST-001":
        raise ImpactError("contract-test manifest identity drift")
    rows = data.get("tests")
    if not isinstance(rows, list) or not rows:
        raise ImpactError("contract-test manifest empty")
    out: set[str] = set()
    for row in rows:
        if (
            not isinstance(row, dict)
            or not isinstance(row.get("path"), str)
            or not isinstance(row.get("category"), str)
        ):
            raise ImpactError("invalid contract-test manifest row")
        path = normalize_paths([row["path"]])[0]
        if path in out:
            raise ImpactError(f"duplicate contract-test path: {path}")
        out.add(path)
    return out


def component_manifests() -> dict[str, dict]:
    """Discover versioned component manifests; no central per-programme edits."""
    if not COMPONENT_DIR.is_dir():
        raise ImpactError("component registry directory missing")
    files = sorted(COMPONENT_DIR.glob("*.json"))
    if not files:
        raise ImpactError("component registry empty")
    schema = load_json(COMPONENT_SCHEMA)
    manifests: dict[str, dict] = {}
    for file in files:
        row = load_json(file)
        jsonschema.validate(row, schema)
        name = row["component_id"]
        if file.stem != name or name in manifests:
            raise ImpactError(f"component id/filename collision: {file}")
        if not set(row["shards"]).issubset(ALL_SHARDS):
            raise ImpactError(f"unknown shard in component: {name}")
        patterns = row["paths"]
        if not any(patterns.values()):
            raise ImpactError(f"component without owned paths: {name}")
        for kind in ("exact", "prefixes", "test_prefixes"):
            for pattern in patterns[kind]:
                if (
                    normalize_paths([pattern]) != [pattern]
                    or any(char in pattern for char in "*?[]")
                ):
                    raise ImpactError(f"unsafe component path: {name}:{pattern}")
                if kind == "prefixes" and not pattern.endswith("/"):
                    raise ImpactError(f"component prefix must end in slash: {pattern}")
                if kind == "test_prefixes" and not pattern.startswith("tests/test_"):
                    raise ImpactError(f"test prefix must start tests/test_: {pattern}")
                if kind == "test_prefixes" and not pattern.endswith("_"):
                    raise ImpactError(f"test prefix must end at module boundary: {pattern}")
                if pattern.startswith(("ci/", ".github/", "schemas/", "governance/policy_components/")):
                    raise ImpactError(f"control-plane path cannot be programme-owned: {pattern}")
        manifests[name] = row
    # A declared test route must also select a shard that actually discovers
    # the test. The repository-regression runner discovers ordinary test_*.py;
    # known exclusions are owned by dedicated registered shard runners.
    registry = load_json(REGISTRY_PATH)
    exclusions = registry["execution"]["repository_regression_exclusions"]["patterns"]
    excluded_shards = {
        "test_oz*.py": "oz",
        "test_cmdg*.py": "cmdg",
        "test_*fixture*.py": "fixtures",
        "test_administrative*.py": "administrative",
        "test_campaign*.py": "campaigns",
    }
    contract_tests = contract_test_paths()
    for name, row in manifests.items():
        tests = [path for path in row["paths"]["exact"] if path.startswith("tests/") and path.endswith(".py")]
        tests += [prefix + "route_probe.py" for prefix in row["paths"]["test_prefixes"]]
        for test in tests:
            basename = Path(test).name
            matching = [pattern for pattern in exclusions if fnmatch.fnmatch(basename, pattern)]
            if test in contract_tests:
                required = {"contracts"}
            elif matching:
                if any(pattern not in excluded_shards for pattern in matching):
                    raise ImpactError(f"unrecognized test exclusion for {name}: {test}")
                required = {excluded_shards[pattern] for pattern in matching}
            else:
                required = {"repository-regression"}
            if not required.issubset(row["shards"]):
                raise ImpactError(
                    f"test route lacks executing shard for {name}: {test}; "
                    f"required={sorted(required)}"
                )
    for name, row in manifests.items():
        if name in row["depends_on"]:
            raise ImpactError(f"component self-dependency: {name}")
        for dep in row["depends_on"]:
            if dep not in manifests:
                raise ImpactError(f"missing component dependency: {name}->{dep}")
    visiting: set[str] = set()
    done: set[str] = set()
    def visit(name: str) -> None:
        if name in visiting:
            raise ImpactError(f"component dependency cycle: {name}")
        if name in done:
            return
        visiting.add(name)
        for dep in manifests[name]["depends_on"]:
            visit(dep)
        visiting.remove(name)
        done.add(name)
    for name in sorted(manifests):
        visit(name)
    return manifests


def declarative_impacts(paths: Iterable[str], manifests: dict[str, dict] | None = None) -> tuple[set[str], set[str]]:
    """Return dependency-closed shards and owned paths, rejecting ambiguous ownership.

    If component A depends on B, a change to B runs both B and downstream A;
    a change to A alone does not incorrectly invalidate B.
    """
    manifests = component_manifests() if manifests is None else manifests
    roots: set[str] = set()
    owned: set[str] = set()
    for path in normalize_paths(paths):
        matches = []
        for name, row in manifests.items():
            patterns = row["paths"]
            if (
                path in patterns["exact"]
                or any(path.startswith(prefix) for prefix in patterns["prefixes"])
                or (path.endswith(".py") and any(path.startswith(prefix) for prefix in patterns["test_prefixes"]))
            ):
                matches.append(name)
        if len(matches) > 1:
            raise ImpactError(f"ambiguous component owner for {path}: {','.join(sorted(matches))}")
        if matches:
            roots.add(matches[0])
            owned.add(path)
    impacted = set(roots)
    changed = True
    while changed:
        before = len(impacted)
        impacted.update(name for name, row in manifests.items() if any(dep in impacted for dep in row["depends_on"]))
        changed = len(impacted) != before
    return set().union(*(set(manifests[name]["shards"]) for name in impacted)), owned


def shard_impacts(paths: list[str]) -> tuple[list[str], list[str]]:
    active = {"core"}
    unknown: list[str] = []
    contract_tests = contract_test_paths()
    declared_shards, declared_paths = declarative_impacts(paths)
    active.update(declared_shards)
    if any(path in FULL_FANOUT_PATHS or path.startswith("governance/policy_components/") for path in paths):
        return list(ALL_SHARDS), []

    for path in paths:
        lower = path.lower()
        # Declarative ownership is recognition for every owned source kind,
        # not just tests. Keep all additive built-in routes and unknown fallback.
        matched = path in declared_paths
        if path in CONTROL_PLANE_PATHS:
            active.add("contracts")
            matched = True
        if path == ".ghos-routing/workflows.json":
            # The contracts shard validates exact controller capabilities and
            # workflow routing. This metadata does not invalidate mathematics.
            active.add("contracts")
            matched = True
        if path.startswith(("docs/", "overrides/")) or path in {"mkdocs.yml", "requirements/docs.txt"}:
            active.add("docs")
            matched = True
        if path.startswith("governance/erdos_compendium/publication_parity/"):
            # A protected receipt-only merge must build a validated site:
            # that Pages deployment drives the next unfinished bounded batch.
            # Retain the normal contracts shard for governance JSON below.
            active.add("docs")
            matched = True
        if path.startswith("handoffs/"):
            active.update({"administrative", "campaigns"})
            matched = True
        if path.startswith("tools/render_visual_pedagogy") and path.endswith(".py"):
            active.update({"contracts", "docs"})
            matched = True
        if path.startswith("fixtures/algebraic/") or path.startswith("fixtures/formal/") or any(
            token in lower for token in ("grobner", "chaidez", "researchmath", "log_gcd")
        ):
            active.add("fixtures")
            matched = True
        if path.startswith("fixtures/cmdg/") or "cmdg" in lower:
            active.add("cmdg")
            matched = True
        if any(token in lower for token in ("administrative", "maintenance", "autonomy")):
            active.add("administrative")
            matched = True
        if any(token in lower for token in ("release_trust", "intellect_profile")) and (
            path.startswith("ci/")
            or path.startswith("tests/")
            or path.startswith("governance/")
            or path.startswith(".github/workflows/")
        ):
            active.update({"administrative", "contracts"})
            matched = True
        if path.startswith("campaigns/") or "campaign" in lower:
            active.add("campaigns")
            matched = True
        if path == "requirements/policy.txt" or path.startswith(".github/workflows/") or path.startswith("experiments/"):
            active.add("contracts")
            matched = True
        if path.startswith("ci/") and any(
            token in lower
            for token in ("programme", "workflow", "policy", "repository_execution", "retired", "formal_validation")
        ):
            active.add("contracts")
            matched = True
        if path.startswith("tests/"):
            if path in declared_paths:
                pass  # Versioned component manifest owns its test route.
            elif path in contract_tests:
                active.add("contracts")
                if any(token in lower for token in ("documentary", "visual_pedagogy")):
                    active.add("docs")
            elif path.startswith("tests/test_oz"):
                active.add("oz")
            elif "cmdg" in lower:
                active.add("cmdg")
            elif "fixture" in lower:
                active.add("fixtures")
            elif any(token in lower for token in ("administrative", "release_trust", "intellect_profile")):
                active.update({"administrative", "contracts"})
            elif "campaign" in lower:
                active.add("campaigns")
            else:
                unknown.append(path)
            matched = True
        if path.startswith("schemas/") or path.startswith("governance/") or path.startswith("evidence/"):
            active.add("contracts")
            matched = True
        if path.endswith(".md") or path in {"README.md", "CONTRIBUTING.md"}:
            active.add("docs")
            matched = True
        if not matched:
            unknown.append(path)

    if unknown:
        return list(ALL_SHARDS), sorted(set(unknown))
    return [shard for shard in ALL_SHARDS if shard in active], []


# Two existing queue-contract closures. Unknown impact, control-plane
# changes and full sentinels retain both; no test is retired by routing.
QUEUE_PICKUP_INPUTS = {
    "AGENTS.md", "docs/operations/GCL_QUEUE_PICKUP_SEMANTICS.md",
    "ci/gcl_queue_class_cutover.py", "ci/test_gcl_queue_class_cutover.py",
    "ci/gcl_solve_board_status.py", "ci/test_gcl_solve_board_status.py",
    ".github/workflows/gcl-solve-board-status.yml",
    "governance/erdos_catalogue/ROLLING_RESEARCH_024.json",
}
QUEUE_ERDOS_INPUTS = {
    "ci/erdos_compendium.py", "ci/erdos_compendium_public_html_readback.py",
    "ci/test_erdos_compendium_publication_gate.py",
    "ci/erdos_compendium_direct_return_projector.py",
    "ci/test_erdos_compendium_direct_return_projector.py",
    "ci/test_erdos_compendium_direct_return_permissions.py",
    "ci/erdos_compendium_editorial_activate.py",
    "ci/test_erdos_compendium_editorial_activate.py",
    "ci/erdos_catalogue_queue_projection.py",
    "tests/test_erdos_catalogue_queue_projection.py",
    "ci/erdos_catalogue_programme_intake.py", "ci/erdos_return_arbitration.py",
    "ci/erdos_rolling_review_queue.py", "ci/math_markdown_gate.py",
    "ci/test_erdos_compendium_editorial_replay.py",
    ".github/workflows/erdos-catalogue-queue-projection.yml",
    ".github/workflows/erdos-compendium-editorial-returns.yml",
}
QUEUE_ERDOS_ROOTS = (
    "governance/erdos_catalogue/", "governance/erdos_compendium/",
    "governance/source_erdos_critical_005/", "governance/source_erdos_565/",
    "tests/fixtures/erdos_565/", "docs/erdos/",
)
QUEUE_SHARED_INPUTS = {"ci/__init__.py", "tests/__init__.py", ".python-version",
                       "pyproject.toml", "sitecustomize.py", "usercustomize.py"}


def queue_contract_impacts(paths: list[str], *, full: bool) -> tuple[bool, bool]:
    if full or any(p in QUEUE_SHARED_INPUTS or p.startswith("requirements/") for p in paths):
        return True, True
    pickup = bool(set(paths) & QUEUE_PICKUP_INPUTS)
    # Bind the source snapshots referenced by the critical-source verifier,
    # including a future manifest entry outside the ordinary data roots.
    snapshots = load_json(ROOT / "governance/source_erdos_critical_005/SOURCE_SNAPSHOTS.json")
    sources = normalize_paths(row["source_snapshot"] for row in snapshots["items"])
    erdos = bool(set(paths) & (QUEUE_ERDOS_INPUTS | set(sources))) or any(
        p.startswith(QUEUE_ERDOS_ROOTS) for p in paths
    )
    return pickup, erdos


def classify_paths(
    paths: Iterable[str],
    *,
    event_name: str = "pull_request",
    schedule: str | None = None,
) -> dict:
    changed = normalize_paths(paths)
    control = load_json(CONTROL_PATH)
    full_cron = str(control["policy_dag"]["full_policy_sentinel_cron"])

    if event_name == "schedule":
        changed = []
        mode = "scheduled_policy_assurance" if schedule == full_cron else "unknown_schedule"
        unknown = [] if schedule == full_cron else [f"schedule:{schedule}"]
        shards = list(ALL_SHARDS)
    elif event_name == "workflow_dispatch":
        mode, unknown, shards = "manual_full", [], list(ALL_SHARDS)
    else:
        shards, unknown = shard_impacts(changed)
        mode = "merge_group_transition" if event_name == "merge_group" else "transition"
        if event_name == "push":
            # Preserve the exact main-push validated-site artifact contract.
            shards = [shard for shard in ALL_SHARDS if shard in set(shards) | {"docs"}]
    pickup, erdos = queue_contract_impacts(changed, full=shards == list(ALL_SHARDS))
    # Generic control validation/unknown-path fallback is not permission
    # to run dormant scientific workloads. Preserve all other gates.
    direct_oz = policy_audit.oz_direct_inputs(changed)
    if event_name != "workflow_dispatch":
        selected = set(shards) - {"oz"}
        if event_name != "schedule" and direct_oz:
            selected.add("oz")
        shards = [shard for shard in ALL_SHARDS if shard in selected]
    campaign_symbolic = event_name != "schedule" and (
        direct_oz or policy_audit.oz_campaign_inputs(changed)
        or "ci/campaign_replay_registry.json" in changed
    )
    return {
        "event_mode": mode, "changed_paths": changed, "unknown_paths": unknown,
        "policy_shards": shards, "queue_pickup": pickup, "queue_erdos": erdos,
        "campaign_symbolic": campaign_symbolic,
    }


def git_nul_paths(base: str, head: str, *options: str, pathspec: str | None = None) -> list[str]:
    if not SHA40.fullmatch(base) or not SHA40.fullmatch(head) or base == ZERO_SHA or head == ZERO_SHA:
        raise ImpactError("transition diff identities must be full nonzero commit SHAs")
    # A rename changes both owners. NUL framing avoids quoted or split names.
    completed = subprocess.run(
        ["git", "diff", "--name-only", "--no-renames", "-z", *options, base, head,
         "--", *([pathspec] if pathspec else [])],
        cwd=ROOT, check=False, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
    )
    if completed.returncode:
        raise ImpactError("git diff failed")
    raw = completed.stdout
    if not raw:
        return []
    if not raw.endswith(bytes([0])):
        raise ImpactError("truncated NUL-delimited Git diff")
    paths = [p.decode("utf-8", errors="strict") for p in raw[:-1].split(bytes([0]))]
    if any(not p or any(ord(c) < 32 or c == chr(92) for c in p) for p in paths):
        raise ImpactError("unsupported Git path in material transition")
    return normalize_paths(paths)


def git_changed_paths(base: str, head: str) -> list[str]:
    return git_nul_paths(base, head)


def verified_merge_group_transition(group: dict) -> tuple[str, str, str]:
    """Bind to the exact native queue candidate, not its PR or current main."""
    base = str(group.get("base_sha") or "")
    head = str(group.get("head_sha") or "")
    workflow = os.environ.get("GITHUB_SHA")
    if (not SHA40.fullmatch(base) or not SHA40.fullmatch(head)
            or base == ZERO_SHA or head == ZERO_SHA or base == head
            or (workflow and workflow != head)):
        raise ImpactError("merge-group event identity missing or inconsistent")
    def git(*args: str):
        return subprocess.run(["git", *args], cwd=ROOT, check=False,
                              stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    checkout = git("rev-parse", "HEAD")
    if checkout.returncode or checkout.stdout.strip() != head:
        raise ImpactError("merge-group checkout is not the event head")
    for sha in (base, head):
        obj = git("cat-file", "-t", sha)
        if obj.returncode or obj.stdout.strip() != "commit":
            raise ImpactError("merge-group commit unavailable")
    if git("merge-base", "--is-ancestor", base, head).returncode:
        raise ImpactError("merge-group protected base is not an ancestor of candidate")
    return base, head, "verified_merge_group"


def verified_pull_request_transition(pr: dict) -> tuple[str, str, str]:
    """Use an exact checked-out GitHub merge with ordered base/head parents.

    pull_request.merge_commit_sha in webhook payloads can lag the SHA actually
    checked out by actions/checkout. In that case, also examine GITHUB_SHA,
    but only if it is the checked-out HEAD and has *exactly* the expected
    protected-base and PR-head parents. Never trust a candidate branch SHA as
    an effective merge. When no exact identity resolves, preserve the former
    conservative base-versus-head tree comparison (never an empty diff).

    Native merge groups have their own exact-event identity gate.
    """
    base = str(pr.get("base", {}).get("sha") or "")
    head = str(pr.get("head", {}).get("sha") or "")
    event_merge = str(pr.get("merge_commit_sha") or "")
    workflow_sha = str(os.environ.get("GITHUB_SHA") or "")
    if not base or not head:
        raise ImpactError("pull-request diff base/head is unavailable")

    current = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=ROOT,
        check=False,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    checkout_head = current.stdout.strip() if current.returncode == 0 else ""
    for source, merge in (("event", event_merge), ("workflow", workflow_sha)):
        if not merge or merge != checkout_head:
            continue
        completed = subprocess.run(
            ["git", "rev-list", "--parents", "-n", "1", merge],
            cwd=ROOT,
            check=False,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )
        if completed.returncode == 0 and completed.stdout.strip().split() == [merge, base, head]:
            return base, merge, f"verified_{source}_effective_merge"
    if not event_merge and not workflow_sha:
        return base, head, "conservative_missing_effective_merge"
    return base, head, "conservative_invalid_effective_merge"


def newly_added_test_paths(base: str, head: str) -> list[str]:
    """Find added test modules in the exact transition (not existing edits)."""
    return [path for path in git_nul_paths(base, head, "--diff-filter=A", pathspec="tests/")
            if path.startswith("tests/") and path.endswith(".py")]


def validate_new_test_routing(paths: Iterable[str]) -> None:
    """Never admit a new test module without a bounded explicit impact route.

    Existing unknown files still use FULL_FANOUT. Newly introduced test modules
    are rejected until their route is registered in the same candidate.
    """
    for path in normalize_paths(paths):
        if path.startswith("tests/") and path.endswith(".py"):
            _, unknown = shard_impacts([path])
            if unknown:
                raise ImpactError(
                    "new test module missing policy impact route: " + path
                    + " (register a bounded route or an explicit full-fanout route)"
                )


def changed_paths_from_event(event_name: str, event: dict) -> list[str]:
    if event_name == "pull_request":
        base, effective, _ = verified_pull_request_transition(event.get("pull_request", {}))
        return git_changed_paths(base, effective)
    if event_name == "merge_group":
        base, head, _ = verified_merge_group_transition(event.get("merge_group", {}))
        return git_changed_paths(base, head)
    if event_name == "push":
        return git_changed_paths(
            str(event.get("before") or ""),
            str(event.get("after") or os.environ.get("GITHUB_SHA") or ""),
        )
    return []


def write_output(path: str | None, result: dict) -> None:
    if not path:
        return
    values = {
        "event_mode": result["event_mode"],
        "policy_shards": json.dumps(result["policy_shards"], separators=(",", ":")),
        "policy_execution_shards": json.dumps(policy_audit.execution_shards(
            result["policy_shards"], result["event_mode"], load_json(REGISTRY_PATH), ROOT
        ), separators=(",", ":")),
        "campaign_symbolic": str(result["campaign_symbolic"]).lower(),
        "unknown_count": len(result["unknown_paths"]),
        "queue_pickup": str(result["queue_pickup"]).lower(),
        "queue_erdos": str(result["queue_erdos"]).lower(),
        "math_publication_sources": json.dumps(result.get("math_publication_sources", []), separators=(",", ":")),
    }
    with open(path, "a", encoding="utf-8") as handle:
        for key, value in values.items():
            handle.write(f"{key}={value}\n")


def validate_control() -> None:
    control = load_json(CONTROL_PATH)
    registry = load_json(REGISTRY_PATH)
    jsonschema.validate(control, load_json(CONTROL_SCHEMA))
    jsonschema.validate(registry, load_json(REGISTRY_SCHEMA))
    contract_test_paths()
    component_manifests()  # Enforce schema, ownership, DAG and shard invariants on every CI run.

    if control.get("control_id") != "MP-POLICY-IMPACT-GATING-001":
        raise ImpactError("policy impact control identity drift")
    if control.get("status") != "ACTIVE_ON_PROTECTED_MERGE":
        raise ImpactError("policy impact control status drift")
    if control["classifier"]["component_manifest_directory"] != "governance/policy_components":
        raise ImpactError("component directory contract drift")
    if control["classifier"]["component_manifest_schema"] != "schemas/policy_component_manifest.schema.json":
        raise ImpactError("component schema contract drift")
    if control["classifier"]["unknown_path_behavior"] != "FULL_FANOUT":
        raise ImpactError("unknown policy path behavior must remain FULL_FANOUT")
    if control["policy_dag"].get("scientific_replay_trigger") != "MATERIAL_CHANGE_OR_EXPLICIT_DISPATCH":
        raise ImpactError("scientific replay trigger must be material or explicit")
    if control["policy_dag"].get("scheduled_campaign_replay") != "REGISTRY_VALIDATION_ONLY":
        raise ImpactError("scheduled campaign replay must be registry-only")
    if tuple(control["policy_dag"]["shards"]) != ALL_SHARDS:
        raise ImpactError("policy shard roster drift")
    if set(registry.get("shards", {})) != set(ALL_SHARDS):
        raise ImpactError("policy shard registry coverage drift")

    formal_registry = formal.load_registry(ROOT)
    fv = control["formal_validation"]
    if fv["registry"] != "governance/formal_validation_registry.json":
        raise ImpactError("formal validation registry identity drift")
    if fv["required_context"] != formal_registry["required_context"]:
        raise ImpactError("formal validation required context drift")
    if fv["protected_sentinel"]["cron"] != formal_registry["sentinels"]["legacy_formal_cron"]:
        raise ImpactError("formal validation sentinel cron drift")
    if fv["protected_sentinel"].get("replay_behavior") != "REGISTRY_ASSURANCE_ONLY":
        raise ImpactError("scheduled formal sentinel must be registry assurance only")
    if fv["protected_sentinel"]["attestation_substitution"] is not False:
        raise ImpactError("protected formal sentinel may not substitute attestation for replay")

    authority = control["authority_boundary"]
    if authority.get("human_steward_exact_head_authorization_required") is not True:
        raise ImpactError("Human Steward exact-head authorization boundary weakened")
    for key in (
        "required_checks_removed_without_equivalent_successor",
        "formal_proof_closure_weakened",
        "formal_semantic_tcb_weakened",
        "bypass_created",
        "emergency_authority_created",
        "direct_protected_push_authorized",
        "human_steward_impersonation_authorized",
    ):
        if authority.get(key) is not False:
            raise ImpactError(f"authority boundary weakened: {key}")
    if any(value is not False for value in control["claim_boundaries"].values()):
        raise ImpactError("claim boundary weakened")


def main() -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="command", required=True)
    classify = sub.add_parser("classify")
    classify.add_argument("--event-path", default=os.environ.get("GITHUB_EVENT_PATH"))
    classify.add_argument("--event-name", default=os.environ.get("GITHUB_EVENT_NAME", "workflow_dispatch"))
    classify.add_argument("--schedule", default=os.environ.get("GCL_EVENT_SCHEDULE"))
    classify.add_argument("--github-output", default=os.environ.get("GITHUB_OUTPUT"))
    sub.add_parser("validate")
    args = parser.parse_args()

    try:
        if args.command == "validate":
            validate_control()
            print("policy impact gating control: valid")
            return 0
        event = json.loads(Path(args.event_path).read_text(encoding="utf-8")) if args.event_path else {}
        transition = None
        if args.event_name == "pull_request":
            transition = verified_pull_request_transition(event["pull_request"])
        elif args.event_name == "merge_group":
            transition = verified_merge_group_transition(event["merge_group"])
        elif args.event_name == "push":
            transition = (str(event.get("before") or ""),
                          str(event.get("after") or os.environ.get("GITHUB_SHA") or ""), "push")
        paths = []
        if transition is not None:
            base, head, mode = transition
            print(f"POLICY_IMPACT_SCOPE_MODE={mode} base={base} candidate={head}")
            paths = git_changed_paths(base, head)
            if paths:
                defects = math_source.check_transition(ROOT, base, head, paths)
                if defects:
                    raise ImpactError(
                        "new mathematical Markdown rendering defects:" + chr(10)
                        + chr(10).join(defects[:50])
                    )
                print("mathematical Markdown source gate: PASS")
            validate_new_test_routing(newly_added_test_paths(base, head))
        result = classify_paths(paths, event_name=args.event_name, schedule=args.schedule)
        result["math_publication_sources"] = selected_pages(paths)
        if result["math_publication_sources"] and "docs" not in result["policy_shards"]:
            result["policy_shards"] = [s for s in ALL_SHARDS if s in set(result["policy_shards"]) | {"docs"}]
        write_output(args.github_output, result)
        print(json.dumps(result, sort_keys=True))
        return 0
    except (
        ImpactError,
        RuntimeError,
        formal.FormalValidationError,
        OSError,
        json.JSONDecodeError,
        jsonschema.ValidationError,
        KeyError,
        ValueError,
    ) as exc:
        print(f"policy impact classification error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
