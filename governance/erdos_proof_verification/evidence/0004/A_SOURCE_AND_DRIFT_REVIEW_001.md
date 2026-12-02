# Erdős #4 — source reconciliation and exact normalization scope

The protected source issue #1273 is closed with an authenticated bounded audit and review. The separate critical issue #2504 remains open with a REVISE disposition: source-semantic acceptance and a compiled conditional transfer are outstanding. Preserve both facts. The observed catalogue at `dcb11dab7ef8f64278dd11980b3c5cbc6bea4013` still records proved (2025-08-31), formal solution unformalized. The frozen provider and observed provider at `04b019a1a11dc6009ab6700eb41f5834be40fc3c` have byte-identical `Erdos4For` definition bodies. The new source removes the `answer(True)` equivalence wrapper and adds module/attribute syntax, but both versions retain the two proof placeholders. Do not replace the frozen source lock or infer a formal proof from metadata.

## Exact primary statement and a source hazard

Read the published Annals versions, Maynard, *Large gaps between primes*, 183 (2016), 915–933, Theorem 1, p. 915 (https://annals.math.princeton.edu/wp-content/uploads/annals-v183-n3-p03-p.pdf), and Ford–Green–Konyagin–Tao, *Large gaps between consecutive prime numbers*, 183 (2016), 935–974, Theorem 1, p. 936 (https://annals.math.princeton.edu/wp-content/uploads/annals-v183-n3-p04-p.pdf). The rendered pages verify the formulas. Maynard's theorem is the limsup of the gap divided by the Rankin scale evaluated at the smaller prime, equal to infinity. The printed Maynard abstract instead has inconsistent log factors; do not derive the source hypothesis from that abstract. The Ford et al. theorem supplies, for each positive R and all sufficiently large X, a composite run of length at least R times the Rankin scale at X. Its introduction explicitly identifies the unbounded-multiple result. This is corroboration, not a new sieve reconstruction.

## Ordinary exact implication

Write the Rankin scale as

$$
L(x)=\frac{\log x\,\log_2 x\,\log_4 x}{(\log_3 x)^2}.
$$

On a sufficiently large tail all four iterated logs are positive. Differentiating the logarithm of L gives

$$
\frac{L'(x)}{L(x)}=\frac{1}{x\log x}+\frac{1}{x\log x\log_2 x}+\frac{1}{x\log x\log_2 x\log_3 x\log_4 x}-\frac{2}{x\log x\log_2 x\log_3 x}.
$$

The first term dominates the negative term when the product of the second and third iterated logarithms exceeds 2. Both iterated logs tend to infinity, so the inequality holds eventually. Thus L is increasing and positive on a tail. Let q be the zero-indexed prime enumerator; q at index n is the usual one-indexed prime at n+1. The source limsup is unaffected by dropping the first index or shifting by one. For each positive C and each finite cutoff, the limsup statement yields an index beyond that cutoff with gap divided by L(q(n)) strictly greater than C. Positivity of the denominator gives the strict gap inequality. The enumerator is strictly increasing and q(n) is at least n; consequently on the tail L(q(n)) is at least L(n). Multiplication by positive C preserves the order. Natural subtraction equals real subtraction after coercion because consecutive primes are increasing. The resulting inequality holds at arbitrarily large natural indices, hence on an infinite set, and its right-hand side is precisely the frozen definition by commutativity of real multiplication. This is a conditional ordinary source-to-index proof with the published theorem as its named input; no PNT asymptotic is needed. The Rankin variant follows by choosing C=1.

## Boundary and next work

The previously unresolved primary theorem wording and direction of transfer are now checked at the source level. The earlier review's compiler/source-semantic admission requirement is not bypassed. Retain #2504 as the single existing critical route; no duplicate Solve ticket. Proposed bounded successor ERDOS-4-N1-INDEX-NORMALIZATION remains the correct scope: kernel-check finite-tail infinitude, source limsup interface, eventual monotonicity, enumerator ordering and coercion, and exact type/axioms. Global monotonicity of totalized Lean log must not be assumed. Neither the original 2016 sieve proof nor the proposed bridge has been replayed here. Role-scoped critical pass for source reconciliation only; no independent mathematical certification or MATHCERT.
