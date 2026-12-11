# Erdős #677: ratio-12 local radical descent saturation

**Status:** PROVED_ON_PAPER_UNADJUDICATED (candidate torsion and local-descent theorems, exact author-side replay; no independent specialist adjudication, novelty assertion, ratio exclusion, or resolution of #677).

Date: 2026-12-11. Continuation of [ratio-12 rank-ten certificate](ERDOS-677-RATIO-TWELVE-RANK-TEN-001.md), merged PR #4292 at ffaca3dd37c3fa88582571663ab568f6b68dac50, blob 503015a8d32fffb868f984bd56805df0f1e83397. Target [Erdős #677](https://www.erdosproblems.com/677), length seven, ratio 12. Apply SPS to collision-forced descent, rather than seek all rational points on the genus-six quotient. The substantive new candidate results are trivial rational torsion on the full septic and classification of all fixed-power descents whose valuations are forced by the local collision conditions. These do not exclude genuinely global collision-specific descents.

## 1. Exact collision conditions and geometry

Put $F(t)=\prod_{i=-3}^3(t+i)$, and let $C$ be the smooth projective plane curve $F(Y)=12F(X)$, with affine coordinates $X,Y$. Let $D$ be the quotient by $\iota(X,Y)=(-X,-Y)$, with quotient map $\pi:C\to D$. Denote their Jacobians by $J_C,J_D$.

A positive integer solution with $X\geq4$ and $Y-X\geq7$ is a ratio-12 LCM collision if and only if the redundancy factors $d(X),d(Y)$ satisfy $d(Y)=12d(X)$, where $d(t)=F(t)/\mathrm{lcm}(t-3,\ldots,t+3)$. The residue criterion is modulo 60. There are exactly 52 ordered residue pairs: 36 with defects 12 and 144, and 16 with defects 60 and 720. Every pair has $X=0$ modulo 4 and $Y=3$ modulo 6. For any prime at least seven, at most one of the seven entries is divisible by that prime, so equality of product valuations already gives equality of maximal prime powers. The large-prime transport packets are consequences of the product equation, not independent local restrictions.

The critical-value polynomial, obtained by the resultant of $F'(t)$ and $F(t)-z$, is

$$
823543z^6-8131898880z^4+5276639821824z^2-619173642240000.
$$

Its gcd with its scaling by 12 in the argument is one, also checked by the good-model computations in the pinned source. Hence the affine curve is smooth; the leading homogeneous part at infinity has simple roots. The projective septic is smooth and geometrically integral, of genus fifteen. The involution has precisely eight fixed geometric points: the origin O and the seven points at infinity, whose slopes are roots of $t^7-12$. This polynomial is Eisenstein at 3. Thus the latter form one rational closed point $H_C$ of degree seven. On D its image $H_D$ is also a single closed point of degree seven. The map is ramified at these eight points only. Riemann-Hurwitz gives genus six for D. On C the function X has order one at O and order minus one at each point at infinity; the local parameters are X at O and the inverse of X at infinity. In particular X has odd order at every ramification point. The rational base points used below are $P_0=(1,0)$ on C and its image on D.

For each of the 52 residue pairs, exact local lifts exist at 2, 3 and 5. Indeed for such a prime p let $u=\lfloor\log_p6\rfloor$ and choose a root i of F matching the center residue modulo the u-th power of p. On the chart $t=i+p^{u+1}z$, the other factors have fixed valuations. The valuation of $d(t)$ is that of $F'(i)$, since the selected factor has maximal valuation when z is a unit and all others retain their smaller valuations. It equals the valuation of the specified redundancy d by periodicity (and can be computed at the chart). The normalized polynomial $F(i+p^{u+1}z)/(dp^{u+1})$ is integral over the p-adic integers and reduces to a nonzero linear function modulo p, with derivative a unit on that ring. Hensel lifting to target one gives a unique z, necessarily a unit, on each chosen chart. The two normalized products are equal, so these choices yield the required exact local equation and equal maximal valuations. At any other good prime every integral local solution of the product equation with nonzero product is compatible with the large-prime LCM condition. There are also real solutions with arbitrarily large positive centers and the disjointness inequality. These separate local claims do not produce a global integer solution. The replay tests all residue pairs at 12 digits of precision and verifies the claimed valuations.

## 2. Full rational torsion is trivial

**Theorem.** The rational torsion subgroup of the full septic Jacobian $J_C$ is zero.

We reuse the exact good-reduction trace and Jacobian arithmetic from Thomas Julsgaard's [source repository, pinned commit a81ae3e2cba9c05200dad6be2e576f235a57fd03](https://github.com/T-Julsgaard/Erdos677/tree/a81ae3e2cba9c05200dad6be2e576f235a57fd03), also used in the preceding rank-ten handoff. The two imports are in src/verification/length_seven_curves:

- verify_677_length_seven_ratio_five_rank.py, Git blob 520737712eea1e7abf547be48e47615609bbe888.
- verify_677_length_seven_ratio_five_trace.py, Git blob 0be7ea5803a3868aedd219eb2c75f72289585804.

At good primes the Jacobian of C is isogenous to the product of the quotient Jacobian and the Prym. The trace method and Newton sums give the following exact group orders, recomputed by the verifier.

| Prime | Quotient | Prym | Full |
| --- | ---: | ---: | ---: |
| 17 | 88811768 | 334881460288 | 29741414558599069184 |
| 23 | 277081943 | 5282535413468 | 1463695176330021808324 |
| 47 | 18331788783 | 1822366354527334 | 33407235096440782688094522 |

The quotient orders at 17 and 47 have gcd one; the full orders have gcd two. Torsion injects at these odd primes of good reduction (the formal kernel over the rational p-adic field is torsion-free). Thus $J_D(\mathbb Q)$ has no torsion, and the only remaining possible nonzero rational torsion on C has order two.

Suppose T is such a class. Its pushforward to D is zero, since it is rational torsion. The pull-push relation gives $T+\iota^*T=0$, hence T is invariant under the involution.

Work over the algebraic closure. Every invariant divisor class admits an invariant representative: if a representative E has $\iota E-E=\mathrm{div}(g)$, rescale g to have norm one (its norm is constant), and apply Hilbert 90 to write $g=h/\iota h$. Replacing E by $E+\mathrm{div}(h)$ gives an invariant divisor. Such a degree-zero divisor is a pullback plus a sum of ramification points with coefficients zero or one, and the parity subset has even cardinality. Its parity subset modulo complement depends only on the invariant class. Indeed two invariant representatives differ by the divisor of a function q with $\iota q/q$ constant, necessarily plus or minus one. Invariant functions have even orders at all ramification points; anti-invariant functions are X times invariant functions and have odd orders at every ramification point. Therefore the parity class modulo complement is well defined and Galois equivariant.

Since T is rational, the parity subset is Galois invariant modulo complement. No Galois automorphism can send the subset to its complement, since it fixes O. The other seven points form one orbit, and even cardinality leaves only the empty subset or the full set. Adjusting by the divisor of X if necessary, the invariant representative therefore has even coefficients at all ramification points. It descends to a degree-zero divisor on D.

Pullback on degree-zero classes is injective in this ramified double cover. Indeed if a pullback divisor is principal with defining function q, then q is invariant or anti-invariant by the same argument. The latter case is impossible because a pullback has even ramification coefficients. Thus q is invariant and descends, so the divisor on D was already principal. The preimage class of T is now Galois fixed by injectivity and has order dividing two. It is rational and hence zero. This contradicts the assumed nonzero T and completes the theorem.

We also need the cusp class $H_D-7\pi(P_0)$ not divisible by seven in the rational Jacobian. This is a reported result of the [Julsgaard preprint](https://aixiv.online/abs/2612.03214) and its cover verifier, not a new claim of priority here. The pinned cusp arithmetic was replayed directly at prime 47: multiplication by the quotient group order divided by seven gives a nonzero class of order seven, and kills every sevenfold multiple. Since pushforward takes $H_C-7P_0$ to $H_D-7\pi(P_0)$, the full cusp class is also not seven-divisible.

## 3. The local radical saturation law

For an integer $n\geq2$, call a nonzero rational function f on C locally n-divisible if there is a fixed finite set of rational primes S containing 2, 3 and 5 such that, for each prime outside S and every affine point P over the p-adic integers satisfying the product equation with nonzero F(X) and finite nonzero f(P), the valuation of f(P) is divisible by n. One can fix any one of the 52 small-prime residue pairs: by Section 1 the separate local conditions at its small primes and at the real place are compatible, and do not restrict the choice at a prime outside S. This definition imposes a universal local implication, not a claim about all actual integer solutions.

**Theorem.** For every integer n at least two, a rational function on C is locally n-divisible if and only if

$$
f=cg^n,\qquad c\in\mathbb Q^\times,\quad g\in\mathbb Q(C)^\times.
$$

This applies to arbitrary rational functions, including ones with divisors not supported on the transport grid.

First let Q be any closed point off infinity at which f has nonzero order m. Choose a finite number field over which Q and a local parameter are defined, and a prime outside S splitting completely in its normal closure and avoiding the finitely many bad model, integrality, and leading-coefficient primes. Such primes exist by the splitting-prime case of Chebotarev. The point is then integral and smooth over the p-adic field. A local parameter of valuation one can be prescribed by the local implicit function theorem (or Hensel lifting), so that the resulting affine point P has $v_p(f(P))=m$. To justify the valuation, write f as the m-th power of the local parameter times a regular unit; at the chosen good prime its leading unit remains a unit throughout a sufficiently small residue disc. The parameter is an etale coordinate on this disc and has every sufficiently divisible integral value; good reduction at the chosen point and of this coordinate gives the disc of values divisible by p. The point can be chosen away from the finite zero sets of the product and f. This also applies to points of the transport grid where F itself vanishes, by moving off the point in its smooth local disc. The product equation implies the large-prime LCM condition there automatically. Consequently n divides m.

All finite coefficients of the divisor of f are therefore multiples of n. There is only one closed point at infinity, of degree seven, so

$$
\mathrm{div}(f)=nE+mH_C,\qquad n\deg E+7m=0
$$

for an integral rational divisor E away from infinity. If n is coprime to seven, then n divides m. Otherwise write $m=(n/7)k$, so $\deg E=-k$. The principal divisor relation, divided by $n/7$ using torsion-freeness of the full rational Jacobian, gives

$$
7[E+kP_0]+k[H_C-7P_0]=0.
$$

If k were not divisible by seven, Bezout's integer identity would force the cusp class to be seven-divisible, contrary to Section 2. Thus n divides m in this case too.

The whole divisor of f is n times a rational degree-zero divisor. Its class is rational n-torsion and hence zero. It is principal over the rationals (for a rational divisor, a one-dimensional Riemann-Roch space with the required divisor descends over the base field). Consequently f is a constant times an n-th power of a rational function, as claimed. Conversely such a function satisfies the local divisibility condition after including the primes in the constant's support in S.

**Quotient version.** For a rational function f on D, require the same local condition after evaluation on the integral lifts to C. The theorem just proved gives $\pi^*f=cg^n$. The quotient $\iota g/g$ is a constant n-th root of unity in the rational function field of the geometrically integral curve C, so is rational, hence plus or minus one. For odd n only the plus sign occurs and g descends to D. For even n, the minus sign gives $g=Xh$ for an invariant function h. Putting $U=X^2$ on D, the complete classification is

$$
f=c h^n \quad\text{or, if n is even,}\quad
f=c U^{n/2}h^n,\qquad h\in\mathbb Q(D)^\times.
$$

The additional class is precisely the original square-coordinate lift, not a new geometric cover.

## 4. Consequence and exact claim boundary

This is an all-degree, all-power classification of the specified local implication. For example, a strategy to force a collision onto a cover of the form $z^n=f(X,Y)/c$ using only local integrality, the product equation and the fixed small-prime residue conditions must first force the local valuations to be multiples of n outside a finite set of primes. If that implication holds on all the admissible local solutions, the classification shows that the cover over an algebraic closure is already split on C. On D the only additional geometric cover obtainable this way comes from the original double cover. This does not say all cyclic covers, covers over larger number fields, non-Kummer covers, or covers forced by genuinely global arithmetic restrictions are impossible. In particular it does not assume that every compatible adelic collection is realized by a rational point. An implication proved only for actual integer collisions can be strictly stronger than the universal local implication.

The transformation law is the passage from valuations at all admissible local integer points to divisibility of the global divisor, followed by exact descent through torsion and cusp indivisibility. It demonstrates why simply searching for a more elaborate product of packets that is a forced perfect power cannot yield a new rational Kummer descent by that local reasoning. A successful collision-specific proof must use a genuinely global arithmetic obligation, such as the integral gcd partition or a global magnitude constraint not implied by separate local admissibility. This result does not exclude ratio 12, and no all-height bound has been obtained. No new framework or certification is requested.

## 5. Exact author-side replay

The clean replay uses python-flint 0.9.0 in the existing isolated environment and the pinned source. Good-reduction traces and orders at three primes, cusp indivisibility, 180 Hensel lifts and 156 pair congruence checks passed. A finite parity check confirms the elementary subset argument (the proof itself uses Galois transitivity, not a computation of the Galois group). The geometric and local-divisibility arguments above are on paper; the replay is not an independent validation of the imported finite-field arithmetic or formal proof of those arguments. A broader exploratory prime scan was superseded by the three-prime certificate and the parity argument; no rank upper bound or further broad numerical search was attempted. Run the embedded verifier with arguments finite, local, and cusp, with the pinned source directory on PYTHONPATH.

verify_saturation.py SHA-256: d0780d3601ba4860c21aab5af330f93aa6066d76e964a368828106928230a990.

saturation-replay.txt SHA-256: 25f5fe15bcb502fbf27b77ca52c5cd214a39085f249aa5a1e7827dd2b5655596.

```python
"""Ratio-12 local radical descent certificate.
Uses pinned external arithmetic (see handoff). No cached projections.
Run as: verify_saturation.py finite | local | cusp
"""
from fractions import Fraction
from math import gcd,lcm,prod
from functools import reduce
import sys
from verify_677_length_seven_ratio_five_trace import (
 good_model,point_counts,jacobian_order,prym_frobenius)
from verify_677_length_seven_ratio_five_rank import cusp_class_is_indivisible
R=Fraction(12)
def F(x):return prod(range(x-3,x+4))
def vp(x,p):
 assert x!=0
 e=0
 while x%p==0:x//=p;e+=1
 return e
def defect(x):
 return F(x)//lcm(*range(x-3,x+4))
def finite():
 expected={
 17:(88811768,334881460288,29741414558599069184,
     [-17,-15,-170,-83,-3172,7884,33429,-338907,-1876004]),
 23:(277081943,5282535413468,1463695176330021808324,
     [-24,-30,-165,446,601,-32085,-145876,-12122,-2506386]),
 47:(18331788783,1822366354527334,33407235096440782688094522,
     [-23,9,70,-9575,12062,-234834,-1238834,7082921,-124679135])
 }
 orders=[]
 for p,(nd,np,nc,ts) in expected.items():
  assert good_model(p,R)
  counts=point_counts(p,R)
  assert jacobian_order(p,counts)==nd
  traces,poly=prym_frobenius(p,R)
  assert traces==ts and sum(poly)==np and nd*np==nc
  orders.append(nc)
  print('PASS prime',p,'quotient',nd,'Prym',np,'full',nc,'traces',traces,flush=True)
 assert gcd(expected[17][0],expected[47][0])==1
 assert reduce(gcd,orders)==2
 print('PASS quotient torsion bound 1; full torsion bound 2')
def cusp():
 p=47
 assert good_model(p,R)
 counts=point_counts(p,R)
 N=jacobian_order(p,counts)
 assert N==18331788783 and N%7==0
 assert cusp_class_is_indivisible(p,N,R)
 print('PASS cusp class not 7-divisible at 47; order',N)
def local():
 D={r:defect(60+r) for r in range(60)}
 assert all(D[r]==defect(120+r) for r in D)
 pairs=[(r,s) for r in D for s in D if D[s]==12*D[r]]
 from collections import Counter
 assert Counter((D[r],D[s]) for r,s in pairs)=={(12,144):36,(60,720):16}
 assert all(r%4==0 and s%6==3 for r,s in pairs)
 precision=12
 lifts={}
 for p,u in [(2,2),(3,1),(5,1)]:
  e=u+1
  for r,d in D.items():
   i=next(i for i in range(-3,4) if (r-i)%p**u==0)
   v=vp(d,p);unit=d//p**v
   def norm(z,j):
    a=F(i+p**e*z)
    assert a%p**(v+e)==0
    return (a//p**(v+e))*pow(unit,-1,p**j)%p**j
   z=0
   for j in range(1,precision+1):
    choices=[z+b*p**(j-1) for b in range(p)
              if norm(z+b*p**(j-1),j)==1]
    assert len(choices)==1
    z=choices[0]
   x=i+p**e*z
   assert (x-r)%p**u==0 and z%p!=0
   assert max(vp(x+i,p) for i in range(-3,4))==e
   assert norm(z,precision)==1
   lifts[p,r]=x
  for r,s in pairs:
   x,y=lifts[p,r],lifts[p,s]
   assert (F(y)-12*F(x))%p**(precision+e+vp(D[s],p))==0
 print('PASS 52 residue pairs; 180 Hensel lifts, 156 exact congruence pair checks')
 # Finite combinatorial check of the branch subset argument for all
 # even subsets of 8 points, origin bit 0; a 7-cycle acts on the others.
 mask=255
 def rotate(x):return (x&1)|((x&126)<<1)|((x&128)>>6)
 fixed=[]
 for x in range(256):
  if x.bit_count()%2==0 and rotate(x) in (x,mask^x):
   fixed.append(x)
 assert fixed==[0,255]
 print('PASS branch-parity control: only empty/full even subsets fixed modulo complement')
if __name__=='__main__':
 {'finite':finite,'local':local,'cusp':cusp}[sys.argv[1]]()
```

Observed output:

```text
PASS prime 17 quotient 88811768 Prym 334881460288 full 29741414558599069184 traces [-17, -15, -170, -83, -3172, 7884, 33429, -338907, -1876004]
PASS prime 23 quotient 277081943 Prym 5282535413468 full 1463695176330021808324 traces [-24, -30, -165, 446, 601, -32085, -145876, -12122, -2506386]
PASS prime 47 quotient 18331788783 Prym 1822366354527334 full 33407235096440782688094522 traces [-23, 9, 70, -9575, 12062, -234834, -1238834, 7082921, -124679135]
PASS quotient torsion bound 1; full torsion bound 2
PASS 52 residue pairs; 180 Hensel lifts, 156 exact congruence pair checks
PASS branch-parity control: only empty/full even subsets fixed modulo complement
PASS cusp class not 7-divisible at 47; order 18331788783
```
