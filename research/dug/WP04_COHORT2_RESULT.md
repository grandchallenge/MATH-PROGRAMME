# DUG-WP04 — Frozen cohort 2 results

**Disposition:** frozen descriptive aggregate gate passed narrowly by signed_geo; substantial general coordination economy and incremental economic necessity of geometry not established. [Execution #4115](https://github.com/grandchallenge/MATH-PROGRAMME/issues/4115), [cohort 1](WP04_COHORT1_RESULT.md), [pre-execution protocol](https://github.com/grandchallenge/MATH-PROGRAMME/blob/17aa42195b5dd931a75cf003e557234a8a78886b/research/dug/WP04_COHORT2_PROTOCOL.md). No independent certification, operational validation or WP04 closure. WP01 admitted; other protected obligations remain separate.

## 1. Executed frozen protocol

Freeze 17aa42195b5dd931a75cf003e557234a8a78886b; docket pre-execution comment 7459075367. Retrieved both source files and protocol from exact freeze, compared byte-for-byte, then executed with fresh seeds 601/602/603, 2 pinned cases, 3 delay regimes, 5 policies, 90 paths, 60 proposal issue ticks plus flush. 18 matched scenarios per method. 4320 issued proposals per policy. No post-result policy or parameter changes. CHAD execution receipt 8d49d719e7fd4179b156125e610d1138; uncompressed result SHA-256 81833d687eb7b78042ef8cf9a80f6259d0ff53e967334b23049d5b5c6a59522c. Derived summary receipt ca869cbe596043e8b326a5ebb4ed9b52, summary SHA-256 da26af1cda71d473817cf86d889b5cc4b2bede5aeea12bebd4be8bc07fe2124a. Full trajectories, per-path counters and aggregate results preserved. No independent execution attestation.

## 2. Result

| Policy | Mean normalized improvement | Worst path | Accepted actions | Groups | Multi-agent groups | Exact selection tests | Total logical bytes |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Singleton | .9503290067 | .8967950262 | 997 | 997 | 0 | 0 | 2378693 |
| Signed | .9446274672 | .8753113787 | 1064 | 996 | 68 | 410 | 2608894 |
| Signed + geometry | .9527828407 | .8812848110 | 1161 | 999 | 150 | 399 | 3699588 |
| Sequential exact | .9436987049 | .8354432854 | 1328 | 1328 | 0 | 3294 | 3720776 |
| Central exact subset | .9616171838 | .8797582335 | 1376 | 982 | 308 | 9710 | 3814008 |

All policies: zero observed objective-decreasing commits, hard-constraint violations, and tested lower-bound violations. Signed and signed_geo certify 62/69 and 141/151 attempted signed multi-group feasibility tests respectively; unsuccessful tests include budget exhaustion, not just provable infeasibility. Signed_geo selects 77 multi-agent groups through geometry, whereas cohort 1 selected none. The signed/no-geometry and geometry policies have respectively 98 and 95 fallback batches, 6709 and 6628 local group gain tests, and 0 and 5534 geometry gain tests. Singleton and signed arms locally revalidate 3349 and 3342 proposals; signed_geo 3308. Exact selection counts exclude local singleton work, offline checks and reference SVD construction; not runtime measurements.

Frozen aggregate gate requires >=99% of central mean gain, strictly less modeled payload than central and sequential, zero observed invalid commits. Signed_geo achieves .990813 central gain ratio and 3.00% and .57% lower total modeled payload, respectively; passes narrowly. Only 12/18 scenarios reach 99% of paired central gain and 9/18 use less payload than paired central. This is a descriptive average gate, not a per-path or statistical guarantee. Singleton ratio .988261 (misses gain target by about .167 percentage points of absolute normalized improvement) and 37.63% lower payload than central; best worst-path gain of five tested methods, but not a guarantee about future scenarios. Signed ratio .982332 and 31.60% lower payload. Singleton dominates signed on these aggregate means; signed_geo is not dominated by singleton but gains only .245 percentage points for about 55.53% more bytes. Relative to signed, geometry improves mean gain .816 percentage points but increases payload about 41.81%. No finding that geometry has a substantial marginal economic benefit at matched benefit. Retain both points, do not replace frozen gate with a weaker one.

| Maximum proposal delay | Singleton | Signed | Signed + geometry | Sequential | Central |
| --- | ---: | ---: | ---: | ---: | ---: |
| 0 | .954046 | .949326 | .954583 | .946583 | .970035 |
| 1 | .951458 | .945093 | .962713 | .950793 | .968055 |
| 3 | .945483 | .939464 | .941052 | .933720 | .946762 |

At delay 3 singleton is both cheaper and higher mean gain than geometry. Geometry aggregate gain improvement is not uniform. All are simulated delayed proposals with current revalidation and serialized commits. No arbitrary concurrent writes, delayed certificate rounds, changing external objective or real communication network.

## 3. State dissemination, not geometry, is the major improvement

| Policy | State sync payload | Counterfactual full snapshots | Incremental payload | Total payload |
| --- | ---: | ---: | ---: | ---: |
| Singleton | 1748864 | 10580736 | 629829 | 2378693 |
| Signed | 1862720 | 10580736 | 746174 | 2608894 |
| Signed + geometry | 2011200 | 10580736 | 1688388 | 3699588 |
| Sequential | 2246048 | 10580736 | 1474728 | 3720776 |
| Central | 2364160 | 10580736 | 1449848 | 3814008 |

Each policy has 4416 recipient syncs. No full snapshot selected; singleton 456 unchanged syncs, 3960 log syncs; signed_geo 448/3968. Bitwise equality with coordinator state checked on every sync, for same-process deterministic float64 calculation. State payload falls 77.66–83.47% relative to full snapshots on identical trajectories. This is available to every policy and not a geometry advantage. Full snapshot counterfactual retains same decisions and counts except dissemination encoding. Replication exposes committed raw actions and assumes reliable ordered communication, shared exact model and initial state; no privacy guarantee. Communication cost includes per-recipient log transfers, but no measured framing, delay, authentication, setup, storage or compute. Log replication may disclose more than necessary. Central may use different state dissemination or directly generate proposals if allowed different information access; not tested here.

Signed_geo basis setup 545184 bytes and signature messages 360416 bytes, total 905600, about one quarter of total. Signed feasibility 20784 bytes (866 requests), 155 refined cells. Signed 13776 bytes (574 requests), 121 refinements. These counts are conditional on the selection policy trying a multi-agent group only when its lower gain beats current singleton incumbent. Thus they do not establish the performance of the constraint certificate across all feasible groups. Exact singleton feasibility uses currently synchronized state; this, not the signed envelope alone, eliminates local-only stall. Cost of current singleton revalidation includes scalar response only under supplied model/state; no RPC timing.

## 4. Scientific decision

Cohort 1 failed the gain/cost comparison; cohort 2 shows significant modeled state dissemination savings under shared-state access, and makes some simultaneous feasible groups certifiable, but sophisticated geometry has not yet earned routine cost. The simple best-current-singleton arm is the mandatory next comparator. Do not confuse independent proposal generation with decentralized commit: all tested policies use coordinator arbitration. No claim of autonomous private action coordination or field performance.

Next bounded discriminator should test whether multi-agent composition offers a genuine advantage when serial execution is itself costly or too slow, rather than merely counting group selection tests. Freeze a common deadline/commit-service budget, compare best singleton, batched sequential (including exact current reoptimization where possible), central exact subset, and DUG using budgeted geometry only when potential group gain justifies extra coordination. Include physical or simulated message-round delay and compute/commit time, measure final benefit at equal elapsed resource budget, not just fixed issue ticks. Add a genuinely multi-agent nonquadratic cooperative benchmark with an independent held-out structure; current linear network model has a shared separable objective with globally available state. Need hard constraint contracts under asynchronous state synchronization and eventual deployment with model ownership/partial observations. Do not enlarge spectral sweep unless that comparison shows its necessity. Preserve cohort 2 unchanged, no independent certification or protected closure.

## Replay

Python 3 NumPy 1.26.4, OPENBLAS_NUM_THREADS=1, both frozen scripts and pinned cases as protocol.

```bash
OPENBLAS_NUM_THREADS=1 python3 wp04_cohort2.py /path/to/cases > result.json
gzip -dc evidence/wp04_cohort2_result.json.gz | sha256sum
sha256sum result.json
```

Source gate and exact-head replay separate from protected admission.

