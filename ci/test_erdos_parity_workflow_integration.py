"""Fail closed on inadvertent removal of automatic post-deploy parity evidence."""
from pathlib import Path
import unittest
import subprocess
ROOT=Path(__file__).resolve().parents[1]
FLOW=ROOT/'.github/workflows/erdos-compendium-public-html-readback.yml'
PROTO=ROOT/'governance/erdos_compendium/EDITORIAL_PROTOCOL.md'
class IntegrationTests(unittest.TestCase):
 def setUp(self):self.s=FLOW.read_text();self.p=PROTO.read_text()
 def test_deploy_event_causes_automatic_job(self):
  self.assertIn('  workflow_run:',self.s);self.assertIn('    workflows: ["Deploy documentation site"]',self.s)
  self.assertIn('  accepted-parity-auto:',self.s)
  self.assertIn("github.event.workflow_run.conclusion == 'success'",self.s)
 def test_only_actual_deploy_triggers_live_readbacks(self):
  self.assertIn('  actual-pages-deployment:',self.s)
  self.assertNotIn('actions: read',self.s)
  self.assertIn('https://api.github.com/repos/$GITHUB_REPOSITORY/actions/runs/',self.s)
  self.assertIn('attempts/$SOURCE_RUN_ATTEMPT/jobs?per_page=100',self.s)
  self.assertIn('success) echo "deployed=true"',self.s)
  self.assertIn('skipped) echo "deployed=false"',self.s)
  self.assertEqual(self.s.count("needs: actual-pages-deployment"),2)
  self.assertEqual(self.s.count("if: needs.actual-pages-deployment.outputs.deployed == 'true'"),2)
  self.assertIn("missing or ambiguous Pages job evidence",self.s)
 def test_exact_source_and_real_browser(self):
  self.assertIn('ref: ${{ github.event.workflow_run.head_sha }}',self.s)
  self.assertIn('python ci/erdos_parity_auto.py --mode check',self.s)
  self.assertIn('python ci/test_erdos_parity_coverage.py',self.s)
 def test_protected_receipt(self):
  self.assertIn('permission-contents: write',self.s)
  self.assertIn('permission-pull-requests: write',self.s)
  self.assertIn('python ci/erdos_parity_auto.py --mode publish',self.s)
  self.assertIn("if: steps.parity-check.outputs.has_articles == 'true'",self.s)
 def test_no_automatic_direct_push_or_certification(self):
  self.assertIn('only after the corresponding normal PR has merged',self.p)
  self.assertIn('does *not* certify those 650',self.p)
  self.assertIn('not a new admission/review body',self.p)
 def test_erdos_loader_initializes_even_for_zero_math(self):
  # Execute the actual site loader, rather than matching a regex in its text.
  # Coverage still requires true MathJax startup and exact authored/visible counts.
  loader=ROOT/'docs/javascripts/mkdocs-math.js'
  script = r"""
const {readFileSync}=require('node:fs');
const {runInNewContext}=require('node:vm');
const assert=require('node:assert/strict');
const source=readFileSync(process.argv[1],'utf8');
function run(pathname, hasMath, alreadyLoaded) {
  const appended=[];
  const window={location:{pathname}};
  const document={
    querySelector(selector) {
      if (selector==='.arithmatex') return hasMath ? {} : null;
      if (selector==='script[src*="tex-mml-chtml.js"]') return alreadyLoaded ? {} : null;
      throw Error('Unexpected selector '+selector);
    },
    createElement(tag) { assert.equal(tag,'script'); return {}; },
    head:{appendChild(node){appended.push(node);}}
  };
  runInNewContext(source,{window,document});
  return {window,appended};
}
for (const [pathname,hasMath,alreadyLoaded,expected] of [
  ['/MATH-PROGRAMME/erdos/problems/0685/',false,false,1],
  ['/erdos/problems/0685/index.html',false,false,1],
  ['/MATH-PROGRAMME/erdos/problems/0685/',true,false,1],
  ['/MATH-PROGRAMME/erdos/problems/0685/',false,true,0],
  ['/MATH-PROGRAMME/erdos/problems/0685/',true,true,0],
  ['/MATH-PROGRAMME/erdos/problems/',false,false,0],
  ['/MATH-PROGRAMME/erdos/problems/0685/extra/',false,false,0],
  ['/MATH-PROGRAMME/erdos/problems/not-an-article/',false,false,0],
  ['/MATH-PROGRAMME/other/',false,false,0],
  ['/MATH-PROGRAMME/other/',true,false,1],
  ['/MATH-PROGRAMME/other/',true,true,0]
]) {
  const result=run(pathname,hasMath,alreadyLoaded);
  assert.equal(result.appended.length,expected,pathname);
  if (expected) {
    assert.equal(result.appended[0].src,'https://cdn.jsdelivr.net/npm/mathjax@3.2.2/es5/tex-mml-chtml.js');
    assert.equal(result.window.MathJax.options.processHtmlClass,'arithmatex');
  } else {
    assert.equal(result.window.MathJax,undefined);
  }
}
"""
  result=subprocess.run(['node','-e',script,str(loader)],capture_output=True,text=True)
  self.assertEqual(result.returncode,0,result.stderr)
 def test_site_and_readback_markdown_pins_match(self):
  docs=(ROOT/'requirements/docs.txt').read_text().splitlines()
  readback=(ROOT/'requirements/compendium_public_html.txt').read_text().splitlines()
  pins=lambda lines: [line for line in lines if line.startswith('Markdown==')]
  self.assertEqual(len(pins(docs)),1)
  self.assertEqual(pins(docs),pins(readback))
if __name__=='__main__':unittest.main()
