# Erdős #665: local arc clusters and a parity-cover obstruction

**Status:** PROVED_ON_PAPER_UNADJUDICATED (candidate deductions, not independent specialist review, novelty certification, Lean certification, or resolution of #665).

Continuation of [the sparse-flexibility handoff](ERDOS-665-SPARSE-FLEXIBILITY-001.md), merged PR #4182, merge commit 9b4f25b80a4ea35f143116ff3ffac2e8a2ad012f, protected blob 55d25032213a8d9ef871f7909b02bc76b9d91591. Source docket #1936. Date 2026-12-07.

## 1. Exact separation

Let $S,T$ be arcs of common size $a=(b-1)q+b-e$, with at most $b$ points on any line of an arbitrary projective plane. Let $d=|S\setminus T|=|T\setminus S|$. Color their common points grey, their respective differences red and blue. At each grey point, match red to blue points along each line of its pencil. The total unmatched red count is at most $e$: on each line the positive red-minus-blue count is at most the occupancy deficiency of $T$, and these deficiencies sum to $e$ at a point of $T$. Each grey point therefore supplies at least $d-e$ matches. Each red-blue pair lies on a unique line, containing at most $b-1$ grey points. Hence

$$
(a-d)(d-e)\leq(b-1)d^2,\qquad bd^2-(a+e)d+ae\geq0.
$$

For fixed $b,e$ and large $q$, the small root tends to $e$ from above (equals zero for $e=0$), and the large root equals $a/b-O_{b,e}(1)$. Thus the distance is at most $e$ or at least $a/b-O_{b,e}(1)$; the close relation is an equivalence relation by the triangle inequality. This improves the previous square-root error.

## 2. Parity-cover obstruction in even order

For an ordinary arc $S$ of size $q$ in a plane of even order $q$, let $f(P)$ and $t(P)$ count secants and tangents through an exterior point. Each selected point has two tangents. The $2q$ tangents meet each point evenly, since exterior pencils satisfy $2f(P)+t(P)=q$. Take the symmetric difference of this tangent family and the pencil through an exterior point $P$. In the dual plane the resulting point set $B$ meets every line oddly and has size $q+1+4f(P)$. Its intersection with the line dual to $P$ has size $2f(P)+1$.

Write $k=4f(P)$. If $B$ contains no full line, every line meets it in at most $k+1$ points: choose a point outside $B$ on that line, and its other $q$ lines must each meet $B$ outside the chosen line. Let $u_\ell$ be the dual line occupancies. Then

$$
\sum_\ell(u_\ell-1)=(k+1)q+k,\qquad
\sum_\ell u_\ell(u_\ell-1)=(q+k+1)(q+k).
$$

The inequality $u_\ell(u_\ell-1)\leq(k+1)(u_\ell-1)$ gives $q\leq k^2$ (the classical Bruen blocking-set bound). It is strict when $f(P)>0$, since the line dual to $P$ has occupancy $2f(P)+1$ strictly between 1 and $k+1$. If $B$ contains a full line, its removal leaves a set of size $k$ meeting every line evenly, because the removed line has odd intersection with every line, including itself. A nonempty even set has size at least $q+2$: each of the $q+1$ lines through one of its points contains another distinct point. For positive $f(P)$ this implies $q<16f(P)^2$ as well. Consequently

$$
f(P)=0\quad\text{or}\quad q<16f(P)^2.
$$

Every point outside a complete ordinary arc of size $q$ encounters more than $\sqrt q/4$ secants. For $q>64$ the separation inequality therefore forces linear replacement distance from every other arc of size $q$. This is an arithmetic obstruction to local insertion, not an exclusion of ambient plane orders.

## 3. Exact local families of ordinary arcs

For an ordinary arc $S$ of size $q$, put $X=\{P\notin S:f(P)\leq2\}$. Every arc differing from $S$ by at most two replacements lies in $U=S\cup X$, since each full secant through a new point requires removal of a different selected point. Each point in $X$ has at least $q-4$ tangents. Three pencils would use at least $3(q-4)-3$ distinct tangents, exceeding $2q$ for $q>15$. Thus $|X|\leq2$.

For odd $q$, suppose $P,Q$ are two points in $X$. Excluding their common line, the two tangent pencils produce at least $(q-5)^2$ distinct intersections. At most $q$ of these lie in $S$; every exterior intersection needs an additional tangent because its tangent count is odd. At most nine tangents lie outside the two pencils, so $(q-5)^2\leq q+9(q+1)$. This is impossible for $q\geq21$. Hence $|X|\leq1$. If $X$ is empty or its single point has two secants, only $S$ is admissible in $U$. If its point has one secant, $U$ contains exactly one collinear triple and deleting one of its three members gives exactly three admissible sets. If it has zero secants, $U$ is an oval and all its subsets of size $q$ are admissible. In the first two cases all these arcs are complete: any extension of a close arc must lie inside $U$ by the same secant-removal argument, and no larger arc exists there.

For even $q>64$, all points in $X$ have zero secants by Section 2. If $X$ is empty, the cluster consists of a single complete arc. Otherwise choose $P\in X$. Its symmetric-difference cover has size $q+1$, and by the blocking bound it must be a pencil through a point $Q$. The tangent family is the symmetric difference of the pencils at $P,Q$; since it is nonempty the centers differ. The point $Q$ has $q$ tangents and so is exterior for $q>2$, with zero secants. Their joining line is not a tangent and cannot be a secant, so adding both gives a hyperoval. Thus $X=\{P,Q\}$ and every subset of size $q$ of this hyperoval is in the cluster. For the thresholds above, the exact quadratic forbids distances 3 and 4, hence the close relation is transitive. This proves the odd and even classifications with counts respectively $1,3,q+1$ and $1,\binom{q+2}{2}$, and all other distances are at least $q/2-O(1)$.

## 4. General bounded-degree finite conflict core

For $a=(b-1)q+b-e$, define $X$ by exterior full-secant count at most $e$. The previous deficiency identity bounds the number of short lines by $ae/(b-1)$. Every point of $X$ has at least $(a-be)/(b-1)$ short lines. If $e+1$ points belong to $X$, their short pencils together have at least $(e+1)(a-be)/(b-1)-\binom{e+1}{2}$ distinct lines. Therefore $a\leq be(e+1)+(b-1)\binom{e+1}{2}$. For fixed $b,e$ and large $q$ this is impossible, and $|X|\leq e$ (also immediate when $e=0$).

All arcs in the close cluster of $S$ are precisely the admissible subsets of size $a$ of $U=S\cup X$. The forbidden collinear tuples of size $b+1$ in $U$ must contain a point of $X$. Tuples containing exactly one such point number at most $e|X|$; tuples with at least two lie on at most $\binom{|X|}{2}$ lines, each with at most $b+|X|$ members of $U$. Hence their union of vertices $K$ has size bounded in terms of $b,e$ only, explicitly by

$$
(b+1)\left(e|X|+\binom{|X|}{2}\binom{b+|X|}{b+1}\right).
$$

Outside $K$ the points are freely selectable. If $n=|U\setminus K|$ and $J$ ranges over independent subsets of the forbidden-tuple hypergraph on $K$, the exact cluster count is

$$
\sum_J\binom n{n-a+|J|},
$$

with out-of-range binomial coefficients interpreted as zero. The maximum feasible omission from the free bulk is $g=n+\alpha(K)-a$, where $\alpha(K)$ is the largest independent subset of the core, and $0\leq g\leq e$ by the capacity bound. Equivalently the count is a nonnegative integer combination of $\binom nr$ for $0\leq r\leq g$. A cluster has an extending member if and only if $g>0$; any extension must remain within $U$. If $g=0$, every member is complete and every bulk point is retained, so the cluster size is bounded solely by $b,e$. This is an exact finite local feasibility problem. It does not imply that there exists any cluster.

## 5. Evidence and scope

The local replay tested 28 finite-core enumeration fixtures and 84 actual pencil-matching comparisons in prime and characteristic-two planes, plus six complete ordinary arcs of size 9 in an explicit order-nine nearfield plane (both Gram identities verified), with 15 additional matching comparisons. Each of the latter cores had six candidate insertion points, 15 core vertices, no possible extension and exactly three admissible sets inside the candidate union. Order 9 is below the asymptotic classification threshold: these fixtures check the exact finite-core counting identity, not the large-order classification. Sixteen even-order parity-cover fixtures at orders 8,16,32,64 verified the identities and inequalities. An explicit derived plane of order 16 passed both Gram checks, but the attempted inherited parabola construction produced no arc of size 16; no complete even-order arc was obtained computationally. The even theorem rests on the general proof. An initial import name collision was corrected and all final scripts replayed. No exhaustive search of any plane is claimed.

Local artifacts and observed output SHA-256:
- plane_fixtures.py: 42402ff0133f0c84daefc73df65f069dd66beae847eb596ff03a53a4aecc0e46
- verify_clusters.py: 2c08754c75593fc0eaade3ebd307b5fc0c2e9d659059dca9873b2921875743f5
- verify_even.py: 3dedefb4c66e61592dee57372ed24d5fde06787bd976dfe7f0287d6538bb1c92
- verify_nonclassical.py: 73e2cb4fd3fbf53e4c5224912883f2bd980f7bead37fb0d4fcfa53342ea901e4
- even-replay.txt: ddcbc7ffdab21451c7f2426ec7d466947f06fe400bc75ab6516f43cf683f6ca2
- nonclassical-replay.txt: 132aacb5d5af196b18c6b4b5b38047928a82dd1098dc1a219bcc2c73c5c549ee
- replay.txt: 8d29e2cf79e670c18ae024679847a182846f048df2f682457a7097ef17e403f9

Related literature: complete arcs of size $q$ exist in non-Desarguesian planes, e.g. Menichetti's Hall-plane constructions and Barlotti's Hughes-plane examples; see Inherited conics in Hall planes and Extending Arcs: An Elementary Proof (Alderson et al.). Bruen's blocking-set bound and the classical Qvist oval extension theorem are established mathematics. No novelty assertion is made for the parity-cover argument or cluster classification before specialist source review. The compressed local objects have been classified, but complete isolated arcs remain a genuine escape. No uniform arithmetic obstruction to the existence of large sparse sets, and no new non-prime-power plane exclusion, has been established.

## 6. Additional CHAD author-side replay

```python
from itertools import combinations
from math import comb
import random
rng=random.Random(66520261207)
def plane(q):
    def mul(a,b):
        x,y=a%3,a//3;u,v=b%3,b//3
        return (x*u-y*v)%3+3*((x*v+y*u)%3)
    def add(a,b):return (a%3+b%3)%3+3*((a//3+b//3)%3)
    if q==9:
        sq={mul(x,x) for x in range(1,9)}
        M=[[mul(m,x if m==0 or m in sq else mul(mul(x,x),x)) for x in range(9)] for m in range(9)]
        L=[{x*q+add(M[m][x],c) for x in range(q)}|{q*q+m} for m in range(q) for c in range(q)]
    else:
        L=[{x*q+(m*x+c)%q for x in range(q)}|{q*q+m} for m in range(q) for c in range(q)]
    L += [{c*q+y for y in range(q)}|{q*q+q} for c in range(q)]
    L += [set(range(q*q,q*q+q+1))]
    return L
L=plane(9);v=len(L);pencils=[[ell for ell in L if p in ell] for p in range(v)]
assert all(len(x)==10 for x in pencils)
assert all(len(a&b)==1 for a,b in combinations(L,2))
S={1,11,20,33,43,51,55,70,90}
assert max(len(ell&S) for ell in L)==2
f={p:sum(len(ell&S)==2 for ell in pencils[p]) for p in range(v) if p not in S}
assert min(f.values())>0
X={p for p,n in f.items() if n<=2};U=S|X
assert len(X)==6
valid=[]
for D in combinations(sorted(U),len(X)):
    T=U-set(D)
    if max(len(ell&T) for ell in L)<=2:valid.append(T)
assert len(valid)==3
for A,B in combinations(valid,2):
    d=len(A-B);assert (9-d)*(d-2)<=d*d
print('PASS complete order-nine arc; candidate union',len(U),'admissible size-nine subsets',len(valid))
for q in (23,53):
    L=plane(q);O={x*q+x*x%q for x in range(q)}|{q*q+q}
    S=O-{rng.choice(sorted(O))}
    X={p for p in range(len(L)) if p not in S and sum(p in ell and len(ell&S)==2 for ell in L)<=2}
    assert len(X)==1 and S|X==O
print('PASS two odd-order oval cluster controls')
```

Observed output:

```text
PASS complete order-nine arc; candidate union 15 admissible size-nine subsets 3
PASS two odd-order oval cluster controls
```
