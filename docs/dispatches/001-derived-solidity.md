# From ordinary to derived solidity

<p class="home-kicker">Research Dispatch 001 · 28 November 2026 · Condensed mathematics</p>

<p class="page-deck">Grand Challenge Labs formalizes a substantial comparison in Clausen–Scholze mathematics, establishing it in every homological degree for genuine free solid condensed abelian groups.</p>

![Three strands of the proof: descent, analytic calculations and finite-type resolution](../assets/dispatches/cm5-spine.svg)

**The result is a formal reconstruction of known mathematics, not a newly discovered theorem.** The exact Lean comparison has passed native verification and is integrated into protected main. Independent mathematical certification and source-semantic adjudication remain open.

## Making topology available to algebra

A convergent sequence is more than a list of numbers. It has a relationship with its limit. If we forget that relationship when passing to algebra, the algebra may no longer describe the phenomenon we care about.

Condensed mathematics, developed by Dustin Clausen and Peter Scholze, addresses this difficulty by describing spaces through compatible observations made by compact test spaces. Solid abelian groups supply a further universal mapping property in this setting.

GCL had already reconstructed the ordinary mapping property for the genuine free solid integer-coefficient objects. But a map is only the beginning of a homological story: extensions, obstructions and their higher relationships also matter. An equality of ordinary mapping groups does not automatically settle these higher degrees.

## What changed

Let $F_T$ denote the ordinary free condensed abelian group on a profinite space $T$, and $G_T$ its genuine free solid counterpart. There is a specified solidification map $F_T\to G_T$.

The formal result establishes that precomposition with this very map, shifted by any integer $n$, gives a bijection

$$
\mathrm{Hom}_{D}(G_T[n],G_S)\longrightarrow
\mathrm{Hom}_{D}(F_T[n],G_S).
$$

This holds for every profinite $S,T$, in the pinned condensed integer-module derived category. The higher Ext groups on both sides vanish. The result neither replaces the canonical map with an arbitrary isomorphism nor asserts that the solidification map itself is invertible.

## Why the proof is substantial

Three routes converge. First, a Stonean presentation gives a Čech resolution: the relations among points with the same image, then relations among those relations. Exactness and a simultaneous induction on the successive kernels establish higher Ext vanishing on the ordinary free side.

Second, the genuine solid object is identified with a product of integers using locally constant integral functions. Its higher Ext is controlled through the exact sequence joining products of integers, reals and circles. Compact observations into the real product fit in contractible boxes; locally constant integral observations of compact circle products factor through finite coordinate sets. The comparison is transported through actual resolutions, not assumed to survive passage to infinity.

Third, the analytic argument needs a natural finite-type Breen–Deligne resolution. GCL reconstructed this through stable homology, finite-generation arguments, Schanuel comparison and pseudocoherence, ultimately constructing one coherent infinite resolution rather than unrelated finite truncations.

<div class="dispatch-evidence">
<div class="dispatch-stats">
<div class="dispatch-stat"><strong>327</strong><span>Transitive GCL Lean source modules</span></div>
<div class="dispatch-stat"><strong>043</strong><span>Final numbered reconstruction</span></div>
<div class="dispatch-stat"><strong>All</strong><span>Integer shifts</span></div>
<div class="dispatch-stat"><strong>0</strong><span>Additional axioms in endpoint closure</span></div>
</div>
</div>

The value of such a reconstruction is not simply a green compiler run. It is the explicit mathematical machinery made available for reuse and scrutiny. Arguments compressed in a research lecture become precise constructions with inspectable interfaces and dependencies.

## What comes next

The precise comparison is now unconditional in Lean. Its concordance with the published derived-solidity criterion is under separate specialist review; independent certification has not been issued. The general theorem characterizing solid complexes, a separate internal derived biduality equivalence and the Liquid Tensor-class capstone are not claimed.

**Later work.** The [biduality argument](https://github.com/grandchallenge/MATH-PROGRAMME/blob/054a6fe7a4604f8d468cf9a3c82415505d487228/research/cmdg/CM5_R0_CANONICAL_DERIVED_BIDUALITY_047.md) addresses specific objects. The [research roadmap](../CM_ROADMAP.md) records the subsequent connective results, the historical Liquid Tensor Experiment and the proposed analytic-ring capstone. These later steps have their own evidence.

**Continue reading:** [Derived mathematics for the perplexed](derived-mathematics-for-the-perplexed.md) develops the argument from ordinary maps to all-degree Ext. [Evidence and verification](001-evidence.md) identifies the exact theorem, source, proof environment and reviews.

[All research dispatches](index.md)
