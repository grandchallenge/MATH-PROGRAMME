import hashlib
import sys
import unittest
from pathlib import Path

sys.path.insert(0,str(Path(__file__).resolve().parent))
from erdos_accepted_publication_parity import compare_accepted_article, HEADINGS
import markdown

BASE='b'*40
URL='https://grandchallenge.github.io/MATH-PROGRAMME/erdos/problems/0099/'
SOURCE='\n\n'.join('## '+h+'\n\nThis section '+str(i)+' states $n\\ge2$ and retains its source meaning.' for i,h in enumerate(HEADINGS)).strip()
ROW={'source_sha256':hashlib.sha256(SOURCE.encode()).hexdigest()}

def page(source=SOURCE,status='Reviewed explanatory article — evidence qualified'):
    return ('<html><body><main><h1>Erdős Problem #99</h1><p>'+status+'</p>'+markdown.markdown(source,extensions=['pymdownx.arithmatex','extra'])+'</main></body></html>').encode()

class AcceptedParityTests(unittest.TestCase):
    def run_case(self,html=None,**change):
        args=dict(problem_id=99,source=SOURCE,admission=ROW,public_html=page() if html is None else html,public_url=URL,source_commit=BASE,deploy_commit=BASE)
        args.update(change)
        return compare_accepted_article(**args)
    def test_all_sections_and_math(self):
        x=self.run_case();self.assertEqual((x['verified_editorial_sections'],x['verified_math_expressions']),(6,6));self.assertFalse(x['mathematical_theorem_certification'])
    def reject(self,*a,**kw):
        with self.assertRaises(ValueError):self.run_case(*a,**kw)
    def test_source_modified(self):self.reject(source=SOURCE+' corrupted')
    def test_deployment_stale(self):self.reject(deploy_commit='a'*40)
    def test_site_equivalent_descendant_positive(self):
        evidence={'deployed_sha':'a'*40,'current_sha':BASE,'compare_status':'ahead',
                  'site_input_changes':[],'compared_paths_sha256':'f'*64,'compared_paths_count':2}
        result=self.run_case(deploy_commit='a'*40,site_equivalence=evidence)
        self.assertEqual(result['deployed_source_commit'],'a'*40)
        self.assertEqual(result['source_commit'],BASE)
        self.assertEqual(result['site_equivalence'],evidence)
    def test_mismatched_evidence_denied(self):
        evidence={'deployed_sha':'a'*40,'current_sha':'c'*40,'compare_status':'ahead',
                  'site_input_changes':[],'compared_paths_sha256':'f'*64}
        self.reject(deploy_commit='a'*40,site_equivalence=evidence)
    def test_changed_site_inputs_denied(self):
        evidence={'deployed_sha':'a'*40,'current_sha':BASE,'compare_status':'ahead',
                  'site_input_changes':['governance/erdos_compendium/editorial/0579.md'],
                  'compared_paths_sha256':'f'*64}
        self.reject(deploy_commit='a'*40,site_equivalence=evidence)
    def test_unverified_diff_denied(self):
        evidence={'deployed_sha':'a'*40,'current_sha':BASE,'compare_status':'diverged',
                  'site_input_changes':[],'compared_paths_sha256':'f'*64}
        self.reject(deploy_commit='a'*40,site_equivalence=evidence)

    def test_wrong_url(self):self.reject(public_url=URL.replace('0099','0100'))
    def test_unaccepted_draft(self):self.reject(html=page(status='UNACCEPTED DRAFT'))
    def test_uncertified_status_changed(self):self.reject(html=page(status='NOT received separate GCL editorial acceptance'))
    def test_display_math_enters_source_fidelity_and_render_count(self):
        # A top-level <div class="arithmatex"> must never be silently skipped.
        revised=SOURCE.replace('This section 1', 'Display equation:\n\n$$\na^2+b^2=c^2\n$$\n\nThis section 1',1)
        admission={'source_sha256':hashlib.sha256(revised.encode()).hexdigest()}
        good=self.run_case(source=revised,admission=admission,html=page(source=revised))
        self.assertEqual(good['verified_math_expressions'],7)
        changed=revised.replace('a^2+b^2=c^2','a^2+b^2=c^3')
        self.reject(source=revised,admission=admission,html=page(source=changed))
        missing=revised.replace('$$\na^2+b^2=c^2\n$$','')
        self.reject(source=revised,admission=admission,html=page(source=missing))
    def test_zero_math_authored_page_is_exactly_zero(self):
        revised=SOURCE.replace('$n\\ge2$', 'n is at least two')
        admission={'source_sha256':hashlib.sha256(revised.encode()).hexdigest()}
        result=self.run_case(source=revised,admission=admission,html=page(source=revised))
        self.assertEqual((result['verified_editorial_sections'],result['verified_math_expressions']),(6,0))
        self.reject(source=revised,admission=admission,html=page(source=revised.replace('n is at least two','$n\\ge2$',1)))
        self.reject(source=revised,admission=admission,html=page(source=revised.replace('retains its source meaning','changes its source meaning',1)))
    def test_literal_inequality_chain_matches_actual_mkdocs_renderer(self):
        # Regression extracted from accepted #691: the extra bundle's
        # md_in_html extension reorders raw inequality-like text.
        revised=SOURCE.replace(
            'This section 2 states $n\\ge2$ and retains its source meaning.',
            "For A a set of pairwise coprime integers greater than one, the CRT turns nondivisibility for finite prefixes into the product ∏_{a∈A}(1−1/a), giving the familiar density-one criterion Σ_{a∈A}1/a=∞; passing from finite prefixes to the infinite density requires justification, not merely a formal product. The maintained source describes lacunary block sequences and cites a theorem by Gérald Tenenbaum [Te96]: under two-sided bounds 1<C1<n_{i+1}/n_i<C2 and block widths η_i=i^(−β), the threshold is β=log 2 (strict cases β< and β>). Without that two-sided growth assumption, the claimed threshold can fail. The main necessary-and-sufficient characterization remains OPEN and the original Te96 proof was not independently inspected."
        )
        admission={'source_sha256':hashlib.sha256(revised.encode()).hexdigest()}
        html=('<html><body><main><h1>Erdős Problem #99</h1><p>Reviewed explanatory article — evidence qualified</p>'+
              markdown.markdown(revised,extensions=['toc','tables','fenced_code','admonition','pymdownx.arithmatex'],
                  extension_configs={'pymdownx.arithmatex':{'generic':True}})+'</main></body></html>').encode()
        got=self.run_case(source=revised,admission=admission,html=html)
        self.assertEqual((got['verified_editorial_sections'],got['verified_math_expressions']),(6,5))
        self.reject(source=revised,admission=admission,html=html.replace(b'&lt;C2',b'&gt;C2'))
        self.reject(source=revised,admission=admission,html=html.replace(b'the threshold is',b'the threshold was'))
    def test_pinned_renderer_preserves_historical_literal_notation(self):
        # Browser HTML for #696 and #698 preserves these literal expressions.
        # Test the intended rendered text directly rather than comparing two
        # outputs from the same potentially drifting Markdown version.
        for source_text, visible_html, wrong_html in [
            ("The maintained May 2026 update attributes log_* n ≪ h(n)≤H(n)≪log_* n for almost all n to proofs generated by GPT-5.5, with comments involving Wouter van Doorn and others. Source status is SOLVED (LEAN), but no protected GCL pinned #696.lean statement exists; the exact external formal source, theorem target, dependencies and axioms were not independently replayed. If the two-sided asymptotic estimates really hold uniformly outside a density-zero exceptional set, they yield H(n)/h(n)=O(1) for almost all n, not divergence. The initial source claim h(n)→∞ a.a. is weaker. The original Erdős [Er79e,p.81] statement remains uninspected.", "The maintained May 2026 update attributes log_* n ≪ h(n)≤H(n)≪log_* n for almost all n to proofs generated by GPT-5.5, with comments involving Wouter van Doorn and others. Source status is SOLVED (LEAN), but no protected GCL pinned #696.lean statement exists; the exact external formal source, theorem target, dependencies and axioms were not independently replayed. If the two-sided asymptotic estimates really hold uniformly outside a density-zero exceptional set, they yield H(n)/h(n)=O(1) for almost all n, not divergence. The initial source claim h(n)→∞ a.a. is weaker. The original Erdős [Er79e,p.81] statement remains uninspected.", "The maintained May 2026 update attributes log_ n ≪ h(n)≤H(n)≪log_* n for almost all n to proofs generated by GPT-5.5, with comments involving Wouter van Doorn and others. Source status is SOLVED (LEAN), but no protected GCL pinned #696.lean statement exists; the exact external formal source, theorem target, dependencies and axioms were not independently replayed. If the two-sided asymptotic estimates really hold uniformly outside a density-zero exceptional set, they yield H(n)/h(n)=O(1) for almost all n, not divergence. The initial source claim h(n)→∞ a.a. is weaker. The original Erdős [Er79e,p.81] statement remains uninspected."),
            ("Erdős and Szekeres asked whether the greatest common divisor of every two distinct binomial coefficients C(n,i) and C(n,j), with 2≤i<j≤n/2, is bounded below by a quantity h(n) tending to infinity uniformly in i,j. The maintained source lists PROVED, externally LEAN-reported. George M. Bergman's 2011 work supplies a much stronger explicit bound, not merely gcd>1.", "Erdős and Szekeres asked whether the greatest common divisor of every two distinct binomial coefficients C(n,i) and C(n,j), with 2≤i&lt;j≤n/2, is bounded below by a quantity h(n) tending to infinity uniformly in i,j. The maintained source lists PROVED, externally LEAN-reported. George M. Bergman's 2011 work supplies a much stronger explicit bound, not merely gcd&gt;1.", "Erdős and Szekeres asked whether the greatest common divisor of every two distinct binomial coefficients C(n,i) and C(n,j), with 2≤i&gt;j≤n/2, is bounded below by a quantity h(n) tending to infinity uniformly in i,j. The maintained source lists PROVED, externally LEAN-reported. George M. Bergman's 2011 work supplies a much stronger explicit bound, not merely gcd&gt;1."),
        ]:
            with self.subTest(source_text=source_text):
                revised='\n\n'.join('## '+h+'\n\n'+(source_text if i==2 else 'Unchanged prose.') for i,h in enumerate(HEADINGS))
                admission={'source_sha256':hashlib.sha256(revised.encode()).hexdigest()}
                html=('<html><body><main><h1>Erdős Problem #99</h1><p>Reviewed explanatory article — evidence qualified</p>'+
                      ''.join('<h2>'+h+'</h2><p>'+(visible_html if i==2 else 'Unchanged prose.')+'</p>' for i,h in enumerate(HEADINGS))+
                      '</main></body></html>').encode()
                got=self.run_case(source=revised,admission=admission,html=html)
                self.assertEqual((got['verified_editorial_sections'],got['verified_math_expressions']),(6,0))
                self.reject(source=revised,admission=admission,html=html.replace(visible_html.encode(),wrong_html.encode()))
    def test_math_changed(self):self.reject(html=page(source=SOURCE.replace('n\\ge2','n\\ge3',1)))
    def test_math_removed(self):self.reject(html=page(source=SOURCE.replace('$n\\ge2$', 'n is at least 2',1)))
    def test_prose_changed(self):self.reject(html=page(source=SOURCE.replace('retains its source meaning','alters its meaning',1)))
    def test_missing_headings(self):self.reject(html=page(source=SOURCE.replace('## What remains','## Replaced heading')))
    def test_exact_generated_suffix_does_not_change_authored_scope(self):
        from erdos_compendium import GENERATED_CATALOGUE_HEADING, GENERATED_PV_HEADING
        suffix = ('<h2>'+GENERATED_CATALOGUE_HEADING+'</h2><p>Catalogue metadata</p>'
                  '<h2>'+GENERATED_PV_HEADING+'</h2><p>Recorded evidence only</p>')
        actual = page().replace(b'</main>', suffix.encode()+b'</main>')
        x = self.run_case(html=actual)
        self.assertEqual((x['verified_editorial_sections'], x['verified_math_expressions']), (6,6))
        self.assertFalse(x['mathematical_theorem_certification'])
        self.reject(html=actual.replace(b'retains its source meaning', b'changes its source meaning', 1))
        changed_math = page(source=SOURCE.replace('n\\ge2', 'n\\ge3', 1)).replace(b'</main>', suffix.encode()+b'</main>')
        self.assertNotEqual(actual, changed_math)
        self.reject(html=changed_math)
        self.reject(html=actual.replace(b'</main>', b'<h2>Unreviewed claim</h2></main>'))
        self.reject(html=page().replace(b'</main>', ('<h2>'+GENERATED_PV_HEADING+'</h2></main>').encode()))
        self.reject(html=actual.replace(GENERATED_CATALOGUE_HEADING.encode(), b'Unapproved appendix'))
        self.reject(html=actual.replace(b'<h2>What remains</h2>', ('<h2>'+GENERATED_PV_HEADING+'</h2><h2>What remains</h2>').encode()))
        forged = SOURCE+'\n\n## '+GENERATED_CATALOGUE_HEADING+'\n\nExtra authored claim.'
        self.reject(source=forged,admission={'source_sha256':hashlib.sha256(forged.encode()).hexdigest()},html=page(source=forged))
    def test_subheading_text_and_math_in_authored_scope(self):
        revised=SOURCE.replace('This section 1','### Why $k=1$ matters\n\nThis section 1',1)
        admission={'source_sha256':hashlib.sha256(revised.encode()).hexdigest()}
        actual=page(source=revised)
        self.assertEqual(self.run_case(source=revised,admission=admission,html=actual)['verified_math_expressions'],7)
        self.reject(source=revised,admission=admission,html=page(source=revised.replace('k=1','k=2')))
        self.reject(source=revised,admission=admission,html=page(source=revised.replace('matters','does not matter')))
    def test_dated_addendum_requires_exact_text_and_evidence_links(self):
        addendum='## Evidence update — 24 November 2026\n\n**Title**\n\nBounded dated evidence only.\n\n[Protected evidence](https://github.com/grandchallenge/MATH-PROGRAMME/blob/abc/example.json)\n\nSeparate from article admission.'
        rendered=page(source=addendum+'\n\n'+SOURCE)
        self.assertEqual(self.run_case(html=rendered,expected_addendum=addendum)['verified_math_expressions'],6)
        self.reject(html=rendered)
        self.reject(html=page(),expected_addendum=addendum)
        self.reject(html=rendered.replace(b'Bounded dated evidence only.',b'Unadmitted mathematical claim.'),expected_addendum=addendum)
        self.reject(html=rendered.replace(b'abc/example.json',b'def/example.json'),expected_addendum=addendum)
        self.reject(html=page(source=addendum+'\n\n'+addendum+'\n\n'+SOURCE),expected_addendum=addendum)
        self.reject(html=page(source='## Arbitrary prefix\n\nText.\n\n'+SOURCE),expected_addendum=addendum)
        self.reject(html=page(source=addendum+'\n\n![new](https://example.com/img.png)\n\n'+SOURCE),expected_addendum=addendum)
    def test_dated_addendum_with_exact_authored_preamble(self):
        addendum='## Evidence update — 24 November 2026\n\n**Title**\n\nDated source evidence.\n\n[Protected evidence](https://github.com/grandchallenge/MATH-PROGRAMME/blob/abc/evidence.json)'
        prefix='**Documentary explanation.** Admission is not mathematical certification.\n\n[Original source](https://example.org/pinned)\n\n'
        source=prefix+SOURCE
        admission={'source_sha256':hashlib.sha256(source.encode()).hexdigest()}
        actual=page(source=addendum+'\n\n'+source)
        opts=dict(source=source,admission=admission,expected_addendum=addendum)
        self.assertEqual(self.run_case(html=actual,**opts)['verified_math_expressions'],6)
        self.reject(html=page(source=addendum+'\n\n'+SOURCE),**opts)
        self.reject(html=actual.replace(b'Admission is not',b'Admission is'),**opts)
        self.reject(html=actual.replace(b'example.org/pinned',b'example.org/changed'),**opts)
        self.reject(html=actual.replace(b'abc/evidence.json',b'def/evidence.json'),**opts)
        self.reject(html=page(source=addendum+'\n\n'+prefix+'Injected assertion.\n\n'+SOURCE),**opts)
        self.reject(html=page(source=addendum+'\n\n'+prefix+'$$x=2$$\n\n'+SOURCE),**opts)
    def test_broken_url(self):self.reject(public_url='https://invalid.example/99')
    def test_no_page(self):self.reject(html=b'404')

if __name__=='__main__':unittest.main()
