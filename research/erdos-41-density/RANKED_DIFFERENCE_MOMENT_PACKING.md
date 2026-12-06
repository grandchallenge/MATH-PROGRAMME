# Erdős #41: prefix-shifted ranked differences and a mixed cubic packing inequality

**Status (2026-12-02):** finite necessary inequalities proved below; no claim of novelty, density dip or certification. The principal inequalities now have kernel proofs; see Section 5. Successor to the exact coupled-gap audit on [#2792](https://github.com/grandchallenge/MATH-PROGRAMME/issues/2792#issuecomment-7345954848), within the existing multiscale docket [#2622](https://github.com/grandchallenge/MATH-PROGRAMME/issues/2622). Protected source baseline bd6fab9ccbe0dd1ad0e41138bb925135ccf61f5b. Related admitted notes: [cubic shadows](ADDITIVE_SHADOW_MOMENTS.md), [cross-scale moments](CROSS_SCALE_SHADOW_MOMENTS.md), [coupled gap constraints](COUPLED_GAP_HYPERGRAPH_FORCING.md).

## 1. Ranked difference moment theorem

Let P and the nonempty finite blocks Z_i be pairwise disjoint subsets of one repetition-permitted integer B3 set. Assume P is nonempty. Translate the entire carrier by minus min(P), so P has minimum zero, size n and mean mu. Write k_i for the size of Z_i, L_i for its diameter, and choose integers r_i with 0 <= r_i < k_i. With each block listed increasingly as z_{i,j}, retain the positively oriented differences of index separation at most r_i.

$$
s_i=r_i k_i-\frac{r_i(r_i+1)}2,
\qquad S=\sum_i s_i.
$$

All retained differences are distinct, even across blocks: B2 follows from B3 by padding with a common summand, and equal positive differences give equal pair sums. Further, the map (p,d) to p+d on P times the union of retained differences is injective. Indeed, equality p+x-y=p'+u-v implies p+x+v=p'+u+y. Disjointness forces p=p', then B2 and positive orientation give x=u and y=v. All nS outputs are positive integers.

They also avoid T(P)=P+P-P: equality p+x-y=a+b-c implies p+x+c=a+b+y, where the unique non-P entries must be equal, contrary to x>y. Thus if h_j is the j-th positive integer outside T(P), the following refined and elementary inequalities hold:

$$
\boxed{
\sum_{j=1}^{nS}h_j
\le n\sum_i\frac{r_i(r_i+1)}2 L_i+nS\mu.
}
$$

$$
\boxed{
S(nS+1-2\mu)\le\sum_i r_i(r_i+1)L_i.
}
$$

**Proof.** For each separation h within a block the sum of differences is the sum of its last h elements minus the sum of its first h elements (overlapping entries cancel). It is at most h L_i. Sum over h=1,...,r_i, then over i. The sum of the nS distinct positive outputs is exactly n times the retained difference sum plus nS mu, and at least the sum of the first nS positive holes outside T(P). The holes are at least 1,2,...,nS. Divide the resulting elementary inequality by n and multiply by two. This proves both claims without any assumption about relative block positions or mixing. Empty rank selections give zero on both sides.

The first inequality uses actual prefix shadow exclusions, not merely a numerical lower bound. Each signed output is charged once across all blocks, even if the blocks have different scales. No recentering of T(Z_i) is used.

## 2. Single-block consequence and strict comparison

For one block Z of k>=2 points, diameter L and chosen r in [1,k-1], put s=r k-r(r+1)/2. Then

$$
L\ge \frac{s(ns+1-2\mu)}{r(r+1)}.
$$

This is a family of necessary bounds, not an exact extremal formula. Maximize over integer r, and retain the stronger hole version when useful. For P={0,1} and r=1 the positive holes are 3,4,..., so the refined inequality gives L >= k^2-1, the previous nonlocal gap bound. The source of cubic scaling is n times a ranked reservoir of future differences, not simply the cubic shadow of Z alone.

For families with k tending to infinity and mu=o(n k^2), choose integers r tending to infinity with r/k tending to zero and mu/(n r k) tending to zero. Such r exist, e.g. by rounding up the larger of sqrt(k) and sqrt(mu/n), then clipping for finitely many initial k; under the hypothesis both are o(k). The displayed elementary bound yields

$$
L\ge (1-o(1)) n k^2.
$$

This is a mixed-order lower bound; the assumption on mean is essential and need not hold for comparable-sized critical blocks. It improves the leading coefficient 1/2 of the direct positive-difference range count when the prefix is sufficiently short. It does not improve the unconditional B3 exponent.

Concrete finite comparison (not an extremizer): the genuine greedy B3 carrier
0,1,4,13,32,71,124,218,375,572,744,1208,1556,2441,3097,4047
has prefix P={0,1,4,13}, n=4, mu=9/2, and twelve remaining elements. With r=3, s=30, the ranked bound is L>=280. The separate cubic-shadow bound for Z is L>=803/3, the direct positive mixed count gives L>=250, and the previous adjacent-pair bound gives L>=143. The ranked inequality is strictly stronger than these three particular bounds on this genuine fixture. Its actual span is 4015; no optimality claim.

## 3. Multiscale boundary

For common prefix P the simultaneous bound depends on actual rank parameters, diameters and occupancies. It can be evaluated for any finite collection of disjoint windows; a later window cannot duplicate an already charged output. But no contradiction follows merely from the existence of order-N^(1/3) populations at geometrically increasing scales.

For example the following explicit scalar relaxation satisfies the elementary ranked inequality for *every* permitted rank vector. Fix n and choose k_i>=2 and diameters L_i with

$$
\sum_i \frac{k_i^2}{L_i}\le\frac1{n+1}.
$$

Write B=sum_i r_i(r_i+1)L_i. Cauchy gives S^2 <= (sum_i r_i^2 L_i)(sum_i k_i^2/L_i) <= B/(n+1). Since S is a nonnegative integer and mu>=0, S(nS+1-2mu) <= (n+1)S^2 <= B. Geometric diameters L_i=8^i M and populations k_i=2^i K (i>=0, K>=2) give sum k_i^2/L_i=2K^2/M. Taking M>=2(n+1)K^2 meets the condition even for arbitrarily many blocks, with positive critical normalized population K/M^(1/3). This is a countermodel to contradiction by the elementary scalar ranked inequalities with a fixed prefix, not a construction of a B3 carrier. It does not test the sharper hole condition, changing-prefix coupling or all other existing constraints.

**Next obligation:** use changing actual prefixes and their hole sets, or another location-sensitive mechanism, to force incompatibility between these rank reservoirs. The fixed-prefix scalar relaxation shows why summing the displayed inequalities alone cannot settle the infinite density problem. Erdős #41 remains OPEN.

## 4. Replay and scope

Companion standard-library test: tests/test_erdos41_ranked_difference_moment.py. It enumerates genuine small B3 carriers and disjoint block assignments, checks exact signed-image cardinality, prefix-shadow exclusion and both moment inequalities, and checks a non-B3 hostile carrier, the strict comparison and the scalar relaxation. Finite checks corroborate but do not replace the preceding universal proof.

## 5. Formalization reconciliation (2026-12-03 UTC)

The same existing [MovingPrefixTransport.lean](MovingPrefixTransport.lean) checks the rank count, telescoping identity and upper moment, distinct retained pairs and common-prefix image, and the actual hole-weighted estimate. `ranked_count`, `rank_telescope`, `ranked_sum_upper`, `multiblock_ranked_bound`, and `multiblock_hole_bound` give the cleared-denominator forms of Sections 1–2. `hole_weighted_moment` also verifies that the ordered positive hole list contains at least the required nS entries.

`short_prefix_epsilon` constructs the admissible rank r=floor(k/q)-1 for each integer q>=3 when k>=q(q+1). If m=sum(P) and 4q^2 m <= n^2 k^2, it proves

$$
q^3 L \ge (q-1)^2(q-2) n k^2.
$$

This is an explicit quantitative version of the coefficient tending to one under the short-prefix hypothesis; the real little-o notation is a written translation of the exact integer theorem. The geometric scalar relaxation is kernel-checked directly in `geometric_scalar_relaxation` for arbitrary finite admissible rank vectors, with the specified geometric population and diameter recurrences. The more general weighted Cauchy sufficient condition preceding that example remains a written auxiliary proof. The illustrative finite strict comparison retains its existing regression evidence.

For the exact source digest, compiler replay and complete 125-declaration axiom audit, see Section 6 of [Moving-prefix transport](MOVING_PREFIX_TRANSPORT.md). These are bounded formalization results of already admitted research, not a solution to Erdős #41 or a certification claim.

## 6. Real statement reconciliation (2026-12-03 UTC)

[MovingPrefixBridge.lean](MovingPrefixBridge.lean) supersedes the remaining written-bridge qualifications in Section 5. `short_prefix_real_eventual` proves the eventual epsilon statement for every positive real epsilon from the eventual growth and vanishing normalized prefix-sum hypotheses. `weighted_scalar_sufficient` proves the general weighted Cauchy sufficient criterion for arbitrary finite indexed real rank, population and positive diameter data with integer retained count S, without assuming geometric scales. `strict_comparison_arithmetic` checks the exact numeric comparison in Section 2; the concrete carrier's B3 property retains the existing finite regression test, not a separately kernel-checked carrier proof.

For exact source and audit identities and the new registration in the existing native replay lane registry, see Section 7 of [Moving-prefix transport](MOVING_PREFIX_TRANSPORT.md). No new research or certification claim.
