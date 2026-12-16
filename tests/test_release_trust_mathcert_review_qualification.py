"""Qualification of isolated native review rules; no production mutation."""
import copy
import subprocess
import tempfile
import unittest
from pathlib import Path
from ci import release_trust_mathcert_review_qualification as m


def source():
    return {"id": m.MAIN_RULESET, "name": "Cert profile - main",
            "target": "branch", "enforcement": "active", "bypass_actors": [],
            "conditions": {"ref_name": {"include": ["~DEFAULT_BRANCH"], "exclude": []}},
            "rules": [{"type": "deletion"}, {"type": "non_fast_forward"},
                      {"type": "pull_request", "parameters": {
                          "allowed_merge_methods": ["merge", "squash"],
                          "dismiss_stale_reviews_on_push": True,
                          "dismissal_restriction": {"allowed_actors": [], "enabled": False},
                          "require_code_owner_review": False,
                          "require_extra_approval_for_unattributed_changes": True,
                          "require_last_push_approval": True,
                          "required_approving_review_count": 1,
                          "required_review_thread_resolution": True,
                          "required_reviewers": []}},
                      {"type": "required_status_checks", "parameters": {
                          "do_not_enforce_on_create": False,
                          "required_status_checks": [{"context": c} for c in m.CHECKS],
                          "strict_required_status_checks_policy": False}}]}


class FakeClient:
    def __init__(self):
        self.main = source()
        self.tags = {"id": m.TAG_RULESET, "name": "Immutable release tags",
                     "target": "tag", "enforcement": "active", "bypass_actors": [],
                     "conditions": {"ref_name": {"include": ["~ALL"], "exclude": []}},
                     "rules": [{"type": "deletion"}]}
        self.canary = None
        self.sha = m.BASE_SHA
        self.writes = []

    def request(self, method, path, data=None):
        prefix = "/repos/" + m.REPO
        if method == "POST":
            self.writes.append((path, copy.deepcopy(data)))
            assert path == prefix + "/rulesets"
            self.canary = {"id": 123456789, **copy.deepcopy(data)}
            return self.canary
        assert method == "GET", (method, path)
        if path == prefix + f"/rulesets/{m.MAIN_RULESET}":
            return copy.deepcopy(self.main)
        if path == prefix + f"/rulesets/{m.TAG_RULESET}":
            return copy.deepcopy(self.tags)
        if path == prefix + "/git/ref/heads/" + m.CANARY_BRANCH:
            return {"ref": "refs/heads/" + m.CANARY_BRANCH, "object": {"sha": self.sha}}
        if path == prefix + "/rulesets?per_page=100":
            return [self.main, self.tags] + ([self.canary] if self.canary else [])
        if path == prefix + "/rulesets/123456789":
            return copy.deepcopy(self.canary)
        raise AssertionError(path)


class MathcertReviewQualificationTests(unittest.TestCase):
    def test_isolated_only_and_preserves_other_rules(self):
        original = source()
        planned = m.proposed_canary(original)
        self.assertEqual(planned["conditions"]["ref_name"]["include"],
                         ["refs/heads/" + m.CANARY_BRANCH])
        self.assertEqual(planned["bypass_actors"], [])
        restored = copy.deepcopy(planned)
        restored["name"] = original["name"]
        restored["conditions"] = original["conditions"]
        m.pr_rule(restored).update({"required_approving_review_count": 1,
                                    "require_last_push_approval": True,
                                    "required_reviewers": []})
        self.assertEqual(m.projection(restored), m.projection(original))

    def test_gitignore_reference_model(self):
        # Local model, NOT a claim about GitHub's native matching or renames.
        cases = {"MAINTENANCE-NOTES.md": False,
                 "docs/MAINTENANCE-NOTES.md": True,
                 "certificates/MAINTENANCE-NOTES.md": True,
                 "MAINTENANCE-NOTES.md.py": True,
                 "certificates/new.json": True, "evidence/replay.json": True,
                 "governance/new.json": True, ".github/workflows/ci.yml": True,
                 "ci/new.py": True, "MathCert/Claim.lean": True,
                 "UNKNOWN.md": True, ".hidden": True}
        with tempfile.TemporaryDirectory() as td:
            subprocess.run(["git", "init", "-q", td], check=True)
            Path(td, ".gitignore").write_text("\n".join(m.PATTERNS) + "\n")
            for path, required in cases.items():
                with self.subTest(path=path):
                    result = subprocess.run(["git", "-C", td, "check-ignore",
                                             "--no-index", "-q", path])
                    self.assertIn(result.returncode, (0, 1))
                    self.assertEqual(result.returncode == 0, required)

    def test_no_write_for_verify_and_drift(self):
        client = FakeClient()
        self.assertIsNone(m.qualification(client)["canary_ruleset_id"])
        self.assertEqual(client.writes, [])
        for mutation in ("head", "bypass", "checks", "last_push"):
            client = FakeClient()
            if mutation == "head": client.sha = "f"*40
            elif mutation == "bypass": client.main["bypass_actors"] = [{"actor_id": 1}]
            elif mutation == "checks": client.main["rules"][-1]["parameters"]["required_status_checks"].pop()
            else: m.pr_rule(client.main)["require_last_push_approval"] = False
            with self.subTest(mutation=mutation), self.assertRaises(ValueError):
                m.qualification(client, apply=True)
            self.assertEqual(client.writes, [])

    def test_apply_only_creates_canary_and_is_idempotent(self):
        client = FakeClient()
        before = copy.deepcopy(client.main)
        tags = copy.deepcopy(client.tags)
        result = m.qualification(client, apply=True)
        self.assertTrue(result["canary_created"])
        self.assertFalse(result["production_migration_authorized_to_apply"])
        self.assertFalse(result["provider_path_semantics_verified"])
        self.assertFalse(result["reserved_independence_verified"])
        self.assertEqual(client.main, before)
        self.assertEqual(client.tags, tags)
        self.assertEqual(len(client.writes), 1)
        self.assertFalse(m.qualification(client, apply=True)["canary_created"])
        self.assertEqual(len(client.writes), 1)

    def test_existing_canary_drift_is_not_repaired_by_mutation(self):
        client = FakeClient()
        m.qualification(client, apply=True)
        client.canary["conditions"]["ref_name"]["include"] = ["~DEFAULT_BRANCH"]
        with self.assertRaises(ValueError):
            m.qualification(client, apply=True)
        self.assertEqual(len(client.writes), 1)

class LastPushQualificationTests(unittest.TestCase):
    class Client(FakeClient):
        def __init__(self):
            super().__init__()
            self.sha = m.STAGE2_BASE
            self.canary = {"id": m.CANARY_RULESET, **m.proposed_canary(self.main)}

        def request(self, method, path, data=None):
            if path == "/repos/" + m.REPO + f"/rulesets/{m.CANARY_RULESET}":
                if method == "PUT":
                    self.writes.append((path, copy.deepcopy(data)))
                    self.canary = {"id": m.CANARY_RULESET, **copy.deepcopy(data)}
                else:
                    assert method == "GET"
                return copy.deepcopy(self.canary)
            return super().request(method, path, data)

    def test_one_field_strengthening_only(self):
        c = self.Client()
        before = copy.deepcopy(c.canary)
        main, tags = copy.deepcopy(c.main), copy.deepcopy(c.tags)
        out = m.qualify_last_push(c, apply=True)
        self.assertTrue(out["changed"])
        self.assertTrue(out["last_push_approval"])
        self.assertFalse(out["zero_approval_routine_merge_verified"])
        self.assertFalse(out["production_migration_authorized_to_apply"])
        self.assertEqual(c.main, main)
        self.assertEqual(c.tags, tags)
        m.pr_rule(before)["require_last_push_approval"] = True
        self.assertEqual(m.projection(c.canary), m.projection(before))
        self.assertEqual(len(c.writes), 1)
        self.assertFalse(m.qualify_last_push(c, apply=True)["changed"])
        self.assertEqual(len(c.writes), 1)

    def test_verify_read_only(self):
        c = self.Client()
        self.assertFalse(m.qualify_last_push(c)["last_push_approval"])
        self.assertEqual(c.writes, [])

    def test_drift_fails_before_write(self):
        for mutation in ("branch", "scope", "reviewers", "checks", "production"):
            c = self.Client()
            if mutation == "branch": c.sha = "f"*40
            elif mutation == "scope": c.canary["conditions"]["ref_name"]["include"] = ["~DEFAULT_BRANCH"]
            elif mutation == "reviewers": m.pr_rule(c.canary)["required_reviewers"] = []
            elif mutation == "checks": c.canary["rules"][-1]["parameters"]["required_status_checks"].pop()
            else: m.pr_rule(c.main)["require_last_push_approval"] = False
            with self.subTest(mutation=mutation), self.assertRaises(ValueError):
                m.qualify_last_push(c, apply=True)
            self.assertEqual(c.writes, [])
