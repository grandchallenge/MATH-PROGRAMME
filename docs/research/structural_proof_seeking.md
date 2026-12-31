# Structural Proof-Seeking (SPS)

<p class="page-deck">Discover the structure. Establish the law. Prove the consequence. Convey the understanding.</p>

**The proof establishes the truth. The understanding makes it productive.**

Structural Proof-Seeking is GCL’s canonical method of mathematical discovery.

## The canonical maxim

- **Discover the structure.** Reveal the relationships that make the problem intelligible. Which features survive a change of representation?
- **Establish the law.** Determine and justify the mathematical principle governing those relationships. What does it force, and under which assumptions?
- **Prove the consequence.** Derive the result rigorously, preserving its precise boundaries. Where does each assumption enter?
- **Convey the understanding.** Make the insight accessible, transferable and generative of further discovery. Can someone else reconstruct the argument and use it on a new question?

These questions can take us back to an earlier idea. Trying to explain a proof may expose a hidden assumption. A counterexample may reveal the structure that a conjecture missed.

## Why do odd numbers build squares?

One tile makes a square. Add three tiles and you can make a larger one. Five more complete the next square. **Before counting again, can you see why the next layer needs seven?**

<figure>
<table aria-label="A four by four square. Each cell gives the step at which its tile was placed.">
<tbody>
<tr><td style="text-align:center;background:#19344b;color:white">1</td><td style="text-align:center;background:#216560;color:white">2</td><td style="text-align:center;background:#944226;color:white">3</td><td style="text-align:center;background:#5c4686;color:white">4</td></tr>
<tr><td style="text-align:center;background:#216560;color:white">2</td><td style="text-align:center;background:#216560;color:white">2</td><td style="text-align:center;background:#944226;color:white">3</td><td style="text-align:center;background:#5c4686;color:white">4</td></tr>
<tr><td style="text-align:center;background:#944226;color:white">3</td><td style="text-align:center;background:#944226;color:white">3</td><td style="text-align:center;background:#944226;color:white">3</td><td style="text-align:center;background:#5c4686;color:white">4</td></tr>
<tr><td style="text-align:center;background:#5c4686;color:white">4</td><td style="text-align:center;background:#5c4686;color:white">4</td><td style="text-align:center;background:#5c4686;color:white">4</td><td style="text-align:center;background:#5c4686;color:white">4</td></tr>
</tbody>
</table>
<figcaption>Read from the upper left. Each number marks when a tile arrived. Follow the four 4s across the bottom and the three remaining 4s up the right edge.</figcaption>
</figure>

**Discover the structure.** Keep the old square in the upper left. The new tiles form an L. What looked like a question about a sum has become a question about a boundary.

**Establish the law.** To reach side length \(k\), add a row of \(k\) tiles and a column of \(k\) tiles. The corner belongs to both, so count it once. For every positive integer \(k\),

$$
k^2-(k-1)^2 = k+k-1 = 2k-1.
$$

**Prove the consequence.** Every tile arrives exactly once. For any positive integer \(n\), adding the layers counts the whole square. In symbols, the area added at one step becomes the old area subtracted at the next.

$$
\sum_{k=1}^{n}(2k-1)
= \sum_{k=1}^{n}\bigl(k^2-(k-1)^2\bigr)
= n^2-0^2 = n^2.
$$

**Convey the understanding.** Imagine the first square you see is already five tiles wide. How many tiles must you add to reach side eight? You can count three layers, \(11+13+15\), or subtract two areas, \(64-25\). Both give 39. The starting square matters.

This is the fundamental theorem of discrete calculus in miniature. For any real sequence \(F\) and integers \(0\le m\le n\) in its indexing interval,

$$
\sum_{k=m+1}^{n}\bigl(F(k)-F(k-1)\bigr)=F(n)-F(m).
$$

The cancellation survives even when the sequence decreases. The picture of adding tiles then needs revision. That distinction tells us which part of the argument travels.

[Try the same idea with a cube](sps_discovery_guide.md#what-changes-in-a-cube) or [test an agent's explanation](sps_agent_companion.md#test-for-transfer).

## Method and scope

**GCL Method of Structural Proof-Seeking.** Named and authorized by the Human Steward on 7 December 2026. SPS is the methodological synthesis of the existing GCL mathematics research apparatus. It is a research method, not a theorem, a new foundational system, a completeness claim, or an additional approval gate.

## Purpose and lineage

A finished proof establishes a conclusion. Finding that proof often requires discovering the representation, relations, invariants and transformation laws in which the conclusion becomes accessible. SPS treats that discovery as an explicit mathematical task, without prescribing a single architecture for every proof.

SPS consolidates the [Programme Charter](../PROGRAMME_CHARTER.md), [Architecture of Impossibility](architecture_of_impossibility.md), [Structural Capacity Calculus](../scc.md), and [research-first execution discipline](../governance/SUBSTANCE_FIRST_EXECUTION_DISCIPLINE.md). It retains their distinctions between discovery, explanation, proof, and certification. It makes no claim of historical priority for the constituent techniques.

## Research repertoire

| Principle | Mathematical obligation |
| --- | --- |
| Canonical formulation | Fix the object, quantifiers, witness class, hypotheses and relevant equivalences. |
| Obstruction localization | Identify a failing inference, missing lemma or structural restriction; distinguish failure of a route from impossibility of the target. |
| Structural decomposition | Expose dependencies and compatibility obligations, including those invisible in isolated components. |
| Invariant discovery | Establish what is preserved, covariant, monotone or bounded under actual permitted operations. |
| Enrichment–Transformation–Descent (ETD) | Find a setting in which a justified transformation law is tractable, then recover its relevant consequence in the original setting. |
| Necessary acquisition | Derive obligations forced by the target rather than a selected implementation; distinguish joint realization from separate availability. |
| Compositional reconstruction | Assemble local results with explicit overlap, compatibility, dependencies, error and resource accounting. |
| Adversarial falsification | Test precise claims, implication directions, quantifiers, boundary cases, circularity and counterexamples. |
| Verification and conveyance | Establish the result by appropriate proof or replay, preserve its claim boundary and explain the decisive move. Formal verification and certification follow existing applicable routes. |

These are tools for inquiry, not mandatory sequential stages. Construction, existence, classification, equivalence and impossibility call for different combinations. Direct proofs remain preferable when they suffice.

## Enrichment–Transformation–Descent (ETD)

> When an object resists direct simplification, enrich the mathematical setting until a tractable law of transformation becomes available. Then establish that this law descends to the original object.

A categorical model for exact descent uses a functor $E:C\to D$ and a morphism $T:E(X)\to E(Y)$. To recover a morphism in the original category, show that $T$ belongs to the image of

$$
\mathrm{Hom}_C(X,Y)\to\mathrm{Hom}_D(E(X),E(Y)).
$$

Fullness is sufficient for existence; faithfulness is sufficient for uniqueness when a lift exists. Faithfulness alone does not imply existence. Neither condition is universal: some research needs only reflection of a property, exclusion of witnesses, a certified bound, or a controlled approximation. State and prove the direction actually needed.

The obligations are fidelity to relevant source data, a tractable law in the new setting, and a justified return. For computational claims, include construction, representation, manipulation and recovery costs. A simpler expression in an exponentially large ambient space is not necessarily cheaper.

### Exact example: convolution

Let $G$ be a finite cyclic group and work over the complex numbers. For functions $f,g:G\to\mathbb C$, define

$$
(f*g)(x)=\sum_{y\in G}f(y)g(x-y).
$$

For each character $\chi$, define $\widehat f(\chi)=\sum_x f(x)\overline{\chi(x)}$. Substituting $z=x-y$ in the transform of convolution and using multiplicativity of characters gives

$$
\widehat{f*g}(\chi)=\widehat f(\chi)\widehat g(\chi).
$$

The representation turns convolution into pointwise multiplication. Character orthogonality gives the inverse transform, returning exactly to the original function space. Here the change is reversible rather than a strict enlargement. Algorithmic cost claims also need an implementation and cost model.

### Counterexample: extension is not descent

The real polynomial $x^2+1$ has roots after extending scalars to the complex numbers, but neither root is real. The inclusion of real solutions into complex solutions preserves the equation; existence in the extended solution set does not imply existence in the original set. Conversely, nonexistence in the larger solution set would imply nonexistence in the original set.

An enrichment sound for an exclusion can be unsound for existence. ETD is useful independently of the fate of any contemporary theorem motivating its extraction; a transfer theorem needs its own proof.

## The architecture of impossibility

For an obstruction, a productive pattern is to find a common setting in which every admissible target witness forces a demand, while the permitted system independently imposes a capacity ceiling. A contradiction follows only when the quantities refer to the same model, hypotheses and witness class, and the inequality survives relevant composition and error terms.

See [The Architecture of Impossibility](architecture_of_impossibility.md) for elementary proved examples and limits. [Structural Capacity Calculus](../scc.md) is a specific mathematical research programme investigating acquisition and reuse; SPS is the broader method. A large representation does not establish a large necessary acquisition cost. The ability to reveal relationships separately does not prove they can be acquired jointly under a single computational history. Nor does a compact certificate establish that acquiring it is cheap.

## Generative discovery companions

The [human discovery guide](sps_discovery_guide.md) develops concept formation, mathematical abduction, obstruction-directed representation selection, conjecture evolution, mechanism extraction, mathematical taste and comparative validation. The [research agent companion](sps_agent_companion.md) supplies operational examples, a reproducible finite fixture and a proposed matched-budget evaluation design. These companions deepen the existing repertoire; they do not prescribe a sequence, confer new authority or establish comparative superiority.

## Application

Start from the live mathematical target and actual obstruction. Choose an instrument that can change the frontier, derive or test its precise consequence, and preserve the strongest justified result including a negative one. When transferring a mechanism between domains, specify what carries over, what does not, and the bridge still owed. Analogy is not proof.

MATHFORGE normalizes statements and sources; MATHSOLVE investigates and constructs; MATHCERT alone renders mathematical certification through authorized routes; MATH-PROGRAMME coordinates and conveys the work; INTELLECT provides broader governed agentic infrastructure. SPS names the mathematical discovery method, not a new jurisdiction or lifecycle.

Use existing work packages, evidence surfaces, review and public exposition. No new forms, committees, schedules, CI jobs, mandatory universal checklist, or promotion rules arise. The method is open to revision in light of mathematical results and failures. Its name confers no novelty, correctness, certification or demonstrated superiority.

**The governing purpose remains discovery, understanding and faithful conveyance of truth.**
