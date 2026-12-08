#!/usr/bin/env python3
"""Queue Class cutover: targeted semantic, view, and fail-closed fixtures."""
import unittest
import json
from unittest.mock import patch, Mock
from pathlib import Path
from tempfile import TemporaryDirectory
from gcl_queue_class_cutover import classify, prepare, VIEW_FILTERS, PROJECT_ID, QUEUE_FIELD_ID, AVAILABLE_VIEW_ID, receipt_message, publish_readback, protected_rolling_critics, update_class_batch, guard_project_api_budget, BATCH_SIZE, execute

DIRECT = "gcl-pickup:direct-editorial"

def make_item(n,repo,title,labels,observed):
    return {
      "id":f"PVTI_{n}",
      "content":{
        "number":n,"title":title,"state":"OPEN",
        "repository":{"nameWithOwner":repo},
        "labels":{"totalCount":len(labels),"nodes":[{"name":x} for x in labels]}
      },
      "fieldValueByName":{"name":observed} if observed else None
    }

def project():
    return {
      "id": PROJECT_ID,
      "fields":{"nodes":[{"id":QUEUE_FIELD_ID,"name":"Queue Class",
        "options":[{"id":"optE","name":"Editorial"},{"id":"optM","name":"Mathematics"}]}]},
      "views":{"nodes":[{"id":AVAILABLE_VIEW_ID,"name":"AVAILABLE",
                            "filter":'is:open label:gcl-state:available'}]}
    }

class Contract(unittest.TestCase):
    def test_exact_bsd_source_review_route(self):
        repo = "grandchallenge/MATH-PROGRAMME"
        title = "BSD-53A1-SOURCE-REVIEW-001 — independently check the finite Kato witness normalization"
        labels = ["gcl-job", DIRECT, "gcl-role:source-audit", "gcl-collab:cooperative"]
        self.assertEqual(classify(make_item(4151, repo, title, labels, "Mathematics")),
                         ("Mathematics", "direct_editorial"))
        for number, subject, route in (
            (4152, title, labels), (4151, title + " altered", labels),
            (4151, "Ordinary editorial assignment", labels),
            (4151, title, labels[:-1]),
            (4151, title, labels + ["gcl-role:verify"]),
            (4151, title, labels + ["gcl-collab:independent"]),
            (4151, title, [x for x in labels if x != DIRECT]),
            (4152, "Unknown source audit", labels),
        ):
            with self.subTest(number=number, subject=subject, route=route), self.assertRaises(ValueError):
                classify(make_item(number, repo, subject, route, "Mathematics"))

    def test_available_view_is_issue_label_not_project_status(self):
        from gcl_queue_class_cutover import AVAILABLE_FILTER
        self.assertEqual(AVAILABLE_FILTER, "is:open label:gcl-state:available")
        self.assertEqual(project()["views"]["nodes"][0]["filter"], AVAILABLE_FILTER)
        contract = (Path(__file__).resolve().parents[1] /
                    "docs/operations/GCL_QUEUE_PICKUP_SEMANTICS.md").read_text()
        agents = (Path(__file__).resolve().parents[1] / "AGENTS.md").read_text()
        for text in (contract, agents):
            self.assertIn("is:open label:gcl-state:available", text)
            self.assertIn("Status", text)
            self.assertIn("unset", text.lower())
        # No Project Status = AVAILABLE query is part of the governed contract.
        self.assertNotIn("Status:AVAILABLE", AVAILABLE_FILTER)
        self.assertNotIn("Status=AVAILABLE", AVAILABLE_FILTER)

    def test_exact_closed_documentary_is_editorial_without_forged_pickup(self):
        title="Seven-documentary GitHub math rendering parity"
        good=make_item(2757,"grandchallenge/MATH-PROGRAMME",title,
                       ["gcl-job","gcl-collab:cooperative"],"Editorial")
        good["content"]["state"]="CLOSED"
        self.assertEqual(classify(good),("Editorial","historical_closed_no_pickup"))
        corrections,summary=prepare(project(),[good])
        self.assertEqual(corrections,[])
        self.assertEqual(summary["classes_expected"],{"Editorial":1})
        for change in ("state","title","labels","number"):
            bad=json.loads(json.dumps(good))
            if change=="state":bad["content"]["state"]="OPEN"
            elif change=="title":bad["content"]["title"]="Unrelated completed editorial task"
            elif change=="number":bad["content"]["number"]=2758
            else:
                bad["content"]["labels"]["nodes"].append({"name":"gcl-pickup:direct-editorial"})
                bad["content"]["labels"]["totalCount"]+=1
            with self.subTest(change=change), self.assertRaisesRegex(ValueError,"(closed editorial source identity drift|missing/contradictory direct pickup)"):
                classify(bad)
        unexpected=make_item(2758,"grandchallenge/MATH-PROGRAMME",title,
                              ["gcl-job","gcl-collab:cooperative"],"Editorial")
        unexpected["content"]["state"]="CLOSED"
        with self.assertRaisesRegex(ValueError,"missing/contradictory direct pickup"):
            classify(unexpected)

    def test_closed_receipt_is_archived_only_after_verified_terminal_comment(self):
        terminal={"id":6243549467,"body":"GCL-QUEUE-CLASS-CUTOVER-RECEIPT/FINAL-VERIFICATION — 2026-10-17\nScoped result: COMPLETE for this *receipt/readback* issue only"}
        responses=[{"state":"closed","comments":3},[terminal]]
        def run(argv,**kwargs):
            self.assertNotIn("--method",argv)
            if any("issues/2563/comments" in arg for arg in argv):
                return Mock(returncode=0,stdout=json.dumps(responses[1]))
            return Mock(returncode=0,stdout=json.dumps(responses[0]))
        from os import environ
        with patch.dict(environ,{"GH_TOKEN":"fake-app-test-token","GITHUB_RUN_ID":"39203531728",
                                 "GITHUB_SHA":"a"*40}),patch("gcl_queue_class_cutover.subprocess.run",side_effect=run) as subprocess_run:
            with TemporaryDirectory() as d:
                self.assertEqual(publish_readback(Path(d)/"no-current-receipt.json",2563),0)
                self.assertEqual(subprocess_run.call_count,2)
                responses[1]=[{"id":6243549467,"body":"INCOMPLETE"}]
                with self.assertRaisesRegex(RuntimeError,"closed receipt lacks exact terminal verification"):
                    publish_readback(Path(d)/"no-current-receipt.json",2563)

    def test_graphql_alias_batch_verifies_all_exact_item_ids(self):
        rows=[{"item_id":"PVTI_001","option":"a1"},
              {"item_id":"PVTI_002","option":"b2"}]
        with patch("gcl_queue_class_cutover.graphql") as graphql:
            graphql.return_value={"m0":{"projectV2Item":{"id":"PVTI_001"}},
                                  "m1":{"projectV2Item":{"id":"PVTI_002"}}}
            update_class_batch(rows)
            graphql.assert_called_once()
            mutation=graphql.call_args.args[0]
            self.assertIn("m0:updateProjectV2ItemFieldValue",mutation)
            self.assertIn("m1:updateProjectV2ItemFieldValue",mutation)
            self.assertEqual(graphql.call_args.kwargs["option1"],"b2")
            graphql.return_value["m1"]["projectV2Item"]["id"]="PVTI_wrong"
            with self.assertRaisesRegex(RuntimeError,"incorrect item ID"):
                update_class_batch(rows)
        with self.assertRaisesRegex(ValueError,"duplicate Project item"):
            update_class_batch([rows[0],rows[0]])
        with self.assertRaisesRegex(ValueError,"invalid Queue Class batch size"):
            update_class_batch(rows*(BATCH_SIZE//2+1))

    def test_exhausted_quota_never_enters_full_project_query(self):
        with TemporaryDirectory() as d, \
             patch.dict("os.environ",{"GH_TOKEN":"masked-test-token"}), \
             patch("gcl_queue_class_cutover.guard_project_api_budget",
                   side_effect=RuntimeError("Clerk rate budget insufficient")) as budget, \
             patch("gcl_queue_class_cutover.read_full_project") as project_read:
            with self.assertRaisesRegex(RuntimeError,"rate budget insufficient"):
                execute(True,Path(d)/"blocked.json")
            budget.assert_called_once_with(0)
            project_read.assert_not_called()

    def test_dry_run_does_not_consume_live_quota_guard(self):
        with TemporaryDirectory() as d, \
             patch("gcl_queue_class_cutover.guard_project_api_budget") as budget, \
             patch("gcl_queue_class_cutover.read_full_project",
                   return_value=(project(), [])), \
             patch("gcl_queue_class_cutover.reconcile_views"):
            self.assertEqual(execute(False,Path(d)/"preview.json"),0)
            budget.assert_not_called()

    def test_quota_guard_fails_before_mutations(self):
        def budget(graphql,core):
            return Mock(returncode=0,stdout=json.dumps({"resources":{
                "graphql":{"remaining":graphql},
                "core":{"remaining":core}}}))
        with patch("gcl_queue_class_cutover.subprocess.run") as run:
            run.return_value=budget(500,500)
            result=guard_project_api_budget(200)
            self.assertGreaterEqual(result["graphql_minimum"],200)
            self.assertEqual(result["graphql_remaining"],500)
            run.return_value=budget(10,500)
            with self.assertRaisesRegex(RuntimeError,"rate budget insufficient"):
                guard_project_api_budget(200)
            run.return_value=budget(500,0)
            with self.assertRaisesRegex(RuntimeError,"rate budget insufficient"):
                guard_project_api_budget(200)
            run.return_value=Mock(returncode=1,stderr="rate limited",stdout="")
            with self.assertRaisesRegex(RuntimeError,"preflight unavailable"):
                guard_project_api_budget(200)

    def test_erdos41_exact_math_direct_route_and_legacy_view_rejection(self):
        tracks=[
            (2790, "ERDOS-041-R41-A — fourth-order overlap propagation or counterexample", "gcl-role:constructive"),
            (2791, "ERDOS-041-R41-B — prove or refute a scale-owned capacity invariant", "gcl-role:constructive"),
            (2792, "ERDOS-041-R41-C — independent Pauli-level proof audit and falsification", "gcl-role:verify"),
            (2793, "ERDOS-041-R41-D — spectral moment-flow renormalization experiment", "gcl-role:constructive"),
        ]
        for n,title,role in tracks:
            with self.subTest(n=n):
                labels=["gcl-job",DIRECT,"gcl-collab:cooperative",role,"gcl-state:available"]
                good=make_item(n,"grandchallenge/MATH-PROGRAMME",title,labels,"Mathematics")
                self.assertEqual(classify(good),("Mathematics","direct_editorial"))
                self.assertEqual(prepare(project(),[good])[0],[])
                for bad_change in ("number","title","role","pickup","collab"):
                    bad=json.loads(json.dumps(good))
                    if bad_change=="number":bad["content"]["number"]=n+100
                    elif bad_change=="title":bad["content"]["title"]=title+" FALSE"
                    elif bad_change in ("role","pickup","collab"):
                        drop={"role":role,"pickup":DIRECT,"collab":"gcl-collab:cooperative"}[bad_change]
                        nodes=[x for x in bad["content"]["labels"]["nodes"] if x["name"]!=drop]
                        bad["content"]["labels"]["nodes"]=nodes
                        bad["content"]["labels"]["totalCount"]=len(nodes)
                    with self.assertRaises(ValueError):
                        classify(bad)
        stale=project()
        stale["views"]["nodes"][0]["filter"]='is:open "GCL State":AVAILABLE'
        with self.assertRaisesRegex(ValueError,"global AVAILABLE filter drift"):
            prepare(stale,[])

    def test_cross_class_same_pickup(self):
        src=make_item(1273,"grandchallenge/MATH-PROGRAMME",
          "[GCL-ERDOS] ERDOS-CATALOGUE-0004-S01 — prime gaps",
          ["gcl-job",DIRECT,"gcl-role:source-audit"],"Editorial")
        ed=make_item(2556,"grandchallenge/MATH-PROGRAMME",
          "EC-ED02 — Erdős #7 explanation",
          ["gcl-job",DIRECT,"gcl-role:constructive"],None)
        self.assertEqual(classify(src),("Mathematics","direct_editorial"))
        self.assertEqual(classify(ed),("Editorial","direct_editorial"))
        corrections,totals=prepare(project(),[src,ed])
        self.assertEqual(totals["classes_expected"],{"Mathematics":1,"Editorial":1})
        self.assertEqual({x["issue"] for x in corrections},{1273,2556})
        self.assertEqual({x["class"] for x in corrections},{"Editorial","Mathematics"})

    def test_source_role_is_not_always_mathematics(self):
        triage=make_item(1262,"grandchallenge/MATH-PROGRAMME",
          "MP-MATH-TYPO-ED07 — Complete public documentation defect triage outside named guides and documentaries",
          ["gcl-job",DIRECT,"gcl-role:source-audit"],"Mathematics")
        self.assertEqual(classify(triage),("Editorial","direct_editorial"))
        corrections,summary=prepare(project(),[triage])
        self.assertEqual(summary["classes_expected"],{"Editorial":1})
        self.assertEqual(corrections[0]["class"],"Editorial")
        # The exception is a single exact registered identity, not a broad
        # license to reclassify all source-audit work by role alone.
        forged=make_item(1262,"grandchallenge/MATH-PROGRAMME",
          "MP-MATH-TYPO-ED08 — Another source task",
          ["gcl-job",DIRECT,"gcl-role:source-audit"],"Editorial")
        with self.assertRaisesRegex(ValueError,"typography identity drift"):
            classify(forged)

    def test_all_ambiguous_items_are_reported_before_any_write(self):
        items=[
            make_item(1262,"grandchallenge/MATH-PROGRAMME",
              "MP-MATH-TYPO-ED07 — source defect triage",
              ["gcl-job",DIRECT,"gcl-role:source-audit"],"Mathematics"),
            make_item(9001,"grandchallenge/MATH-PROGRAMME",
              "Unknown source study",["gcl-job",DIRECT,"gcl-role:source-audit"],"Editorial"),
            make_item(9002,"grandchallenge/MATH-PROGRAMME",
              "Another unknown source",["gcl-job",DIRECT,"gcl-role:source-audit"],"Editorial"),
        ]
        with self.assertRaisesRegex(ValueError,"2 Project item.*ambiguous class") as exc:
            prepare(project(),items)
        self.assertIn("#9001",str(exc.exception))
        self.assertIn("#9002",str(exc.exception))

    def test_ordinary_project_issues_do_not_block_worker_reconciliation(self):
        ordinary=make_item(3393,"grandchallenge/MATH-PROGRAMME","Operations",[],None)
        job=make_item(42,"grandchallenge/MATHSOLVE","Worker",["gcl-job"],None)
        changes,summary=prepare(project(),[ordinary,job])
        self.assertEqual(summary["items"],2)
        self.assertEqual(summary["non_worker_items"],1)
        self.assertEqual(summary["classes_expected"],{"Mathematics":1})
        self.assertEqual([x["issue"] for x in changes],[42])
        for bad in (
            make_item(3393,"grandchallenge/MATH-PROGRAMME","Operations",["gcl-state:available"],None),
            make_item(3393,"grandchallenge/MATH-PROGRAMME","Operations",[],"Mathematics"),
        ):
            with self.assertRaisesRegex(ValueError,"ambiguous class"):
                prepare(project(),[bad,job])
        ordinary["content"]["labels"]["totalCount"]=1
        with self.assertRaisesRegex(ValueError,"ambiguous class"):
            prepare(project(),[ordinary,job])

    def test_blocker_text_is_published_without_success(self):
        receipt={"record_type":"GCL_QUEUE_CLASS_CUTOVER_RECEIPT",
                 "applied":False,"dry_run":False,
                 "blocker":"2 Project item(s) have ambiguous class: #9001 | #9002"}
        body=receipt_message(receipt,run_url="https://github.com/actions/runs/1",
                             protected_sha="f"*40)
        self.assertIn("BLOCKED / UNVERIFIED",body)
        self.assertIn("#9001",body)
        self.assertNotIn("**Project classification:** VERIFIED",body)

    def test_protected_rolling_critic_is_mathematics_even_with_direct_pickup(self):
        roster=protected_rolling_critics()
        self.assertEqual(len(roster),24)
        for n in (2520,2521,2536):
            p=roster[n]
            task=make_item(n,"grandchallenge/MATH-PROGRAMME",
               f"ERDOS {p} — critical source and lemma review of ERDOS-{p:03d}-BOUNDARY-001",
               ["gcl-job",DIRECT,"gcl-role:source-audit"],"Editorial")
            self.assertEqual(classify(task),("Mathematics","direct_editorial"))
        wrong=make_item(2520,"grandchallenge/MATH-PROGRAMME",
               "ERDOS 999 — critical source and lemma review of ERDOS-999-BOUNDARY-001",
               ["gcl-job",DIRECT,"gcl-role:source-audit"],"Editorial")
        with self.assertRaisesRegex(ValueError,"rolling critic identity drift"):
            classify(wrong)

    def test_second_exact_typography_source_triage_is_editorial(self):
        ed09=make_item(1264,"grandchallenge/MATH-PROGRAMME",
          "MP-MATH-TYPO-ED09 — Historical mathematical records: evidence-preserving typography triage",
          ["gcl-job",DIRECT,"gcl-role:source-audit"],"Mathematics")
        self.assertEqual(classify(ed09),("Editorial","direct_editorial"))
        self.assertEqual(prepare(project(),[ed09])[0][0]["class"],"Editorial")

    def test_mathsolve_pickup_unchanged(self):
        proof=make_item(999,"grandchallenge/MATHSOLVE","Proof",
                        ["gcl-job","gcl-state:available"],"Mathematics")
        self.assertEqual(classify(proof),("Mathematics","reservation_controlled"))
        self.assertEqual(prepare(project(),[proof])[0],[])

    def test_unknown_route_is_blocked(self):
        x=make_item(17,"grandchallenge/UNKNOWN","Editorial",["gcl-job",DIRECT],"Editorial")
        with self.assertRaisesRegex(ValueError,"unrecognized"):
            classify(x)
        x=make_item(1276,"grandchallenge/MATH-PROGRAMME","ERDOS-CATALOGUE-0007-S01",
                    ["gcl-job",DIRECT],"Editorial")
        with self.assertRaisesRegex(ValueError,"ambiguous"):
            classify(x)
        x=make_item(1279,"grandchallenge/MATH-PROGRAMME",
                    "[GCL-ERDOS] ERDOS-CATALOGUE-0010-S01",
                    ["gcl-job",DIRECT,"gcl-role:source-audit"],"Mathematics")
        x["content"]["labels"]["totalCount"]=999
        with self.assertRaisesRegex(ValueError,"truncated"):
            classify(x)

    def test_bad_project_identity_and_available_view(self):
        p=project();p["fields"]["nodes"][0]["id"]="WRONG"
        with self.assertRaisesRegex(ValueError,"Queue Class identity"):
            prepare(p,[])
        p=project();p["views"]["nodes"][0]["filter"]="is:open"
        with self.assertRaisesRegex(ValueError,"AVAILABLE filter drift"):
            prepare(p,[])

    def test_view_filter_contract(self):
        self.assertEqual(VIEW_FILTERS["EDITORIAL"],'is:open "Queue Class":Editorial')
        self.assertEqual(VIEW_FILTERS["MATHEMATICS"],'is:open "Queue Class":Mathematics')


    def test_cutover_receipt_requires_complete_post_readback(self):
        good={
            "record_type":"GCL_QUEUE_CLASS_CUTOVER_RECEIPT",
            "applied":True,"dry_run":False,
            "queue_field":QUEUE_FIELD_ID,"items":4,
            "classes_expected":{"Editorial":1,"Mathematics":3},
            "post_readback":{"items":4},
            "saved_view_ids":{"EDITORIAL":"view-1","MATHEMATICS":"view-2"},
            "global_available_view_unchanged":True,
            "corrections":3
        }
        args={"run_url":"https://github.com/grandchallenge/MATH-PROGRAMME/actions/runs/10",
              "protected_sha":"a"*40}
        text=receipt_message(good,**args)
        self.assertIn("**Project classification:** VERIFIED",text)
        self.assertIn("Mathematics: **3**",text)
        self.assertIn("active-worker capacity enforcement",text)
        for defect in (
            {"post_readback":{"items":3}},
            {"applied":False},
            {"saved_view_ids":{"EDITORIAL":"view-1"}},
            {"classes_expected":{"Editorial":4}},
            {"global_available_view_unchanged":False},
        ):
            candidate={**good,**defect}
            self.assertIn("BLOCKED / UNVERIFIED",receipt_message(candidate,**args))
        self.assertIn("BLOCKED / UNVERIFIED",receipt_message(None,**args))


    def test_erdos_pv_proof_verification_is_mathematics_direct_pickup(self):
        cases=[
            (3201, "ERDOS-PROOF-VERIFICATION-001 — end-to-end independent proof-verification coverage"),
            (3204, "ERDOS-PV-0248-S01 — Tao–Teräväinen Omega-to-omega bridge and external Lean kernel replay"),
            (3212, "ERDOS-PV-COVERAGE-0001-0100-A — source and scope reconciliation (100 problems)"),
            (3263, "ERDOS-PV-COVERAGE-1201-1221-D — documentary/protected admission and bounded closure (21)"),
            (3264, "ERDOS-PV-COVERAGE-GATE-001 — exhaustive 1,221-item validator and closed-world status gate"),
            (3208, "ERDOS-PV-GLOBAL-TRIAGE-001 — exhaustive catalogue source-audit to proof-verification reconciliation"),
        ]
        labels=["gcl-job",DIRECT,"gcl-role:verify",
                "gcl-collab:cooperative","gcl-state:available"]
        for n,title in cases:
            with self.subTest(n=n):
                good=make_item(n,"grandchallenge/MATH-PROGRAMME",title,labels,"Editorial")
                self.assertEqual(classify(good),("Mathematics","direct_editorial"))
                changes,summary=prepare(project(),[good])
                self.assertEqual(len(changes),1)
                self.assertEqual(changes[0]["class"],"Mathematics")
                self.assertEqual(summary["classes_expected"],{"Mathematics":1})
                good["fieldValueByName"]={"name":"Mathematics"}
                self.assertEqual(prepare(project(),[good])[0],[])

    def test_erdos_pv_invalid_route_is_not_editorial_fallback(self):
        title="ERDOS-PV-COVERAGE-0001-0100-B — independent proof and bounded-lemma verification (100)"
        labels=["gcl-job",DIRECT,"gcl-role:verify","gcl-collab:cooperative"]
        for drop in ("gcl-role:verify","gcl-collab:cooperative",DIRECT):
            with self.subTest(drop=drop):
                incomplete=[x for x in labels if x!=drop]
                case=make_item(3225,"grandchallenge/MATH-PROGRAMME",title,incomplete,"Mathematics")
                with self.assertRaises(ValueError):
                    classify(case)
        malformed=make_item(3225,"grandchallenge/MATH-PROGRAMME",
                            "ERDOS-PV-COVERAGE-0001-0100-B",labels,"Mathematics")
        with self.assertRaisesRegex(ValueError,"invalid Erdős proof-verification route"):
            classify(malformed)


if __name__=="__main__":
    unittest.main()
