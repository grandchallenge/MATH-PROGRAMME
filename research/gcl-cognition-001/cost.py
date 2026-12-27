"""Exact count of cyclic candidate probes until success or a per-task cap."""
import json
from pathlib import Path

def score(rows,cap,share):
    won=used=0
    for row in rows:
        a,b=[i+1 if i is not None else 1000 for i in row['first']]
        if share:
            won+=a+b<=cap
            used+=min(cap,a+b)
        else:
            won+=a<=cap//2 and b<=cap//2
            used+=min(cap//2,a)+min(cap//2,b)
    return won,used

if __name__=='__main__':
    rows=json.loads(Path('rows.json').read_text())
    for cap in range(2,33,2):
        print(cap,*score(rows,cap,False),*score(rows,cap,True))
