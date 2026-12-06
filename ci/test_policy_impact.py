#!/usr/bin/env python3
from __future__ import annotations

import copy
import json
import os
import subprocess
import tempfile
from pathlib import Path
from unittest import mock

import policy_impact as impact


def test_verified_effective_merge_scope() -> None:
    """Hostile real-Git divergence: no unrelated main changes in PR scope."""
    with tempfile.TemporaryDirectory() as temporary:
        root = Path(temporary)
        def git(*args: str) -> str:
            result = subprocess.run(
                ["git", "-C", str(root), *args], text=True,
                stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True,
            )
            return result.stdout.strip()

        git("init", "-q", "-b", "main")
        git("config", "user.email", "ci-scope-fixture@example.invalid")
        git("config", "user.name", "CI scope fixture")
        (root / "README.md").write_text("baseline\\n", encoding="utf-8")
        git("add", "README.md")
        git("commit", "-q", "-m", "synthetic baseline")
        git("checkout", "-q", "-b", "feature")
        erdos = "experiments/erdos249_full_series_phase/SYNTHETIC_SCOPE.md"
        (root / "experiments/erdos249_full_series_phase").mkdir(parents=True)
        (root / erdos).write_text("bounded Erdős research\\n", encoding="utf-8")
        git("add", erdos)
        git("commit", "-q", "-m", "actual PR change")
        head = git("rev-parse", "HEAD")
        git("checkout", "-q", "main")
        cmdg = "fixtures/formal/CMDG-NAT-CONCORDANCE-001/CONCURRENT.lean"
        (root / "fixtures/formal/CMDG-NAT-CONCORDANCE-001").mkdir(parents=True)
        (root / cmdg).write_text("-- unrelated protected-main update\\n", encoding="utf-8")
        git("add", cmdg)
        git("commit", "-q", "-m", "unrelated main update")
        base = git("rev-parse", "HEAD")
        git("merge", "-q", "--no-ff", "-m", "GitHub effective merge fixture", "feature")
        effective = git("rev-parse", "HEAD")
        event = {
            "pull_request": {
                "base": {"sha": base},
                "head": {"sha": head},
                "merge_commit_sha": effective,
            },
        }
        # GitHub Actions supplies a real GITHUB_SHA globally; isolate it
        # from this synthetic Git DAG until each explicit forged/stale test.
        with mock.patch.object(impact, "ROOT", root), mock.patch.dict(
            os.environ, {"GITHUB_SHA": ""}
        ):
            # Legacy tree-vs-tree comparison falsely reverses an unrelated
            # protected-main CMDG change, triggering two extra shards.
            legacy = impact.git_changed_paths(base, head)
            assert legacy == [erdos, cmdg], legacy
            assert impact.verified_pull_request_transition(event["pull_request"]) == (
                base, effective, "verified_event_effective_merge"
            )
            selected = impact.changed_paths_from_event("pull_request", event)
            assert selected == [erdos], selected
            assert impact.newly_added_test_paths(base, effective) == []
            # Absent or unverifiable merge: conservative behavior remains.
            missing = {"base": {"sha": base}, "head": {"sha": head}}
            assert impact.verified_pull_request_transition(missing) == (
                base, head, "conservative_missing_effective_merge"
            )
            assert impact.changed_paths_from_event(
                "pull_request", {"pull_request": missing}
            ) == legacy
            forged = dict(event["pull_request"])
            forged["merge_commit_sha"] = head  # one parent, not exact two
            assert impact.verified_pull_request_transition(forged) == (
                base, head, "conservative_invalid_effective_merge"
            )
            assert impact.changed_paths_from_event(
                "pull_request", {"pull_request": forged}
            ) == legacy
            unavailable = dict(event["pull_request"])
            unavailable["merge_commit_sha"] = "f" * 40
            assert impact.changed_paths_from_event(
                "pull_request", {"pull_request": unavailable}
            ) == legacy
            # GitHub may send a stale merge_commit_sha while the action
            # checked out an up-to-date synthetic merge at GITHUB_SHA.
            # Both the checked-out identity and exact two parents are needed.
            with mock.patch.dict(os.environ, {"GITHUB_SHA": effective}):
                assert impact.verified_pull_request_transition(forged) == (
                    base, effective, "verified_workflow_effective_merge"
                )
                assert impact.changed_paths_from_event(
                    "pull_request", {"pull_request": forged}
                ) == [erdos]
                assert impact.verified_pull_request_transition(missing) == (
                    base, effective, "verified_workflow_effective_merge"
                )
            with mock.patch.dict(os.environ, {"GITHUB_SHA": head}):
                assert impact.verified_pull_request_transition(forged) == (
                    base, head, "conservative_invalid_effective_merge"
                )

        # The real versioned research manifest owns the scoped file.
        routed = impact.classify_paths(selected, event_name="pull_request")
        assert routed["policy_shards"] == [
            "core", "contracts", "docs", "repository-regression"
        ]
        assert routed["unknown_paths"] == []
        legacy_routed = impact.classify_paths(legacy, event_name="pull_request")
        assert legacy_routed["policy_shards"] == [
            "core", "fixtures", "cmdg", "contracts", "docs", "repository-regression"
        ]
        # The exact merge-group delta is identical to the verified PR
        # effective merge, even though protected main moved independently.
        with mock.patch.object(impact, "ROOT", root), mock.patch.dict(
            os.environ, {"GITHUB_SHA": effective}
        ):
            group = {"base_sha": base, "head_sha": effective}
            assert impact.verified_merge_group_transition(group) == (
                base, effective, "verified_merge_group"
            )
            assert impact.changed_paths_from_event("merge_group", {"merge_group": group}) == [erdos]
            for invalid in ({}, {"base_sha": base, "head_sha": head},
                            {"base_sha": "f" * 40, "head_sha": effective},
                            {"base_sha": effective, "head_sha": effective},
                            {"base_sha": "main", "head_sha": effective}):
                try:
                    impact.verified_merge_group_transition(invalid)
                except impact.ImpactError:
                    pass
                else:
                    raise AssertionError(f"unbound merge-group event accepted: {invalid}")
            with mock.patch.dict(os.environ, {"GITHUB_SHA": head}):
                try:
                    impact.verified_merge_group_transition(group)
                except impact.ImpactError:
                    pass
                else:
                    raise AssertionError("stale workflow SHA accepted")
            # Rename a material source to an unrelated path: both the removed
            # formal input and the new path must be routed, never just one.
            renamed = "docs/concurrent.md"
            (root / "docs").mkdir(exist_ok=True)
            git("mv", cmdg, renamed)
            git("commit", "-q", "-m", "rename hostile fixture")
            renamed_head = git("rev-parse", "HEAD")
            assert impact.git_changed_paths(effective, renamed_head) == sorted([cmdg, renamed])
        assert impact.classify_paths(selected, event_name="merge_group")[
            "policy_shards"
        ] == routed["policy_shards"]
        assert impact.classify_paths(["ci/policy_impact.py"], event_name="pull_request")[
            "policy_shards"
        ] == [shard for shard in impact.ALL_SHARDS if shard != "oz"]


def main() -> int:
    impact.validate_control()
    test_verified_effective_merge_scope()

    docs = impact.classify_paths(["docs/governance/example.md"])
    assert docs["policy_shards"] == ["core", "docs"]
    template = impact.classify_paths(["overrides/partials/tabs.html"])
    assert template["policy_shards"] == ["core", "docs"]
    assert not template["unknown_paths"]

    # A receipt-only merge must NOT be treated as a non-publishing change.
    # Otherwise 25-article batches cannot finish themselves.
    for receipt_path in (
        "governance/erdos_compendium/publication_parity/COVERAGE.json",
        "governance/erdos_compendium/publication_parity/receipts/verified.json",
    ):
        receipt = impact.classify_paths([receipt_path], event_name="push")
        assert receipt["policy_shards"] == ["core", "contracts", "docs"]
        assert not receipt["unknown_paths"]

    non_parity = impact.classify_paths(["governance/other/ordinary_evidence.json"], event_name="push")
    assert non_parity["policy_shards"] == ["core", "contracts", "docs"]

    # Every protected main push must supply the exact-run Pages artifact.
    # This source-only CM5 merge previously passed policy but triggered an
    # impossible Pages deployment (missing validated-site).
    cm5_source = ["fixtures/formal/CMDG-NAT-CONCORDANCE-001/CMDGCondensedCM4P3DerivedCM5R0GSProductCompactSupport.lean"]
    cm5_push = impact.classify_paths(cm5_source, event_name="push")
    assert cm5_push["policy_shards"] == ["core", "fixtures", "cmdg", "docs"]
    assert not cm5_push["unknown_paths"]
    cm5_pr = impact.classify_paths(cm5_source, event_name="pull_request")
    assert cm5_pr["policy_shards"] == ["core", "fixtures", "cmdg"]
    assert not cm5_pr["unknown_paths"]

    handoff = impact.classify_paths(["handoffs/GHOS-ESTATE-ROLLOUT-001/PHASE1/HANDOFF.md"])
    assert handoff["policy_shards"] == ["core", "administrative", "campaigns", "docs"]
    assert not handoff["unknown_paths"]

    cmdg = impact.classify_paths(["fixtures/cmdg/extractor_001/log_gcd.json"])
    assert "fixtures" in cmdg["policy_shards"]
    assert "cmdg" in cmdg["policy_shards"]
    assert "repository-regression" not in cmdg["policy_shards"]

    oz = impact.classify_paths(["tests/test_oz_rt_bz_t3.py"])
    assert oz["policy_shards"] == ["core", "oz"]
    assert not oz["unknown_paths"]

    fixture_test = impact.classify_paths(["tests/test_ns_wp06_halting_gate_fixture.py"])
    assert fixture_test["policy_shards"] == ["core", "fixtures"]
    assert not fixture_test["unknown_paths"]

    contract_test = impact.classify_paths(["tests/test_documentary_visual_pedagogy.py"])
    assert contract_test["policy_shards"] == ["core", "contracts", "docs"]
    assert not contract_test["unknown_paths"]

    # OAI26 documentary edits use the bounded publication/regression lanes.
    # An exact compendium-test path must not trigger unrelated CMDG/OZ.
    oai26_test = impact.classify_paths(["tests/test_oai26_compendium.py"])
    assert oai26_test["policy_shards"] == ["core", "docs", "repository-regression"]
    assert not oai26_test["unknown_paths"]
    oai26_pr = impact.classify_paths([
        "governance/oai26_documentary/editorial/094.md",
        "tests/test_oai26_compendium.py",
    ])
    assert oai26_pr["policy_shards"] == ["core", "contracts", "docs", "repository-regression"]
    assert not oai26_pr["unknown_paths"]
    # Preserve conservative treatment for other, unregistered test modules.

    # Fresh manifests are discovered without editing the central classifier.
    # A producer change must activate every declared downstream consumer.
    hypothetical = {
        "shared": {
            "shards": ["contracts"],
            "depends_on": [],
            "paths": {"exact": ["governance/shared/engine.json"], "prefixes": [], "test_prefixes": []},
        },
        "next_programme": {
            "shards": ["docs", "repository-regression"],
            "depends_on": ["shared"],
            "paths": {"exact": [], "prefixes": ["governance/next_programme/"], "test_prefixes": ["tests/test_next_programme_"]},
        },
    }
    shards, owned = impact.declarative_impacts(["tests/test_next_programme_unit.py"], hypothetical)
    assert shards == {"docs", "repository-regression"}
    assert owned == {"tests/test_next_programme_unit.py"}
    shards, owned = impact.declarative_impacts(["governance/shared/engine.json"], hypothetical)
    assert shards == {"contracts", "docs", "repository-regression"}
    assert owned == {"governance/shared/engine.json"}
    # Unknown programmes cannot acquire implicit ownership or be skipped.
    assert impact.declarative_impacts(["tests/test_other_programme_x.py"], hypothetical) == (set(), set())
    ambiguous = copy.deepcopy(hypothetical)
    ambiguous["other"] = {
        "shards": ["oz"], "depends_on": [],
        "paths": {"exact": [], "prefixes": [], "test_prefixes": ["tests/test_next_programme_"]},
    }
    try:
        impact.declarative_impacts(["tests/test_next_programme_x.py"], ambiguous)
    except impact.ImpactError as exc:
        assert "ambiguous component owner" in str(exc)
    else:
        raise AssertionError("ambiguous test ownership admitted")

    manifest_schema = impact.load_json(impact.COMPONENT_SCHEMA)
    with tempfile.TemporaryDirectory() as td:
        directory = Path(td)
        def manifest(name, *, deps=(), prefix=None):
            return {
                "schema_version": "1.0.0", "component_id": name,
                "owner": "Synthetic independent research component",
                "shards": ["docs"], "depends_on": list(deps),
                "paths": {"exact": [], "prefixes": [prefix or f"governance/{name}/"], "test_prefixes": []},
            }
        (directory / "alpha.json").write_text(json.dumps(manifest("alpha")), encoding="utf-8")
        with mock.patch.object(impact, "COMPONENT_DIR", directory):
            discovered = impact.component_manifests()
            assert list(discovered) == ["alpha"]
            assert not impact.declarative_impacts(["governance/alpha/spec.json"])[0] - {"docs"}
            (directory / "beta.json").write_text(json.dumps(manifest("beta", deps=("alpha",))), encoding="utf-8")
            assert impact.declarative_impacts(["governance/alpha/spec.json"])[0] == {"docs"}
            (directory / "alpha.json").write_text(json.dumps(manifest("alpha", deps=("beta",))), encoding="utf-8")
            try:
                impact.component_manifests()
            except impact.ImpactError as exc:
                assert "dependency cycle" in str(exc)
            else:
                raise AssertionError("dependency cycle admitted")
            (directory / "beta.json").unlink()
            try:
                impact.component_manifests()
            except impact.ImpactError as exc:
                assert "missing component dependency" in str(exc)
            else:
                raise AssertionError("unbound dependency admitted")
            (directory / "alpha.json").write_text(json.dumps(manifest("alpha", prefix="ci/")), encoding="utf-8")
            try:
                impact.component_manifests()
            except impact.ImpactError as exc:
                assert "control-plane path" in str(exc)
            else:
                raise AssertionError("component captured control plane")
            (directory / "alpha.json").write_text(json.dumps(manifest("alpha", prefix="governance/alpha/")), encoding="utf-8")
            malformed = manifest("alpha")
            malformed["shards"] = ["invented-shard"]
            (directory / "alpha.json").write_text(json.dumps(malformed), encoding="utf-8")
            try:
                impact.component_manifests()
            except impact.ImpactError as exc:
                assert "unknown shard" in str(exc)
            else:
                raise AssertionError("undefined shard admitted")
    assert manifest_schema["title"] == "MATH-PROGRAMME declarative CI component"

    declarative_oai = impact.classify_paths([
        "governance/oai26_documentary/editorial/092.md",
        "tests/test_oai26_compendium.py",
    ])
    assert declarative_oai["policy_shards"] == ["core", "contracts", "docs", "repository-regression"]
    assert declarative_oai["unknown_paths"] == []

    # Non-test component ownership must count as a recognized route.
    # The exact Lean source is otherwise falsely classified as unknown.
    lean_source = "research/erdos-41-density/MovingPrefixTransport.lean"
    note = "research/erdos-41-density/MOVING_PREFIX_TRANSPORT.md"
    for event in ("pull_request", "merge_group", "push"):
        routed = impact.classify_paths([lean_source, note], event_name=event)
        assert routed["policy_shards"] == ["core", "docs", "repository-regression"]
        assert routed["unknown_paths"] == []
        assert not routed["queue_pickup"] and not routed["queue_erdos"]
        hostile = impact.classify_paths([lean_source, "unregistered-domain/unknown.lean"], event_name=event)
        assert hostile["policy_shards"] == [shard for shard in impact.ALL_SHARDS if shard != "oz"]
        assert hostile["unknown_paths"] == ["unregistered-domain/unknown.lean"]
        assert hostile["queue_pickup"] and hostile["queue_erdos"]
        control = impact.classify_paths([lean_source, "ci/policy_impact.py"], event_name=event)
        assert control["policy_shards"] == [shard for shard in impact.ALL_SHARDS if shard != "oz"]
    # Exact transition guard: unknown *new* Python test modules cannot enter
    # protected source unnoticed merely by falling back to full fanout.
    impact.validate_new_test_routing(["tests/test_oai26_compendium.py"])
    impact.validate_new_test_routing(["tests/test_cmdg_example.py"])
    impact.validate_new_test_routing(["tests/test_documentary_visual_pedagogy.py"])
    try:
        impact.validate_new_test_routing(["tests/test_new_unclassified_research.py"])
    except impact.ImpactError as exc:
        assert "missing policy impact route" in str(exc)
    else:
        raise AssertionError("new unregistered Python test accepted")
    # A newly added path is detected using Git's A-only exact-head diff.
    with mock.patch.object(impact.subprocess, "run") as run:
        run.return_value.returncode = 0
        run.return_value.stdout = bytes([0]).join([b"tests/test_new_unclassified_research.py", b"tests/helper.txt", b""])
        added = impact.newly_added_test_paths("a" * 40, "b" * 40)
        assert added == ["tests/test_new_unclassified_research.py"]
        assert "--diff-filter=A" in run.call_args.args[0]
        assert "--no-renames" in run.call_args.args[0] and "-z" in run.call_args.args[0]
        assert run.call_args.args[0][-4:] == ["a" * 40, "b" * 40, "--", "tests/"]
        run.return_value.stdout = b"tests/test_truncated.py"
        try:
            impact.newly_added_test_paths("a" * 40, "b" * 40)
        except impact.ImpactError:
            pass
        else:
            raise AssertionError("truncated diff accepted")
    # Existing unclassified paths retain the original conservative fallback.

    unknown_test = impact.classify_paths(["tests/test_new_unclassified_research.py"])
    assert unknown_test["policy_shards"] == [shard for shard in impact.ALL_SHARDS if shard != "oz"]
    assert unknown_test["unknown_paths"] == ["tests/test_new_unclassified_research.py"]

    req = impact.classify_paths(["requirements/policy.txt"])
    assert req["policy_shards"] == ["core", "contracts"]

    admin = impact.classify_paths(["ci/administrative_autonomy_runtime.py"])
    assert admin["policy_shards"] == ["core", "administrative"]

    release_trust = impact.classify_paths([
        "ci/release_trust_admin.py",
        "governance/release_trust_admin_contract.json",
        "tests/test_intellect_profile_admin.py",
    ])
    assert release_trust["policy_shards"] == ["core", "administrative", "contracts"]
    assert not release_trust["unknown_paths"]

    runner_control = impact.classify_paths(["ci/run_unittest_modules.py", "ci/run_policy_shard.py"])
    assert runner_control["policy_shards"] == ["core", "contracts"]
    assert not runner_control["unknown_paths"]

    classifier_control = impact.classify_paths(["ci/policy_impact.py", "ci/test_policy_impact.py"])
    assert classifier_control["policy_shards"] == [shard for shard in impact.ALL_SHARDS if shard != "oz"]
    assert not classifier_control["unknown_paths"]

    formal_control = impact.classify_paths(["ci/formal_validation.py"])
    assert formal_control["policy_shards"] == [shard for shard in impact.ALL_SHARDS if shard != "oz"]

    visual = impact.classify_paths(["tools/render_visual_pedagogy_batch3_svg_candidates.py"])
    assert visual["policy_shards"] == ["core", "contracts", "docs"]
    assert "repository-regression" not in visual["policy_shards"]
    assert not visual["unknown_paths"]

    full = impact.classify_paths([".github/workflows/ci.yml"])
    assert full["policy_shards"] == [shard for shard in impact.ALL_SHARDS if shard != "oz"]

    unknown = impact.classify_paths(["brand-new-policy-domain/data.bin"])
    assert unknown["policy_shards"] == [shard for shard in impact.ALL_SHARDS if shard != "oz"]
    assert unknown["unknown_paths"]

    assert impact.normalize_paths(["./docs/x.md"]) == ["docs/x.md"]
    for unsafe in ("../escape", "/absolute", "a/../escape", ".."):
        try:
            impact.normalize_paths([unsafe])
        except impact.ImpactError:
            pass
        else:
            raise AssertionError(f"unsafe changed path accepted: {unsafe}")

    control = impact.load_json(impact.CONTROL_PATH)
    sentinel = impact.classify_paths(
        [], event_name="schedule", schedule=control["policy_dag"]["full_policy_sentinel_cron"]
    )
    assert sentinel["event_mode"] == "scheduled_policy_assurance"
    assert sentinel["policy_shards"] == [shard for shard in impact.ALL_SHARDS if shard != "oz"]

    unknown_schedule = impact.classify_paths([], event_name="schedule", schedule="17 */6 * * *")
    assert unknown_schedule["event_mode"] == "unknown_schedule"
    assert unknown_schedule["policy_shards"] == [shard for shard in impact.ALL_SHARDS if shard != "oz"]

    manual = impact.classify_paths([], event_name="workflow_dispatch")
    assert manual["event_mode"] == "manual_full"
    assert manual["policy_shards"] == list(impact.ALL_SHARDS)

    assert not sentinel["campaign_symbolic"]
    assert not unknown_schedule["campaign_symbolic"]
    for event in ("pull_request", "merge_group", "push"):
        for paths in (
            ["ci/policy_impact.py"],
            ["docs/erdos/0001.md"],
            ["campaigns/birch_swinnerton_dyer/README.md"],
            ["unregistered-domain/unknown.bin"],
        ):
            routed = impact.classify_paths(paths, event_name=event)
            assert "oz" not in routed["policy_shards"], routed
            assert not routed["campaign_symbolic"], routed
        routed = impact.classify_paths(["tests/test_oz_rt_bz_t3_011_g.py"], event_name=event)
        assert "oz" in routed["policy_shards"] and routed["campaign_symbolic"]
        routed = impact.classify_paths(["campaigns/odd_zeta/OZ_RT_BZ_T3_010/t3_011_g.py"], event_name=event)
        assert "campaigns" in routed["policy_shards"] and routed["campaign_symbolic"]
        assert "oz" not in routed["policy_shards"]
        routed = impact.classify_paths(["requirements/oz_source_revision_delta.txt"], event_name=event)
        assert "oz" in routed["policy_shards"] and routed["campaign_symbolic"]
    # A verified empty delta is distinct from a missing/malformed event:
    # the latter is rejected before classification.
    merge_group = impact.classify_paths([], event_name="merge_group")
    assert merge_group["event_mode"] == "merge_group_transition"
    assert merge_group["policy_shards"] == ["core"]
    assert not merge_group["queue_pickup"] and not merge_group["queue_erdos"]
    for event in ("pull_request", "merge_group", "push"):
        agents = impact.classify_paths(["AGENTS.md"], event_name=event)
        assert agents["policy_shards"] == ["core", "docs"]
        assert agents["queue_pickup"] and not agents["queue_erdos"]
        doc = impact.classify_paths(["docs/governance/example.md"], event_name=event)
        assert not doc["queue_pickup"] and not doc["queue_erdos"]
        erdos = impact.classify_paths(["governance/erdos_compendium/EDITORIAL_ADMISSIONS.json"], event_name=event)
        assert not erdos["queue_pickup"] and erdos["queue_erdos"]
        roster = impact.classify_paths(["governance/erdos_catalogue/ROLLING_RESEARCH_024.json"], event_name=event)
        assert roster["queue_pickup"] and roster["queue_erdos"]
        for paths in (["unknown-domain/file.bin"], ["ci/policy_impact.py"]):
            full = impact.classify_paths(paths, event_name=event)
            assert full["policy_shards"] == [shard for shard in impact.ALL_SHARDS if shard != "oz"]
            assert full["queue_pickup"] and full["queue_erdos"]
    for full in (sentinel, unknown_schedule, manual):
        assert full["queue_pickup"] and full["queue_erdos"]
    assert "test_erdos_catalogue_queue_projection.py" in impact.load_json(
        impact.REGISTRY_PATH
    )["execution"]["repository_regression_exclusions"]["patterns"]

    pushed = impact.classify_paths(["docs/governance/example.md"], event_name="push")
    assert pushed["policy_shards"] == ["core", "docs"]

    original_loader = impact.load_json
    protected_control = original_loader(impact.CONTROL_PATH)
    protected_registry = original_loader(impact.REGISTRY_PATH)
    mutations = []

    mutated = copy.deepcopy(protected_control)
    mutated["classifier"]["unknown_path_behavior"] = "IGNORE"
    mutations.append(mutated)

    mutated = copy.deepcopy(protected_control)
    mutated["formal_validation"]["required_context"] = "campaign-specific-context"
    mutations.append(mutated)

    mutated = copy.deepcopy(protected_control)
    mutated["formal_validation"]["protected_sentinel"]["attestation_substitution"] = True
    mutations.append(mutated)

    mutated = copy.deepcopy(protected_control)
    mutated["authority_boundary"]["required_checks_removed_without_equivalent_successor"] = True
    mutations.append(mutated)

    mutated = copy.deepcopy(protected_control)
    mutated["claim_boundaries"]["mathematical_authority_created"] = True
    mutations.append(mutated)

    for candidate in mutations:
        def loader(path, candidate=candidate):
            if path == impact.CONTROL_PATH:
                return candidate
            if path == impact.REGISTRY_PATH:
                return protected_registry
            if path == impact.CONTROL_SCHEMA:
                return original_loader(path)
            if path == impact.REGISTRY_SCHEMA:
                return original_loader(path)
            return original_loader(path)

        impact.load_json = loader
        try:
            impact.validate_control()
        except (impact.ImpactError, impact.jsonschema.ValidationError):
            pass
        else:
            raise AssertionError("unsafe policy-impact control mutation was accepted")
        finally:
            impact.load_json = original_loader

    print("policy impact gating rejection tests passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
