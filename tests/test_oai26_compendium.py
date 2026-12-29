"""OAI-26 source/claim-boundary checks (no theorem validation)."""
from __future__ import annotations

import copy
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "ci"))
import oai26_compendium as c


class DocumentaryCatalogueTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalogue = c.load_catalogue()

    def test_exact_source_coverage_and_noncontiguous_ids(self):
        f = self.catalogue["families"]
        self.assertEqual(len(f), 382)
        self.assertEqual(sum(len(x["manuscripts"]) for x in f), 764)
        new = [m for row in f for m in row["manuscripts"] if m.get("source_revision") == c.LATEST_PIN]
        self.assertEqual(len(new), 16)
        for m in new:
            self.assertRegex(m["sha256"], r"^[0-9a-f]{64}$")
            self.assertGreater(m["bytes"], 0)
        self.assertEqual(len([m for row in f for m in row["manuscripts"] if m.get("source_revision") == c.NOVEMBER_PIN]), 11)
        history = [m for row in f for m in row.get("historical_manuscripts", [])]
        self.assertEqual(len(history), 1)
        self.assertIn("VP-and-VNP-are-different-November-23", history[0]["pdf_path"])
        ids = {x["family_id"] for x in f}
        self.assertEqual(f[0]["family_id"], "001")
        self.assertEqual(f[-1]["family_id"], "387")
        self.assertEqual({f"{n:03d}" for n in range(1, 388)} - ids,
                         {"045", "061", "070", "123", "163"})

    def test_december_release_identity_and_prior_pins(self):
        families = self.catalogue["families"]
        self.assertEqual([len(f["manuscripts"]) for f in families[-6:]], [8, 3, 1, 4, 4, 8])
        self.assertEqual(sum(m.get("source_revision") == c.DECEMBER_04_PIN
                             for f in families for m in f["manuscripts"]), 6)
        delta = json.loads((ROOT / "governance/oai26_documentary/DECEMBER_12_SOURCE_DELTA.json").read_text())
        self.assertEqual(delta["previous_revision"], c.DECEMBER_04_PIN)
        self.assertEqual(delta["new_revision"], c.DECEMBER_12_PIN)
        self.assertEqual(delta["pdf_delta"], {"added": 12, "changed": 0, "removed": 0})
        self.assertEqual(len(delta["auxiliary_pdf_additions"]), 9)
        self.assertEqual(delta["added_manuscripts"], [m for f in families[-6:-3] for m in f["manuscripts"]])
        self.assertEqual(delta["current_index"]["pdf_paths"], 748)
        late = json.loads((ROOT / "governance/oai26_documentary/DECEMBER_27_SOURCE_DELTA.json").read_text())
        self.assertEqual(late["previous_revision"], c.DECEMBER_12_PIN)
        self.assertEqual(late["new_revision"], c.LATEST_PIN)
        self.assertEqual(late["pdf_delta"], {"added": 16, "changed": 0, "removed": 0})
        self.assertEqual(late["auxiliary_pdf_additions"], [])
        self.assertEqual(late["added_manuscripts"], [m for f in families[-3:] for m in f["manuscripts"]])
        self.assertEqual(late["current_index"]["pdf_paths"], 764)

    def test_source_lock_stale_rejected(self):
        j = copy.deepcopy(self.catalogue)
        j["source_lock"] = "0"*40
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "catalogue.json"
            p.write_text(json.dumps(j), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "source revision drift"):
                c.load_catalogue(p)

    def test_duplicate_path_rejected(self):
        j = copy.deepcopy(self.catalogue)
        j["families"][1]["manuscripts"][0]["pdf_path"] = j["families"][0]["manuscripts"][0]["pdf_path"]
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "catalogue.json"
            p.write_text(json.dumps(j), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "unique paths"):
                c.load_catalogue(p)

    def test_missing_family_and_unsafe_path_rejected(self):
        j = copy.deepcopy(self.catalogue)
        j["families"][1]["family_id"] = j["families"][0]["family_id"]
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "catalogue.json"
            p.write_text(json.dumps(j), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "duplicated"):
                c.load_catalogue(p)
        j = copy.deepcopy(self.catalogue)
        j["families"][0]["manuscripts"][0]["pdf_path"] = "preprints/../else.pdf"
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "catalogue.json"
            p.write_text(json.dumps(j), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "unsafe"):
                c.load_catalogue(p)

    def test_authored_drafts_have_six_sections(self):
        for n in ("001", "002", "003", "004", "005", "006", "007", "008", "009", "010", "012", "013", "014", "016", "019", "020", "022", "024", "026", "028", "030", "032", "034", "036", "038", "040", "042", "046", "048", "050", "052", "056", "058", "060", "066", "068", "072", "074", "076", "078", "080", "082", "084", "086", "088", "090", "092", "094", "096", "098", "100", "102", "104", "106", "108", "069", "071", "073", "075", "077", "079", "081", "083", "085", "087", "110", "112", "114", "116", "118", "120", "122", "124", "126", "128", "130", "132", "134", "136", "342", "376"):
            draft = (c.EDITORIAL / (n + ".md")).read_text(encoding="utf-8")
            c.validate_draft(draft, n)
            with self.assertRaises(ValueError):
                c.validate_draft(draft.replace(c.SECTIONS[1], ""), n)

    def test_admission_fail_closed(self):
        j = json.loads(c.ADMISSIONS.read_text(encoding="utf-8"))
        admitted = c.load_admissions()
        self.assertEqual(set(admitted), {'001', '002', '003', '004', '005', '006', '008', '011', '013', '019', '022', '025', '029', '031', '035', '038', '040', '050', '051', '052', '059', '063', '067', '069', '071', '073', '074', '075', '077', '078', '079', '081', '082', '083', '085', '086', '087', '378', '379', '380'})
        self.assertEqual(admitted["001"]["manuscript_sha256"],
                         "fead8152dee7a70a702fb217166f27d1c7e5cea40183f5580e3a47bfd21092a8")
        self.assertEqual(admitted["002"]["manuscript_sha256"],
                         "30cb8d56240dcaf234cdfe3e05cfc21fda94f65bf53e0d4e55ddaa551161b5c2")
        self.assertEqual(admitted["003"]["manuscript_sha256"],
                         "bf0ada32aec6f8e5cea7a069fa72edcb04836013c4d5f17f3748349c83639714")
        self.assertEqual(admitted["004"]["manuscript_sha256"],
                         "d5c23e0a128d6836bd3de392ce861864c8afef44f6843593bc8a17354c9d9629")
        self.assertEqual(admitted["005"]["manuscript_sha256"],
                         "972871081d0ba1f686b79e044fb10aa9d3406156e712571bc06eb0a925a60d8e")
        self.assertEqual(admitted["006"]["manuscript_sha256"],
                         "84badb815c57a21a3a93386a9c99599b988401de7b441b7c39c6289f72da54cb")
        self.assertEqual(admitted["011"]["manuscript_sha256"],
                         "aa0470408ce90b9f77b7bf49b47cbcb724760f29b6a30f1debd25554440da072")
        self.assertEqual(admitted["025"]["manuscript_sha256"],
                         "10400772409caa1d0427f90337b45ef9af7280d5b8237e383586e433c5f7567b")
        row = dict(family_id="007", manuscript_sha256="0"*64,
                   source_audit_url="https://github.com/grandchallenge/MATHFORGE/issues/332",
                   critic_evidence_url="https://github.com/grandchallenge/MATHFORGE/issues/333",
                   protected_admission_url="https://github.com/grandchallenge/MATH-PROGRAMME/issues/2850")
        j["admissions"].append(row)
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "admissions.json"
            p.write_text(json.dumps(j), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "stale editorial manuscript hash"):
                c.build(output_dir=Path(td)/"oai26", admissions_path=p)

    def test_complete_generation_and_cleanup(self):
        with tempfile.TemporaryDirectory() as td:
            out = Path(td) / "oai26"
            stats = c.build(output_dir=out)
            self.assertEqual(stats, dict(families=382, manuscript_paths=764,
                                         editorial_drafts=53, editorially_admitted=40,
                                         reference_only=289, generated_pages=383))
            self.assertEqual(len(list((out / "families").glob("*.md"))), 382)
            self.assertTrue((out / "families/377.md").exists())
            new_page = (out / "families/381.md").read_text()
            self.assertIn("REFERENCE_ONLY", new_page)
            self.assertIn("NO_CERTIFICATION", new_page)
            self.assertIn(c.DECEMBER_04_PIN, new_page)
            for n in ("382", "383", "384", "385", "386", "387"):
                added = (out / "families" / (n + ".md")).read_text()
                self.assertIn(c.DECEMBER_12_PIN if int(n) <= 384 else c.LATEST_PIN, added)
                self.assertIn("REFERENCE_ONLY", added)
                self.assertIn("NO_CERTIFICATION", added)
            admitted_page = (out / "families/001.md").read_text(encoding="utf-8")
            self.assertIn("EDITORIALLY_ADMITTED", admitted_page)
            self.assertIn("NO_CERTIFICATION", admitted_page)
            second_page = (out / "families/002.md").read_text(encoding="utf-8")
            self.assertIn("EDITORIALLY_ADMITTED", second_page)
            self.assertIn("NO_CERTIFICATION", second_page)
            third_page = (out / "families/003.md").read_text(encoding="utf-8")
            self.assertIn("EDITORIALLY_ADMITTED", third_page)
            self.assertIn("NO_CERTIFICATION", third_page)
            fourth_page = (out / "families/004.md").read_text(encoding="utf-8")
            self.assertIn("EDITORIALLY_ADMITTED", fourth_page)
            self.assertIn("NO_CERTIFICATION", fourth_page)
            fifth_page = (out / "families/005.md").read_text(encoding="utf-8")
            self.assertIn("EDITORIALLY_ADMITTED", fifth_page)
            self.assertIn("NO_CERTIFICATION", fifth_page)
            sixth_page = (out / "families/006.md").read_text(encoding="utf-8")
            self.assertIn("EDITORIALLY_ADMITTED", sixth_page)
            self.assertIn("NO_CERTIFICATION", sixth_page)
            for n in ("007", "009", "010", "012", "014", "016", "020", "024", "026", "028", "030", "032", "034", "036", "042", "046", "048", "056", "058", "060", "066", "068", "072", "076", "080", "084", "088", "090", "096", "102", "104", "108", "110", "112", "114", "116", "118", "120", "122", "124", "126", "128", "130", "132", "134", "136", "342", "376"):
                page = (out / "families" / (n+".md")).read_text(encoding="utf-8")
                self.assertIn("DRAFT_UNACCEPTED", page)
                self.assertIn("NO_CERTIFICATION", page)
            admitted_008 = (out / "families/008.md").read_text(encoding="utf-8")
            self.assertIn("EDITORIALLY_ADMITTED", admitted_008)
            self.assertIn("VERIFIED_WITHIN_EXPLICIT_SCOPE", admitted_008)
            self.assertIn("NO_CERTIFICATION", admitted_008)
            admitted_011 = (out / "families/011.md").read_text(encoding="utf-8")
            self.assertIn("EDITORIALLY_ADMITTED", admitted_011)
            self.assertIn("NO_CERTIFICATION", admitted_011)
            admitted_025 = (out / "families/025.md").read_text(encoding="utf-8")
            self.assertIn("EDITORIALLY_ADMITTED", admitted_025)
            self.assertIn("NO_CERTIFICATION", admitted_025)
            for n in ("079", "378", "379", "380"):
                page = (out / "families" / (n+".md")).read_text(encoding="utf-8")
                self.assertIn("EDITORIALLY_ADMITTED", page)
                self.assertIn(c.NOVEMBER_PIN, page)
                self.assertIn("NO_CERTIFICATION", page)
            history_page = (out / "families/379.md").read_text(encoding="utf-8")
            self.assertIn("Historical release (not a separate current indexed claim)", history_page)
            self.assertIn("VP-and-VNP-are-different-November-23-2026/paper.pdf", history_page)
            ref = (out / "families/377.md").read_text(encoding="utf-8")
            self.assertIn("REFERENCE_ONLY", ref)
            self.assertIn("FAMILY_SEMANTICS_UNREVIEWED", ref)
            self.assertIn("NO_CERTIFICATION", ref)
            c.clean(out)
            self.assertFalse((out / "catalogue.md").exists())
            self.assertFalse((out / "families").exists())


if __name__ == "__main__":
    unittest.main()
