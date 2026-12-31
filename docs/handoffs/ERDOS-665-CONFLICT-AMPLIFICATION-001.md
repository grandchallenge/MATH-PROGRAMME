# Erdős #665: conflict amplification and constructive repair

**Status:** PROVED_ON_PAPER_UNADJUDICATED (candidate mathematical arguments only; no independent specialist or Lean certification, no novelty claim, and no resolution of #665).
Research date: 2026-12-05. Continuation of [the saturated-clique lattice barrier](ERDOS-665-SATURATED-CLIQUE-LATTICE-BARRIER-001.md). Source docket: [#1936](https://github.com/grandchallenge/MATH-PROGRAMME/issues/1936). The request is to seek unavoidable conflicts in simultaneous nonnegative integer realizations. This handoff preserves a quantitative repair threshold, not new arithmetic exclusions.

## 1. Setting and result

Let $q\geq2$, $k=q+1$, $v=q^2+q+1$. The Boolean matrix $A=[B\mid C]$ has $v$ rows (prospective lines) and $v$ columns (prospective points); $B$ consists of $q$ selected point columns. All columns have weight $k$, $B^\top B=qI_q+J_q$, and saturation imposes $B^\top C=J_{q,v-q}$. The columns of $C$ represent saturated cliques; repetitions are allowed. Any pair of distinct rows of $B$ meets in at most one selected column, as follows from the column intersections. No trace-degree bound is needed for the primary theorem.

Set $M=qI_v+J_v$, $R=AA^\top-M$, $E=A^\top A-M$, $h=A\mathbf1-k\mathbf1$, and

$$
\Phi=\sum_{i<j}R_{ij}^2.
$$

If $B$ has no projective-plane completion at order $q$, every saturated candidate satisfies $\Phi\geq2q+2$. If $h=0$, the stronger bound is $\Phi\geq2q+4$. If no projective plane of order $q$ exists, then unbalanced candidates have $\Phi\geq3q$. These are conditional gap statements, not proofs that any new order fails to admit a plane.

## 2. Exact conservation identities

Since each column has weight $k$, $A^\top\mathbf1=k\mathbf1$, $\sum_i h_i=0$, $\mathrm{diag}R=h$, and $\mathrm{diag}E=0$. Saturation makes every entry of $E$ incident to a selected column zero. Direct multiplication gives

$$
\sum_{j\ne i}R_{ij}=q h_i,\qquad E\mathbf1=A^\top h.
$$

The sum of upper-triangular off-diagonal entries of $R$ is zero, since the $v$ columns all contribute $\binom{k}{2}$ pairs and $v-1=k(k-1)$. In particular $\Phi$ is even, by the integer congruence $r^2\equiv r\pmod2$.

The Gram matrices have equal traces and equal squared Frobenius norms before subtracting $M$. Since $\|A\mathbf1\|^2-\|A^\top\mathbf1\|^2=\|h\|^2$, expanding both squares yields

$$
\|R\|_F^2-\|E\|_F^2=2\|h\|^2,\qquad
\|E\|_F^2=2\Phi-\|h\|^2.
$$

## 3. Elementary completion lemma

Suppose there are $v-d$ distinct subsets of size $k$ of a fixed set of size $v$, any two intersecting in exactly one element, with $0\leq d\leq k$. Then these subsets extend to the blocks of a projective plane (or its dual) of order $q$.

For a point $x$ with replication $r_x$, the sets through $x$ use disjoint sets of $k-1$ other points; hence $r_x\leq k$. Let $\delta_x=k-r_x$. Incidence counting and unique block intersections give

$$
\sum_x\delta_x=kd,\qquad
\sum_x\delta_x(\delta_x-1)=d(d-1).
$$

The second identity follows by expanding $\sum_x\binom{r_x}{2}=\binom{v-d}{2}$. If $d>0$ and no point has deficiency one, the left side of the second identity is at least $kd$, contrary to $d-1<k$. Choose $p$ of deficiency one. Its $k-1$ incident blocks cover all but $k-1$ of the other points. Add the block consisting of $p$ and those uncovered points. Every old block through $p$ meets the new block at $p$ only; each old block not through $p$ meets the $k-1$ blocks through $p$ in distinct points and has precisely one remaining point, which belongs to the new block. This reduces $d$ by one. Iterate. At $d=0$, all replication numbers equal $k$ and pair counting yields every point pair exactly once. The projective-plane axioms hold for $q\geq2$.

This is a self-contained conservative threshold. Classical extensions of partial projective planes, such as S. Dow (1983), DOI 10.1016/0012-365X(83)90036-5, are related but not needed for these arguments. Novelty of the present conflict-energy transfer is not established.

## 4. Balanced candidates: alternating integer cycles

For $h=0$, $E\mathbf1=0$, and $\sum_{i<j}E_{ij}^2=\Phi$. Construct a signed multigraph on the column indices: a nonzero $E_{ij}$ contributes $|E_{ij}|$ parallel edges of its sign. At every vertex the positive and negative degrees coincide. Pair the positive and negative incident half-edges at each vertex, decomposing the signed multigraph into closed alternating walks of even length. Taking every other vertex of each walk covers every erroneous pair, even if vertices repeat. The resulting vertex cover $U$ satisfies

$$
|U|\leq \tfrac12\sum_{i<j}|E_{ij}|
\leq\tfrac12\Phi.
$$

The selected columns are isolated in this graph, so $U$ does not remove any column of $B$. The remaining columns are sets of size $k$ meeting pairwise exactly once, with at most $\Phi/2$ missing blocks. If $\Phi\leq2q+2$, the completion lemma gives a projective plane in the dual interpretation of the columns, preserving $B$ exactly after assigning labels to the added columns. Thus nonextendibility of $B$ implies the even-integer bound $\Phi\geq2q+4$ for balanced candidates.

## 5. Unbalanced candidates: localization of defects

For $h\ne0$ let $2m=\|h\|_1$. The row conservation identities and integrality imply

$$
2\Phi\geq 2\sum_{i<j}|R_{ij}|
\geq q\|h\|_1=2mq.
$$

When $m\geq3$, this gives $\Phi\geq3q$. When $m=2$, multiply each row conservation law by the sign of its degree deviation. This gives $4q=\sum_{i<j}(\mathrm{sgn}h_i+\mathrm{sgn}h_j)R_{ij}$. At most two pairs have equal nonzero signs, since each sign has total absolute mass two. For integer $r$, $2|r|\leq r^2+1$ and $|r|\leq r^2$, so $\Phi\geq4q-2\geq3q$.

In the remaining case $m=1$, there are exactly two unbalanced rows $u,z$, with $h_u=1,h_z=-1$. Subtracting their row conservation laws cancels the shared edge $uz$ and gives $2q$. The squared error on edges incident to $u$ or $z$ is therefore at least $2q$, by $|r|\leq r^2$. In particular every unbalanced candidate has $\Phi\geq2q$.

At $\Phi=2q$, all errors outside those two rows vanish. Delete $u,z$. All remaining rows are sets of size $k$ meeting pairwise in precisely one point. By the completion lemma they extend by two rows to a plane. The prescribed trace on those two restored rows is unique up to their interchange: each selected point has its original total membership zero, one, or two across the two deleted rows, since its column weight is fixed and all other rows are unchanged. For two selected points each having membership one, their membership in the same deleted row is determined by whether their pair is already realized among the retained rows. Both the original $B$ and the completed plane realize each selected pair exactly once. Thus the partition of the singleton-membership points into the two restored traces agrees up to swapping the rows; points of membership two are on both rows. Restore the labels by this swap. The completed plane preserves $B$. Combining with the balanced case and evenness establishes the general bound $\Phi\geq2q+2$ when $B$ is nonextendible.

More generally, if $\Phi<3q$ and $h\ne0$, only $m=1$ is possible. Delete the two unbalanced rows and one endpoint of each remaining erroneous row pair. The number of deleted rows is at most $2+\Phi-2q\leq q+1$. The completion lemma now gives a plane, although preserving the exact trace matrix on more than two restored rows is not proved. This establishes the no-plane bound $\Phi\geq3q$ for unbalanced candidates. If the original traces have maximum size $b$ and $\Phi\leq2q+t$ for an integer $0\leq t<q$, the completion has the same $q$ selected point labels and maximum trace size at most $b(t+2)$: any newly restored row can contain no more selected points than the total selected incidences removed, at most $b(t+2)$. This is a refined-spectrum stability implication, not a new exclusion.

## 6. Limit and next proof obligation

For every nonextendible trace matrix, the conflict energy is separated from zero by a linear gap. For an order with no projective plane and $q\geq4$, every saturated candidate has energy at least $2q+4$, using the balanced and unbalanced results. The implication remains conditional; the known nonexistence orders do not supply arbitrarily long gaps in the refined spectrum. The next obligation is an independent, arithmetic lower bound on the defect for all admissible trace systems at suitable composite orders (or an exact nonlinear obstruction), not another signed linear certificate. In particular, bounded energy or a positive defect in a single sampled candidate is not a nonexistence proof.

## 7. Exact replay evidence

The following script was executed in the conversation's local Python environment with NumPy 2.3.5 and seed 6652026. It checks the conservation identities, 44 constructive completions of partial planes, 20 single-incidence moves, 20 balanced switches and 12 synthetic degree-two composite-order candidates. It is author-side replay, not independently attested or exhaustive evidence about any order. The single-incidence moves achieve energy exactly $2q$ and are repairable. Synthetic candidates at orders 6, 10, 12 and 15 are not projective planes.

Script SHA-256: e798babf32c700cdce0ee1ad76ebcfa49fc071bdb3147bb39cb6371ffa5c964a.
Observed output SHA-256: b83c3ca91bbf288e6dbe86565c9aebad9719abfe0212549f5ff663ec97ad5048.

```python
"""Exact integer replay of conflict-gap identities and partial-plane repair.
No claims about non-prime-power plane existence are inferred from these tests.
Requires Python 3 and NumPy; fixed seed. All matrix arithmetic uses int64.
"""
from itertools import combinations
import numpy as np


def plane(q):
    points = [(x,y) for x in range(q) for y in range(q)] + [('inf',m) for m in range(q+1)]
    lines = [{i for i,(x,y) in enumerate(points[:q*q]) if (y-m*x-c)%q==0}|{q*q+m} for m in range(q) for c in range(q)]
    lines += [{i for i,(x,y) in enumerate(points[:q*q]) if x==c}|{q*q+q} for c in range(q)]
    lines += [set(range(q*q,len(points))) ]
    A=np.zeros((len(lines),len(points)),dtype=np.int64)
    for i,L in enumerate(lines): A[i,list(L)]=1
    S=[x*q+x*x%q for x in range(q)]
    rest=[i for i in range(len(points)) if i not in S]
    return A[:,S+rest]


def metrics(A,q):
    v=q*q+q+1;k=q+1
    assert A.shape==(v,v) and np.all((A==0)|(A==1)) and np.all(A.sum(0)==k)
    B=A[:,:q]; C=A[:,q:]; M=q*np.eye(v,dtype=np.int64)+np.ones((v,v),dtype=np.int64)
    assert np.array_equal(B.T@B,q*np.eye(q,dtype=np.int64)+np.ones((q,q),dtype=np.int64))
    assert np.all(B.T@C==1)
    assert np.all((B@B.T)[np.triu_indices(v,1)]<=1)
    R=A@A.T-M; E=A.T@A-M; h=A.sum(1)-k
    f=int(np.sum(np.triu(R,1)**2))
    assert np.array_equal(np.diag(R),h) and np.all(np.diag(E)==0)
    assert np.array_equal(R.sum(1)-h,q*h)
    assert np.array_equal(E.sum(1),A.T@h)
    assert int(np.sum(E**2))==2*f-int(h@h)
    assert np.sum(np.triu(R,1))==0 and f%2==0
    if np.any(h): assert f>=2*q
    return f,h,R,E


def alternating_cover(E):
    n=len(E);edges=[];pos=[[] for _ in range(n)];neg=[[] for _ in range(n)]
    for i,j in zip(*np.where(np.triu(E,1)!=0)):
        x=int(E[i,j]);dest=pos if x>0 else neg
        for _ in range(abs(x)):
            e=len(edges);edges.append((int(i),int(j)));dest[i].append(e);dest[j].append(e)
    mate={}
    for v in range(n):
        assert len(pos[v])==len(neg[v])
        for p,m in zip(pos[v],neg[v]):mate[(v,p)]=m;mate[(v,m)]=p
    unused=set(range(len(edges)));cover=set()
    while unused:
        e=min(unused);start=edges[e][0];u=start;walk=[]
        while True:
            walk.append(u);unused.remove(e)
            a,b=edges[e];w=b if u==a else a
            e=mate[(w,e)];u=w
            if e not in unused:
                assert u==start
                break
        assert len(walk)%2==0
        cover.update(walk[::2])
    assert all(i in cover or j in cover for i,j in edges)
    assert len(cover)<=len(edges)//2
    return cover


def complete(blocks,q):
    v=q*q+q+1;k=q+1
    blocks=[set(x) for x in blocks]
    assert len(blocks)>=v-k
    assert all(len(x)==k for x in blocks)
    assert all(len(a&b)==1 for a,b in combinations(blocks,2))
    steps=0
    while len(blocks)<v:
        d=v-len(blocks);r=np.zeros(v,dtype=np.int64)
        for B in blocks:r[list(B)]+=1
        delta=k-r
        assert np.all(delta>=0) and delta.sum()==k*d and delta@(delta-1)==d*(d-1)
        p=int(np.flatnonzero(delta==1)[0]);covered=set().union(*(B for B in blocks if p in B))
        new={p}|(set(range(v))-covered)
        assert len(new)==k and all(len(new&B)==1 for B in blocks)
        blocks.append(new);steps+=1
    return blocks,steps


def synthetic(q,rng):
    # Candidate degree-two trace system: one secant per pair, two tangents per point.
    v=q*q+q+1;B=np.zeros((v,q),dtype=np.int64);pair={};single=[];r=0
    for i,j in combinations(range(q),2):B[r,[i,j]]=1;pair[(i,j)]=r;r+=1
    for i in range(q):single.append((r,r+1));B[r:r+2,i]=1;r+=2
    C=np.zeros((v,q*q+1),dtype=np.int64)
    for j in range(q*q+1):
        perm=list(rng.permutation(q));n=int(rng.integers(q//2+1));chosen=[]
        for a in range(n):chosen.append(pair[tuple(sorted(perm[2*a:2*a+2]))])
        for i in perm[2*n:]:chosen.append(int(rng.choice(single[i])))
        chosen+=list(rng.choice(np.arange(r,v),q+1-len(chosen),replace=False));C[chosen,j]=1
    return np.column_stack([B,C])


def main():
    rng=np.random.default_rng(6652026);counts={'partial_repairs':0,'unbalanced_switches':0,'balanced_switches':0,'synthetic_systems':0}
    for q in (3,5,7,11,13):
        A=plane(q);v=len(A);f,h,R,E=metrics(A,q);assert f==0
        # Arbitrary partial planes with up to q+1 deleted columns.
        for d in range(1,q+2):
            keep=set(range(v))-set(rng.choice(np.arange(q,v),d,replace=False))
            _,steps=complete([np.flatnonzero(A[:,i]) for i in sorted(keep)],q);assert steps==d;counts['partial_repairs']+=1
        empty=np.flatnonzero(A[:,:q].sum(1)==0)
        # A one-incidence move preserves saturation but changes two row degrees.
        for _ in range(4):
            c=int(rng.integers(q,v));u=int(rng.choice(empty[A[empty,c]==1]));z=int(rng.choice(empty[A[empty,c]==0]));P=A.copy();P[u,c]=0;P[z,c]=1
            f,h,R,E=metrics(P,q);assert f==2*q
            bad=np.flatnonzero(h);assert len(bad)==2
            keep=[i for i in range(v) if i not in bad]
            blocks,steps=complete([np.flatnonzero(P[i]) for i in keep],q);assert steps==2
            old=sorted(tuple(np.flatnonzero(P[i,:q])) for i in bad)
            new=sorted(tuple(sorted(x & set(range(q)))) for x in blocks[-2:]);assert old==new
            counts['unbalanced_switches']+=1
        # A two-column 2x2 switch preserves both margins and saturation.
        for _ in range(4):
            while True:
                c,d=map(int,rng.choice(np.arange(q,v),2,replace=False));u=empty[(A[empty,c]==1)&(A[empty,d]==0)];z=empty[(A[empty,c]==0)&(A[empty,d]==1)]
                if len(u) and len(z):break
            i=int(rng.choice(u));j=int(rng.choice(z));P=A.copy();P[i,c]=P[j,d]=0;P[j,c]=P[i,d]=1
            f,h,R,E=metrics(P,q);assert not np.any(h)
            cover=alternating_cover(E);assert len(cover)<=f//2 and not (cover & set(range(q)))
            if len(cover)<=q+1:complete([np.flatnonzero(P[:,i]) for i in range(v) if i not in cover],q)
            counts['balanced_switches']+=1
        print(f'PG(2,{q}): single-incidence gap {2*q}; last balanced switch energy {f}; cover {len(cover)}')
    for q in (6,10,12,15):
        for _ in range(3):
            A=synthetic(q,rng);f,h,R,E=metrics(A,q);assert f>=2*q;counts['synthetic_systems']+=1
        print(f'Synthetic q={q}: last energy {f}; no existence claim')
    print('PASS',counts)
if __name__=='__main__':main()
```

Observed output:

```text
PG(2,3): single-incidence gap 6; last balanced switch energy 8; cover 4
PG(2,5): single-incidence gap 10; last balanced switch energy 16; cover 2
PG(2,7): single-incidence gap 14; last balanced switch energy 24; cover 4
PG(2,11): single-incidence gap 22; last balanced switch energy 40; cover 2
PG(2,13): single-incidence gap 26; last balanced switch energy 48; cover 22
Synthetic q=6: last energy 1166; no existence claim
Synthetic q=10: last energy 15734; no existence claim
Synthetic q=12: last energy 44130; no existence claim
Synthetic q=15: last energy 185120; no existence claim
PASS {'partial_repairs': 44, 'unbalanced_switches': 20, 'balanced_switches': 20, 'synthetic_systems': 12}
```
