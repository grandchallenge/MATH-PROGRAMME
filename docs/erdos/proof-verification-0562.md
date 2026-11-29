# Erdős problem 562: how long can order be postponed?

*Bounded proof-verification record, 29 November 2026; Grand Challenge Labs.*

**Verified result:** a finite lower bound for two-colour triple Ramsey numbers, together with finite Ramsey existence for every uniformity. The original iterated-logarithm conjecture remains open in the locked source; this is not a proof of it or a MATHCERT certification.

[Original problem](https://www.erdosproblems.com/562) · [Compendium entry](https://grandchallenge.github.io/MATH-PROGRAMME/erdos/problems/0562/) · [Verification programme](../ERDOS_PROOF_VERIFICATION.md)

## The question: how much disorder can a finite system sustain?

Take a set of vertices. Colour each three-element subset red or blue, independently of the colours of all other triples. A collection of n vertices is monochromatic if *every* triple drawn from it has the same colour. It is not enough that most triples agree, or that the vertices themselves share a colour.

Write $R_3(n)$ for the least number of vertices that forces such a collection in every two-colouring. More generally $R_r(n)$ uses r-element subsets. The original problem asks whether, for each fixed $r\geq3$, the iterated logarithm taken $(r-1)$ times of $R_r(n)$ is of order n as n tends to infinity. The number of logarithms is crucial: repeated logarithms measure successive levels of exponential growth.

Our verified theorem is

$$
R_3(n)>\left\lfloor 2^{(n-1)(n-2)/12}\right\rfloor,\qquad n\geq4.
$$

It provides a concrete threshold below which disorder can survive. For instance, at n=10 the exponent is 6, so the theorem guarantees a colouring on 64 vertices in which no ten vertices have all their triples the same colour. It establishes existence, not a particular efficient search algorithm or an optimal Ramsey number.

## Why counting can establish existence

Suppose there are M vertices and n is at most M. Choose each triple's colour by an independent fair coin toss. There are $T=\binom M3$ triples overall and $k=\binom n3$ triples inside any chosen n-set.

For a particular n-set, exactly two colour patterns are forbidden: all red and all blue. The probability that this set is monochromatic is $2^{1-k}$. There are $\binom Mn$ candidate sets. Thus the expected number of monochromatic n-sets is

$$
\binom Mn\,2^{1-k}.
$$

If this expectation is strictly less than one, some colouring must have no monochromatic n-set. Otherwise every colouring would have at least one, and the average would be at least one. The events for different n-sets overlap; the argument does not require them to be independent.

For $M^{12}\leq2^{(n-1)(n-2)}$ and $n\geq4$, the elementary estimate $\binom Mn\leq M^n$ and the identity $6k=n(n-1)(n-2)$ imply

$$
(2M^n)^{12}\leq 2^{12+6k}<2^{12k}.
$$

The last strict inequality uses $k\geq4$. Hence $2\binom Mn<2^k$. This is exactly the condition above. When M is smaller than n, the conclusion holds for the simpler reason that there are no n-element subsets.

Lean checks this argument by counting finite Boolean vectors and the masks specifying the forbidden patterns. There is no unverified probabilistic oracle. The strictness is essential: on three vertices every colouring of triples already contains a monochromatic three-set. The corresponding expectation is exactly one, so replacing the strict condition with a weak inequality is false.

## The other direction: why Ramsey numbers exist at all

A lower bound would not suffice if the minimum defining a Ramsey number were taken over an empty set. The formal proof also establishes that some finite bound exists for every uniformity and target size.

The key is an induction that reduces the size of an edge. For zero-element edges there is only the empty set, so the assertion is immediate. Suppose we already have finite Ramsey bounds for r-element edges. Choose a vertex x and consider r-element subsets of a large reserve of other vertices. Colour each such subset by the colour it acquires when x is added to it. The induction hypothesis allows us to retain a large reserve on which all these enlarged edges have one fixed colour. Give x that colour as its label.

Repeat on the smaller reserve. Each new vertex receives a label, with enough vertices retained for the next step. Every (r+1)-element edge in the selected vertices has a vertex whose label equals the edge's colour: take its earliest selected vertex. The rest of the edge lies in the reserve chosen when that vertex was labelled.

Select 2n vertices this way. At least n have the same label by the pigeonhole principle. Every (r+1)-element edge within those n vertices must have that label's colour. Thus a monochromatic set exists in every sufficiently large finite colouring. The proof needs no infinite Ramsey theorem, and the reserve is guaranteed to remain large enough by induction rather than by an assumption about randomness.

## What the lower bound does and does not settle

There is a considerable gap between a singly exponential lower bound in the square of n and the growth conjectured for triple Ramsey numbers. Taking two logarithms of the displayed lower-bound expression gives a quantity growing like the logarithm of n, not like n. Our result is therefore a verified part of the lower-bound mechanism, not a resolution of the asymptotic question. No matching upper bound or stronger double-exponential lower bound is established here.

## Exact evidence and reproducibility

| Evidence | Verified scope |
| --- | --- |
| [Locked provider statement](https://github.com/google-deepmind/formal-conjectures/blob/85f863718beeec7b58a3a1926ee92e3472bc2020/FormalConjectures/ErdosProblems/562.lean) | Original conjecture and provider definition; not an imported proof of the conjecture |
| [Phase B finite-colouring proof](https://github.com/grandchallenge/MATH-PROGRAMME/pull/3821) | Counting masks, strict inequality, integer root bound |
| [Phase C integrated proof](https://github.com/grandchallenge/MATH-PROGRAMME/blob/f1dac6c72bb86d27e8cb31e456ed43ef8f7c1aca/experiments/erdos_proof_verification/0562/Erdos562Ramsey.lean) | Finite Ramsey existence, exact real floor, provider-shaped unconditional lower bound |
| [Native protected replay](https://github.com/grandchallenge/MATH-PROGRAMME/actions/runs/46260724711/job/141339674965) | All 40 audited declarations, standard axioms only; false strict-count example rejected |
| [Protected custody](https://github.com/grandchallenge/MATH-PROGRAMME/pull/3894) | Exact source, theorem-type, manifest, return and replay identities |

The kernel replay uses Lean 4.29.1 and Mathlib revision `5e932f97dd25535344f80f9dd8da3aab83df0fe6`. The original provider's definition body is preserved, with compatibility changes to imports and module headers; the original Lean 4.27.0 environment was not replayed. The integrated theorem `Erdos562.unconditional_floor_lower` uses only the standard axioms `propext`, `Classical.choice` and `Quot.sound`, with no `sorryAx`. The actual native job checked its exact type and source hash. The local frozen evidence check is `python3 ci/erdos_pv_0562_formal_replay.py`; add `--native` after provisioning the pinned dependencies to execute the Lean replay and negative control. The registered `erdos-pv-0562-ramsey` lane performs this check in protected CI.

The complete [evidence directory](https://github.com/grandchallenge/MATH-PROGRAMME/tree/main/governance/erdos_proof_verification/evidence/0562) retains the author and separately scoped critical review under the same accountable operator, not independent human certification. The remaining mathematical question is the original iterated-logarithm asymptotic, and exact original-provider-environment replay remains unclaimed. The bounded verification result must not be promoted to either an original-conjecture solution or MATHCERT.
