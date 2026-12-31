"""Reader-facing pages must be accurate, navigable, and distinct from proof authority."""
import json
import re
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
DOCS=ROOT/"docs"


class PublicExplanatoryPagesTests(unittest.TestCase):
    def test_arithmetic_tensor_opening_dependency_map(self):
        text = (DOCS / "oai26/arithmetic_tensor_geometry.md").read_text()
        start = text.index('id="arithmetic-tensor-dependency-map"')
        end = text.index("</figure>", start)
        figure = text[start:end]
        self.assertLess(end, text.index("## I. One relationship, three sites"))
        self.assertEqual(figure.count('class="atg-stage"'), 5)
        self.assertEqual(figure.count('class="atg-transition"'), 4)
        self.assertEqual(figure.count('class="atg-evidence"'), 5)
        for term in ("Theorems 1.1 and 5.3", "Theorem 1.1 and Corollary 1.2",
                     "Theorem A.1", "Theorem H.1", "Theorems 5.5 and 6.1",
                     "Corollary 7.2 and Theorem 7.3",
                     "Not inferred from the two-error inequality alone",
                     "outside published Comparator scope",
                     "does not verify the full manuscript dependency chain"):
            self.assertIn(term, figure)
        self.assertIn(".atg-dependency", (DOCS / "stylesheets/f379-plates.css").read_text())
        self.assertLess(len(re.sub(r"<[^>]*>", " ", figure).split()), 340)
        anchors = re.findall(r'href="#([^"]+)"', figure)
        self.assertEqual(len(set(anchors)), 9)
        for anchor in anchors:
            self.assertTrue(any(re.sub(r"[^a-z0-9 -]", "", h.lower()).replace(" ", "-") == anchor
                                for h in re.findall(r"^#{2,3} (.+)$", text, re.M)), anchor)

    def test_arithmetic_tensor_visual_sequence(self):
        text = (DOCS / "oai26/arithmetic_tensor_geometry.md").read_text()
        self.assertEqual(re.findall(r'class="plate-number">Figure (\d+) ·', text),
                         [str(n) for n in range(1, 11)])
        figures = re.findall(r'<figure class="f379-plate atg-visual" id="([^"]+)">([\s\S]*?)</figure>', text)
        self.assertEqual(len(figures), 9)
        self.assertEqual(len({name for name, _ in figures}), 9)
        for name, body in figures:
            self.assertIn("<figcaption>", body, name)
            for path in re.findall(r'<img src="([^"]+)"', body):
                self.assertTrue((DOCS / "oai26/arithmetic_tensor_geometry" / path).resolve().is_file(), path)
        self.assertIn("hatched bar is an upper bound", text)
        self.assertIn("not a pointwise bound", text)
        self.assertIn("not a demonstration of Theorem H.1", text)
        self.assertTrue((ROOT / "governance/oai26_documentary/ARITHMETIC_TENSOR_VISUAL_BRIEF.md").is_file())

    def test_arithmetic_tensor_equal_flattenings_example(self):
        # The supports of distinct rows are disjoint for all three cuts.
        for d in range(2, 13):
            support = {(0,j,j) for j in range(1,d)} | {(j,0,j) for j in range(1,d)} | {(j,j,0) for j in range(1,d)}
            for i in range(3):
                rows = [{tuple(t[k] for k in range(3) if k != i)
                         for t in support if t[i] == j} for j in range(d)]
                self.assertTrue(all(rows))
                self.assertEqual(sum(map(len,rows)), len(set.union(*rows)))
        # Conditional price separation, after exponentiating twice.
        self.assertLess(255**2 * 3**3, 256**3)


    def test_shared_frontier_and_staleness(self):
        import sys
        import tempfile
        sys.path.insert(0, str(ROOT / "ci"))
        import public_frontier_hook as h
        data, stale = h.load()
        # A newer source is a visible warning, not automatic claim promotion.
        self.assertTrue(set(stale) <= {r["id"] for r in data["campaigns"]})
        self.assertGreaterEqual(len(data["campaigns"]), 12)
        for page in h.PAGES:
            self.assertEqual((DOCS / page).read_text().count(h.MARKER), 1)
        self.assertEqual((DOCS / "index.md").read_text().count(h.DATE), 1)
        from types import SimpleNamespace
        rendered = {}
        for page in ("index.md", "CURRENT_WORK.md", "SHOWCASE.md", "dispatches/index.md"):
            text = (DOCS / page).read_text()
            rendered[page] = h.on_page_markdown(text, SimpleNamespace(file=SimpleNamespace(src_uri=page)), None, None)
        self.assertEqual(rendered["index.md"].count('class="home-research-boundary"'), len(h.FEATURED_IDS))
        self.assertEqual(rendered["CURRENT_WORK.md"].count('class="home-research-boundary"'), len(data["campaigns"]))
        self.assertEqual(rendered["SHOWCASE.md"].count('class="home-research-boundary"'), 0)
        self.assertEqual(rendered["dispatches/index.md"].count('class="home-research-boundary"'), 0)
        self.assertLess(rendered["index.md"].index("## Mathematical developments"), rendered["index.md"].index("## Current frontier"))
        self.assertNotIn('class="home-pipeline"', rendered["index.md"])
        sample = data["campaigns"][0]["id"]
        html = h.render(data, [sample])
        self.assertIn("Source has changed", html)
        self.assertIn("not certification", html)
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "a.md").write_text("before")
            old = h.digest(root, ["*.md"])
            (root / "b.md").write_text("new successor")
            self.assertNotEqual(old, h.digest(root, ["*.md"]))
            (root / "b.md").unlink()
            (root / "a.md").write_text("after")
            self.assertNotEqual(old, h.digest(root, ["*.md"]))

    def test_documentary_library_complete_and_pdf_first(self):
        text=(DOCS/"documentaries/index.md").read_text(encoding="utf8")
        manifest=json.loads((DOCS/"documentaries/ARTIFACT_MANIFEST.json").read_text())
        published=manifest["volumes"]
        self.assertEqual(len(published),9)
        self.assertIn("## Read the books",text)
        self.assertLess(text.index("## Read the books"),text.index("## Sources and publication records"))
        self.assertEqual(text.count("[Download PDF ("),8)
        self.assertIn("PDF_RELEASES.json",text)
        self.assertIn("no compiled original PDF exists",text)
        for volume in published:
            with self.subTest(volume=volume["slug"]):
                self.assertIn(f'[Source]({volume["source_record"]})',text)
                self.assertIn(f'[Edition]({volume["edition_record"]})',text)
                self.assertTrue((DOCS/"documentaries"/volume["web_page"]).is_file())
                self.assertTrue((DOCS/"documentaries"/volume["edition_record"]).is_file())
        self.assertIn("The Poincaré volume reconstructs an established theorem",text)
        self.assertIn("do **not** announce solutions",text)
        self.assertIn("The web editions and their illustrated plates are under reconstruction",text)

    def test_current_work_links_and_closed_tasks_not_misrepresented(self):
        text=(DOCS/"CURRENT_WORK.md").read_text()
        for anchor in ['id="bsd-001--literal-p2-inverse-limit-replay"',
                       'id="vgse-001--mechanical-semantics"']:
            self.assertIn(anchor,text)
        self.assertIn("WP60S*, is **closed**",text)
        self.assertIn("The larger [BSD research programme]",text)
        self.assertIn("576-dimensional space",text)
        self.assertIn("four independent ways",text)
        self.assertIn("[#662]",text)
        self.assertIn("is **complete**",text)
        self.assertIn("not necessarily a solved mathematical problem",text)
        for link in ('MATHSOLVE/issues/215','MATHSOLVE/issues/245',
                     'MATH-PROGRAMME/issues/964','MATH-PROGRAMME/issues/1179',
                     'MATH-PROGRAMME/issues/1162','MATH-PROGRAMME/issues/55'):
            self.assertIn(link,text)
        self.assertNotIn("Complete WP60S by one of",text)
        self.assertNotIn("AUTHORIZED_RESEARCH_EXECUTION",text)

    def test_estate_explains_all_eight_domains_and_provenance(self):
        text=(DOCS/"domains/index.md").read_text()
        self.assertEqual(len(re.findall(r"^\| \[",text,re.M)),8)
        for slug in ('union_closed','navier_stokes','hodge','birch_swinnerton_dyer',
                     'poincare_reconstruction','yang_mills','p_vs_np','riemann_hypothesis'):
            self.assertIn(f'({slug}.md)',text)
            self.assertTrue((DOCS/"domains"/f'{slug}.md').is_file())
        self.assertIn("**Solved**; historical reconstruction",text)
        self.assertIn("does **not** mean that GCL has solved",text)
        self.assertIn("blob/main/DOMAIN_REGISTRY.yaml",text)
        self.assertTrue((ROOT/"DOMAIN_REGISTRY.yaml").is_file())

    def test_atlas_explains_stages_before_jargon(self):
        text=(DOCS/"PROGRAMME_ATLAS.md").read_text()
        self.assertIn("# How GCL Studies a Mathematical Question",text)
        for term in ("MATHFORGE","MATHSOLVE","MATHCERT"):
            self.assertIn(term,text)
        self.assertIn("A proof begins with a clear question",text)
        self.assertIn("A formal proof and the ordinary-language claim",text)
        self.assertIn("A counterexample",text)
        self.assertIn("not mathematical implications",text)
        self.assertIn("(assets/claim-state-transition.svg)",text)
        self.assertTrue((DOCS/"assets/claim-state-transition.svg").is_file())

    def test_evidence_boundaries_across_pages(self):
        required={
          "documentaries/index.md":["not mathematical proofs","not announcements"],
          "CURRENT_WORK.md":["No proof or refutation","does **not** establish"],
          "domains/index.md":["open problems","not a proof"],
          "PROGRAMME_ATLAS.md":["do not automatically","does not prove"],
        }
        for file,fragments in required.items():
            text=(DOCS/file).read_text().lower()
            for fragment in fragments:
                self.assertIn(fragment.lower(),text,file)


if __name__=="__main__":
    unittest.main()
