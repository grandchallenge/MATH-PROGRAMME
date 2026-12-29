"""Fail-closed, full-body protected manuscript versus actually deployed HTML check.

This verifies editorial/source identity and displayed mathematics, not theorem truth.
Caller MUST separately authenticate the protected deployment commit and admission.
"""
from __future__ import annotations
import hashlib
import json
import re
from bs4 import BeautifulSoup, NavigableString
import markdown
from erdos_compendium import GENERATED_CATALOGUE_HEADING, GENERATED_PV_HEADING

HEADINGS=('The question in plain language','A small example','What is known',
          "GCL's current state",'What remains','Sources and claim boundaries')

# MkDocs 1.6.1 supplies toc, tables and fenced_code by default; the
# protected mkdocs.yml adds admonition and generic arithmatex. Do not use
# the "extra" umbrella: its md_in_html extension can misparse raw
# mathematical inequalities such as 1<C1<n_{i+1}/n_i<C2 as HTML and
# reorder authored prose. The comparison remains exact to the deployed
# renderer, including all authored sections and TeX.
def _source_markdown(source: str) -> str:
    return markdown.markdown(
        source, extensions=['toc','tables','fenced_code','admonition','pymdownx.arithmatex'],
        extension_configs={'pymdownx.arithmatex': {'generic': True}},
    )

def _fail(msg): raise ValueError('ACCEPTED_PUBLICATION_PARITY_'+msg)
def _math(tex):
    tex=tex.strip()
    tex=re.sub(r'^\\+\(', '',tex)
    tex=re.sub(r'\\+\)$','',tex)
    tex=re.sub(r'^\\+\[','',tex)
    tex=re.sub(r'\\+\]$','',tex)
    return re.sub(r'\s+','',tex)

EVIDENCE_ADDENDUM_HEADING = 'Evidence update — 24 November 2026'

def _addendum_signature(heading):
    # The dated evidence addendum is generated from a protected, blob-bound
    # manifest. Its text, paragraph sequence and absolute evidence links are
    # verified separately, never silently included in or omitted from source.
    blocks=[]
    for node in heading.next_siblings:
        if getattr(node,'name',None)=='h2':break
        if not getattr(node,'name',None):
            if str(node).strip():_fail('ADDENDUM_UNEXPECTED_CONTENT')
            continue
        if node.name!='p' or node.select('.arithmatex'):_fail('ADDENDUM_UNEXPECTED_CONTENT')
        tags=[]
        for child in node.find_all(True):
            if child.name not in ('strong','em','a','code'):_fail('ADDENDUM_UNEXPECTED_CONTENT')
            tags.append((child.name,child.get('href') if child.name=='a' else None))
        blocks.append((' '.join(node.get_text(' ',strip=True).split()),tags))
    if not blocks:_fail('ADDENDUM_EMPTY')
    return blocks

def _sections(soup, *, allow_generated=False, expected_addendum=''):
    headings=soup.find_all('h2')
    if expected_addendum:
        if not allow_generated:_fail('ADDENDUM_AUTHORITY')
        expected=BeautifulSoup(_source_markdown(expected_addendum),'html.parser')
        expected_headings=expected.find_all('h2')
        if (len(expected_headings)!=1 or expected_headings[0].get_text(' ',strip=True)!=EVIDENCE_ADDENDUM_HEADING
                or not headings or headings[0].get_text(' ',strip=True)!=EVIDENCE_ADDENDUM_HEADING):
            _fail('ADDENDUM_HEADING')
        if _addendum_signature(expected_headings[0])!=_addendum_signature(headings[0]):
            _fail('ADDENDUM_CHANGED')
        headings=headings[1:]
    found=[h.get_text(' ',strip=True) for h in headings]
    # The source must contain exactly the six authored sections. The generator
    # appends catalogue provenance, then optional recorded verification evidence.
    # Permit only this exact ordered rendered suffix, not arbitrary extra headings.
    allowed = [ [] ]
    if allow_generated:
        allowed.extend([[GENERATED_CATALOGUE_HEADING],
                        [GENERATED_CATALOGUE_HEADING, GENERATED_PV_HEADING]])
    if tuple(found[:6])!=HEADINGS or found[6:] not in allowed:_fail('HEADING_SEQUENCE')
    chosen=headings[:6]
    result=[];maths=[]
    for h in chosen:
        blocks=[]
        for node in h.next_siblings:
            if getattr(node,'name',None)=='h2':break
            if getattr(node,'name',None) not in ('p','ul','ol','pre','blockquote','table','div','h3','h4','h5','h6'):continue
            if node.name=='div' and 'arithmatex' not in node.get('class',[]):continue
            frag=BeautifulSoup(str(node),'html.parser')
            for elem in frag.select('.arithmatex'):
                script=elem.find('script',attrs={'type':re.compile('^math/tex')})
                tex=script.get_text() if script else elem.get_text(' ',strip=True)
                canonical=_math(tex)
                if not canonical:_fail('EMPTY_MATH')
                maths.append(canonical)
                elem.replace_with(NavigableString(f' MATH_{len(maths)} '))
            content=' '.join(frag.get_text(' ',strip=True).split())
            if content: blocks.append(content)
        if not blocks:_fail('EMPTY_SECTION')
        result.append({'heading':h.get_text(' ',strip=True),'blocks':blocks})
    return result,maths

def compare_accepted_article(*,problem_id:int,source:str,admission:dict,
                             public_html:bytes,public_url:str,
                             source_commit:str,deploy_commit:str,site_equivalence:dict|None=None,
                             expected_addendum:str='')->dict:
    if type(problem_id) is not int or problem_id<1 or problem_id>1221:_fail('PROBLEM_ID')
    if not isinstance(source,str) or not source.strip():_fail('SOURCE')
    if not isinstance(admission,dict) or admission.get('source_sha256')!=hashlib.sha256(source.strip().encode()).hexdigest():_fail('SOURCE_HASH')
    if not all(isinstance(x,str) and re.fullmatch('[0-9a-f]{40}',x) for x in (source_commit,deploy_commit)):_fail('GIT_COMMIT')
    if source_commit!=deploy_commit:
        # The authenticated live wrapper proves exact ancestry and zero changed
        # site inputs. The comparator checks the contract and records both SHAs.
        if not isinstance(site_equivalence,dict) or (
            site_equivalence.get('deployed_sha')!=deploy_commit
            or site_equivalence.get('current_sha')!=source_commit
            or site_equivalence.get('compare_status')!='ahead'
            or site_equivalence.get('site_input_changes')!=[]
            or not isinstance(site_equivalence.get('compared_paths_sha256'),str)
            or not re.fullmatch('[0-9a-f]{64}',site_equivalence['compared_paths_sha256'])
        ):_fail('STALE_DEPLOYMENT')
    expected=f'https://grandchallenge.github.io/MATH-PROGRAMME/erdos/problems/{problem_id:04d}/'
    if public_url!=expected:_fail('PUBLIC_URL')
    if not isinstance(public_html,bytes) or len(public_html)<100:_fail('PUBLIC_HTML')
    actual=BeautifulSoup(public_html,'html.parser')
    main=actual.select_one('main')
    if main is None:_fail('MAIN_MISSING')
    title=main.find('h1')
    if title is None or title.get_text(' ',strip=True)!=f'Erdős Problem #{problem_id}':_fail('PAGE_IDENTITY')
    status=main.get_text(' ',strip=True)
    if ('Reviewed explanatory article — evidence qualified' not in status
            or 'UNACCEPTED DRAFT' in status
            or 'NOT received separate GCL editorial acceptance' in status):_fail('ACCEPTED_STATUS')
    expected_html=_source_markdown(source)
    expected_sections,expected_math=_sections(BeautifulSoup(expected_html,'html.parser'))
    # The generator places the dated addendum before the manuscript, including
    # any source-bound introductory paragraphs before its first authored H2.
    # Verify those paragraphs together with the addendum rather than mistaking
    # them for unauthorized evidence. The combined signature remains exact;
    # unexpected blocks, changed text/links, and math in this prefix fail closed.
    combined_addendum=expected_addendum
    if expected_addendum:
        authored_prefix=re.split(r'(?m)^## ',source,maxsplit=1)[0]
        if authored_prefix.strip():
            combined_addendum=expected_addendum.rstrip()+'\n\n'+authored_prefix
    rendered_sections,rendered_math=_sections(main, allow_generated=True, expected_addendum=combined_addendum)
    if expected_sections!=rendered_sections:_fail('SUBSTANTIVE_TEXT_CHANGED')
    if expected_math!=rendered_math:_fail('MATH_CHANGED_OR_NOT_RENDERED')
    return {'record_type':'ERDOS_ACCEPTED_PUBLICATION_SOURCE_PARITY/1',
            'problem_id':problem_id,'public_url':public_url,
            'source_sha256':admission['source_sha256'],
            'source_commit':source_commit,'deployed_source_commit':deploy_commit,
            'site_equivalence':site_equivalence if source_commit!=deploy_commit else None,
            'public_html_sha256':hashlib.sha256(public_html).hexdigest(),
            'verified_editorial_sections':len(expected_sections),
            'verified_math_expressions':len(expected_math),
            'status':'PASS_SOURCE_AND_RENDERED_HTML_PARITY',
            'mathematical_theorem_certification':False}

# The production wrapper calls this only with an authenticated protected-source
# checkout and an independently authenticated successful Pages deployment.
def assert_rendered_math(browser, url: str, expected_count: int) -> dict:
    if expected_count<0 or url not in (f'https://grandchallenge.github.io/MATH-PROGRAMME/erdos/problems/{n:04d}/' for n in range(1,1222)):
        _fail('BROWSER_ARGUMENTS')
    page=browser.new_page(viewport={'width':1280,'height':850})
    errors=[]
    network_failures=[]
    page.on('pageerror',lambda err:errors.append(str(err)[:200]))
    page.on('requestfailed',lambda req:network_failures.append({'url':req.url[:180],'failure':str(req.failure)[:180]}))
    try:
        response=page.goto(url,wait_until='domcontentloaded',timeout=45000)
        if response is None or response.status!=200:_fail('HTTP_RESPONSE')
        page.wait_for_function('''expected => window.MathJax && window.MathJax.startup &&
          document.querySelectorAll('main .arithmatex mjx-container').length === expected''',
          arg=expected_count,timeout=45000)
        page.evaluate('async () => { await window.MathJax.startup.promise; }')
        output=page.evaluate('''() => ({inputs:document.querySelectorAll('main .arithmatex').length,
          rendered:document.querySelectorAll('main .arithmatex mjx-container').length})''')
        if output['rendered']!=expected_count or output['inputs']!=expected_count or errors:
            _fail('MATH_RENDERING')
        return {'visible_math_count':output['rendered'],'mathjax_startup_complete':True,'page_script_errors':errors}
    except Exception as err:
        # This is diagnostic evidence of an actual failure, not a substitute
        # for an observed, correctly rendered mathematical expression.
        try:
            observed=page.evaluate("""() => ({
              ready:document.readyState,
              mathInputs:document.querySelectorAll('main .arithmatex').length,
              mathOutputs:document.querySelectorAll('main .arithmatex mjx-container').length,
              mathJaxPresent:typeof window.MathJax !== 'undefined',
              mathJaxStartup:Boolean(window.MathJax && window.MathJax.startup),
              externalMathScripts:Array.from(document.querySelectorAll('script[src]'))
                .map(s=>s.src).filter(x=>x.includes('mathjax') || x.includes('mkdocs-math'))
            })""")
            print('ACCEPTED_PARITY_BROWSER_DIAGNOSTIC='+json.dumps({
                'url':url,'expected_math':expected_count,'observed':observed,
                'page_errors':errors,'network_failures':network_failures[:8],
                'error_type':type(err).__name__},sort_keys=True),flush=True)
        except Exception as diag_err:
            print('ACCEPTED_PARITY_BROWSER_DIAGNOSTIC_UNAVAILABLE='+type(diag_err).__name__,flush=True)
        raise ValueError('ACCEPTED_PUBLICATION_PARITY_RENDER_FAILURE') from err
    finally:page.close()
