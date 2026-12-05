"""Exact checks of the concurrency congruence, plus a moment-only counterfixture.
No external packages. The tested planes are PG(2,p), p prime.
"""
from itertools import product, combinations
from collections import Counter
from math import comb
from random import Random

def plane(p):
    V=[(1,a,b) for a,b in product(range(p),repeat=2)]+[(0,1,a) for a in range(p)]+[(0,0,1)]
    lines=[frozenset(i for i,x in enumerate(V) if sum(a*b for a,b in zip(l,x))%p==0) for l in V]
    assert len(V)==p*p+p+1 and all(len(l)==p+1 for l in lines)
    return V,lines

def check(q, lines, T, explicit=False):
    L=[l for l in lines if len(l&T)%2]
    t=[sum(x in l for l in L) for x in range(len(lines))]
    for x,tx in enumerate(t): assert tx%2==(len(T)+q*(x in T))%2
    ext=[t[x] for x in range(len(lines)) if x not in T]
    M=sum(ext); N=len(ext)
    assert M==(q+1)*len(L)-sum(t[x] for x in T)
    assert (M-N)%2==0
    C3=sum(comb(a,3) for a in ext)
    assert (C3-(M-N)//2)%8==0
    if explicit:
        C3_direct=0
        for a,b,c in combinations(L,3):
            C3_direct+=bool((a&b&c)-T)
        assert C3_direct==C3
    return C3, (M-N)//2%8

def counterfixture(q):
    assert q>=5 and q%2
    n5=(q*q-4*q+3)//8
    n3=(q*q+4*q-5)//4
    n1=q*q+1-n3-n5
    N=Counter({1:n1,3:n3,5:n5})
    M=N.copy(); M.update({0:1,1:-3,2:3,3:-1})
    assert all(n>=0 for n in M.values())
    def moments(C): return tuple(sum(n*comb(t,k) for t,n in C.items()) for k in range(4))
    a,b=moments(N),moments(M)
    assert a[:3]==b[:3]==(q*q+1,2*q*q,2*q*(q-1))
    assert (a[3]-(q*q-1)//2)%8==0
    assert (b[3]-(q*q-1)//2)%8==7
    return a,b

if __name__=='__main__':
    rng=Random(665)
    total=0
    for q in [2,3,5,7,11,13,17,19,23]:
        V,L=plane(q)
        # q points on an affine parabola in homogeneous coordinates
        S={V.index((1,a,a*a%q)) for a in range(q)}
        assert max(len(l&S) for l in L)<=2
        subsets=[{x} for x in S]
        if q<=7: subsets += [set(t) for k in range(3,q+1,2) for t in combinations(sorted(S),k)]
        else: subsets += [set(rng.sample(sorted(S),rng.randrange(1,q+1,2))) for _ in range(30)]
        # Also test arbitrary odd sets, not just arcs.
        subsets += [set(rng.sample(range(len(V)),rng.randrange(1,len(V)+1,2))) for _ in range(15)]
        for i,T in enumerate(subsets): check(q,L,T,explicit=(q<=5 and i<3))
        total+=len(subsets)
        print(f'PG(2,{q}): {len(subsets)} odd subsets passed')
    for q in range(5,1000,2): counterfixture(q)
    a,b=counterfixture(15)
    print(f'Total geometric cases: {total}; 498 symbolic-moment counterfixtures passed')
    print('q=15 valid moments+congruence:',a,'mutated:',b)
