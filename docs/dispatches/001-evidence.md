# Dispatch 001 · Evidence and verification

<p class="page-deck">An exact record of what has been checked, what the check supports, and what remains to be adjudicated.</p>

## What to verify

Take two profinite spaces $S$ and $T$. The test is whether restriction along the canonical map from the free object on $T$ to its solidification gives a bijection on maps into the free solid object on $S$, for every integer shift. An abstract bijection of the two sets would leave this question unanswered.

**First check.** In the [mathematical explanation](derived-mathematics-for-the-perplexed.md#2-the-actual-canonical-map), set the shift to zero. In the source below, follow the [definition of `comparisonAtShift`](https://github.com/grandchallenge/MATH-PROGRAMME/blob/054a6fe7a4604f8d468cf9a3c82415505d487228/fixtures/formal/CMDG-NAT-CONCORDANCE-001/CMDGCondensedCM4P3DerivedCM5R0Comparison.lean) and identify precomposition with the same canonical map. This checks the direction of the comparison before inspecting the higher-degree proof.

## Formal statement

In the pinned integer-coefficient condensed-module category, the following declarations are unconditional:

```lean
theorem canonicalUnit_atShift
    (S T : Profinite.{u}) (n : ℤ) :
    Function.Bijective (comparisonAtShift S T n)

theorem genuineSolidSource_extPositive_zero_unconditional
    (T S : Profinite.{u}) (q : ℕ)
    (e : Abelian.Ext (underivedObject T) (underivedObject S) (q+1)) :
    e = 0
```

The first compares the actual shifted canonical solidification map on morphisms into the actual free solid target. The second states positive Ext vanishing for genuine solid source and target. The earlier free-source vanishing theorem is `freeProfinite_extPositive_genuineSolid_zero`.

## Exact identities

| Item | Evidence |
| --- | --- |
| Candidate | [PR #3866](https://github.com/grandchallenge/MATH-PROGRAMME/pull/3866), head `f1f37bd9f2e8351ed2570d64020c57362ca5e345` |
| Protected merge | [c04f7705d76abc8775662466677138a387596f3a](https://github.com/grandchallenge/MATH-PROGRAMME/commit/c04f7705d76abc8775662466677138a387596f3a) |
| Endpoint | [CanonicalUnitUnconditional.lean](https://github.com/grandchallenge/MATH-PROGRAMME/blob/c04f7705d76abc8775662466677138a387596f3a/fixtures/formal/CMDG-NAT-CONCORDANCE-001/CMDGCondensedCM4P3DerivedCM5R0CanonicalUnitUnconditional.lean) |
| Endpoint SHA-256 | `6c4e0cf3eb4bb917898777e635e312593ef6035d847572c07a694151c4baef62` |
| Native formal replay | [Run 46143875744, job 140975649739](https://github.com/grandchallenge/MATH-PROGRAMME/actions/runs/46143875744/job/140975649739), success |
| Toolchain | Lean 4.33.0-rc1; Mathlib `79d0395a1825a6264ad5d269e35e60537518955e` |
| Axiom closure | `propext`, `Classical.choice`, `Quot.sound`; no `sorryAx` |
| Transitive source manifest | 327 CMDG modules including endpoint, plus toolchain and manifest; sorted SHA-256 and repository-relative path lines, digest `21a682db299b5dd20433e85e869891711faf183a4be9e70088921f5435a6ee3a` |

## Source and proof spine

Peter Scholze, [Lectures on Condensed Mathematics](https://people.mpim-bonn.mpg.de/scholze/Condensed.pdf), May 2026, Definition 5.1(iii), Remark 5.3, Proposition 5.7. The source PDF was reacquired and matched the recorded digest `d422561285f3025a53ee71a497d350fc89afaefe28053de78e2255b2d521c69d` (802,829 bytes).

The source criterion uses global derived Hom. The all-integer-shift comparison detects its cohomology, subject to the exact source/formal category, object and canonical-arrow correspondence. This author-side interpretation is not an independent source-semantic disposition.

Read the versioned mathematical reconstructions in the [protected research record](https://github.com/grandchallenge/MATH-PROGRAMME/tree/c04f7705d76abc8775662466677138a387596f3a/research/cmdg): 012 (Čech acyclicity), 027 (genuine solid product), 035–038 (real and circle transfer), 039–043 (resolution construction and unconditional endpoint). The import closure is not itself a certified semantic dependency graph.

## Review boundary

- [MATHFORGE #644](https://github.com/grandchallenge/MATHFORGE/issues/644): independent source-semantic concordance.
- [MATHCERT #375](https://github.com/grandchallenge/MATHCERT/issues/375): independent mathematical certification.
- Both issues were open on 28 November 2026. Neither native CI nor protected merge substitutes for these dispositions.

The non-required delegated-review shadow check [46143876066](https://github.com/grandchallenge/MATH-PROGRAMME/actions/runs/46143876066) failed because the candidate specialist class was unresolved or mixed (Lean changes with research Markdown). The formal lane passed; no independent approval is inferred from merge. No protection change or review bypass is claimed.

This dispatch alone does not establish a new theorem of condensed mathematics, general solid-complex characterization, a separately formalized internal derived biduality equivalence, arbitrary coefficients, upstream acceptance, Liquid Tensor completion or production semantic graph certification.

[The story](001-derived-solidity.md) · [The mathematics](derived-mathematics-for-the-perplexed.md) · [Dispatch index](index.md)
