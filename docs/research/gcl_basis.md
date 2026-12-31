# GCL-BASIS | A transferable basis for mathematical reasoning

**Programme record v0.1 · 27 December 2026 · M0 in progress.** GCL mathematical methods research. The finite control has run. The hypothesis about mathematical discovery is open.

## Research question

How few reusable operations can reconstruct verified mathematical problem solving on excluded domains at a tolerable cost? A second question asks whether independently induced bases agree. A third asks whether trained models internally implement them. Each requires separate evidence.

Imagine a solver that can rotate a dial by one mark. It can reach every position, but getting one mark backwards takes five moves on a six-mark dial. Giving it the inverse saves time. Calling that inverse one cheap instruction conceals five forward steps if that is how the machine implements it. The first experiment measures this distinction directly.

## Working contract

Fix the representation language, eligible operations, target distribution, verifier and resource budget before fitting. A state records goal, established context, available objects, hypotheses and evidence. A typed operation takes a state and bounded arguments and proposes zero or more successor states with explicit obligations. A planner schedules branches. A constructor proposes objects. A verifier alone upgrades evidence. Keep the discovery graph, including timeouts, rejected branches and recoveries, separate from the final proof. Unroll retries as new events.

Use [Structural Proof-Seeking](structural_proof_seeking.md) to generate candidate operations. Start with obstruction localization, decomposition, invariant construction, enrichment, transformation and descent. Compare against extremization, induction, duality, quotienting, relaxation, strengthening, bootstrapping, falsification and backtracking. Split or merge candidates by measured substitution cost. For a representation change, log the map, preserved property, new obligation and route back. A free-form instruction to solve the goal is inadmissible.

The reasoning intermediate representation (RIR) records event ID, parent IDs, input state digest, operator version, typed arguments and origin, successor digests, verifier receipt, outcome and resources. Keep immutable source and split IDs. Replay requires parents first and reproduces every checked transition. Log observable proposals and tool events. Do not infer internal model steps from prose.

Minimize dictionary size subject to transfer and cost constraints. Report all ties up to declared equivalence. Also report encoded bytes of dictionary, grammar, planner, knowledge, constructor, adapters, arguments and residual traces under one fixed codec. Compare full systems on a Pareto frontier. A minimum over tested candidates gives an upper bound on the true minimum. Claim exactness only with exhaustive exclusion or a lower bound.

## M0-A | Completed finite control

Run `python3 tools/gcl_basis_m0.py` from the repository root with Python 3.9+ and no dependencies. Read the [source](https://github.com/grandchallenge/MATH-PROGRAMME/blob/main/tools/gcl_basis_m0.py) and [identifiability record](https://github.com/grandchallenge/MATH-PROGRAMME/blob/main/governance/identifiability_preflights/GCL-BASIS-M0-ID-001.json).

The fixtures use forward rotation of six positions, square symmetries and adjacent swaps of four positions. The solver sees the whole unordered orbit of distinct labels and knows moves permute positions. Each output therefore identifies a map. Every nonidentity map is eligible. Enumerate subsets by size, skipping sizes whose total possible words through the depth cap fall short. Breadth-first search checks coverage. Simple shortest paths visit at most the orbit size minus one edges. Freeze every minimum dictionary and replay on fresh labels.

Each output row gives world, depth cap, minimum size, number of tied dictionaries, then low and high expanded costs. For each dictionary take the longest expanded cost across targets using the first shortest plan in sorted move order. Expand each move separately at its shortest original fixture cost. No cancellation or cost-aware tie breaking. This measures one compiler, not optimal physical cost.

| World | Depth | Minimum | Ties | Low | High |
|---|---:|---:|---:|---:|---:|
| C6 | 1 | 5 | 1 | 5 | 5 |
| C6 | 2 | 3 | 10 | 5 | 9 |
| C6 | 3 | 2 | 9 | 5 | 13 |
| C6 | 5 | 1 | 2 | 5 | 25 |
| D4 | 1 | 7 | 1 | 3 | 3 |
| D4 | 2 | 3 | 20 | 3 | 6 |
| D4 | 3 | 2 | 8 | 3 | 9 |
| D4 | 7 | 2 | 12 | 3 | 10 |
| S4 | 1 | 23 | 1 | 6 | 6 |
| S4 | 2 | 5 | 408 | 6 | 11 |
| S4 | 3 | 3 | 168 | 8 | 16 |
| S4 | 23 | 2 | 108 | 11 | 30 |

Closure alone cannot distinguish the two single rotations of C6 that generate the group. On S4 the original three swaps coexist with 108 minimum pairs at unrestricted depth. Distinct dictionaries can be related by symmetry. Counts precede symmetry reduction. Relabelling tests only surface transfer. This control contains no language model or unseen mathematical structure. The first unpruned run timed out at 45 seconds. The word-count bound enabled the complete rerun.

## Campaign and evidence ownership

| Package | Deliverable and exit test |
|---|---|
| WP00 Foundations | Freeze the observation contract, costs, comparators, exclusions and failure decisions before each evaluation. |
| WP01 Evidence | MATHFORGE records provenance, permitted use, successes and failed attempts. Deduplicate by theorem family and dependencies before splitting. |
| WP02 RIR | MATHSOLVE replays typed graphs and rejects altered arguments, missing parents and falsely accepted failures. |
| WP03 Induction | Compare hand-built SPS, learned and random matched dictionaries at sizes 8, 16, 32, 64 and 128. Include a retrieval baseline. |
| WP04 Compression | Publish held-out total bytes and next-move prediction against raw traces and frequency baselines. |
| WP05 Intervention | Remove, replace and restore each move. Compare against sham removal with matched compute. Test specificity on predicted tasks. |
| WP06 Composition | Withhold entire compositions while retaining component exposure. Compare frozen planning to unrestricted search. |
| WP07 Representation | Withhold representation families. Cross oracle maps with generated maps to isolate construction failures. |
| WP08 BASIS-LOCK | Seal executable operators, planner, generator, adapters, verifier and data manifest. Evaluate excluded domains once. |
| WP09 Compiler | Implement surviving operations in a typed executor. Reproduce results from a clean checkout and measure overhead. |

These are functional routes. No worker assignments, spend, production changes or certification are implied. MATHCERT retains its existing certification role.

## Milestones and decisions

1. **M0 synthetic recovery.** Complete the packet below. Introduce partial observations, aliases, conditional moves, failures and noninvertible operations. Recover known behaviour on diagnostic fixtures and explicitly flag ambiguous cases. Target 10,000 to 100,000 verified trajectories after replay and split audits pass.
2. **M1 formal mathematics.** Start with small Lean families. Record imports, toolchain, proof terms and failed searches. Reject placeholders and unintended assumptions. Separate paraphrase, new instances, within-domain novelty and unseen compositions.
3. **M2 construction.** Add cross-domain transport, required representation changes and new objects. Include independently checked informal problems. Separate unverified outcomes.
4. **M3 frozen reconstruction.** Induce on algebra, elementary number theory and combinatorics. Reserve analysis, topology and probability families. Admit audited declarative facts through a fixed interface. Exclude answer-bearing lemmas, executable hints and unmetered calls. Record possible pretraining exposure. Include a fresh synthetic domain with controlled exposure.
5. **F frontier.** After M3 passes, register unseen research questions separately from unresolved problems. Preserve negative results. Route proposed discoveries through normal specialist review. Study internal mechanisms only after reproducible cross-model interventions.

### M3 evaluation design v0.1

These thresholds are initial design choices. Version changes before opening held-out data. Compare the same base model with unrestricted planning, retrieval, a random size-matched basis and the locked basis. Match facts, verification, tokens, time and hardware. Include failures in compute seconds per verified solve. Record wall time, tokens, verifier calls, expansions and memory separately. Zero solves gives infinite cost. Count timeouts as unsolved. Preserve infrastructure failures and rerun only under a recorded symmetric rule.

Select one candidate on development data. Require at least 30% unrestricted verified success per domain to avoid vacuous parity. Require a lower confidence bound on paired success difference of at least minus five percentage points and an upper bound on compute per solve ratio of at most 1.5 in every excluded domain relative to unrestricted planning. Use paired family-level bootstrap intervals with simultaneous 95% coverage targeted via Bonferroni adjustment across domains and both endpoints. Freeze sample size by development-set power simulation. Underpowered or undefined comparisons remain inconclusive.

Reject a tested candidate if either endpoint conclusively misses its threshold. Hidden code in arguments or adapters invalidates the run. If traces compress but search explodes, retain only compression. If independent inductions disagree under relabelling and substitution, withhold canonicity. If only oracle representations rescue transfer, prioritize the constructor. A pass supports this distribution and budget alone.

## Resume here | GCL-BASIS-M0-B

**Ready for bounded implementation.** Read this page and the preflight. Replay M0-A and compare all twelve rows. Preserve A unchanged. Implement a separate standard-library test for C6, D4 and S4.

1. Withhold one nonidentity target at a time. Keep the candidate universe fixed and disclose that this reveals the full orbit. This tests target selection only.
2. Enumerate all minimum training covers at depths two and three. Freeze them before scoring the omitted target. Record best, worst and uniform-tie coverage, expanded cost and enumeration count. Compare a full-information oracle and equal-size random subsets by exact enumeration.
3. Independently check coverage by direct word enumeration. Include a corrupted plan, repeated labels and a missing transition as negative controls. Never silently infer a unique permutation from repeated labels.
4. Return code, machine-readable rows, fixture and code digests, failure log and decision here. Exit when all 70 world-target-depth cases reconcile, corruptions are detected and a clean rerun agrees. If ties change prediction, carry the family forward. Otherwise increase the withheld set. Follow with a genuinely hidden operation universe before making transfer claims.

Resume from this packet and the protected repository revision. No conversation history is required.
