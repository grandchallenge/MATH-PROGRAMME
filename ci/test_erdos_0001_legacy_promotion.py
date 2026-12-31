#!/usr/bin/env python3
"""Guard the individual source-hash-bound promotions of Erdős #1, #2 and #3.

This does not certify the mathematics or authorize future edits.
"""
import json
import tempfile
import unittest
from pathlib import Path

from erdos_compendium import LEGACY_EXEMPLARS, LEGACY_PROMOTION_SHA256, load_admissions, load_batch_admissions, manuscript

PIN = "64026cab37a6ba0bbe18d154ad64b38fe311d933dd0804e2c1a3414a9802cf78"

PIN2 = "5ba086f3883660dd00f3c7d08337f359c0246c3150afc4b1c47fcd051236fe3a"

PIN3 = "f3310aeb74100c53e478046a5839d3112c2eea946f5c6a81be0a6698bf8a154d"

def row(n, digest=PIN):
    return {
        "problem_id": n,
        "source_sha256": digest,
        "source_check": "https://github.com/grandchallenge/MATH-PROGRAMME/issues/1270#issuecomment-6249309294",
        "critical_review": "https://github.com/grandchallenge/MATH-PROGRAMME/issues/3251#issuecomment-6877698802",
        "protected_admission": "https://github.com/grandchallenge/MATH-PROGRAMME/pull/3327",
        "mkdocs_run": "https://github.com/grandchallenge/MATH-PROGRAMME/actions/runs/43591663103",
        "public_html_readback": "https://github.com/grandchallenge/MATH-PROGRAMME/issues/3251#issuecomment-6877705279",
    }

def accept(rows):
    with tempfile.TemporaryDirectory() as t:
        p = Path(t)/"admissions.json"
        p.write_text(json.dumps({"record_type": "ERDOS_COMPENDIUM_EDITORIAL_ADMISSIONS/1",
                                 "admissions": rows}))
        return load_admissions(p)

class LegacyPromotionTests(unittest.TestCase):
    def test_only_three_individual_legacy_promotions_whitelisted(self):
        self.assertEqual(LEGACY_EXEMPLARS, frozenset({1,2,3}))
        self.assertEqual(LEGACY_PROMOTION_SHA256, {1: PIN, 2: PIN2, 3: PIN3})

    def test_correctly_reviewed_exact_manuscript_is_eligible(self):
        self.assertEqual(accept([row(1)])[1]["source_sha256"], PIN)

    def test_change_one_byte_or_hash_must_reject(self):
        with self.assertRaises(ValueError):
            accept([row(1, "f"*64)])

    def test_only_exact_two_manuscript_eligible(self):
        import hashlib
        self.assertEqual(hashlib.sha256(manuscript(2).encode()).hexdigest(), PIN2)
        self.assertEqual(accept([row(2, PIN2)])[2]["source_sha256"], PIN2)
        for n, digest in ((2, PIN), (2, "f"*64), (1, PIN2), (3, PIN), (3, PIN2)):
            with self.subTest(problem=n, digest=digest), self.assertRaises(ValueError):
                accept([row(n, digest)])

    def test_v2_single_entry_promotion_does_not_open_other_legacy_ids(self):
        shared = row(2, PIN2)
        entry = {key: shared.pop(key) for key in ("problem_id", "source_sha256", "source_check")}
        batch = {"batch_id": "EC-LEGACY-0002-TEST", **shared, "entries": [entry]}
        with tempfile.TemporaryDirectory() as t:
            p = Path(t)/"admissions.json"
            def read():
                p.write_text(json.dumps({"record_type":"ERDOS_COMPENDIUM_EDITORIAL_ADMISSIONS/2",
                                         "admissions":[row(1)], "batches":[batch]}))
                return load_batch_admissions(p)
            self.assertEqual(set(read()), {1, 2})
            for n, digest in ((2, PIN), (2, "0"*64), (3, PIN2), (1, PIN)):
                entry.update(problem_id=n, source_sha256=digest)
                with self.subTest(problem=n, digest=digest), self.assertRaises(ValueError):
                    read()
            entry.update(problem_id=2, source_sha256=PIN2)
            batch.pop("public_html_readback")
            with self.assertRaises(ValueError):
                read()

    def test_two_missing_source_or_render_evidence_rejected(self):
        for field in ("source_check", "critical_review", "public_html_readback"):
            with self.subTest(field=field), self.assertRaises(ValueError):
                r = row(2, PIN2)
                r.pop(field)
                accept([r])


    def test_only_exact_three_manuscript_eligible(self):
        import hashlib
        self.assertEqual(hashlib.sha256(manuscript(3).encode()).hexdigest(), PIN3)
        self.assertEqual(accept([row(3, PIN3)])[3]["source_sha256"], PIN3)
        for n,digest in ((3,PIN),(3,PIN2),(3,"f"*64),(1,PIN3),(2,PIN3)):
            with self.subTest(problem=n,digest=digest), self.assertRaises(ValueError):
                accept([row(n,digest)])

    def test_v2_exact_three_missing_or_duplicate_evidence_fails_closed(self):
        shared=row(3,PIN3)
        entry={key:shared.pop(key) for key in ("problem_id","source_sha256","source_check")}
        batch={"batch_id":"EC-LEGACY-0003-TEST",**shared,"entries":[entry]}
        with tempfile.TemporaryDirectory() as t:
            p=Path(t)/"admissions.json"
            def read():
                p.write_text(json.dumps({"record_type":"ERDOS_COMPENDIUM_EDITORIAL_ADMISSIONS/2",
                                         "admissions":[row(1),row(2,PIN2)],"batches":[batch]}))
                return load_batch_admissions(p)
            self.assertEqual(set(read()),{1,2,3})
            for n,digest in ((3,PIN),(3,PIN2),(3,"0"*64),(1,PIN),(2,PIN2),(1,PIN3),(2,PIN3)):
                entry.update(problem_id=n,source_sha256=digest)
                with self.subTest(problem=n,digest=digest),self.assertRaises(ValueError):
                    read()
            entry.update(problem_id=3,source_sha256=PIN3)
            for field in ("source_check","critical_review","public_html_readback"):
                target=entry if field=="source_check" else batch
                val=target.pop(field)
                with self.subTest(field=field),self.assertRaises(ValueError):
                    read()
                target[field]=val
            batch["entries"].append(dict(entry))
            with self.assertRaises(ValueError):
                read()

    def test_duplicate_one_fails_closed(self):
        with self.assertRaises(ValueError):
            accept([row(1),row(1)])

    def test_missing_critical_review_fails_closed(self):
        x = row(1)
        x.pop("critical_review")
        with self.assertRaises(ValueError):
            accept([x])

    def test_missing_public_readback_fails_closed(self):
        x = row(1)
        x.pop("public_html_readback")
        with self.assertRaises(ValueError):
            accept([x])

    def test_invalid_source_review_url_fails_closed(self):
        x = row(1)
        x["source_check"] = "https://not-your-source.example"
        with self.assertRaises(ValueError):
            accept([x])

    def test_disallow_unsigned_review_token(self):
        x = row(1)
        x["critical_review"] = "UNREVIEWED"
        with self.assertRaises(ValueError):
            accept([x])

if __name__=="__main__":
    unittest.main()
