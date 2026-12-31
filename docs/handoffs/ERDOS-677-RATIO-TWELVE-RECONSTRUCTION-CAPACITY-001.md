# Erdős #677 — coherent reconstruction and three-block refinement

**Status:** Non-certifying research candidate, 16 December 2026. No original two-block collision or complete ratio is excluded. No novelty or independent mathematical certification is asserted. Continuation of [PR #4374](https://github.com/grandchallenge/MATH-PROGRAMME/pull/4374), merged at d502e3e1bec04a0fe2b7a40eefeb17dc32feab36, and its [coefficient-lattice investigation](https://github.com/grandchallenge/MATH-PROGRAMME/pull/4374#issuecomment-7767594140).

## 1. The question and the result

Two disjoint blocks of seven consecutive integers with the same least common multiple would have to redistribute the same maximal prime powers among their entries. The two-center transport matrix groups these powers into 49 packets. Chinese-remainder decoding gives redundant access to the centers, but does not prove that the arithmetic relationships must contradict one another. We ask whether the packet information can generate a third comparably sized center.

Write $I=\{-3,-2,\ldots,3\}$ and define the block product

$$
F(t)=t(t^2-1)(t^2-4)(t^2-9).
$$

Suppose integers X and Y satisfy $X\ge4$, $Y-X\ge7$, $F(Y)=12F(X)$, and their seven-entry LCMs coincide at M. Assign each maximal prime power of M to one attaining entry in each block. Let W be the resulting pairwise coprime packets, indexed by (i,j), so each packet divides X+i and Y+j and the product of all packets equals M.

**Theorem A (coherent reconstruction rigidity).** If X exceeds 10 to the power 20000, and Z is an integer in [4,2X] such that each entire packet divides some Z+k with k in I, then Z=X or Z=Y.

More generally, an admissible atom-level assignment places every maximal prime power of M in one Z+k, using the previously selected X and Y owners. If a distinct third center in [4,2X] exists, at least 84 triple cells must contain nontrivial packets. This is an explicit sparse-support exclusion, not a bound on the existence of the original pair.

**Theorem B (full three-block refinement).** If the third center has the same LCM M and is distinct from X and Y, then for every positive epsilon, effectively and uniformly in hypothetical sufficiently large triples,

$$
X^{1/49-\epsilon}<W_{ijk}<X^{1/49+\epsilon}.
$$

Here the triple packets are formed by assigning each maximal prime power to one attaining entry in all three blocks, keeping the original two owners. Thus, for large enough X, all 343 triple cells are occupied, every original packet splits into seven nontrivial packets, and at least 343 distinct prime factors of M are necessary. The hypotheses do not force the existence of a third center.

## 2. Redundancy and algebraic independence

Let d(t) denote F(t) divided by the seven-entry LCM. Its p-adic valuation is the sum, over powers p^e, of the number of multiples in the block minus one when that number is positive. Powers greater than six contribute zero. Consequently d(t) is periodic modulo 60. Exact enumeration gives

```text
12,24,36,48,60,72,120,144,180,240,360,720
```

There are 52 residue pairs with redundancy ratio 12, and their redundancy pairs are (12,144) or (60,720). In particular F(X)/M is 12 or 60. Assigning the maximal prime powers of M to owners in a block leaves a cofactor dividing 60 in each entry: every unassigned prime power of an entry divides a nonzero within-block difference, of absolute value at most six.

For a third center with an admissible atom assignment, M divides F(Z). Put q=F(Z)/M and s=F(Z)/F(X). For X at least 100 and Z in [4,2X], we have

$$
0<s<129,\qquad s=q/d(X).
$$

Indeed, write V(t)=F(t)/t^7. For t at least four, V increases to one and is at least 1-14/t^2. The same estimates imply Y and Z exceed X/2 and are at most 2X. The 7739 possible rational values of s are exhausted by q=1 through 129d(X)-1 for each of the two d(X) values. They are a conservative superset of realizable ratios.

Put alpha equal to the positive seventh root of 12 and beta equal to the positive seventh root of s. The ratios 12 and s are called independent when their classes in the multiplicative group of positive rationals modulo seventh powers are linearly independent over the field of seven elements. In this case the 49 monomials in alpha and beta with each exponent from zero to six are rationally independent.

Proof of this last assertion: adjoining a primitive seventh root of unity gives a degree-six cyclotomic field K. The degree of alpha over the rationals is seven by Eisenstein at three, so the degree over K is seven. The extension K(alpha)/K is cyclic, with an eigenbasis of the powers of alpha. If beta belongs to that field, its conjugates under a generator differ by seventh roots of unity, hence beta equals c times a power alpha^k with c in K. Taking the norm from K to the rationals in the seventh-power equality shows that s/12^k is a rational seventh power: sixth powers are invertible in the rational seventh-power class group. This contradicts independence. Since K(alpha) contains the roots of unity, adjoining beta gives a splitting field whose group has order seven or one; the latter has just been excluded. The extension over K therefore has degree 49, establishing the claimed independent basis.

The elementary seventh-power test in the replay checks all 7739 ratios, leaving exactly the following dependent cases:

```text
1/12, 1, 32/3, 12, 27/2, 128
```

If the third block has common LCM M, s is instead d(Z)/d(X). Its 16 nontrivial possibilities (excluding 1 and 12) are all independent. Also Z is less than 2X, since s is at most 60 whereas F(2X)/F(X) exceeds 128.

## 3. Independent ratios: sparse-support exclusion

For an admissible atom assignment let P be the set of occupied owner triples (-i,-j,-k). Suppose it contains at most 83 points. (A coherent lift of 49 entire packets gives at most 49.) The space of polynomials of total degree at most six in three variables has dimension 84. Rational interpolation therefore supplies a nonzero integer polynomial H vanishing at every point of P.

Each evaluation matrix entry is at most 3^6 in absolute value. By choosing a maximal independent square minor and using its adjugate to introduce one free column, H can be chosen with coefficient maxima at most B, where

$$
B=83!\,3^{498}.
$$

This bound also covers rank zero by a unit coordinate. Each owned prime power divides the evaluation of H at (X,Y,Z), since reduction at it gives the corresponding owner triple. Pairwise coprimality yields M dividing H(X,Y,Z). The upper bound for its absolute value is

$$
|H(X,Y,Z)|\le84B(2X)^6.
$$

For X at least 100, M is greater than X^7/120, so the upper bound is strictly below M once X exceeds 1200000B.

Nonvanishing is crucial. Let m be the degree of H and L its leading homogeneous polynomial evaluated at (1,alpha,beta). This is nonzero by the independent monomial basis. Both alpha and 60 beta are algebraic integers. Thus 60^6 L is a nonzero algebraic integer of degree at most 49. Every conjugate of that integer has absolute value at most 60^6 A, with A=84B times 3^6, since alpha and beta are below three in modulus. The norm gives

$$
|L|\ge 1/T,
$$

where T=60^6 times (60^6 A) to the power 48.

Using V in the product equations gives normalized slope errors bounded by 200/X^2 for Y/X and Z/X. In detail, both V values differ from one by at most 56/X^2; their ratio differs from one by at most 57/X^2 when X is at least 100. Taking the seventh root changes this deviation by no more than its absolute value, and both limiting slopes are below three. Telescoping monomials of degree at most six and bounding lower-degree terms gives

$$
|X^{-m}H(X,Y,Z)-L|\le 10^8 B/X.
$$

Therefore H(X,Y,Z) is nonzero once X exceeds twice 10^8 BT. The replay checks the maximum of these cutoffs, and 100, has bit length 61485 and is less than 10^20000. Divisibility and strict magnitude contradict each other. This proves the independent-ratio part of Theorem A and the sparse-support statement for all independent ratios. The construction depends on the owner assignment; bounded integer interpolation controls this dependence explicitly.

## 4. Dependent ratios: exact asymptotic descent

For s=1 or 12, strict increase of F on integers at least four yields Z=X or Y. For s=128, beta is two and the slope bound forces the integer Z-2X to be zero at large X. But V(2X) exceeds V(X), so F(2X) exceeds 128F(X). This excludes s=128.

We handle the other three ratios by exploiting the exact coupling of slopes. Let b be a limiting slope in [1/2,3], w=X^{-2}, and u the actual normalized ordinate. Its normalized product equation is

$$
u^7-14wu^5+49w^2u^3-36w^3u
=b^7(1-14w+49w^2-36w^3).
$$

The cubic truncation in w has coefficients

```text
u0 = b + c*w + d*w^2 + e*w^3
c = 2/b - 2*b
d = -5*b + 4/b + 1/b^3
e = -176*b/7 + 18/b + 6/b^3 + 8/(7*b^5)
```

Substitution cancels all terms through degree three. The coefficient magnitudes are bounded by 10,31,200; the coefficient sum of u0 is below 250. The residual is at most 10^18 w^4 for w at most 1/10000. Between the actual u and u0, the variable lies in [1/4,4]. The derivative in u exceeds 1/1000 on this interval at the stated w, since its first two terms are bounded below by the fourth power of u times (7u^2-70w), and the remaining negative term has magnitude at most 36w^3. The mean value theorem gives absolute error at most 10^21 w^4. All numerical inequalities are checked rationally in the replay.

For s=1/12 and 32/3, beta equals c/alpha with c=1 or 2 respectively. The integer YZ-cX^2 converges to

$$
2(c/\alpha^2+\alpha^2/c-2c).
$$

The error is at most 10^23/X^2 by the preceding substitution bound. Exact dyadic enclosure of alpha puts the limits strictly in (1.05,1.06) and (-3.9995,-3.9994), respectively. For X beyond the stated cutoff neither can be an integer.

For s=27/2, beta equals alpha cubed divided by two. In the 22-dimensional space of polynomials of even total degrees zero, two and four, impose vanishing of the coefficients of X^4, X^2 and X^0 in the formal expansion. There are 21 rational equations, using the basis of the degree-seven field. The exact matrix has rank 21. The primitive null vector defines the following integer polynomial (written in plain-text form to keep all coefficients exact and readable):

```text
P = 1705396788 X^4 + 607730976 X^3 Y - 514062396 X^3 Z
  + 167725458 X^2 Y^2 - 102381714 X^2 Y Z + 59205816 X^2 Z^2
  - 11021694192 X^2 - 462206151 X Y^3 + 318360036 X Y^2 Z
  - 568465596 X Y Z^2 - 37761264 X Y - 111816972 X Z^3
  + 4330660668 X Z + 51190857 Y^4 - 29602908 Y^3 Z
  - 202576992 Y^2 Z^2 + 167711910 Y^2 + 479491566 Y Z^3
  - 1947096828 Y Z - 212240024 Z^4 + 1441770864 Z^2
  - 4438208607
```

The resulting expansion is P=kappa/X^2 plus error of absolute value at most 10^36/X^4. The coefficient kappa is in the exact rational interval (36000000000,37000000000). For reproducibility, its field coordinates are

```text
kappa = 14625992257 alpha^6/42 - 314730095 alpha^5/7
      - 12403278907 alpha^4/21 - 27989844788 alpha^3/7
      - 1615468764 alpha^2 + 176383636256 alpha/21
      + 270924375024/7
```

The error bound follows by multiplying the normalized expression for P by w^2, substituting the cubic truncations and bounding the coefficient sum of the remaining powers of w. The absolute sum S of P's coefficients is below 3 times 10^11. The polynomial tail is bounded by S times 250^4 w^4. The change due to the two ordinate errors is bounded by S times 4 times 4^3 times 10^21 w^4, using telescoping of monomials. Their sum is less than 10^36 w^4. Dividing by w^2 gives the claimed error. Thus P is strictly between zero and one at the stated cutoff, contradicting integrality. This exhausts the dependent cases, proving Theorem A without any assumption on pair packet growth.

## 5. A third common LCM block forces full tensor refinement

Let s be one of the 16 independent third-block ratios and keep an arbitrary owner choice for the first two centers. Assign each maximal prime power to a third attaining entry; denote the resulting packet by W_ijk. For each X row the product of its 49 packets, times a cofactor dividing 60, is exactly X+i. We now prove the growth assertion by a multivariate version of row interpolation. This extends the mechanism of the previously reconstructed two-block packet estimate; we do not claim novelty for the general interpolation technique.

Fix a row i and target pair (j,k). Let h be any positive integer and set N=49h+246, d=N-h. Use t=X+i as local coordinate and consider polynomials of total degree at most d, with each of the Y and Z degrees at most six. Their dimension is exactly 49(d-5), equal to 48N+1. At each of the other 48 pairs (j',k') in the row, there are unique truncated rational series r(t),u(t) through precision t^N, starting at -j',-k', respectively, with

$$
F(r)=12F(t-i),\qquad F(u)=sF(t-i)
$$

modulo t^N. This follows by coefficient recursion since F' at each grid root is nonzero. Impose N linear vanishing conditions on H(t,r(t),u(t)) at each of those 48 pairs. A nonzero H with integer coefficients remains. Its top-degree homogeneous part evaluated at (1,alpha,beta) is nonzero by the independent basis; hence H(t,Y,Z) is nonzero beyond an effectively computable height and bounded in absolute value by A_h X^d for a computable constant A_h. This follows from t/X tending to one and the effective normalized slope bounds, with leading coefficient separated from zero by its algebraic norm.

Here is the exceptional-prime justification for high-order divisibility, so no coprimality hypothesis on small primes is hidden. Let D clear all the truncated series denominators and the denominator of s, and let J be the least common multiple of the absolute derivatives at the seven grid roots. For a prime power p^e assigned to an omitted triple, t and the corresponding two shifted ordinates have valuation at least e. Write a=v_p(D), b=v_p(J). If e exceeds a+b, the truncated series at t are p-integral and lie at least e-a valuation units from their constant roots. The polynomial residual F(r(t))-12F(t-i) vanishes through degree N-1 and has coefficient denominators dividing D^7, so its valuation is at least Ne-7a. The same holds for F(u(t))-sF(t-i). The divided difference of F between the actual ordinate and its truncated branch is congruent to F' at the branch root modulo p^(e-a), hence has the exact derivative valuation, at most b. Therefore the ordinate differences have valuations at least Ne-7a-b. Evaluation of H on the truncated branches has valuation at least Ne-da, since the first N coefficients vanish and denominators divide D^d. Subtracting the actual evaluation uses the ordinate differences times integral polynomials, giving

```text
v_p(H(t,Y,Z)) >= Ne - max(da,7a+b).
```

If e is at most a+b, integrality gives the weaker nonnegative valuation. Both cases are covered by multiplying by the fixed positive integer C=(DJ)^(N+d+7). Thus every omitted packet to the power N divides C H(t,Y,Z), and the omitted packets are mutually coprime. Their product is at least X/(240 W_ijk), using the row cofactor and X+i at least X/4. Taking the absolute value yields

$$
W_{ijk}^{N}\ge X^h/(240^N C A_h).
$$

This holds effectively for every h, every cell and every independent third-block ratio. As h increases, h/N tends to 1/49. Applying these lower bounds to the other 48 packets in a row gives the upper bound with exponent 1/49+epsilon, for any prescribed positive epsilon. All constants and thresholds are computable by rational coefficient recursion, finite linear algebra, algebraic norms and explicit real slope bounds; no uniform numerical full-support cutoff is claimed. Taking a finite maximum over cells and the 16 ratios establishes Theorem B. The full splitting theorem is asymptotic; the explicit 10^20000 cutoff applies only to Theorem A and sparse support.

## 6. What this does and does not prove

The transfer from arithmetic coding is precise: CRT supplies decoding, not the existence of another small word. A new small word would require an independent radical degree and a sufficiently rich owner array, or satisfy a coupled radical relation whose low-degree integer residual is impossible. In particular the coherent 49-packet model has capacity exactly two distinct positive nonconstant centers at sufficiently large hypothetical ratio-12 collisions, rather than a capacity of one. The tensor refinement law is a structural necessary condition, not a contradiction.

For a negative control, the seven genuine overlapping equal-LCM pairs below center 20004 were enumerated. Four of them (10,11), (24,25), (31,32), (38,39) have exactly two coherent positive roots between four and twice the smaller center, with the replay's deterministic owner choice. These are not disjoint ratio-12 solutions. They refute any generic rule that equal LCM and CRT alone always manufacture a third small root. They do not refute a forcing law using the special ratio 12 and disjointness.

The remaining proof debt is now specific: derive an additional independent integer reconstruction from the actual two-block constraints, or identify a different arithmetic law that forces a contradiction without that additional center. Neither follows from the results above. Do not pursue redundant decoding as if it were independent evidence or promote these results to a solution of Erdős #677.

### Reproducibility

The accompanying replay verifies the redundancy table, all 7739 ratio tests, the 16 actual-third ratios, all rational remainder bounds, the exact 21 by 22 quartic jet matrix and its null vector, coefficient enclosures, two exact sparse-grid interpolants, the tensor dimension identity on 1000 instances, 98 branch-jet controls at precision five, and the seven overlapping LCM controls. The full asymptotic theorem has the general proof above; the finite replay is not a verification of 343 large-height packets or a search for a genuine triple. It runs with Python 3 and SymPy 1.14.0. An initial symbolic implementation timed out; replacing large rational matrix work with fraction-free elimination and local series with truncated fraction arithmetic gave a complete replay. The earlier cutoff and candidate status remain distinct from certification.

Retained exact replay source: [Python (gzip)](https://github.com/grandchallenge/MATH-PROGRAMME/blob/main/experiments/erdos_proof_verification/0677/ratio12_reconstruction_replay.py.gz). Gzip blob 3f0bcf8024789d0bb63c1b84b47c582872ee6fad; gzip SHA256 211b8cf65cc80a413dbacdd5f0dc650863563920e827364442aa03158344c7ac; decompressed source SHA256 f33b3c1af4d2ab1e555c30b567b4da54033d4de724125000dec3893f61ad0481. Observed output SHA256 d147e44fac5428ad2265d05180bd4c16f25835b92094dca0e32d7001de96dcf6. Decompress in a scratch directory and run with Python 3 and SymPy 1.14.0.
