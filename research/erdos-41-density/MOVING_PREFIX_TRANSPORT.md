# Moving-prefix signed-difference transport and uniform difference-space sparsity

**Status:** mathematical reconciliation of the [previously returned proof](https://github.com/grandchallenge/MATH-PROGRAMME/issues/2622#issuecomment-7347373974), 2026-12-02. PR [#3933](https://github.com/grandchallenge/MATH-PROGRAMME/pull/3933) is protected-merged at 1a6581dc2688379029f3b9b8666f3b29a5043239; all four admitted blobs verified on protected base 8c5232e65b90b90f0f29b8cfb6275af9927655c6. No new mathematical investigation or novelty-priority claim. The finite transport and counting results, exact rational-density exponent bounds, and digit-model limitation now have Lean kernel proofs; see Section 6 for the precise statement correspondence. No MATHCERT certification.

Let A be a repetition-permitted integer B3 set. B2 follows by padding with a common element. Every nontrivial signed word p+x-y (y distinct from both positive summands) has unique denominator y and unordered positive pair: equality rearranges to equal three-term sums; multiset equality forces denominators equal and then positive pairs equal. Such words cannot equal any member of A (by B2).

## 1. Exact collision correction, arbitrary anchor block

Let P be a nonempty finite subset of A, size n and span L. Let E be any finite collection of distinct oriented pairs (x,y) of A with x>y and d=x-y in [t,t+H], t>=1, H>=0 integers. Distinct positive differences have unique pairs by B2. Form U={p+x-y:(x,y) in E,p in P,p!=y}. All U lie in [min P+t,max P+t+H].

For each y let b_y count those pairs in E with upper endpoint x in P and denominator y. Then exactly

$$
|U|=n|E|-|\{(x,y)\in E:y\in P\}|-\sum_y\binom{b_y}{2}.
$$

Proof: after excluding cancellation p=y, representations have multiplicity at most two. Two distinct representations of the same number must have equal denominator and swapped positive summands, and both positive summands must lie in P and be retained upper endpoints paired with that denominator. Every unordered pair of distinct such upper endpoints generates exactly one duplicate. Repeated positive summand p=x is counted once. Thus (n-1)|E| <= 2(L+H+1). This holds for arbitrary P, E, translations t and overlapping endpoints.

If every x in E lies outside P, duplicate multiplicity is one and U is disjoint from T(P)=P+P-P: nontrivial signed-word uniqueness excludes any representation entirely in P, and trivial old representations give a member of A. Thus, with I=[min P+t,max P+t+H],

$$
n|E|-|\{(x,y)\in E:y\in P\}|+|T(P)\cap I|\le |I|.
$$

No separation, mixing, or aligned residue model is needed.

## 2. Actual moving-prefix transport, BOTH signs

Fix a nonempty initial finite block P0. For each distinct pair x>y>max(P0) in A, select an arbitrary finite anchor set P_xy contained in {p in A:p<y}. The sets P_xy may vary independently and include other already-used elements. All outputs p+x-y and p+y-x, over these pairs and anchors, are mutually distinct and avoid T(P0).

Proof: every word is nontrivial; its unique denominator and *larger* positive summand determine the oriented difference endpoints and sign, because p<y<x. The smaller positive summand then uniquely determines p. Both endpoints exceed max(P0), so the word is not in T(P0). This proves unique ownership even across overlapping batches, with nested or varying prefixes and no recentering.

For EVERY finite integer interval J the exact necessary capacity constraint is

$$
|T(P_0)\cap J|+\sum_{(x,y)}\bigl(|P_{xy}\cap(J-(x-y))|+|P_{xy}\cap(J+(x-y))|\bigr)\le |J|.
$$

This applies to infinite families by finite subfamilies; in each fixed J only finitely many outputs can contribute. The old shadow is charged only once, never duplicated across prefix changes. Taking J to be a singleton gives an exact forbidden-site occupancy condition; taking intervals gives simultaneous localized bounds. Unlike an envelope bound on total counts, this keeps actual anchor locations.

Special case: fixed prefix P with span L, all selected pairs in the tail above max(P), 1<=x-y<=H, H>=L. Both signs and all n anchors fit [min P-H,max P+H]; all of T(P) fits as well. The exact cubic shadow count f(n)=(n^3-n^2+2n)/2 (ADDITIVE_SHADOW_MOMENTS.md) gives

$$
2n|D_{\mathrm{tail}}\cap[1,H]|+f(n)\le L+2H+1.
$$

For an infinite B3 carrier this applies to the entire tail: a finite interval of difference values has unique representing pairs. The old cubic shadow explicitly consumes part of the same finite integer budget as far-future differences.

## 3. Conditional global dimension bound

Suppose A is an infinite B3 subset of the positive integers satisfying the hypothetical persistent lower bound A(N)>=c N^(1/3) for all sufficiently large N, c>0. Put D={x-y:x>y, x,y in A}. Choose P=A intersect [1,H], n>=c H^(1/3), L<=H-1; for H sufficiently large n-1>=c H^(1/3)/2. Apply Section 1 to all pairs of differences in [t,t+H]. Then

$$
|D\cap[t,t+H]|\le\frac{2(L+H+1)}{n-1}\le\frac{8}{c}H^{2/3}
$$

uniformly for every integer t>=1. This is a uniform local counting bound over the entire infinite difference set, not only differences of A intersect [1,H]. Also |D intersect [1,H]| >= binom(n,2) >= (c^2/4) H^(2/3), for n>=2.

Even the tail beyond H retains this exponent. The elementary triple count gives A(N)<= (18N)^(1/3)<3N^(1/3). Choose a fixed integer K>=2 with c K^(1/3)>3. The annulus (H,KH] contains at least (c K^(1/3)-3)H^(1/3) points, split into K-1 consecutive length-H intervals. Some interval contains m>=alpha H^(1/3), alpha=(c K^(1/3)-3)/(K-1)>0. Its binom(m,2) distinct positive differences lie in [1,H] and come from points strictly beyond H. For sufficiently large H, this is >=alpha^2 H^(2/3)/4. Section 2 bounds the same entire tail from above by (3H-f(n))/(2n). Thus a hypothetical persistent carrier has a globally uniform O_c(H^(2/3)) difference-set bound and a matching Omega_c(H^(2/3)) tail supply.

## 4. Exact limits

These are conditional structural restrictions, not a contradiction. Positive-density forbidden sets can avoid a uniformly sparse difference set. The uniform exponent alone cannot settle the problem: the abstract base-8 digit set with allowed digits 0,1,2,3 has 4^j members in [0,8^j), and any interval of length at most 8^j meets at most two aligned base-8 blocks of length 8^j, each having at most 4^j allowed integers. Choosing the smallest j with H+1<=8^j gives O(H^(2/3)) uniformly, while its initial counts have matching order H^(2/3). This is an exponent-only countermodel, NOT a difference set of a genuine B3 carrier and NOT a model of the stronger transport identities.

The remaining research obligation is to exploit actual coupled forbidden-site locations under the moving-prefix transport inequality, rather than infer an overlap from support sizes or a dimension estimate. No solution to Erdős #41.

## 5. Reconciled verification record

The original issue return and local text match after stripping terminal newlines. Original finite replay: CHAD capture 1430f14f83f4414a8db6dba65deea28a, script SHA256 31620657e14e0367d578133172e2d8451ad4b934ce5ee4666999ac894edd4831. The same checks are retained in the existing registered test module `tests/test_erdos41_ranked_difference_moment.py`: 1,440 genuine finite carriers, 56,544 duplicate/interval cases and corresponding external-shadow cases, 21,600 changing-prefix window checks, swapped-positive and non-B3 hostile controls. Counts are finite corroboration, not proof of an infinite statement.

Kernel source [MovingPrefixTransport.lean](MovingPrefixTransport.lean) uses Lean 4.29.1 (the existing research project's pin), Lean core only. Its explicit six-permutation B3 predicate is the repetition-permitted triple multiset uniqueness condition used above. It proves `signed_unique`, `signed_not_member`, `moving_prefix_injective` and `old_shadow_exclusion`. Local isolated SSD replay succeeded, capture 942d61f5f61a4080be85064f591aabcf, source SHA256 5cc86484b5901c186af2b340259573fa9b489b5668cd73a16e81d6cfa7ceaa16. Axiom inspection: only propext, Classical.choice and Quot.sound (the second lemma does not require Classical.choice). Two unused hypothesis warnings in signed_unique are harmless; no sorry or additional axiom. Reproduce with the pinned compiler, `lean MovingPrefixTransport.lean`. This does not formalize the finite set-cardinality formula, tail-density asymptotics or digit-model argument end to end. Those retain the written proof status.

Scope: the prior advisory material-profile refusal was an out-of-profile classification, not a failed mathematical proof or required status. Protected merge-group routing for #3933 succeeded in run 46895283265. This successor uses the existing regression route without changing policy, permissions, or workflows. Same-system logical review, not separately authenticated independent specialist certification. Erdős #41 remains open. Further research is paused per Human Steward instruction.

## 6. Formalization reconciliation (2026-12-03 UTC)

The existing [MovingPrefixTransport.lean](MovingPrefixTransport.lean) has been extended in place using Lean 4.29.1 core only. Its six-permutation B3 predicate and the original four signed-word lemmas are retained. The new finite enumerations are complete and duplicate-free where required; there is no presumed cardinality of a selected image.

| Written result | Checked declaration |
| --- | --- |
| Exact signed-image collision correction, including cancellation and unordered swapped pairs | `exact_duplicate_correction` |
| General interval inequality | `difference_interval_bound` |
| External-endpoint case, with the clipped old shadow | `external_endpoint_capacity` |
| Both signs, varying prefixes, and localized finite capacity | `moving_prefix_capacity` |
| Exact cubic shadow enumeration and membership | `shadowList_nodup`, `shadowList_count`, `shadowList_mem` |
| Tail charge for all actual difference values | `tail_capacity_exact_shadow`, `full_tail_capacity` |
| Persistent uniform global upper bound | `persistent_uniform_upper` |
| Initial and actual occupied-tail lower bounds | `persistent_initial_lower`, `persistent_tail_lower` |
| Abstract base-eight exponent countermodel | `digit_exponent_model` |

The infinite carrier is an arbitrary predicate on integers; finite intervals are enumerated exactly. The density hypothesis is expressed for positive rational c=a/b by cubing the inequality: `a^3 * H <= b^3 * (prefixSet A H).length^3` eventually. The upper bound is exactly `a^3 * D.length^3 <= (8*b)^3 * H^2`. The initial lower bound is exactly `a^6 * H^2 <= 64*b^6 * D.length^3`. The tail proof uses K=216*b^3 and C=b*(K-1), with the corresponding lower bound `a^6 * H^2 <= 64*C^6 * Dtail.length^3` eventually. This is a positive, nonoptimized lower constant. The proof constructs an occupied annular window, not a hypothetical block. The finite prefix upper bound n^3 <= 27H suffices instead of the written triple-count estimate n^3 <= 18H.

The digit example is an infinite predicate with complete finite-window enumerations. Exact initial counts at powers of eight, uniform two-block covering, and the global cubed inequalities are checked. It remains an exponent-only countermodel, not a B3 construction.

The earlier Section 5 describes the historical four-lemma checkpoint, not the current scope. The current source SHA-256 is `8ed83e09f3fa4bbbb8d1aadca905d4aace04b56efbab185db3c2b7813f9f2279`. Replay capture `5077045692c74b49bc080adf01ffea03` exited zero. An appended, temporary all-theorem axiom audit (capture `69e00710991d474d94d9e5ac03e87d52`, compiler exit zero; corrected output parser capture `95a0b911bde84f21a834f3c880af0c8f`) checked all 125 distinct theorem declarations: 124 depend only on subsets of propext, Classical.choice, Quot.sound; tail_B3 has no axioms. No sorryAx, added axiom or proof placeholder. The first audit parser missed the axiom-free diagnostic; the corrected parser verified exact declaration coverage. Audit log SHA-256 `e937c092601a8e994d26de106960832168810c97b8844f91aace6df12f097b93`.

Scope: the exact integer formulations verify the principal results without a Mathlib dependency. Conversion to arbitrary positive real constants and Landau notation is a written statement bridge, not a separately kernel-checked real-analysis development. An arbitrary positive real lower-density constant can be reduced to a smaller positive rational for the exponent conclusion. No new research or independent MATHCERT certification is claimed. Erdős #41 remains open.

## 7. Real statement reconciliation and native replay (2026-12-03 UTC)

The historical qualifications in Section 6 are superseded by [MovingPrefixBridge.lean](MovingPrefixBridge.lean), importing the unchanged 125-theorem core and the already pinned Mathlib revision 5e932f97dd25535344f80f9dd8da3aab83df0fe6. `persistent_of_real` constructs a positive rational lower-density witness from any positive real constant. `persistent_real_difference_bounds` proves the simultaneous uniform upper and initial/tail lower real-power bounds, with explicit positive constants and eventual thresholds. `real_density_exact_constants` recovers the original upper constant 8/c and initial lower constant c^2/4 without rational approximation loss. Thus the original exponent assertions hold for real density, with their quantifiers unpacked rather than left as a notation bridge. The tail constant remains positive and nonoptimized.

Core protected merge 52d7426d925b9aa4853fb6a9f899c0a5d904247e: all three candidate blobs verified. Core replay again matched the source SHA-256 from Section 6. Bridge source SHA-256 `e0435cfa30558546f6aefd885e8a9045abb899eed5826f5d376670cae0b9239e`. Local complete axiom-audit capture `09796d8f60094fa488a7cff232d4aa6a`, audit log SHA-256 `952282b9dbd7153e9fddfce176d070f3925d638318b1f3ce550d9df1778500af`: all ten bridge declarations checked with only standard Lean axioms, no placeholders. The matched dependency environment was reused read-only after the existing SSD seed reserve refused a duplicate dependency copy. No independent attestation or new mathematical discovery is claimed.

The existing formal-validation registry now selects the existing package's two explicit default Lean libraries when either theorem file or its pinned environment changes. No new workflow, runner, required context or service. Native exact-head replay and protected admission must be read back separately from local success. The existing registry's control-change full-fanout rule is retained; subsequent source-only changes select this one lane. Erdős #41 remains open.
