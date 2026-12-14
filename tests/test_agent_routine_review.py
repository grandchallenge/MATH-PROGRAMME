from __future__ import annotations

import copy
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ci"))
from agent_routine_review import (  # noqa: E402
    APP_REVIEWER, REMOVE_EXACTLY, REQUIRED_HEAD_CONTEXTS, REPOSITORY,
    RoutineReviewError, candidate_number, eligible_image_removal,
    removed_patch_text, required_contexts_green,
    specialist_domain_for_file_manifest,
)


class GitHubHTTPFailureTests(unittest.TestCase):
    def test_provider_failure_evidence_is_classified_without_retry_or_raw_data(self):
        import io
        import json
        from email.message import Message
        from urllib.error import HTTPError
        from unittest.mock import patch
        import agent_routine_review as a

        cases = (
            (403, "API rate limit exceeded", {"X-RateLimit-Remaining": "0",
                "X-RateLimit-Reset": "1797289200"}, "primary_rate_limit"),
            (403, "You have exceeded a secondary rate limit", {"Retry-After": "60"},
                "secondary_rate_limit"),
            (403, "Resource not accessible by integration",
                {"X-Accepted-GitHub-Permissions": "pull_requests=read"},
                "insufficient_permissions"),
            (403, "Resource not accessible by integration",
                {"X-RateLimit-Remaining": "0"}, "conflicting_provider_evidence"),
            (403, "API rate limit exceeded", {}, "rate_limit_unspecified"),
            (403, "Forbidden secret-body", {}, "forbidden_unclassified"),
            (403, "Forbidden", {"Retry-After": "secret-header"},
                "forbidden_unclassified"),
            (429, "Slow down", {"Retry-After": "10"}, "throttling_unspecified"),
            (401, "Bad credentials", {}, "authentication_failed"),
            (500, "secret-body", {}, "http_error"),
        )
        for status, message, values, expected in cases:
            with self.subTest(status=status, expected=expected):
                headers = Message()
                headers["X-GitHub-Request-Id"] = "ABCD:1234:EF"
                for key, value in values.items():
                    headers[key] = value
                error = HTTPError("https://api.github.com/x", status, "error",
                                  headers, io.BytesIO(json.dumps(
                                      {"message": message}).encode()))
                with patch.object(a.urllib.request, "urlopen", side_effect=error) as op:
                    with self.assertRaises(a.RoutineReviewError) as raised:
                        a.api("GET", "/x?secret-query", token="secret-token")
                    op.assert_called_once()
                raw = str(raised.exception)
                self.assertIn(f"GET /x returned HTTP {status}", raw)
                self.assertNotIn("secret-", raw)
                evidence = json.loads(raw.split("; ", 1)[1])
                self.assertEqual(evidence["category"], expected)
                self.assertEqual(evidence["x-github-request-id"], "ABCD:1234:EF")
                for key, value in values.items():
                    if "secret" not in value:
                        self.assertEqual(evidence[key.lower()], value)

    def test_invalid_response_still_fails_closed(self):
        import io
        import json
        from email.message import Message
        from urllib.error import HTTPError
        import agent_routine_review as a
        headers = Message()
        headers["X-GitHub-Request-Id"] = "secret-id"
        headers["X-Accepted-GitHub-Permissions"] = "secret-permission"
        error = HTTPError("https://api.github.com/x", 403, "error",
                          headers, io.BytesIO(b"not JSON secret"))
        self.assertEqual(json.loads(a.github_http_failure(error)),
                         {"category": "forbidden_unclassified"})


class RoutineAgentReviewTests(unittest.TestCase):
    def setUp(self) -> None:
        self.head = "a" * 40
        self.pr = {
            "state": "open", "draft": False, "changed_files": 1,
            "head": {"sha": self.head, "repo": {"full_name": REPOSITORY}},
            "base": {"ref": "main"},
            "user": {"login": "fyremael"},
        }
        self.files = [{
            "filename": "docs/index.md", "status": "modified",
            "additions": 0, "deletions": 6,
            "patch": "@@ -1,10 +1,4 @@ context\n"
                + "".join("-" + line for line in REMOVE_EXACTLY.splitlines(keepends=True))
                + " context unchanged\n",
        }]

    def test_queue_controller_is_protection_not_mathematical(self) -> None:
        files = [{"filename": name} for name in (
            ".ghos-routing/workflows.json",
            ".github/workflows/erdos-catalogue-queue-projection.yml",
            "ci/erdos_catalogue_queue_projection.py",
            "tests/test_erdos_catalogue_queue_projection.py",
            "ci/agent_routine_review.py",
            "tests/test_agent_routine_review.py",
        )]
        self.assertEqual(specialist_domain_for_file_manifest(files), "PROTECTION")

    def test_intake_efficiency_material_closure_routes_to_protection(self):
        # Exact observed PR #3848 manifest; no approval or receipt implied.
        paths = [
            ".ghos-routing/workflows.json",
            ".github/workflows/ns-ci-intake-pr-controller.yml",
            "ci/external_intake_evidence_admission.py",
            "ci/ns_ci_intake_pr_controller.py",
            "ci/test_workflow_coverage_v2.py",
            "ci/validate_workflow_coverage_v3.py",
            "docs/governance/GCL_CONTROLLED_EPISTEMIC_INTERFACE.md",
            "governance/external_intake_evidence_admission_controller.json",
            "governance/ns_ci_intake_pr_controller.json",
            "tests/test_external_intake_evidence_admission.py",
            "tests/test_ns_ci_intake_pr_controller.py",
        ]
        self.assertEqual(specialist_domain_for_file_manifest(
            [{"filename": path} for path in paths]), "PROTECTION")
        for extra in (
            "ci/unregistered_intake_controller.py",
            "fixtures/formal/Proof.lean",
            "governance/source_new.json",
            "governance/solve_execution_other.json",
            "docs/governance/UNRELATED.md",
        ):
            with self.subTest(extra=extra):
                with self.assertRaisesRegex(RoutineReviewError, "unresolved or mixed"):
                    specialist_domain_for_file_manifest(
                        [{"filename": path} for path in paths + [extra]])

    def test_unknown_queue_related_file_still_fails_closed(self) -> None:
        with self.assertRaisesRegex(RoutineReviewError, "unresolved or mixed"):
            specialist_domain_for_file_manifest([
                {"filename": "ci/erdos_catalogue_queue_projection.py"},
                {"filename": "ci/other_unclassified_controller.py"},
            ])

    def test_action_pin_support_files_require_protection_review(self) -> None:
        files = [{"filename": name} for name in (
            ".github/workflows/ci.yml",
            ".github/workflows/erdos-rolling-review-completion.yml",
            "ci/validate_workflow_coverage_v2.py",
            "governance/administrative_maintenance_trigger_registry.json",
            "schemas/administrative_maintenance_trigger_registry.schema.json",
            "tests/test_release_trust_admin.py",
        )]
        self.assertEqual(specialist_domain_for_file_manifest(files), "PROTECTION")

    def test_unlisted_action_pin_auxiliary_file_still_fails_closed(self) -> None:
        with self.assertRaisesRegex(RoutineReviewError, "unresolved or mixed"):
            specialist_domain_for_file_manifest([
                {"filename": ".github/workflows/ci.yml"},
                {"filename": "ci/unregistered_action_pin_assertions.py"},
            ])

    def test_exact_image_removal_is_routine(self) -> None:
        eligible_image_removal(self.pr, self.files, self.head)
        self.assertEqual(removed_patch_text(self.files[0]["patch"]), REMOVE_EXACTLY)

    def test_adversarial_claim_deletion_is_rejected(self) -> None:
        files = copy.deepcopy(self.files)
        files[0]["patch"] = files[0]["patch"].replace(
            "-## The GCL continuity fabric", "-## Proof of the Riemann hypothesis"
        )
        with self.assertRaisesRegex(RoutineReviewError, "deletion content"):
            eligible_image_removal(self.pr, files, self.head)

    def test_adversarial_added_claim_is_rejected(self) -> None:
        files = copy.deepcopy(self.files)
        files[0]["patch"] += "+Theorem CM4 proved by this edit.\n"
        with self.assertRaisesRegex(RoutineReviewError, "unexpected added"):
            eligible_image_removal(self.pr, files, self.head)

    def test_unknown_file_fails_closed(self) -> None:
        files = copy.deepcopy(self.files)
        files[0]["filename"] = "fixtures/formal/CMDG-NAT-CONCORDANCE-001/test.lean"
        with self.assertRaises(RoutineReviewError):
            eligible_image_removal(self.pr, files, self.head)

    def test_unsafe_multi_file_scope_fails_closed(self) -> None:
        pr = copy.deepcopy(self.pr)
        pr["changed_files"] = 2
        with self.assertRaises(RoutineReviewError):
            eligible_image_removal(pr, self.files, self.head)

    def test_reviewer_does_not_review_own_work(self) -> None:
        pr = copy.deepcopy(self.pr)
        pr["user"]["login"] = APP_REVIEWER
        with self.assertRaises(RoutineReviewError):
            eligible_image_removal(pr, self.files, self.head)

    def test_stale_head_fails_closed(self) -> None:
        with self.assertRaises(RoutineReviewError):
            eligible_image_removal(self.pr, self.files, "b" * 40)

    def test_external_fork_fails_closed(self) -> None:
        pr = copy.deepcopy(self.pr)
        pr["head"]["repo"]["full_name"] = "random/MATH-PROGRAMME"
        with self.assertRaises(RoutineReviewError):
            eligible_image_removal(pr, self.files, self.head)

    def test_missing_context_fails_closed(self) -> None:
        checks = [
            {"name": name, "status": "completed", "conclusion": "success"}
            for name in REQUIRED_HEAD_CONTEXTS if name != "routing-enforcement"
        ]
        with self.assertRaisesRegex(RoutineReviewError, "missing"):
            required_contexts_green(checks, [])

    def test_pending_context_fails_closed(self) -> None:
        checks = [
            {"name": name, "status": "completed", "conclusion": "success"}
            for name in REQUIRED_HEAD_CONTEXTS if name != "validate-json"
        ]
        checks.append({"name": "validate-json", "status": "in_progress"})
        with self.assertRaisesRegex(RoutineReviewError, "failed_or_pending"):
            required_contexts_green(checks, [])

    def test_all_checks_and_routing_green(self) -> None:
        checks = [
            {"name": name, "status": "completed", "conclusion": "success"}
            for name in REQUIRED_HEAD_CONTEXTS if name != "routing-enforcement"
        ]
        required_contexts_green(
            checks, [{"context": "routing-enforcement", "state": "success"}]
        )

    def test_workflow_event_must_bind_one_sha_and_one_pr(self) -> None:
        self.assertEqual(
            candidate_number({
                "workflow_run": {
                    "event": "pull_request", "conclusion": "success",
                    "head_sha": self.head,
                    "repository": {"full_name": REPOSITORY},
                    "pull_requests": [{"number": 1246}],
                },
            }, "workflow_run"), (1246, self.head),
        )
        self.assertIsNone(candidate_number({
            "workflow_run": {"event": "pull_request", "conclusion": "success",
                             "head_sha": self.head,
                             "repository": {"full_name": REPOSITORY},
                             "pull_requests": []},
        }, "workflow_run"))

    def test_ready_event_binds_internal_pr_to_immutable_head(self) -> None:
        pr = {
            "number": 1265, "draft": False,
            "head": {"sha": self.head, "repo": {"full_name": REPOSITORY}},
            "base": {"ref": "main"},
        }
        event = {"action": "ready_for_review", "number": 1265, "pull_request": pr}
        self.assertEqual(candidate_number(event, "pull_request_target"), (1265, self.head))

    def test_ready_replay_rejects_fork_draft_and_stale_action(self) -> None:
        pr = {
            "number": 1265, "draft": False,
            "head": {"sha": self.head, "repo": {"full_name": REPOSITORY}},
            "base": {"ref": "main"},
        }
        event = {"action": "ready_for_review", "number": 1265, "pull_request": pr}
        for operation, changed in (
            ("fork", {"head": {"sha": self.head, "repo": {"full_name": "other/fork"}}}),
            ("draft", {"draft": True}),
            ("wrong_base", {"base": {"ref": "develop"}}),
            ("unbound_head", {"head": {"sha": "nope", "repo": {"full_name": REPOSITORY}}}),
        ):
            with self.subTest(operation=operation):
                sample = {**pr, **changed}
                self.assertIsNone(candidate_number({**event, "pull_request": sample},
                                                   "pull_request_target"))
        self.assertIsNone(candidate_number({**event, "action": "labeled"},
                                           "pull_request_target"))

    def test_workflow_run_uses_pr_linked_head_not_synthetic_merge_sha(self) -> None:
        event = {"workflow_run": {
            "event": "pull_request", "conclusion": "success",
            "repository": {"full_name": REPOSITORY},
            "head_sha": "b" * 40,
            "pull_requests": [{"number": 1265, "head": {"sha": self.head}}],
        }}
        self.assertEqual(candidate_number(event, "workflow_run"), (1265, self.head))

    def test_workflow_run_multiple_prs_fails_closed(self) -> None:
        event = {"workflow_run": {
            "event": "pull_request", "conclusion": "success",
            "repository": {"full_name": REPOSITORY},
            "head_sha": "b" * 40,
            "pull_requests": [{"number": 1}, {"number": 2}],
        }}
        self.assertIsNone(candidate_number(event, "workflow_run"))

    def test_protected_workflow_has_no_candidate_checkout(self) -> None:
        workflow = (Path(__file__).resolve().parents[1] /
                    ".github/workflows/agent-routine-review.yml").read_text(encoding="utf-8")
        self.assertIn("pull_request_target:", workflow)
        self.assertIn("ready_for_review", workflow)
        self.assertIn("ref: main", workflow)
        self.assertIn("permission-pull-requests: write", workflow)
        self.assertNotIn("ref: ${{ github.event.pull_request.head.sha }}", workflow)




# GCL-ARC-001: protection-grade role evidence, one real transport login.
from agent_role_receipt import AgentRoleError, LEGACY_V1, verify_agent_role_receipt  # noqa: E402


class ProtectedAgentRoleReceiptTests(unittest.TestCase):
    def setUp(self):
        # The only historical V1 specimen eligible for replay is byte-pinned.
        self.head = LEGACY_V1["subject_head"]
        self.source_head = LEGACY_V1["source_head"]
        self.blob = LEGACY_V1["dossier_blob"]
        self.digest = LEGACY_V1["material_sha256"]
        self.path = "governance/agent_execution/reviews/MATH-PROGRAMME-" + self.head + ".json"
        self.subject = {"repository": "grandchallenge/MATH-PROGRAMME",
                        "head_sha": self.head, "material_sha256": self.digest}
        self.receipt = {
            "schema_version": "2.0.0",
            "record_type": "GCL_PROTECTED_AGENT_ROLE_ADMISSION_EVIDENCE_V1",
            "source_repository": "grandchallenge/INTELLECT",
            "authority_domain": "PROTECTION",
            "subject": self.subject,
            "verdict": "ADMISSIBLE_FOR_PROTECTED_ADMISSION",
            "protected_evidence": {"path": self.path, "blob_sha": self.blob},
            "source_review_anchor": {
                "source_pr_number": LEGACY_V1["source_pr"],
                "source_pr_head_sha": self.source_head,
                "review_dossier_blob_sha": self.blob,
            }
        }
        self.dossier = {
            "record_type": "GCL_AGENT_REVIEW_DOSSIER_V1",
            "subject": self.subject, "work_class": "MATERIAL_CONTROL",
            "transport_login": "fyremael",
            "claimed_effects": {"mathematical_certification": False,
                                "reserved_authorization": False,
                                "credential_escalation": False},
            "passes": [
                {"role": role, "logical_pass_id": "PASS-" + role,
                 "reviewer_system_id": "same-agent",
                 "transport_login": "fyremael",
                 "subject_head_sha": self.head,
                 "mode": "non_authoring_read_only", "write_set": [],
                 "read_set": ["source exact H"],
                 "checks": [{"command": "python -m unittest",
                             "exit_code": 0, "receipt_sha256": self.digest}],
                 "negative_controls": ["forged-metadata-rejected"]
                      if role == "ADVERSARY" else [],
                 "finding": "ACCEPT_BOUNDED", "unresolved": []}
                for role in ("VERIFIER", "ADVERSARY", "REFEREE")
            ]
        }
        self.pr = {"merged_at": "2026-10-15T08:00:00Z",
                   "head": {"sha": self.source_head}, "base": {"ref": "main"},
                   "changed_files": 1}
        self.source_files = [
            {"filename": self.path, "sha": self.blob, "status": "added"}]
        self.runs = [
            {"name": name, "conclusion": "success", "head_sha": self.source_head}
            for name in ("test (3.11.14)", "test (3.12.13)",
                         "policy / policy", "security / action-policy",
                         "routing-enforcement")
        ]

    def read(self, repo, path, revision):
        self.assertEqual(repo, "grandchallenge/INTELLECT")
        self.assertEqual(path, self.path)
        self.assertEqual(revision, "e"*40)
        return self.dossier, self.blob

    def api(self, path):
        prefix = "/repos/grandchallenge/INTELLECT"
        responses = {
            prefix + "/pulls/121": self.pr,
            prefix + "/pulls/121/files?per_page=100": self.source_files,
            prefix + "/commits/" + self.source_head +
                "/check-runs?per_page=100":
                {"total_count": len(self.runs), "check_runs": self.runs},
            prefix + "/git/ref/heads/main": {"object": {"sha": "e"*40}}
        }
        return responses[path]

    def evaluate(self):
        return verify_agent_role_receipt(
            receipt=self.receipt, receipt_path="governance/material_admission_receipts/"
              "MATH-PROGRAMME-" + self.head + ".json",
            receipt_blob=LEGACY_V1["receipt_blob"],
            read_protected_json=self.read, api_get=self.api,
            protected_sha="e"*40, subject_head=self.head,
            material_digest=self.digest, actual_actor="fyremael")

    def test_version_two_dispatch_before_legacy_schema(self):
        # End-to-end dispatch must reach the protected ARC1 verifier.
        from unittest.mock import patch
        import specialist_receipt_adapter as legacy
        fs = [{"filename": "ci/erdos_catalogue_queue_projection.py",
               "status": "modified", "sha": "e" * 40}]
        new_receipt = dict(self.receipt)
        new_receipt["subject"] = {
            "repository": "grandchallenge/MATH-PROGRAMME",
            "head_sha": self.head,
            "material_sha256": legacy.material_fingerprint(fs)}
        ref_url = "/repos/grandchallenge/INTELLECT/git/ref/heads/main"
        with patch.object(legacy, "_protected_json", return_value=(new_receipt, "f"*40)):
            with patch.object(legacy, "verify_agent_role_receipt",
                              return_value={"disposition": "PROTECTED_DOMAIN_EVIDENCE_RECOGNIZED"}) as verifier:
                result = legacy.protected_specialist_receipt(
                    head=self.head, files=fs, domain="PROTECTION",
                    api_get=lambda url: {"object": {"sha": "f"*40}}
                        if url == ref_url else {},
                    candidate_author="fyremael")
                self.assertEqual(result["disposition"],
                                 "PROTECTED_DOMAIN_EVIDENCE_RECOGNIZED")
                verifier.assert_called_once()

    def test_version_two_for_other_domain_rejected(self):
        # This lane must not re-interpret MATHCERT or other specialist receipts.
        from unittest.mock import patch
        import specialist_receipt_adapter as legacy
        fs = [{"filename": "ci/erdos_catalogue_queue_projection.py",
               "status": "modified", "sha": "e" * 40}]
        with patch.object(legacy, "_protected_json", return_value=(self.receipt,"f"*40)):
            with patch.object(legacy, "verify_agent_role_receipt") as verifier:
                with self.assertRaises(legacy.ReceiptError):
                    legacy.protected_specialist_receipt(
                        head=self.head, files=fs, domain="MATHEMATICAL",
                        api_get=lambda url: {"object": {"sha": "f"*40}},
                        candidate_author="fyremael")
                verifier.assert_not_called()

    def test_valid_shared_login_three_real_role_passes(self):
        r = self.evaluate()
        self.assertEqual(r["disposition"], "PROTECTED_DOMAIN_EVIDENCE_RECOGNIZED")
        self.assertEqual(r["authenticated_review_origin"]["agent_roles_verified"],
                         ["VERIFIER", "ADVERSARY", "REFEREE"])
        self.assertFalse(r["authority"]["new_certification_created"])

    def test_wrong_candidate_head_rejected(self):
        self.receipt["subject"]["head_sha"] = "9"*40
        with self.assertRaises(AgentRoleError): self.evaluate()

    def test_changed_dossier_blob_rejected(self):
        self.receipt["protected_evidence"]["blob_sha"] = "9"*40
        with self.assertRaises(AgentRoleError): self.evaluate()

    def test_review_mode_cannot_write(self):
        self.dossier["passes"][0]["write_set"].append("main")
        with self.assertRaises(AgentRoleError): self.evaluate()

    def test_cloned_pass_id_rejected(self):
        self.dossier["passes"][1]["logical_pass_id"] = "PASS-VERIFIER"
        with self.assertRaises(AgentRoleError): self.evaluate()

    def test_adversary_without_negative_controls_rejected(self):
        self.dossier["passes"][1]["negative_controls"] = []
        with self.assertRaises(AgentRoleError): self.evaluate()

    def test_referee_revise_is_a_blocker(self):
        self.dossier["passes"][2]["finding"] = "REVISE"
        with self.assertRaises(AgentRoleError): self.evaluate()

    def test_failed_check_is_a_blocker(self):
        self.dossier["passes"][0]["checks"][0]["exit_code"] = 1
        with self.assertRaises(AgentRoleError): self.evaluate()

    def test_never_embed_own_pr_head_in_dossier(self):
        self.dossier["source_pr_head_sha"] = self.source_head
        with self.assertRaises(AgentRoleError): self.evaluate()

    def test_protected_source_merge_required(self):
        self.pr["merged_at"] = None
        with self.assertRaises(AgentRoleError): self.evaluate()

    def test_source_pr_must_contain_actual_blob(self):
        self.source_files[0]["sha"] = "9"*40
        with self.assertRaises(AgentRoleError): self.evaluate()

    def test_every_protected_ci_check_required(self):
        self.runs[0]["conclusion"] = "failure"
        with self.assertRaises(AgentRoleError): self.evaluate()

    def test_source_main_moved_readback_rejected(self):
        original = self.api
        def moved(path):
            if path.endswith("/git/ref/heads/main"):
                return {"object": {"sha": "9"*40}}
            return original(path)
        self.api = moved
        with self.assertRaises(AgentRoleError): self.evaluate()

    def test_forged_github_actor_rejected(self):
        self.dossier["transport_login"] = "fake-reviewer"
        with self.assertRaises(AgentRoleError): self.evaluate()

    def test_claim_certification_rejected(self):
        self.dossier["claimed_effects"]["mathematical_certification"] = True
        with self.assertRaises(AgentRoleError): self.evaluate()


class ResearchOnlyDelegatedReviewAbstentionTests(unittest.TestCase):
    """No App approval is invented when a mathematical PR is not routine."""

    def setUp(self):
        self.head = "e" * 40
        self.pr = {
            "state": "open", "draft": False, "changed_files": 4,
            "head": {"sha": self.head,
                     "repo": {"full_name": "grandchallenge/MATH-PROGRAMME"}},
            "base": {"ref": "main", "sha": "f" * 40},
            "user": {"login": "fyremael"},
        }
        self.files = [
            {"filename": "research/erdos-41-density/ONE.md",
             "status": "added"},
            {"filename": "research/erdos-41-density/TWO.md",
             "status": "added"},
            {"filename": "tests/test_erdos41_one.py",
             "status": "added"},
            {"filename": "tests/test_erdos41_two.py",
             "status": "added"},
        ]

    def test_exact_research_with_tests_is_non_delegable_not_approval(self):
        from agent_routine_review import bounded_research_not_applicable
        self.assertTrue(bounded_research_not_applicable(
            self.pr, self.files, self.head))

    def test_nonresearch_and_mixed_are_not_marked_not_applicable(self):
        from agent_routine_review import bounded_research_not_applicable
        for bad in (
            {"filename": "ci/agent_routine_review.py", "status": "modified"},
            {"filename": "docs/index.md", "status": "modified"},
            {"filename": "fixtures/formal/demo.lean", "status": "added"},
            {"filename": ".github/workflows/agent-routine-review.yml",
             "status": "modified"},
            {"filename": "tests/test_agent_routine_review.py",
             "status": "modified"},
            {"filename": "research/erdos-41-density/PATH.md",
             "status": "removed"},
            {"filename": "research/erdos-41-density/PATH.md",
             "status": "renamed", "previous_filename": "old.md"},
        ):
            with self.subTest(filename=bad["filename"]):
                self.pr["changed_files"] = 5
                self.assertFalse(bounded_research_not_applicable(
                    self.pr, self.files + [bad], self.head))
        self.pr["changed_files"] = 4

    def test_tests_alone_are_not_a_proof_packet(self):
        from agent_routine_review import bounded_research_not_applicable
        self.pr["changed_files"] = 1
        self.assertFalse(bounded_research_not_applicable(
            self.pr, [self.files[2]], self.head))

    def test_malformed_manifest_and_stale_head_still_fail_closed(self):
        from agent_routine_review import (
            bounded_research_not_applicable, RoutineReviewError,
        )
        self.pr["changed_files"] = 7
        with self.assertRaisesRegex(RoutineReviewError, "inventory"):
            bounded_research_not_applicable(self.pr, self.files, self.head)
        self.pr["changed_files"] = 4
        with self.assertRaisesRegex(RoutineReviewError, "head mismatch"):
            bounded_research_not_applicable(self.pr, self.files, "9" * 40)

    def test_explicit_not_applicable_summary_never_claims_review(self):
        import os
        import tempfile
        from unittest.mock import patch
        from agent_routine_review import report_delegated_review_not_applicable
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "summary.md")
            with patch.dict(os.environ, {"GITHUB_STEP_SUMMARY": path}):
                report_delegated_review_not_applicable(self.head, self.files, "jimsteeg")
            with open(path, encoding="utf-8") as src:
                message = src.read()
            self.assertIn("NOT_APPLICABLE", message)
            self.assertIn("No automated approval", message)
            self.assertIn(self.head, message)

    def test_nonauthor_provenance_is_exact_head_and_latest_state(self):
        from unittest.mock import patch
        import agent_routine_review as mod
        reviews = [
            {"id": 1, "user": {"login": "jimsteeg"},
             "state": "APPROVED", "commit_id": self.head,
             "submitted_at": "2026-10-21T12:00:00Z"},
        ]
        with patch.object(mod, "api", return_value=reviews):
            self.assertEqual(mod.exact_head_nonauthor_review(
                self.pr, 2808, self.head, token="read",
                prefix="/repos/grandchallenge/MATH-PROGRAMME"), "jimsteeg")
        hostile = [
            [{"id": 1, "user": {"login": "fyremael"},
              "state": "APPROVED", "commit_id": self.head}],
            [{"id": 1, "user": {"login": "jimsteeg"},
              "state": "APPROVED", "commit_id": "f" * 40}],
            [{"id": 1, "user": {"login": "jimsteeg"},
              "state": "COMMENTED", "commit_id": self.head}],
            [{"id": 1, "user": {"login": "gcl-release-trust[bot]"},
              "state": "APPROVED", "commit_id": self.head}],
            [],
            [reviews[0], {"id": 2, "user": {"login": "jimsteeg"},
                          "state": "DISMISSED", "commit_id": self.head,
                          "submitted_at": "2026-10-21T14:00:00Z"}],
        ]
        for returned in hostile:
            with self.subTest(reviews=returned):
                with patch.object(mod, "api", return_value=returned):
                    with self.assertRaises(mod.RoutineReviewError):
                        mod.exact_head_nonauthor_review(
                            self.pr, 2808, self.head, token="read",
                            prefix="/repos/grandchallenge/MATH-PROGRAMME")

    def test_research_not_applicable_without_review_is_failure_not_green(self):
        import json
        import os
        import tempfile
        from unittest.mock import patch
        import agent_routine_review as mod
        with tempfile.TemporaryDirectory() as d:
            event = os.path.join(d, "event.json")
            with open(event, "w", encoding="utf-8") as out:
                json.dump({"inputs": {"pr_number": 2808}}, out)
            def fake_api(method, path, *, token, payload=None):
                self.assertEqual(method, "GET")
                if path.endswith("/pulls/2808"):
                    return self.pr
                if path.endswith("/pulls/2808/files?per_page=100"):
                    return self.files
                if path.endswith("/pulls/2808/reviews?per_page=100"):
                    return []
                raise AssertionError("unexpected request")
            with patch.dict(os.environ, {
                "GITHUB_EVENT_PATH": event,
                "GITHUB_EVENT_NAME": "workflow_dispatch",
                "GITHUB_TOKEN": "read-token",
            }):
                with patch.object(mod, "api", side_effect=fake_api):
                    with patch.object(mod, "delegated_classification",
                                      side_effect=mod.RoutineReviewError(
                                          "unknown or multifile material closure")):
                        with patch.object(mod, "exact_specialist_disposition") as sp:
                            with self.assertRaisesRegex(
                                    mod.RoutineReviewError,
                                    "lacks current-head non-author"):
                                mod.main()
                            sp.assert_not_called()

    def test_research_only_runtime_stops_before_domain_call_or_review_post(self):
        import json
        import os
        import tempfile
        from unittest.mock import patch
        import agent_routine_review as mod
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "event.json")
            summary = os.path.join(d, "summary.md")
            with open(path, "w", encoding="utf-8") as out:
                json.dump({"inputs": {"pr_number": 2808}}, out)
            def fake_api(method, path, *, token, payload=None):
                self.assertEqual(method, "GET", "No GitHub POST may occur")
                if path.endswith("/pulls/2808"):
                    return self.pr
                if path.endswith("/pulls/2808/files?per_page=100"):
                    return self.files
                if path.endswith("/pulls/2808/reviews?per_page=100"):
                    return [{
                        "id": 3, "user": {"login": "jimsteeg"},
                        "state": "APPROVED", "commit_id": self.head,
                        "submitted_at": "2026-10-21T23:28:04Z",
                    }]
                raise AssertionError("unexpected GitHub request: " + path)
            with patch.dict(os.environ, {
                "GITHUB_EVENT_PATH": path,
                "GITHUB_EVENT_NAME": "workflow_dispatch",
                "GITHUB_TOKEN": "test-read-token",
                "GITHUB_STEP_SUMMARY": summary,
            }):
                with patch.object(mod, "api", side_effect=fake_api) as api_mock:
                    with patch.object(mod, "delegated_classification",
                                      side_effect=mod.RoutineReviewError(
                                          "unknown or multifile material closure")):
                        with patch.object(mod, "exact_specialist_disposition") as specialist:
                            self.assertEqual(mod.main(), 0)
                            specialist.assert_not_called()
                    self.assertEqual(api_mock.call_count, 3)
            with open(summary, encoding="utf-8") as src:
                self.assertIn("NOT_APPLICABLE", src.read())

# Exact-head documentary abstention negative-control tests.
import json
import os
import tempfile
from unittest.mock import patch
import agent_routine_review as mod

HEAD = "9bafbcb46c2898b6a9a1e9801c2ce741644d8961"
BASE = "fd8524f136499c3dbe58c11d59fff06f77d1417b"
FILE_BLOBS = {
    "docs/archives/research.md": "43f723883c1eec46dddaef71553b13b48401c3e3",
    "docs/domains/PNP_001_RESEARCH_GUIDE.md": "bdbbc60a4dd9f42f85301469ed3b097b935854da",
    "docs/domains/p_vs_np.md": "e517081668c1d7943b697315b6d08aacf5c01289",
    "docs/pnp_above/coverage.md": "a96f5cbbce594e224b0560ac2ed27c5f1da3ff97",
    "docs/pnp_above/evidence.md": "bdc93b382cd0fa527019969897cf411298f532b1",
    "docs/pnp_above/index.md": "fb528a9902c60aa7ff9ac429b15b254caef454ca",
    "docs/pnp_above/preprint.md": "154c3e1a37cc4ed831e6b301a513064a2e195522",
    "docs/pnp_above/primer.md": "27b1c93c65e4d3e898a012a981cb601f4a7ba6c0",
    "docs/pnp_above/technical.md": "0a56c7ced07abf76b8b3129729b08aa201d09ae6",
}


class DocumentaryNoApprovalTests(unittest.TestCase):
    def setUp(self):
        self.files = [
            {"filename": path, "sha": sha, "status":
             "added" if path.endswith("/coverage.md") else "modified"}
            for path, sha in FILE_BLOBS.items()
        ]
        self.pr = {
            "state": "open", "draft": False, "changed_files": len(self.files),
            "head": {"sha": HEAD, "repo": {"full_name": mod.REPOSITORY}},
            "base": {"ref": "main", "sha": BASE},
            "user": {"login": "fyremael"},
        }

    def eligible(self, files=None, pr=None, head=HEAD):
        return mod.bounded_public_presentation_not_applicable(
            pr or self.pr, files if files is not None else self.files, head)

    def test_exact_original_nine_file_manifest_abstains(self):
        self.assertEqual(len(FILE_BLOBS), 9)
        self.assertTrue(self.eligible())

    def test_protected_code_governance_unknown_or_nested_paths_rejected(self):
        for bad in (
            "mkdocs.yml", ".github/workflows/agent-routine-review.yml",
            ".ghos-routing/workflows.json", "ci/agent_routine_review.py",
            "tests/test_agent_routine_review.py",
            "governance/specialist_admission_domains.json",
            "docs/governance/CLAIM_POLICY.md", "docs/pnp_above/model.py",
            "docs/pnp_above/requirements.yml",
            "docs/other/comment.md", "fixtures/formal/fact.lean",
            "docs/archives/../index.md", "docs/pnp_above/\x00bad.md",
        ):
            with self.subTest(path=bad):
                sample = copy.deepcopy(self.files)
                sample[1]["filename"] = bad
                self.assertFalse(self.eligible(sample))

    def test_bad_status_identity_duplicate_and_size_rejected(self):
        for mutation in (
            {"status": "copied"},
            {"status": "renamed", "previous_filename": "old.md"},
            {"previous_filename": "old.md"},
            {"sha": None}, {"sha": "X"*40}, {"sha": "0"*39},
            {"filename": self.files[0]["filename"]},
        ):
            with self.subTest(mutation=mutation):
                sample = copy.deepcopy(self.files)
                sample[1].update(mutation)
                self.assertFalse(self.eligible(sample))
        extended = self.files + [
            {"filename": f"docs/pnp_above/extra{i}.md",
             "sha": "a"*40, "status": "added"}
            for i in range(92)
        ]
        with self.assertRaisesRegex(mod.RoutineReviewError, "inventory incomplete"):
            self.eligible(extended, {**self.pr, "changed_files": len(extended)})

    def test_single_folder_or_single_file_presentation_abstains(self):
        same = copy.deepcopy(self.files)
        for i, row in enumerate(same):
            row["filename"] = f"docs/pnp_above/page{i}.md"
        self.assertTrue(self.eligible(same))
        self.assertTrue(self.eligible(
            self.files[:1], {**self.pr, "changed_files": 1}))

    def test_hostile_envelopes_rejected(self):
        for mutation in (
            {"state": "closed"}, {"draft": True},
            {"base": {"ref": "develop", "sha": BASE}},
            {"user": {"login": mod.APP_REVIEWER}},
            {"head": {"sha": HEAD, "repo": {"full_name": "other/repo"}}},
            {"changed_files": 10},
        ):
            with self.subTest(mutation=mutation):
                with self.assertRaises(mod.RoutineReviewError):
                    self.eligible(pr={**self.pr, **mutation})
        with self.assertRaisesRegex(mod.RoutineReviewError, "head mismatch"):
            self.eligible(head="0"*40)

    def invoke(self, *, change_on_second_read=False):
        with tempfile.TemporaryDirectory() as temp:
            event = Path(temp)/"event.json"
            summary = Path(temp)/"summary.md"
            event.write_text(json.dumps(
                {"inputs": {"pr_number": 3512}}), encoding="utf-8")
            requests = []
            def api(method, path, *, token, payload=None):
                requests.append((method, path))
                self.assertEqual(method, "GET", "no GitHub review POST permitted")
                if path.endswith("/pulls/3512/files?per_page=100"):
                    return copy.deepcopy(self.files)
                if path.endswith("/pulls/3512"):
                    result = copy.deepcopy(self.pr)
                    if change_on_second_read and len(
                            [p for _, p in requests if p.endswith("/pulls/3512")]) == 2:
                        result["head"]["sha"] = "b"*40
                    return result
                raise AssertionError("unexpected external read: "+path)
            with patch.dict(os.environ, {
                "GITHUB_EVENT_PATH": str(event),
                "GITHUB_EVENT_NAME": "workflow_dispatch",
                "GITHUB_TOKEN": "read-only-test",
                "GITHUB_STEP_SUMMARY": str(summary),
            }):
                with patch.object(mod, "api", side_effect=api):
                    with patch.object(mod, "delegated_classification",
                                      side_effect=mod.RoutineReviewError(
                                          "unknown or multifile material closure")):
                        with patch.object(mod, "exact_specialist_disposition") as specialist:
                            with patch.object(mod, "required_contexts_green") as eligibility:
                                if change_on_second_read:
                                    with self.assertRaisesRegex(
                                        mod.RoutineReviewError,
                                        "changed during abstention"):
                                        mod.main()
                                else:
                                    self.assertEqual(mod.main(), 0)
                                specialist.assert_not_called()
                                eligibility.assert_not_called()
            return requests, summary.read_text() if summary.exists() else ""

    def test_runtime_abstains_without_approval_or_specialist(self):
        calls, text = self.invoke()
        self.assertEqual(len(calls), 3)
        self.assertTrue(all(method == "GET" for method, _ in calls))
        self.assertIn("NOT_APPLICABLE_NO_APPROVAL", text)
        self.assertIn(HEAD, text)
        self.assertIn('"review_posted": false', text)
        self.assertIn('"mathematical_certification": false', text)
        self.assertIn('"protected_checks_waived": false', text)

    def test_mutated_exact_head_never_reports_nonapproval(self):
        calls, text = self.invoke(change_on_second_read=True)
        self.assertEqual(len(calls), 3)
        self.assertEqual(text, "")

    def editorial_fixture(self):
        paths = [
            "docs/CURRENT_WORK.md", "docs/MATHEMATICAL_DEVELOPMENTS.md",
            "docs/MILLENNIUM_PRIZE_STATUS.md", "docs/archives/research.md",
            "docs/domains/index.md", "docs/domains/riemann_hypothesis.md",
            "docs/index.md", "docs/stylesheets/home.css",
            "tests/test_millennium_public_status.py",
        ]
        self.files = [
            {"filename": path, "sha": "a" * 40,
             "status": "added" if path.endswith("DEVELOPMENTS.md") else "modified"}
            for path in paths
        ]
        self.pr["changed_files"] = len(self.files)

    def test_homepage_status_refresh_abstains_without_review(self):
        self.editorial_fixture()
        self.assertTrue(mod.bounded_public_editorial_not_applicable(
            self.pr, self.files, HEAD))
        calls, receipt = self.invoke()
        self.assertTrue(all(method == "GET" for method, _ in calls))
        self.assertIn("public_editorial_entry_points_and_bound_companions", receipt)
        self.assertIn('"review_posted": false', receipt)
        self.assertIn('"claim_promotion": false', receipt)
        self.assertIn('"protected_checks_waived": false', receipt)

    def test_public_editorial_head_change_rejects(self):
        self.editorial_fixture()
        calls, receipt = self.invoke(change_on_second_read=True)
        self.assertEqual(receipt, "")
        self.assertTrue(all(method == "GET" for method, _ in calls))

    def test_public_editorial_hostile_paths_and_statuses_reject(self):
        self.editorial_fixture()
        for path in ("docs/governance/policy.md", "docs/stylesheets/unknown.css",
                     "docs/javascripts/home.js", "ci/agent_routine_review.py",
                     "tests/test_agent_routine_review.py", "tests/test_unknown.py",
                     ".github/workflows/pages.yml", "mkdocs.yml",
                     "fixtures/formal/Proof.lean", "docs/archives/../index.md"):
            with self.subTest(path=path):
                sample = copy.deepcopy(self.files)
                sample[-1]["filename"] = path
                self.assertFalse(mod.bounded_public_editorial_not_applicable(
                    self.pr, sample, HEAD))
        for patch_data in ({"status": "added"}, {"status": "removed"},
                           {"previous_filename": "tests/old.py"},
                           {"sha": "0" * 39}):
            sample = copy.deepcopy(self.files)
            sample[-1].update(patch_data)
            self.assertFalse(mod.bounded_public_editorial_not_applicable(
                self.pr, sample, HEAD))

    def test_editorial_companion_needs_own_entry_point(self):
        self.editorial_fixture()
        for omitted in ("docs/index.md", "docs/MILLENNIUM_PRIZE_STATUS.md"):
            sample = [f for f in self.files if f["filename"] != omitted]
            self.assertFalse(mod.bounded_public_editorial_not_applicable(
                {**self.pr, "changed_files": len(sample)}, sample, HEAD))
        sample = [f for f in self.files if f["filename"] == "docs/stylesheets/home.css"]
        self.assertFalse(mod.bounded_public_editorial_not_applicable(
            {**self.pr, "changed_files": len(sample)}, sample, HEAD))

    def presentation_fixture(self, rows):
        self.files = [
            {"filename": path, "sha": sha, "status": status}
            for path, sha, status in rows
        ]
        self.pr["changed_files"] = len(self.files)

    def presentation_eligible(self, files=None):
        rows = self.files if files is None else files
        return mod.bounded_public_presentation_not_applicable(
            {**self.pr, "changed_files": len(rows)}, rows, HEAD)

    def test_actual_csm_3916_manifest_abstains_without_approval(self):
        self.presentation_fixture([
            ("docs/assets/csm/count-memory.svg",
             "7a4719bde76021ed2c899f8acfdd8592b98d5228", "added"),
            ("docs/assets/csm/nested-blocks.svg",
             "ab070bd97188cc9fe998368c044ee258342c27d0", "added"),
            ("docs/assets/csm/phase-annuli.svg",
             "eddf99868d4c1c520e632ff00d35c7eec8c7c0d3", "added"),
            ("docs/campaigns/CSM_001.md",
             "0c75e7436adcf4dc140bfe2640001284e969313e", "modified"),
        ])
        self.assertTrue(self.presentation_eligible())
        calls, receipt = self.invoke()
        self.assertEqual(len(calls), 3)
        self.assertTrue(all(method == "GET" for method, _ in calls))
        self.assertIn("public_documentation_presentation_surface", receipt)
        for field in ("app_approval", "review_posted", "admission_granted",
                      "editorial_authority_granted", "semantic_review_validated",
                      "claim_promotion", "mathematical_certification",
                      "protected_checks_waived"):
            self.assertIn('"'+field+'": false', receipt)

    def test_presentation_namespace_invariance_and_single_file(self):
        for path in (
            "docs/campaigns/FUTURE_CHAPTER.md",
            "docs/domains/future/nested/chapter.md",
            "docs/documentaries/github_math/new-chapter.md",
            "docs/pnp_above/new-proof-exposition.md",
            "docs/oai26/families/999/index.md",
            "docs/erdos/new-reader-article.md",
            "docs/dispatches/999-new-reader-article.md",
            "docs/research/new-exposition.md",
            "docs/assets/a-new-programme/future-plate.svg",
            "docs/assets/a-new-programme/future-plate.png",
            "docs/stylesheets/new-layout.css",
            "docs/scc.md",
            "docs/CONDENSED_MATHEMATICS_FOR_THE_PERPLEXED.md",
        ):
            with self.subTest(path=path):
                self.presentation_fixture([(path, "a"*40, "added")])
                self.assertTrue(self.presentation_eligible())
        self.presentation_fixture([
            (f"docs/campaigns/chapter{i}.md", "a"*40, "modified")
            for i in range(50)
        ])
        self.assertTrue(self.presentation_eligible())

    def test_presentation_excludes_nonpresentation_and_specialist_paths(self):
        self.presentation_fixture([("docs/campaigns/FUTURE.md", "a"*40, "modified")])
        for path in (
            "docs/governance/CLAIM_POLICY.md", "docs/archives/governance.md",
            "docs/archives/methods.md", "docs/PROGRAMME_CHARTER.md",
            "docs/CLAIM_BOUNDARY_DOCTRINE.md", "docs/STATUS_TAXONOMY.md",
            "docs/WORKFLOW_COVERAGE.md", "docs/RESOURCE_BUDGET_POLICY.md",
            "docs/UNKNOWN_ROOT.md", "docs/other/future.md",
            "docs/documentaries/sources/README.md",
            "docs/documentaries/ARTIFACT_MANIFEST.json",
            "docs/campaigns/evidence/source.md", "docs/assets/governance/plate.svg",
            "docs/campaigns/OPENMATH_2026_CHARTER.md",
            "docs/campaigns/future_AUTHORITY.md", "docs/domains/FUTURE_POLICY.md",
            "docs/documentaries/NEW_SOURCE_MANIFEST.md",
            "docs/handoffs/ERDOS-999-NEW.md", "docs/javascripts/new.js",
            "docs/assets/test.html", "docs/assets/figure.py",
            "docs/campaigns/proof.lean", "fixtures/formal/Proof.lean",
            "governance/source_receipt.json", "governance/mathsolve_new.json",
            "ci/agent_routine_review.py", "tests/test_agent_routine_review.py",
            "tests/test_unrecognized.py", "mkdocs.yml",
            ".github/workflows/pages.yml", ".ghos-routing/workflows.json",
            "docs/campaigns/../governance/policy.md", "docs/assets//x.svg",
            "docs/assets/.hidden.svg", "/docs/campaigns/page.md",
        ):
            with self.subTest(path=path):
                self.assertFalse(self.presentation_eligible(self.files + [
                    {"filename": path, "sha": "b"*40, "status": "modified"}
                ]))

    def test_presentation_rename_requires_both_endpoints_and_valid_metadata(self):
        self.presentation_fixture([("docs/campaigns/future.md", "a"*40, "renamed")])
        self.files[0]["previous_filename"] = "docs/campaigns/old.md"
        self.assertTrue(self.presentation_eligible())
        for prior in ("docs/governance/old.md", "ci/old.py", "docs/assets/../old.md",
                      "docs/campaigns/future.md", None):
            rows = copy.deepcopy(self.files)
            rows[0]["previous_filename"] = prior
            self.assertFalse(self.presentation_eligible(rows))
        for changes in ({"sha": None}, {"sha": "0"*39}, {"status": "copied"},
                        {"status": "modified"}):
            rows = copy.deepcopy(self.files)
            rows[0].update(changes)
            self.assertFalse(self.presentation_eligible(rows))
        self.presentation_fixture([("docs/campaigns/old.md", "a"*40, "removed")])
        self.assertTrue(self.presentation_eligible())
        self.assertFalse(self.presentation_eligible(self.files + self.files))

    def test_new_root_page_requires_exact_candidate_reader_index(self):
        self.presentation_fixture([
            ("docs/NEW_READER_PAGE.md", "a"*40, "added"),
            ("docs/archives/research.md", "b"*40, "modified"),
        ])
        self.assertFalse(self.presentation_eligible())
        with patch.object(mod, "fetch_exact_file",
                          return_value=(b"- [New](../NEW_READER_PAGE.md)\n", "b"*40)) as fetch:
            self.assertTrue(mod.bounded_public_presentation_not_applicable(
                self.pr, self.files, HEAD, token="read", prefix="/test"))
            fetch.assert_called_once_with("/test", "docs/archives/research.md", HEAD, "read")
        with patch.object(mod, "fetch_exact_file",
                          return_value=(b"- [Other](../OTHER.md)\n", "b"*40)):
            self.assertFalse(mod.bounded_public_presentation_not_applicable(
                self.pr, self.files, HEAD, token="read", prefix="/test"))
        with patch.object(mod, "fetch_exact_file",
                          return_value=(b"- [New](../NEW_READER_PAGE.md)\n", "c"*40)):
            with self.assertRaisesRegex(mod.RoutineReviewError, "index blob"):
                mod.bounded_public_presentation_not_applicable(
                    self.pr, self.files, HEAD, token="read", prefix="/test")

    def test_specialist_rh_documentary_route_not_bypassed_by_public_mixture(self):
        self.presentation_fixture([("docs/campaigns/FUTURE.md", "a"*40, "modified")])
        for path in (mod.RH_GUIDE, mod.RH_AUDIT, *sorted(mod.RH_PLATES)):
            rows = self.files + [{"filename": path, "sha": "b"*40, "status": "modified"}]
            self.assertFalse(self.presentation_eligible(rows))
            # Renaming a sensitive article or plate out of its lane is not an
            # escape from the original specialist provenance requirement.
            rows = copy.deepcopy(self.files)
            rows[0].update(status="renamed", previous_filename=path)
            self.assertFalse(self.presentation_eligible(rows))

    def test_generic_presentation_freshness_envelope_and_no_approval(self):
        self.presentation_fixture([("docs/campaigns/FUTURE.md", "a"*40, "modified")])
        calls, receipt = self.invoke(change_on_second_read=True)
        self.assertEqual(receipt, "")
        self.assertTrue(all(method == "GET" for method, _ in calls))
        for mutation in (
            {"state": "closed"}, {"draft": True}, {"changed_files": 2},
            {"head": {"sha": HEAD, "repo": {"full_name": "other/repo"}}},
            {"user": {"login": mod.APP_REVIEWER}},
            {"base": {"ref": "develop", "sha": BASE}},
        ):
            with self.subTest(mutation=mutation):
                with self.assertRaises(mod.RoutineReviewError):
                    mod.bounded_public_presentation_not_applicable(
                        {**self.pr, **mutation}, self.files, HEAD)

    def test_classifier_does_not_expand_auto_approve_profiles(self):
        import agent_material_profiles as profiles
        registry = profiles.load_registry()
        self.assertEqual(registry["paths"]["max_files"], 1)
        self.assertEqual(
            registry["paths"]["kind"], "TOP_LEVEL_DOCS_MARKDOWN")
        with self.assertRaises(profiles.MaterialAdmissionError):
            profiles.classify_text(
                "docs/pnp_above/coverage.md", b"one\n", b"two\n",
                registry)

    def test_unclassified_mixed_and_protected_still_call_original_gate(self):
        # A malformed mixture stays in original specialist router; no
        # success-shaped abstention substitutes for a missing review packet.
        sample = copy.deepcopy(self.files)
        sample[-1]["filename"] = "ci/agent_routine_review.py"
        self.assertFalse(self.eligible(sample))
        with self.assertRaisesRegex(mod.RoutineReviewError, "unresolved or mixed"):
            mod.specialist_domain_for_file_manifest(sample)


class ResearchHandoffRoutingTests(unittest.TestCase):
    """Positive and hostile tests for NON-APPROVING research archival routing."""

    def setUp(self):
        self.handoff = "docs/handoffs/ERDOS-602-ESSENTIAL-DISJOINTNESS-001.md"
        self.handoff_sha = "1" * 40
        self.handoff_text = (
            b"# Erd\\xc5\\x91s 602\\n"
            b"**Status:** PROVED_ON_PAPER_UNADJUDICATED\\n"
            b"No mathematical certification is claimed.\\n"
        )
        self.index = "docs/archives/research.md"
        self.line = (
            "- [Erdos 602 - unadjudicated handoff]"
            "(../handoffs/ERDOS-602-ESSENTIAL-DISJOINTNESS-001.md)"
        )
        self.files = [
            {
                "filename": self.index, "sha": "2" * 40,
                "status": "modified", "additions": 1, "deletions": 0,
                "patch": "@@ -2,1 +2,2 @@\n context\n+" + self.line + "\n",
            },
            {
                "filename": self.handoff, "sha": self.handoff_sha,
                "status": "added", "additions": 64, "deletions": 0,
            },
        ]
        self.head = "a" * 40
        self.base = "b" * 40
        self.pr = {
            "state": "open", "draft": False, "changed_files": 2,
            "head": {
                "sha": self.head,
                "repo": {"full_name": mod.REPOSITORY},
            },
            "base": {"ref": "main", "sha": self.base},
            "user": {"login": "fyremael"},
        }

    def eligible(self, *, files=None, pr=None, head=None, source=None, blob=None):
        with patch.object(
            mod, "fetch_exact_file",
            return_value=(
                self.handoff_text if source is None else source,
                self.handoff_sha if blob is None else blob,
            ),
        ):
            return mod.bounded_research_handoff_not_applicable(
                self.pr if pr is None else pr,
                self.files if files is None else files,
                self.head if head is None else head,
                token="read-token", prefix=f"/repos/{mod.REPOSITORY}",
            )

    def test_exact_two_file_indexed_handoff_routes_without_approval(self):
        self.assertTrue(self.eligible())
        # This does not extend the routine approval profile nor
        # classify the mixed handoff/index bundle as specialist evidence.
        self.assertFalse(
            mod.bounded_public_presentation_not_applicable(
                self.pr, self.files, self.head)
        )
        with self.assertRaisesRegex(
            mod.RoutineReviewError, "unresolved or mixed"
        ):
            mod.specialist_domain_for_file_manifest(self.files)

    def test_changed_index_link_must_target_exact_handoff(self):
        for bad in (
            "+- [Other](../handoffs/ERDOS-602-DIFFERENT.md)\n",
            "+- [Other](https://example.org/false.md)\n",
            "+No markdown link here\n",
            "+- [One](../handoffs/ERDOS-602-ESSENTIAL-DISJOINTNESS-001.md)\n"
            "+- [Two](../handoffs/ERDOS-602-ESSENTIAL-DISJOINTNESS-001.md)\n",
            "-prior prose\n+- [New](../handoffs/ERDOS-602-ESSENTIAL-DISJOINTNESS-001.md)\n",
        ):
            changed = copy.deepcopy(self.files)
            changed[0]["patch"] = "@@ -1 +1 @@\n" + bad
            self.assertFalse(self.eligible(files=changed))

    def test_invalid_status_blob_or_file_counts_rejected(self):
        for idx, mutation in (
            (0, {"status": "added"}),
            (0, {"additions": 2}),
            (0, {"deletions": 1}),
            (0, {"sha": "invalid"}),
            (0, {"previous_filename": "docs/previous.md"}),
            (1, {"status": "modified"}),
            (1, {"deletions": 2}),
            (1, {"sha": "X" * 40}),
            (1, {"filename": "docs/handoffs/OTHER-602.md"}),
            (1, {"filename": ".github/workflows/agent-routine-review.yml"}),
            (1, {"filename": self.index}),
        ):
            with self.subTest(mutation=mutation):
                changed = copy.deepcopy(self.files)
                changed[idx].update(mutation)
                self.assertFalse(self.eligible(files=changed))

    def test_extra_file_mixed_controller_or_rename_rejected(self):
        changed = copy.deepcopy(self.files) + [
            {"filename": "ci/agent_routine_review.py", "sha": "3" * 40,
             "status": "modified"}
        ]
        self.assertFalse(self.eligible(
            files=changed, pr={**self.pr, "changed_files": 3}))
        self.assertFalse(self.eligible(
            files=self.files[:1], pr={**self.pr, "changed_files": 1}))

    def test_source_is_exact_head_bound_and_cannot_claim_certification(self):
        with self.assertRaisesRegex(mod.RoutineReviewError, "Git blob changed"):
            self.eligible(blob="f" * 40)
        self.assertFalse(self.eligible(source=b"# Erdos 602\nCertified proof.\n"))
        self.assertFalse(self.eligible(source=b"**Status:** PROVED_ON_PAPER_UNADJUDICATED"))
        self.assertFalse(self.eligible(source=b"# Erd" + b"X" * 100001))
        with patch.object(
            mod, "fetch_exact_file",
            return_value=(self.handoff_text, self.handoff_sha),
        ) as source:
            self.assertTrue(mod.bounded_research_handoff_not_applicable(
                self.pr, self.files, self.head,
                token="read-token", prefix="/repos/grandchallenge/MATH-PROGRAMME",
            ))
            source.assert_called_once_with(
                "/repos/grandchallenge/MATH-PROGRAMME",
                self.handoff, self.head, "read-token")

    def test_hostile_envelopes_and_stale_sha_rejected(self):
        for mutation in (
            {"state": "closed"}, {"draft": True},
            {"base": {"ref": "not-main", "sha": self.base}},
            {"user": {"login": mod.APP_REVIEWER}},
            {"head": {"sha": self.head,
                      "repo": {"full_name": "untrusted/fork"}}},
            {"changed_files": 3},
        ):
            with self.subTest(mutation=mutation):
                with self.assertRaises(mod.RoutineReviewError):
                    self.eligible(pr={**self.pr, **mutation})
        with self.assertRaisesRegex(mod.RoutineReviewError, "head mismatch"):
            self.eligible(head="9" * 40)

    def test_nonapproval_receipt_has_no_authority_effect(self):
        import io
        from contextlib import redirect_stdout
        with tempfile.TemporaryDirectory() as temp:
            summary = Path(temp) / "summary.md"
            with patch.dict(os.environ, {"GITHUB_STEP_SUMMARY": str(summary)}):
                with redirect_stdout(io.StringIO()) as output:
                    mod.report_research_handoff_not_applicable(
                        self.head, self.files)
            emitted = output.getvalue()
            note = summary.read_text()
            self.assertIn("NOT_APPLICABLE_NO_APPROVAL", emitted)
            self.assertIn('"review_posted": false', emitted)
            self.assertIn('"mathematical_certification": false', emitted)
            self.assertIn('"protected_checks_waived": false', emitted)
            self.assertIn("PENDING_BEFORE_CLAIM_PROMOTION", note)
            self.assertIn(self.head, note)

    def test_runtime_reads_exact_head_without_posting_review(self):
        with tempfile.TemporaryDirectory() as tmp:
            event = Path(tmp) / "event.json"
            summary = Path(tmp) / "summary.md"
            event.write_text(json.dumps(
                {"inputs": {"pr_number": 3562}}), encoding="utf-8")
            requests = []
            def api(method, path, *, token, payload=None):
                requests.append((method, path))
                self.assertEqual(method, "GET")
                if path.endswith("/pulls/3562/files?per_page=100"):
                    return copy.deepcopy(self.files)
                if path.endswith("/pulls/3562"):
                    return copy.deepcopy(self.pr)
                raise AssertionError("unexpected API request: " + path)
            with patch.dict(os.environ, {
                "GITHUB_EVENT_PATH": str(event),
                "GITHUB_EVENT_NAME": "workflow_dispatch",
                "GITHUB_TOKEN": "read-token",
                "GITHUB_STEP_SUMMARY": str(summary),
            }):
                with patch.object(mod, "api", side_effect=api):
                    with patch.object(
                        mod, "delegated_classification",
                        side_effect=mod.RoutineReviewError(
                            "unknown or multifile material closure"),
                    ):
                        with patch.object(
                            mod, "fetch_exact_file",
                            return_value=(self.handoff_text, self.handoff_sha),
                        ):
                            with patch.object(
                                mod, "exact_specialist_disposition",
                            ) as specialist:
                                self.assertEqual(mod.main(), 0)
                                specialist.assert_not_called()
            self.assertEqual(len(requests), 3)
            self.assertTrue(all(method == "GET" for method, _ in requests))
            text = summary.read_text()
            self.assertIn("PENDING_BEFORE_CLAIM_PROMOTION", text)
            self.assertIn("no automated GitHub approval", text)



class MathcertExactRegistrationTests(unittest.TestCase):
    def setUp(self):
        import agent_routine_review as ar
        self.ar = ar
        self.pr = {
            "number": ar.MC_PR, "state": "open", "draft": False,
            "changed_files": 1, "user": {"login": "fyremael"},
            "head": {"sha": ar.MC_HEAD, "repo": {"full_name": ar.MC_REPO},
                     "ref": "platform/certification/math-typography-registration-20261209"},
            "base": {"sha": ar.MC_BASE, "repo": {"full_name": ar.MC_REPO}, "ref": "main"},
        }
        self.files = [{"filename": ar.MC_PATH, "status": "modified", "sha": ar.MC_NEW_BLOB,
                       "additions": 4, "deletions": 0}]
        self.checks = {"total_count": len(ar.MC_CHECKS), "check_runs": [
            {"name": name, "head_sha": ar.MC_HEAD, "app": {"slug": "github-actions"},
             "status": "completed", "conclusion": "success"} for name in sorted(ar.MC_CHECKS)
        ]}

    def test_installation_scope_diagnostic_only_get(self):
        from unittest.mock import patch
        a = self.ar
        valid = {"total_count": 1, "repositories": [{"full_name": a.MC_REPO}]}
        with patch.object(a, "api", return_value=valid) as api:
            self.assertEqual(a.mc_installation_scope_diagnostic(
                "fixture", "149809343", "gcl-release-trust"), 0)
            api.assert_called_once_with("GET", "/installation/repositories?per_page=100",
                                        token="fixture")
        for bad in ({"total_count": 2, "repositories": valid["repositories"]},
                    {"total_count": 1, "repositories": [{"full_name": "other/repo"}]},
                    {"total_count": 0, "repositories": []},
                    {"total_count": 2, "repositories": valid["repositories"] +
                     [{"full_name": "other/repo"}]}):
            with patch.object(a, "api", return_value=bad) as api:
                with self.assertRaises(a.RoutineReviewError):
                    a.mc_installation_scope_diagnostic("fixture", "149809343", "gcl-release-trust")
                self.assertEqual(api.call_args.args[0], "GET")
        with patch.object(a, "api") as api:
            with self.assertRaises(a.RoutineReviewError):
                a.mc_installation_scope_diagnostic("fixture", "other", "gcl-release-trust")
            api.assert_not_called()

    def test_only_exact_registration_envelope_eligible(self):
        self.ar.mc_registration_envelope(self.pr, self.files)
        for field, value in (("number", 377), ("draft", True), ("changed_files", 2),
                             ("state", "closed"), ("user", {"login": self.ar.APP_REVIEWER})):
            p = copy.deepcopy(self.pr)
            p[field] = value
            with self.subTest(field=field), self.assertRaises(self.ar.RoutineReviewError):
                self.ar.mc_registration_envelope(p, self.files)
        for side in ("base", "head"):
            p = copy.deepcopy(self.pr)
            p[side]["sha"] = "f" * 40
            with self.subTest(side=side), self.assertRaises(self.ar.RoutineReviewError):
                self.ar.mc_registration_envelope(p, self.files)
        for field, value in (("filename", "certificates/new.json"), ("sha", "e" * 40),
                             ("deletions", 1), ("previous_filename", "other.json")):
            files = copy.deepcopy(self.files)
            files[0][field] = value
            with self.subTest(field=field), self.assertRaises(self.ar.RoutineReviewError):
                self.ar.mc_registration_envelope(self.pr, files)
        with self.assertRaises(self.ar.RoutineReviewError):
            self.ar.mc_registration_envelope(self.pr, self.files + self.files)

    def test_byte_and_semantic_delta_are_both_required(self):
        import hashlib
        import json
        from unittest.mock import patch
        def raw(obj):
            return json.dumps(obj, sort_keys=True).encode()
        def sha(payload):
            return hashlib.sha1(f"blob {len(payload)}\0".encode() + payload).hexdigest()
        old = {"shared_platform_paths": ["ci/check_ledgers.py", "other"],
               "rules": {"reserved": True}}
        new = copy.deepcopy(old)
        new["shared_platform_paths"][1:1] = self.ar.MC_REGISTRATION_PATHS
        before, after = raw(old), raw(new)
        with patch.object(self.ar, "MC_OLD_BLOB", sha(before)), patch.object(
                self.ar, "MC_NEW_BLOB", sha(after)):
            self.ar.mc_registration_delta(before, after)
            with self.assertRaisesRegex(self.ar.RoutineReviewError, "byte identity"):
                self.ar.mc_registration_delta(before, after + b" ")
        new["rules"]["reserved"] = False
        hostile = raw(new)
        with patch.object(self.ar, "MC_OLD_BLOB", sha(before)), patch.object(
                self.ar, "MC_NEW_BLOB", sha(hostile)):
            with self.assertRaisesRegex(self.ar.RoutineReviewError, "non-registration"):
                self.ar.mc_registration_delta(before, hostile)

    def test_required_exact_head_checks_fail_closed(self):
        self.ar.mc_registration_checks(self.checks, {"statuses": []})
        for field, value in (("head_sha", "f" * 40), ("app", {"slug": "other"}),
                             ("conclusion", "failure"), ("status", "in_progress")):
            checks = copy.deepcopy(self.checks)
            checks["check_runs"][0][field] = value
            with self.subTest(field=field), self.assertRaises(self.ar.RoutineReviewError):
                self.ar.mc_registration_checks(checks, {"statuses": []})
        checks = copy.deepcopy(self.checks)
        checks["check_runs"].pop()
        with self.assertRaises(self.ar.RoutineReviewError):
            self.ar.mc_registration_checks(checks, {"statuses": []})
        with self.assertRaises(self.ar.RoutineReviewError):
            self.ar.mc_registration_checks(self.checks, {"statuses": [
                {"context": "certify", "state": "failure"}]})

    def test_public_evidence_is_exact_get_only_and_has_no_token(self):
        from unittest.mock import MagicMock, patch
        a = self.ar
        prefix = f"https://api.github.com/repos/{a.MC_REPO}/commits/{a.MC_HEAD}"
        urls = [prefix + "/check-runs?per_page=100", prefix + "/status?per_page=100"]
        responses = []
        for url in urls:
            response = MagicMock()
            response.__enter__.return_value.geturl.return_value = url
            responses.append(response)
        status = {"sha": a.MC_HEAD, "total_count": 0, "statuses": []}
        with patch.object(a.urllib.request, "urlopen", side_effect=responses) as op, \
                patch.object(a.json, "load", side_effect=[self.checks, status]):
            self.assertEqual(a.mc_public_check_evidence(), (self.checks, status))
            for call, url in zip(op.call_args_list, urls, strict=True):
                request = call.args[0]
                self.assertEqual(request.full_url, url)
                self.assertEqual(request.get_method(), "GET")
                self.assertIsNone(request.get_header("Authorization"))

    def test_public_evidence_rejects_redirect_stale_and_truncated_status(self):
        from unittest.mock import MagicMock, patch
        a = self.ar
        prefix = f"https://api.github.com/repos/{a.MC_REPO}/commits/{a.MC_HEAD}"
        for status, redirect in (
                ({"sha": "f"*40, "total_count": 0, "statuses": []}, False),
                ({"sha": a.MC_HEAD, "total_count": 1, "statuses": []}, False),
                ({"sha": a.MC_HEAD, "total_count": 0, "statuses": []}, True)):
            responses = []
            for url in (prefix + "/check-runs?per_page=100", prefix + "/status?per_page=100"):
                response = MagicMock()
                response.__enter__.return_value.geturl.return_value = (
                    "https://example.invalid/" if redirect else url)
                responses.append(response)
            with self.subTest(status=status, redirect=redirect), \
                    patch.object(a.urllib.request, "urlopen", side_effect=responses), \
                    patch.object(a.json, "load", side_effect=[self.checks, status]):
                with self.assertRaises(a.RoutineReviewError):
                    a.mc_public_check_evidence()

    def test_no_write_when_material_or_checks_fail(self):
        from unittest.mock import patch
        a = self.ar
        with patch.object(a, "api", side_effect=[self.pr, self.files]) as api, \
                patch.object(a, "mc_public_check_evidence", return_value=(
                    {"total_count": 0, "check_runs": []}, {"statuses": []})), \
                patch.object(a, "fetch_exact_file", side_effect=[
                    (b"old", a.MC_OLD_BLOB), (b"new", a.MC_NEW_BLOB)]), \
                patch.object(a, "mc_registration_delta"):
            with self.assertRaises(a.RoutineReviewError):
                a.mc_registration_review("fixture")
            self.assertTrue(all(c.args[0] == "GET" for c in api.call_args_list))

    def test_exact_post_and_readback_no_claim_of_independence(self):
        from unittest.mock import patch
        a = self.ar
        with patch.object(a, "api", side_effect=[
                self.pr, self.files, [],
                self.pr, self.files, {"state": "APPROVED", "commit_id": a.MC_HEAD,
                                      "user": {"login": a.APP_REVIEWER}, "id": 42}
                ]) as api, patch.object(a, "mc_public_check_evidence", return_value=(
                    self.checks, {"statuses": []})), patch.object(a, "fetch_exact_file", side_effect=[
                    (b"old", a.MC_OLD_BLOB), (b"new", a.MC_NEW_BLOB)]), \
                patch.object(a, "mc_registration_delta"):
            self.assertEqual(a.mc_registration_review("fixture"), 0)
            posts = [c for c in api.call_args_list if c.args[0] == "POST"]
            self.assertEqual(len(posts), 1)
            self.assertEqual(posts[0].args[1], "/repos/grandchallenge/MATHCERT/pulls/376/reviews")
            self.assertEqual(posts[0].kwargs["payload"]["commit_id"], a.MC_HEAD)
            self.assertIn("native operational approval only", posts[0].kwargs["payload"]["body"])


if __name__ == "__main__":
    unittest.main()


class RhDocumentaryReviewReadbackTests(unittest.TestCase):
    def setUp(self):
        self.head = "a"*40
        self.pr = {"state":"open","draft":False,"changed_files":5,
                   "head":{"sha":self.head,"repo":{"full_name":mod.REPOSITORY}},
                   "base":{"ref":"main","sha":"b"*40},"user":{"login":"fyremael"}}
        self.files = [{"filename":mod.RH_GUIDE,"sha":"c"*40,"status":"modified"}]
        self.files += [{"filename":p,"sha":"d"*40,"status":"added"} for p in sorted(mod.RH_PLATES)]
        self.review = {"id":123,"commit_id":self.head,"state":"COMMENTED",
                       "user":{"login":"fyremael"},
                       "body":self.head+" reviewer_system_id: X logical_pass_id: P non_authoring_read_only criteria: C finding: F unresolved: U"}

    def test_actual_3902_shape_and_hostile_closures(self):
        self.assertTrue(mod.bounded_rh_documentary_review(self.pr,self.files,self.head))
        for path in ("ci/agent_routine_review.py","docs/assets/other.svg","docs/governance/policy.md","fixtures/formal/x.lean"):
            files=copy.deepcopy(self.files); files[-1]["filename"]=path
            self.assertFalse(mod.bounded_rh_documentary_review(self.pr,files,self.head))
        files=copy.deepcopy(self.files); files[0]["filename"]=mod.RH_AUDIT
        self.assertFalse(mod.bounded_rh_documentary_review(self.pr,files,self.head))

    def test_same_system_exact_review_is_readback_only(self):
        with patch.object(mod,"api",return_value=[self.review]) as api:
            self.assertEqual(mod.recorded_rh_documentary_review(7,self.head,token="read",prefix="/test")["review_id"],123)
            self.assertEqual(api.call_args.args[0],"GET")

    def test_missing_stale_dismissed_app_or_incomplete_review_rejected(self):
        for review in (None,{**self.review,"commit_id":"b"*40},
                       {**self.review,"state":"DISMISSED"},
                       {**self.review,"user":{"login":mod.APP_REVIEWER}},
                       {**self.review,"body":"looks good"}):
            with patch.object(mod,"api",return_value=[] if review is None else [review]):
                with self.assertRaises(mod.RoutineReviewError):
                    mod.recorded_rh_documentary_review(7,self.head,token="read",prefix="/test")

    def test_changes_requested_not_cleared(self):
        with patch.object(mod,"api",return_value=[self.review,{**self.review,"state":"CHANGES_REQUESTED","id":124}]):
            with self.assertRaisesRegex(mod.RoutineReviewError,"findings require disposition"):
                mod.recorded_rh_documentary_review(7,self.head,token="read",prefix="/test")

    def test_runtime_no_approval_post_and_exact_head_recheck(self):
        for drift in (False,True):
            with tempfile.TemporaryDirectory() as temp:
                event=Path(temp)/"event.json"
                event.write_text(json.dumps({"inputs":{"pr_number":3902}}))
                reads=[]
                def api(method,path,*,token,payload=None):
                    self.assertEqual(method,"GET")
                    reads.append(path)
                    if path.endswith("/reviews?per_page=100"):
                        return [self.review]
                    if path.endswith("/files?per_page=100"):
                        return self.files
                    if path.endswith("/pulls/3902"):
                        result=copy.deepcopy(self.pr)
                        if drift and reads.count(path)>1:
                            result["head"]["sha"]="f"*40
                        return result
                    raise AssertionError(path)
                with patch.dict(os.environ,{"GITHUB_EVENT_PATH":str(event),"GITHUB_EVENT_NAME":"workflow_dispatch","GITHUB_TOKEN":"read","REVIEW_APP_TOKEN":"not-used"}):
                    with patch.object(mod,"api",side_effect=api):
                        with patch.object(mod,"delegated_classification",side_effect=mod.RoutineReviewError("multifile")):
                            with patch.object(mod,"exact_specialist_disposition") as specialist:
                                if drift:
                                    with self.assertRaisesRegex(mod.RoutineReviewError,"changed during review readback"):
                                        mod.main()
                                else:
                                    self.assertEqual(mod.main(),0)
                                specialist.assert_not_called()
                self.assertEqual(len(reads),4)


class CMResearchRoutingTests(unittest.TestCase):
    def setUp(self):
        self.head = "a" * 40
        self.base = "b" * 40
        root = "fixtures/formal/CMDG-NAT-CONCORDANCE-001/CMDGCondensedCM4P3CM"
        self.files = [
            {"filename": root + name + ".lean", "status": "added", "sha": "c"*40}
            for name in ("IntegerMatrix", "KernelLeftExact", "MatrixAnalyticLifts",
                         "RealMatrixKernel", "TopologicalKernel")
        ] + [
            {"filename": "research/cm/CM_KERNEL_GEOMETRY_004.md",
             "status": "added", "sha": "d"*40},
            {"filename": mod.CM_READER_PAGE, "status": "modified", "sha": "e"*40},
        ]
        self.pr = {"state": "open", "draft": False, "changed_files": len(self.files),
                   "head": {"sha": self.head, "repo": {"full_name": mod.REPOSITORY}},
                   "base": {"ref": "main", "sha": self.base},
                   "user": {"login": "fyremael"}}

    def eligible(self, files):
        return mod.bounded_cm_research_not_applicable(
            {**self.pr, "changed_files": len(files)}, files, self.head)

    def test_actual_cm_manifest_and_successor_shapes(self):
        self.assertTrue(self.eligible(self.files))
        root = "fixtures/formal/CMDG-NAT-CONCORDANCE-001/CMDGCondensedCM4P3CM"
        for module, note in (
            ("KernelCokernelExt", "CM_KERNEL_COKERNEL_EXT_004"),
            ("FiniteKernelRectangle", "CM_FINITE_KERNEL_RECTANGLE_005"),
            ("KernelExtAllDegrees", "CM_KERNEL_EXT_ALL_DEGREES_006"),
        ):
            self.assertTrue(self.eligible([
                {"filename": root + module + ".lean", "status": "added", "sha": "a"*40},
                {"filename": "research/cm/" + note + ".md", "status": "added", "sha": "b"*40},
            ]))

    def test_unknown_protected_and_cross_domain_files_still_fail(self):
        for path in ("ci/agent_routine_review.py", ".github/workflows/test.yml",
                     "governance/cmdg_condensed_cm4_p3_001.json",
                     "research/cm/CM_POLICY_004.md", "research/other/NOTE.md",
                     "research/cm/CM_TEST_004.py", "docs/PROGRAMME_CHARTER.md",
                     "fixtures/formal/OTHER/Other.lean", "research/cm/../CM_TEST_004.md"):
            with self.subTest(path=path):
                self.assertFalse(self.eligible(self.files + [
                    {"filename": path, "status": "added", "sha": "f"*40}
                ]))
        self.assertFalse(self.eligible(self.files[:5]))
        self.assertFalse(self.eligible(self.files[5:]))
        self.assertFalse(self.eligible(self.files + [self.files[0]]))
        for mutation in ({"status": "removed"}, {"status": "modified"},
                         {"previous_filename": "governance/receipt.json"},
                         {"sha": "bad"}):
            self.assertFalse(self.eligible([{**self.files[0], **mutation}, *self.files[1:]]))

    def test_exact_envelope_fails_closed(self):
        for mutation in ({"draft": True}, {"state": "closed"}, {"changed_files": 8},
                         {"user": {"login": mod.APP_REVIEWER}},
                         {"base": {"ref": "develop", "sha": self.base}}):
            with self.assertRaises(mod.RoutineReviewError):
                mod.bounded_cm_research_not_applicable(
                    {**self.pr, **mutation}, self.files, self.head)
        with self.assertRaises(mod.RoutineReviewError):
            mod.bounded_cm_research_not_applicable(self.pr, self.files, "f"*40)

    def test_runtime_no_approval_and_stale_evidence(self):
        import io
        from contextlib import redirect_stdout
        for hostile in ("", "blob", "head", "base"):
            with self.subTest(hostile=hostile), tempfile.TemporaryDirectory() as tmp:
                event = Path(tmp) / "event.json"
                event.write_text(json.dumps({"inputs": {"pr_number": 3984}}))
                requests = []
                def api(method, path, *, token, payload=None):
                    self.assertEqual(method, "GET")
                    requests.append(path)
                    if path.endswith("/files?per_page=100"):
                        return copy.deepcopy(self.files)
                    self.assertTrue(path.endswith("/pulls/3984"))
                    pr = copy.deepcopy(self.pr)
                    if len(requests) > 2 and hostile in ("head", "base"):
                        pr[hostile]["sha"] = "f"*40
                    return pr
                def fetch(prefix, path, revision, token):
                    self.assertEqual(revision, self.head)
                    blob = next(row["sha"] for row in self.files if row["filename"] == path)
                    return b"candidate data", "f"*40 if hostile == "blob" else blob
                with patch.dict(os.environ, {"GITHUB_EVENT_PATH": str(event),
                                             "GITHUB_EVENT_NAME": "workflow_dispatch",
                                             "GITHUB_TOKEN": "read-only",
                                             "GITHUB_STEP_SUMMARY": ""}), \
                     patch.object(mod, "api", side_effect=api), \
                     patch.object(mod, "fetch_exact_file", side_effect=fetch), \
                     patch.object(mod, "exact_specialist_disposition") as specialist, \
                     patch.object(mod, "required_contexts_green") as gate, \
                     redirect_stdout(io.StringIO()) as stdout:
                    if hostile:
                        with self.assertRaises(mod.RoutineReviewError):
                            mod.main()
                        self.assertNotIn("NOT_APPLICABLE_NO_APPROVAL", stdout.getvalue())
                    else:
                        self.assertEqual(mod.main(), 0)
                        for text in ("NOT_APPLICABLE_NO_APPROVAL", self.head,
                                     '"app_approval": false',
                                     '"mathematical_certification": false',
                                     '"protected_checks_waived": false',
                                     '"admission_granted": false',
                                     "PENDING_BEFORE_CLAIM_PROMOTION"):
                            self.assertIn(text, stdout.getvalue())
                    specialist.assert_not_called()
                    gate.assert_not_called()


class ErdosBoundedReturnRoutingTests(unittest.TestCase):
    """Negative applicability for the observed #4107 mixed material closure."""
    def setUp(self):
        import hashlib
        self.hash = lambda raw: hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()
        self.head, self.base = "a"*40, "b"*40
        self.cohort = mod.PV_ROOT + "coverage/cohorts/0001-0100.json"
        self.evidence = [mod.PV_ROOT + "evidence/0007/" + name for name in (
            "B_BOUNDED_CAPACITY_PROOF_001.md", "B_BOUNDED_CAPACITY_REVIEW_001.json",
            "B_CAPACITY_REPLAY_001.json", "B_RETURN_BINDING_001.json", "B_SOURCE_GRAPH_001.json")]
        self.component = "governance/policy_components/erdos0007_capacity.json"
        self.companions = ["experiments/erdos_proof_verification/erdos0007_capacity.py", "tests/test_erdos0007_capacity.py"]
        self.old = {"items": [{"problem_id": 7, "triage_decision": "SELECTED_WITH_MANIFEST",
            "scope": "SOURCE_PROOF_OR_BOUNDED_RESULT", "mathcert_status": "NOT_SUBMITTED",
            "certification_ref": None, "closure_status": "IN_PROGRESS", "source_issue_body_sha256": "d"*64,
            "stage_work_items": {"A": {"work_status": "PROTECTED_ADMITTED", "protected_admission_ref": "grandchallenge/MATH-PROGRAMME@"+"c"*40},
                "B": {"task_id": "ERDOS-PV-0007-B", "work_status": "UNEXECUTED", "review_status": "NOT_REVIEWED", "evidence_refs": [],
                    "source_lock_receipt": None, "semantic_equivalence_receipt": None, "adversarial_review_receipt": None,
                    "blocker": None, "formal_replay_receipt": None, "axiom_report_receipt": None, "protected_admission_ref": None},
                "C": {"work_status": "UNEXECUTED"}, "D": {"work_status": "UNEXECUTED"}}},
            {"problem_id": 8, "unchanged": True}]}
        self.new = copy.deepcopy(self.old)
        self.new["items"][0]["stage_work_items"]["B"].update(work_status="VERIFIED_BOUNDED",
            review_status="ROLE_SCOPED_CRITICAL_PASS", evidence_refs=self.evidence+self.companions,
            source_lock_receipt=mod.PV_ROOT+"triage/0007.json", semantic_equivalence_receipt=self.evidence[0],
            adversarial_review_receipt=self.evidence[0], blocker="EXACT_KERNEL_REPLAY_REQUIRED")
        self.data = {path: b"unexecuted candidate material" for path in self.evidence+self.companions+list(mod.PV_VALIDATORS)}
        self.data[self.evidence[3]] = json.dumps({"record_type":"ERDOS_PV_B_CLAIM_AND_WORKER_RETURN/1", "assignment_id":"ERDOS-PV-0007-B",
            "source_issue_body_sha256":"d"*64, "candidate_not_protected":True}).encode()
        self.data[self.component] = json.dumps({"schema_version":"1.0.0", "component_id":"erdos0007_capacity",
            "shards":["contracts","repository-regression"], "depends_on":[],
            "paths":{"exact":self.companions,"prefixes":[],"test_prefixes":[]}}).encode()

    def envelope(self):
        self.data[self.cohort] = json.dumps(self.new).encode()
        files = [{"filename":path,"sha":self.hash(raw),"status":"modified" if path in mod.PV_VALIDATORS or path==self.cohort else "added"}
                 for path,raw in sorted(self.data.items())]
        pr = {"state":"open","draft":False,"changed_files":len(files),"head":{"sha":self.head,"repo":{"full_name":mod.REPOSITORY}},
              "base":{"sha":self.base,"ref":"main"},"user":{"login":"fyremael"}}
        return pr, files

    def fetch(self, prefix, path, revision, token):
        if revision == self.base:
            self.assertEqual(path,self.cohort)
            raw = json.dumps(self.old).encode()
        else:
            self.assertEqual(revision,self.head)
            raw = self.data[path]
        return raw,self.hash(raw)

    def evaluate(self, pr=None, files=None):
        if pr is None:
            pr,files=self.envelope()
        with patch.object(mod,"fetch_exact_file",side_effect=self.fetch):
            return mod.bounded_erdos_b_not_applicable(pr,files,self.head,token="read",prefix="/repos/test")

    def test_observed_eleven_file_manifest_is_nonapproval_only(self):
        pr,files=self.envelope()
        self.assertEqual(len(files),11)
        with self.assertRaisesRegex(mod.RoutineReviewError,"unresolved or mixed"):
            mod.specialist_domain_for_file_manifest(files)
        result=self.evaluate(pr,files)
        self.assertEqual(result["assignment_id"],"ERDOS-PV-0007-B")
        self.assertEqual(result["file_blobs"],{f["filename"]:f["sha"] for f in files})

    def test_rejects_material_outside_scope(self):
        for path in ("ci/agent_routine_review.py",".github/workflows/new.yml","governance/erdos_proof_verification/evidence/0008/B_OTHER.json",
                     "governance/erdos_proof_verification/evidence/0007/C_KERNEL.json","fixtures/formal/Proof.lean","docs/unknown.md"):
            with self.subTest(path=path):
                pr,files=self.envelope();files.append({"filename":path,"status":"added","sha":"a"*40});pr["changed_files"]+=1
                self.assertIsNone(self.evaluate(pr,files))
        for mutation in ({"status":"removed"},{"previous_filename":"other.json"},{"sha":"not-a-hash"}):
            pr,files=self.envelope();files[0].update(mutation)
            self.assertIsNone(self.evaluate(pr,files))
        pr,files=self.envelope();files.append(copy.deepcopy(files[-1]));pr["changed_files"]+=1
        self.assertIsNone(self.evaluate(pr,files))

    def test_rejects_claim_or_predecessor_changes(self):
        saved=copy.deepcopy(self.new)
        for field,value in (("mathcert_status","CERTIFIED"),("scope","FULL_ORIGINAL_CONJECTURE_SOLVED"),("closure_status","ADMITTED_BOUNDED_COMPLETE")):
            self.new=copy.deepcopy(saved);self.new["items"][0][field]=value
            self.assertIsNone(self.evaluate())
        for field,value in (("formal_replay_receipt","pretend"),("protected_admission_ref","main@fake"),("evidence_refs",[]),("work_status","PROTECTED_ADMITTED")):
            self.new=copy.deepcopy(saved);self.new["items"][0]["stage_work_items"]["B"][field]=value
            self.assertIsNone(self.evaluate())
        self.new=copy.deepcopy(saved);self.new["items"][1]["unchanged"]=False
        self.assertIsNone(self.evaluate())
        self.new=copy.deepcopy(saved);self.old["items"][0]["stage_work_items"]["A"]["work_status"]="VERIFIED_BOUNDED"
        self.new["items"][0]["stage_work_items"]["A"]=copy.deepcopy(self.old["items"][0]["stage_work_items"]["A"])
        self.assertIsNone(self.evaluate())

    def test_rejects_blob_or_envelope_drift(self):
        pr,files=self.envelope();files[0]["sha"]="f"*40
        with self.assertRaisesRegex(mod.RoutineReviewError,"blob mismatch"):
            self.evaluate(pr,files)
        pr,files=self.envelope();pr["changed_files"]+=1
        with self.assertRaisesRegex(mod.RoutineReviewError,"inventory incomplete"):
            self.evaluate(pr,files)

    def test_runtime_never_posts_approval_and_rechecks_head_and_base(self):
        import io
        from contextlib import redirect_stdout
        for drift in (None,"head","base"):
            with self.subTest(drift=drift), tempfile.TemporaryDirectory() as tmp:
                pr,files=self.envelope();event=Path(tmp)/"event.json";event.write_text(json.dumps({"inputs":{"pr_number":4107}}));calls=[]
                def api(method,path,*,token,payload=None):
                    self.assertEqual(method,"GET");calls.append(path)
                    if path.endswith("/files?per_page=100"): return copy.deepcopy(files)
                    self.assertTrue(path.endswith("/pulls/4107"));out=copy.deepcopy(pr)
                    if len(calls)>2 and drift:out[drift]["sha"]="f"*40
                    return out
                with patch.dict(os.environ,{"GITHUB_EVENT_PATH":str(event),"GITHUB_EVENT_NAME":"workflow_dispatch","GITHUB_TOKEN":"read","GITHUB_STEP_SUMMARY":""}), \
                     patch.object(mod,"api",side_effect=api), patch.object(mod,"fetch_exact_file",side_effect=self.fetch), \
                     patch.object(mod,"exact_specialist_disposition") as specialist, patch.object(mod,"required_contexts_green") as gate, redirect_stdout(io.StringIO()) as out:
                    if drift:
                        with self.assertRaises(mod.RoutineReviewError):mod.main()
                        self.assertNotIn("NOT_APPLICABLE_NO_APPROVAL",out.getvalue())
                    else:
                        self.assertEqual(mod.main(),0)
                        for value in ("NOT_APPLICABLE_NO_APPROVAL",'"review_posted": false','"app_approval": false','"mathematical_certification": false','"claim_promotion": false','"admission_granted": false','"protected_checks_waived": false'):
                            self.assertIn(value,out.getvalue())
                    specialist.assert_not_called();gate.assert_not_called()

    def test_rejects_inconsistent_return_and_component_manifest(self):
        original=self.data[self.evidence[3]]
        for field,value in (("assignment_id","ERDOS-PV-0008-B"),("candidate_not_protected",False),("source_issue_body_sha256","e"*64)):
            receipt=json.loads(original);receipt[field]=value;self.data[self.evidence[3]]=json.dumps(receipt).encode()
            self.assertIsNone(self.evaluate())
        self.data[self.evidence[3]]=original
        original=self.data[self.component]
        for field,value in (("shards",["contracts"]),("depends_on",["unrelated"]),("paths",{"exact":self.companions,"prefixes":["ci/"],"test_prefixes":[]})):
            component=json.loads(original);component[field]=value;self.data[self.component]=json.dumps(component).encode()
            self.assertIsNone(self.evaluate())
        self.data[self.component]=original
        pr,files=self.envelope();files=[f for f in files if f["filename"]!=self.companions[0]];pr["changed_files"]-=1
        self.assertIsNone(self.evaluate(pr,files))


class MethodologyReferenceRoutingTests(unittest.TestCase):
    """The SPS-shaped closure is classified, never approved."""

    def setUp(self):
        import hashlib
        self.hash = lambda b: hashlib.sha1(b"blob " + str(len(b)).encode() + b"\0" + b).hexdigest()
        self.article = "docs/research/structural_proof_seeking.md"
        self.index = mod.METHOD_INDEX
        self.charter = mod.METHOD_CHARTER
        self.reader = "docs/index.md"
        self.label = "Structural Proof-Seeking (SPS)"
        self.before = {
            self.index: b"# Methods\n\n## Research methods and standards\n\n- Old link\n",
            self.charter: b"# Charter\n\n## Articles\n\nUnchanged article.\n\n## Operational compact\n",
            self.reader: b"# Home\n\n## Foundations of inquiry\n\nExisting text.\n",
        }
        self.after = {
            self.article: ("# " + self.label + "\n\nMethod, not certification.\n").encode(),
            self.index: self.before[self.index].replace(
                b"- Old link", ("- [" + self.label +
                    "](../research/structural_proof_seeking.md) — the named GCL research method.\n\n- Old link").encode()),
            self.charter: self.before[self.charter].replace(
                b"## Operational compact", ("## Method of inquiry\n\n[" + self.label +
                    "](research/structural_proof_seeking.md) names the existing GCL research methodology, including the Enrichment–Transformation–Descent principle. It serves these articles without adding an approval or certification mechanism.\n\n## Operational compact").encode()),
            self.reader: self.before[self.reader].replace(
                b"Existing text.", ("[" + self.label +
                    "](research/structural_proof_seeking.md) is the GCL method.\n\nExisting text.").encode()),
        }
        self.pr = {"state": "open", "draft": False,
                   "head": {"sha": HEAD, "repo": {"full_name": mod.REPOSITORY}},
                   "base": {"ref": "main", "sha": BASE},
                   "user": {"login": "fyremael"}}

    def manifest(self):
        return [{"filename": path, "sha": self.hash(raw),
                 "status": "modified" if path in self.before else "added"}
                for path, raw in self.after.items()]

    def fetch(self, prefix, path, revision, token):
        self.assertIn(revision, (BASE, HEAD))
        raw = (self.before if revision == BASE else self.after)[path]
        return raw, self.hash(raw)

    def eligible(self, files=None):
        files = self.manifest() if files is None else files
        with patch.object(mod, "fetch_exact_file", side_effect=self.fetch):
            return mod.bounded_methodology_reference_not_applicable(
                {**self.pr, "changed_files": len(files)}, files, HEAD,
                token="read", prefix="/test")

    def test_byte_checked_sps_reference_closure(self):
        self.assertTrue(self.eligible())
        self.after.pop(self.charter)
        self.after.pop(self.reader)
        self.assertTrue(self.eligible())

    def test_operational_and_index_rewrites_are_rejected(self):
        for path, old, new in (
                (self.charter, b"Unchanged article.", b"Changed article."),
                (self.charter, b"without adding", b"while adding"),
                (self.index, b"- Old link", b"- Removed reference"),
                (self.index, b"../research/structural_proof_seeking.md", b"../research/other.md"),
                (self.reader, b"Existing text.", b"Changed claim."),
                (self.reader, b"is the GCL method.", b"<script>bad</script>"),
                (self.reader, b"research/structural_proof_seeking.md", b"research/other.md")):
            with self.subTest(path=path, replacement=new):
                saved = self.after[path]
                self.after[path] = saved.replace(old, new)
                self.assertNotEqual(saved, self.after[path])
                self.assertFalse(self.eligible())
                self.after[path] = saved

    def test_protected_specialist_and_unbound_companions_rejected(self):
        for path in ("ci/agent_routine_review.py", "docs/governance/CONTROL.md",
                     "docs/domains/rh_a26_why_the_proof_works.md",
                     "fixtures/formal/Proof.lean", "docs/research/another_method.md"):
            with self.subTest(path=path):
                rows = self.manifest() + [{"filename": path, "sha": "1"*40, "status": "added"}]
                self.assertFalse(self.eligible(rows))
        rows = self.manifest()
        rows[0]["sha"] = "0"*40
        with self.assertRaisesRegex(mod.RoutineReviewError, "blob does not match"):
            self.eligible(rows)

    def test_runtime_is_get_only_and_rechecks_head(self):
        for drift in (False, True):
            with self.subTest(drift=drift), tempfile.TemporaryDirectory() as temp:
                event = Path(temp)/"event.json"
                summary = Path(temp)/"summary.md"
                event.write_text(json.dumps({"inputs": {"pr_number": 4171}}))
                reads = []
                rows = self.manifest()
                def api(method, path, *, token, payload=None):
                    self.assertEqual(method, "GET")
                    if path.endswith("/files?per_page=100"):
                        return rows
                    if path.endswith("/pulls/4171"):
                        reads.append(path)
                        pr = copy.deepcopy(self.pr)
                        pr["changed_files"] = len(rows)
                        if drift and len(reads) > 1:
                            pr["head"]["sha"] = "f"*40
                        return pr
                    raise AssertionError(path)
                with patch.dict(os.environ, {"GITHUB_EVENT_PATH": str(event),
                        "GITHUB_EVENT_NAME": "workflow_dispatch",
                        "GITHUB_TOKEN": "read", "GITHUB_STEP_SUMMARY": str(summary)}):
                    with patch.object(mod, "api", side_effect=api), \
                         patch.object(mod, "fetch_exact_file", side_effect=self.fetch), \
                         patch.object(mod, "exact_specialist_disposition") as specialist, \
                         patch.object(mod, "required_contexts_green") as checks:
                        if drift:
                            with self.assertRaisesRegex(mod.RoutineReviewError, "changed during abstention"):
                                mod.main()
                            self.assertFalse(summary.exists())
                        else:
                            self.assertEqual(mod.main(), 0)
                            result = summary.read_text()
                            self.assertIn("methodology_note_with_byte_checked_reference_companions", result)
                            for field in ("app_approval", "claim_promotion", "review_posted",
                                          "admission_granted", "protected_checks_waived",
                                          "semantic_review_validated"):
                                self.assertIn('"' + field + '": false', result)
                        specialist.assert_not_called()
                        checks.assert_not_called()
