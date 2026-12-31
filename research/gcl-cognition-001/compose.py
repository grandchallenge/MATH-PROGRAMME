"""Re-evaluate actual model words. Never trust a response's self-assessment."""
from itertools import combinations
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from kernel import Run,need
from discriminator import grade
from audit import evaluate,minima

def checker(i,length):
    def valid(word,parents):
        if type(word)!=str or len(word)!=length or set(word)-set('ABCDEFabcdef|'):
            return False
        outcome=evaluate(word)
        return outcome is not None and outcome[i]
    return valid

def complete(v,parents):
    return v is True and len(parents)==6

def pair(path,rows,indices,best):
    axes=list('abcdef')
    graph={k:[] for k in axes}
    graph['join']=axes
    checks={k:checker(i,best[i]) for i,k in enumerate(axes)}
    checks['join']=complete
    db=Run(path,graph,dict.fromkeys(graph),{'worker':axes,'host':['join']},13,
           ['live-v1',best,indices,[rows[i]['answer_digest'] for i in indices]],checks,memo=True)
    selected={}
    direct=[]
    for i in indices:
        words=json.loads(rows[i]['answer'])
        direct.append(grade(words))
        for k,w in zip(axes,words):
            r=str(i)+k
            db.step('start',r,'worker',k)
            db.step('return',r,'worker',value=w)
            if r in db.step()['live']:
                selected.setdefault(k,r)
    if len(selected)==6:
        db.step('start','result','host','join',[selected[k] for k in axes])
        db.step('return','result','host',value=True)
    accepted=not db.step()['missing']
    pooled=all(any(bits) for bits in zip(*direct))
    need(accepted==pooled,'baseline disagreement')
    return any(all(bits) for bits in direct),pooled,accepted

if __name__=='__main__':
    rows=json.loads(Path('live.json').read_text())
    best=minima()
    with TemporaryDirectory() as tmp:
        for i,j in combinations(range(len(rows)),2):
            print(i+1,j+1,*pair(Path(tmp)/f'{i}-{j}',rows,[i,j],best))
