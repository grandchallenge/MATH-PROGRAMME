# Erdős #677: necessary three-destination transport and local solvability

**Status:** PROVED_ON_PAPER_UNADJUDICATED (candidate proof, exact author-side replay; no certification, novelty claim, or resolution of #677).

Date: 2026-12-09. Continuation of [perfect-power ratio exclusion](ERDOS-677-PERFECT-POWER-RATIOS-001.md), merged PR #4241, protected merge a4f84c2fe31f8de25a0a7eda697f13ff42629e79. Target is the [equal-length disjoint LCM conjecture](https://www.erdosproblems.com/677). Danesh and Bianchetti, [Prime-Power Transport and a Three-Site Reduction](https://doi.org/10.14445/22315373/IJMTT-V72I9P101), September 2026, Proposition 6 and Theorems 17, 23, already establish individual quadratic packet divisibilities and stronger gap bounds; page images of pp.9 and 26 inspected. We do not claim these as new. The result here combines squared packet divisibilities across each entire vertex, obtaining an irrationality obstruction distinct from the paper's primitive progression site count. Recent public length-five and six claims are described in the [December 6 review](https://www.erdosproblemaday.com/day/677-lcm-bridge); we have not independently certified those claims. Length seven is chosen as a fixed-length test beyond them, not claimed to be the easiest unresolved case.

## 1. All maximal-prime-power transport

Let $k\geq3$, $P(t)=\prod_{i=1}^k(t+i)$, $M(t)=\mathrm{lcm}(t+1,\ldots,t+k)$, $D(t)=P(t)/M(t)$ for nonnegative integer starts. Assume $M(n)=M(m)$ with $m>n$. Then $P(m)/P(n)=D(m)/D(n)=b/a=R>1$, with coprime positive integers $a,b$. As in the previous handoff, the valuation formula for $D$ shows that the reduced numerator and denominator divide $L_k=\mathrm{lcm}(1,\ldots,k-1)$: the count of multiples of any prime power in either window differs by at most one; only powers at most $k-1$ contribute to redundancy. Thus the ratio set is finite.

Put $\alpha=R^{1/k}$, and let $d=[\mathbb Q(\alpha):\mathbb Q]$. All conjugates of $\alpha$ have absolute value $\alpha$, since they are roots of $X^k-R$. The absolute field norm is therefore the positive rational number $\alpha^d$. For any prime of nonzero ratio valuation, $k$ divides $d v_p(R)$. But $0<|v_p(R)|\leq\lfloor\log_2(k-1)\rfloor<k/2$, so $d\geq3$. This applies to every ratio, not merely prime lengths.

For every prime $p$ in the common LCM assign its maximal prime power to one occurrence in each interval; ties may be resolved arbitrarily. Let $h_{ij}$ be the product of all powers assigned to the pair $(i,j)$, with empty products one. Packets are pairwise coprime and their product is the common LCM. Write $x=n+i$, $y=m+j$, $A_i=(-1)^{i-1}(i-1)!(k-i)!$ and $C_i=\mathrm{lcm}(1,\ldots,\max(i-1,k-i))$. The row residual $r_i=x/\prod_j h_{ij}$ is a positive integer dividing $C_i$: for every prime occurring in the residual, its full power in $x$ divides some other entry in the same interval (the chosen maximal owner), so divides the difference of the positions. The same holds for column residuals. This bound holds even for small prime powers and tied owners.

The product equation $bP(n)=aP(m)$ and expansion at the roots $-i,-j$ give

$$
h_{ij}^2\mid L_{ij}:=bA_i(n+i)-aA_j(m+j).
$$

In fact the two product expansions modulo $h_{ij}^2$ contain only their first-order terms. This is the quadratic packet identity of the cited paper, here including all maximal powers by explicit owner choice. From the product equation, $(m+1)/(n+k)\leq\alpha\leq(m+k)/(n+1)$. Consequently $|(m+j)/(n+i)-\alpha|\leq(k-1)(1+\alpha)/(n+i)$ for every pair; the reciprocal estimate holds on exchanging the windows and using $\alpha^{-1}$.

## 2. Vertex-wide lattice obstruction

Fix any two distinct columns $j,l$ in a row, with their packets possibly one. Put $s=x/(h_{ij}h_{il})$. The squared packet divisibilities give the exact integer relation

$$
s^2 L_{ij}L_{il}/x^2\in\mathbb Z.
$$

If the row has at most two nontrivial packets choose the columns containing them, padding with empty packets if necessary. Then $s=r_i\mid C_i$ and $C_i^2L_{ij}L_{il}/x^2$ is an integer. As $x$ increases its distance from

$$
\beta=C_i^2(bA_i-aA_j\alpha)(bA_i-aA_l\alpha)
$$

is at most a computable constant divided by $x$. The quadratic polynomial defining $\beta$ has nonzero leading coefficient and rational coefficients, so $\beta$ is irrational because $d\geq3$. Its distance to the nearest integer is positive. Rational isolation of $\alpha$ makes that distance effectively lower bounded. Therefore beyond an effective threshold no such row exists. The same proof applies to columns using $\alpha^{-1}$ and exchanging $a,b$. Taking the maximum over the finitely many ratios and positions yields a threshold for each fixed $k$. Every sufficiently large collision has at least three nontrivial packets at each vertex, and thus at least $3k$ distinct primes in the common LCM. This conclusion concerns actual common-LCM realizations, not arbitrary product equations.

The strength extends to growth. Without the two-packet assumption the rational number $L_{ij}L_{il}/x^2$ has reduced denominator at most $s^2$. It approximates the irrational number $\beta/C_i^2$ within $K/x$, for a constant depending on the fixed ratio and indices. Its degree is at most $d$. The elementary Liouville estimate (evaluate an integral minimal polynomial at the rational approximant, then bound its derivative on a bounded neighborhood) gives an approximation error at least $c s^{-2d}$. Hence $s\geq c' x^{1/(2d)}$. Choose the two largest packets. Since $s=r_i$ times the product of the remaining $k-2$ packets, the third largest is at least $c''x^{1/(2d(k-2))}$. These constants are positive and effective. The column argument is identical. This neither excludes dense transport nor provides a bound on all collision heights.

## 3. Exact length-seven threshold

Enumerating the period 60 yields 12 redundancy values and 22 ratios above one. For every ratio, each side, each vertex and every pair of opposite positions, the replay isolates the positive seventh root in a rational interval, bounds the quadratic value $\beta$ away from the nearest integer by $\delta>0$, and bounds its approximation error by $K/x$.

For clarity, on either side write $c,d'$ for the positive ratio coefficients (row $b,a$, column $a,b$), $\gamma$ for the corresponding slope, and $g,h$ for a rational interval containing $\gamma$. Set $B=(k-1)(1+h)$, $U_j=\max_{\theta\in[g,h]}|c A_i-d'A_j\theta|$, and $V_j=|d'A_j|$. The triangle inequality gives the explicit error bound $K/x$ for $x\geq1$, with

$$
K=C_i^2[B(V_jU_l+V_lU_j)+B^2V_jV_l].
$$

Rational interval multiplication gives a certified lower distance $\delta$ of the entire limiting quadratic interval from any integer. The entry cutoff $\lceil K/\delta\rceil+1$ makes the error smaller than $\delta$. The maximum over all 6468 cells is 8628410999001186. Hence a length-seven collision with $n+1$ at least that integer must have at least 21 nontrivial packets, and all 14 entries have at least three distinct prime factors. This is a cutoff for the sparse-transport alternative only; no exhaustive search to this height is claimed.

## 4. Local-solvability barrier

The preceding global obstruction is not a congruence-only result. Indeed, all redundancy classes are locally soluble even with exact finite local valuations.

Fix a prime $p$, a residue $r$ modulo $L_k$, and put $u=v_p(L_k)$. Choose $i$ with $r+i\equiv0\pmod{p^u}$, possible since $p^u\leq k-1$ (when $u=0$ any index suffices). On the chart $t=-i+p^{u+1}z$, the other factors have valuations $v_p(j-i)\leq u$; for positive integer starts in this chart the chosen factor has larger valuation. The valuation formula for redundancy, locally periodic modulo $p^u$, gives $v_p(D(r))=v_p(A_i)$. Thus

$$
\frac{P(-i+p^{u+1}z)}{D(r)p^{u+1}}
=\frac{A_i}{D(r)}z\prod_{j\ne i}(1+p^{u+1}z/(j-i))
$$

is a polynomial over the p-adic integers reducing to a nonzero linear map modulo $p$. Hensel digit lifting makes it a bijection on the p-adic integers. Consequently the normalized LCM polynomial $P(t)/D(r)$ on this chart attains every target in $p^{u+1}\mathbb Z_p$.

For any two prescribed redundancy residues choose the same nonzero local target of sufficiently high valuation at every prime. For any finite set of primes and any finite precision, choose the corresponding residue lifts and combine them by CRT, including all primes of $L_k$. Positive representatives can be chosen arbitrarily large and disjoint (and their quotient can approximate $\alpha$ to any fixed positive tolerance). Their LCMs agree to the prescribed finite precision and have equal exact valuations at the selected primes, by taking precision above the target valuations. This establishes a precise limitation on modular sieves imposing only the redundancy classes and LCM equality at a fixed finite family of primes/precisions: no pair of classes is locally impossible. It does not rule out sieves using height bounds, additional global constraints, or descent on an arithmetic curve.

## 5. Replay and next obligation

The full local verification source, SHA-256 3c0765f47a03103565ed8e3936d36207dea9781788483bd7e69e7ae9d6a0865a, produced output SHA-256 7e4b0ff267f4440f19f285a51ffd546b7a1b469264aebd28242abf68697acdbc. It passed 6468 rational cutoff cells, 360 prime lifts across all 60 length-seven residue classes, 1605 disjoint CRT pairs of increasing redundancy values (congruence-only fixtures, not LCM collisions), and 196 genuine equal-LCM overlap controls with 1846 nontrivial packet lifts. The independent-of-input mathematical proof, not those fixtures, establishes the infinite implication. The compact exact cutoff replay below is also executed on CHAD. No claim of independent specialist verification is made.

The direct remaining obstruction is dense transport, where every row and column has at least three growing packets. The present result eliminates sparse supports beyond explicit heights and establishes that modular tests alone cannot remove all branches. It does not solve length seven or the general conjecture. The next research target is a compatibility constraint involving multiple occupied destinations at once, rather than additional isolated congruences.

verify.py SHA-256: 9f1380b0b13f5583e2b50f406e9d1344c1b539471ce86ac9011ac6fd0832a847.

replay.txt SHA-256: 4726bd28c2a5052c537d307a8271b64520694e95f93c33fc809be7e7aee7e93f.

```python
from math import lcm,prod,factorial
from fractions import Fraction as F
from itertools import combinations
k=7
L=lcm(*range(1,k))
Ds={prod(range(n+1,n+k+1))//lcm(*range(n+1,n+k+1)) for n in range(L)}
ratios=sorted({F(b,a) for a in Ds for b in Ds if b>a})
A=[(-1)**i*factorial(i)*factorial(k-1-i) for i in range(k)]
C=[lcm(*range(1,max(i,k-1-i)+1)) for i in range(k)]
cells=0;N=0
for R in ratios:
    a,b=R.denominator,R.numerator;lo,hi=F(1),F(max(2,R))
    for _ in range(192):
        mid=(lo+hi)/2
        if mid**k<R:lo=mid
        else:hi=mid
    assert lo**k<R<hi**k
    for side in (0,1):
        g,h=(lo,hi) if side==0 else (1/hi,1/lo)
        c,d=(b,a) if side==0 else (a,b)
        B=(k-1)*(1+h)
        for i in range(k):
            for j,t in combinations(range(k),2):
                l1,u1=sorted((c*A[i]-d*A[j]*g,c*A[i]-d*A[j]*h))
                l2,u2=sorted((c*A[i]-d*A[t]*g,c*A[i]-d*A[t]*h))
                vals=[C[i]**2*x*y for x in (l1,u1) for y in (l2,u2)]
                mn,mx=min(vals),max(vals);f=mn.numerator//mn.denominator
                assert f<mn<=mx<f+1
                delta=min(mn-f,f+1-mx)
                dj,dt=abs(d*A[j]),abs(d*A[t])
                U1=max(abs(l1),abs(u1));U2=max(abs(l2),abs(u2))
                K=C[i]**2*(B*(dj*U2+dt*U1)+B*B*dj*dt)
                q=K/delta;cutoff=-(-q.numerator//q.denominator)+1
                assert K/cutoff<delta
                N=max(N,cutoff);cells+=1
assert (len(Ds),len(ratios),cells,N)==(12,22,6468,8628410999001186)
print('PASS',len(Ds),'redundancies',len(ratios),'ratios',cells,'cells; cutoff',N)
```

Observed output:

```text
PASS 12 redundancies 22 ratios 6468 cells; cutoff 8628410999001186
```
