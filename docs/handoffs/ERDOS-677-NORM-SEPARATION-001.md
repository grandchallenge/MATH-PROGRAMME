# Erdős #677: effective arithmetic separation of coupled approximation defects

**Status:** PROVED_ON_PAPER_UNADJUDICATED (candidate deductions and exact author-side replay; no independent adjudication, novelty assertion, new ratio closure, or solution of #677).

Date: 2026-12-10. Continuation of [coupled approximants](ERDOS-677-COUPLED-APPROXIMANTS-001.md), merged PR #4265 at 1d509edd73843b5183997e0ca1b7e4a0ad0adaae, blob 5e65480449d85bc74d790f8245f5ed1d061c84c9. Target [Erdős #677](https://www.erdosproblems.com/677), length seven. Julsgaard's [December 9 preprint](https://aixiv.online/abs/2612.03214), Proposition 10.2, Lemma 10.3 and Theorem 10.6, supplies the reported packet exponents, scalar approximation and scalar rational-function barrier. Printed pages 23 and 25 inspected as images. Its certificates are not independently adjudicated here. The new gcd results below use only exact integer equations, not its asymptotic packet estimates; only the final size comparison imports those estimates.

## 1. Coupled norm defects

Let $F(t)=t(t^2-1)(t^2-4)(t^2-9)$, and assume positive integer centers $Y>X\geq4$ satisfy $aF(Y)=bF(X)$ for a reduced ratio $R=b/a>1$. The 22 length-seven ratios all have some nonzero prime valuation not divisible by seven. Put $h=\gcd(X,Y)$, $g=\gcd(X^2-4,Y^2-4)$, $u=Y/h$, $v=X/h$, $p=(Y^2-4)/g$, $q=(X^2-4)/g$. Define the positive norm defects

$$
B=bv^7-au^7,\qquad \Delta=b^2q^7-a^2p^7.
$$

Their positivity follows from the earlier slope and shifted-square inequalities. The exact coupling is $h^2(pv^2-qu^2)=4(p-q)$. Write the unnormalized polynomials in two variables as

$$
\begin{aligned}
B_0&=bX^7-aY^7,\\
A&=aF(Y)-bF(X),\\
E_0&=b^2(X^2-4)^7-a^2(Y^2-4)^7.
\end{aligned}
$$

At a solution, $B_0=h^7B$ and $E_0=g^7\Delta$.

## 2. A uniform bound on their common divisor

**Theorem.** For every such ratio there is an effectively computable positive integer $C_R$ such that $\gcd(B,\Delta)\mid C_R$ for all product-equation solutions, whether or not their LCMs coincide.

Define integer polynomials

$$
U_R(T)=\mathrm{Res}_Y(B_0(T,Y),A(T,Y)),
$$

$$
V_R(T)=\mathrm{Res}_Y(B_0(T,Y),E_0(T,Y)).
$$

They have degrees 35 and 84 respectively for the 22 ratios. They are coprime over the rationals. Here is an analytic proof, including the possibility that the two resultants vanish through different roots of $B_0$.

If a complex number $x$ were a common root, there would be $y_1,y_2$ with $B_0(x,y_j)=0$, $A(x,y_1)=0$ and $E_0(x,y_2)=0$, because the leading coefficients in $Y$ are nonzero constants. The case $x=0$ is impossible since $y_2=0$ would give $E_0=(b^2-a^2)(-4)^7\ne0$. Thus put $t_j=y_j/x$, $w=t_1^2$, and $t_2^2=\eta w$, where $\eta^7=1$. We have $w^7=R^2$, and $w\ne1$. Put $Z=x^2$. Dividing the equation $A=0$ by $a t_1 x(1-w)$ gives

$$
-14w^2Z^2+49w(1+w)Z-36(1+w+w^2)=0.
$$

The second equation $E_0=0$ excludes $Z=4$, because that would force $t_2^2=1$. It then gives a seventh root of unity $\xi$ with

$$
\eta wZ-4=\xi\eta w(Z-4).
$$

If $\xi=1$, this would again imply $t_2^2=1$. Hence $T=\eta(1-\xi)\ne0$ and $TwZ=4(1-\xi\eta w)$. Substituting into the quadratic yields

$$
\begin{aligned}
0={}&-224(1-\xi\eta w)^2\\
&+196T(1+w)(1-\xi\eta w)\\
&-36T^2(1+w+w^2).
\end{aligned}
$$

This is a polynomial of degree at most two in $w$ over the seventh cyclotomic field. Its constant coefficient is $-4(56-49T+9T^2)$, which cannot vanish. Indeed, $T$ is an algebraic integer (a difference of roots of unity), while the primitive quadratic $9T^2-49T+56$ is irreducible over the rationals by its nonsquare discriminant 385 and has nonmonic primitive minimal polynomial; neither root is an algebraic integer.

On the other hand $w$ has degree seven over the rationals: if its degree is $d\leq7$, the absolute field norm is $(R^2)^{d/7}$, rational only if seven divides $d$, by the nonzero ratio valuation. Adjoining the seventh roots of unity (degree six) leaves degree seven, by the coprime degree argument. This contradicts the nonzero quadratic equation and proves coprimality.

Compute $s_R U_R+t_R V_R=1$ by polynomial extended Euclid over the rationals, and let $C_R$ clear the denominators of $s_R,t_R$. Any common divisor of $B,\Delta$ divides $B_0,E_0,A$ at the solution, hence divides both evaluated resultants by their integer Sylvester identities. Evaluating the cleared Bezout identity gives the theorem. The exact replay constructs all 22 identities and checks their equality as rational polynomials; the largest resulting $C_R$ has 2246 bits.

A smaller bound suffices outside primes dividing $2ab(b^2-a^2)$. If a power of such a good prime divides both defects, work modulo that power. The equations for $B_0,E_0$ force $X,Y,X^2-4,Y^2-4$ to be units (otherwise $b^2-a^2$ would vanish modulo the prime). In the preceding proof use the same root $t=Y/X$ for both equations, so $\eta=1$ and $\xi=(Y^2-4)/(t^2(X^2-4))$. The identity $w(1-\xi)X^2=4(1-\xi w)$ forces $1-\xi$ to be a unit, hence $\Phi_7(\xi)=0$. The nonzero integer

$$
K_R=\left|\mathrm{Res}_z\left(\Phi_7(z),
\mathrm{Res}_w(a^2w^7-b^2,Q(w,z))\right)\right|
$$

is therefore divisible by that common prime power, where

$$
\begin{aligned}
Q(w,z)={}&56(1-zw)^2\\
&-49(1+w)(1-zw)(1-z)\\
&+9(1+w+w^2)(1-z)^2.
\end{aligned}
$$

The same characteristic-zero quadratic argument proves nonvanishing; the exact computation gives a maximum of 336 bits. This is a bound on the stripped gcd, not on either norm defect individually.

## 3. Bounded overlap with the common LCM

Assume now there is a common LCM $M$ for the two length-seven intervals. Define $C_B$ as the lcm of $|b^6-a^6|$ and all $|bi^7-aj^7|$ for $-3\leq i,j\leq3$ except $(0,0)$. Define $C_E$ as the lcm of $|b^5-a^5|$, $b^5+a^5$ and all $|b^2(i^2-4)^7-a^2(j^2-4)^7|$ for the same indices except when both have absolute value two. These constants are nonzero by the seventh-power valuation obstruction. Then

$$
\gcd(B,M)\mid\mathrm{lcm}(36,C_B),
\qquad
\gcd(\Delta,M)\mid120C_E.
$$

For any prime power $\ell^e$ exactly dividing $M$, choose an occurrence $X+i$ and $Y+j$ with valuation $e$ in each interval, even if the maximal power has multiple owners. If $(i,j)\ne(0,0)$, reduction of $B_0$ at these entries bounds the common exponent of $B,M$ by the valuation of $bi^7-aj^7$. For the central cell, $v_\ell(h)=e$, and $u,v$ are units. Dividing the product equation by $h$ gives

$$
36(au-bv)=h^2\bigl(49(au^3-bv^3)-14h^2(au^5-bv^5)+h^4(au^7-bv^7)\bigr).
$$

If $e\geq v_\ell(36)$, then $au-bv$ vanishes modulo $\ell^e$, which also forces $\ell$ not to divide $ab$ since $u,v$ are units and $a,b$ coprime. Reducing $B$ modulo the same power gives the bound by $b^6-a^6$. If $e<v_\ell(36)$ the fixed factor 36 suffices.

For $\Delta$, reducing $E_0$ works except at the four cells with $|i|=|j|=2$. For those cells and $e>v_\ell(4)$, both shifted squares have valuation $e+v_\ell(4)$, so $p,q$ are units. With $H(t)=t(t^2-1)(t^2-9)$ the exact identity is $apH(Y)=bqH(X)$, and $H(X),H(Y)$ reduce to signed 30 modulo $\ell^e$. Consequently $30(ap-\sigma bq)$ vanishes modulo $\ell^e$ for an appropriate sign $\sigma$. If $e>v_\ell(30)$, this forces $\ell$ not to divide $ab$ and gives the congruence $ap=\sigma bq$ modulo $\ell^{e-v_\ell(30)}$. Reducing $\Delta$ there yields the bound by $b^5-\sigma a^5$ with loss at most $v_\ell(30)$: if $f=\min(e,v_\ell(\Delta))$, then $\min(f,e-v_\ell(30))\leq v_\ell(b^5-\sigma a^5)$, so $f\leq v_\ell(30)+v_\ell(b^5-\sigma a^5)$. The remaining small exponents $e\leq v_\ell(4)$ or $e\leq v_\ell(30)$ are covered by the factor 120. This proves both full bounds. Outside primes dividing $30ab$, the factors 36 and 120 are unnecessary. The exact period-table computations give maximum bit lengths 185 and 239 for $C_B,C_E$ respectively.

## 4. Consequence and limitation

Using the reported effective packet estimates and the previous slope expansions only for this paragraph, along hypothetical collisions of growing height we have $B=X^{4+o(1)}$, $\Delta=X^{6+o(1)}$ and $M$ of order $X^7$ up to ratio-independent fixed constants at length seven (the defect is bounded). Their pairwise gcds are bounded by constants depending on the finite ratio. Hence their lcm has order $X^{17+o(1)}$ as well. In particular there is no unbounded common-divisor saving between these two norm defects or between either defect and the common LCM. This is not an estimate on their radicals, nor a claim that the defects must contain arbitrarily many distinct primes. No contradiction follows merely from three essentially coprime integers growing together.

We have not proved that the coupled convergents must have a growing common divisor; indeed the theorem forbids that. No ratio is eliminated, and no all-height cutoff follows. After successive continuations without length-seven closure, the substance-first continuation discipline calls for a re-plan rather than another catalogue of congruences: compare the concrete rank/height or covering routes listed in Julsgaard's Section 10.6 against the effective simultaneous-approximation obligation for a single chosen ratio. Do not claim convergence merely from the stronger necessary constraint, nor restart an expanded framework. No authority or mathematical certification change is requested.

## 5. Exact author-side replay

The replay verifies the Bezout polynomial identities for all 22 ratios, tests 638 prime-power moduli with 1106 common-zero pairs, seven actual overlapping equal-LCM controls and 2736 generated product-equation controls. Generated ratios are computed from the centers and are not claims of equal LCM; their stripped bounds use the common part of the LCMs, for primes not dividing $30ab$ (where the product equation forces identical maximal valuations). The replay ran locally and separately on CHAD with byte-identical outputs. Archive SHA-256 e9daaa1d9eefa33fb1f382fd4d601fbacab54d78b03618287dd993e84fd5ea2b, CHAD receipt acd6b644d762b793775df3b071f49e7c494828f5ca9eb0ff50c04fe5b99b2f38. No independent specialist attestation.

verify.py SHA-256: 3507c0658ff51702ee73741a753abe556d5cb9a549aea2e9a1e20e4b06b8a3dd.

replay.txt SHA-256: e3a23d654c40ef723ae9cdc74458663ff229c02c0f455f536f39babaf09eb480.

```python
from math import gcd, lcm, prod
from fractions import Fraction as Q
from collections import defaultdict
import sympy as sp
X,Y,w,z=sp.symbols('X Y w z')
F=lambda t:t*(t*t-1)*(t*t-4)*(t*t-9)
phi=sum(z**i for i in range(7))
Qpoly=sp.expand(56*(1-z*w)**2-49*(1+w)*(1-z*w)*(1-z)+9*(1+w+w*w)*(1-z)**2)
D={prod(range(n+1,n+8))//lcm(*range(n+1,n+8)) for n in range(60)}
Rs=sorted({Q(b,a) for a in D for b in D if b>a})
assert (len(D),len(Rs))==(12,22)
def strip(n,S):
    while (d:=gcd(n,S))>1:n//=d
    return n

def mass_bounds(a,b):
    CB=[abs(b**6-a**6)]
    CD=[abs(b**5-a**5),b**5+a**5]
    for i in range(-3,4):
        for j in range(-3,4):
            if (i,j)!=(0,0):CB.append(abs(b*i**7-a*j**7))
            if not (abs(i)==abs(j)==2):CD.append(abs(b*b*(i*i-4)**7-a*a*(j*j-4)**7))
    if 0 in CB+CD:return None
    return lcm(*CB),lcm(*CD)

cert={}; moduli=pairs=0
for R in Rs:
    a,b=R.denominator,R.numerator
    B0=b*X**7-a*Y**7; A=a*F(Y)-b*F(X)
    E0=b*b*(X*X-4)**7-a*a*(Y*Y-4)**7
    f=sp.Poly(sp.resultant(B0,A,Y),X); g=sp.Poly(sp.resultant(B0,E0,Y),X)
    assert (f.degree(),g.degree())==(35,84)
    s,t,d=sp.gcdex(f,g)
    assert d.as_expr()==1
    C=lcm(*(int(c.q) for c in s.all_coeffs()+t.all_coeffs()))
    assert ((s*C)*f+(t*C)*g).as_expr()==C
    small=abs(int(sp.resultant(phi,sp.rem(sp.resultant(a*a*w**7-b*b,Qpoly,w),phi,z),z)))
    assert small>0
    CB,CD=mass_bounds(a,b); cert[R]=(C,small,CB,CD)
    for p in (2,3,5,7,11,13,17,19,23,29,31):
        for e in range(1,(3 if p<=17 else 2)+1):
            M=p**e; moduli+=1
            values=defaultdict(int)
            for x in range(M):
                values[(b*F(x)%M,b*pow(x,7,M)%M,b*b*pow(x*x-4,7,M)%M)]+=1
            hits=0
            for y in range(M):
                hits+=values[(a*F(y)%M,a*pow(y,7,M)%M,a*a*pow(y*y-4,7,M)%M)]
            if hits:
                assert C%M==0
                if gcd(p,2*a*b*(b*b-a*a))==1:assert small%M==0
                pairs+=hits
    print(f'{R}: Bezout {C.bit_length()} bits; reduced resultant {small.bit_length()} bits; LCM bounds {CB.bit_length()}/{CD.bit_length()} bits')
print('PASS',len(cert),'exact Bezout certificates;',moduli,'prime-power moduli;',pairs,'common-zero pairs')

def defects(x,y):
    h=gcd(x,y); g=gcd(x*x-4,y*y-4)
    u,v=y//h,x//h; p,q=(y*y-4)//g,(x*x-4)//g
    R=Q(F(y),F(x));a,b=R.denominator,R.numerator
    B=b*v**7-a*u**7; E=b*b*q**7-a*a*p**7
    assert B>0 and E>0
    assert h*h*(p*v*v-q*u*u)==4*(p-q)
    return R,B,E
seen=defaultdict(list); nctrl=0
for n in range(20000):
    M=lcm(*range(n+1,n+8))
    for m in seen[M]:
        R,B,E=defects(m+4,n+4); C,small,CB,CD=cert[R];a,b=R.denominator,R.numerator
        assert C%gcd(B,E)==0
        assert small%strip(gcd(B,E),2*a*b*(b*b-a*a))==0
        assert lcm(36,CB)%gcd(B,M)==0 and (120*CD)%gcd(E,M)==0
        nctrl+=1
    seen[M].append(n)
print('PASS',nctrl,'genuine overlapping LCM controls, including full small-prime bounds')
controls=nontrivB=nontrivE=0
for x in range(4,61):
    for y in range(x+1,81):
        R,B,E=defects(x,y);a,b=R.denominator,R.numerator
        c=mass_bounds(a,b)
        if c is None:continue
        M=gcd(lcm(*range(x-3,x+4)),lcm(*range(y-3,y+4)))
        gB=strip(gcd(B,M),30*a*b);gE=strip(gcd(E,M),30*a*b)
        assert c[0]%gB==0 and c[1]%gE==0
        controls+=1;nontrivB+=gB>1;nontrivE+=gE>1
print('PASS',controls,'generated exact product-equation controls;',nontrivB,nontrivE,'nontrivial stripped norm/LCM gcds')
print('Maximum certificate bit lengths:',*(max(c[j].bit_length() for c in cert.values()) for j in range(4)))
```

Observed output:

```text
6/5: Bezout 2011 bits; reduced resultant 281 bits; LCM bounds 162/180 bits
5/4: Bezout 1854 bits; reduced resultant 274 bits; LCM bounds 158/157 bits
4/3: Bezout 1969 bits; reduced resultant 266 bits; LCM bounds 144/160 bits
3/2: Bezout 1783 bits; reduced resultant 255 bits; LCM bounds 131/159 bits
5/3: Bezout 1814 bits; reduced resultant 272 bits; LCM bounds 130/156 bits
2: Bezout 1556 bits; reduced resultant 238 bits; LCM bounds 119/142 bits
12/5: Bezout 2213 bits; reduced resultant 299 bits; LCM bounds 177/190 bits
5/2: Bezout 1887 bits; reduced resultant 269 bits; LCM bounds 140/162 bits
3: Bezout 1664 bits; reduced resultant 250 bits; LCM bounds 119/148 bits
10/3: Bezout 2134 bits; reduced resultant 291 bits; LCM bounds 172/189 bits
15/4: Bezout 2082 bits; reduced resultant 304 bits; LCM bounds 153/200 bits
4: Bezout 1647 bits; reduced resultant 258 bits; LCM bounds 129/160 bits
5: Bezout 1670 bits; reduced resultant 264 bits; LCM bounds 127/155 bits
6: Bezout 1853 bits; reduced resultant 269 bits; LCM bounds 139/171 bits
20/3: Bezout 2079 bits; reduced resultant 311 bits; LCM bounds 180/202 bits
15/2: Bezout 2014 bits; reduced resultant 300 bits; LCM bounds 171/198 bits
10: Bezout 1761 bits; reduced resultant 284 bits; LCM bounds 157/183 bits
12: Bezout 1883 bits; reduced resultant 289 bits; LCM bounds 132/192 bits
15: Bezout 1993 bits; reduced resultant 296 bits; LCM bounds 164/197 bits
20: Bezout 2020 bits; reduced resultant 304 bits; LCM bounds 163/204 bits
30: Bezout 1981 bits; reduced resultant 316 bits; LCM bounds 155/223 bits
60: Bezout 2246 bits; reduced resultant 336 bits; LCM bounds 185/239 bits
PASS 22 exact Bezout certificates; 638 prime-power moduli; 1106 common-zero pairs
PASS 7 genuine overlapping LCM controls, including full small-prime bounds
PASS 2736 generated exact product-equation controls; 420 356 nontrivial stripped norm/LCM gcds
Maximum certificate bit lengths: 2246 336 185 239
```
