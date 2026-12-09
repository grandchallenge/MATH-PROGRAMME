# Erdős #677: effective perfect-power ratio exclusion

**Status:** PROVED_ON_PAPER_UNADJUDICATED (candidate arithmetic proof and exact author-side replay; no independent specialist review, novelty assertion, or resolution of #677).

Date: 2026-12-09. Target: the [equal-length disjoint LCM conjecture](https://www.erdosproblems.com/677). The earlier finite endpoint search is not used as a proof here. Published and recent reported fixed-length progress is indexed by [Danesh and Bianchetti](https://doi.org/10.14445/22315373/IJMTT-V72I9P101) and the [December 2026 review](https://www.erdosproblemaday.com/day/677-lcm-bridge); the latter reports a checked length-six argument and ongoing length-five review. These external proofs have not been independently adjudicated here.

## 1. Exact redundancy and effective finite branches

Let $k\geq2$ and $n\geq0$. Write $P(n,k)=\prod_{i=1}^k(n+i)$, $M(n,k)=\mathrm{lcm}(n+1,\ldots,n+k)$ and $D(n,k)=P(n,k)/M(n,k)$. For a prime $p$ and power $p^j$, let $c_{p^j}(n)$ count its multiples in the interval. Then

$$
v_p(D(n,k))=\sum_{j\geq1}\max(0,c_{p^j}(n)-1).
$$

Terms with $p^j>k-1$ vanish. Hence $D$ has period dividing $\mathrm{lcm}(1,\ldots,k-1)$ and divides $(k-1)!$, since $c_{p^j}(n)-1\leq\lfloor(k-1)/p^j\rfloor$ when the count is positive. For two starts the difference in each count is at most one, and is zero for powers dividing $k$. In particular the reduced numerator and denominator of $D(m,k)/D(n,k)$ divide $\mathrm{lcm}(1,\ldots,k-1)$. A collision with $m>n$ requires a ratio $R=D(m,k)/D(n,k)>1$ because the product is strictly increasing.

Set $t=2n+k+1$ and

$$
H_k(t)=\prod_{i=1}^k(t+2i-k-1)=2^kP(n,k).
$$

The two centers are positive integers $x<y$ of the same parity as $k+1$, and disjointness means $y-x\geq2k$. Suppose $R=(u/v)^h$ for coprime positive integers $u>v$, where $h\geq2$ divides $k$. Put $r=k/h$. Let $Q(t)$ be the polynomial part of the expansion of the positive real root $H_k(t)^{1/h}$ at infinity. Its coefficients are rational, by the binomial expansion, and its leading term is $t^r$. For large positive $t$ it differs from that root by $O(1/t)$. This is an effective form of the classical polynomial-part or Runge method, not a novelty claim.

Here are explicit means of making the bound effective. Put $E=Q^h-H_k$, a rational polynomial of degree at most $k-r-1$ (possibly smaller). It is not the zero polynomial, because $H_k$ has simple roots. Choose an integer $T$ above the roots of $Q$, $H_k$ and the nonzero numerator of the derivative of $E/H_k$, with $Q>0$ there. Such a threshold is computable by rational coefficient root bounds. For $t\geq T$ enlarge $T$ until $Q(t)\geq t^r/2$. The difference of powers identity gives $|Q-H_k^{1/h}|\leq |E|/Q^{h-1}\leq C/t$ with explicit rational $C$, for example $2^{h-1}$ times the sum of absolute coefficients of $E$. Let $B$ clear the denominators of $Q$.

If $H_k(y)=R H_k(x)$, then $vH_k(y)^{1/h}=uH_k(x)^{1/h}$. For $x>\max(T,B(u+v)C)$ the difference $vQ(y)-uQ(x)$ has absolute value less than $1/B$, yet belongs to the lattice $(1/B)\mathbb Z$. It must vanish. Substitution gives $E(y)/H_k(y)=E(x)/H_k(x)$, impossible because the derivative has constant nonzero sign beyond $T$. This proves an effective finite bound for every such branch. A bound on $y$ follows from monotonicity and growth of $H_k$. This does not settle arbitrary ratios, notably those with no nontrivial common power exponent with $k$.

## 2. Complete exclusion of square ratios at length ten

For $k=10$, the only rational square ratios above one are $4,9,9/4,36$. Indeed, possible exponent differences for 2 and 3 are at most two in absolute value (the level 2 count is constant because 2 divides 10), while the differences for 5 and 7 are at most one. A square therefore has exponent differences zero or plus/minus two at 2 and 3, and zero elsewhere. Exhaustion of the exact 2520-period redundancy table confirms all four ratios occur and that there are 18 distinct redundancy values.

The centers are odd integers at least 11, with

$$
H(t)=(t^2-1)(t^2-9)(t^2-25)(t^2-49)(t^2-81).
$$

The polynomial part of its square root is

$$
Q(t)=t^5-\frac{165}{2}t^3+\frac{7887}{8}t.
$$

Exact multiplication gives

$$
E(t)=Q(t)^2-H(t)=\frac{81125}{8}t^4-\frac{5457375}{64}t^2+893025.
$$

Write the three positive constants as $A,B,C$ in $E=At^4-Bt^2+C$. For $z=t^2\geq121$, $E>0$ and $Q>0$. Also $3B/121<A$, so the derivative in $z$ satisfies $E'/E<3/z$, while $H'/H=\sum_{j=1}^5 (z-(2j-1)^2)^{-1}>5/z$. Consequently $E/H$ is strictly decreasing for all $t\geq11$.

For $t\geq100$, $E(t)<10141t^4$. Since the sum of the squared offsets is 165, the elementary product inequality for factors in $[0,1]$ yields

$$
H(t)^{1/2}\geq t^5(1-165/t^2),\qquad Q(t)\geq t^5(1-165/(2t^2)).
$$

Thus

$$
0<Q(t)-H(t)^{1/2}=\frac{E(t)}{Q(t)+H(t)^{1/2}}<\frac{5200}{t}.
$$

For a ratio $(u/v)^2$, if $x\geq8u\cdot5200$, both positive square-root errors multiplied by $u$ and $v$ respectively are strictly less than $1/8$. Their difference is $vQ(y)-uQ(x)$, an integer multiple of $1/8$. It vanishes, contradicting strict decrease of $E/H$. Hence $x<8u\cdot5200$ in any solution. Furthermore $H(y)/H(x)>(y/x)^{10}$ for $y>x\geq11$. Since $R\leq36$, we have $y<2x$.

The four resulting explicit bounds on $x$ are 83200, 124800, 124800, and 249600 for ratios 4, 9, 9/4, 36 respectively. The exact finite replay enumerates every odd center below its bound and checks the unique possible later center by lookup of exact integer products. The only product-equation solution is $(x,y)=(25,27)$ for ratio 9/4. Its separation is two, strictly less than the required 20. Thus all square-ratio branches of length ten are excluded for disjoint intervals, without checking any additional LCM condition. This is not a proof of the length-ten case: 33 other distinct ratios remain (37 total ratios above one from the period table, four squares).

## 3. Next obligation and claim boundary

The proof attacks necessary product equality directly and eliminates whole infinite ratio branches, rather than extending a bounded numerical search. It uses a classical effective technique on the specific arithmetic ratios; priority has not been audited. Most possible ratios, including primitive nonsquare ones, do not admit this rational polynomial-part mechanism. The next target is those irreducible ratio branches, not an indefinite extension of the square-ratio case list. No mathematical certification or source-status change is requested.

## 4. Exact replay

The following source was executed locally and separately on CHAD. All finite products and rational inequalities use exact arithmetic. The replay tests only the branches stated above; it is author-side evidence, not independent adjudication.

verify.py SHA-256: ca2fcd2821740d5347a6434634dbfdf40e0a8a683f518b6f07088d5cdc259ae3.

replay.txt SHA-256: 73232a9d2601ae73271735922823fd1882f5ef07a3e4b03d0fda3be18e9ae3be.

```python
from math import gcd, lcm, prod, isqrt
from fractions import Fraction
k=10
period=lcm(*range(1,k))
D={prod(range(a,a+k))//lcm(*range(a,a+k)) for a in range(1,period+1)}
all_ratios={Fraction(db,da) for da in D for db in D if db>da}
assert len(all_ratios)==37
ratios={(isqrt(r.numerator),isqrt(r.denominator)) for r in all_ratios
        if isqrt(r.numerator)**2==r.numerator and isqrt(r.denominator)**2==r.denominator}
assert ratios=={(2,1),(3,1),(3,2),(6,1)}
def mul(f,g):
    h=[0]*(len(f)+len(g)-1)
    for i,a in enumerate(f):
        for j,b in enumerate(g):h[i+j]+=a*b
    return h
p=[1]
for j in range(1,6):p=mul(p,[-(2*j-1)**2,0,1])
q8=[0,7887,0,-660,0,8]
q2=mul(q8,q8)
assert [q2[i]-64*p[i] for i in range(11)]==[57153600,0,-5457375,0,649000,0,0,0,0,0,0]
assert Fraction(893025,100**4)+Fraction(81125,8)<10141
assert Fraction(10141,1)/(2-Fraction(495,2*100**2))<5200
assert 3*Fraction(5457375,64)/121<Fraction(81125,8)
def H(t):
    z=t*t
    return (z-1)*(z-9)*(z-25)*(z-49)*(z-81)
max_bound=max(8*u*5200 for u,v in ratios)
values={H(y):y for y in range(11,2*max_bound,2)}
print('period',period,'redundancy values',len(D),'ratios',len(all_ratios),'squares',len(ratios))
print('polynomial and rational bounds PASS; lookup values',len(values))
for u,v in sorted(ratios):
    bound=8*u*5200;count=0;hits=[]
    for x in range(11,bound,2):
        count+=1
        num=u*u*H(x);den=v*v
        if num%den:continue
        y=values.get(num//den)
        if y is not None and y>x:hits.append((x,y))
    print('ratio',Fraction(u*u,v*v),'x below',bound,'centers',count,'hits',hits)
    assert all(y-x<20 for x,y in hits)
print('PASS all four disjoint length-ten square-ratio branches')
```

Observed output:

```text
period 2520 redundancy values 18 ratios 37 squares 4
polynomial and rational bounds PASS; lookup values 249595
ratio 4 x below 83200 centers 41595 hits []
ratio 9 x below 124800 centers 62395 hits []
ratio 9/4 x below 124800 centers 62395 hits [(25, 27)]
ratio 36 x below 249600 centers 124795 hits []
PASS all four disjoint length-ten square-ratio branches
```
