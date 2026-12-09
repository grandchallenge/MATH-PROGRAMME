from pathlib import Path
import unittest
from unittest.mock import patch

from ci.external_intake_evidence_admission import (
    ControllerError,
    merge_protected,
    protected_readback,
    run,
    validate_pr_binding,
)


class FakeGithub:
    def __init__(self):
        self.calls = []

    def request(self, method, path, payload=None):
        self.calls.append((method, path, payload))
        if method == "GET" and path.endswith(
            "/git/ref/heads/intake/erdos-593-r1-ia-001"
        ):
            return {
                "object": {
                    "sha": "d041809826dfb92a4baf15607e62d6b7b65d9ee3"
                }
            }
        if method == "GET" and path == "/repos/grandchallenge/MATHSOLVE/pulls/919/reviews?per_page=100":
            return [
                {
                    "user": {"login": "gcl-council-clerk[bot]"},
                    "state": "APPROVED",
                    "commit_id": "d041809826dfb92a4baf15607e62d6b7b65d9ee3",
                }
            ]
        if method == "PUT" and path == "/repos/grandchallenge/MATHSOLVE/pulls/919/merge":
            return {"merged": True, "sha": "a" * 40, "message": "Pull Request successfully merged"}
        raise AssertionError((method, path, payload))


def candidate():
    return {
        "campaign": "ERDOS-OPEN-RECON",
        "dispatch_id": "ERDOS-593-R1-IA-001",
        "branch": "intake/erdos-593-r1-ia-001",
    }


def pull_request(**updates):
    value = {
        "number": 919,
        "node_id": "PR_node_919",
        "state": "open",
        "draft": False,
        "mergeable": True,
        "title": "ERDOS-OPEN intake: ERDOS-593-R1-IA-001",
        "user": {"login": "gcl-release-trust[bot]"},
        "base": {"ref": "main"},
        "head": {
            "ref": "intake/erdos-593-r1-ia-001",
            "sha": "d041809826dfb92a4baf15607e62d6b7b65d9ee3",
        },
    }
    value.update(updates)
    return value


class ExternalIntakeEvidenceAdmissionTests(unittest.TestCase):
    def test_exact_release_trust_pr_binding_is_accepted(self):
        gh = FakeGithub()
        result = validate_pr_binding(gh, candidate(), pull_request())
        self.assertEqual(result["pr_number"], 919)
        self.assertEqual(
            result["head_sha"],
            "d041809826dfb92a4baf15607e62d6b7b65d9ee3",
        )
        self.assertEqual(result["author"], "gcl-release-trust[bot]")

    def test_non_release_trust_author_is_rejected(self):
        gh = FakeGithub()
        with self.assertRaisesRegex(ControllerError, "author mismatch"):
            validate_pr_binding(
                gh,
                candidate(),
                pull_request(user={"login": "untrusted-user"}),
            )

    def test_head_sha_must_match_live_branch(self):
        gh = FakeGithub()
        with self.assertRaisesRegex(ControllerError, "head moved"):
            validate_pr_binding(
                gh,
                candidate(),
                pull_request(
                    head={
                        "ref": "intake/erdos-593-r1-ia-001",
                        "sha": "0" * 40,
                    }
                ),
            )

    def test_non_main_base_is_rejected(self):
        gh = FakeGithub()
        with self.assertRaisesRegex(ControllerError, "base is not main"):
            validate_pr_binding(
                gh,
                candidate(),
                pull_request(base={"ref": "other"}),
            )


    def test_raw_evidence_admission_needs_no_generic_clerk_review(self):
        """Routine receipt preservation runs after exact candidate validation.

        A previous per-PR Clerk requirement was contrary to the already
        binding MP-STREAMLINED-EXECUTION-001 administrative execution policy.
        """
        gh = FakeGithub()
        with (
            patch.dict("os.environ", {
                "MATHSOLVE_INTAKE_PR_TOKEN": "read-token",
                "MATHSOLVE_EVIDENCE_MERGE_TOKEN": "merge-token",
            }),
            patch("ci.external_intake_evidence_admission.Github", return_value=gh),
            patch(
                "ci.external_intake_evidence_admission.list_open_intake_pr_branches",
                return_value=["intake/erdos-593-r1-ia-001"],
            ),
            patch(
                "ci.external_intake_evidence_admission.find_open_pr",
                return_value={"number": 919},
            ),
            patch(
                "ci.external_intake_evidence_admission.validate_candidate",
                return_value={
                    "state": "OPEN_PR_EXISTS",
                    "campaign": "ERDOS-OPEN-RECON",
                    "dispatch_id": "ERDOS-593-R1-IA-001",
                },
            ),
            patch(
                "ci.external_intake_evidence_admission.validate_pr_binding",
                return_value={
                    "pr_number": 919,
                    "head_sha": "d041809826dfb92a4baf15607e62d6b7b65d9ee3",
                },
            ),
        ):
            old_request = gh.request
            def request(method, path, payload=None):
                if method == "GET" and path.endswith("/pulls/919"):
                    return pull_request()
                return old_request(method, path, payload)
            gh.request = request
            report = run(False)
        self.assertEqual(report["errors"], [])
        self.assertEqual(len(report["candidates"]), 1)
        self.assertEqual(report["candidates"][0]["state"], "VALIDATED_FOR_PROTECTED_MERGE")
        self.assertEqual(report["candidates"][0]["routine_independent_review"], "NOT_REQUIRED")
        self.assertNotIn(
            "/pulls/919/reviews?per_page=100",
            [path for _, path, _ in gh.calls],
        )

    def test_protected_readback_binds_both_blobs_and_exact_head(self):
        item = dict(candidate(), raw_path="raw.md", receipt_path="receipt.json",
                    raw_blob_sha="b"*40, receipt_blob_sha="c"*40)
        binding = dict(pr_number=919, head_sha="d"*40)
        gh = FakeGithub()
        pr = {"merged":True, "head":{"sha":"d"*40}, "base":{"ref":"main"}, "merge_commit_sha":"a"*40}
        with patch.object(gh, "request", side_effect=[pr, {"sha":"e"*40}]), patch(
            "ci.external_intake_evidence_admission.fetch_text",
            side_effect=[("", "b"*40),("", "b"*40),("", "c"*40),("", "c"*40)]
        ) as fetch:
            result = protected_readback(gh, item, binding)
            self.assertEqual(result["state"], "PROTECTED_READBACK_PASS")
            self.assertEqual([x.args[2] for x in fetch.call_args_list], ["a"*40,"e"*40,"a"*40,"e"*40])
        with patch.object(gh, "request", return_value=dict(pr, head={"sha":"0"*40})):
            with self.assertRaisesRegex(ControllerError,"identity drift"):
                protected_readback(gh,item,binding)
        with patch.object(gh, "request", side_effect=[pr,{"sha":"e"*40}]), patch(
            "ci.external_intake_evidence_admission.fetch_text",return_value=("", "0"*40)
        ):
            with self.assertRaisesRegex(ControllerError,"blob drift"):
                protected_readback(gh,item,binding)

    def test_pending_protection_does_not_attempt_merge(self):
        item = dict(candidate(), state="OPEN_PR_EXISTS")
        h = "d041809826dfb92a4baf15607e62d6b7b65d9ee3"
        gh = FakeGithub()
        with (patch.dict("os.environ", {"MATHSOLVE_INTAKE_PR_TOKEN":"r","MATHSOLVE_EVIDENCE_MERGE_TOKEN":"m"}),
              patch("ci.external_intake_evidence_admission.Github",return_value=gh),
              patch("ci.external_intake_evidence_admission.list_open_intake_pr_branches",return_value=[item["branch"]]),
              patch("ci.external_intake_evidence_admission.find_open_pr",return_value={"number":919}),
              patch("ci.external_intake_evidence_admission.validate_candidate",return_value=item),
              patch("ci.external_intake_evidence_admission.branch_head_sha",return_value=h),
              patch("ci.external_intake_evidence_admission.validate_pr_binding",return_value={"pr_number":919,"head_sha":h}),
              patch.object(gh,"request",return_value=pull_request(mergeable_state="blocked")),
              patch("ci.external_intake_evidence_admission.merge_protected") as merge):
            report=run(True)
            self.assertEqual(report["pending"][0]["state"],"NATIVE_PROTECTION_PENDING")
            self.assertEqual(report["protected_merges"],[])
            merge.assert_not_called()
            # If another actor closes the pending PR, do not report it cleared.
            with patch("ci.external_intake_evidence_admission.list_open_intake_pr_branches",return_value=[]):
                r=run(True,previous=report["pending"])
                self.assertEqual(len(r["errors"]),1)
                self.assertEqual(r["protected_merges"],[])

    def test_ambiguous_merge_response_requires_exact_readback(self):
        item=dict(candidate(),state="OPEN_PR_EXISTS",raw_path="raw.md",receipt_path="receipt.json",
                  raw_blob_sha="b"*40,receipt_blob_sha="c"*40)
        h="d041809826dfb92a4baf15607e62d6b7b65d9ee3"
        gh=FakeGithub()
        with (patch.dict("os.environ",{"MATHSOLVE_INTAKE_PR_TOKEN":"r","MATHSOLVE_EVIDENCE_MERGE_TOKEN":"m"}),
              patch("ci.external_intake_evidence_admission.Github",return_value=gh),
              patch("ci.external_intake_evidence_admission.list_open_intake_pr_branches",return_value=[item["branch"]]),
              patch("ci.external_intake_evidence_admission.find_open_pr",return_value={"number":919}),
              patch("ci.external_intake_evidence_admission.validate_candidate",return_value=item),
              patch("ci.external_intake_evidence_admission.branch_head_sha",return_value=h),
              patch("ci.external_intake_evidence_admission.validate_pr_binding",return_value={"pr_number":919,"head_sha":h}),
              patch.object(gh,"request",side_effect=[pull_request(mergeable_state="clean"),{"merged":True}]),
              patch("ci.external_intake_evidence_admission.merge_protected",side_effect=ControllerError("response lost")) as merge,
              patch("ci.external_intake_evidence_admission.protected_readback",return_value={"state":"PROTECTED_READBACK_PASS"}) as readback):
            r=run(True)
            self.assertEqual(r["protected_merges"],[{"state":"PROTECTED_READBACK_PASS"}])
            merge.assert_called_once()
            readback.assert_called_once()

    def test_admission_script_has_only_the_exact_merge_write_surface(self):
        """Guard the bounded contents-write credential against direct API writes."""
        source = Path("ci/external_intake_evidence_admission.py").read_text(
            encoding="utf-8"
        )
        self.assertEqual(source.count('"PUT"'), 1)
        self.assertIn(
            'f"/repos/{OWNER}/{REPO}/pulls/{pr_number}/merge"',
            source,
        )
        for forbidden in (
            '"POST"',
            '"PATCH"',
            '"DELETE"',
            '"/contents/',
            '"/git/refs/',
            '"/git/commits',
            '"/git/trees',
            '"/git/blobs',
        ):
            with self.subTest(forbidden=forbidden):
                self.assertNotIn(forbidden, source)

    def test_protected_merge_is_expected_head_locked_and_squash_only(self):
        gh = FakeGithub()
        result = merge_protected(
            gh,
            919,
            "d041809826dfb92a4baf15607e62d6b7b65d9ee3",
            "ERDOS-593-R1-IA-001",
        )
        self.assertTrue(result["merged"])
        method, path, payload = gh.calls[-1]
        self.assertEqual(
            (method, path),
            ("PUT", "/repos/grandchallenge/MATHSOLVE/pulls/919/merge"),
        )
        self.assertEqual(
            payload["sha"],
            "d041809826dfb92a4baf15607e62d6b7b65d9ee3",
        )
        self.assertEqual(payload["merge_method"], "squash")
        self.assertNotIn("admin", str(payload).lower())


class WakeAdapterTests(unittest.TestCase):
    def test_no_backlog_never_dispatches(self):
        from ci import external_intake_wake as w
        from tempfile import TemporaryDirectory
        with TemporaryDirectory() as d, patch.object(w,"observe",return_value={"actionable":[],"pending":[],"errors":[]}), patch.object(w,"runs",return_value=[]), patch.object(w.subprocess,"run") as submit:
            r=w.wake(None,Path(d)/"journal.json",True)
            self.assertEqual(r["status"],"NO_ACTIONABLE_BACKLOG")
            submit.assert_not_called()
    def test_exact_wake_and_no_duplicate(self):
        from ci import external_intake_wake as w
        from tempfile import TemporaryDirectory
        from types import SimpleNamespace
        item={"branch":"intake/control","head":"a"*40,"state":"PR_REQUIRED"}
        obj={"actionable":[item],"pending":[],"errors":[]}
        gh=FakeGithub()
        actual={"id":321,"event":"workflow_dispatch","head_branch":"main","path":".github/workflows/"+w.WORKFLOW,"actor":{"login":"operator"},"status":"completed"}
        with TemporaryDirectory() as d, patch.object(w,"observe",return_value=obj), patch.object(w,"runs",return_value=[]), patch.object(gh,"request",side_effect=[{"login":"operator"},actual]), patch.object(w.subprocess,"run",return_value=SimpleNamespace(returncode=0,stdout="https://github.com/grandchallenge/MATH-PROGRAMME/actions/runs/321")) as submit:
            path=Path(d)/"journal.json"
            self.assertEqual(w.wake(gh,path,True)["status"],"CONTROLLER_WAKE_OBSERVED")
            self.assertEqual(w.wake(gh,path,True)["status"],"UNCHANGED_BACKLOG_AFTER_WAKE")
            submit.assert_called_once()
    def test_unobserved_wake_not_replayed(self):
        from ci import external_intake_wake as w
        from tempfile import TemporaryDirectory
        from types import SimpleNamespace
        gh=FakeGithub();obj={"actionable":[{"branch":"intake/control"}],"pending":[],"errors":[]}
        with TemporaryDirectory() as d, patch.object(w,"observe",return_value=obj), patch.object(w,"runs",return_value=[]), patch.object(gh,"request",return_value={"login":"operator"}), patch.object(w.subprocess,"run",return_value=SimpleNamespace(returncode=1,stdout="")) as submit:
            path=Path(d)/"journal.json"
            self.assertEqual(w.wake(gh,path,True)["status"],"WAKE_EFFECT_UNRESOLVED")
            self.assertEqual(w.wake(gh,path,True)["status"],"WAKE_EFFECT_UNRESOLVED")
            submit.assert_called_once()
    def test_active_controller_coalesces_wake(self):
        from ci import external_intake_wake as w
        from tempfile import TemporaryDirectory
        with TemporaryDirectory() as d, patch.object(w,"observe",return_value={"actionable":[{"branch":"intake/control"}],"pending":[],"errors":[]}), patch.object(w,"runs",return_value=[{"id":9,"status":"in_progress"}]), patch.object(w.subprocess,"run") as submit:
            self.assertEqual(w.wake(None,Path(d)/"journal.json",True)["status"],"CONTROLLER_ACTIVE")
            submit.assert_not_called()

if __name__ == "__main__":
    unittest.main()
