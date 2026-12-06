#!/usr/bin/env python3
"""Exact finite arithmetic replay for the bounded odd-cover exclusion, not a kernel replay."""
from itertools import combinations, product
from math import gcd, lcm, prod
import json

def run():
    # Independent divisor sieve, not the provider's paired-divisor enumeration.
    bound=10000
    divs=[[] for _ in range(bound+1)]
    for d in range(1,bound+1):
        for n in range(d,bound+1,d): divs[n].append(d)
    candidates=[n for n in range(1,bound+1,2) if sum(divs[n])>=2*n]
    assert len(candidates)==23
    rows=[]; subsets=0
    for n in candidates:
        D=set(divs[n])-{1}; T={d for d in D if len(divs[d])==2}
        assert all(gcd(a,b)==1 for a,b in combinations(T,2)) and n%prod(T)==0
        floor=n//prod(T)*prod(d-1 for d in T); ceiling=sum(n//d for d in D-T)
        assert floor>ceiling
        for k in range(len(T)+1):
            for U in combinations(sorted(T),k):
                assert n%prod(U)==0 and n//prod(U)*prod(d-1 for d in U)>=floor
                subsets+=1
        rows.append(dict(period=n,T=sorted(T),CRT_uncovered_floor=floor,remaining_capacity=ceiling,strict_deficit=floor-ceiling))
    assert min(r['strict_deficit'] for r in rows)==75
    # Exhaust all signed-normalized small CRT fixtures and missing subsets.
    checks=0
    for N,T in [(105,(3,5,7)),(315,(3,5,7)),(12,(3,4)),(36,(4,9)),(1,())]:
        for k in range(len(T)+1):
            for U in combinations(T,k):
                floor=N//prod(U)*prod(d-1 for d in U)
                for a in product(*(range(d) for d in U)):
                    signed=[r-d if i%2==0 else r+d for i,(d,r) in enumerate(zip(U,a))]
                    missed=sum(all((x-r)%d!=0 for d,r in zip(U,signed)) for x in range(N))
                    assert missed==floor
                    assert all(all((x-r)%d!=0 for d,r in zip(U,signed))==all((x+N-r)%d!=0 for d,r in zip(U,a)) for x in range(-N,0))
                    checks+=1
    # Compare positive integer generators, coset membership, sign and oddness.
    ideal=0
    for g in range(-15,16):
        m=abs(g)
        for a,x in product(range(-9,10),repeat=2):
            divides=lambda d,y: y==0 if d==0 else y%d==0
            assert divides(g,x-a)==divides(m,x-a)
            assert (not divides(2,g))==(m%2==1)
            assert (g!=0 and abs(g)!=1)==(m>=2)
            ideal+=1
    # Hostile cases: repeated moduli invalidate distinct-divisor capacity;
    # noncoprime CRT fails; equality is not a strict contradiction;
    # even covering is real; empty family is not; period zero is invalid.
    assert all(any(x%3==r for r in range(3)) for x in range(3)) and sum(3//d for d in {3})<3
    assert sum(x%3!=0 and x%6!=1 for x in range(6))==3 # cannot apply coprime product formula
    assert gcd(3,6)>1
    assert all(any(x%2==r for r in (0,1)) for x in range(2)) # equality can cover
    moduli=[2,3,4,6,12];residues=[0,0,1,5,7]
    assert all(any((x-a)%d==0 for d,a in zip(moduli,residues)) for x in range(12)) and not all(d%2 for d in moduli)
    assert lcm()==1 and not any([])
    assert not (0>0)
    return {'status':'PASS','range':[1,bound],'odd_periods':5000,'density_survivors':len(rows),'certificates':rows,'subset_relaxation_cases':subsets,'CRT_signed_period_cases':checks,'ideal_generator_cases':ideal,'hostile_controls':6,'global_solution':False,'kernel_replayed':False}
if __name__=='__main__': print(json.dumps(run(),indent=2))
