"""Construct signed INTEGER decompositions using ONLY saturated cliques.
Inputs are synthetic partial incidence systems, NOT projective planes.
"""
from collections import Counter
from itertools import combinations
from erdos665_clique_barrier import traces, edge


def verify_partial(rows, q):
    assert len(rows) == q*q+q+1
    assert all(t <= frozenset(range(q)) for t in rows)
    assert all(sum(i in t for t in rows)==q+1 for i in range(q))
    assert all(sum({i,j} <= t for t in rows)==1 for i,j in combinations(range(q),2))


def saturated_decompose(rows, q):
    verify_partial(rows,q)
    k=q+1; N=q*q+1; v=len(rows); b=max(map(len,rows))
    E=tuple(i for i,t in enumerate(rows) if not t)
    V=tuple(i for i,t in enumerate(rows) if t)
    assert len(E)>=max(2*b-1,b+2)
    P0=tuple(next(r for r in V if rows[r]=={i}) for i in range(q))
    M=tuple(r for r in V if r not in P0)
    target={(r,s):1 for r,s in combinations(range(v),2) if not rows[r]&rows[s]}
    w=Counter(); residual=Counter(target)
    def partition(*moves):
        used=frozenset().union(*(rows[r] for r in moves))
        assert len(used)==sum(len(rows[r]) for r in moves)
        return tuple(r for r in P0 if not rows[r]&used)+moves
    def apply(P,fill,c):
        if not c: return
        C=tuple(sorted(P+tuple(fill)))
        assert len(C)==len(set(C))==k
        assert sum(len(rows[r]) for r in C)==q
        assert frozenset().union(*(rows[r] for r in C))==frozenset(range(q))
        w[C]+=c
        for e in combinations(C,2):
            assert e in target
            residual[e]-=c
    def init(P,c):
        apply(P,E[:k-len(P)],c)
    # Phase 1: all nonempty pair margins and diagonal counts by degree-two Mobius differences.
    m={r:k-len(rows[r]) for r in V}
    init(P0,N)
    for r in M:
        init(partition(r),m[r]); init(P0,-m[r])
    for r,s in combinations(M,2):
        if not rows[r]&rows[s]:
            init(partition(r,s),1); init(partition(r),-1)
            init(partition(s),-1); init(P0,1)
    assert sum(w.values())==N
    assert all(residual[edge(r,s)]==0 for r,s in combinations(V,2))
    for r in V:
        assert sum(c for C,c in w.items() if r in C)==m[r]
    assert all(sum(residual[edge(r,a)] for a in E)==0 for r in V)
    # Phase 2: all mixed edges, via signed partition-span corrections.
    p=E[-1]
    def swap(P,a,c):
        f=k-len(P)
        common=tuple(r for r in E if r not in (a,p))[:f-1]
        assert len(common)==f-1
        apply(P,common+(a,),c); apply(P,common+(p,),-c)
    for a in E[:-1]:
        c={r:residual[edge(r,a)] for r in V}
        h=[sum(c[r] for r in V if i in rows[r]) for i in range(q)]
        assert len(set(h))==1
        # c = h*z0 + sum c[r]*(z_Pr-z0). Aggregate z0 coefficient.
        swap(P0,a,h[0]-sum(c[r] for r in M))
        for r in M:
            swap(partition(r),a,c[r])
        assert all(residual[edge(r,a)]==0 for r in V)
    assert all(residual[edge(r,a)]==0 for r in V for a in E)
    assert all(sum(residual[edge(a,d)] for d in E if d!=a)==0 for a in E)
    # Phase 3: zero-degree complete-graph residual via four-edge switches.
    r=next(r for r in M if len(rows[r])>=2)
    P=partition(r); f=k-len(P)
    def switch(u,vv,a,b,c):
        common=tuple(d for d in E if d not in (u,vv,a,b))[:f-2]
        assert len(common)==f-2 and len({u,vv,a,b})==4
        apply(P,common+(u,vv),c); apply(P,common+(u,b),-c)
        apply(P,common+(a,vv),-c); apply(P,common+(a,b),c)
    a,b=E[:2]; O=E[2:]
    for u,vv in combinations(O,2):
        switch(u,vv,a,b,residual[edge(u,vv)])
    assert all(residual[edge(u,vv)]==0 for u,vv in combinations(O,2))
    assert residual[edge(a,b)]==0
    p=O[-1]
    for u in O[:-1]:
        # e_ua - e_ub - e_pa + e_pb
        switch(u,a,p,b,residual[edge(u,a)])
    assert not any(residual.values())
    # Independent direct edge and saturation replay of the final signed output.
    got=Counter(); total=0
    for C,c in w.items():
        if not c: continue
        assert len(C)==q+1 and sum(len(rows[r]) for r in C)==q
        assert frozenset().union(*(rows[r] for r in C))==frozenset(range(q))
        total+=c
        for e in combinations(C,2): got[e]+=c
    assert total==N
    assert {e:c for e,c in got.items() if c}==target
    return len(target),len(E),sum(c>0 for c in w.values()),sum(c<0 for c in w.values())


def multitraces(q,groups):
    """Replace cliques of selected pairs by higher traces, preserving exact partial axioms."""
    G=[frozenset(g) for g in groups]
    assert all(len(a&b)<=1 for a,b in combinations(G,2))
    rows=[frozenset(p) for p in combinations(range(q),2) if not any(set(p)<=g for g in G)]+G
    rows += [frozenset([i]) for i in range(q) for _ in range(q+1-sum(i in t for t in rows))]
    rows += [frozenset()]*(q*q+q+1-len(rows))
    return rows

if __name__=='__main__':
    for q in (3,4,5,6,7,10,12,15):
        for triple in (False,True):
            rows=traces(q,triple)
            if sum(not t for t in rows)<max(2*max(map(len,rows))-1,max(map(len,rows))+2): continue
            print('SATURATED',q,'degree',max(map(len,rows)),saturated_decompose(rows,q))
    for q,G in [(7,[(0,1,2,3),(3,4,5,6)]),(10,[(0,1,2,3,4),(4,5,6,7,8)]),(12,[(0,1,2,3,4,5),(5,6,7,8,9,10)])]:
        rows=multitraces(q,G)
        print('SATURATED',q,'degree',max(map(len,rows)),saturated_decompose(rows,q))
    print('All exact signed integer saturated-clique edge marginals verified.')
