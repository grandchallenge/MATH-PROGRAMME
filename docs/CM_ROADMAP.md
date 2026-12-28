# Condensed Mathematics — research roadmap

A sequence can have total weight zero at every finite stage and still cost more than any fixed budget. Give $N$ points weight one each and put weight $-N$ on the remaining tail. The total is zero. The sum of absolute weights is $2N$.

This example separates two questions that guide the research. **Which constructions preserve the algebraic relations?** And **can we preserve those relations at a cost that stays bounded as we refine the observations?**

| Start here | What to look for |
| --- | --- |
| [The convergent sequence](CONDENSED_MATHEMATICS_FOR_THE_PERPLEXED.md) | How the same dots distinguish topologies and carry a measure |
| [The CM4 theorem](CMDG_CM4.md) | Why values on point masses determine the relevant maps even for an infinite space |
| [The derived comparison](dispatches/derived-mathematics-for-the-perplexed.md) | Why knowing ordinary maps leaves a question about extensions |
| [The proof guide](CMDG_CM4_RESEARCH_GUIDE.md) | Recover three weights by hand and follow the argument into Lean |

**Established here.** GCL has formal proofs for the integer CM4 theorem and the connective comparisons through CM-023 under the recorded size conventions. These use classical mathematics. The finite calculation above only tests the cost of one family.

**Open here.** The unrestricted comparison and quantitative liquid estimates require separate arguments. The historical Liquid Tensor Experiment has a community formalization. Reconstructing its statement in this project and proving the broader analytic-ring theorem are distinct goals.

## How to read the record

**Record:** CM-ROADMAP-001, version 1.0. **Status:** maintained execution plan under existing CM authority; not a new charter, proof certificate, or expansion of programme authority.

[Council approved this strategy within existing CM authority on 26 December 2026](https://github.com/grandchallenge/MATH-PROGRAMME/issues/4384#issuecomment-8087823834). The [review findings](https://github.com/grandchallenge/MATH-PROGRAMME/issues/4384#issuecomment-8087819898) specify the tests for each research route.

**State baseline:** 26 December 2026, protected [97d17214](https://github.com/grandchallenge/MATH-PROGRAMME/commit/97d17214b57a07fcf28d4da12115526a4ef1e3f0). The [machine-readable milestone ledger](https://github.com/grandchallenge/MATH-PROGRAMME/blob/main/research/cm/CM_MILESTONES.json) records exact evidence and pending transitions; it is a dated snapshot, not live CI.

## Mission and boundaries

CM reconstructs condensed, solid and liquid objects, their derived interactions and analytic geometry using the existing pinned Lean project. The Steward's [2 December direction, #3924](https://github.com/grandchallenge/MATH-PROGRAMME/issues/3924), separates this mathematical lane from CMDG's dependency-architecture mission. The [CMDG charter](https://github.com/grandchallenge/MATH-PROGRAMME/blob/main/CMDG_CHARTER.md) and C04/C05 restrictions remain binding. CM results may supply CMDG inputs without automatically enlarging its certification obligations.

The [CM5 source-selection intake](https://github.com/grandchallenge/MATHFORGE/issues/657) records the 29 November directive: the historical Liquid Tensor Experiment (LTE) is a mandatory intermediate target on the proposed capstone route to Theorem 6.5, printed p.35, Scholze's May 2026 *Lectures on Analytic Geometry*. These are distinct targets. The source-concordance intake and [MATHCERT #375](https://github.com/grandchallenge/MATHCERT/issues/375) retain their own dispositions. This plan neither certifies those theorems nor settles source-semantic review. Beyond that capstone, geometry and applications are proposed directions, not additional mandatory completion conditions.

## Architecture

| Track | Mathematical destination | Relationship |
| --- | --- | --- |
| F — Foundations | Condensed sets, modules, site/presentation concordance | Common trunk |
| S — Solid algebra | Free-solid objects, abelian category, reflection, Ext, derived interactions | Integer-coefficient development |
| U — Unrestricted derived | Unbounded equivalence, reflection, symmetric monoidal closed algebra | Extend S; not blanket prerequisite for L |
| L — Liquid analysis | Bounded measure systems, uniform estimates, controlled resolutions, LTE | Parallel quantitative lane |
| A — Analytic rings | Source-concordant derived complete modules and Theorem 6.5 | Join actually needed U/L interfaces |
| G — Geometry | Analytic descent, higher categories and examples | Exploratory beyond capstone |

Dependencies are planning prerequisites, not certified semantic/proof-graph edges. Alternative proof routes require explicit scope/evidence reconciliation. CM-024 onward are proposed packet IDs, not historical charter stages CM0–CM5.

## F and S — foundation and present frontier

CM0–CM3 and C05 supply the governed definitions, discrete/underlying adjunction, Cartesian closedness and abelian/homological structure at the recorded presentation and coefficient boundaries. CM4 proves integer module-level solidity of genuine free-solid profinite objects by a Point-functional route. Bypassed source-proof auxiliaries are not thereby proved. The separate R0 development establishes canonical derived comparisons and biduality for its specific objects. See [CM4](CMDG_CM4.md), [research guide](CMDG_CM4_RESEARCH_GUIDE.md) and the ledger.

| Milestone | Mathematical result | Evidence at baseline |
| --- | --- | --- |
| CM-001–010, solid lane | Actual reflector, ambient abelian closure, projectives, all-degree Ext comparison | Protected records |
| CM-011 | Bounded derived essential-image equivalence | Protected |
| CM-012–017 | Tensor localization, relative acyclicity, model/refinement and ambient flat tensor descent | Protected |
| CM-018 | Connective symmetric monoidal coherence | Protected |
| CM-019 | Connective reflection and exact fully faithful inclusion | Protected |
| CM-020 | Intrinsic connective image: solid homology; exact internal Hom out of projectives | Protected, PR #4373 |
| CM-021 | Derived tensor–Hom for degree-zero projective sources | Protected, PR #4375 |
| CM-022 | General connective monoidal closedness by right adjoints and homotopy descent | Protected, [PR #4394](https://github.com/grandchallenge/MATH-PROGRAMME/pull/4394) |
| CM-023 | Mixed ambient-to-solid mapping law | Protected, [PR #4396](https://github.com/grandchallenge/MATH-PROGRAMME/pull/4396) |

CM-021 through CM-023 are protected. Independent certification remains separate. Connective means homological degrees at least zero, equivalently cohomological degrees at most zero; arbitrary amplitude in that direction is permitted.

## U — remove the homological bound

| Proposed packet | Exact objective and acceptance test |
| --- | --- |
| CM-024 | Prove exact coproduct and sequential reconstruction interfaces in both actual derived categories. Construct the telescope from the coproduct shift map and identify it naturally with the original complex for its good bounded-above truncations. Verify preservation by the actual inclusion. |
| CM-025 | Prove unrestricted exact inclusion fully faithful with essential image all ambient complexes having solid homology. Lift compatible truncated systems; account for maps out of telescopes by exact Hom sequences, including derived-limit terms. Use shifted connective comparisons and target truncation orthogonality; degreewise agreement alone is insufficient. |
| CM-026 | Construct unbounded K-projective or justified homotopically projective replacements with actual quasi-isomorphisms. Test against every acyclic target; prove relevant closure under coproducts, shifts and cones. Construct tensor-acyclic models separately; termwise projective is not unbounded K-projectivity. |
| CM-027 | Construct unrestricted derived solidification, identify its left-derived meaning and verify adjunction to actual inclusion, invertible counit, unit criterion and localization. |
| CM-028 | Construct signed integer-graded direct-sum tensor totalization with infinite diagonals; prove acyclicity, representative independence, associator/unit/Koszul coherence and strong symmetric monoidality of reflection. |
| CM-029 | Construct unrestricted derived internal Hom and natural tensor–Hom adjunction; justify actual representability or signed product totalization and infinite-degree conditions. |
| CM-030 | Compare with CM-018–023, including connective truncation of unrestricted mapping objects. Audit endpoints, scope, source concordance and regressions. |

[![In degree two the first two truncations have zero cohomology. From the third row on they retain the cohomology of X in degree two.](assets/cm/truncations.png)](assets/cm/truncations.png)

**Follow a single degree.** The arrows are the canonical maps between successive good truncations. A dot in column $j$ stands for $H^j(X)$, which may itself be zero. A printed zero marks a degree removed by truncation. In the shaded column, the maps preserve $H^2(X)$ from $\tau_{\leq 2}X$ onward. Every fixed column eventually stabilizes. No single row need retain every degree. Recovering $X$ from the entire diagram still requires the proposed homotopy colimit argument.

CM-024–025 and the resolution route CM-026 may proceed in parallel where inputs permit. The telescope goal is recovery as the homotopy colimit of good bounded-above cohomological truncations, not inverse Postnikov completeness. It is a proposed proof mechanism. Do not assume arbitrary products exact. On failure, preserve the first genuine obstruction and consider injective or accessible localization constructions.

## L — liquid mathematics, independent quantitative lane

The [R1 measure-ball tranche](https://github.com/grandchallenge/MATH-PROGRAMME/blob/main/research/cmdg/CM5_R1_LIQUID_MEASURE_BALLS_048.md) and [bounded additive algebra](https://github.com/grandchallenge/MATH-PROGRAMME/blob/main/research/cm/CM_LIQUID_BOUNDED_ADDITION_001.md) supply profinite balls, contractive finite pushforward, genuine limit objects, controlled shift and radius/budget additive estimates. A fixed ball is not a subgroup.

| Milestone | Acceptance test |
| --- | --- |
| L-02 | Actual bounded maps, radius inclusions and naturality on finite quotients and profinite limits; union and coefficient/lattice model |
| L-03 | Uniform lattice splitting estimate of Lemma 9.8; constant depends on lattice and multiplicity, not profinite set or varying budget; lift by compactness |
| L-04 | Normed Mac Lane Q (2026 source) or separately compared bounded Breen–Deligne model; signed differentials, controlled maps, homotopies and quantitative exactness with tracked constants |
| L-05 | Source-normalized analytic reduction, measure and p-Banach realization in actual condensed abelian groups; controlled vanishing with all hypotheses |
| L-06 | Historical LTE: for every allowed exponent pair, profinite source and p-Banach target, all positive Ext vanish in the specified ambient category; exact historical statement and independent source comparison |

Do not substitute real-module Ext for condensed-abelian Ext, unfiltered exactness for uniform estimates, or the historical LTE proof for Theorem 6.5. Do not assume that Mac Lane Q and Breen–Deligne complexes are norm-equivalent.

## A — analytic completion and capstone

A-01: reconstruct the analytic-ring and complete-module definitions in the source regime; exact coefficient, universe, cardinal and presentation concordance. A-02: establish the needed derived completion, base-change, tensor, internal mapping and inverse-limit comparisons with actual functors. A-03: prove each source-normalized assertion of Theorem 6.5, tracing the quantitative dependencies listed in #657 and checking its exact statement. A-04: consolidate dependency/provenance, formal replay and independent source-semantic review; submit to the existing MATHCERT route. No new certification scheme is introduced.

## G — beyond the selected capstone

Candidate directions are analytic descent and sheaves, higher categorical enhancement where required, derived analytic geometry examples, and reusable functional-analytic or mathematical-physics interfaces. Select exact targets before executing; application claims need their own validation. Neither arbitrary-ring solidity nor global cardinality concordance follows from the integer results.

## Continuity and execution

The authoritative task surface remains issue #3924 and the existing GCL queue. The ledger distinguishes mathematical development, protected admission and independent certification. A protected file is not necessarily a certified theorem. Historical packet reports remain immutable; later status belongs in the ledger.

On each material completion or change of proof route, update the affected ledger entries and this roadmap's summary if needed, in the existing protected transaction or a bounded reconciliation PR. Record exact source and candidate identities, formal endpoints, scope, evidence, remaining dependencies, and next executable action. Verify against protected main and the actual task/PR state. Mark stale or disputed evidence explicitly; do not advance status merely because a branch exists or an unrelated workflow is green.

CM-022 extends CM-021 from degree-zero projective sources to all connective solid objects. All six Lean modules and the report matched protected main after [PR #4394](https://github.com/grandchallenge/MATH-PROGRAMME/pull/4394). All 456 inherited inputs for CM-023 matched before submission. The Lean module and report matched protected main after [PR #4396](https://github.com/grandchallenge/MATH-PROGRAMME/pull/4396). This comparison requires a solid target and connective objects throughout.

### Two tests to run next

- **CM-024.** Start with a countable family of short exact sequences of solid objects. Prove that their coproduct stays exact and that the inclusion carries it to the ambient coproduct. This supplies the sums needed to build the telescope.
- **L-02.** Merge two cells of a finite partition. Enlarge the allowed budget before or after the merge. Prove the two resulting coefficient families agree, then check compatibility on every finite quotient. The triangle inequality supplies the bound. L-03 will require a uniform splitting estimate.

## Completion

The primary unrestricted-solid milestone requires actual full faithfulness and essential-image equivalence, an adjoint reflective localization, a coherent signed tensor and internal Hom, and compatibility with connective theory. The liquid milestone requires the exact historical LTE vanishing theorem. The analytic milestone requires all assertions of the source-selected Theorem 6.5, not merely that vanishing theorem. Independent source-semantic and mathematical certification obligations remain distinct from Lean checking and protected admission.

For introductory exposition, see [Condensed Mathematics for the Perplexed](CONDENSED_MATHEMATICS_FOR_THE_PERPLEXED.md). The roadmap is the programme-level map; individual research packets and protected receipts govern exact mathematical claims.
