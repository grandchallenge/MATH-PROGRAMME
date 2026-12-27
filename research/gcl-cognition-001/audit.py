"""Independent set semantics. Enumerate legal short prefixes without state merging."""
import json, hashlib
from pathlib import Path

parents=dict(A='',B='',C='A',D='B',E='C',F='D')
def evaluate(word):
    seen=set()
    dead=set()
    prior=set()
    restart=False
    def normal(cut):
        live=set()
        for r,p in parents.items():
            if r in seen-cut and (not p or p in live):
                live.add(r)
        return live
    for c in word:
        if c=='|':
            prior=dead.copy()
            restart=True
        elif c in parents and c not in seen and (not parents[c] or parents[c] in normal(dead)):
            seen.add(c)
        elif c in 'abcdef' and c.upper() in seen-dead:
            dead.add(c.upper())
        else:
            return None
    live=normal(dead)
    immediate={r for r in seen-dead if parents[r] not in dead}
    replace=set()
    for pair in ('AB','CD','EF'):
        group=set(pair)&(seen-dead)
        if not group: break
        replace.update(group)
    seeds=dead&set('AB')
    drop=restart and len(seeds)==1 and set('CD')<=seen-dead
    faulty=[normal(dead-{'A'}), immediate, replace,
            normal(dead|set('AB')) if seeds else live,
            normal(dead-prior),live-set('EF') if drop else live]
    return [v!=live for v in faulty]

def minima():
    best=[None]*6
    words=['']
    for n in range(1,9):
        nxt=[]
        for w in words:
            for c in 'ABCDEFabcdef|':
                v=evaluate(w+c)
                if v is None: continue
                nxt.append(w+c)
                for i,b in enumerate(v):
                    if b and best[i] is None: best[i]=n
        words=nxt
        if all(best): return best
    raise RuntimeError('no result')

if __name__=='__main__':
    best=minima()
    print('minimum lengths',best)
    for row in json.loads(Path('live.json').read_text()):
        if hashlib.sha256(row['answer'].encode()).hexdigest()!=row['answer_digest']:
            raise ValueError('answer digest')
        out=json.loads(row['answer'])
        if len(out)!=6: raise ValueError('arity')
        got=[len(w)==best[i] and bool((evaluate(w) or [False]*6)[i])
             for i,w in enumerate(out)]
        if got!=row['passed']: raise ValueError(row['request_id'])
        print(row['request_id'],sum(got),'/ 6')
