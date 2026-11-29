#!/usr/bin/env python3
"""Verify the exact bounded Ramsey source and replay it on the native CI runner."""
import argparse, hashlib, json, re, subprocess, tempfile
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
P = ROOT/'experiments/erdos_proof_verification/0562'
E = ROOT/'governance/erdos_proof_verification/evidence/0562'
SRC = P/'Erdos562Ramsey.lean'
TYPE = 'Erdos562.unconditional_floor_lower (n : ℕ) (hn : 4 ≤ n) :\n  ⌊2 ^ (↑((n - 1) * (n - 2)) / 12)⌋₊ < Combinatorics.hypergraphRamsey 3 n'
ALLOWED = {'propext', 'Classical.choice', 'Quot.sound'}
HOSTILE = '\nexample : ¬ Erdos562.RamseyProperty 3 3 := by\n  exact Erdos562.finite_first_moment 3 3 (by decide)\n'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(text, expected):
    rows = re.findall(r"^'([^']+)' depends on axioms: \[([^\]]*)\]$",text,re.M)
    actual = {n: a.split(', ') for n,a in rows}
    if len(rows)!=40 or len(actual)!=40 or actual!=expected or any(set(a)-ALLOWED for a in actual.values()) or 'sorryAx' in text or 'error:' in text or TYPE not in text:
        raise ValueError('wrong type, axiom census or compiler result')
    return actual

def frozen():
    d=json.loads((E/'C_COMPLETE_RAMSEY_REPLAY_001.json').read_text())
    files={str(p.relative_to(ROOT)) for p in (SRC,P/'lean-toolchain',P/'lakefile.toml',P/'lake-manifest.json',E/'C_COMPLETE_RAMSEY_STDOUT_001.txt',E/'C_COMPLETE_RAMSEY_HOSTILE_001.txt')}
    if set(d['sha256'])!=files or any(sha(ROOT/k)!=v for k,v in d['sha256'].items()): raise ValueError('frozen source or evidence hash drift')
    if (d['positive_exit'],d['hostile_exit'])!=(0,1) or d['full_conjecture_proved'] or d['mathcert_certified'] or d['original_provider_toolchain_replayed']: raise ValueError('false promotion')
    if (P/'lean-toolchain').read_text().strip()!='leanprover/lean4:v4.29.1': raise ValueError('toolchain drift')
    src=SRC.read_text()
    if re.search(r'\b(?:sorry|admit|axiom|unsafe|native_decide)\b',src): raise ValueError('untrusted proof directive')
    a=(E/'C_PROVIDER_RAMSEY_ORIGINAL_001.lean.txt').read_bytes()
    if hashlib.sha1(b'blob '+str(len(a)).encode()+b'\0'+a).hexdigest()!=d['provider_definition_blob']: raise ValueError('provider source drift')
    body=a.decode().split('namespace Combinatorics',1)[1].split('end Combinatorics',1)[0]
    if body not in src: raise ValueError('provider declaration body changed')
    census((E/'C_COMPLETE_RAMSEY_STDOUT_001.txt').read_text(),d['axioms'])
    hostile=(E/'C_COMPLETE_RAMSEY_HOSTILE_001.txt').read_text()
    if 'Tactic `decide` proved that the proposition' not in hostile or 'is false' not in hostile: raise ValueError('hostile control not rejected as false')
    return d

def run(args): return subprocess.run(args,cwd=P,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
def native(d):
    pin=json.loads((P/'lake-manifest.json').read_text()); revisions={x['name']:x['rev'] for x in pin['packages']}
    if revisions.get('mathlib')!='5e932f97dd25535344f80f9dd8da3aab83df0fe6': raise ValueError('mathlib pin drift')
    for name,rev in revisions.items():
        dep=P/'.lake/packages'/name
        if subprocess.check_output(['git','-C',str(dep),'rev-parse','HEAD'],text=True).strip()!=rev: raise ValueError('dependency drift: '+name)
    manifest=sha(P/'lake-manifest.json')
    version=run(['lake','env','lean','--version']); print(version.stdout); assert version.returncode==0 and 'version 4.29.1' in version.stdout
    pos=run(['lake','env','lean',SRC.name]);print(pos.stdout);assert pos.returncode==0
    census(pos.stdout,d['axioms'])
    with tempfile.TemporaryDirectory(prefix='ramsey-hostile-',dir=P) as tmp:
        f=Path(tmp)/'Hostile.lean'; f.write_text(SRC.read_text()+HOSTILE)
        neg=run(['lake','env','lean',str(f)]);print(neg.stdout);assert neg.returncode==1 and 'Tactic `decide` proved that the proposition' in neg.stdout and 'is false' in neg.stdout
    assert manifest==sha(P/'lake-manifest.json')
    print(json.dumps({'result':'PASS','source_sha256':sha(SRC),'manifest_sha256':manifest,'theorem_type_sha256':hashlib.sha256(TYPE.encode()).hexdigest(),'axioms':d['axioms'],'hostile_exit':neg.returncode,'full_conjecture_proved':False}))
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('--native',action='store_true');args=a.parse_args();d=frozen()
    if args.native: native(d)
    else: print('PASS frozen Ramsey source, exact type, 40 axioms, hostile control')
