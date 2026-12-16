# Erdős #677 — ratio 12: central-line reciprocity and its realization boundary

**Status:** non-certifying mathematical research candidate. Internal logical replay, not an independent certification. No complete ratio exclusion, height bound, or novelty claim. Continuation of [PR #4310](https://github.com/grandchallenge/MATH-PROGRAMME/pull/4310), whose archival merger is 76f5dea3e5a8dbb2b407c919d0493f71312c868b. The preceding square-gap and cut derivations are in [comment 7733911314](https://github.com/grandchallenge/MATH-PROGRAMME/pull/4310#issuecomment-7733911314) and [comment 7734946451](https://github.com/grandchallenge/MATH-PROGRAMME/pull/4310#issuecomment-7734946451).

## Stakes

If the least common multiples of two disjoint seven-integer intervals agree, their prime powers must be redistributed across a seven-by-seven transport matrix. The issue is whether arithmetic relationships across that entire matrix, rather than constraints on isolated entries, force a contradiction. On the ratio-12 branch, two of seven possible squareclass cuts have already been excluded. The question here is whether additional diagonal constraints or simultaneous quadratic reciprocity force a new cut exclusion or a rank dependency. The answer obtained is a smaller profile set and a concrete boundary for the character-only method.

## Model and prior exclusions

Let $X\ge4$, $Y-X\ge7$, $F(t)=\prod_{i=-3}^3(t+i)$, $F(Y)=12F(X)$, with equal seven-term LCMs. Let $D_0=XY$ and $D_j=(X^2-j^2)(Y^2-j^2)$ for $j=1,2,3$. Their product is $12F(X)^2$. The earlier square-gap proof gives independence of $D_1,D_2,D_3$; the present internal pass checked the rational interval endpoints and all 1849 small-height pairs in that argument. Rank three therefore entails exactly one nonempty product of $D_1,D_2,D_3$ having squareclass 3. A mask encodes that product by bits 1, 2, 4.

Write $X+i=a_i U_i$ and $Y+j=b_j V_j$, stripping all factors 2, 3, 5. Every other prime power has a unique owner cell in the two blocks; $W_{ij}$ is the product of those powers, and these packets are pairwise coprime. Their row and column products are $U_i,V_j$. Let $S$ be the symmetric offset subset from the mask, $T$ its complement, $A(t)=\prod_{i\in S}(t+i)$ and $B(t)=\prod_{i\in T}(t+i)$. If $A(X)A(Y)=3z^2$, then $B(X)B(Y)$ is a square. Every crossing packet is a square. Internal packets in $S\times S$ satisfy the Jacobi constraint with numerator $B(-i)B(-j)$, and those in $T\times T$ with numerator $3A(-i)A(-j)$. All these numerators are signed 2,3,5-smooth integers. The row and column characters, together with reciprocity and the normalized product equation at each intersection, give the linear equations reproduced by the retained verifier.

Finite coverage: at each of 2,3,5 retain the common maximal exponent E, the seven entry valuation parities, and normalized units at precision k = 3,1,1 respectively. Scan E from 1 through L+1 with L = 5,2,2 respectively. At larger E the owner is unique: reduce E to L or L+1 with the same parity and retain its unit modulo the required precision. Nonowner offsets have valuation at most L-k, so all their data are unchanged. The total valuation difference and normalized-unit equation for ratio 12 persist. The three local profile sets are combined as a Cartesian product, a conservative relaxation. For a mask use the valuation/unit conditions for squareclass 3: even and unit 3 mod 8 at 2; odd and unit 1 mod 3 at 3; even and nonsquare unit at 5. Fresh independently implemented replay returns 5760 profiles for mask 5, 288 after character margins, zero after mixed reciprocity; 2688 for mask 6, zero already after character margins. For every one of the 8448 original profiles the verifier now produces a row subset with coefficient XOR zero and RHS XOR one and checks it directly. These recover both all-height exclusions as research candidates, not merely finite-height searches.

## New central-line constraints

Let $P_-=\prod_i W_{ii}$, $P_+=\prod_i W_{i,-i}$, $D=Y-X$, $H=Y+X$. The redundancy residue table implies $8\mid X$, $Y=3\bmod 6$, and $3\nmid X$. Consequently $D,H$ are odd and prime to 3. At primes greater than 5 dividing a central margin and the LCM, the root is simple, and the owner lies on the corresponding diagonal. Valuations in $F(Y)-F(X)=11F(X)$ or $F(Y)-F(-X)=13F(X)$ show that the central margin has the packet valuation plus the valuation of 11 or 13, respectively. At primes outside the LCM, direct divisibility gives the same bound. Thus

$$
D=5^{v_5(D)}11^b P_-,\qquad H=5^{v_5(H)}13^c P_+,\qquad b,c\in\{0,1\}.
$$

The symbols of 11 and 13 on the packets are added as separate binary variables. If a prime dividing a central margin is also in a central packet, the following normalization handles cancellation even at that prime. Write $F(t)=(t+i)G_i(t)$. For a cell on the difference diagonal, $G_i(Y)$ is a unit at every packet prime and $G_i(Y)-G_i(X)$ is divisible by $D$. Set $E_-=G_i(X)-G_i(Y)$. The identity yields $D/(X+i)=11+12E_-/G_i(Y)$. After division by $11^b$ the correction still vanishes modulo the packet prime power, because the margin valuation is at least the packet valuation plus b at 11. On the sum diagonal use $G_{-i}(-X)=G_i(X)$ and set $E_+=G_i(X)-G_{-i}(Y)$. Then $H/(X+i)=13+12E_+/G_{-i}(Y)$. If $R=U_i/W$, the two normalized ratios at an intersection are consequently

$$
P_-/W\equiv 11^{1-b}5^{-v_5(D)}a_iR\pmod W,\qquad
P_+/W\equiv 13^{1-c}5^{-v_5(H)}a_iR\pmod W.
$$

For a column in place of a row, replace $a_iR$ by $b_j(V_j/W)/12$. The ratio of the two normalized diagonal products at the central cell follows by cancellation. A queried Jacobi numerator is always prime to its denominator: if 11 divides D then off-diagonal packets are prime to 11 and the intersecting normalized factor has canceled 11; if 11 does not divide D the central packets are prime to 11. The analogous argument applies to 13 and H. Unqueried symbols at noncoprime primes may be assigned arbitrary bits; the relaxation is conservative.

To obtain the central signatures, retain normalized D,H units in the local profiles. At 2 and 3 they are units. At 5 their valuation cannot exceed the common maximal entry exponent E: a simple root gives valuation of the polynomial difference at least the margin valuation, while a repeated mod-5 root adds at least one to the margin valuation, and in that case the valuation of F is E+1. For large E the owner is unique at exponent E; if two centers' relevant owners match, a margin of valuation E has normalized unit equal to the sum or difference of owner units, nonzero by the valuation bound. If owners do not match, or the margin has lower valuation, the valuation and unit are preserved by the same truncation (offset differences have absolute value at most 6). Hence this extension does not discard high-valuation collisions. The bits b,c are freely branched over, rather than inferred from local residues at 11,13.

For any two lines L,K with one intersection packet W, let R,C denote their products after removing W. Evaluate the other line at every off-intersection cell as its signed offset divided by its small multiplier. Apply Jacobi reciprocity to R,C and then to R,W and C,W. With epsilon the sign character, the parity identity is

$$
\epsilon(R)\epsilon(C)+\epsilon(W)(\epsilon(R)+\epsilon(C))
=\epsilon(RW)\epsilon(CW)+\epsilon(W).
$$

At the intersection insert the normalized ratio C/R. This yields 29 additional line-pair equations: seven rows and seven columns against each central diagonal, plus the two diagonals against each other. The extra signatures and exact normalized ratio jointly reduce the surviving profiles as follows.

| Mask | Prior mixed survivors | Central signature survivors | All 29 new line-pair survivors |
|---:|---:|---:|---:|
| 1 | 120 | 60 | 60 |
| 2 | 27648 | 27648 | 27648 |
| 3 | 80 | 40 | 36 |
| 4 | 166 | 166 | 166 |
| 5 | 0 | 0 | 0 |
| 6 | 0 | 0 | 0 |
| 7 | 1216 | 1216 | 1216 |
| 0 (no cut) | 247296 | 247296 | 247296 |

Counts refer to distinct original joint parity/signature profiles, existentially over extended local data and residual bits. The verifier retains a direct contradiction certificate for every extension of each of the 60 newly rejected mask-1 and 44 mask-3 profiles. No new whole mask is eliminated.

## Realizability boundary

For each of masks 1,2,3,4,7 and no-cut mask 0, solve an expanded system containing all 1176 pairwise packet Jacobi symbols, the six numerator characters on each of 49 cells, the sixteen full line products evaluated off their incident cells, and the normalized ratios at every incident intersection. The replay constructs and directly checks an assignment with 1470 variables. Equation counts for masks 0,1,2,3,4,7 are respectively 926,1845,1845,1971,1845,1545. Every mask listed has an exact witness. Mask 0 is a relaxed no-cut model, not a collision.

There is a stronger mathematical interpretation. By quadratic reciprocity, the prescribed sign characters determine which direction of each pair symbol differs by a sign. Choose distinct primes greater than 13 in succession. The six characters can be prescribed by congruences modulo 8,3,5,11,13, and symbols against previously chosen primes by congruences modulo those primes. The Chinese remainder theorem and Dirichlet's theorem give a prime for each step. In a cut model use squares of distinct primes on crossing cells, whose symbols are trivial; in the unrestricted model use one distinct prime per cell. Thus the full packet character data can be realized by positive pairwise coprime integers. The four squareclasses in the unrestricted model can be independent: every nonempty proper subset of the four offset classes has a crossing cell with a distinct odd prime exponent, while the complete subset has small-prime class 3. This realizes rank four at the character level, not the consecutive-integer equations. It is not a counterexample to Erdős #677 or a no-go theorem for all possible reciprocity methods. It pinpoints the failure of the tested line and pair-symbol constraints to force dependence.

The next target must use the actual simultaneous integer equations or finer residue values, not merely these quadratic characters. For instance, normalized row/column product ratios are prescribed modulo the whole owner packet, and exact consecutive margins impose additive consistency across cells. The current witnesses need not satisfy either.

## Exact replay and evidence

Retained [replay source](https://github.com/grandchallenge/MATH-PROGRAMME/blob/main/experiments/erdos_proof_verification/0677/ratio12_reciprocity_replay.py.gz): gzip file blob 75f4684296ebcccaa88edd73f3db407b90b27389, SHA256 2254481b81348b043bc092577dae5f3934cfc952cb1178bc76d776406e9b1f62; uncompressed Python SHA256 a6c6aa71c089557f1d09ea851248eb04d848802059d1bedb032d3c0cad7686b4. Decompress in a scratch directory, then run python reciprocity_replay.py. Python standard library only; it regenerates all certificates, checks each XOR directly, and writes full-symbol witness assignments. The completed modular and combined replays agreed on the relevant counts and the certificate digests. Certificate JSON uncompressed SHA256:

| Evidence | Records | SHA256 |
|---|---:|---|
| mask5_all_certificates | 5760 | 7fafad9375025f5b05a18070153e09f4f60473e83cc4b5342907d455faa9c74e |
| mask6_all_certificates | 2688 | 71ccad51e5cded32873e23de9387c8ca8fe21a9b74ddb9a81399bff844da4fc7 |
| mask1_new_profile_certificates | 60 | 39701adf375ac29550b06c68f0121bbc37d6305f21ae4aec3250a81f26d96671 |
| mask3_new_profile_certificates | 44 | eff136ddd62d51d15a3c3536ed2ebb168b816d645595fb5ff31d9b817fa3b312 |

The direct unoptimized extended scan timed out at mask 2; exact left-nullspace caching completed all masks. Full evidence package was exported to the Steward (SHA256 3fa4e31e20c06468ac71274a6e864fbfdcadfa2bfefd53c71af3fa80a64bf5ba); the repository retains the exact generator and reproducible digests rather than duplicate generated data. These are noncertifying logical checks, not separate independent review. No real integer collision or all-height rank-four exclusion is claimed.

Disposition: RATIO12-TWO-CUTS-REPLAYED__CENTRAL-RECIPROCITY-104-PROFILE-EXCLUSIONS__FULL-SYMBOL-REALIZABILITY-BOUNDARY__INTEGER-REALIZATION-OPEN.
