# Structural Proof-Seeking (SPS)

<p class="page-deck">Discover the mathematical structure that makes a conclusion demonstrable.</p>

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
