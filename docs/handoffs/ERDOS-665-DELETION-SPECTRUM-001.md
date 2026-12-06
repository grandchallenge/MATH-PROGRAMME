# Erdős #665: exact deletion spectra and exceptional-line rigidity

**Status:** PROVED_ON_PAPER_UNADJUDICATED (candidate mathematical deductions; no independent review, novelty assertion, Lean certification, or resolution of #665).

Date: 2026-12-06. Continuation of [arithmetic conflict amplification](ERDOS-665-ARITHMETIC-CONFLICT-001.md), merged PR #4122, protected merge 47519d259501113125aa5f4a2d7e02c4b156956d. Source docket #1936. The objective was to examine whether all admissible exceptional-line decompositions can be subjected to the near-capacity arithmetic obstruction. The answer is negative in general: the entire deletion spectrum is determined for planes admitting an ordinary arc of size at least $q-1$, and its upper band is realizable in every existing plane. This is an exact characterization conditional on an existing plane, not an exclusion of new plane orders.

## 1. Deletion-spectrum theorem

Fix an integer $s\geq1$ and a projective plane $\Pi$ of order $q\geq2(s+1)^2$. Delete $D$ points, retain every line trace of size at least two, and require a nontrivial proper pairwise balanced design (PBD) whose minimum block size is at least $k=q+1-s$. Nontrivial means at least two retained points and a nonempty block family; proper excludes the single full-ground-set block. Let $\mathcal D_s(\Pi)$ be the set of attainable deletion sizes, and write $[a,b]_{\mathbb Z}$ for all integers in an interval.

Then

$$
\mathcal D_s(\Pi)\subseteq [0,(s-1)q+s]_{\mathbb Z}
\cup [sq-\binom{s}{2},sq+1]_{\mathbb Z}.
$$

Every integer in the upper interval is attainable in every such plane. If $\Pi$ contains an ordinary arc of size at least $q-1$ (no three points collinear), the inclusion is equality. For $s=1$ equality holds without the arc hypothesis.

### Necessity

Put $v=q^2+q+1$ and $n=v-D$. For a proper nontrivial PBD each point has replication at least two. Its point-block incidence matrix has row Gram matrix equal to the all-ones matrix plus a positive diagonal matrix, hence full row rank. The number of blocks is at least $n$. Counting pairs gives $k(k-1)\leq n-1$ and therefore $D\leq2sq+s-s^2\leq2sq$.

An exceptional line contains at most one retained point, hence at least $q$ deleted points. Let $m$ count them. Each pair of deleted points belongs to just one line, so $m\binom q2\leq\binom D2$, giving $m\leq8s^2$ for $q\geq2$. The stated threshold implies $n\geq k(k-1)+1>8s^2$. Since each exceptional line contains at most one retained point, there is a retained point outside all exceptional lines. Its pencil yields $D\leq s(q+1)$. If $m\geq s+1$, the union of the deleted portions of any $s+1$ exceptional lines has size at least $(s+1)q-\binom{s+1}{2}>s(q+1)$, contradiction. Hence $m\leq s$.

If a deleted point lies outside all exceptional lines, its pencil gives $D-1\leq(s-1)(q+1)$, hence $D\leq(s-1)q+s$. Otherwise the deleted set is contained in the exceptional-line union. If $D>(s-1)q+s$, there must be exactly $s$ exceptional lines, since the union of at most $s-1$ lines has size at most $(s-1)q+1$ (the empty union is treated separately). Their deleted portions have union size at least $sq-\binom s2$ and at most $sq+1$. This proves the inclusion and the structural classification of the upper interval.

### Universal upper interval: skeleton construction

For $s$ distinct lines with union $U$, put $H=s(q+1)-|U|$. Concurrent lines have $H=s-1$, and lines with no three concurrent have $H=\binom s2$. Each line has private points because $q+1>s-1$. Retain one private point on each of any $h$ distinct lines, for $0\leq h\leq s$, deleting the rest of $U$. Then $D=s(q+1)-H-h$ and every line outside the arrangement loses at most $s$ points. The surviving design is proper and nontrivial by the size bound $D\leq sq+1$ and the chosen order threshold.

Starting from concurrent lines, replace the lines in sequence by lines distinct from the old arrangement and avoiding all intersection points of the other $s-1$ lines. Such a line exists: at most $\binom{s-1}{2}(q+1)+s$ lines are excluded, fewer than $v$ under the stated threshold. For $s\geq2$ the excess increases by the difference between the new and old numbers of distinct intersections with the other lines; this difference lies between zero and $s-2$. For $s=1$ the excess remains zero. The final arrangement has no triple concurrency: any surviving triple would have been prevented at the last replacement among its members. The successive intervals of attainable $D$ obtained by varying $h$ overlap and span exactly $[sq-\binom s2,sq+1]_{\mathbb Z}$.

### Lower interval in the presence of a large arc

For $s=1$, delete zero or one point. For $s\geq2$, choose an ordinary arc $T$ of size exactly $q-1$. Its external-line count is $N_0=v-(q-1)(q+1)+\binom{q-1}{2}=(q^2-q+6)/2$. Averaging incidences gives a point $P$ on at least $(q-1)/2$ external lines, since $N_0(q+1)/v>(q-1)/2$. Thus at least $s-2$ concurrent lines through $P$ can be chosen disjoint from $T$.

Every $D\leq q-1$ is attained by deleting a subset of $T$. For $D=q$, delete all but one point of a line. For $q+1\leq D\leq(s-1)q$, write $D=tq+1+r$ with $1\leq t\leq s-2$ and $0\leq r<q$. Delete $t$ of the concurrent external lines and any $r$ points of $T$. Other lines lose at most $t+2\leq s$ points. Finally for $(s-1)q+1\leq D\leq(s-1)q+s$, delete $s-1$ full concurrent lines and $D-((s-1)q+1)$ points on one further line through their center, excluding the center. This further line loses at most $s$ points, and every other nonexceptional line loses at most $s-1+1=s$ points. These constructions all leave proper nontrivial designs. This proves equality.

The lower-band construction develops the classical line-and-arc approach of Erdős and Larson (1982), [publisher DOI](https://doi.org/10.1016/S0304-0208(08)73259-6). Related deletion constructions are studied by Ling and Colbourn (1998), [Deleting Lines in Projective Planes](https://combinatorialpress.com/ars-articles/volume-050-ars-articles/deleting-lines-in-projective-planes/). Originality of the complete two-interval characterization is not asserted; the novelty audit remains open.

## 2. Exact degree-two spectrum for arbitrary planes

Let $a_2(\Pi)$ be the largest size of an ordinary arc in $\Pi$. For $D<q$, no exceptional line can exist, so feasibility with $s=2$ is exactly the ordinary arc condition. The sizes $q,q+1,q+2$ are always attained by the line constructions above, and the universal upper band is $[2q-1,2q+1]_{\mathbb Z}$. Consequently

$$
\mathcal D_2(\Pi)=[0,\min(a_2(\Pi),q-1)]_{\mathbb Z}
\cup[q,q+2]_{\mathbb Z}\cup[2q-1,2q+1]_{\mathbb Z}.
$$

In particular the complete lower band at $s=2$ is equivalent to existence of an ordinary arc of size $q-1$. This is an exact geometric bottleneck, not a sufficient-condition approximation. No theorem asserting such an arc in every arbitrary finite plane is assumed.

## 3. Arithmetic rigidity of exact-capacity concurrent skeletons

Fix $s\geq2$ and $D=(s-1)q+s$. Assume all exceptional lines are concurrent at $P$, with $m\geq1$, and let $b=s-m$. Write $U$ for their union and $T$ for the deleted points outside $U$. Necessity above gives $m\leq s$; in the cases considered below $m=s$ would force $D\geq sq-\binom{s}{2}$, impossible at the stated threshold. Thus $1\leq b\leq s-1$. The residual $T$ is nonempty. Each deleted point outside $U$ sees exactly $s$ deleted points on each line of its pencil: the upper bound on deleted incidences is attained.

First suppose every exceptional line is fully deleted. Then $|T|=(b-1)q+s-1$. Every noncentral line that meets $T$ has exactly $b$ residual points; every nonexceptional central line that meets $T$ has exactly $s-1$. The pencil at a point of $U$ other than $P$ partitions $T$ into sets of size $b$, so $b\mid |T|$. At a point outside $T\cup U$ on an occupied central line (such a point exists by the order threshold), the other lines partition the residual points outside that line into sets of size $b$. Thus $b\mid |T|-(s-1)$, implying $b\mid s-1$ and then $b\mid q$. The central pencil gives $(s-1)\mid |T|$, equivalently $(s-1)\mid (b-1)q$.

Next suppose the only retained point on $U$ is the common center $P$. The same proof with $|T|=(b-1)q+s$ and central occupancy $s$ gives $b\mid q$, $b\mid s$, and $s\mid (b-1)q$.

Finally suppose $m\geq2$ and the only retained point on $U$ is a private point $Y\ne P$ on one exceptional line. Take a second exceptional line. For each of its points $X\ne P$, the nonexceptional lines through $X$ that meet $T$ have residual occupancy $b$, except possibly $XY$ where it is $b+1$. Therefore $|T|\equiv 1$ or $0$ modulo $b$, according as $XY$ meets $T$ or does not. As $X$ varies over the second line minus $P$, the lines $XY$ run bijectively over the $q$ lines through $Y$ other than its exceptional line. At least one meets $T$ because $T$ is nonempty. At least one misses $T$ because otherwise $|T|=(b+1)q$, whereas $|T|=(b-1)q+s<(b+1)q$. Thus $b$ divides 1, forcing $b=1$. If $m=1$ and there is one retained point, choose that point as the center and use the preceding common-center argument.

When $m=0$, the deleted set is a maximal arc of degree $s$, so $s\mid q$: every line meets the set in zero or $s$ points, and an exterior pencil partitions the set into groups of size $s$.

For orders coprime to every integer from 2 to $s$, these restrictions force $m=s-1$ in the concurrent cases with zero or one retained point in the exceptional union; the no-exception case is impossible. For the full-line case the remaining $s-1$ points lie on one further central line. The same conclusion of collinearity holds for the common-center-retained case with $s$ residual points. Both escape constructions exist in every sufficiently large plane. The argument does not classify arbitrary nonconcurrent skeletons or concurrent skeletons with multiple distinct retained points; such a classification cannot remove these explicit escapes.

## 4. Sharpened conditional transfer to Erdős #665

Write $K(n)$ for the largest achievable minimum block size of a proper PBD on $n$ points, and $\Delta(n)=\sqrt n-K(n)$. Let $\mathcal P$ be the set of all projective-plane orders and $\mathcal P_2^-$ the subset of orders admitting a plane with an ordinary arc of size at least $q-1$. For an infinite set of integer orders, let its gap parameter be the limsup of differences between consecutive orders, possibly infinite. Denote these parameters by $H_{\rm all}$ and $H_{\rm arc}$ respectively. Both spectra are infinite because all prime powers have Desarguesian planes containing ordinary arcs of size $q+1$.

If $H_{\rm arc}=H<\infty$, then for all sufficiently large $n$ there is a proper PBD with minimum block size strictly greater than $\sqrt n-(H+1)$. In particular $\limsup\Delta(n)\leq H+1$.

Proof: choose the least $q\in\mathcal P_2^-$ with $q^2+q+1\geq n$. For its predecessor $r$, $r^2+r+1<n$ and $q-r\leq H$ for sufficiently large $n$. Put $\delta=q-\sqrt n$. Then $-1<\delta<H-1/2$ (the upper bound follows from $\sqrt n>r+1/2$). Set $s=\lceil 2\delta+2\rceil$; it is an integer from 1 to $2H+1$. For large $q$ the deletion theorem applies uniformly across these finitely many $s$. Since

$$
D=(2\delta+1)q+1-\delta^2\leq(s-1)q+s,
$$

the lower band supplies a PBD of minimum block size at least $q+1-s$. By the ceiling definition $\delta>(s-3)/2$ unless $2\delta+2$ equals $s-1$, which would contradict the ceiling choice. Thus $\Delta(n)\leq s-1-\delta<(s+1)/2\leq H+1$.

For the opposite direction use the published embedding theorem of Shrikhande and Singhi (1985), Theorem 1.1, [DOI](https://doi.org/10.1007/BF02579251), pp. 351–352 and concluding construction p. 357. Its fixed-defect assertion supplies a projective-plane embedding of a sufficiently large PBD with blocks of size at least $\sqrt n-c$, with ambient order $Q=\sqrt n+O_c(1)$. The author-uploaded HTML text was inspected; a separate page-image source audit is still needed for protected source-status promotion. The following transfer uses only this stated fixed-defect theorem, not an unproved embedding hypothesis.

Suppose infinitely many consecutive orders of $\mathcal P$ have gap $H$ for some fixed positive integer $H$, starting at $r$ and ending at $r+H$. Take $h=\lfloor\sqrt r\rfloor$ and $n=(r+1)^2-h$. If $K(n)\geq r-H+1$, the embedding theorem applies with fixed defect $c=H$. The ambient plane order $Q$ must satisfy $Q\geq r+1$ since $n>r^2+r+1$ for large $r$. Also $D=Q^2+Q+1-n=O_H(Q)$, so the number of exceptional lines is bounded by deleted-pair counting. There is a retained point on no exceptional line. Its pencil yields $Q+1\leq(n-1)/(r-H)$. As $h>H(H+2)$ eventually, the numerator $r^2+2r-h$ is strictly below $(r-H)(r+H+2)$, giving $Q\leq r+H$. Hence $Q=r+H$ by the gap assumption.

The assumed block bound allows at most $s=2H$ deletions on ordinary lines, and

$$
D=(2H-1)Q+1-(H-1)^2+h.
$$

For sufficiently large $r$ this is strictly between $(2H-1)Q+2H$ and $2HQ-\binom{2H}{2}$, the universal forbidden interval. Contradiction. Thus $K(n)\leq r-H$, and $\Delta(n)\geq\sqrt{(r+1)^2-h}-(r-H)\to H+1$. If gaps in $\mathcal P$ are unbounded, the identical argument for any fixed $H$ along intervals without orders $r+1,\ldots,r+H-1$ either forces the absent order $r+H$ or gives the same contradiction, so the limsup is infinite. Consequently

$$
H_{\rm all}+1\leq\limsup_{n\to\infty}\Delta(n)\leq H_{\rm arc}+1
$$

in the extended-real sense; the upper inequality is vacuous if $H_{\rm arc}=\infty$. If both gap parameters are finite and equal to $H$, the limsup is exactly $H+1$. This is a conditional quantitative sharpening, not an assertion that either spectrum has bounded gaps. The original problem remains open. Neither a non-prime-power plane nor a large arc in such a plane is constructed here.

## 5. Research boundary and next obligation

The near-capacity variance obstruction of the preceding handoff is valid only in its stated regime. The explicit line constructions above prove that the obstruction cannot eliminate all admissible decompositions at the same deletion sizes even when the order is coprime to every small degree. The top band is independent of any arc hypothesis; the lower band is completely attainable when a sufficiently large ordinary arc exists. Thus any negative proof of #665 via the embedding route must exclude enough ambient orders or exclude the bounded-degree residual point configurations at the relevant orders. Merely strengthening the arithmetic bound for maximal or near-maximal arcs does not suffice.

The next substantive question is whether every near-square bounded-defect design forces a sufficiently rich bounded-degree residual point set with additional structure beyond the previous generalized-arc reduction. Arithmetic constraints on that additional structure, or a new obstruction to the ambient plane-order spectrum, are needed. This handoff does not claim either.

## 6. Reproducible exact verification

Author-side CHAD replay (not independently authenticated) constructed every predicted deletion size in 10 parameter systems in prime-order Desarguesian planes; 513 distinct triples $(q,s,D)$ were checked by exact integer line occupancies. Both exact-capacity concurrent escape constructions were tested where applicable. A further 180 exact parameter checks corroborated the gap-transfer upper bound and the sampled forbidden-interval arithmetic. These are construction witnesses and arithmetic tests, not enumeration of all point sets or evidence of nonexistence at any composite order.

Source SHA-256: b902938dcae595f8b3cdf7b3ba00e3a18ad54e62aa987c2e28b849edf55a9dc8.

Observed output SHA-256: 977151700b812ef2d253539c6481f0e807d0a7281074bb646c1360fc40dedd17.

```python
"""Exact construction witnesses, not enumeration of hypothetical planes."""
from itertools import combinations
from math import comb,isqrt
import numpy as np

def plane(q):
    L=[[x*q+(m*x+c)%q for x in range(q)]+[q*q+m] for m in range(q) for c in range(q)]
    L += [[c*q+y for y in range(q)]+[q*q+q] for c in range(q)]
    L += [list(range(q*q,q*q+q+1))]
    return np.array(L,dtype=np.int64)

def feasible(L,D,q,s):
    mark=np.zeros(len(L),dtype=bool);mark[list(D)]=True
    kept=q+1-mark[L].sum(1);blocks=kept[kept>=2]
    return bool(len(blocks)>0 and np.all(blocks>=q+1-s) and np.all(blocks<len(L)-len(D)))

def construct(q,s):
    L=plane(q);S=[set(x) for x in L];v=len(L)
    arc={x*q+x*x%q for x in range(q-1)}
    assert max(len(line&arc) for line in S)==2
    ext=[i for i,line in enumerate(S) if not line&arc]
    counts=np.bincount(L[ext].ravel(),minlength=v);P=int(np.argmax(counts))
    pencil=[i for i in ext if P in S[i]]
    full=list(np.flatnonzero(np.any(L==P,axis=1)))
    assert len(pencil)>=max(1,s-2)
    seen=set()
    def add(D):
        D=set(D);assert feasible(L,D,q,s),(q,s,len(D));seen.add(len(D))
    if s==1:
        add(set());add({0})
    else:
        for d in range(q):add(sorted(arc)[:d])
        add(sorted(S[full[0]])[:q])
        for t in range(1,s-1):
            U=set().union(*(S[i] for i in pencil[:t]))
            assert len(U)==t*q+1 and not U&arc
            for r in range(q):add(U|set(sorted(arc)[:r]))
        U=set().union(*(S[i] for i in full[:s-1]))
        extra=sorted(S[full[s-1]]-U)
        for r in range(s):add(U|set(extra[:r]))
        # Both saturated concurrent escapes: center deleted, or retained.
        D=U|set(extra[:s-1]);assert len(D)==(s-1)*q+s
        assert feasible(L,D,q,s)
        D=(U-{P})|set(extra[:s]);assert len(D)==(s-1)*q+s
        assert feasible(L,D,q,s)
    selected=full[:s];last=s-1
    for step in range(s+1):
        U=set().union(*(S[i] for i in selected));H=s*(q+1)-len(U)
        assert last<=H<=comb(s,2) and H-last<=max(0,s-2)
        last=H
        private=[min(S[i]-set().union(*(S[j] for j in selected if j!=i))) for i in selected]
        for h in range(s+1):add(U-set(private[:h]))
        if step==s:break
        others=[j for k,j in enumerate(selected) if k!=step]
        centers=set().union(*(S[a]&S[b] for a,b in combinations(others,2)))
        selected[step]=next(j for j,line in enumerate(S) if j not in selected and not line&centers)
    assert last==comb(s,2)
    expected=set(range((s-1)*q+s+1))|set(range(s*q-comb(s,2),s*q+2))
    assert seen==expected
    return len(seen)

def gap_checks():
    tests=0
    for r in (100,1000,10000):
        for H in range(1,11):
            q=r+H
            for n in (r*r+r+2,(r+1)**2-1,(r+1)**2,(r+1)**2+1,q*q,q*q+q+1):
                if not r*r+r+1<n<=q*q+q+1:continue
                s=2*q+2-isqrt(4*n);D=q*q+q+1-n;k=q+1-s
                assert s>=1 and D<=(s-1)*q+s and k+H+1>0 and n<(k+H+1)**2
                tests+=1
            h=isqrt(r);n=(r+1)**2-h;s=2*H;D=q*q+q+1-n
            if h>H*H+2*H:assert (s-1)*q+s<D<s*q-comb(s,2)
    return tests

if __name__=='__main__':
    cases=total=0
    for q in (11,19,37,53):
        for s in range(1,5):
            if q<2*(s+1)**2:continue
            count=construct(q,s);total+=count;cases+=1
            print(f'PG(2,{q}), s={s}: {count} distinct deletion sizes constructed')
    print(f'PASS {cases} construction systems, {total} distinct (q,s,D) witnesses')
    print(f'PASS {gap_checks()} exact conditional gap-transfer parameter checks')
```

Observed output:

```text
PG(2,11), s=1: 4 distinct deletion sizes constructed
PG(2,19), s=1: 4 distinct deletion sizes constructed
PG(2,19), s=2: 25 distinct deletion sizes constructed
PG(2,37), s=1: 4 distinct deletion sizes constructed
PG(2,37), s=2: 43 distinct deletion sizes constructed
PG(2,37), s=3: 83 distinct deletion sizes constructed
PG(2,53), s=1: 4 distinct deletion sizes constructed
PG(2,53), s=2: 59 distinct deletion sizes constructed
PG(2,53), s=3: 115 distinct deletion sizes constructed
PG(2,53), s=4: 172 distinct deletion sizes constructed
PASS 10 construction systems, 513 distinct (q,s,D) witnesses
PASS 180 exact conditional gap-transfer parameter checks
```
