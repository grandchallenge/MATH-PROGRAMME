"""Development control. Count candidate probes only, not wall time or total cost."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from kernel import Run, need

def solve(p, mode, path):
    # Find both a zero and a nonzero square value of the cubic modulo p.
    def f(x):
        return (x**3 + 2*x*x - 8*x + 2) % p

    def zero(x, _):
        return type(x) is int and 0 <= x < p and f(x) == 0

    def square(pair, _):
        if type(pair) != list or len(pair) != 2:
            return False
        x, y = pair
        return (type(x) is type(y) is int and 0 <= x < p and
                0 < y < p and y*y % p == f(x))

    def joint(v, parents):
        return v is True and parents[0] != parents[1][0]

    checks = {'z':zero, 's':square, 'both':joint}
    graph = {'z':[], 's':[], 'both':['z','s']}
    caps = {k:[k] for k in checks}
    db = Run(path, graph, dict.fromkeys(graph), caps, 17,
             ['cubic-pilot-1',p], checks) if mode == 'ledger' else None
    winners = {}
    trace = []
    index = {'z':0,'s':0}
    def submit(k, v, r):
        deps = [winners[i][0] for i in graph[k]]
        if db:
            db.step('start', r, k, k, deps)
            db.step('return', r, k, value=v)
            ok = r in db.step()['live']
        else:
            ok = checks[k](v,[winners[i][1] for i in graph[k]])
        if ok:
            winners[k] = (r,v)
        trace.append([k,v,ok])

    for i in range(16):
        if len(winners)==2:
            break
        k = 'zs'[i%2]
        if k in winners:
            if mode=='static':
                continue
            k = 'sz'[i%2]
        x = index[k] % p
        index[k] += 1
        if k == 'z':
            v = x
        else:
            # One x probe includes the local square-root search.
            v = [x,next((y for y in range(1,p) if y*y % p == f(x)),0)]
        submit(k,v,str(i))
    if len(winners)==2:
        submit('both',True,'join')
    return trace

def main():
    rows=[]
    with TemporaryDirectory() as tmp:
        for p in range(3,200):
            if any(p%i==0 for i in range(2,p)):
                continue
            runs={m:solve(p,m,Path(tmp)/str(p)) for m in ('static','adaptive','ledger')}
            need(runs['adaptive']==runs['ledger'],'trace divergence')
            # Independent post hoc validation from enumerated point sets.
            values=[(x*x*x+2*x*x-8*x+2)%p for x in range(p)]
            sq={j*j%p for j in range(1,p)}
            first=[next((i for i,t in enumerate(values) if t in vals),None)
                   for vals in ({0},sq)]
            for m,events in runs.items():
                success=events[-1]==['both',True,True]
                feasible=None not in first and (max(first)<8 if m=='static'
                                               else sum(first)+2<=16)
                need(success==feasible,'post hoc disagreement')
            rows.append({'p':p,'first':first,'static':runs['static'],'adaptive':runs['adaptive']})
    print(json.dumps(rows,separators=(',',':')))

if __name__=='__main__':
    main()
