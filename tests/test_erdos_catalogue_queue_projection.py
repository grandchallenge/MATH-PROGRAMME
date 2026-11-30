"""Fail-closed tests for the direct-editorial queue projector."""
import unittest
import copy
import json
import os
import sys
import tempfile
from pathlib import Path
from unittest.mock import patch
from ci import erdos_catalogue_queue_projection as mod
m = mod


class QueueProjectionTests(unittest.TestCase):
    def setUp(self):
        self.issue = 2491
        self.body = "RESULT/1\nASSIGNMENT_ID: ERDOS-CATALOGUE-1220-S01\n"
        import hashlib
        self.receipt = {"issue_number": self.issue, "problem_id": 1220,
                        "validation": "STRUCTURALLY_VALID_UNADJUDICATED",
                        "event_action": "created", "task_id": "ERDOS-CATALOGUE-1220-S01",
                        "comment_id": 77, "comment_body_sha256": hashlib.sha256(self.body.encode()).hexdigest()}
        self.report = {"tasks": [{"issue_number": self.issue, "task_id": self.receipt["task_id"]}],
                       "receipts": [self.receipt]}

    def test_project_edit_lost_ack_but_remote_applied_no_retry(self):
        import subprocess
        initial = {"id": "ITEM", "status": "Todo"}
        with patch.object(mod.subprocess, "run", side_effect=subprocess.CalledProcessError(1, "gh")) as run, \
             patch.object(mod, "issue_project_item", return_value={"id": "ITEM", "status": "RETURNED"}) as read:
            mod.apply_returned_project_status(self.issue, "PROJECT", initial, "FIELD", "RETURNED_OPTION")
        self.assertEqual(run.call_count, 1)
        read.assert_called_once_with(self.issue, "PROJECT")

    def test_project_edit_failure_without_remote_effect_propagates(self):
        import subprocess
        initial = {"id": "ITEM", "status": "Todo"}
        with patch.object(mod.subprocess, "run", side_effect=subprocess.CalledProcessError(1, "gh")) as run, \
             patch.object(mod, "issue_project_item", return_value={"id": "ITEM", "status": "Todo"}):
            with self.assertRaises(subprocess.CalledProcessError):
                mod.apply_returned_project_status(self.issue, "PROJECT", initial, "FIELD", "RETURNED_OPTION")
        self.assertEqual(run.call_count, 1)

    def test_project_edit_readback_failure_preserves_uncertainty(self):
        import subprocess
        with patch.object(mod.subprocess, "run", side_effect=subprocess.CalledProcessError(1, "gh")) as run, \
             patch.object(mod, "issue_project_item", side_effect=ConnectionError("read unavailable")):
            with self.assertRaises(ConnectionError):
                mod.apply_returned_project_status(self.issue, "PROJECT", {"id": "ITEM", "status": "Todo"}, "FIELD", "OPTION")
        self.assertEqual(run.call_count, 1)

    def test_project_edit_idempotent_when_already_returned(self):
        with patch.object(mod.subprocess, "run") as run:
            mod.apply_returned_project_status(self.issue, "PROJECT", {"id": "ITEM", "status": "RETURNED"}, "FIELD", "OPTION")
        run.assert_not_called()

    def test_issue_field_lost_ack_applied_once(self):
        import subprocess
        with patch.object(mod.subprocess, "run", side_effect=subprocess.TimeoutExpired("gh", 60)) as write, patch.object(mod, "source_issue_gcl_state", return_value="RETURNED") as read:
            mod.apply_returned_issue_field(self.issue, "AVAILABLE")
        write.assert_called_once()
        read.assert_called_once_with(self.issue)

    def test_issue_field_lost_ack_without_effect_raises(self):
        import subprocess
        with patch.object(mod.subprocess, "run", side_effect=subprocess.CalledProcessError(1, "gh")) as write, patch.object(mod, "source_issue_gcl_state", return_value="AVAILABLE"):
            with self.assertRaises(subprocess.CalledProcessError):
                mod.apply_returned_issue_field(self.issue, "AVAILABLE")
        write.assert_called_once()

    def test_issue_field_readback_unavailable_no_retry(self):
        import subprocess
        with patch.object(mod.subprocess, "run", side_effect=subprocess.CalledProcessError(1, "gh")) as write, patch.object(mod, "source_issue_gcl_state", side_effect=ConnectionError("offline")):
            with self.assertRaises(ConnectionError):
                mod.apply_returned_issue_field(self.issue, "AVAILABLE")
        write.assert_called_once()

    def test_issue_field_already_returned_no_write(self):
        with patch.object(mod.subprocess, "run") as write:
            mod.apply_returned_issue_field(self.issue, "RETURNED")
        write.assert_not_called()

    def test_label_delete_lost_ack_already_removed(self):
        import subprocess
        with patch.object(mod.subprocess, "run", side_effect=subprocess.TimeoutExpired("gh", 60)) as write, patch.object(mod, "gh", return_value={"labels": []}) as read:
            mod.remove_available_label(self.issue, {"gcl-state:available"})
        write.assert_called_once()
        read.assert_called_once()

    def test_label_delete_lost_ack_label_still_present(self):
        import subprocess
        with patch.object(mod.subprocess, "run", side_effect=subprocess.CalledProcessError(1, "gh")) as write, patch.object(mod, "gh", return_value={"labels": [{"name": "gcl-state:available"}]}):
            with self.assertRaises(subprocess.CalledProcessError):
                mod.remove_available_label(self.issue, {"gcl-state:available"})
        write.assert_called_once()

    def test_label_delete_readback_unavailable_no_retry(self):
        import subprocess
        with patch.object(mod.subprocess, "run", side_effect=subprocess.CalledProcessError(1, "gh")) as write, patch.object(mod, "gh", side_effect=ConnectionError("offline")):
            with self.assertRaises(ConnectionError):
                mod.remove_available_label(self.issue, {"gcl-state:available"})
        write.assert_called_once()

    def test_label_already_absent_no_write(self):
        with patch.object(mod.subprocess, "run") as write:
            mod.remove_available_label(self.issue, set())
        write.assert_not_called()

    def test_registry_bound_valid_receipt(self):
        self.assertEqual(mod.validate_receipt(self.report, self.issue)["comment_id"], 77)

    def test_duplicate_delivery_is_idempotent(self):
        receipt = mod.validate_receipt({**self.report, "receipts": [self.receipt, self.receipt]}, self.issue)
        self.assertEqual(self.receipt["comment_id"], receipt["comment_id"])

    def test_no_registry_binding_fail_closed(self):
        with self.assertRaises(ValueError):
            mod.validate_receipt({**self.report, "tasks": []}, self.issue)

    def test_invalid_result_fail_closed(self):
        bad = {**self.receipt, "validation": "REJECTED"}
        with self.assertRaises(ValueError):
            mod.validate_receipt({**self.report, "receipts": [bad]}, self.issue)

    def test_already_closed_done_return_is_terminal_and_never_demoted(self):
        def gh(*args):
            if args[1].endswith("/issues/2491"):
                return {"state":"closed","labels":[{"name":x} for x in
                        ("gcl-job","gcl-pickup:direct-editorial","gcl-role:source-audit")]}
            if args[1].endswith("/issues/comments/77"):
                return {"issue_url":"https://api.github.com/repos/grandchallenge/MATH-PROGRAMME/issues/2491",
                        "body":self.body}
            if args[1].endswith("/issues/2491/comments?per_page=100"):
                return []
            raise AssertionError(f"unexpected API: {args}")
        with patch.object(mod,"gh",side_effect=gh), \
             patch.object(mod,"project_metadata",return_value=("PROJECT","FIELD","RETURNED")), \
             patch.object(mod,"issue_project_item",return_value={"id":"ITEM","status":"Done"}), \
             patch.object(mod.subprocess,"run") as mutation:
            for dry in (False,True):
                receipt=mod.reconcile(self.report,self.issue,dry)
                self.assertEqual(receipt["target"],"PRESERVE_DONE")
                self.assertEqual(receipt["verified_status"],"Done")
                self.assertTrue(receipt["historical_terminal"])
                self.assertFalse(receipt["available_removed"])
            mutation.assert_not_called()

    def test_late_source_exception_blocks_closed_done_without_mutation(self):
        # Exact regression for #1836: Done preceded the Clerk's SOURCE_INTEGRITY
        # exception. Never mistake terminal queue state for accepted source.
        def gh(*args):
            if args[1].endswith("/issues/2491"):
                return {"state": "closed", "labels": [{"name": x} for x in
                    ("gcl-job", "gcl-pickup:direct-editorial", "gcl-role:source-audit")]}
            if args[1].endswith("/issues/comments/77"):
                return {"issue_url": "https://api.github.com/repos/grandchallenge/MATH-PROGRAMME/issues/2491",
                        "body": self.body}
            if args[1].endswith("/issues/2491/comments?per_page=100"):
                return [{"id": 6288214238,
                         "issue_url": "https://api.github.com/repos/grandchallenge/MATH-PROGRAMME/issues/2491",
                         "created_at": "2026-10-20T09:49:43Z",
                         "body": "GCL-RETURN-EXCEPTION/1\nTYPE: SOURCE_INTEGRITY\nREVIEW: REQUIRED, NO SOURCE ACCEPTANCE\n"}]
            raise AssertionError(f"unexpected API: {args}")
        with patch.object(mod, "gh", side_effect=gh), \
             patch.object(mod, "project_metadata", return_value=("PROJECT", "FIELD", "RETURNED")), \
             patch.object(mod, "issue_project_item", return_value={"id": "ITEM", "status": "Done"}), \
             patch.object(mod.subprocess, "run") as mutation:
            for dry in (False, True):
                with self.assertRaisesRegex(ValueError, "source exception requires protected review"):
                    mod.reconcile(self.report, self.issue, dry)
            mutation.assert_not_called()

    def test_terminal_exception_census_incomplete_fails_closed(self):
        with patch.object(mod, "gh", return_value=[{}] * 100):
            with self.assertRaisesRegex(ValueError, "census incomplete"):
                mod.verify_terminal_source_exception_custody(self.issue)

    def test_closed_returned_custody_is_preserved(self):
        def gh(*args):
            if args[1].endswith("/issues/2491"):
                return {"state":"closed","state_reason":"completed","labels":[{"name":x} for x in
                        ("gcl-job","gcl-pickup:direct-editorial","gcl-role:source-audit")]}
            if args[1].endswith("/issues/comments/77"):
                return {"issue_url":"https://api.github.com/repos/grandchallenge/MATH-PROGRAMME/issues/2491",
                        "body":self.body}
            if args[1].endswith("/issues/2491/comments?per_page=100"):
                return []
            raise AssertionError(args)
        with patch.object(mod,"gh",side_effect=gh), patch.object(mod,"project_metadata",return_value=("P","F","R")), patch.object(mod,"issue_project_item",return_value={"id":"I","status":"RETURNED"}), patch.object(mod,"source_issue_gcl_state",return_value="RETURNED"), patch.object(mod.subprocess,"run") as mutation:
            result=mod.reconcile(self.report,self.issue,False)
            self.assertEqual(result["verified_status"],"RETURNED")
            self.assertTrue(result["historical_terminal"])
            mutation.assert_not_called()

    def test_closed_done_stale_availability_is_repaired_without_demoting_done(self):
        labels={"gcl-job","gcl-pickup:direct-editorial","gcl-role:source-audit","gcl-state:available"}
        state={"reason":"completed","field":"AVAILABLE"}
        def gh(*args):
            path=args[1]
            if path.endswith("/issues/2491"):
                return {"state":"closed","state_reason":state["reason"],"labels":[{"name":x} for x in labels]}
            if path.endswith("/issues/comments/77"):
                return {"issue_url":"https://api.github.com/repos/grandchallenge/MATH-PROGRAMME/issues/2491","body":self.body}
            if path.endswith("/comments?per_page=100"):
                return []
            raise AssertionError(args)
        def field(n,current):
            state["field"]="RETURNED"
        def remove(n,old_labels):
            labels.discard("gcl-state:available")
        with patch.object(mod,"gh",side_effect=gh), \
             patch.object(mod,"project_metadata",return_value=("P","F","R")), \
             patch.object(mod,"issue_project_item",return_value={"id":"I","status":"Done"}), \
             patch.object(mod,"source_issue_gcl_state",side_effect=lambda n:state["field"]), \
             patch.object(mod,"apply_returned_issue_field",side_effect=field) as write_field, \
             patch.object(mod,"remove_available_label",side_effect=remove) as write_label, \
             patch.object(mod,"apply_returned_project_status") as write_project:
            preview=mod.reconcile(self.report,self.issue,True)
            self.assertTrue(preview["repair_stale_availability"])
            write_field.assert_not_called()
            write_label.assert_not_called()
            state["reason"]="not_planned"
            with self.assertRaisesRegex(ValueError,"non-completed closure"):
                mod.reconcile(self.report,self.issue,False)
            write_field.assert_not_called()
            state["reason"]="completed"
            result=mod.reconcile(self.report,self.issue,False)
            self.assertEqual(result["target"],"PRESERVE_DONE")
            self.assertEqual(result["verified_status"],"Done")
            self.assertEqual(result["verified_gcl_state"],"RETURNED")
            self.assertTrue(result["available_removed"])
            write_field.assert_called_once()
            write_label.assert_called_once()
            write_project.assert_not_called()
            replay=mod.reconcile(self.report,self.issue,False)
            self.assertEqual(replay["verified_status"],"Done")
            self.assertEqual(write_field.call_count,1)
            self.assertEqual(write_label.call_count,1)

    def test_closed_nonterminal_project_is_rejected_without_write(self):
        def gh(*args):
            if args[1].endswith("/issues/2491"):
                return {"state":"closed","labels":[{"name":x} for x in
                        ("gcl-job","gcl-pickup:direct-editorial","gcl-role:source-audit")]}
            if args[1].endswith("/issues/comments/77"):
                return {"issue_url":"https://api.github.com/repos/grandchallenge/MATH-PROGRAMME/issues/2491",
                        "body":self.body}
            raise AssertionError("unrecognized API")
        with patch.object(mod,"gh",side_effect=gh), \
             patch.object(mod,"project_metadata",return_value=("PROJECT","FIELD","RETURNED")), \
             patch.object(mod,"issue_project_item",return_value={"id":"ITEM","status":"Todo"}), \
             patch.object(mod.subprocess,"run") as mutation:
            with self.assertRaisesRegex(ValueError,"closed source return lacks terminal Done custody"):
                mod.reconcile(self.report,self.issue,False)
            mutation.assert_not_called()

    def test_issue_field_requires_exact_bound_identity(self):
        valid=[{"issue_field_name":"GCL State","issue_field_id":mod.GCL_STATE_FIELD,
                "single_select_option":{"name":"AVAILABLE"}}]
        with patch.object(mod,"gh",return_value=valid):
            self.assertEqual(mod.source_issue_gcl_state(self.issue),"AVAILABLE")
        for bad in ([],valid+valid,[{**valid[0],"issue_field_id":99}],
                    [{**valid[0],"single_select_option":{"name":"CANCELLED"}}]):
            with self.subTest(bad=bad), patch.object(mod,"gh",return_value=bad):
                with self.assertRaises(ValueError):
                    mod.source_issue_gcl_state(self.issue)

    def test_open_return_converges_project_issuefield_and_label(self):
        state={"project":"Todo","field":"AVAILABLE","labels":{
               "gcl-job","gcl-pickup:direct-editorial","gcl-role:source-audit",
               "gcl-state:available"}}
        writes=[]
        def gh(*args):
            path=args[1]
            if path.endswith("/issues/2491"):
                return {"state":"open","labels":[{"name":x} for x in state["labels"]]}
            if path.endswith("/issues/comments/77"):
                return {"issue_url":"https://api.github.com/repos/grandchallenge/MATH-PROGRAMME/issues/2491",
                        "body":self.body}
            if path.endswith("/issue-field-values"):
                return [{"issue_field_name":"GCL State",
                         "issue_field_id":mod.GCL_STATE_FIELD,
                         "single_select_option":{"name":state["field"]}}]
            raise AssertionError(path)
        def write(argv,**kw):
            writes.append((argv,kw))
            if argv[1]=="project":
                state["project"]="RETURNED"
            elif argv[3]=="POST":
                self.assertIn(str(mod.GCL_STATE_FIELD),kw["input"])
                state["field"]="RETURNED"
            elif argv[3]=="DELETE":
                state["labels"].remove("gcl-state:available")
            else:
                raise AssertionError(argv)
        with patch.object(mod,"gh",side_effect=gh), \
             patch.object(mod,"project_metadata",return_value=("PROJECT","FIELD","OPTION")), \
             patch.object(mod,"issue_project_item",
                side_effect=lambda n,p:{"id":"ITEM","status":state["project"]}), \
             patch.object(mod.subprocess,"run",side_effect=write):
            receipt=mod.reconcile(self.report,self.issue,False)
            self.assertEqual(receipt["verified_status"],"RETURNED")
            self.assertEqual(receipt["verified_gcl_state"],"RETURNED")
            self.assertTrue(receipt["available_removed"])
            self.assertEqual(len(writes),3)
            writes.clear()
            replay=mod.reconcile(self.report,self.issue,False)
            self.assertEqual(replay["verified_gcl_state"],"RETURNED")
            self.assertEqual(writes,[])

    @patch.object(mod, "graph")
    def test_missing_project_state_no_mutation(self, graphql):
        graphql.return_value = {"organization": {"projectV2": {
            "id": "PROJECT", "fields": {"pageInfo": {"hasNextPage": False},
            "nodes": [{"name": "Status", "id": "F", "options": [{"name": "Todo", "id": "T"}]}]}
        }}}
        with self.assertRaisesRegex(ValueError, "one RETURNED option"):
            mod.project_metadata()
        graphql.assert_called_once()

    @patch.object(mod, "graph")
    def test_targeted_project_membership_and_status(self, graphql):
        graphql.return_value = {"repository": {"issue": {
            "projectItems": {"pageInfo": {"hasNextPage": False}, "nodes": [
                {"id": "ITEM", "project": {"id": "PROJECT", "number": 2},
                 "fieldValueByName": {"name": "RETURNED"}}
            ]}
        }}}
        self.assertEqual(mod.issue_project_item(self.issue, "PROJECT"),
                         {"id": "ITEM", "status": "RETURNED"})
        self.assertEqual(graphql.call_count, 1)

    @patch.object(mod, "graph")
    def test_targeted_project_membership_ambiguity_fails_closed(self, graphql):
        graphql.return_value = {"repository": {"issue": {
            "projectItems": {"pageInfo": {"hasNextPage": True}, "nodes": []}
        }}}
        with self.assertRaisesRegex(ValueError, "paginated"):
            mod.issue_project_item(self.issue, "PROJECT")





class DurableProjectionReceiptTests(unittest.TestCase):
    def setUp(self):
        self.report = {"tasks": [], "receipts": []}

    def test_full_readback_is_only_verified_terminal_state(self):
        with tempfile.TemporaryDirectory() as temp, patch.object(mod, "reconcile", side_effect=[
            {"issue": 1, "target": "PRESERVE_DONE", "historical_terminal": True,
             "verified_status": "Done"},
            {"issue": 2, "target": "RETURNED", "verified_status": "RETURNED",
             "verified_gcl_state": "RETURNED", "available_removed": True},
        ]) as source:
            path = Path(temp, "projector.json")
            record, code = mod.project_source_returns(self.report, [1, 2],
                dry_run=False, receipt_path=path, report_digest="f" * 64)
            self.assertEqual(code, 0)
            self.assertEqual(record["status"], "VERIFIED")
            self.assertTrue(record["verified"] and record["complete"] and record["applied"])
            self.assertEqual(record["processed_count"], 2)
            self.assertEqual(record["preserved_done"], 1)
            self.assertEqual(record["verified_returned"], 1)
            self.assertIsNone(record["in_flight_issue"])
            self.assertEqual(json.loads(path.read_text()), record)
            source.assert_any_call(self.report, 1, False)
            source.assert_any_call(self.report, 2, False)

    def test_partial_then_failure_is_blocked_with_exact_progress(self):
        with tempfile.TemporaryDirectory() as temp, patch.object(mod, "reconcile", side_effect=[
            {"issue": 1, "target": "RETURNED", "verified_status": "RETURNED",
             "verified_gcl_state": "RETURNED", "available_removed": True},
            RuntimeError("authoritative Project status differs"),
        ]):
            path = Path(temp, "projector.json")
            record, code = mod.project_source_returns(self.report, [1, 2, 3],
                dry_run=False, receipt_path=path, report_digest="e" * 64)
            self.assertEqual(code, 1)
            self.assertEqual(record["status"], "BLOCKED")
            self.assertFalse(record["verified"] or record["complete"] or record["applied"])
            self.assertEqual(record["expected_issue_count"], 3)
            self.assertEqual(record["processed_count"], 1)
            self.assertEqual(record["in_flight_issue"], 2)
            self.assertIn("Project status differs", record["blocker"])
            self.assertEqual(json.loads(path.read_text()), record)

    def test_missing_postwrite_readback_blocks_instead_of_claiming_success(self):
        with tempfile.TemporaryDirectory() as temp, patch.object(mod, "reconcile",
            return_value={"issue": 1, "target": "RETURNED", "status_before": "Todo"}):
            path = Path(temp, "projector.json")
            record, code = mod.project_source_returns(self.report, [1],
                dry_run=False, receipt_path=path, report_digest="c" * 64)
            self.assertEqual(code, 1)
            self.assertEqual(record["status"], "BLOCKED")
            self.assertEqual(record["processed_count"], 0)
            self.assertEqual(record["in_flight_issue"], 1)
            self.assertFalse(record["verified"])
            self.assertIn("incomplete returned-state readback", record["blocker"])

    def test_dry_run_never_claims_operational_verification(self):
        with tempfile.TemporaryDirectory() as temp, patch.object(mod, "reconcile",
            return_value={"issue": 1, "target": "RETURNED", "dry_run": True}):
            path = Path(temp, "projector.json")
            record, code = mod.project_source_returns(self.report, [1],
                dry_run=True, receipt_path=path, report_digest="b" * 64)
            self.assertEqual(code, 0)
            self.assertEqual(record["status"], "DRY_RUN_ONLY")
            self.assertFalse(record["verified"] or record["complete"] or record["applied"])
            self.assertEqual(json.loads(path.read_text()), record)

    def test_duplicate_issues_fail_closed_before_mutation(self):
        with tempfile.TemporaryDirectory() as temp, patch.object(mod, "reconcile") as source:
            record, code = mod.project_source_returns(self.report, [1, 1],
                dry_run=False, receipt_path=Path(temp, "projector.json"),
                report_digest="a" * 64)
            self.assertEqual(code, 1)
            self.assertEqual(record["status"], "BLOCKED")
            self.assertIn("duplicate source issue IDs", record["blocker"])
            source.assert_not_called()

    def test_running_checkpoint_is_false_until_all_readbacks_finish(self):
        seen = []
        def snapshot(path, record):
            seen.append((record["status"], record["verified"],
                         record["processed_count"], record["in_flight_issue"]))
        with patch.object(mod, "persist_projection_receipt", side_effect=snapshot), \
             patch.object(mod, "reconcile", return_value={
                "issue": 5, "target": "PRESERVE_DONE",
                "verified_status": "Done", "historical_terminal": True,
             }):
            record, code = mod.project_source_returns(self.report, [5],
                dry_run=False, receipt_path=Path("/tmp/projection-no-write.json"),
                report_digest="a" * 64)
        self.assertEqual(code, 0)
        self.assertEqual(seen[0], ("RUNNING", False, 0, None))
        self.assertIn(("RUNNING", False, 0, 5), seen)
        self.assertEqual(seen[-1], ("VERIFIED", True, 1, None))


# The protected catalogue projector also reconciles completed critic returns.
c = mod
ROSTER = json.loads(c.ROSTER.read_text())

class ReviewCompletionTests(unittest.TestCase):
    def test_protected_roster_bindings(self):
        x=c.roster_rows(ROSTER)
        self.assertEqual(len(x),14)
        self.assertEqual(x[11]["issue"],2520)
        self.assertEqual(x[41]["issue"],2536)

    def test_wrong_issue_binding_fails(self):
        r=copy.deepcopy(ROSTER)
        next(x for x in r["items"] if x["problem_id"]==11)["source_critical_review_issue"]=9999
        with self.assertRaisesRegex(ValueError,"bound changed"):c.roster_rows(r)

    def test_original_result_required(self):
        r=copy.deepcopy(ROSTER)
        next(x for x in r["items"] if x["problem_id"]==11)["worker_result_comment_id"]=None
        with self.assertRaises(ValueError):c.roster_rows(r)

    def comment(self,text="REVISE",author="fyremael",i=13):
        return {"body":"GCL-CRITICAL-REVIEW/1\nDISPOSITION: "+text+"\n",
                "id":i,"html_url":"https://github.com/org/repo/issues/2520#issuecomment-"+str(i),
                "user":{"login":author}}

    def test_review_exact_disposition(self):
        v=c.parse_review if hasattr(c,"parse_review") else c.review_comment
        with patch.object(c.old,"gh",return_value=[self.comment()]):
            self.assertEqual(v(2520,"REVISE")["comment_id"],13)

    def test_review_wrong_actor_rejected(self):
        with patch.object(c.old,"gh",return_value=[self.comment(author="untrusted")]):
            with self.assertRaises(ValueError):c.review_comment(2520,"REVISE")

    def test_review_wrong_disposition_rejected(self):
        with patch.object(c.old,"gh",return_value=[self.comment()]):
            with self.assertRaises(ValueError):c.review_comment(2520,"SOURCE_ACCEPTED")

    def test_review_duplicates_rejected(self):
        with patch.object(c.old,"gh",return_value=[self.comment(),self.comment(i=14)]):
            with self.assertRaises(ValueError):c.review_comment(2520,"REVISE")

    def test_review_missing_and_pagination_rejected(self):
        with patch.object(c.old,"gh",return_value=[]):
            with self.assertRaises(ValueError):c.review_comment(2520,"REVISE")
        with patch.object(c.old,"gh",return_value=[self.comment()]*100):
            with self.assertRaises(ValueError):c.review_comment(2520,"REVISE")

    def mock_preflight(self,states=None,review_labels=False):
        states=states or {}
        def details(task, **kwargs):
            nr=task["issue"]
            closed=nr in states.get("closed",())
            return {"state":"closed" if closed else "open","state_reason":"completed" if closed else None,
                    "labels":[{"name":v} for v in
                 ([] if closed else ["gcl-state:available"])+["gcl-job","gcl-pickup:direct-editorial",
                  "gcl-role:source-audit"]+
                 ([c.CORRECTED_LABEL] if nr in c.COUNCIL_CORRECTIONS else [])+
                 ([c.REVISE_LABEL] if review_labels else [])]}
        def status(item):
            return {"name":states.get("project","Todo"),
                    "optionId":"option1" if states.get("project")=="RETURNED" else "option0"}
        patches=[
            patch.object(c.old,"verified_source_issue",side_effect=details),
            patch.object(c,"roster_rows",return_value=c.roster_rows(ROSTER)),
            patch.object(c,"status_options",return_value={"Todo":"option0","RETURNED":"option1"}),
            patch.object(c,"review_comment",return_value={"comment_id":1,"comment_sha256":"sha"}),
            patch.object(c,"council_correction",side_effect=lambda issue,problem:
                         {"comment_id":c.COUNCIL_CORRECTIONS[issue][1],"comment_sha256":"council-locked"}
                         if issue in c.COUNCIL_CORRECTIONS else None),
            patch.object(c.old,"issue_fields",return_value={"GCL State":states.get("issue","AVAILABLE")}),
            patch.object(c.old,"project_item_for_issue",return_value="item1"),
            patch.object(c.old,"project_status",side_effect=status),
        ]
        return patches

    def test_preflight_all_fourteen(self):
        from contextlib import ExitStack
        with ExitStack() as st:
            for p in self.mock_preflight():st.enter_context(p)
            d=c.preflight()
        self.assertEqual(len(d["rows"]),14)
        self.assertEqual(sum(x["disposition"]=="REVISE" for x in d["rows"]),5)

    def test_preflight_rejects_revision_label_on_accepted(self):
        from contextlib import ExitStack
        with ExitStack() as st:
            for p in self.mock_preflight(review_labels=True):st.enter_context(p)
            with self.assertRaisesRegex(ValueError,"(Council correction|source-accepted)"):c.preflight()

    def test_preflight_rejects_invalid_project_status(self):
        from contextlib import ExitStack
        with ExitStack() as st:
            for p in self.mock_preflight(states={"project":"In Progress"}):st.enter_context(p)
            with self.assertRaises(ValueError):c.preflight()

    def test_preflight_accepts_half_returned_state(self):
        from contextlib import ExitStack
        with ExitStack() as st:
            for p in self.mock_preflight(states={"project":"RETURNED","issue":"RETURNED"}):
                st.enter_context(p)
            self.assertEqual(c.preflight()["rows"][0]["gcl_state"],"RETURNED")

    def test_preflight_mixed_closed_and_open(self):
        from contextlib import ExitStack
        with ExitStack() as st:
            for p in self.mock_preflight(states={"project":"RETURNED","issue":"RETURNED","closed":[2520]}):
                st.enter_context(p)
            d=c.preflight()
        self.assertEqual(sum(r["closed_completed"] for r in d["rows"]),1)
        self.assertEqual(len(d["rows"]),14)

    def test_completed_docket_preserved_while_open_row_reconciles(self):
        from contextlib import ExitStack
        with ExitStack() as st:
            for p in self.mock_preflight(states={"project":"RETURNED","issue":"RETURNED","closed":[2520]}):
                st.enter_context(p)
            d=c.preflight()
            closed=next(r for r in d["rows"] if r["issue"]==2520)
            def issue(n):
                return {"state":"closed" if n==2520 else "open",
                        "state_reason":"completed" if n==2520 else None,
                        "labels":[{"name":c.CORRECTED_LABEL}] if n in c.COUNCIL_CORRECTIONS else []}
            st.enter_context(patch.object(c.old,"issue",side_effect=issue))
            st.enter_context(patch.object(c,"ensure_revision_label"))
            write=st.enter_context(patch.object(c,"mutation"))
            out=c.apply(d)
            self.assertEqual(len(out),14)
            self.assertTrue(next(r for r in out if r["issue"]==2520)["closed_completed"])
            self.assertEqual(write.call_count,13)
            self.assertTrue(all("/issues/2520/" not in call.args[1] for call in write.call_args_list))
            closed["available_label"]=True
            with patch.object(c.old,"issue",return_value={"state":"closed","state_reason":"not_planned","labels":[]}):
                with self.assertRaisesRegex(ValueError,"custody drift"):
                    c.apply(d)

    def test_apply_all_fourteen_and_replay(self):
        state={}
        rows=[]
        for n,(issue,disposition) in c.TARGET.items():
            state[issue]={"project":"Todo","field":"AVAILABLE",
                          "labels":{"gcl-state:available"} |
                              ({c.CORRECTED_LABEL} if issue in c.COUNCIL_CORRECTIONS else set())}
            rows.append({"problem":n,"issue":issue,"disposition":disposition,
                         "comment":{"comment_id":issue,"comment_sha256":"stable"},
                         "project_item":"item"+str(issue),"project_status":"Todo",
                         "gcl_state":"AVAILABLE","available_label":True,
                         "revise_label":False,
                         "council_correction":({"comment_id":c.COUNCIL_CORRECTIONS[issue][1],
                                                "comment_sha256":"council-locked"}
                                               if issue in c.COUNCIL_CORRECTIONS else None)})
        snap={"rows":rows,"returned_option":"optionRETURNED"}
        writes=[]
        def fake_mutation(*args,data=None):
            writes.append(args)
            if args[0]=="project":
                issue=int(args[args.index("--id")+1].removeprefix("item"))
                state[issue]["project"]="RETURNED"
            else:
                issue=int(args[1].split("/issues/")[1].split("/")[0])
                if "issue-field-values" in args[1]:
                    self.assertEqual(data["issue_field_values"][0]["value"],"RETURNED")
                    state[issue]["field"]="RETURNED"
                elif args[1].endswith("gcl-state%3Aavailable"):
                    state[issue]["labels"].discard("gcl-state:available")
                else:
                    self.assertEqual(data,{"labels":[c.REVISE_LABEL]})
                    state[issue]["labels"].add(c.REVISE_LABEL)
        def label_issue(issue):
            return {"state":"open","labels":[{"name":n} for n in state[issue]["labels"]]}
        def status(item):
            issue=int(item.removeprefix("item"))
            return {"name":state[issue]["project"],"optionId":"optionRETURNED"}
        with patch.object(c,"ensure_revision_label"), \
             patch.object(c,"mutation",side_effect=fake_mutation), \
             patch.object(c.old,"project_item_for_issue",side_effect=lambda issue:"item"+str(issue)), \
             patch.object(c.old,"project_status",side_effect=status), \
             patch.object(c.old,"issue_fields",side_effect=lambda issue:{"GCL State":state[issue]["field"]}), \
             patch.object(c.old,"issue",side_effect=label_issue), \
             patch.object(c,"review_comment",side_effect=lambda issue,d:{"comment_id":issue,"comment_sha256":"stable"}), \
             patch.object(c,"council_correction",side_effect=lambda issue,problem:
                          {"comment_id":c.COUNCIL_CORRECTIONS[issue][1],"comment_sha256":"council-locked"}
                          if issue in c.COUNCIL_CORRECTIONS else None):
            result=c.apply(snap)
            self.assertEqual(len(result),14)
            self.assertEqual(sum(x["source_correction_accepted"] for x in result),5)
            self.assertEqual(sum(x["source_correction_open"] for x in result),0)
            self.assertEqual(len(writes),14*3)
            for r in rows:
                r["project_status"]="RETURNED"
                r["gcl_state"]="RETURNED"
                r["available_label"]=False
                r["revise_label"]=False
            writes.clear()
            result2=c.apply(snap)
            self.assertEqual(len(result2),14)
            self.assertEqual(writes,[])

    def test_protected_council_corrections_accept_only_bot_exact_sources(self):
        for issue,(problem,comment_id,prefix,material,pr) in c.COUNCIL_CORRECTIONS.items():
            lines=[prefix,f"ERDOS_PROBLEM: {problem}",f"REVIEW_ISSUE: #{issue}",
                   "DISPOSITION: SOURCE_CORRECTION_ACCEPTED",
                   f"PROTECTED_SOURCE_LOCK_PR: https://github.com/grandchallenge/MATH-PROGRAMME/pull/{pr}",
                   material,"MATHEMATICAL_CERTIFICATION: FALSE",
                   "OPEN_PROBLEM_STATUS: UNCHANGED"]
            good={"id":comment_id,"body":"\n".join(lines)+"\n",
                  "html_url":f"https://github.com/grandchallenge/MATH-PROGRAMME/issues/{issue}#issuecomment-{comment_id}",
                  "user":{"login":"gcl-council-clerk[bot]"}}
            with self.subTest(issue=issue),patch.object(c.old,"gh",return_value=[good]):
                self.assertEqual(c.council_correction(issue,problem)["comment_id"],comment_id)
            for bad in (
                {**good,"user":{"login":"fyremael"}},
                {**good,"body":good["body"].replace(material,"SHA_CHANGED")},
                {**good,"id":comment_id+1},
            ):
                with self.subTest(issue=issue,mutation=str(bad.get("id"))), patch.object(c.old,"gh",return_value=[bad]):
                    with self.assertRaises(ValueError):
                        c.council_correction(issue,problem)
        with self.assertRaises(ValueError):
            c.council_correction(2522,41)

    def test_apply_guards_untrusted_environment_without_preflight(self):
        with tempfile.TemporaryDirectory() as tmp:
            with patch.dict("os.environ",{},clear=True), patch.object(c,"preflight") as pre,                  patch.object(sys,"argv",["controller","--apply","--receipt",tmp+"/receipt.json"]):
                self.assertEqual(c.review_completion_main(),1)
                pre.assert_not_called()
                d=json.loads(Path(tmp,"receipt.json").read_text())
                self.assertIn("untrusted apply context",d["error"])
                self.assertFalse(d["applied"])

    def test_dry_run_no_mutations(self):
        with tempfile.TemporaryDirectory() as tmp:
            with patch.object(c,"preflight",return_value={"rows":[]}),                  patch.object(c,"apply") as apply,                  patch.object(sys,"argv",["controller","--dry-run","--receipt",tmp+"/r.json"]):
                self.assertEqual(c.review_completion_main(),0)
                apply.assert_not_called()
                d=json.loads(Path(tmp,"r.json").read_text())
                self.assertTrue(d["complete"])
                self.assertFalse(d["applied"])



from ci import erdos_catalogue_programme_intake as intake

class LateExceptionRecoveryTest(unittest.TestCase):
    def setUp(self):
        self.issue = 1836
        self.cid = 6288214238
        self.body = ("GCL-RETURN-EXCEPTION/1\nISSUE: 1836\n"
                     "PROBLEM: 565\nTYPE: SOURCE_INTEGRITY\n"
                     "REVIEW: REQUIRED, NO SOURCE ACCEPTANCE\n"
                     "DETAIL: duplicate or unsafe header EVIDENCE_AUTHORITY\n")
        self.e = {"action":"created",
                  "repository":{"full_name":m.LATE_REPO},
                  "issue":{"number":self.issue},
                  "comment":{"id":self.cid,"body":self.body,
                             "user":{"login":m.LATE_BOT}}}
        self.env={"GITHUB_ACTIONS":"true","GITHUB_REPOSITORY":m.LATE_REPO,
                  "GITHUB_REF":"refs/heads/main",
                  "GITHUB_EVENT_NAME":"issue_comment",
                  "GCL_RETURN_FASTPATH_CONTROL":"protected-main"}
        self.live={"issue_url":f"https://api.github.com/repos/{m.LATE_REPO}/issues/{self.issue}",
                   "body":self.body,"user":{"login":m.LATE_BOT}}
        self.registry={"issues":[{"issue_number":self.issue,"problem_id":565}]}

    def fixture(self, directory):
        p=Path(directory)/"event.json"
        p.write_text(json.dumps(self.e))
        return p

    def test_reject_wrong_clerk_issue_and_corpus(self):
        with tempfile.TemporaryDirectory() as d, patch.dict(os.environ,self.env), \
            patch.object(intake,"load_registry",return_value=self.registry), \
            patch.object(m,"gh",return_value=self.live):
            path=self.fixture(d)
            self.assertEqual(m.late_exception_bound_event(path)[:2],(self.issue,self.cid))
            for bad in ("other-user","not-clerk"):
                self.e["comment"]["user"]["login"]=bad
                path.write_text(json.dumps(self.e))
                with self.assertRaisesRegex(ValueError,"untrusted"):
                    m.late_exception_bound_event(path)
            self.e["comment"]["user"]["login"]=m.LATE_BOT
            self.e["issue"]["number"]=9999
            path.write_text(json.dumps(self.e))
            with self.assertRaises(ValueError):
                m.late_exception_bound_event(path)

    def test_closed_done_is_reopened_and_project_returns(self):
        with tempfile.TemporaryDirectory() as d, patch.dict(os.environ,self.env), \
            patch.object(intake,"load_registry",return_value=self.registry):
            path=self.fixture(d)
            state={"issue":"closed","status":"Done"}
            def gh(*args):
                if args[1].endswith(f"/issues/comments/{self.cid}"):
                    return self.live
                if args[1].endswith(f"/issues/{self.issue}"):
                    return {"state":state["issue"],"labels":[{"name":x} for x in
                        ("gcl-job","gcl-pickup:direct-editorial","gcl-role:source-audit")]}
                raise AssertionError(args)
            def metadata(): return ("PROJECT","FIELD","OPTION")
            def item(*args): return {"id":"ITEM","status":state["status"]}
            def update_project(*args): state["status"]="RETURNED"
            def patch_issue(*args,**kwargs):
                state["issue"]="open"
                return None
            with patch.object(m,"gh",side_effect=gh), \
                patch.object(m,"project_metadata",side_effect=metadata), \
                patch.object(m,"issue_project_item",side_effect=item), \
                patch.object(m,"apply_returned_project_status",side_effect=update_project), \
                patch.object(m,"source_issue_gcl_state",return_value="RETURNED"), \
                patch.object(m,"apply_returned_issue_field"), \
                patch.object(m,"remove_available_label"), \
                patch.object(m.subprocess,"run",side_effect=patch_issue) as mutation:
                receipt=m.late_exception_run("capture",path,Path(d))
                self.assertFalse(receipt["source_semantics_accepted"])
                first=m.late_exception_run("restore",path,Path(d))
                self.assertEqual(first["status"],"VERIFIED_SOURCE_REVIEW_PENDING")
                self.assertEqual(first["issue_state"],"open")
                self.assertEqual(first["project_status"],"RETURNED")
                self.assertFalse(first["source_review_complete"])
                self.assertEqual(mutation.call_count,1)
                # Idempotent reentry must not repeat the issue PATCH.
                again=m.late_exception_run("restore",path,Path(d))
                self.assertEqual(again["status"],"VERIFIED_SOURCE_REVIEW_PENDING")
                self.assertEqual(mutation.call_count,1)

    def test_missing_protected_control_is_fail_closed(self):
        with tempfile.TemporaryDirectory() as d, patch.dict(os.environ,self.env), \
            patch.object(intake,"load_registry",return_value=self.registry), \
            patch.object(m,"gh",return_value=self.live):
            p=self.fixture(d)
            m.late_exception_run("capture",p,Path(d))
            with patch.dict(os.environ,{"GCL_RETURN_FASTPATH_CONTROL":""}):
                with self.assertRaisesRegex(ValueError,"protected Council Clerk control"):
                    m.late_exception_run("restore",p,Path(d))


class Source565TerminalResolutionTests(unittest.TestCase):
    """Offline hostile replay of exact, immutable #1836 Clerk and worker sources."""

    @classmethod
    def setUpClass(cls):
        base = Path(__file__).resolve().parents[1]
        cls.comments = json.loads((base / "tests/fixtures/erdos_565/comments.json").read_text())
        cls.resolution = json.loads((base / "governance/source_erdos_565/TERMINAL_SOURCE_RESOLUTION.json").read_text())
        cls.review = json.loads((base / "governance/source_erdos_565/EXCEPTION_REVIEW.json").read_text())

    def fake_gh(self, *, comments=None, resolution=None, review=None):
        import base64, hashlib
        comment_rows = copy.deepcopy(comments if comments is not None else self.comments)
        doc = copy.deepcopy(resolution if resolution is not None else self.resolution)
        earlier = copy.deepcopy(review if review is not None else self.review)
        def file_payload(data):
            b=(json.dumps(data,indent=2,ensure_ascii=False)+"\n").encode()
            return {"type":"file","encoding":"base64","content":base64.b64encode(b).decode(),
                    "sha":hashlib.sha1(f"blob {len(b)}\0".encode()+b).hexdigest()}
        def gh(*args):
            path=args[1]
            if path.endswith("TERMINAL_SOURCE_RESOLUTION.json?ref=main"):
                return file_payload(doc)
            if path.endswith("EXCEPTION_REVIEW.json?ref=main"):
                return file_payload(earlier)
            if path.endswith("/pulls/3429"):
                return {"merged_at":"2026-11-17T02:04:06Z",
                        "merge_commit_sha":"ae737b6fcb87edbf0a31067ee0e30c1a5688f2b9"}
            if path.endswith("/issues/1836/comments?per_page=100"):
                return comment_rows
            raise AssertionError(f"unexpected source API: {path}")
        return gh

    def test_actual_source_resolution_allows_terminal_source_custody(self):
        with patch.object(mod,"gh",side_effect=self.fake_gh()):
            self.assertIsNone(mod.verify_terminal_source_exception_custody(1836))
            self.assertFalse(mod.verify_protected_exception_resolution(1836,self.comments)["math_certification"])

    def test_authority_is_protected_main_not_comment_or_candidate(self):
        def missing(*args):
            if args[1].endswith("TERMINAL_SOURCE_RESOLUTION.json?ref=main"):
                raise RuntimeError("404 protected source")
            return self.fake_gh()(*args)
        with patch.object(mod,"gh",side_effect=missing):
            with self.assertRaisesRegex(RuntimeError,"404"):
                mod.verify_terminal_source_exception_custody(1836)

    def test_historical_comment_edit_rejected(self):
        comments=copy.deepcopy(self.comments)
        comments[-1]["body"]+="\npost-capture edit"
        with patch.object(mod,"gh",side_effect=self.fake_gh(comments=comments)):
            with self.assertRaisesRegex(ValueError,"source comment"):
                mod.verify_terminal_source_exception_custody(1836)

    def test_wrong_actor_rejected(self):
        comments=copy.deepcopy(self.comments)
        comments[1]["user"]["login"]="other-worker"
        with patch.object(mod,"gh",side_effect=self.fake_gh(comments=comments)):
            with self.assertRaisesRegex(ValueError,"source comment"):
                mod.verify_terminal_source_exception_custody(1836)

    def test_disposition_cannot_certify_or_change_math(self):
        doc=copy.deepcopy(self.resolution)
        doc["resolution"]["mathematical_certification"]=True
        with patch.object(mod,"gh",side_effect=self.fake_gh(resolution=doc)):
            with self.assertRaisesRegex(ValueError,"claim boundary"):
                mod.verify_terminal_source_exception_custody(1836)

    def test_reviewed_original_cannot_be_accepted(self):
        doc=copy.deepcopy(self.resolution)
        doc["exception"]["status"]="ORIGINAL_NOW_VALID"
        with patch.object(mod,"gh",side_effect=self.fake_gh(resolution=doc)):
            with self.assertRaisesRegex(ValueError,"claim boundary"):
                mod.verify_terminal_source_exception_custody(1836)

    def test_second_clerk_exception_blocks_resolved_terminal(self):
        comments=copy.deepcopy(self.comments)
        another=copy.deepcopy(comments[1])
        another["id"]=6288214239
        comments.append(another)
        with patch.object(mod,"gh",side_effect=self.fake_gh(comments=comments)):
            with self.assertRaisesRegex(ValueError,"source exception requires protected review"):
                mod.verify_terminal_source_exception_custody(1836)

    def test_source_review_blob_or_content_drift_rejected(self):
        previous=copy.deepcopy(self.review)
        previous["source_record"]["clerk_exception"]["sha256"]="0"*64
        with patch.object(mod,"gh",side_effect=self.fake_gh(review=previous)):
            with self.assertRaisesRegex(ValueError,"protected identity drift"):
                mod.verify_terminal_source_exception_custody(1836)

    def test_other_issue_not_whitelisted(self):
        with patch.object(mod,"gh",side_effect=lambda *args: [
            {"id":12,"body":"GCL-RETURN-EXCEPTION/1\nREVIEW: REQUIRED\n",
             "issue_url":"https://api.github.com/repos/grandchallenge/MATH-PROGRAMME/issues/999"}]):
            with self.assertRaisesRegex(ValueError,"source exception requires protected review"):
                mod.verify_terminal_source_exception_custody(999)


class QueueReplayRoutingTests(unittest.TestCase):
    def test_historical_typography_activation_is_explicit_opt_in(self):
        workflow = (Path(__file__).resolve().parents[1] /
                    ".github/workflows/erdos-catalogue-queue-projection.yml").read_text()
        self.assertIn("  workflow_dispatch:\n    inputs:\n      typography_ed08_activation:", workflow)
        self.assertIn("        type: boolean\n        default: false", workflow)
        gate = "github.event_name == 'workflow_dispatch' && inputs.typography_ed08_activation == true"
        for name in (
            "Checkout protected MATHSOLVE controller",
            "Validate bounded controller and apply authorized queue transition",
            "Preserve verifiable controller result or failure log",
            "Record exact ED08 activation receipt on campaign issue",
        ):
            condition = workflow.split("- name: " + name + "\n", 1)[1].splitlines()[0].strip()
            self.assertIn(gate, condition)
        self.assertNotIn("contains(github.event.head_commit.message, 'ED08')", workflow)
        self.assertIn("if: github.event_name != 'issue_comment'", workflow)

if __name__ == "__main__":
    unittest.main()
