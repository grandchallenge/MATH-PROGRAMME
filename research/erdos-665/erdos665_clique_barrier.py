"""Exact signed clique decompositions and saturated fractional moment checks.
All input trace systems are synthetic, not alleged projective planes.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import comb


def edge(a, b):
    return tuple(sorted((a, b)))


def traces(q, triple=False):
    pairs = list(combinations(range(q), 2))
    if triple:
        pairs = [p for p in pairs if not set(p) <= {0, 1, 2}]
        pairs.append((0, 1, 2))
    counts = Counter(x for t in pairs for x in t)
    rows = [frozenset(t) for t in pairs]
    rows += [frozenset([x]) for x in range(q) for _ in range(q+1-counts[x])]
    rows += [frozenset()] * (q*q+q+1-len(rows))
    assert all(sum(x in t for t in rows) == q+1 for x in range(q))
    assert all(sum({x,y} <= t for t in rows) == 1 for x,y in combinations(range(q),2))
    return rows


def signed_decompose(rows, k):
    v = len(rows)
    R = tuple(i for i,t in enumerate(rows) if not t)[:k+2]
    assert len(R) == k+2
    O = sorted(set(range(v))-set(R))
    E = { (a,b) for a,b in combinations(range(v),2) if not rows[a]&rows[b] }
    target = Counter(dict.fromkeys(E,1))
    x = target.copy()
    w = Counter()
    def apply(C, c):
        if not c: return
        C = tuple(sorted(C))
        assert len(C) == len(set(C)) == k
        w[C] += c
        for e in combinations(C,2):
            assert e in E
            x[e] -= c
    a,b = R[:2]
    F0 = R[2:k]
    for u,vv in combinations(O,2):
        c=x[edge(u,vv)]
        if c:
            apply(F0+(u,vv),c); apply(F0+(u,b),-c)
            apply(F0+(a,vv),-c); apply(F0+(a,b),c)
    assert all(x[edge(u,vv)]==0 for u,vv in combinations(O,2))
    for u in O:
        tot=sum(x[edge(u,r)] for r in R)
        assert tot%(k-1)==0
        apply((u,)+R[:k-1],tot//(k-1))
        pivot=R[-1]
        for a in R[:-1]:
            c=x[edge(u,a)]
            F1=tuple(r for r in R if r not in (a,pivot))[:k-2]
            apply((u,a)+F1,c); apply((u,pivot)+F1,-c)
        assert all(x[edge(u,r)]==0 for r in R)
    W,rem=divmod(sum(x[edge(a,b)] for a,b in combinations(R,2)),comb(k,2))
    assert rem==0
    d={a:sum(x[edge(a,b)] for b in R if b!=a) for a in R}
    assert all(z%(k-1)==0 for z in d.values())
    coeff={(a,b):x[edge(a,b)]+W-(d[a]+d[b])//(k-1) for a,b in combinations(R,2)}
    for (a,b),c in coeff.items():
        apply(tuple(r for r in R if r not in (a,b)),c)
    assert not any(x.values())
    # Independent direct recomputation from the signed output.
    got=Counter()
    for C,c in w.items():
        if c:
            for e in combinations(C,2): got[e]+=c
    assert {e:c for e,c in got.items() if c} == dict(target)
    return len(E),sum(c>0 for c in w.values()),sum(c<0 for c in w.values())


def fractional(q):
    N=q*q+1
    if q%2:
        n={1:(5*q*q-4*q+15)//8,3:(q-1)*(q+5)//4,5:(q-1)*(q-3)//8}
    else:
        n={0:(q*q-2*q+4)//4,2:q*(q+2)//2,4:q*(q-2)//4}
    assert all(c>=0 and (not c or 0<=t<=q) and t%2==q%2 for t,c in n.items())
    assert sum(n.values())==N
    E=lambda f:sum((F(c,N)*f(t) for t,c in n.items()),F(0))
    assert E(lambda t:t)==F(2*q*q,N)
    assert E(lambda t:t*(t-1))==F(4*q*(q-1),N)
    assert E(lambda t:F(t*(t-1),4*q*(q-1)))==F(1,N)
    if q>=3:
        assert E(lambda t:F(t*(q-t),2*q*(q-1)*(q-2)))==F(1,N)
    if q>=4:
        assert E(lambda t:F((q-t)*(q-t-2),q*(q-1)*(q-2)*(q-3)))==F(1,N)
    assert E(lambda t:F(t,2*q))==F(q,N)
    assert E(lambda t:F(q-t,q*(q-1)))==F(q-1,N)
    # Empty-row pair marginal, mixed marginals: evaluate directly, not by degree balance.
    Z=(q*q-q+2)//2
    fill=lambda t:(q+2-t)//2
    assert E(lambda t:F(t*fill(t),2*q*Z))==F(1,N)
    assert E(lambda t:F((q-t)*fill(t),q*(q-1)*Z))==F(1,N)
    assert E(lambda t:F(fill(t)*(fill(t)-1),Z*(Z-1)))==F(1,N)
    return n

if __name__=='__main__':
    for q in (4,5,6,7,10,12,15):
        for triple in (False,True):
            rows=traces(q,triple)
            if sum(not t for t in rows)<q+3: continue
            print('SIGNED',q,'degree',max(map(len,rows)),signed_decompose(rows,q+1))
    for q in range(3,301):
        fractional(q)
    print('FRACTIONAL exact all pair types and integer orbit totals: q=3..300 PASS')
    print('q=15 orbit counts',fractional(15))
