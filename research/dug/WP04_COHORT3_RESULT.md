# DUG-WP04 — Frozen cohort 3 result: deadline economics

Disposition: selective geometry hypothesis NOT supported by this cohort; simultaneous batching sometimes beneficial, not uniformly. [WP04 #4115](https://github.com/grandchallenge/MATH-PROGRAMME/issues/4115). [Frozen protocol](https://github.com/grandchallenge/MATH-PROGRAMME/blob/1d7ed8b863ad01c65d6f6d29e1f81ab559205c01/research/dug/WP04_COHORT3_PROTOCOL.md). No WP04 closure, independent certification, medical evaluation or operational grid validation.

## 1. Execution and provenance

Pre-execution freeze 1d7ed8b863ad01c65d6f6d29e1f81ab559205c01, docket comment 7473148663. Both Python sources and protocol retrieved and compared byte-identically before execution. CHAD receipt ace9b9de06734b6384de1f88ccc1f021, exit zero, uncompressed result SHA-256 ae86c66550b6bbfcf9b7974bf38acca481e89e070ea0b83a1bfccc494d6be960. 324 paths, 54 per policy; 18 dataset/service/RTT regimes, 3 fresh seeds per regime. Same 100-unit simulated deadline. Source pinned in protocol; UCI WDBC download acquired directly because scikit-learn absent; parse raw CSV without extra dependency. WDBC labels and data used for optimization only, not medical use or predictive evaluation. No policy, source or parameters changed after freeze. Derived summary script post-run, no policy decisions changed; receipt 9eb0a4c4f5a84359bf4e172f784ebd4f. All 324 elapsed times within deadline and zero recorded invalid commits and bound violations. Numerical tolerance, trusted common model/state, serialized commits, no independent attestation.

## 2. Dataset-level normalized improvement and logical payload

| Policy | IEEE118 gain | IEEE300 gain | WDBC logistic gain | Total logical bytes | Commits | Multi-agent commits |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Central exact subset | .86108390 | .56952463 | .05799199 | 1568144 | 444 | 83 |
| Singleton | .85125104 | .56136416 | .05799199 | 1045399 | 461 | 0 |
| DUG no geometry | .84902417 | .56308288 | .05799196 | 1383921 | 440 | 10 |
| DUG with geometry | .84261042 | .51667231 | .05799196 | 1872040 | 410 | 10 |
| Fresh serial directional reoptimization | .85427575 | .54095514 | .05789602 | 4813104 | 476 | 0 |
| Sequential exact | .81496413 | .51753319 | .05799185 | 1212728 | 421 | 0 |

Mean of 18 paths per dataset/policy. No pooled primary gate: objectives have different attainable normalized loss reductions. WDBC is effectively saturated at the same objective by almost all methods in this constructed box/envelope regime, not a discriminating success for DUG; no multi-agent groups there. No held-out accuracy metric. Fresh serial regenerates a directional proposal rather than exact block minimization, and charges an entire current flow snapshot to each reoptimizing agent. This is a costly implementation choice; cached synchronization could strengthen that baseline further. It is not a claim to beat all established serial optimization.

## 3. Frozen regime gates

A group-capable method wins a regime if its mean gain strictly exceeds singleton, sequential and fresh serial means. Geometry gate additionally requires DUG > DUG-no-geo and singleton and at least 99% of central gain. Exact comparisons from full floating-point report; descriptive only. Post-run check using >.001 absolute gain difference gives identical win counts, not a replacement gate.

| Policy | Regime wins over all serial/singleton policies (of 18) |
| --- | ---: |
| Central | 7 |
| DUG no geometry | 2 |
| DUG | 1 |

Geometry incremental gate: 0/18. DUG's single winning regime (IEEE300, commit .5, RTT 2) does not invoke geometry, and equals the no-geometry arm. No evidence of geometry contribution to that win. Central wins four IEEE118 regimes at commit .5 or 4, and IEEE300 at (.5,2),(16,.25),(16,2). DUG-no-geo wins IEEE300 at (.5,2) and (4,.25). At expensive commit 16, central wins only two of six dataset/RTT regimes; singleton or fresh serial equal/exceed it elsewhere. Thus higher commit cost alone does not establish benefit of batching. Exact best-subset selection remains a strong baseline; not global dynamic optimum. Policy-specific proposal issuance and arrival clocks induce different trajectories. This compares complete policy workloads rather than identical fixed proposals.

Geometry incurs 545184 setup bytes and 35504 signature bytes, 517 geometric group tests, zero groups selected through geometry. Across 54 paths its geometry phases consume 381.43265 logical time units (about 7.06% of total available deadline budget). DUG uses more bytes and lower mean gain than its no-geometry ablation for the network datasets in aggregate; WDBC arms identical. On all 18 regime means DUG is no better than no-geometry. Do not generalize to other geometry selection rules. The tested rule is a coarse commit-cost heuristic, not an oracle economic selector. DUG full and ablation both commit ten multi-groups; central 83. Gain and feasibility tests do not force useful multigroup proposals to exist. No new evidence that spectral discovery or routine maintenance is necessary.

## 4. Interpretation and next falsifiable question

A rational resource gate must compare consequential gain and remaining deadline, not just commit cost. For a proposed group with certified lower gain l_G and total incremental time t_G, and a feasible singleton with gain g and time t_s, a sufficient one-step rate comparison is l_G/t_G > g/t_s, provided both times are positive. This is only a local comparison, not a theorem of better terminal policy: changes in future proposals, feasibility, state and sunk costs can reverse it. Comparing against a serial sequence of those same actions additionally requires current-state revalidation after each commit. If no group can beat the best alternative after counting extra communication and service, do not acquire geometry. In particular, do not spend expensive setup for a hypothetical group when no credible upper bound on its advantage exceeds cost.

The programme's remaining distinctive target is distributed composition when exact common-state access, raw action acquisition or centralized subset enumeration is genuinely expensive, and simultaneously feasible action opportunities are frequent. These cohorts have globally shared model and state, four agents, readily available exact current singleton scores, very small subset search, and serial arbitration. They do not yet exercise a large, sparsely coupled heterogeneous-agent system with independent local objectives, strict information ownership or changing exogenous state. A next benchmark should make those structural features explicit rather than increasing commit cost until DUG wins; compare local ownership-aware coordination, graph-local parallel updates and strong centralized/serial methods under equal information access and actual measured service cost. A larger agent count alone is not a reason to claim superiority. The next scientific test should determine whether composition of independently feasible local improvements can be certified with local relational information at scale, and whether the economy survives realistic acquisition/verification/refresh costs. Keep singleton as strong baseline; keep geometry optional/off by default in the present access regime. No additional spectral sweep warranted.

## 5. Limits and replay

The timing model is stipulated: 8192 bytes/unit, 2e6 arithmetic proxies/unit, serialized phases, constant group commit service. Compute proxies not measured FLOPs or upper bounds. Fresh serial full snapshot is an unoptimized baseline implementation. No physical network, distributed process, heterogeneous hardware, failures, cryptography, real concurrency or actual timing measured. Independent logistic workload has full data available to all agents and constructed constraints; weak discriminator because saturation. Do not use zero violations as formal certification. No medical claims. No protected closure.

Replay using Python3 NumPy 1.26.4 OPENBLAS_NUM_THREADS=1 and source-pinned cases plus UCI file as frozen protocol.

```bash
OPENBLAS_NUM_THREADS=1 python3 wp04_cohort3.py /path/to/data > result.json
python3 wp04_cohort3_summary.py result.json > summary.json
gzip -dc evidence/wp04_cohort3_result.json.gz | sha256sum
sha256sum result.json summary.json
```

Full report and summary preserved; summary SHA-256 c59350a0a536680c4442233cf0a955f2091884df858e5f8573e4ce41883ae3e0. Exact-head replay and protected admission distinct.

