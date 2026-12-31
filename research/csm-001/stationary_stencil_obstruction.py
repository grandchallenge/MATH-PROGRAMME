"""Exact rate-stencil stationarity obstruction for the physical bilayer.

Numeric replay uses only the standard library. The uniform-in-A symbolic
certificate uses SymPy 1.14.0 (also pinned by other programme proof oracles).
No Gibbs probabilities, macroscopic spectral data or stochastic fitting enter.
"""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations, product


def canonical(sites):
    """Spatial translation orbit; physical layer labels are preserved."""
    if not sites:
        return ()
    a = min(x for x, y, layer in sites)
    b = min(y for x, y, layer in sites)
    return tuple(sorted((x-a, y-b, layer) for x, y, layer in sites))


def indicator_polynomial(ones, zeros):
    for k in range(len(zeros)+1):
        for subset in combinations(zeros, k):
            yield canonical(tuple(ones)+subset), (-1)**k


def build_rows(q, layers=2, vertical=True, reflection=True):
    """a_e=c_e J_e. On endpoints 10/01 its values are q^d_+ t and
    -q^(-d)_+ t, respectively, for d=right minus left neighbor count.
    Thus all unknowns respect actual exchange reversal and detailed balance.
    """
    def neighbors(s):
        x, y, l = s
        return [(x+1,y,l), (x-1,y,l), (x,y+1,l), (x,y-1,l)]
    dirs = [(1,0),(0,1)] if vertical else [(1,0)]
    bonds = [((0,0,l),(dx,dy,l)) for l in range(layers) for dx,dy in dirs]
    if layers == 2:
        bonds.append(((0,0,0),(0,0,1)))
    shapes = defaultdict(dict)
    meta = []
    for a,b in bonds:
        left = sorted(set(neighbors(a))-{b})
        right = sorted(set(neighbors(b))-{a})
        env = tuple(left+right)
        for bits in product((0,1), repeat=len(env)):
            d = sum(bits[len(left):])-sum(bits[:len(left)])
            u,v = q**max(d,0),q**max(-d,0)
            on = [e for e,t in zip(env,bits) if t]
            off = [e for e,t in zip(env,bits) if not t]
            col = defaultdict(int)
            for shape,c in indicator_polynomial([a]+on,[b]+off):
                col[shape] += u*c
            for shape,c in indicator_polynomial([b]+on,[a]+off):
                col[shape] -= v*c
            j = len(meta)
            meta.append((a,b,env,bits))
            for shape,value in col.items():
                if value:
                    shapes[shape][j] = value
    ordered = sorted(shapes)
    rows = [shapes[key] for key in ordered]
    if reflection:
        # Only horizontal reflection constraints are needed; vertical and
        # rung coefficients are left unrestricted. No layer symmetry imposed.
        index = {m:i for i,m in enumerate(meta)}
        for i,(a,b,env,bits) in enumerate(meta):
            if b[0] != 1:
                continue
            reflected = tuple(bits[env.index((x,-y,l))] for x,y,l in env)
            j = index[(a,b,env,reflected)]
            if i < j:
                rows.append({i:1,j:-1})
    return rows,meta,ordered


def eliminate(rows, convert, zero, score, inspect=lambda pivot: None):
    """Sparse exact row elimination; return rank and certify every division."""
    rows = [{j:convert(v) for j,v in r.items()} for r in rows]
    rank = 0
    while True:
        rows = [r for r in rows if r]
        if not rows:
            return rank
        idx = min(range(len(rows)), key=lambda i:len(rows[i]))
        r = rows.pop(idx)
        j = min(r, key=lambda i:(score(r[i]),i))
        pivot = r.pop(j)
        inspect(pivot)
        rank += 1
        r = {i:x/pivot for i,x in r.items()}
        for a in rows:
            if j not in a:
                continue
            u = a.pop(j)
            for i,x in r.items():
                y = a.get(i,zero)-u*x
                if y:
                    a[i] = y
                else:
                    a.pop(i,None)


def numeric_rank(A, layers=2, vertical=True, reflection=True):
    if A < 1:
        raise ValueError("aligned bond weight must be >= 1")
    rows,meta,_ = build_rows(Fraction(A)**2,layers,vertical,reflection)
    rank = eliminate(rows,Fraction,Fraction(0),
                     lambda x:x.numerator.bit_length()+x.denominator.bit_length())
    return len(rows),len(meta),rank


def symbolic_certificate():
    """All pivots are nonzero for every real q>1, not just generic q.

    For each exact numerator and denominator polynomial substitute q=t+1.
    Same-sign coefficients, with at least one nonzero, prove nonvanishing
    for every t>0. The starting entries are polynomials; every subsequent
    rational row operation is therefore valid at every q>1.
    """
    import sympy as sp
    from sympy.polys.fields import field
    K,q = field("q",sp.QQ)
    t = sp.Symbol("t")
    pivot_types = set()
    def inspect(v):
        for p in (v.numer,v.denom):
            expr = p.as_expr().subs(q.as_expr(),t+1)
            co = sp.Poly(expr,t).all_coeffs()
            assert any(co)
            assert all(c >= 0 for c in co) or all(c <= 0 for c in co)
        pivot_types.add(str(sp.factor(v.as_expr())))
    rows,meta,_ = build_rows(q)
    rank = eliminate(rows,K,K.zero,
                     lambda x:x.numer.degree()+x.denom.degree(),inspect)
    assert len(rows) == 1261 and len(meta) == rank == 512
    return len(rows),len(meta),rank,tuple(sorted(pivot_types))


def verify_translation_encoding(A):
    """Independently count finite-pattern translated stencil incidences.

    Compare with monomial-orbit counts for every unknown simultaneously.
    Finite sets in the empty infinite lattice avoid any torus wrap ambiguity.
    """
    import random
    q = Fraction(A)**2
    rows,meta,shapes = build_rows(q,reflection=False)
    index = {m:i for i,m in enumerate(meta)}
    bonds = sorted(set((a,b,env) for a,b,env,bits in meta))
    rng = random.Random(58022)
    fixtures = [{(0,0,0)}, {(0,0,1)}, {(0,0,0),(1,0,0),(0,1,0)}]
    support = [(x,y,l) for x in range(-2,3) for y in range(-2,3) for l in (0,1)]
    for p in (1,4,8,16,24,40,49):
        fixtures.append(set(rng.sample(support,p)))
    def shift(s,x,y):
        return (s[0]+x,s[1]+y,s[2])
    for occ in fixtures:
        direct = [Fraction(0)]*len(meta)
        for a,b,env in bonds:
            anchors = {(x-s[0],y-s[1]) for x,y,l in occ for s in (a,b) if l==s[2]}
            for x,y in anchors:
                i,j = shift(a,x,y) in occ, shift(b,x,y) in occ
                if i == j:
                    continue
                bits = tuple(int(shift(s,x,y) in occ) for s in env)
                d = sum(bits[len(env)//2:])-sum(bits[:len(env)//2])
                direct[index[(a,b,env,bits)]] += q**max(d,0) if i else -q**max(-d,0)
        indirect = [Fraction(0)]*len(meta)
        for shape,row in zip(shapes,rows):
            assert shape
            s = shape[0]
            count = sum(all(shift(v,x-s[0],y-s[1]) in occ for v in shape)
                        for x,y,l in occ if l==s[2])
            for j,v in row.items():
                indirect[j] += count*v
        assert indirect == direct
    # Infinite-temperature horizontal occupation-difference current.
    rows,meta,_ = build_rows(Fraction(1))
    v = [int(b[0]==1) for a,b,env,bits in meta]
    assert any(v) and all(sum(a*v[j] for j,a in r.items())==0 for r in rows)
    return len(fixtures)


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--symbolic",action="store_true")
    args = parser.parse_args()
    if args.symbolic:
        print("UNIFORM q>1 CERTIFICATE",symbolic_certificate())
    else:
        for A in (1,2,1024):
            print(A,numeric_rank(A))
        print("translation encoding fixtures",verify_translation_encoding(1024))
