# Erdős #665: arithmetic conflict amplification near incidence capacity

**Status:** PROVED_ON_PAPER_UNADJUDICATED (candidate mathematical deductions; not independently reviewed, novelty audited or Lean certified; #665 remains open).

Research date: 2026-12-06. Continuation of [conflict amplification](ERDOS-665-CONFLICT-AMPLIFICATION-001.md) (merged PR #4091, merge 22ba51ea0cb9b8e383d56d3e3be3b35bfa30c9d0, protected artifact blob 085f3def7e09fd0dc47d8f38817ba30eaabfeb15) and [the saturated lattice barrier](ERDOS-665-SATURATED-CLIQUE-LATTICE-BARRIER-001.md). Source docket #1936. The objective is to find an arithmetic mechanism forcing actual nonnegative integer incompatibility. This result establishes quadratic conflict amplification for near-capacity partial geometries and an explicit infinite family of such nonextendible partial geometries at composite, Bruck–Ryser-admissible orders. It does not exclude projective planes of those orders or arbitrary arcs of size $q$.

## 1. Setting: selected point count near capacity

Fix integers $q\geq d\geq3$, $1\leq e<d$, $v=q^2+q+1$, and $a=(d-1)q+d-e$. Let the Boolean partial incidence matrix $B$ have $v$ rows and $a$ columns with $B^\top B=qI_a+J_a$ and row occupancies $s_\ell\leq d$. Let $A=[B\mid C]$ be any Boolean square candidate with all columns of weight $q+1$ and $B^\top C=J_{a,v-a}$. This is a saturated completion candidate; repetitions of external columns are allowed. Row balance is not assumed. Use the earlier definitions $h=A\mathbf1-(q+1)\mathbf1$, $R=AA^\top-(qI+J)$, $\Phi=\sum_{i<j}R_{ij}^2$.

For every row put $w_\ell=d-s_\ell$ if $s_\ell>0$, and zero otherwise. Counting along the lines containing any selected point gives $B^\top w=e\mathbf1$. In particular $0\leq w_\ell\leq e$. Put $W=\sum_\ell w_\ell$ and $S_2=\sum_\ell w_\ell^2$. The identity $\sum_\ell s_\ell w_\ell=ae$ gives

$$
S_2=dW-ae,\qquad \frac{ae}{d-1}\leq W\leq\frac{ae}{d-e}.
$$

The bounds follow because any positive weight occurs on a line with occupancy between $d-e$ and $d-1$.

Let $z=A^\top w$. At selected points $z=e$. At every external point $z_P\equiv-a\equiv q+e\pmod d$, because $w_\ell\equiv-s_\ell\pmod d$ and saturation means each selected point shares exactly one line with that external point. Set $r=(q+e)\bmod d$ in the range $0,\ldots,d-1$. Nonnegative integer realization implies both $z_P\geq r$ and

$$
(z_P-r)(z_P-r-d)\geq0
$$

at every external point.

## 2. Finite arithmetic energy certificate

The earlier conservation identities, which do not depend on the number of selected columns, give $\sum_{j\ne i}R_{ij}=qh_i$, $\sum_i h_i=0$ and $\mathrm{diag}R=h$. Thus $q\|h\|_1\leq2\Phi$. Since $0\leq w_i\leq e$, the equal positive and negative masses of $h$ give $|w^\top h|\leq e\Phi/q$.

Define

$$
G(W)=r(v-a)-(q+1)W+ae
$$

and

$$
F(W)=W^2-(2rq+2r+d)W-ae(q+e-2r-d)+r(r+d)(v-a).
$$

Direct summation of the exterior occupancies and squared occupancies gives

$$
\sum_{P\notin S}z_P=(q+1)W-ae+w^\top h,
$$

$$
\sum_{P\notin S}z_P^2=q(dW-ae)+W^2-ae^2+w^\top Rw.
$$

Consequently $w^\top h\geq G(W)$ and

$$
0\leq F(W)+w^\top Rw-(2r+d)w^\top h.
$$

Rewrite the correction using the row conservation identities:

$$
w^\top Rw-(2r+d)w^\top h
=\sum_{i<j}R_{ij}\left(2w_iw_j+\frac{w_i^2-(2r+d)w_i+w_j^2-(2r+d)w_j}{q}\right).
$$

Because $e<d$, each of the two quadratic-minus-linear terms is nonpositive, with absolute value at most $(2r+d)e$. The coefficient in parentheses lies between $-2(2r+d)e/q$ and $2e^2$. Set $L=\max(2e^2,2(2r+d)e/q)>0$. Using integer $|R_{ij}|\leq R_{ij}^2$ yields the certificate

$$
\Phi\geq\max\left(0,\frac{qG(W)}e,-\frac{F(W)}L\right).
$$

This is a quantitative arithmetic obstruction, not merely a conditional repair threshold. It applies to every saturated Boolean candidate with these parameters. It is possible to eliminate $W$ using the interval above: $G$ decreases and the convex quadratic $F$ attains its maximum on the interval at an endpoint. The proof fundamentally uses exterior nonnegative integer occupancy; a signed or fractional solution need not satisfy these inequalities.

## 3. Uniform asymptotic consequence

Fix $d\geq3$ and $e\geq1$ with $d>e^2$. For all sufficiently large $q$ with $d\nmid q$, there is a constant $c_{d,e}>0$ independent of $q$ and $B$ such that every saturated candidate has $\Phi\geq c_{d,e}q^2$. If $r>e$, the bound is cubic in $q$; in that residue class balanced saturation is impossible even before considering pair errors.

Proof: as $q$ grows, the permitted limits of $W/q$ lie in $[e,\alpha]$, where $\alpha=e(d-1)/(d-e)<e+1$. If $r>e$, then $G(W)/q^2$ is uniformly bounded below by a positive constant, since its limit at the largest allowed weight is $r-\alpha>0$.

Otherwise $d\nmid q$ implies $r<e$. For $u=W/q$ the leading coefficient of $F(W)/q^2$ is $(u-r)^2+rd-(d-1)e$. Its maximum on the limiting interval occurs at $u=\alpha$. For $e=1$, $r=0$, the maximum is $2-d<0$. For $e=2$, $d\geq5$ and $\alpha\leq8/3$; the maxima for $r=0,1$ are at most $-8/9,-2/9$ respectively. For $e\geq3$, write $t=e-r$ in $[1,e]$. The maximum is strictly less than $(t+1)^2-dt+e$. This convex quadratic in $t$ is negative at both endpoints since $d\geq e^2+1$: at $t=1$ it is at most $3+e-e^2$, and at $t=e$ at most $-e^3+e^2+2e+1$. Thus $F(W)/q^2$ is uniformly negative for large $q$. The finitely many residues, fixed $d,e$ and bounded $L$ give the claimed uniform constant.

In a genuine plane $\Phi=0$. Hence a near-capacity arc of size $(d-1)q+d-e$ in this range requires $d\mid q$ for sufficiently large $q$. This is a statement about arcs, not plane nonexistence.

## 4. Explicit degree-five certificate

For $d=5,e=2$, $a=4q+3$ and $W\leq U=(8q+6)/3$. If $q\geq40$ and $5\nmid q$, the residue $r$ is one of $0,1,3,4$. For $r=0,1$, $F$ increases on the allowed weight interval. Substitution gives, respectively,

$$
F(U)=-2(q-18)(4q+3)/9,\qquad F(U)=-2(q^2-18q-36)/9.
$$

Both are at most $-q^2/9$; $L=8$. For $r=3,4$ the values of $G(U)$ are $(q^2-17q-6)/3$ and $2(2q^2-13q-6)/3$, respectively, both at least $q^2/6$. Therefore

$$
\Phi\geq q^2/72\quad(r=0,1),\qquad
\Phi\geq q^3/12\quad(r=3,4).
$$

Every balanced candidate is impossible for $r=3,4$, as it would require $w^\top h=0\geq G(W)>0$. The bounds above include unbalanced candidates and require no enumeration of their cliques.

## 5. An explicit infinite family of nonextendible partial geometries

Choose a prime power $s\geq3$, even projective dimension $m\geq4$, and set $d=s+1$, $q=s+s^2+\cdots+s^{m-1}$. The point-line design of $\mathrm{PG}(m,s)$ has $(d-1)q+d$ points, line size $d$, replication $q+1$ and each pair of points on exactly one line. Its number of lines is $((d-1)q+d)(q+1)/d\leq q^2+q+1$ since $q\geq d-1$.

Delete any $e$ points, where $1\leq e\leq d-2$, and append zero rows until there are $v$ rows. No original line is entirely deleted. The resulting $B$ satisfies every stated partial-incidence axiom, has $a=(d-1)q+d-e$ selected points and $W=e(q+1)$. A pencil of lines through any one deleted point partitions the remaining point set, giving a saturated Boolean external column of weight $q+1$; repeating this column constructs a candidate. Thus the obstruction is nonvacuous.

Since $m$ is even, $q\equiv-1\pmod d$, so $r=e-1$. In the finite formula above, direct substitution gives

$$
F(W)=-(q+1)(q+1-d)(d-e-1).
$$

For fixed $s,e$ and sufficiently large even $m$, $L=2e^2$. Every saturated completion therefore has

$$
\Phi\geq \frac{(q+1)(q+1-d)(d-e-1)}{2e^2}>0.
$$

No such partial incidence structure extends to a projective plane of order $q$. This explicit family does not need the auxiliary restriction $d>e^2$. The orders are composite and not prime powers, as $q=s(1+s+\cdots+s^{m-2})$ and the two factors are coprime and greater than one. Choosing $s=4$ gives orders $84,1364,\ldots$, all divisible by four and hence not excluded by Bruck–Ryser. With $e=2$ and $d=5$, the energy lower bound is $(q+1)(q-4)/4$; at order 84 it is 1700. These are exclusions of specific partial geometries, never exclusions of the ambient plane orders.

## 6. Boundary for Erdős #665: exceptional lines are a real escape

In the original reduction to a selected set of $q$ points of fixed bounded degree, the capacity shortfall is not generally small. For degree $d$ it is $(d-2)q+d$, which is outside the theorem's hypotheses. The result applies directly only to near-capacity deleted sets when every original line survives and has at most $d$ deletions. For such a deletion the surviving point count is $q^2-(d-2)q+1-d+e$.

The same point count can nevertheless be realized by an entirely different deletion in any existing plane of sufficiently large order: delete $d-1$ concurrent full lines, containing $(d-1)q+1$ points, then delete $d-1-e$ further points on one additional line through the common point (when $e\leq d-1$). Every surviving line other than this additional line meets the full deleted union in at most $d-1$ points and the added points in at most one; the additional line itself loses $d-e$ points. All remaining blocks have size at least $q+1-d$. Thus the arithmetic obstruction cannot by itself exclude designs of the same size with exceptional lines. This counterconstruction is valid at every plane order in range, regardless of the divisibility of $q$ by $d$.

Nor can we simply impose a size inequality forbidding $d-1$ exceptional lines in the near-capacity regime: their deleted union has at least $(d-1)q-\binom{d-1}{2}$ points. The bound on the deleted-set size rules them out via this inequality only when $e>d+\binom{d-1}{2}$, far beyond the small-shortfall theorem. The remaining obligation is an arithmetic obstruction uniform across all eligible trace systems or a mechanism coupling exceptional-line structure to a stronger obstruction. No extension assumption from an arbitrary arc of size $q$ to near capacity is justified.

## 7. Source and claim boundaries

Barlotti's classical maximal-arc capacity and divisibility theorem and Wilson's 1974 and 1982 near-maximal arc studies are relevant precedents: Wilson, [A note on (k,n)-arcs](https://doi.org/10.1017/S0305004100048738), [Incompleteness of near-maximal arcs](https://doi.org/10.1017/S0305004100059053). The online extracts were inspected; their displayed bound images were unavailable, so exact comparison with the classical near-maximal bounds and originality of the divisibility statement remain outstanding. The new candidate quantitative transfer to nonnegative integer conflict energy is proved here from first principles. The source embedding theorem for #665 remains subject to the previous source-semantic audit; no new consequence requiring that theorem is asserted. The research manuscript remains unadjudicated. Documentary admission does not certify mathematical correctness.

## 8. Exact replay

The following Python script and observed output were executed locally (author-side evidence). The 40 matrix fixtures consist of 10 genuine plane cases and 30 repeated-column perturbations; the 3968 finite parameter checks and 1583 rational endpoint checks are arithmetic tests, not plane enumeration. The PG(4,4) fixture explicitly constructs all 341 points and 5797 lines, verifies the prescribed replication and pair constraints after two points are deleted, verifies a saturated pencil, and computes energy by exact counting for the repeated-pencil candidate. The uniform bound is proved analytically; sampling is not the proof.

Script SHA-256: 38dba71f9177ed5e1ecb45266128b26261a08803279b5f0577b15537fc67e745.

Replay SHA-256: f23045be2203c7b3dfcd6993f0b37cfe90a080d6bc0f1e5f7ef4d9226b35f56c.

```python
"""Exact arithmetic replay; no claim of projective-plane nonexistence.
Uses NumPy for bounded matrix fixtures, exact integer/Fraction arithmetic otherwise.
"""
from fractions import Fraction
from itertools import product, combinations
from collections import Counter
import numpy as np


def quantities(q,d,e,W):
    a=(d-1)*q+d-e; v=q*q+q+1; r=(q+e)%d
    G=r*(v-a)-(q+1)*W+a*e
    F=W*W-(2*r*q+2*r+d)*W-a*e*(q+e-2*r-d)+r*(r+d)*(v-a)
    return G,F


def pg_prime(q):
    v=q*q+q+1; A=np.zeros((v,v),dtype=np.int64)
    for m in range(q):
        for c in range(q):
            A[m*q+c,[x*q+(m*x+c)%q for x in range(q)]+[q*q+m]]=1
    for c in range(q): A[q*q+c,[c*q+y for y in range(q)]+[q*q+q]]=1
    A[-1,q*q:]=1
    return A


def check_matrix(A,q,a,d,e):
    v=len(A); B=A[:,:a]; C=A[:,a:]; s=B.sum(1); w=np.where(s>0,d-s,0)
    assert A.shape==(q*q+q+1,q*q+q+1) and np.all(A.sum(0)==q+1)
    assert np.array_equal(B.T@B,q*np.eye(a,dtype=np.int64)+np.ones((a,a),dtype=np.int64))
    assert np.all(B.T@C==1) and np.all(w>=0) and np.all(w<=e)
    W=int(w.sum()); S2=int(w@w); assert S2==d*W-a*e
    z=A.T@w; r=(q+e)%d; h=A.sum(1)-(q+1)
    R=A@A.T-q*np.eye(v,dtype=np.int64)-np.ones((v,v),dtype=np.int64)
    Phi=int(np.sum(np.triu(R,1)**2)); assert np.all(z[:a]==e) and np.all(z[a:]%d==r)
    G,F=quantities(q,d,e,W); gap=int(w@h)
    correction=int(w@R@w-(2*r+d)*gap)
    assert int(z[a:].sum())==(q+1)*W-a*e+gap
    assert gap>=G and abs(gap)*q<=e*Phi
    assert int(np.sum((z[a:]-r)*(z[a:]-r-d)))==F+correction>=0
    assert abs(correction)*q<=max(2*e*e*q,2*(2*r+d)*e)*Phi
    return Phi


def mul(a,b):
    z=0
    while b:
        if b&1:z^=a
        b>>=1;a<<=1
        if a&4:a^=7
    return z


def norm(x):
    k=next(y for y in x if y); inv=next(i for i in range(1,4) if mul(i,k)==1)
    return tuple(mul(inv,y) for y in x)


def pg4_partial():
    # PG(4,4), points are 1D subspaces of GF(4)^5.
    pts=sorted({norm(x) for x in product(range(4),repeat=5) if any(x)})
    idx={p:i for i,p in enumerate(pts)}; lines=set()
    for i,j in combinations(range(len(pts)),2):
        x,y=pts[i],pts[j]
        L=tuple(sorted({i,j}|{idx[norm(tuple(a^mul(t,b) for a,b in zip(x,y)))] for t in (1,2,3)}))
        assert len(L)==5; lines.add(L)
    q=84;d=5;e=2;a=339;v=q*q+q+1; k=q+1
    assert len(pts)==341 and len(lines)==5797 and len(lines)<=v
    traces=[tuple(x for x in L if x>=2) for L in sorted(lines)]
    reps=Counter(x for T in traces for x in T);pairs=Counter(pair for T in traces for pair in combinations(T,2))
    assert len(reps)==a and set(reps.values())=={k} and len(pairs)==a*(a-1)//2 and set(pairs.values())=={1}
    dist=Counter(map(len,traces));assert dist=={3:1,4:168,5:5628}
    W=sum(5-len(T) for T in traces);assert W==2*(q+1)
    G,F=quantities(q,d,e,W);assert F==-2*(q-4)*(q+1)
    # The pencil through a deleted point partitions the remaining points.
    pencil=[T for L,T in zip(sorted(lines),traces) if 0 in L]
    assert len(pencil)==k and Counter(x for T in pencil for x in T)==Counter(range(2,len(pts)))
    # Repeat this saturated column N times. Count row-pair energy exactly.
    N=v-a;c=k*(k-1)//2;phi=c*N*(N-1)
    assert phi>=(-F)//8
    print(f'PG(4,4) partial trace: q={q}, selected={a}, lines={len(lines)}, distribution={dict(sorted(dist.items()))}, empty={v-len(lines)}')
    print(f'  W={W}, F={F}, guaranteed energy >= {-F//8}; repeated-pencil energy={phi}')


def main():
    rng=np.random.default_rng(66520261206); fixtures=0
    for q in (3,5,7,11,13):
        A=pg_prime(q)
        assert np.array_equal(A.T@A,q*np.eye(len(A),dtype=np.int64)+np.ones(A.shape,dtype=np.int64))
        for e in (1,2):
            d=q;a=q*q-e
            removed=set(rng.choice(q*q,e,replace=False));sel=[i for i in range(q*q) if i not in removed]
            rest=[i for i in range(len(A)) if i not in set(sel)];P=A[:,sel+rest]
            assert check_matrix(P,q,a,d,e)==0;fixtures+=1
            for _ in range(3):
                C=P.copy();i,j=map(int,rng.choice(np.arange(a,len(P)),2,replace=False));C[:,i]=C[:,j]
                assert check_matrix(C,q,a,d,e)>0;fixtures+=1
    print(f'PASS {fixtures} genuine-plane and perturbed Boolean matrix fixtures')
    cases=0
    for q in range(40,5001):
        if q%5==0:continue
        W=Fraction(8*q+6,3);r=(q+2)%5;G,F=quantities(q,5,2,W)
        if r<=1: assert F<=-Fraction(q*q,9)
        else: assert G>=Fraction(q*q,6)
        cases+=1
    print(f'PASS {cases} exact finite degree-five parameter checks (not geometry enumeration)')
    asym=0
    for d in range(3,81):
        for e in range(1,d):
            if d<=e*e:continue
            alpha=Fraction(e*(d-1),d-e)
            assert alpha<e+1
            for r in range(e):
                assert (alpha-r)**2+r*d-(d-1)*e<0
                asym+=1
    print(f'PASS {asym} rational asymptotic endpoint checks')
    pg4_partial()

if __name__=='__main__':main()
```

Observed output:

```text
PASS 40 genuine-plane and perturbed Boolean matrix fixtures
PASS 3968 exact finite degree-five parameter checks (not geometry enumeration)
PASS 1583 rational asymptotic endpoint checks
PG(4,4) partial trace: q=84, selected=339, lines=5797, distribution={3: 1, 4: 168, 5: 5628}, empty=1344
  W=170, F=-13600, guaranteed energy >= 1700; repeated-pencil energy=165149635140
```

## 9. Strengthening: arbitrary Boolean candidates, without saturation

Retain all the assumptions on $B$ and the Boolean matrix $A=[B\mid C]$ with column weight $q+1$, but remove the assumption $B^\top C=J$. An external column is bad if it fails to meet at least one selected column exactly once; let $u$ count such columns. The point-side error $E=A^\top A-(qI+J)$ has zero diagonal and the same conservation relation $\|E\|_F^2=2\Phi-\|h\|^2$. This relation follows from the identical traces of the squares of $AA^\top$ and $A^\top A$, the constant column weight, and the squared row-sum deviation. Therefore $u\leq\Phi$, by charging each bad external column to a nonzero integral selected-to-external pair error.

The exterior residue condition still holds for all good columns. For bad columns nonnegativity implies $z_P\geq0$, and the integer quadratic $(z_P-r)(z_P-r-d)$ is at least $-\lfloor d^2/4\rfloor$. The same moment summations thus give

$$
G(W)\leq w^\top h+ru,
$$

$$
F(W)+w^\top Rw-(2r+d)w^\top h\geq-\lfloor d^2/4\rfloor u.
$$

Combining with the previously proved correction bounds and $u\leq\Phi$ gives the unconditional Boolean-candidate certificate

$$
\Phi\geq\max\left(0,\frac{G(W)}{r+e/q},\frac{-F(W)}{L+\lfloor d^2/4\rfloor}\right).
$$

In particular the quadratic lower bound for fixed $d>e^2$ and sufficiently large $q$ with $d\nmid q$ survives without saturation. The cubic bound for saturated candidates is not claimed here. For the explicit PG(4,4) trace at order 84, this gives $\Phi\geq6800/7$, hence $\Phi\geq972$ because the energy is an even integer. This parity follows from the zero sum of the off-diagonal errors and the congruence of an integer square with the integer modulo two. For the infinite family in Section 5, replacing the denominator $2e^2$ by $2e^2+\lfloor d^2/4\rfloor$ gives a uniform quadratic bound against arbitrary Boolean candidates with the stated column weights and prescribed $B$.

The additional replay verifies these identities on 10 exact-plane controls and 30 nonsaturated perturbations containing 60 bad exterior columns. It uses the Section 8 script saved as verify.py. The source below is saved as verify_unsaturated.py. This is author-side replay, not independent specialist evidence.

Source SHA-256: d77cb1e70a3fdad6ca3b5d894f19a3d1aee2ae711e29c95d3481e44e0e701309.

Observed output SHA-256: ac588b91b258805cc27291e3139e63b282f76ce7acfe56a5eeab09d4e4c13931.

```python
"""Verify the energy certificate without assuming B^T C = J."""
from verify import quantities, pg_prime
from fractions import Fraction
import numpy as np


def check(A,q,d,e,a):
    v=len(A);B=A[:,:a];C=A[:,a:]
    assert np.all(A.sum(0)==q+1)
    assert np.array_equal(B.T@B,q*np.eye(a,dtype=np.int64)+np.ones((a,a),dtype=np.int64))
    s=B.sum(1);w=np.where(s>0,d-s,0);W=int(w.sum());r=(q+e)%d
    assert np.all(w>=0) and np.all(w<=e)
    M=q*np.eye(v,dtype=np.int64)+np.ones((v,v),dtype=np.int64)
    R=A@A.T-M;E=A.T@A-M;h=A.sum(1)-(q+1)
    Phi=int(np.sum(np.triu(R,1)**2));z=A.T@w
    assert int(np.sum(E**2))==2*Phi-int(h@h)
    bad=np.any(B.T@C!=1,axis=0);n_bad=int(bad.sum())
    assert n_bad<=Phi and np.all(z[a:][~bad]%d==r)
    G,F=quantities(q,d,e,W);gap=int(w@h)
    corr=int(w@R@w-(2*r+d)*gap);f=(d*d)//4
    assert gap>=G-r*n_bad
    assert F+corr>=-f*n_bad
    L=max(Fraction(2*e*e),Fraction(2*(2*r+d)*e,q))
    assert Phi>=max(0,Fraction(G,1)/(r+Fraction(e,q)),Fraction(-F,1)/(L+f))
    return n_bad


def main():
    rng=np.random.default_rng(66520261207);count=0;bad_total=0
    for q in (3,5,7,11,13):
        A=pg_prime(q);v=len(A)
        for e in (1,2):
            d=q;a=q*q-e;selected=list(range(a));P=A[:,selected+list(range(a,v))]
            assert check(P,q,d,e,a)==0
            for n in (1,2,3):
                C=P.copy()
                for j in rng.choice(np.arange(a,v),n,replace=False):
                    C[:,j]=0;C[rng.choice(v,q+1,replace=False),j]=1
                bad_total+=check(C,q,d,e,a);count+=1
    print(f'PASS {count} unsaturated perturbations and 10 exact-plane controls; {bad_total} bad external columns')
    q=84;G,F=quantities(q,5,2,2*(q+1))
    lower=Fraction(-F,8+6);even_lower=2*((lower.numerator+2*lower.denominator-1)//(2*lower.denominator))
    assert even_lower==972
    print(f'PG(4,4) trace q=84: unsaturated lower bound {lower}, even integer bound {even_lower}')

if __name__=='__main__':main()
```

Observed output:

```text
PASS 30 unsaturated perturbations and 10 exact-plane controls; 60 bad external columns
PG(4,4) trace q=84: unsaturated lower bound 6800/7, even integer bound 972
```
