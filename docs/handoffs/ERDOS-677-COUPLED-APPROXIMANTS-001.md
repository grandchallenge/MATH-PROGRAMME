# Erdős #677: coupled continued fractions and a length-nine ratio exclusion

**Status:** PROVED_ON_PAPER_UNADJUDICATED (candidate deductions and author-side exact replay; no independent specialist adjudication, novelty assertion or resolution of #677).

Date: 2026-12-10. Continuation of [reciprocity cycles and inverse reconstruction](ERDOS-677-RECIPROCITY-CYCLES-001.md), merged PR #4255 at 77c9d8c877362239bac4b6c1a26fa36c4e02e8b4. The admitted prior blob is 8f91c8206635e8aac2ff4707118a2f99cb6a3a28. Target is [Erdős #677](https://www.erdosproblems.com/677). The principal target remains length seven; the exact length-nine ratio exclusion below is a bounded application of the already-developed perfect-power method, not a new research programme. Thomas Julsgaard's [2026-12-09 preprint](https://aixiv.online/abs/2612.03214), Proposition 10.2 and Lemma 10.3, supplies the reported effective asymptotic packet estimates and scalar approximation. Printed pages 24 and 25 were inspected. We have not independently adjudicated its external computational certificates.

## 1. Exact joint reconstruction at length seven

Put $F(z)=z(z^2-1)(z^2-4)(z^2-9)$, and assume $aF(Y)=bF(X)$ for positive integer centers $Y>X\geq4$ with reduced positive ratio $R=b/a>1$. For an LCM collision this is one of the 22 possible ratios, all at most 60. Set $\alpha=R^{1/7}$ and $\beta=\alpha^2$. Define

$$
h=\gcd(X,Y),\quad g=\gcd(X^2-4,Y^2-4),
$$

$$
u=Y/h,\quad v=X/h,\quad p=(Y^2-4)/g,\quad q=(X^2-4)/g.
$$

Both pairs are coprime. Their exact relation is

$$
J=pv^2-qu^2>0,\qquad h^2J=4(p-q).
$$

It follows by cross multiplication of $q(Y^2-4)=p(X^2-4)$. Thus $h^2$ divides $4(p-q)$, and in particular the square of the odd part of $h$ divides $p-q$. Also $\gcd(q,v)\mid4$, $\gcd(p,u)\mid4$, and $\gcd(h^2,g)\mid4$: any common odd prime would divide both a center and its square minus four; the last assertion at 2 follows by considering whether both centers are multiples of four or only multiples of two.

Given both reduced fractions, there is at most one eligible pair of centers: compute $4(p-q)/J$, require a positive integral square $h^2$, then set $X=hv,Y=hu$. Check the exact original equation, disjointness and LCM. This reconstruction uses no factorization or search over the scale. It does not supply a bound on candidate fractions.

## 2. Two coupled convergents and their sizes

Write $V(X)=F(X)/X^7$. It is strictly increasing for $X\geq4$ and $V(X)\geq1-14/X^2$. The product equation gives

$$
0<\alpha-u/v\leq14\alpha/X^2.
$$

By the preprint's Lemma 10.3, with $z=X^2-4$,

$$
0<\beta-p/q<40/z^2.
$$

If $h\geq8$ and $g\geq9$, both are continued-fraction convergents by Legendre's criterion: $\alpha<2$ and the displayed errors are then less than $1/(2v^2)$ and $1/(2q^2)$ respectively.

For an actual hypothetical large collision, the preprint's Proposition 10.2 bounds all 49 packets $W_{ij}$ (maximal common prime powers greater than 100) by $X^{1/7+o(1)}$, with effective estimates for every fixed exponent tolerance. Indices here are centered in the range $-3,\ldots,3$. The central packet divides $h$, and the four packets indexed by $i,j\in\{-2,2\}$ have product $G$ dividing $g$. Conversely $h/W_{00}$ divides $L=\mathrm{lcm}(1,\ldots,100)$, and $g/G$ divides $L^2$. To see the second assertion, inspect a prime separately. If its maximal power is at most 100, each selected linear factor has valuation at most its valuation in $L$. If its maximal power is greater than 100 and the owner is outside the two selected positions in either interval, both selected linear factors in that interval have valuations bounded by their differences from the owner, hence at most their valuation in $L$. If the owners are both selected, their common maximal power contributes to $G$ and the other selected factors have valuations at most the valuation of 4. The argument for $h$ is the single-center version. Hence

$$
h=X^{1/7+o(1)},\quad g=X^{4/7+o(1)},\quad
v=X^{6/7+o(1)},\quad q=X^{10/7+o(1)}.
$$

In particular $v=q^{3/5+o(1)}$, $h^2=q^{1/5+o(1)}$ and $J=q^{4/5+o(1)}$. The exact square condition is therefore on a growing divisor, not a bounded nuisance factor.

The next partial quotients are also coupled. Let $A_\alpha,A_\beta$ denote the positive integer partial quotients immediately following the two convergents. Expansion of $V$ and the preprint's $W(z)=(1+4/z)(1+3/z)^2(1-5/z)^2$ gives

$$
\alpha-u/v=\frac{2(\alpha-\alpha^{-1})}{X^2}+O_R(X^{-4}),
$$

$$
\beta-p/q=\frac{6(\beta-\beta^{-1})}{z^2}+O_R(z^{-3}).
$$

For a convergent with reduced denominator $d$, the inverse of $d^2$ times its absolute error differs from its next partial quotient by less than two, by the exact continued-fraction error formula. Since $h\leq X$ and $g^2/z\to0$ under the packet estimates,

$$
A_\alpha=\frac{h^2}{2(\alpha-\alpha^{-1})}+O_R(1),\qquad
A_\beta=\frac{g^2}{6(\beta-\beta^{-1})}+O_R(1).
$$

Thus both partial quotients must be exceptionally large and compatible with the exact square and reconstruction equation. This is a simultaneous restricted approximation problem at two fixed related algebraic numbers. No effective theorem ruling it out has been established here; the scalar inverse in the previous handoff remains sufficient to test a supplied fraction.

## 3. Exact second-order constraints on the four shared packets

Strip from $g$ all prime factors of $30ab$, leaving $g_0$. For each sign $\sigma\in\{1,-1\}$ put $d_\sigma=\gcd(g_0,ap-\sigma bq)$, using the positive gcd. Then

$$
d_1d_{-1}=g_0,\quad \gcd(d_1,d_{-1})=1.
$$

Moreover

$$
d_\sigma^2\mid120(ap-\sigma bq)+31g(ap^2-\sigma bq^2).
$$

Proof: at a prime power dividing $g_0$ exactly, both centers are congruent to one of the two roots plus or minus 2. Put $U(t)=t(t^2-1)(t^2-9)$, so $apU(Y)=bqU(X)$. Since $U(2)=-30$ and $U(-2)=30$, the sign agreement of the centers determines $\sigma$ and gives the first-order congruence. These signs cannot both occur at the same prime, since $p,q$ are coprime and the prime is outside $30ab$. For the second-order assertion, write $z=t^2-4$ and let $\tau\in\{1,-1\}$ be the selected sign of $t$ modulo the prime power. Modulo its square, the identity $(t-2\tau)(t+2\tau)=z$ gives $t\equiv\tau(2+z/4)$. Thus $U(t)\equiv-\tau(30+31z/4)$ to second order. Substitute $z=gq$ or $gp$ and multiply by four. Combining the coprime prime powers proves the stated divisibility. These exact congruences refine the restricted problem but do not contradict local solvability or exclude a length-seven ratio.

## 4. Complete all-height exclusion at length nine, ratio 8

For length nine the centered product is

$$
F_9(t)=t(t^2-1)(t^2-4)(t^2-9)(t^2-16).
$$

The centers $x,y$ are integers with $y-x\geq9$ and $x\geq5$. The period-840 redundancy table has 16 distinct values and 31 ratios above one; 8 really occurs (four ordered pairs of redundancy values). We prove that $F_9(y)=8F_9(x)$ is impossible for disjoint intervals.

Put $Q(t)=t^3-10t$. Direct multiplication gives

$$
E(t)=Q(t)^3-F_9(t)=27t^5-180t^3-576t.
$$

For $t\geq5$, $Q(t),E(t)>0$. For $t\geq10$, $Q(t)\geq0.9t^3$ and $F_9(t)^{1/3}\geq0.7t^3$: the latter follows from $\prod_{j=1}^4(1-j^2/t^2)\geq1-30/t^2$ and taking the cube root, which is at least the argument on the unit interval. Consequently

$$
0<Q(t)-F_9(t)^{1/3}<14/t,
$$

because the difference-of-cubes denominator is at least $(0.9^2+0.9\cdot0.7+0.7^2)t^6=1.93t^6$ and $E<27t^5$.

If $x\geq28$ and $F_9(y)=8F_9(x)$, the positive errors at $x,y$ show that $Q(y)-2Q(x)$ is strictly between minus one and one. It is an integer, hence zero. Therefore $E(y)/F_9(y)=E(x)/F_9(x)$. This is impossible: on putting $w=t^2\geq25$,

$$
E(t)/F_9(t)=\frac{9(3w^2-20w-64)}{\prod_{j=1}^4(w-j^2)}.
$$

The logarithmic derivative of its positive numerator in $w$ is less than $3/w$ (equivalent to $3w^2-40w-192>0$); the logarithmic derivative of its denominator exceeds $4/w$. Hence the ratio strictly decreases.

If instead $5\leq x\leq27$, strict increase of $F_9(t)/t^9$ shows $8>(y/x)^9$, hence $y/x<2^{1/3}<4/3$. Then $y-x<x/3\leq9$, contrary to disjointness. This completes the exclusion at every height without relying on computation or a numerical cutoff. This closes one of the 31 possible ratios at length nine, not all of length nine or any length-seven branch. The method is the previously archived perfect-power argument, sharpened here to avoid finite enumeration. Novelty relative to the literature has not been adjudicated.

## 5. Replay and disposition

The exact replay below verifies the coupled reconstruction and second-order congruences on generated product-equation controls (ratios defined by the chosen centers, not claims of LCM equality), genuine overlapping length-seven equal-LCM controls, the length-nine period table, polynomial identity, rational inequalities and all small product-equation pairs. The proof of the length-nine branch is independent of those finite checks. The continuing length-seven obligation is to find an effective joint obstruction to the two convergents with the linked scale, square and congruence constraints. We have not established a height bound or excluded a new length-seven ratio. No further generic framework, claim promotion or independent certification is requested.

verify.py SHA-256: 9e1e788530fab3d6012f041a3e9d30e6369ce077478de5f59a18fa413b77630b.

replay.txt SHA-256: 1975841a608e31ed073ed36b10abfffc700953390de0beba43bb9dac53ff2b21.

```python
from math import gcd, lcm, prod
from fractions import Fraction as Q
from collections import defaultdict

def F(t,k):
    return t*prod(t*t-j*j for j in range(1,(k+1)//2))

def strip(x,S):
    while True:
        d=gcd(x,S)
        if d==1:return x
        x//=d

def check(X,Y):
    R=Q(F(Y,7),F(X,7));a,b=R.denominator,R.numerator
    h=gcd(X,Y);g=gcd(X*X-4,Y*Y-4)
    u,v=Y//h,X//h
    p,q=(Y*Y-4)//g,(X*X-4)//g
    J=p*v*v-q*u*u
    assert gcd(u,v)==gcd(p,q)==1 and J>0
    assert J*h*h==4*(p-q)
    assert 4%gcd(g,h*h)==0
    assert 4%gcd(q,v)==0 and 4%gcd(p,u)==0
    assert Q(u,v)**7<R
    assert Q(u,v)**7>R*(1-Q(14,X*X))**7
    assert Q(p,q)**7<R*R
    if R<=60:
        assert (Q(p,q)+Q(40,(X*X-4)**2))**7>R*R
    g0=strip(g,30*a*b)
    dplus=gcd(g0,abs(a*p-b*q));dminus=gcd(g0,a*p+b*q)
    assert gcd(dplus,dminus)==1 and dplus*dminus==g0
    for sign,d in ((1,dplus),(-1,dminus)):
        assert (120*(a*p-sign*b*q)+31*g*(a*p*p-sign*b*q*q))%(d*d)==0
    return int(dplus>1),int(dminus>1)

pairs=pos=neg=0
for X in range(4,101):
    for Y in range(X+1,121):
        c,d=check(X,Y);pos+=c;neg+=d;pairs+=1
print('PASS',pairs,'product-equation controls;',pos,'nontrivial same-sign and',neg,'opposite-sign gcds')

seen=defaultdict(list);controls=0
for n in range(20000):
    M=lcm(*range(n+1,n+8))
    for m in seen[M]:
        check(m+4,n+4);assert n-m<7
        controls+=1
    seen[M].append(n)
print('PASS',controls,'genuine equal-LCM overlapping length-seven controls')

def mul(f,g):
    h=[0]*(len(f)+len(g)-1)
    for i,a in enumerate(f):
        for j,b in enumerate(g):h[i+j]+=a*b
    return h
f=[0,1]
for j in range(1,5):f=mul(f,[-j*j,0,1])
q=[0,-10,0,1];cube=mul(mul(q,q),q)
assert f==[0,576,0,-820,0,273,0,-30,0,1]
assert [a-b for a,b in zip(cube,f)]==[0,-576,0,-180,0,27,0,0,0,0]
assert 14*(Q(9,10)**2+Q(9,10)*Q(7,10)+Q(7,10)**2)>27
assert Q(4,3)**9>8 and 3*25**2-40*25-192>0
assert 2*14==28
D={prod(range(n+1,n+10))//lcm(*range(n+1,n+10)) for n in range(840)}
rs={Q(b,a) for a in D for b in D if b>a}
assert (len(D),len(rs))==(16,31)
assert Q(8) in rs
hits=[(x,y) for x in range(5,28) for y in range(x+1,2*x) if F(y,9)==8*F(x,9)]
assert not hits
print('PASS length-nine ratio 8: exact polynomial, bounds and 345 small product pairs; zero hits')
print('length-nine redundancy table:',len(D),'values,',len(rs),'ratios; ratio 8 occurs in',sum(8*a in D for a in D),'ordered value pairs')
```

Observed output:

```text
PASS 6596 product-equation controls; 473 nontrivial same-sign and 534 opposite-sign gcds
PASS 7 genuine equal-LCM overlapping length-seven controls
PASS length-nine ratio 8: exact polynomial, bounds and 345 small product pairs; zero hits
length-nine redundancy table: 16 values, 31 ratios; ratio 8 occurs in 4 ordered value pairs
```
