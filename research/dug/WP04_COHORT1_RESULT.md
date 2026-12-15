# DUG-WP04 — Frozen cohort 1 result and observation-only audit

**Disposition:** first frozen cohort executed; economic hypothesis NOT established. [Execution #4115](https://github.com/grandchallenge/MATH-PROGRAMME/issues/4115), [pre-execution protocol](https://github.com/grandchallenge/MATH-PROGRAMME/blob/7701cea8c471203c4939367a1592ae55dd7fa356/research/dug/WP04_PROTOCOL.md). WP01 PR #3991 merged; WP00 #3970 and WP03 #3994 remain open. No WP04 closure, independent certification, operational grid safety or general asynchronous execution claim.

## 1. Frozen execution

Freeze commit 7701cea8c471203c4939367a1592ae55dd7fa356, docket pre-execution comment 7457229392. The executable source SHA-256 2768f8e5837d18b576265a7545308068af2fe50c1a0b0649a0eee79b340e3ed6 was retrieved and compared byte-identically before first run. Actual CHAD execution receipt e692021954254bc59e1f86bd7f03cb13, exit 0. Uncompressed report SHA-256 103c7cf742396157b8bd49a6ff962d4c83cad8e600f92d33fe94c39601fc5fa6. No policy, hyperparameter, scenario or seed modified after observing results. Four independent policy trajectories per matched scenario (not statistically independent across methods), 18 scenarios, 72 paths, 40 issue ticks plus flush, 2880 issued proposals per method. Two pinned PGLib network-derived models, 3 seeds, delays 0/1/3. Nonlinear logcosh collective penalty, local box and normalized flow envelope, independently generated proposals. See protocol for derivations and source identities. Simulated asynchronous delivery and atomic serialized group commits; no arbitrary concurrent write or operational safety claim. Float64 verification with declared tolerances.

## 2. Achieved improvement and cost

| Method | Mean normalized improvement | Worst path improvement | Accepted actions | Commit groups | Exact selection tests | Total modeled bytes |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Local only | 0 | 0 | 0 | 0 | 0 | 7041080 |
| DUG | .9413935723 | .8698460792 | 683 | 619 | 1347 | 8058408 |
| Sequential exact | .9225978824 | .5741769196 | 767 | 767 | 2231 | 7875112 |
| Central exact subset | .9544869992 | .8813879648 | 837 | 613 | 6494 | 7846552 |

All methods zero observed objective and constraint violations. DUG/local zero observed lower-bound violations. Exact selection tests exclude offline diagnostic checks, but are not total computation counts: DUG evaluates 6775 local and 1347 geometric bounds, and builds six SVDs per path. Central enumerates best feasible subset of arriving eligible proposals; not a globally optimal dynamic controller. Sequential revalidates the same type of eligible proposals one at a time in fixed agent order; not a fresh reoptimization baseline. End trajectories differ across policies.

| Max delivery delay | Local mean | DUG mean | Sequential mean | Central mean |
| --- | ---: | ---: | ---: | ---: |
| 0 | 0 | .9466378869 | .8845564739 | .9594467670 |
| 1 | 0 | .9485779529 | .9511120838 | .9673029516 |
| 3 | 0 | .9289648772 | .9321250894 | .9367112790 |

DUG average gain exceeds sequential by 1.88 percentage points but trails central by 1.31 points. DUG total logical payload is 2.70% more than central and 2.33% more than sequential. No positive economy claim at matched improvement. The reduction in exact selection tests relative to central is 79.26%; not a runtime or total computation reduction. DUG raw action and commit bytes 419376 vs central 899992 (53.4% less); basis setup 545184, local scalar bytes 89720, pair signatures 57568, metadata 69120. Incremental DUG bytes 1180968 vs central 969112 and sequential 997672. Common snapshot traffic 6877440 each; DUG snapshots 85.3% of its modeled total. Actual shared state distribution and model construction cost are not measured. The central subset method uses fewer modeled bytes and achieves greater mean gain; DUG is not the winner. Per-message framing, acknowledgments and scheduling overhead excluded as specified. All-direct vector access and commit modeled separately; actual privacy is not tested.

Stale-own-version drops DUG 200, central 311, sequential 229; other-stale eligible proposals DUG 553, central 481, sequential 541; superseded DUG 437, central 398, sequential 420. These policy-dependent counts reflect trajectory differences, not superior delivery service. Naive accept-all counterfactual on DUG trajectory: 518 harmful batches, 145 infeasible batches (may overlap), never committed. Central: 546/140; sequential: 554/187; local: 645/702. Not real-world occurrence estimates.

## 3. Observation-only post-run audit

The initial frozen executable checked all tested lower bounds but did not separately emit the true higher-order remainder or distinguish which certificate stage succeeded. Added a separate instrumentation script wp04_audit.py after the result, without changing frozen source or selection rules. It evaluates exact finite singleton/pair and group gains for all candidate subsets offline, records higher-order residuals and independent feasibility obstructions, plus stage and group sizes. The complete instrumented output with diagnostic fields removed is exactly equal to the original parsed JSON, including all trajectories, counters and outcomes. This is an explanatory audit on the same cohort, not a new held-out evaluation. Receipt 1f0b28cca98e4e2e8a0dd04036437669. Audit source SHA-256 a47ebfd79d6a5ef8defd5aafe1fcf8cbbf9c4ee8f563e2fb875a54e3d86856c6; audit report c374b84fa5de5c4bd46b37f7ee7a58deba324df87b41681013d75ace7467d54f; summary 09b2eb4f05bf91bee30484364cee79eeaf80bc22df716ec965baa173ec62ad12.

| Diagnostic | Local | DUG | Sequential | Central |
| --- | ---: | ---: | ---: | ---: |
| Nonempty candidate subsets | 7319 | 6775 | 6733 | 6494 |
| Exact feasible | 1553 | 5840 | 5346 | 5583 |
| Exact positive and feasible | 1553 | 2831 | 2541 | 2597 |
| Sufficient envelope passes | 0 | 4654 | 3941 | 4535 |
| Groups of size >=3 considered | 2036 | 1848 | 1839 | 1763 |
| Nonzero higher remainder | 2036 | 1848 | 1839 | 1763 |
| Higher-order bound violations | 0 | 0 | 0 | 0 |

Actual higher-order residual equals joint finite gain minus sum of finite singleton gains and all anchored pair interactions. All 7486 evaluated groups of size at least three exhibit nonzero higher-order residual at threshold 1e-10; none violate WP01 cubic bound at 1e-8 tolerance. Largest absolute residual on DUG path 1.1343893324, largest corresponding-cohort cubic bound (not necessarily same group) 3.4731074386. Local path maximum 8.6326706315. Counts include correlated groups/trajectories, not independent tests. These are nonlinear effects, not merely a Hessian approximation check.

DUG selects 526 groups through local sufficiency, zero through geometric stage, 93 through exact fallback (207 fallback batches, others empty). In all 457 tested subsets with positive geometric gain lower bound the hard envelope is uncertified. Local-only stalls because all 7319 candidate subsets fail the sufficient envelope, despite 1553 exact positive feasible possibilities. The bottleneck is the independent hard-constraint certificate, not failure of the gain proof. DUG commit sizes: 559 singletons, 56 pairs, four triples, zero quadruples; centralized: 433 singletons, 142 pairs, 32 triples, six quadruples. No claim that current geometry contributed beneficial group selections in this cohort. The frozen local-first rule does not try geometry if any local group already qualifies; this is a limitation of tested policy, not a proof that no geometric certificate can ever help. Conservative sufficient constraints and subset selection have opportunity costs. The first phase did not include dynamic spectral discovery; do not extrapolate prior pairwise gains into this result.

## 4. Next bounded WP04 discriminator: compress feasibility, not just gain

Retain cohort 1 unchanged. The sufficient flow condition currently adds global absolute maxima; maxima may occur on entirely different lines, and it discards signed cancellation. It can reject even a feasible singleton. A next cohort should freeze a signed, groupwise envelope with a progressively refined partition of the public constraint coordinates.

For fixed nonempty coordinate cell C and normalized current f and changes d_i (divide each by positive cap), let p_C and n_C be max and min of current f on C, and p_iC,n_iC maxima and minima of each proposed change on C. A sufficient independent feasibility certificate is

$$
p_C+\sum_i p_{iC}\leq1,\qquad
n_C+\sum_i n_{iC}\geq-1
$$

for every C. Proof: for every coordinate in C, each value is bounded above and below by its extrema; sum bounds. Refining a partition never weakens this certificate (subcell maxima cannot increase, minima cannot decrease). At singleton cells the interval is exact for the aggregate envelope; before then it is sufficient only. Charge two signed scalars per agent per cell, partition metadata, stale versions and refinement requests. Maxima/minima not absolute: cancellation is retained when directions are aligned within cells, not assumed when extrema occur at different coordinates. Can start with a fixed public partition of network constraints, use only failed cells for refinement; exact scalar query or raw action fallback remains comparator. For singleton proposals a local agent holding current flow can compute exact envelope cheaply; stale proposals require current snapshot or valid change bound. No guarantee of economy, privacy or improvement on other distributions.

This follows directly from first-cohort failure. A future frozen cohort should compare signed grouped constraint certificates, direct current singleton revalidation, local-first without geometry (strong ablation), geometric gain refinement and exact centralized/serial baselines. Include affordable shared state dissemination (full versus versioned deltas/cached delivery with exact state consistency), reference setup amortization, objective improvement and actual compute/network costs where available. Freeze fresh seeds/topology or independent benchmark before results. Do not change cohort 1 or substitute a favorable post-hoc test. The ultimate objective is beneficial feasible multi-agent composition at lower total cost, not another unrestricted operator-recovery sweep. No external changing objective, hard multi-agent general-sum constraint, or nonserialized transaction semantics established; those remain WP04/08 scope.

## Replay

Run from the directory containing the frozen source (Python 3, NumPy 1.26.4, OPENBLAS_NUM_THREADS=1) with pinned case files as in protocol:

```bash
OPENBLAS_NUM_THREADS=1 python3 wp04_cohort.py /path/to/cases > result.json
OPENBLAS_NUM_THREADS=1 python3 wp04_audit.py /path/to/cases > audit.json
gzip -dc evidence/wp04_result.json.gz | sha256sum
gzip -dc evidence/wp04_audit.json.gz | sha256sum
sha256sum result.json audit.json
```

Exact-head replay and protected admission separate. No claim of independent execution attestation. 

