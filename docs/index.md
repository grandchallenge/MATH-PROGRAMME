---
hide:
  - navigation
  - toc
---

<div class="home-hero">
  <div class="home-hero__inner">
    <p class="home-hero__eyebrow">Grand Challenge Labs · Research in mathematics</p>
    <h1>Mathematics Programme</h1>

    <p class="home-hero__summary">Investigating difficult mathematical questions through proof, computation and formal verification. Explore the questions we pursue, the results we can support, and the obstacles that stand between a promising idea and a theorem.</p>
    <div class="home-hero__actions">
      <a class="home-action home-action--primary" href="#mathematical-developments">Mathematical developments</a>
      <a class="home-action" href="CURRENT_WORK/">Explore current research</a>
      <a class="home-action" href="domains/">Mathematical library</a>
    </div>
    <p class="home-edition"><!-- GCL_PUBLIC_FRONTIER_DATE --></p>
  </div>
</div>

## Mathematical developments

<p class="page-deck">The mathematical landscape is changing rapidly. We trace the new results to their common mathematical ideas, the exact statements that have been checked, and the consequences for existing research.</p>

<div class="home-research-grid">
<article class="home-research-card">
<p class="home-kicker">4 December · Four-dimensional topology</p>
<h3>Exotic four-spheres</h3>
<p class="home-research-status">Publisher source claim · GCL source intake only</p>
<p>The release reports exotic smooth structures on the topological four-sphere, with related results on knots, Yamabe invariants and connected sums. The supplied Lean comparison challenge has not been replayed or mathematically accepted by GCL.</p>
<p class="home-card-links"><a href="oai26/families/381/">Explore Family 381</a> · <a href="MATHEMATICAL_DEVELOPMENTS/#december-4-exotic-four-spheres">Read the analysis</a></p>
</article>
<article class="home-research-card">
<p class="home-kicker">20–21 November · Number theory</p>
<h3>The Riemann Hypothesis</h3>
<p class="home-research-status">External formal proof independently validated</p>
<p>Alpöge's proof of the classical critical-line statement has passed independent statement comparisons and several proof checkers. Clay now lists RH as Active, not Solved. GCL is reconstructing the arithmetic mechanism for human understanding.</p>
<p class="home-card-links"><a href="MILLENNIUM_PRIZE_STATUS/">Prize status</a> · <a href="domains/rh_a26_audit_explained/">GCL reconstruction</a> · <a href="https://leanprover-community.github.io/blog/posts/riemann-hypothesis/">External verification</a></p>
</article>
<article class="home-research-card">
<p class="home-kicker">24 November · Algebraic complexity</p>
<h3>A geometric cost of computation</h3>
<p class="home-research-status">Matrix exponent and arithmetic hierarchy: bounded GCL Comparator acceptance</p>
<p>Seven related manuscripts use tensor geometry to address matrix multiplication, Valiant's hierarchy, permanent and Hamiltonian cycle, Fourier and integer multiplication, and sunflowers. The square exponent 9/4, dual and rectangular declarations passed hardened replay; a separate split comparator accepted specified arithmetic hierarchy declarations on 10 December.</p>
<p class="home-card-links"><a href="oai26/families/379/">Read the mathematical analysis</a> · <a href="https://github.com/grandchallenge/MATHFORGE/actions/runs/45584629927">Replay evidence</a></p>
</article>
<article class="home-research-card">
<p class="home-kicker">25 November · Arithmetic and computation</p>
<h3>Cogentic: factoring and the limits of communication</h3>
<p class="home-research-status">Six papers source-locked; no Lean files in pinned release</p>
<p>Reported advances in integer factoring, fixed-characteristic discrete logarithms, approximate Nash equilibria, log-rank communication complexity and dense graph reconstruction. The log-rank method exposes a crucial distinction between a relaxed matrix model and exact Boolean structure.</p>
<p class="home-card-links"><a href="MATHEMATICAL_DEVELOPMENTS/#cogentic-arithmetic-communication-and-reconstruction">Read the analysis</a> · <a href="https://github.com/grandchallenge/MATHFORGE/pull/618">GCL method extraction</a></p>
</article>
<article class="home-research-card">
<p class="home-kicker">24 November · Optimization</p>
<h3>Optimization without walking the edges</h3>
<p class="home-research-status">Source claims; selected publisher formalizations</p>
<p>A strongly polynomial LP algorithm and a superpolynomial polytope-diameter construction are compatible: finding an optimum need not require traversing the edges of a feasible region.</p>
<p class="home-card-links"><a href="oai26/families/380/">Explore both claims</a></p>
</article>
<article class="home-research-card">
<p class="home-kicker">26 October · Complexity and analysis</p>
<h3>Beyond exponential search and the geometry of waves</h3>
<p class="home-research-status">Source claims; selected publisher formalizations</p>
<p>Subexponential exact SAT counting challenges ETH, not P versus NP. Euclidean local smoothing claims extend to Kakeya and Fourier restriction in specified ranges.</p>
<p class="home-card-links"><a href="oai26/families/378/">ETH</a> · <a href="oai26/families/079/">Local smoothing and Kakeya</a></p>
</article>
</div>

[Read the development dossier: the mathematical connections, verification scope and research consequences](MATHEMATICAL_DEVELOPMENTS.md).

## Current frontier

Three selected GCL investigations. Each identifies an established or bounded finding, its evidence, and the mathematical question that remains.

<!-- GCL_PUBLIC_FRONTIER -->

[Explore all twelve selected research directions](CURRENT_WORK.md).

<article class="dispatch-feature">
<div class="dispatch-feature__text">
<p class="home-kicker">A worked mathematical example · Structural Capacity Calculus</p>
<h3><a href="scc/#the-geometry-of-acquisition-what-the-outside-must-know">Why separate frequencies do not determine joint structure</a></h3>
<p>On sixteen possible inputs, two Boolean outputs can each be one four times. When the outputs share an operand, both are one twice; when their operands are independent, both are one once. The individual frequencies agree but the joint relationship differs.</p>
<p>GCL's restricted quadratic-region method recovers the exact joint counts from signed sums instead of enumerating all inputs. This identifies information sufficient for an outside computation, not a general lower bound.</p>
<p class="home-card-links"><a href="scc/#the-geometry-of-acquisition-what-the-outside-must-know">Read the derivation and inspect the proof</a></p>
</div>
<img src="assets/oai26/acquisition/01-joint-counts.svg" alt="Exact histograms on sixteen inputs: shared operand counts 10,2,2,2; independent operands 9,3,3,1" width="800" height="470">
</article>

## Foundations of inquiry

[Structural Proof-Seeking (SPS)](research/structural_proof_seeking.md) is the GCL method of discovering the structures and transformation laws that make mathematical conclusions demonstrable.

<article class="dispatch-feature">
<div class="dispatch-feature__text">
<p class="home-kicker">Foundational essay · December 2026</p>
<h3><a href="research/architecture_of_impossibility/">The Architecture of Impossibility</a></h3>
<p>What must an object possess in order to exist, and what does its governing structure permit? Explore how representation, invariance, necessity, capacity and composition expose mathematical impossibility.</p>
<p class="home-research-status">Methodological thesis · Exact elementary examples · Open research calculus</p>
<p class="home-card-links"><a href="research/architecture_of_impossibility/">Read the foundational essay</a> · <a href="domains/rh_beyond_zero_location/">RH case study</a> · <a href="scc/">Structural Capacity Calculus</a></p>
</div>
<img src="assets/impossibility/architecture.svg" alt="Separate necessity and capacity derivations converge on an incompatible comparison" width="800" height="470">
</article>

## Research dispatches

[From ordinary to derived solidity](dispatches/001-derived-solidity.md) explains the November reconstruction of a canonical mapping comparison in every homological degree. Independent review remains pending. [Read all research dispatches](dispatches/index.md).

## Mathematical compendia

<div class="home-research-grid">
<article class="home-research-card">
<p class="home-kicker">Problems and explanations</p>
<h3><a href="erdos/">Erdős Compendium — the public reference</a></h3>
<p>Explore 1,221 registered problems, their sources and reviewed explanations. The <a href="https://github.com/grandchallenge/MATH-PROGRAMME/pull/3746">problem 27 admission</a> distinguishes a published disproof from its partial formal reconstruction.</p>
<p><a href="erdos/catalogue/">Browse the catalogue</a></p>
</article>
<article class="home-research-card">
<p class="home-kicker">Sources and formal evidence</p>
<h3><a href="oai26/">OpenAI Mathematics 2026</a></h3>
<p>376 problem families and 736 current indexed manuscript paths through the pinned 4 December release. Explore the papers, their formalization scope and the distinction between replay and mathematical acceptance.</p>
<p><a href="oai26/catalogue/">Browse the families</a></p>
</article>
</div>

[Browse the complete Erdős catalogue](https://grandchallenge.github.io/MATH-PROGRAMME/erdos/catalogue/).

<!-- GCL_ERDOS_HOME_STATUS -->

## What the programme is

GCL investigates mathematical questions in number theory, combinatorics, geometry, analysis, mathematical physics and computational complexity. [How GCL studies a question](PROGRAMME_ATLAS.md) explains our research method and standards.

<a id="how-a-claim-moves"></a>

## Where to go next

- [Research and Results](SHOWCASE.md): selected findings and formal reconstructions.
- [Mathematical Estate](domains/index.md): enduring mathematical questions.
- [Documentary Library](documentaries/index.md): extended explanations.
- [Reference Library](REFERENCE_LIBRARY.md): supporting records and historical material.

## Claim boundary

Formal replay checks an exact statement and its assumptions. Finite computation checks the cases executed. Neither by itself establishes a stronger informal claim or novelty. [Read the claim boundaries](CLAIM_BOUNDARY_DOCTRINE.md).
