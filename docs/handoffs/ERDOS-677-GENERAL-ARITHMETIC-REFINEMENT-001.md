# General arithmetic refinement and effective multiplicity ceilings

**Status:** non-certifying mathematical research candidate, 17 December 2026. Bounded continuation of the [three-block theorem](https://github.com/grandchallenge/MATH-PROGRAMME/pull/4382) and its [degree-deficit investigation](https://github.com/grandchallenge/MATH-PROGRAMME/pull/4382#issuecomment-7800433192). The predecessor merged at c92a111c574e62e4ba94ca075d24a58e21489165. No new pair-collision exclusion, priority claim or mathematical certification.

## 1. Question and scope

How much arithmetic structure must be present if several distinct intervals of positive consecutive integers share an LCM? The object studied here is multiplicity, not the disjoint-pair question in Erdős #677. Additional intervals may overlap. We obtain a general degree/refinement dichotomy under stated hypotheses, exact finite application checks for lengths 2 through 13, and unconditional all-height multiplicity bounds of three for length six and six for length seven. The latter bounds are necessary ceilings, not existence claims or optimality claims.

## 2. General formulation and redundancy

Fix a length $n\ge2$ and let $F(t)=\prod_{a=0}^{n-1}(t+a)$. Suppose k distinct positive starting points $X_i$ have a common LCM M. Set $X=X_1$, taking the smallest start first. Put $d_i=F(X_i)/M$, $r_i=d_i/d_1$, and let $\alpha_i=r_i^{1/n}$ denote the positive roots. Write $m=k-1$, $L=n^m$ and $K=\mathbb Q(\alpha_2,\ldots,\alpha_k)$. The redundancy values are distinct because F is strictly increasing on positive integers.

Let P be the LCM of 1 through n-1. Redundancy is periodic modulo P. At a prime p, write $N_e$ for the number of multiples of $p^e$ in the block. The valuation of the redundancy is the sum of $N_e-1$ over e with $N_e>0$. Powers larger than n-1 contribute zero; the other counts are periodic modulo P. This proves exact finite coverage by a period scan. In particular only primes below n occur in redundancy values.

Assign each maximal prime power of M to one attaining entry in each block, choosing arbitrarily in ties. Group them into pairwise coprime packets indexed by all k owner offsets. Their product is M. For a fixed first offset a, the product of the L packets in that row equals $(X+a)/c_a$, where the positive integer cofactor $c_a$ divides P. Indeed, if an entry does not own a prime power that occurs in it, the owner of that prime in the same block is another entry divisible by that power, so the power divides their nonzero offset difference. Every packet is positive, with empty packets set to one. Finally,

$$
X_i^n\le F(X_i)\le (X_i+n-1)^n.
$$

The product equations imply $X_i=\alpha_i X+O(1)$ with explicit bound $(n-1)\max(1,\alpha_i)$ on the absolute error. This is uniform over a fixed redundancy pattern.

## 3. Full-degree refinement theorem

**Theorem A.** If the limiting radical field has degree $[K:\mathbb Q]=L$, then for every positive epsilon, effectively and uniformly for sufficiently large hypothetical solutions of the fixed common-LCM pattern, every owner packet W satisfies

$$
X^{1/L-\epsilon}<W<X^{1/L+\epsilon}.
$$

There are n to the power k cells. For sufficiently large X every cell is nontrivial, so at least that many distinct primes divide M. Relative to any coarser owner assignment, each existing packet splits into all possible new-owner subpackets. The conclusion is conditional on the actual existence of the blocks; it does not construct them.

Proof. For any target cell in the first row a, use local variable $z=X+a$. Fix a positive integer h and set

$$
N=L(h-1)+Lm(n-1)/2+1,\quad d=N-h.
$$

These are integers, since either n is odd or L is even. The normal-form polynomial space in z and the m other ordinates, of total degree at most d and individual ordinate degrees below n, has dimension

$$
L(d+1)-Lm(n-1)/2=(L-1)N+1.
$$

Indeed d is at least m(n-1), and the number of possible z powers for an ordinate monomial of degree s is d-s+1. At each of the other L-1 owner tuples in this row, expand the m ordinate roots as truncated rational series in z to precision N, satisfying $F(Y_i)=r_i F(z-a)$ and starting at the corresponding simple integral grid root. The coefficient recursion is unique because the derivative of F at every root is nonzero. Vanishing of the first N coefficients of H on each omitted branch imposes at most N homogeneous rational linear conditions. The dimension identity gives a nonzero H with integer coefficients.

The highest homogeneous part of H evaluated at the vector $(1,\alpha_2,\ldots,\alpha_k)$ is nonzero: the L monomials in the radicals with individual degrees below n span K and hence are independent under the degree hypothesis. In a fixed total degree the z power is uniquely determined by the ordinate monomial. The explicit slope error from Section 2 gives effective nonvanishing of H at sufficiently large solutions, and $|H|\le A X^d$ there, for an effectively computable positive A. For example one can bound the leading value below using rational algebraic-number arithmetic or a cleared algebraic norm, and the lower-degree and slope errors above by sums of absolute coefficients.

Here is the full prime-power lifting argument, including exceptional primes. Let D clear all the branch coefficients and the ratios, and let J be the LCM of the absolute derivatives of F at its n roots. For any prime power $p^e$ in an omitted packet let $a_p=v_p(D)$ and $b_p=v_p(J)$. When $e>a_p+b_p$, the truncated branches at z are p-integral and differ from their root values by elements of valuation at least $e-a_p$. The polynomial residual in each branch equation vanishes through degree N-1, with denominators dividing the nth power of D. Its valuation is at least $Ne-na_p$. The divided difference of F between the actual ordinate and its truncated branch is congruent to the root derivative modulo $p^{e-a_p}$, so it has the exact derivative valuation, at most $b_p$. Each actual ordinate differs from its branch by an element of valuation at least $Ne-na_p-b_p$. Evaluation of H on the branches has valuation at least $Ne-da_p$, since its denominators divide the dth power of D. Subtracting branch evaluation from actual evaluation uses integral polynomial divided differences, giving the following lower bound:

```text
v_p(H(actual)) >= Ne - max(d*a_p, n*a_p+b_p).
```

For smaller e use integrality directly. Both regimes are covered by the constant $C=(DJ)^{N+d+n}$. The Nth power of every omitted packet divides CH. Their product is pairwise coprime and its value before taking Nth powers is at least $X/(P W)$. Nonvanishing and the magnitude bound give

$$
W^N\ge X^h/(P^N C A).
$$

As h increases, h/N tends to 1/L. Applying the lower bound to all the other L-1 packets in the row, whose product including W is at most X+n-1, gives a matching upper exponent approaching 1/L. Choosing h and then increasing the effective height absorbs the fixed constants into any prescribed positive epsilon. There are finitely many cells and redundancy patterns at fixed n, so the bounds can be made uniform. No numerical packet-growth cutoff is computed here.

## 4. Degree-deficit theorem and effective ceilings

**Theorem B.** Suppose the fiber product of the k covers $F(t_i)=d_i T$ over the common T-line is geometrically irreducible. If $[K:\mathbb Q]<L$, all positive integer solutions of the product-ratio equations have effectively bounded X, whether or not they have a common LCM. A sufficient, finite-testable irreducibility condition is that the scaled covers have pairwise disjoint finite branch loci.

For the sufficient condition, take their Galois closures over the complex T-line. Their branch loci are contained in the roots of the scaled critical-value polynomial and infinity. Each new closure intersects the compositum of the others in a Galois cover unramified at every finite point. Riemann-Hurwitz precludes any nontrivial cover of the projective line branched only at infinity. Thus the closures are linearly disjoint by induction, and the fiber product has the full generic degree n to the power k over the T-line. It has degree L over the first-coordinate line. The polynomial coordinate ring, free over the first-coordinate polynomial ring by monic reduction, embeds into that generic field; this also proves normal-form independence and geometric irreducibility. Repeated critical values within a single cover do not invalidate the separation argument.

For the effective construction write $e=[K:\mathbb Q]$, with e less than L. Choose an integer d at least m(n-1) such that

$$
L(d+1)-Lm(n-1)/2>e(d+1).
$$

In the same normal-form polynomial space, now in X and the other ordinates, expand each normalized positive ordinate $u_i=X_i/X$ as a power series in $t=1/X$, starting at its limiting radical. The normalized equation is

$$
\prod_{a=0}^{n-1}(u_i+at)=r_i\prod_{a=0}^{n-1}(1+at).
$$

It has a simple root at t=0, so the coefficient recursion through degree d takes place in K. Cancel the coefficients through degree d of the normalized polynomial $t^d H(1/t,u_2/t,\ldots,u_k/t)$. This imposes at most e(d+1) rational linear equations and leaves a nonzero integer H. Its normal form is nonzero in the generic field by geometric irreducibility.

The cancellation is effective without invoking a nonconstructive asymptotic constant. Truncate each normalized ordinate at degree d. The resulting polynomial residual is divisible by the (d+1)st power of t, with coefficient sum bounded by an explicitly computable rational constant via algebraic-number interval arithmetic. For sufficiently small nonnegative t both the actual and approximate ordinates exceed half the positive limiting radical (by the slope bound and the finite coefficient sum). The derivative in the ordinate of the normalized product is then bounded below by n times that positive lower bound to the power n-1. The mean value theorem gives an explicit approximation error bounded by a rational constant times the (d+1)st power of t. Substitution into the normalized H, with coefficient-sum bounds and telescoping monomials, gives $|H(X,X_2,\ldots,X_k)|\le C'/X$ effectively for sufficiently large X. Integrality forces H=0 beyond an explicit bound. The norm of H, obtained as the determinant of multiplication by H on the normal-form basis over the first-coordinate polynomial ring, is a nonzero polynomial in X. Every such zero specializes to a root of this determinant, since evaluation at the integral tuple annihilates H. The elementary Cauchy root bound gives an effective height ceiling. This is an algorithm with finite arithmetic operations; its possibly large numerical cutoff is not evaluated in this general investigation. It is a direct Runge-style construction (see Aaron Levin, [Variations on a theme of Runge](https://jtnb.centre-mersenne.org/item/JTNB_2008__20_2_385_0/), 2008).

Define G to be the subgroup of positive rational numbers modulo nth powers generated by all redundancy ratios for the length n. The radical field of any given pattern is spanned by monomial representatives of the corresponding subgroup, so its degree is at most the order of G. This works also when n is composite: monomials in the positive radicals representing the same class differ by a positive rational factor. Under the all-pattern branch separation condition, the following is therefore an effective eventual multiplicity ceiling, with logarithm base n:

$$
\min\{|D_n|,1+\lfloor\log_n|G|\rfloor\}.
$$

Here D_n is the set of redundancy values. The trivial class-count bound holds at all heights; the degree-deficit bound is eventual unless an additional explicit all-height exclusion is proved. No claim of equality with the actual maximum is made.

## 5. Exact transfer to lengths 2 through 13

The replay enumerates D_n over one period, tests a second period as a finite control, forms G by exact modular prime-valuation vector closure, and computes the critical-value polynomial as the resultant of F(x)-T and F'(x). For every distinct ratio q greater than one in the redundancy set it checks that the critical-value polynomial and its substitution T -> qT have gcd one. All 866 tests pass. The resulting eventual ceilings are:

| Length n | Redundancies | Order of G | Eventual ceiling |
|---:|---:|---:|---:|
| 2 | 1 | 1 | 1 |
| 3 | 2 | 3 | 2 |
| 4 | 2 | 4 | 2 |
| 5 | 6 | 25 | 3 |
| 6 | 4 | 36 | 3 |
| 7 | 12 | 343 | 4 |
| 8 | 8 | 512 | 4 |
| 9 | 16 | 729 | 4 |
| 10 | 18 | 1000 | 4 |
| 11 | 48 | 14641 | 5 |
| 12 | 32 | 248832 | 6 |
| 13 | 96 | 371293 | 6 |

The branch separation computation is a finite result for these lengths, not a proof of branch separation for arbitrary n. Theorems A and B state their general algebraic hypotheses explicitly. In particular degree deficiency alone, without irreducibility, is not sufficient for the nonzero norm argument.

## 6. A stronger all-height obstruction for multiplicative rectangles

The following calculation obtains explicit limits without constructing a large Runge polynomial. If a symmetric block polynomial has degree n and leading two terms $t^n-A t^{n-2}$, put $c=A/n$. For a product ratio $b^n$, the normalized positive ordinate at large X has expansion

$$
u_b=b+c(1/b-b)X^{-2}+O(X^{-4}).
$$

This follows by substituting the first-order approximation in the normalized polynomial equation; below, all errors are bounded explicitly. If four product ratios are 1, a to the power n, b to the power n, and ab to the power n, let their integer centers be X,Y,Z,W, respectively. The integer determinant $XW-YZ$ converges to

$$
\kappa=c(a-1/a)(b-1/b).
$$

For a geometric triple take a=b, Y=Z. This is a different mechanism from packet congruences: multiplicative dependence of the radical scales cancels the leading rank-one center product, leaving an additive integer defect of bounded nonintegral size.

### Seven consecutive integers

Use integer centers at least four and $F_7(t)=t^7-14t^5+49t^3-36t$. Write $w=X^{-2}$. For any slope b from 1 through 2, put $c_b=2(1/b-b)$ and $u_0=b+c_bw$. The normalized equation is

$$
u^7-14wu^5+49w^2u^3-36w^3u=b^7(1-14w+49w^2-36w^3).
$$

Here $|c_b|\le3$. For X at least 100 the actual normalized ordinate is in [1,b], since $F_7(t)/t^7$ is positive and increasing for t at least four. Both actual and approximate ordinates lie in [0.99,2]. The derivative in u is greater than six throughout this interval for w at most 1/10000, by keeping the first positive term and bounding the two negative terms. The constant and first-order residual coefficients cancel. The absolute remaining residual is bounded by 18000 times the square of w: the second-order Taylor bound for the leading term, and the first-order bound for the w term, together with the absolute bounds for the remaining terms, give the following exact coefficient bound.

```text
21*2^5*3^2 + 70*2^4*3 + 49*2^3 + 36*2*w
 + 49*2^7 + 36*2^7*w < 18000.
```

The mean value theorem bounds the ordinate error by 3000 times the square of w. Multiplying two such approximations and subtracting the first from the other as in the determinant identity gives absolute error at most 15020w in the limiting integer defect. The bound uses 3000+4*3000+(3+3000w)^2 < 15020.

In the seven-term redundancy set every distinct ratio greater than one is at least 6/5, while the largest ratio is 60. Thus in every geometric triple or ordered multiplicative rectangle the two nontrivial slopes a,b exceed 51/50 and their product is less than 9/5. By the inequality $a/b+b/a\ge2$, the limiting determinant lies strictly between

$$
2(51/50-50/51)^2\quad\text{and}\quad 2(9/5+5/9-2).
$$

For X at least 3000 the uniform error leaves the integer determinant strictly between 63667/43350000 and 35639/50000, both inside (0,1). This is impossible. The remaining X from 4 through 2999 are exhausted exactly, since all larger centers are less than 2X (the maximum ratio 60 is below 128 and the normalized product is increasing). The replay finds no product-equation tuple for any of the four geometric triples or 49 multiplicative rectangles. Thus all 53 patterns are excluded at every height even without the LCM constraint. The four triples are (12,24,48), (36,72,144), (60,120,240), (180,360,720).

Counting subsets of the 12 redundancy values that contain none of these forbidden patterns leaves 216 triples, 410 quadruples, 316 five-element subsets, 24 six-element subsets and zero seven-element subsets. Thus **at every height a common LCM has at most six seven-term blocks**. The effective eventual ceiling of four in Section 5 is stronger for sufficiently large height, but its general numerical cutoff remains uncomputed. This result makes no claim that even three distinct blocks actually exist.

### Six consecutive integers

The redundancy set is exactly (12,24,60,120), so four distinct blocks must have ratios 1,2,5,10. Use doubled centers X, which are positive odd integers at least seven. The scaled polynomial is $F_6(t)=t^6-35t^4+259t^2-225$, whose roots are the six odd offsets from -5 through 5; it equals 64 times the block product. The two radical slopes are the positive sixth roots of 2 and 5, whose product is less than 3/2.

For any slope b in [1,3/2], take $c_b=(35/6)(1/b-b)$ and $u_0=b+c_bw$. Then $|c_b|<5$. The normalized degree-six equation has derivative greater than five between the actual and approximate ordinates, which lie in [0.99,3/2] for X at least 100. The residual coefficient bound is

```text
15*(3/2)^4*25 + 140*(3/2)^3*5 + 259*(3/2)^2
 + 225*w + 259*(3/2)^6 + 225*(3/2)^6*w < 8000.
```

Thus the ordinate error is bounded by 1600 times the square of w, and the error in the integer determinant by 6500w. Exact sixth-power comparisons place a in (1.12,1.13) and b in (1.30,1.31). For X at least 200 the uniform error leaves the determinant strictly between 703/1300 and 55889171/59212000, inside (0,1). The remaining odd doubled centers from 7 through 199 give no tuple, by exact lookup up to 399. Hence **at every height at most three six-term blocks can share one LCM**. This does not establish the existence of a triple or exclude a pair.

## 7. Evidence, limitations and disposition

The accompanying exact Python/SymPy replay checks all 866 scaled critical-polynomial gcds, the redundancy and group-order tables, 240 dimension controls, rational Taylor and derivative constants, all 53 seven-term small-height pattern searches, subset counts and the six-term finite tail. Its general theorems rely on the proofs, not finite tests of hypothetical large solutions. No independent certification or novelty investigation is asserted. No large-height five-block cutoff has been numerically evaluated; no claim of all-length branch separation or full-degree sufficiency for existence is made.

Disposition: GENERAL-REFINEMENT-DEGREE-DICHOTOMY-CANDIDATE__LENGTHS-2-13-EXACT-TRANSFER__ALL-HEIGHT-6-AND-7-MULTIPLICITY-CEILINGS__PAIR-PROBLEM-UNCHANGED. The meaningful next test, if selected, is to reduce the remaining multiplicity gap for length seven (six at all heights versus four eventually) by computing effective bounds for dependent patterns not covered by the determinant, and determine which lengths have general branch separation. Do not turn this into another attempt at solving the original pair problem without a new bridge.
