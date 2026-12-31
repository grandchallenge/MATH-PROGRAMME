# DUG Arena 004 — sparse nonlinear composition result

Status: frozen campaign completed; descriptive gate passed; exploratory local numerical evidence, not independent certification, actual OPF, or distributed deployment. Parent #4166, PR #4167. Freeze 80d0d411cff206cc30a73005179f57f439b707c2, pre-execution docket comment 7499993321. Persistent campaign 254ae04335105caadafe199acb82e408e205a8a8cf579436f60f4bfe9519b490, root ~/.local/state/gcl-dug-arena/v04. See WP06_COMPOSITION_PROTOCOL.md.

## Results

All 30 fixtures completed in two drains (10 then 20); 2 cases x 3 seeds x 5 independent policy trajectories. Five registered source digests. 480 proposal rounds, 3840 issued proposals; no observed invalid commits. Every commit checked independently by evaluating actual finite loss, box and edge caps in referee float64 arithmetic. All constructed pair and triple inequalities checked in summaries. DUG/central objective trajectories exactly equal in all six matched scenarios. No independent certification or verified intervals.

| Case | Policy | Mean normalized gain | Coordinator pipe bytes | Commits | Multi-agent commits | Sum elapsed seconds |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 118 | Serial | .1689477674 | 78000 | 151 | 0 | .557403 |
| 118 | Graph | .1578278968 | 23745 | 46 | 37 | .252255 |
| 118 | Bound | .1666400110 | 23710 | 46 | 41 | .229178 |
| 118 | DUG | .1689477674 | 31902 | 46 | 42 | .241864 |
| 118 | Central | .1689477674 | 33464 | 46 | 42 | .240364 |
| 300 | Serial | .0825245414 | 72697 | 149 | 0 | .839182 |
| 300 | Graph | .0774688451 | 22153 | 44 | 40 | .356393 |
| 300 | Bound | .0858875691 | 22192 | 44 | 43 | .349466 |
| 300 | DUG | .0878373811 | 29353 | 44 | 43 | .361088 |
| 300 | Central | .0878373811 | 30532 | 44 | 43 | .351548 |

DUG passes the frozen descriptive gate in both cases: above graph/bound mean gain, >=99% central mean gain and lower measured coordinator bytes. Its six terminal gains exactly match central, not just aggregate means. It is 4.28% cheaper in coordinator bytes than central (61255 vs 63996), 59.35% cheaper than serial (150697), but 33.45% more expensive than bound (45902). Relative to bound the improvement is .2308 and .1950 percentage points of initial loss for 118/300. Serial has equal terminal gain on 118, lower mean gain on 300, 300 total commits vs DUG 90; DUG 85 multi-groups. Central also has 90 commits and the same multi-group count. No group-commit advantage attributable solely to DUG. DUG 91 pair requests vs central 91 full requests. DUG and central each observed 55 nonzero anchored triple coefficients across summary events; these are repeated factor evaluations, not 55 independent challenges. The marginal 2741-byte saving comes from not transmitting exact triple coefficients, not spectral discovery. Elapsed game/referee-plus-worker sums .603 vs .592 seconds for DUG and central; no timing win against central, and subsecond measurements subject to noise. Serial 1.397 seconds; actual observed local time, not a controlled scaling or network benchmark.

## Important limitations

Real network graph, constructed nonlinear loss/constraints and local targets, not power flow or operational grid decisions. Agent owners simulated inside one trusted referee; only coordinator policies run in separate restricted processes. Reviewed local code, not arbitrary untrusted submissions. All available policies receive a common summary including exact local gain, hard feasibility patterns and interaction bounds; central uses sparse exact finite interactions rather than an artificially expensive full-state reconstruction. The referee eagerly computes all singleton, pair and triple terms even if not requested, and inspects global loss to verify commits. Actual coordinator pipe bytes exclude factor-owner communication, local model distribution and state dissemination. Elapsed time includes those eager calculations but excludes cleanup and storage. No claim of overall acquisition savings or local privacy guarantees.

Same sixteen rounds and resource ceilings; all fixtures finished well below ceiling. Only eight active candidate nodes per selection (at most 255 subsets), 118/300 total graph nodes. Delayed delivery, own-version checks and current revalidation exercised, but own-version stale drop count zero throughout; no actual conflict coverage. Other-agent staleness not separately counted. Overflow discarded (35/38 total per three paths for DUG); end pending proposals not flushed. Fixed objective and caps; no exogenous drift, distributed concurrent writes or arbitrary overlapping transactions. Constraint-owner patterns exact and supplied, not learned feasibility. Equal trajectory means exact pair plus bounded third remainder was sufficient for selecting these groups, not that omitted triples were zero, nor that this must hold on other problems. No strong statistical significance with three seed blocks. WP05 intrinsic updates and spectral compression are not tested here. Arena still operator-driven; AETHER authority, external submissions, adaptive campaigns, public dashboard, strong Hanabi decision-time replication and actual PGLib OPF remain outstanding.

## Replay

First ten receipt f47ac1d2938e4655b010cc0a3f8c9dc0; remaining twenty 5bd42e0d3c894a26b2841a58db2163dc. All 30 outcome/counter replays equal with elapsed_seconds excluded; verifier receipt dc54f95fed5a4793b56e1db204c2b970. Report SHA-256 cc1a1ca2e1fef702e3beee7a9332b6db90c7808e05a4f993ded62d7f85403efc; summary 28898b7c339b4767df7b05aa66b5a045a685f02a2ad849e496f42c1ab09bbfa6. Preserve partial, full, event and summary exports. Local OS captures, not independent attestations.

```bash
OPENBLAS_NUM_THREADS=1 python composition_verify.py evidence/arena/composition-result.json /path/to/pinned/cases --replay
```

Next scientific test: use an interval upper/lower score gap to request signed pairs or exact higher-order terms only if the information can change the selected feasible group. Compare against an equally adaptive exact oracle and bound-only strong ablation. Expand active neighborhood width and use factor-local selection rather than enumerating all masks. Measure genuine per-owner communication and computation, introduce exogenous changes and explicit stale versions; don't attribute the present small margin to general distributed efficiency. Actual Hanabi decision-time composition and matched strong agents remain distinct WP06 obligations. Do not reopen generic spectral sweeps or claim protected closure.
