import json
import unittest
from unittest.mock import Mock,patch
from pathlib import Path
import gcl_solve_board_status as m


def snapshot(status="Todo", state="OPEN", labels=("gcl-job","gcl-state:returned"), project=True):
    return {"number":1100,"state":state,"labels":{"nodes":[{"name":v} for v in labels]},
            "projectItems":{"nodes":[{"id":"item","project":{"id":m.PROJECT_ID},
                       "fieldValueByName":{"name":status}}] if project else []}}


class BoardTests(unittest.TestCase):
    def setUp(self):
        self.q=Mock()
        self.q.single_select_value.return_value="RETURNED"
        self.q.validated_item.return_value={"issue":1100,"state":"RETURNED","to_status":"Done","item_id":"item"}
    def test_delegates_lifecycle_and_preserves_real_status(self):
        for status in ("Todo","RETURNED",None,"Done"):
            row,why=m.candidate(self.q,1100,snapshot(status))
            self.assertEqual(row["from_status"],status)
            self.assertEqual(row["to_status"],"Done")
            self.assertIsNone(why)
        self.assertEqual(self.q.validated_item.call_count,4)
    def test_closed_untouched_and_stale_availability_rejected(self):
        self.assertEqual(m.candidate(self.q,1100,snapshot(state="CLOSED")),(None,"closed"))
        with self.assertRaisesRegex(ValueError,"terminal discovery"):
            m.candidate(self.q,1100,snapshot(state="CLOSED",labels=("gcl-state:available",)))
        self.q.issue_fields.assert_not_called()
    def test_no_project_creation(self):
        self.assertEqual(m.candidate(self.q,1100,snapshot(project=False)),(None,"historical_off_board"))
        self.q.single_select_value.return_value="AVAILABLE"
        with self.assertRaisesRegex(ValueError,"missing Project"):
            m.candidate(self.q,1100,snapshot(project=False,labels=("gcl-state:available",)))
    def test_unknown_status_and_duplicate_membership_rejected(self):
        with self.assertRaisesRegex(ValueError,"unknown board status"):
            m.candidate(self.q,1100,snapshot("invented"))
        x=snapshot()
        x["projectItems"]["nodes"]*=2
        with self.assertRaisesRegex(ValueError,"duplicate Project"):
            m.candidate(self.q,1100,x)
        self.q.validated_item.assert_not_called()
    def test_invalid_solve_custody_is_not_reinterpreted(self):
        self.q.validated_item.side_effect=ValueError("label/Issue Field conflict")
        with self.assertRaisesRegex(ValueError,"conflict"):
            m.candidate(self.q,1100,snapshot())
    def test_apply_requires_protected_context_and_exact_installation(self):
        with patch.dict("os.environ",{},clear=True):
            with self.assertRaisesRegex(ValueError,"protected Programme"):
                m.require_apply_context(self.q)
        env={"GITHUB_ACTIONS":"true","GITHUB_REPOSITORY":"grandchallenge/MATH-PROGRAMME",
             "GITHUB_REF":"refs/heads/main",
             "GITHUB_WORKFLOW_REF":"grandchallenge/MATH-PROGRAMME/.github/workflows/gcl-solve-board-status.yml@refs/heads/main"}
        with patch.dict("os.environ",env,clear=True):
            self.q.gh.return_value=json.dumps({"total_count":2,"repositories":[]})
            with self.assertRaisesRegex(ValueError,"scope drift"):
                m.require_apply_context(self.q)
            self.q.gh.return_value=json.dumps({"total_count":1,"repositories":[{"full_name":"grandchallenge/MATH-PROGRAMME"}]})
            m.require_apply_context(self.q)
    def test_schedule_and_rights(self):
        text=(Path(__file__).resolve().parents[1]/".github/workflows/gcl-solve-board-status.yml").read_text()
        for expected in ("cron: '43 * * * *'","environment: release-trust","repositories: MATH-PROGRAMME",
                         "permission-issues: read","permission-organization-projects: write","--apply --receipt"):
            self.assertIn(expected,text)
        self.assertNotIn("pull_request",text)
        self.assertNotIn("permission-issues: write",text)

if __name__=="__main__":
    unittest.main()
