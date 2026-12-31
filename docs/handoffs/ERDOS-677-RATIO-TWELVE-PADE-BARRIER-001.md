# Erdős #677: ratio 12 and the uniform Padé rescaling barrier

**Status:** PROVED_ON_PAPER_UNADJUDICATED (candidate method-exclusion theorem and exact author-side replay; no ratio exclusion, independent adjudication, novelty claim, or solution of #677).

Date: 2026-12-10. Continuation of [norm separation](ERDOS-677-NORM-SEPARATION-001.md), merged PR #4277 at c5b846bfed5a0aa26da3a4b9a5cb237e45e83096, exact blob e9cfc31a4e54d3795008a740fe80c886468fea07. Target [Erdős #677](https://www.erdosproblems.com/677), length seven, one ratio only: $F(Y)=12F(X)$ with $F(t)=t(t^2-1)(t^2-4)(t^2-9)$, $Y-X\geq7$, $X\geq4$, and correct redundancy classes. The [Julsgaard preprint](https://aixiv.online/abs/2612.03214) reports an effective measure target below 14/5 for $\beta=144^{1/7}$ and best rescaled hypergeometric exponent about 3.74 at ratio 12 after searching denominators below 3000 (Section 10.4). The reported packet and height certificates remain externally sourced, not independently replayed. We use [Voutier, Improved constants for effective irrationality measures from hypergeometric functions](https://arxiv.org/abs/2111.01044), v3, Theorems 2.1 and 2.2, equation (2.2) and Table 1 (printed pages 3, 4 and 21 inspected as images). We test a precisely defined route rather than accumulate further conditions on collision packets. No external conjecture or unproved effective Roth assertion is assumed.

## 1. Published effective bound on the target

For coprime integers $A>B>0$, let $S=(\sqrt A+\sqrt B)^2$, $T=(\sqrt A-\sqrt B)^2$, $\delta=A-B$, so $ST=\delta^2$. With $m=1,n=7$, Voutier uses the constants

$$
N=7^{\min(v_7(\delta),7/6)},\quad
Q=(D/N)S,\quad E=N/(DT).
$$

When $E>1$ the exponent is $1+\log Q/\log E$. At $A=9,B=8$, $S=17+12\sqrt2$, $T=1/S$, $N=1$; the identity $\beta=2(9/8)^{1/7}$ transfers the bound. Theorem 2.2(a), Table 1 permits $C=10^{26},D=\exp(1.638)$. In particular $5<D<21/4$, $33<S<34$ and $S^3>D^4$, so $E>1$ and $\kappa=\log Q/\log E<3$. Theorem 2.1 gives, for $\theta=(9/8)^{1/7}$, the bound $|\theta-p/q|>1/(c|q|^{1+\kappa})$ with $c=27C(20C)^\kappa 7<2\cdot10^{110}$. Therefore, for every positive rational $u/v$,

$$
|\beta-u/v|>10^{-112}v^{-4}.
$$

Indeed take $p=u,q=2v$ and multiply the estimate by two. The sharper exponent at the published constants is approximately 3.736; the weaker effective exponent 4 suffices for our proof. All needed numerical inequalities are verified with exact rational bounds on exponentials. The published theorem is used as a source, not reproved.

## 2. All positive rational seventh-power rescalings

We now allow any positive reduced rational $u/v$ and use $A,B$ obtained by taking the larger and smaller of $u^7$ and $144v^7$, divided by their gcd $G$; $G\mid144$. Inversion and rational scaling do not change the resulting approximation exponent at the target. Allow any uniform coefficient-clearing constant $D\geq4$ (Section 3 proves this lower bound for the standard class), a more generous range than the published constants.

Suppose the formula yields $E>1$ and exponent strictly below 4. Since $N\leq7^{7/6}<10$, we have $D/N>2/5$. Writing $c_0=D/N$, the inequality $Q<E^3$ implies $c_0^4ST^3<1$. Using $ST=\delta^2$ gives $\delta^3<S/c_0^2<25A$. If $A\geq16$ this forces $\delta<A/2$, hence $B>A/2$ and $A\leq288v^7/G$. For $v\geq2$, $A\geq v^7\geq128$, so this case always applies. The binomial difference and the last inequalities give

$$
|u^7-144v^7|^3<25\cdot288\cdot144^2v^7.
$$

For $r=u/v>0$, $|r^7-\beta^7|\geq\beta^6|r-\beta|>64|r-\beta|$. Thus $|\beta-u/v|<9v^{-14/3}$. Comparison with the bound of Section 1 yields $v<10^{170}$. For $v\geq3$, $9v^{-14/3}<1/(2v^2)$ (check $18^3<3^8$), so by Legendre's criterion $u/v$ must be a regular continued-fraction convergent. For $v=1,2$ the inequality $B>A/2$ when $A\geq16$ implies $u<3v$; when $A<16$ we have $u^7\leq144\cdot15<3^7$ and $v=1$. Hence the finite list consists of all convergents below denominator $10^{170}$ and the indicated small rationals.

The exact replay encloses $\beta$ in adjacent dyadics of denominator $2^{1200}$ by comparing integer seventh powers, then extracts their common continued-fraction prefix until the denominator first exceeds or equals $10^{170}$. There are 322 convergents below the cutoff, 326 distinct candidates including the small rationals. The sole pair satisfying the necessary integer inequality $\delta^3<25A$ is $(u,v)=(2,1)$. This is an all-denominator theorem about the formula, not a finite empirical rescaling search. At that pair $A=9,B=8,N=1$, exponent below 14/5 would require $Q^5<E^9$, equivalently $D^{14}<S^4$. But $D^{14}\geq4^{14}>34^4>S^4$. Thus no positive rational seventh-power rescaling in this $m=1$ uniform formula reaches 14/5. We do not claim exhaustion of alternative $m=2,3$ radical presentations.

## 3. A theoretical denominator lower bound

The uniform constants cannot be improved arbitrarily. Let

$$
X_r(z)={}_2F_1(-r,-r-1/7;6/7;z).
$$

Its leading coefficient is $\prod_{j=1}^r(7j+1)/(7j-1)$. For each $h=1,2,3$, consider primes $\ell$ satisfying

$$
(7r+1)/(7-h)<\ell\leq(7r-1)/h,\quad
h\ell\equiv-1\pmod7.
$$

The denominator of that coefficient contains $h\ell=7j-1$ for some $1\leq j\leq r$. No numerator factor is divisible by $\ell$, since its smallest possible positive multiplier congruent to the required residue is $7-h$, and $(7-h)\ell>7r+1$. Thus every such prime divides the least common coefficient denominator. The three prime residue classes are distinct. By the prime number theorem in arithmetic progressions the liminf of the logarithm of this denominator divided by $r$ is at least

$$
\frac{7}{6}\sum_{h=1}^3\left(\frac1h-\frac1{7-h}\right)=\frac{511}{360}.
$$

For the uniform coefficient-clearing estimates in equation (2.2), take the parameter d equal to one. The scalar multiplying the translated polynomial is integral by evaluation at z=1. Translation is invertible over the integers, so that scalar clears every original coefficient. The maximum gamma factor is at least one and the normalization factor is one. Taking r-th roots and using the preceding bound gives the following inequality.

$$
D\geq\exp(511/360)>4.
$$

This is unconditional and suffices for Section 2 even if the numerical coefficient bounds are sharpened. At ratio 9/8 the required factor would be below the two-sevenths power of S, about 2.738, whereas this coefficientwise lower bound is about 4.135. It is a lower bound for the stated uniform class, not for every possible specialized Pade construction.

## 4. A separate restriction on complex-ratio transformations

Let $K$ be any imaginary quadratic field and $f(z)=(az+b)/(cz+d)$ a nonconstant invertible fractional linear function with coefficients in $K$. If $f(\beta)^7\in K$, then $f(z)$ is proportional either to $z$ or to $1/z$. Indeed $\beta$ has degree seven over the rationals by the valuation of 144 at 2, and therefore also over $K$ by the coprime degree argument. Put $k=f(\beta)^7$. The polynomial $(az+b)^7-k(cz+d)^7$ is a nonzero multiple of $z^7-144$ (it cannot vanish identically without $f$ being constant). The coefficients of degrees one and two imply $ab^6=kcd^6$ and $a^2b^5=kc^2d^5$. If all four coefficients are nonzero this forces $ad=bc$, a contradiction. If one coefficient vanishes, the equations and invertibility force the corresponding diagonal or antidiagonal form. Since $\beta^2$ is irrational, neither such form can have modulus one at $\beta$: the squared absolute value of a scalar in $K$ is rational. Consequently the unit-circle case of the same seventh-root method cannot be reached by an invertible fractional linear transformation over an imaginary quadratic field. This argument does not exclude nonlinear transformations, higher fields or general Thue fundamental-theorem constructions.

## 5. Specialized cancellation test

Coefficientwise clearing is not the same as clearing two evaluated values. To test whether special cancellation at $9/8$ changes the direction, set $P_r^\pm(t)=P_r^{(\pm1/7,\mp1/7)}(t)$ for the Jacobi polynomials. The Pfaff transformation gives the homogeneous evaluations at $A=9,B=8$ as $7^rr!P_r^\pm(17)/\prod_{j=1}^r(7j-1)$. With $Z_r^\pm=7^rr!P_r^\pm(17)$ their recurrence is

$$
Z_r^\pm=119(2r-1)Z_{r-1}^\pm-(49(r-1)^2-1)Z_{r-2}^\pm,
$$

with $Z_0^\pm=1$, $Z_1^\pm=119\pm1$. This follows from the standard Jacobi recurrence with the two parameters summing to zero; the exact replay also compares the first 31 terms with the defining binomial sums. The minimum positive rational multiplier making both evaluations integers is $c_r=\prod_{j=1}^r(7j-1)/\gcd(Z_r^+,Z_r^-)$. At nine degrees between 10 and 3000 the exact intervals for $c_r^{1/r}$ range from 4.502 to 5.123, all well above 2.738. These are only finite growth diagnostics. They do not bound the limit or rule out a different construction. The scale and error rates in the ordinary argument would need a sufficiently smaller evaluated clearing factor, or a different analytic approximation.

## 6. Disposition

Ratio 12 remains unresolved. The specific standard rescaling and uniform coefficient-denominator refinement route is exhausted at every denominator, and complex-ratio reduction by an imaginary-quadratic Möbius transformation is also excluded. The distinct $m=2,3$ presentations, nonuniform or genuinely different Padé constructions, and the arithmetic-geometry rank/cover route remain open. No new all-height bound on interval positions follows. We do not treat an announced but unproved effective Mordell or effective Roth theorem as available. Next use a genuinely different construction or target the rank upper bound for this one ratio; do not expand the same rescaling search. No independent adjudication or source-status promotion is requested.

## 7. Exact author-side replay

The local and CHAD exact replays agree. The source and output below are embedded for reproducibility; the PNT and Voutier theorem are mathematical inputs, not computationally re-proved. Finite diagnostics do not supply asymptotic estimates.

verify.py SHA-256: d21956a82d3f2c8d8880bd19df90b2711aee1bfbbf0a2aac7703894122bf2748.

replay.txt SHA-256: df4cadb060eccf16d5f8e2f34ce611c9be05e314fe1ea7d787c21ac00cef14d4.

```python
from math import gcd,comb,prod
from fractions import Fraction as F
def exp_bounds(x,n=32):
    s=t=F(1)
    for k in range(1,n+1):
        t*=x/k;s+=t
    return s,s+t*x/(n+1)/(1-x/(n+2))
assert exp_bounds(F(1638,1000))[0]>5
assert exp_bounds(F(1638,1000))[1]<F(21,4)
assert exp_bounds(F(1716,1000))[0]>5
assert 7**7<10**6
prime_density=sum((F(7,6)*(F(1,h)-F(1,7-h)) for h in (1,2,3)),F(0))
assert prime_density==F(511,360)
assert exp_bounds(prime_density)[0]>4
assert 3**7>288 and 3**7>144*15 and 16**2>8*25
assert F(33)**3>F(21,4)**4
assert 3*9*10**26*(20*10**26)**3*7<2*10**110
assert 8*2*10**110<10**112
assert 25*288*144**2 < (9*64)**3
assert (9*10**112)**3 < (10**170)**2
assert 18**3<3**8
scale=1<<1200
lo,hi=2*scale,3*scale
while hi-lo>1:
    m=(lo+hi)//2
    if m**7<144*scale**7:lo=m
    else:hi=m
assert lo**7<144*scale**7<hi**7
def cf(n,d):
    while d:
        a,n,d=n//d,d,n%d
        yield a
p0,p1,q0,q1=0,1,1,0
convs=[]
for a,b in zip(cf(lo,scale),cf(hi,scale)):
    assert a==b
    p0,p1=p1,a*p1+p0;q0,q1=q1,a*q1+q0
    if q1>=10**170:break
    convs.append((p1,q1))
else:raise AssertionError('interval prefix too short')
assert q1>=10**170
def candidate(u,v):
    g=gcd(u**7,144*v**7)
    A=max(u**7,144*v**7)//g;B=min(u**7,144*v**7)//g
    return (A-B)**3<25*A
small=[(u,v) for v in (1,2) for u in range(1,3*v) if gcd(u,v)==1]
cs=sorted(set(convs+small),key=lambda x:(x[1],x[0]))
hits=[(u,v) for u,v in cs if candidate(u,v)]
print('Exact common continued-fraction convergents below 10^170:',len(convs))
print('Distinct candidates including small denominators:',len(cs))
print('Survive necessary integer inequality:',hits)
assert hits==[(2,1)]
assert 4**14>34**4
print('PASS: no positive rational seventh-power rescaling of 144 in the uniform coefficientwise Voutier formula with D>=4 reaches exponent <14/5.')
def direct(n,A,B):
    return sum(comb(n,k)*prod(7*j+1 for j in range(n-k+1,n+1))*prod(7*j-1 for j in range(k+1,n+1))*A**(n-k)*B**k for k in range(n+1))
minus0,minus1=1,118;plus0,plus1=1,120
assert direct(0,9,8)==minus0 and direct(1,9,8)==minus1
assert direct(0,8,9)==plus0 and direct(1,8,9)==plus1
Dprod=6
for n in range(2,3001):
    coefficient=119*(2*n-1);tail=49*(n-1)**2-1
    minus0,minus1=minus1,coefficient*minus1-tail*minus0
    plus0,plus1=plus1,coefficient*plus1-tail*plus0
    Dprod*=7*n-1
    if n<=30:
        assert direct(n,9,8)==minus1 and direct(n,8,9)==plus1
    if n in (10,20,50,100,200,500,1000,2000,3000):
        common=gcd(minus1,plus1)
        target=Dprod*1000**n
        l,r=0,10000
        assert common*r**n>target
        while r-l>1:
            m=(l+r)//2
            if common*m**n<=target:l=m
            else:r=m
        assert l>=4500
        print('specialized degree',n,'clearing-factor root in thousandths',l,l+1)
print('PASS finite recurrence controls and nine specialized growth diagnostics; no asymptotic claim')
```

Observed output:

```text
Exact common continued-fraction convergents below 10^170: 322
Distinct candidates including small denominators: 326
Survive necessary integer inequality: [(2, 1)]
PASS: no positive rational seventh-power rescaling of 144 in the uniform coefficientwise Voutier formula with D>=4 reaches exponent <14/5.
specialized degree 10 clearing-factor root in thousandths 4502 4503
specialized degree 20 clearing-factor root in thousandths 5060 5061
specialized degree 50 clearing-factor root in thousandths 4936 4937
specialized degree 100 clearing-factor root in thousandths 4901 4902
specialized degree 200 clearing-factor root in thousandths 4850 4851
specialized degree 500 clearing-factor root in thousandths 4972 4973
specialized degree 1000 clearing-factor root in thousandths 4913 4914
specialized degree 2000 clearing-factor root in thousandths 5045 5046
specialized degree 3000 clearing-factor root in thousandths 5122 5123
PASS finite recurrence controls and nine specialized growth diagnostics; no asymptotic claim
```
