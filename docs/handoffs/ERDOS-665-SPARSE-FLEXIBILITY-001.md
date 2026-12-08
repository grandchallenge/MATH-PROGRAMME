# Erdős #665: determining sets, arc separation, and bounded-degree entropy

**Status:** PROVED_ON_PAPER_UNADJUDICATED (candidate deductions; no independent specialist review, novelty claim, Lean certification or solution of #665).

Date: 2026-12-07. Continuation of [the exact deletion spectrum](ERDOS-665-DELETION-SPECTRUM-001.md) (merged PR #4138) and the sparse-flexibility investigation. Source docket #1936. This note proves structural rigidity in arbitrary projective planes and finishes the balanced-supersaturation container argument. It does not exclude any new plane order.

## 1. Short determining sets

Fix integers $b\geq2$ and $e\geq0$. Let $S$ have size $a=(b-1)q+b-e$ in an arbitrary plane of order $q$, with all line occupancies at most $b$. Take $q$ sufficiently large with $b,e$ fixed. Call lines of occupancy $b$ full, and those of occupancy between 1 and $b-1$ short. Counting through selected points gives $\sum_\ell s_\ell(b-s_\ell)=ae$, where $s_\ell=|\ell\cap S|$. The number $M$ of short lines is at most $ae/(b-1)$.

At any exterior point $P$, write $f(P),t(P)$ for the full and short line counts. Then $bf(P)+(b-1)t(P)\geq a$. If $f(P)<a/(2b)$, then $t(P)>a/(2(b-1))$. The identity $\sum_P\binom{t(P)}2=\binom M2$ implies at most $8e^2$ such exterior points (use $t(t-1)\geq t^2/2$ for $t\geq2$).

Put $v=q^2+q+1$ and $p=(6b\log v/a)^{1/b}$, which is below 1 for large $q$. Sample each member of $S$ independently with probability $p$. The full secants through a fixed exterior point have disjoint traces. For every nonexceptional exterior point the probability that none of these traces is completely sampled is at most $(1-p^b)^{a/(2b)}\leq v^{-3}$. Union bound and Markov's inequality give a sample $F\subseteq S$ of size at most $2ap$ which covers all nonexceptional exterior points by full secants of $F$.

Define $R_b(F)$ as the union of $F$ and the points lying on no line containing at least $b$ members of $F$. Then $S\subseteq R_b(F)$ and $|R_b(F)\setminus S|\leq8e^2$. In particular $|F|=O_{b,e}(q^{1-1/b}(\log q)^{1/b})$. For each fixed fingerprint there are at most $\binom{a+8e^2}{a}$ possible sets $S$. Counting fingerprints therefore bounds the number of admissible sets of size $a$ by $\exp(O_{b,e}(q^{1-1/b}(\log q)^{1+1/b}))$. For ordinary arcs of size $q$, take $b=2,e=2$.

## 2. Replacement-distance separation

If $S,T$ have the same near-capacity parameters, put $d=|T\setminus S|=|S\setminus T|$. Each full secant of $S$ through any new point must lose at least one member of $S$; the traces are disjoint, so $f(P)\leq d$ for $P\in T\setminus S$. Put $u=\max(0,\lceil(a-bd)/(b-1)\rceil)$. Every new point has at least $u$ short lines through it. Intersections and the union bound with pairwise overlaps give

$$
d\binom u2\leq\binom M2,\qquad du-\binom d2\leq M.
$$

If $d<a/(2b)$, exterior rigidity gives $d\leq8e^2$. In this bounded range the second inequality forces $d\leq e$ for sufficiently large $q$, since $M\leq ae/(b-1)$ and $u\geq(a-bd)/(b-1)$. Otherwise $d\geq a/(2b)$; the first inequality gives $u=O_{b,e}(\sqrt q)$ and hence $d\geq a/b-O_{b,e}(\sqrt q)$. Thus the replacement distances are either at most $e$ or linear in $q$, up to the square-root correction. For ordinary arcs of size $q$, distances are at most two or at least $q/2-O(\sqrt q)$. The close relation is transitive for large orders by the triangle inequality and the separation gap. It describes clusters, not existence of any cluster.

## 3. General bounded-degree templates

Use Corollary 3.6 of Saxton and Thomason, Hypergraph Containers, arXiv:1204.6595v3, printed page 14 (page image inspected), with fixed edge reduction factor $1/4$. For fixed uniformity $r=b+1$, it suffices that the sum over $2\leq j\leq r$ of $\Delta_j/(d_H\tau^{j-1})$ be smaller than a sufficiently small positive constant depending only on $r$, where $d_H$ is average degree. The number of children is at most $\exp(O_b(m\tau\log(1/\tau)))$. Each independent set lies in a child and at least three quarters of the edges are removed.

For a vertex set $U$ of size $m\geq 4r(q+1)$, let $L=\lfloor m/(2(q+1))\rfloor$. On each line partition its trace into disjoint groups of size $L$, discarding remainders, and include every subset of size $r$ in each group. At least half of the $m(q+1)$ incidences survive. Therefore $d_H\geq c_b qL^b$ and $\Delta_1\leq C_b qL^b$, while $\Delta_j\leq L^{r-j}$ for $j\geq2$ by unique pair incidence. Take $\tau=K_b/(Lq^{1/b})$. The codegree ratios are $O_b(K_b^{1-j}q^{-1+(j-1)/b})$, so a sufficiently large constant $K_b$ works uniformly for large $q$. Every child removes at least a fixed fraction of the vertices, since the deleted edges are bounded by the number of removed vertices times $\Delta_1$. Iterating uses $O_b(\log q)$ levels; the logarithm of each branching number is $O_b(q^{1-1/b}\log q)$. Terminal sets have size $O_b(q)$.

For these smaller sets put $\delta=m-((b-1)q+b)>0$. Writing $t_\ell=|U\cap\ell|$, incidence counting gives $\sum_\ell t_\ell(t_\ell-b)=m\delta$. Greedily select subsets of size $r$ inside each line with no pair reused. For a line of occupancy $t\geq r$, each selected tuple eliminates at most $\binom r2\binom{t-2}{r-2}$ available tuples, so a maximal packing has at least $t(t-1)/(r(r-1)\binom r2)$ tuples. Sum over rich lines. Since the positive contributions to the occupancy identity dominate $m\delta$, the resulting hypergraph has at least $c_b m\delta$ edges. Its pair codegree is at most one, hence every higher codegree is at most one. Also $\Delta_1\leq(m-1)/b$ by linearity. Take $\tau=K_b\delta^{-1/b}$. The codegree hypothesis holds when $\delta$ tends to infinity. Every child removes at least $c'_b\delta$ vertices. Stop when $\delta\leq q^{b/(b+1)}$. The excess decreases geometrically until this threshold, so $O_b(\log q)$ levels suffice and the logarithm of the branching number is at most $O_b(q^{b/(b+1)}\log q)$. This gives templates of size at most $(b-1)q+b+q^{b/(b+1)}$, with log count $O_b(q^{b/(b+1)}\log^2 q)=o(q)$. Every admissible set is independent in each auxiliary hypergraph and therefore is covered.

Thus the number $N_b(q,\Pi)$ of admissible sets of size $q$ is at most

$$
\exp(o_b(q))\binom{\lfloor(b-1)q+b+q^{b/(b+1)}\rfloor}{q}.
$$

Stirling's formula gives the upper entropy rate $(b-1)\log(b-1)-(b-2)\log(b-2)$, with $0\log0=0$. Whenever maximal arcs of degree $b$ exist, their subsets of size $q$ attain this leading rate. The estimate is uniform over arbitrary planes, not just field-coordinatized ones. The special near-capacity fingerprint argument above gives a sharper count for $b=2$.

## 4. Limits and literature

Related counting and supersaturation methods are established in Bhowmick and Roche-Newton, Counting Arcs in Fq2, DOI 10.1007/s00454-023-00622-w, and subsequent work. No originality claim is made. The container estimates and determining-set proof are author-side mathematical deductions; independent review remains required. The near-capacity results do not cover arbitrary sets of size $q$ for $b>2$. The general entropy bound covers those sets but does not establish nonexistence or existence. An entropy upper bound, however small, cannot force an integer count to vanish unless it is below one. This is the principal unresolved boundary for #665. The next direction is to connect the short incidence fingerprints or bounded-degree templates to an arithmetic obstruction valid over a dense enough spectrum of hypothetical plane orders.

## 5. Executed evidence

Local Python exact tests: 84 closure fixtures and 108 overlap comparisons (prime-order ordinary arcs and degree-four maximal arcs in orders 8, 16, 32, with deletions); 27 pair-disjoint packing fixtures. Local script and replay SHA-256 pairs:
- verify.py: 42402ff0133f0c84daefc73df65f069dd66beae847eb596ff03a53a4aecc0e46
- replay.txt: 5a750fcec661be2595544515308a4e7dd5be6c79b8615f5fd2daa76c8f9bd5c4
- verify_packing.py: bf3ea75722380cdacd2ac84392586f9199bd32ad0b9f2dfbf5e84832328885a5
- packing-replay.txt: 15564ccd52d71227f5c595def60182867972ea76920ece15b3852759e86b9c33

The following smaller replay is separately executed on CHAD and embedded for reproducibility. It is author-side evidence, not independent certification or container enumeration. 

```python
from itertools import combinations
from math import comb
import random
R=random.Random(66520261207)
n=0
for q in (11,19,37):
    v=q*q+q+1
    L=[set(x*q+(m*x+c)%q for x in range(q))|{q*q+m} for m in range(q) for c in range(q)]
    L += [set(c*q+y for y in range(q))|{q*q+q} for c in range(q)]
    L += [set(range(q*q,v))]
    oval={x*q+x*x%q for x in range(q)}|{q*q+q}
    for e in (1,2,3):
        a=q+2-e
        S=set(R.sample(sorted(oval),a));T=set(R.sample(sorted(oval),a))
        f=[0]*v;t=[0]*v;M=0
        for ell in L:
            z=len(ell&S)
            assert z<=2
            if z==1:
                M+=1
                for P in ell:t[P]+=1
            if z==2:
                for P in ell:f[P]+=1
        assert M==a*e
        bad=[P for P in range(v) if P not in S and 4*f[P]<a]
        assert len(bad)<=8*e*e
        d=len(T-S);u=max(0,a-2*d)
        assert all(f[P]<=d and t[P]>=u for P in T-S)
        assert d*comb(u,2)<=comb(M,2) and d*u-comb(d,2)<=M
        for P in range(v):
            if P not in S: assert 2*f[P]+t[P]==a
        n+=1
print('PASS',n,'ordinary-arc incidence and separation fixtures')
```

Observed output:

```text
PASS 9 ordinary-arc incidence and separation fixtures
```
