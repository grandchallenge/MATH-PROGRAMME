# Structural Proof-Seeking: a guide to mathematical discovery

<p class="page-deck">Discover the structure. Establish the law. Prove the consequence. Convey the understanding.</p>

**Status (8 December 2026):** methodological development and classical worked examples. The [canonical SPS method](structural_proof_seeking.md) was adopted on 7 December 2026. This companion develops its generative side in response to the Steward's request for durable human and agent pedagogy. It is not a claim of novel mathematics, empirical superiority, certification, or additional governance. The [agent companion](sps_agent_companion.md) makes the same ideas operational.

## What changes in a cube?

[Start with the square](structural_proof_seeking.md#why-do-odd-numbers-build-squares). Now imagine a solid cube made of small wooden blocks. Grow a cube of side two into one of side three, keeping one corner fixed. Predict the number of new blocks before reading on.

Three new faces suggest 27 blocks. But 27 is the entire larger cube, and eight blocks are already there. Which blocks did we count more than once?

**Look along the edges.** Each pair of new faces shares an edge. Subtract the three shared edges. The far corner has now been counted three times and removed three times, so put it back once. For integer side length \(k\ge1\), the new layer contains

$$
3k^2-3k+1=k^3-(k-1)^3
$$

blocks. At side three this gives \(27-9+1=19\), exactly the missing volume.

**A second way to see it.** Extend one direction at a time. The first slab has \((k-1)^2\) blocks, the second has \(k(k-1)\), and the third has \(k^2\). These slabs never overlap. Their sum gives the same law. A change in how we build the object has removed the need to correct for double counting.

**Try a new question.** How many points in \(\{1,\ldots,n\}^d\) have largest coordinate exactly \(k\)? Assume positive integers \(d,n\) and \(1\le k\le n\).

**Check your reasoning.** There are \(k^d\) points with every coordinate at most \(k\). Remove the \((k-1)^d\) points whose coordinates are all smaller. Each point has a unique largest *value*, even when several coordinates attain it. Thus the layers partition the box and their sizes sum to \(n^d\).

Now read the graph example below. In a sequence there is one forward route between indices. On a graph there may be many. What must hold for every route to give the same total change?

## First encounter: finding what makes a puzzle soluble

Imagine a network of roads, each marked with how much higher its endpoint should be than its starting point. We want to assign heights to every town. We could guess heights one by one, but there is a better question: what happens when we travel around a closed route?

If the road signs add up to a positive climb on a journey ending where we started, no consistent heights exist. If all such journeys balance, we can assign heights by measuring from a starting town. Discovering the right relationship turns a search among guesses into a clear mathematical test.

SPS seeks this kind of insight. It asks not only whether a proposed answer is correct, but what structure makes an answer possible, necessary or impossible. Sometimes the decisive move is a new concept, sometimes a change of representation, and sometimes an exact obstruction.

## For the educated reader: seven capabilities that deepen SPS

The existing nine principles remain intact. The present development addresses the difference between recognizing the features of a good proof and reliably discovering them.

| Capability | What to do | What would count as progress |
| --- | --- | --- |
| Concept formation | Invent an object or definition which expresses a missing relationship | A useful new decomposition, law or test, not merely a renamed object |
| Mathematical abduction | Reason backwards from the target to a potentially sufficient intermediate law | A noncircular bridge whose two implications are separately justified |
| Representation selection | Choose an enrichment, quotient, localization or reduction from the observed obstruction | A justified transformation and return, with costs where relevant |
| Conjecture evolution | Use counterexamples to expose hidden assumptions or sharpen conclusions | A documented old claim, failure and revised precise claim |
| Mechanism extraction | Isolate the transferable reason a proof works | A conditional law, scope, proof and failure case; a bridge for new settings |
| Mathematical taste | Prefer consequences that explain, unify, strengthen or unlock important mathematics | A defensible choice relative to the live mathematical frontier |
| Comparative validation | Compare discovery methods at matched access and resources | Independently checked outcomes, costs and negative results |

The capabilities interact; none is a compulsory stage. Explore examples and analogies, propose concepts, work forward and backward, transform, establish, generalize and convey. A simple direct proof remains preferable to an elaborate detour when it suffices. Do not confuse creative search with permission to change the problem.

### Choosing a mathematical setting

The obstruction should motivate the transformation. Symmetry may suggest invariants or quotients; incompatible local solutions may suggest descent and cohomology; compositions may suggest operator or categorical representations; nonlinear dynamics may suggest linearization or spectral operators; singularities may suggest resolution or regularization; combinatorial sums may suggest generating functions; discrete feasibility may suggest a relaxation and dual certificate; hidden scales may suggest a filtration.

These are hypotheses about useful routes, not a mapping guaranteed to work. A relaxation that retains every source witness can prove exclusion when the relaxed problem is impossible. It cannot generally establish source existence. A quotient may destroy exactly the information needed for the conclusion. A representation may expose a law but cost more to construct than the original computation. For every route, prove the relevant transfer direction and account for total cost rather than the simplicity of the transformed formula.

### Mathematical abduction without circularity

Given hypotheses $H$ and target $T$, seek a candidate bridge $L$ such that $H$ implies $L$ and $H$ together with $L$ implies $T$. Working backwards proposes the second implication; it does not prove the first. Choosing $L=T$ merely restates the target. Choosing an impossibly strong $L$ can hide the actual obstruction. The practical goal is a bridge with an independent construction or test, ideally one usable elsewhere.

Separate exploration, conjecture, proof and certification. A counterexample to $L$ may suggest a different bridge without refuting $T$. A counterexample to the actual target calls for a corrected theorem, not a quiet change of quantifiers.

## Technical workshop: from local differences to global potentials

Prerequisites: elementary graphs, integer arithmetic, linear algebra for the optional transfer. Work in ordinary classical mathematics; all graphs in the workshop are finite, simple and undirected with an arbitrarily selected orientation for each edge. No research novelty is asserted.

**Object.** Let $G=(V,E)$ be connected. For each directed edge $uv$ choose an integer $a_{uv}$, with $a_{vu}=-a_{uv}$ when traversed backwards. A potential is an integer function $p$ on vertices with $p(v)-p(u)=a_{uv}$. We seek a necessary and sufficient condition for existence, not just a procedure that reveals individual differences.

**Naive route and smallest failure.** Every individual edge can be satisfied. On a triangle oriented cyclically, let the labels be $1,1,1$. The three equations cannot hold simultaneously: adding them gives $0=3$. Pairwise or separate feasibility is not joint feasibility. On a simple graph a triangle is the shortest cycle; a forest has no such obstruction.

**Concept and abduction.** Invent the signed circulation of a walk, the sum of its oriented edge labels. If a global potential exists, circulation on every closed walk is zero by telescoping. This is a target-forced invariant. Might zero circulation also suffice? Rather than guessing every height, construct the potential from paths.

**Theorem.** The following are equivalent:

1. An integer potential realizing every edge label exists.
2. Every closed walk has zero circulation.
3. For one spanning tree, the fundamental cycle of each non-tree edge has zero circulation.

**Proof.** The first condition implies the second by telescoping, and the second implies the third because each fundamental cycle is a closed walk. For the third imply the first, choose a root $r$ and set $p(r)=0$. For each vertex $v$, define $p(v)$ to be the signed sum along the unique tree path from $r$ to $v$. Each tree edge satisfies its difference equation by construction. For a non-tree edge $uv$, the signed cycle formed by the edge $u$ to $v$ followed by the tree path from $v$ to $u$ has circulation $a_{uv}+p(u)-p(v)$. Zero circulation yields precisely the missing difference equation. All edges are now satisfied by the same potential. Any two solutions differ by a constant because their difference is constant along each edge and the graph is connected.

**Enrichment, transformation and descent.** Replace the original equation-solving problem by circulation tests, in the space of edge assignments and cycle constraints. The return is the explicit potential construction, not an analogy. A spanning tree and its chords give a finite certificate: tree traversal assigns the potentials and one check per remaining edge tests the relevant law. This uses a number of arithmetic operations linear in the vertices and edges with an adjacency-list representation; exact integer bit costs depend on the size of path sums. Listing all cycles is unnecessary. This is a known elementary mechanism, not a lower bound for general computation.

**A positive instance and a negative instance.** On a triangle with cyclic labels $1,1,-2$, potentials $0,1,2$ work. With labels $1,1,1$, the nonzero circulation proves impossibility. A disconnected graph admits the same test componentwise, with an independent additive constant per component. Dropping the cycle test entirely fails on the negative triangle. Replacing integer labels by elements of an abelian group preserves the same proof, using its addition and inverses; an extension to nonabelian labels requires ordered products and a different contract.

**Conjecture evolution.** The false conjecture "every locally feasible collection of edge constraints has a global solution" becomes a precise equivalence after the circulation obstruction is exposed. This is not a weakened restatement: it identifies a necessary and sufficient condition and a witness construction. The original conjecture remains false.

**Transfer.** The tree-and-chord mechanism suggests gluing local additive data in other settings. For example, cycle sums detect the inconsistency of signed relative measurements; a local-to-global theorem for a sheaf or a condensed object requires its actual restriction maps, cover and descent hypotheses. A graph proof is not a proof of general descent. Similarly, joint compatibility suggests a question for Structural Capacity Calculus (SCC), but the example gives no unrestricted circuit lower bound.

### A second workshop: capacity, not representation size

Over a field $K$, let an endomorphism of $K^n$ factor as $BA$ through $K^m$, where $A:K^n\to K^m$ and $B:K^m\to K^n$. If $BA$ is the identity, then $A$ is injective: $Ax=0$ implies $x=BAx=0$. Thus $m\ge n$. Conversely $m=n$ suffices by taking both maps to be the identity.

The obstruction is not how many coefficients a displayed matrix contains. The target forces injectivity and the intermediate dimension imposes a ceiling. A rank-one all-ones matrix has $n^2$ nonzero entries but factors through a one-dimensional space. Counting entries instead of rank would yield a false resource bound. The reusable mechanism is to identify a target-forced demand and a separately justified capacity in the same model. It does not constrain unrestricted nonlinear algorithms unless a new reduction proves that they satisfy this model.

## Evidence from ongoing GCL research

The [Three tests of necessity](three_tests_of_necessity.md) document at the [protected source revision](https://github.com/grandchallenge/MATH-PROGRAMME/blob/700880d337b5fb0a5fae8b3f5c8f1c5e422a4739/docs/research/three_tests_of_necessity.md) supplies research-level examples, not a benchmark of SPS. In its RH-A26 example two compact angular averages control a singular inverse minor without incurring extra noncompact norm decay, conditional on the actual source Haar inputs. The successor arithmetic and measure-normalization bridges remain separate obligations. The lesson is to select a symmetry that preserves the resource one cannot afford to lose. Do not infer an RH proof from this local result.

The [Architecture of Impossibility](architecture_of_impossibility.md) supplies further worked mechanisms; [SCC](../scc.md) distinguishes the acquisition of necessary relationships from their representation. The current guide does not advance a protected claim in either programme.

## Scholarly lineage and limits

These are established precedents and useful reading, not claims that SPS invented their techniques. The links identify publications; the descriptions here are narrow summaries, not independent replications.

| Source | Relevance |
| --- | --- |
| [Pólya, How to Solve It (1945)](https://press.princeton.edu/books/paperback/9780691164076/how-to-solve-it) | Analogy, auxiliary problems, working backwards and looking back |
| [Lakatos, Proofs and Refutations](https://www.cambridge.org/core/books/abs/proofs-and-refutations/appendix-1/057BECB55E2F2A9582C661D837180363) | Counterexamples as drivers of revised concepts and arguments |
| [Bundy, The Use of Explicit Plans to Guide Inductive Proofs (1988)](https://doi.org/10.1007/BFB0012826) | Reusable plans guide proof search |
| [Colton, Bundy and Walsh, Automatic Concept Formation in Pure Mathematics (1999)](https://ijcai.org/proceedings/1999/112) | HR invents concepts, conjectures and tests them with automated tools |
| [Davies et al., Advancing mathematics by guiding human intuition with AI (2021)](https://doi.org/10.1038/s41586-021-04086-x) | Learning proposed relationships to inform human mathematical inquiry |
| [Romera-Paredes et al., Mathematical discoveries from program search with large language models (2024)](https://doi.org/10.1038/s41586-023-06924-6) | FunSearch and verifiable construction search in cap sets |
| [LeanConjecturer (2025)](https://arxiv.org/abs/2506.22005) | Conjecture generation and proof attempts; resistance to aesop is not significance |
| [Formal proof search enables reliable AI-driven mathematical discovery (2026)](https://www.nature.com/articles/s43588-026-01103-9) | Commentary on AlphaProof Nexus formal search and validation |
| [Formal Conjectures (2026)](https://arxiv.org/abs/2605.13171) | Candidate external benchmark, subject to statement, split and contamination audit |

The opportunity for GCL is a cumulative synthesis: retain the mechanisms that made discoveries possible, test their transfer, and give both humans and agents access to them. No superiority has yet been established.

## Challenge ladder

Start by verifying the triangle examples by hand. Then use the [agent companion's finite fixture](sps_agent_companion.md) to compare brute-force potential search with the circulation condition on all 27 label triples in the specified finite domain. Next, add a fourth vertex and a chord; prove why the independent fundamental cycle tests are sufficient. Finally choose a live GCL obstruction and formulate a candidate bridge with one precise test, preserving the original target and claim boundary.

The first three challenges have elementary proofs or bounded replay. The fourth is research, not guaranteed success. The next useful output is a source-bound new lemma, counterexample or proved transfer in an existing eligible work package. Return it through the existing mathematical and evidentiary routes. No new campaign or schedule is activated by this guide.

**Discover not only mathematical truths, but the mathematical instruments by which further truths can be discovered.**
