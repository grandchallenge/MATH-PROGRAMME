# DUG-WP00 — Expanded cross-disciplinary prior-art atlas

**Status:** substantive literature reconnaissance and one exact source-to-DUG concordance, not an exhaustive novelty determination. Human Steward directed wider WP00 grounding before WP01. Parent [WP00 #3969](https://github.com/grandchallenge/MATH-PROGRAMME/issues/3969), [Council #129](https://github.com/grandchallenge/gcl-standards/issues/129). WP01 advancement is deferred pending WP00 synthesis and closure review. No new performance or certification claim.

## 1. Acquisition and method

The first intake locked fourteen papers and recovered CPS. The expanded lock, [SOURCE_LOCK_EXPANDED.tsv](SOURCE_LOCK_EXPANDED.tsv), adds 35 successfully acquired PDF artifacts representing 34 additional works (Deep Sets has both preprint and proceedings versions). Combined intake: 49 PDF identities, 48 works, excluding bibliographic leads. Each new file has a PDF header and terminal EOF marker and exact byte length and SHA-256 recorded; provider PDFs and preprint revisions are distinguished. These checks are source identity checks, not proof validation. Acquisition receipts: f6306c2d49c0461dba47e8e1bd4de8e6, ec53b8583ac844a48a27dd746ac5e850, 3a58a8dcad3b436dbe229d18964316c6, d398e65500734ce9841291dec96bd818, 2fe9f080e68043b8984a8c934b0982e4. Temporary custody /tmp/gcl-dug-wp00-wide.lyWUu5rU. Successful retries recovered four complete PDFs initially reported as failures because pdfinfo was unavailable. Partial files, including large 2206.03588v1 and 2010.09649v1 downloads, are excluded. DG2 retrieval timed out. No redistribution of copyrighted PDFs.

Search routes: distributed Hessian learning/compression, coordinate interference and separability, event-triggered optimization, functional decompositions, functional coding, streaming subspaces, adaptive confidence, multi-agent trust regions, value factorization, compositional verification, open games, and database coordination avoidance. Search included older foundational works and recent 2025–2026 preprints. The inclusion criterion is overlap with a DUG mechanism, explicit counterexample, measurable baseline or lower bound. This is targeted backward/forward seed discovery, not a systematic exhaustive review or a bibliometric count. Publisher and arXiv abstract pages inspected for source-level scope; version-specific full-text theorem alignment is pending except as expressly stated. Do not assign proof status from abstracts.

## 2. The most consequential source concordance: anchored decomposition

Kuo, Sloan, Wasilkowski and Woźniakowski, *On Decompositions of Multivariate Functions*, Math. Comp. 79 (2010), 953–966, DOI 10.1090/S0025-5718-09-02319-9. The locked file is the [extended author manuscript](https://web.maths.unsw.edu.au/~fkuo/pubs/ksww09-decomp.pdf), not the typeset journal edition. Section 2, equations (2.1)–(2.8), Theorem 2.1 and its rendered page were inspected. Let P_i freeze variable i at the baseline, acting on functions over a product domain closed under replacement. These are commuting idempotent linear maps. Expand the identity as

$$
I=\prod_i[(I-P_i)+P_i].
$$

For a subset S, the corresponding anchored component is

$$
f_S=\left(\prod_{i\in S}(I-P_i)\right)
\left(\prod_{j\notin S}P_j\right)f.
$$

Evaluate at the proposed joint update, with the original state as anchor. For disjoint blocks the result is exactly DUG's mixed difference

$$
R_S=\sum_{T\subseteq S}(-1)^{|S|-|T|}J(x+\sum_{i\in T}u_i).
$$

The empty component is the baseline; singleton components are individual gains; the two-block component is our signed interaction. Theorem 2.1 supplies the expansion, inclusion-exclusion representation and uniqueness under annihilation. The paper also discusses minimality and anchored versus ANOVA decompositions; do not import orthogonality without the appropriate inner product. DUG's identity is a specialization of known mathematics, not a novelty claim. For general noncommuting state-dependent updates, these commuting freeze projections do not encode order effects; distinguish the anchored action-product space from actual execution semantics.

Example: let J(a,b,c)=abc and anchor at (0,0,0), with each proposal 1. Every singleton and pair component vanishes, yet the triple interaction is one. More generally signed, negative or constrained triple interactions can defeat pairwise admission. WP01 should reconstruct the known calculus, derive a bounded high-order remainder under declared regularity and locality, and then confront the cost of learning the relevant components. The exact anchored formula takes exponentially many evaluations in the unrestricted case. DG2 and separability estimation must be considered before claiming new interaction-discovery algorithms.

## 3. Comparative atlas

| Family | Core sources | Established mechanism to inherit or compete with | Material difference / unresolved bridge |
| --- | --- | --- | --- |
| Interaction algebra | [Kuo et al.](https://web.maths.unsw.edu.au/~fkuo/pubs/ksww09-decomp.pdf), [separability estimation](https://arxiv.org/abs/1301.5962v1), [DG2](https://eprints.whiterose.ac.uk/id/eprint/154094/) | Anchored expansion, detection of variable coupling using function differences | Unknown interaction topology, signed finite-update certificates, uncertainty and query costs |
| Distributed convex optimization | [ADMM](https://web.stanford.edu/~boyd/papers/admm_distr_stats.html), [Shotgun](https://arxiv.org/abs/1105.5379v1), existing ESO, delayed stochastic optimization | Splitting, consensus, parallel block interference and delay-aware convergence | Joint admission of already proposed, heterogeneous local moves rather than a prescribed optimizer; compare at matched access |
| Distributed second-order methods | [Newton Learn](https://arxiv.org/abs/2102.07158v1), [FedNL](https://arxiv.org/abs/2106.02969v1), [SHED](https://arxiv.org/abs/2202.05800v1), [FLECS](https://arxiv.org/abs/2206.02009v1), [decentralized cubic Newton](https://arxiv.org/abs/2605.21169v1) | Learn/compress Hessians; incremental eigenvector sharing; sketches and stale information | Local Hessian of an objective summand is not necessarily the cross-block mixed Hessian of jointly evolving agents; no novelty until access/guarantee equivalence audited |
| Spectral maintenance | [streaming PCA survey](https://arxiv.org/abs/1806.04609v1), existing GROUSE, Frequent Directions, Wedin, Tran–Vu, [controlled disagreement](https://arxiv.org/abs/2602.02899v1) | Tracking with missing observations; structured perturbation and sketches | Bilinear or counterfactual access differs from streamed columns; match cost and error, not angle alone |
| Adaptive assurance | [confidence sequences](https://arxiv.org/abs/1810.08240v1), randomized matrix approximation in initial lock | Sequentially valid bounds under stated stochastic assumptions | Repeated/adaptive certificate selection must control cumulative risk; changing target requires a new argument |
| Exact or nonlinear interfaces | [Deep Sets](https://proceedings.neurips.cc/paper_files/paper/2017/hash/f22e4747da1aa27e363d86d40ff442fe-Abstract.html), [dimension lower bound](https://arxiv.org/abs/1901.09006v1), [universal approximation limits](https://arxiv.org/abs/2107.01959v1) | Sum-decomposable invariant representations, restrictions on latent size | Heterogeneous agents need not be exchangeable; low dimension is an empirical/structural hypothesis, not universal |
| Functional information | [Orlitsky–Roche DOI](https://doi.org/10.1109/18.915643), [conditional graph entropy](https://arxiv.org/abs/2209.00283v1), [information bottleneck](https://arxiv.org/abs/physics/0004057v1), existing Gap-Hamming | Task-function coding, relevant information, lower bounds | Online unknown/changing interaction, multi-round setup/amortization, finite precision, decision-specific guarantees |
| Cooperative MARL | [QMIX](https://arxiv.org/abs/1803.11485v1), [Weighted QMIX](https://arxiv.org/abs/2006.10800v1), [Deep Coordination Graphs](https://proceedings.mlr.press/v119/boehmer20a.html), [HATRPO/HAPPO](https://arxiv.org/abs/2109.11251v1), [joint constraint TRPO](https://arxiv.org/abs/2508.10340v1) | Factorized values; message passing; sequential monotone improvement; KL-budget allocation | Distinguish value representation from update interaction and joint execution from sequential acceptance; strongest sequential baseline mandatory |
| Heterogeneous games | [independent policy gradient](https://arxiv.org/abs/2202.04129v1), [constrained potential games](https://arxiv.org/abs/2402.17885v1), [Differentiable Game Mechanics](https://arxiv.org/abs/1905.04926v1) | Potential functions, independent gradients, symmetric/antisymmetric game Jacobians | General-sum dynamics need not be gradients of common scalar; vector feasibility and authority are independent of payoff |
| Control and contracts | [linear assume-guarantee](https://arxiv.org/abs/2208.01701v1), [approximate abstractions](https://arxiv.org/abs/1507.05014v1), [stochastic dissipativity](https://arxiv.org/abs/1712.07793v1), [parametric small gain](https://escholarship.org/uc/item/7h81f7kz) | Local interfaces and interconnection conditions yielding global performance or stability | Transfer finite decision gains and versioned certificate domains; do not equate Lyapunov stability with optimization improvement |
| Event-driven coordination | [agent-supervisor coordination](https://arxiv.org/abs/2109.05356v1), [passivity-triggered optimization](https://arxiv.org/abs/2003.01933v2) | Asynchronous resource-aware coupling queries and event-based communication | Refresh triggers already exist; DUG must prove that learned spectral or residual triggers beat known resource-aware mechanisms |
| Operational consistency | [Bailis et al. invariant confluence](https://arxiv.org/abs/1402.2237v1) | Coordination-free preservation of invariants under specified merge semantics | AETHER admission must exploit zero-coordination cases, not assume universal need for messages; soft benefit and hard invariants separate |
| Compositional games | [Ghani et al.](https://arxiv.org/abs/1603.04641v1), [probabilistic open games](https://arxiv.org/abs/2009.06831v1), [approximate games](https://arxiv.org/abs/2509.20932v1) | Algebraic/categorical composition of strategic interactions and approximations | Add quantitative observation, cost, approximation and uncertainty contracts; no theorem of adjunction implied |

Scope statements above summarize accessible abstracts, publication descriptions and the named Kuo theorem; they are not claims that every pinned version's proofs have been independently audited. In particular the 2026 preprints are leads, not established performance facts.

## 4. Strongest overlap and required source-level comparisons

**SHED / FedNL / FLECS (WP02–03):** SHED already incrementally sends local Hessian eigenvectors and exploits stale second-order information. FedNL learns compressed Hessian corrections. FLECS combines local sketches with centralized low-memory quasi-Newton approximations. Our persistent-basis/dynamic-core idea is not novel merely because it is applied to AI agents. Compare the objective class, local oracle, cross-block vs same-variable curvature, message accounting, update scheduler, freshness condition and convergence contract. Mandatory baseline: both a direct residual certifier and an eigenvector-sharing or sketch-maintenance algorithm adapted honestly to the same observations. No free full-matrix evaluation.

**Agent-supervisor event-triggered optimization (WP04/07):** the objective separates local costs and network-wide coupling, with the latter queried from a supervisor, and the approach is asynchronous with feasibility and convergence claims under its own assumptions. This is strikingly close to DUG's economical coupling-query hypothesis. Make it a first-class prior-art comparator. Distinguish unknown interaction discovery from a known evaluable coupling term and finite action admission from asymptotic optimizer convergence.

**HATRPO/HAPPO (WP01/05):** the published approach uses an advantage decomposition and sequential policy improvement. It addresses conflicting individual policy updates directly. DUG must not substitute a local Taylor approximation for an available exact advantage decomposition without justification. Map the performance difference lemma, observation model, KL constraints and ordering. Test sequential execution, randomized sequential order and concurrent certified groups. Cooperative monotonicity does not establish Pareto improvement in a general-sum game.

**Control contracts (WP04/08):** local guarantee is conditional on an environmental assumption. Composition is a separate obligation: matching assumptions to guarantees or a suitable small-gain condition. DUG certificates should specify region, version, validity horizon, jointly admissible changes, uncertainty and independent hard constraints. Use the actual interconnection graph. An objective bound is not a safety invariant. Existing compositional verification and invariant-confluence theory are better foundations for admission than a novel ad hoc governance grammar.

**Functional compression (WP02):** in a one-way zero-error finite model with known fixed interaction f and private x at sender, side information y at receiver, two possible x values can share a message only if they never disagree on f for any common feasible y. The characteristic graph joins distinguishable x values. This elementary observation is the starting point for graph-coloring codes; asymptotic conditional graph entropy is a separate source theorem under its own stochastic model. For DUG a decision-level characteristic graph can be based on admissible/unsafe decisions rather than reconstructing the interaction exactly. With tolerances and abstention, specify overlap and error carefully: approximate distinguishability need not define an equivalence relation. This suggests action-specific messages may be cheaper than whole-operator signatures. It is a new *research direction within DUG*, not a novelty claim.

**Set representation limits (WP02):** the form Phi(sum h_i) is familiar from Deep Sets, with explicit dimensional restrictions for universal continuous representation. Heterogeneous agents and non-invariant objectives require different assumptions. Compare exact aggregates (known sufficient interfaces), learned aggregates and direct queries; do not claim a universal low-dimensional interface.

## 5. Reframed research question and entrance gate

DUG should not position itself as an invention of mixed differences, Hessian compression, spectral stability or decentralized local-to-global reasoning. The candidate research contribution is the quantitative intersection of:
1. decision-relevant functional information under explicit private/local access;
2. finite compositional guarantees for independently proposed transformations, including higher-order or order-sensitive effects;
3. a dynamically maintained relational interface whose acquisition, certification, communication, refresh and execution costs are all counted;
4. principled abstention and independent safety/authority constraints.

Three regimes are distinct: known structure and cheap query (use existing interface or direct oracle), unknown but compressible and persistent structure (test DUG), irreducible or rapidly drifting structure (prove or measure limits; coordinate explicitly). Null results are useful.

Before WP01 advances, the expanded reconnaissance needs exact source concordance for the closest precedents. This table is a bounded evidence entrance gate, not a count target.

| Gate | Required closure evidence |
| --- | --- |
| A: interaction calculus | Kuo theorem mapped above; DG2 and separability source assumptions and exact finite difference comparison |
| B: economic competitors | SHED, FedNL/FLECS and event-triggered supervisor access/cost/guarantee matrix, with mandatory baseline selection |
| C: improvement | HATRPO/HAPPO advantage decomposition and trust region assumptions; ESO versus deterministic finite admission; general-sum boundary |
| D: information limits | Orlitsky–Roche source or explicit qualified access alternative; conditional graph entropy theorem, decision-specific graph model and Gap-Hamming precision boundary |
| E: compositional assurance | assume-guarantee/small-gain and invariant-confluence assumptions; hard constraints separated from scalar benefit |
| F: persistence and uncertainty | Wedin/Davis–Kahan/Tran–Vu exact theorem constants, streaming access and adaptive risk model; verify remaining original source acquisition debt |
| G: novelty audit | Backward/forward references for each high-overlap source, recent work and negative results, record the closest competing contract and remaining differentiator |

Additional explicitly unresolved leads: original Orlitsky–Roche PDF, original Davis–Kahan/Wedin PDFs, Kim–Arcak–Seshia parametric contracts, DG2 full text, Hutch++, 3PC Hessian compression, 2026 rank-one Hessian tracking CeDisCub, distributed information bottleneck, causal interventions and sufficient statistics under privacy, adaptive submodularity/experimental design, rely-guarantee concurrency, differential privacy and secure computation, operator splitting on manifolds, multiobjective/game-theoretic welfare and impossibility. Retrieve via public legitimate sources; mark inaccessible originals. No claim that all related fields or 2026 literature are covered. Revisit prior CPS, MODULUS, COEXIST and AETHER implementations with exact identity when available.

**Disposition:** broader source atlas and actual acquisition complete for this tranche. WP00 remains open; user-directed hold before WP01. The next bounded task is theorem-level comparative extraction for gates A–G, beginning with DG2, SHED, agent-supervisor event-triggering, HATRPO and functional compression. Record exact source pages, definitions, access assumptions and one decisive test per source. Publish the resulting source-grounded synthesis without abbreviating the existing exposition.
