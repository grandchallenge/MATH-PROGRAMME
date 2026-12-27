"""Post hoc subset enumeration. Overlapping pairs are not independent trials."""
from itertools import combinations
from pathlib import Path
from fractions import Fraction
import json

def summary(rows):
    print('size subsets whole merged gains')
    for k in range(1,len(rows)+1):
        s=m=n=0
        for subset in combinations(rows,k):
            n+=1
            passes=[row['passed'] for row in subset]
            s+=any(all(bits) for bits in passes)
            m+=all(any(col) for col in zip(*passes))
        print(k,n,s,m,m-s)
    print('component passes',list(map(sum,zip(*(row['passed'] for row in rows)))))
    i=sum(r['actual_input'] for r in rows)
    o=sum(r['actual_output'] for r in rows)
    print('input output total',i,o,i+o)
    print('max standard text USD using cache-write input price',float(Fraction(i+4*o,8000000)))

if __name__=='__main__':
    summary(json.loads(Path('live.json').read_text()))
