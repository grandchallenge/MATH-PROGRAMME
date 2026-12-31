# First evidence review | 27 December 2026

## Why pooling helps in a restricted model

Give each of two investigators k probes. Let a and b count the probes needed to reach their first acceptable answers. Assume finite costs, compatible answers, fungible probes and no interference. Pooling with zero overhead preserves every fixed-split win. With overhead h charged in probes, a new win requires one investigator to exceed k and the other's spare capacity to cover the excess plus h. A former win is lost exactly when combined slack falls below h. If both investigators fail to reach their answers, redistribution alone cannot help. This result concerns allocation, not model intelligence. It does not require independent successes. The finite-cost statement does not cover unsatisfiable inputs.

Cognition.lean contains six local Lean checks. The other three establish permitted labels and the cap for a projected reservation trace, exclusion of a receipt with a withdrawn ancestor, and fold composition for replay. See lean.txt for the axiom audit. Inert events abstract all actions other than fresh starts. These proofs assume the projection. They do not verify the SQLite implementation, the truth of predicates, physical crash durability or cryptographic provenance. No MATHCERT disposition. The compiler ran in the CHAD SSD scratch workspace, with local process evidence only.

## Discovery control

For each odd prime below 200, find both a root of the 389 cubic and an input where it takes a nonzero square value. Two deterministic specialists scan residues from zero cyclically. The runtime has no supplied solution. A verifier checks each proposal. Each arm has up to 16 candidate probes and a separate join. The fixed DAG permits eight probes per specialist. The adaptive DAG and calculus alternate while both investigators are active and redirect unused probes. A square probe can cost more CPU than a root probe. Post hoc enumeration checks both outcomes against the two first-hit positions. No accepted joint answer disagreed with this check.

| Arm | Completed out of 45 | Probes used | Possible probes |
|---|---:|---:|---:|
| Fixed DAG | 4 | 459 | 720 |
| Adaptive DAG | 7 | 679 | 720 |
| Receipt calculus | 7 | 679 | 720 |

The three added primes were 17, 31 and 89. Their first hits required 9, 13 and 15 root probes respectively and one square probe each. The conventional adaptive DAG and calculus had identical proposal and acceptance traces on every input. Keep the adaptive DAG as the comparator. This pilot does not demonstrate a language advantage. These are development cases, including potentially impossible inputs. Neither the overhead theorem nor this table establishes a financial or latency advantage. A post hoc cap sweep (cost.txt, columns cap, fixed wins, fixed probes, pooled wins, pooled probes) gives five pooled wins at cap ten using 441 probes. That threshold is exploratory.

## Reliability and integration

Seven executable tests include all 64 acyclic edge subsets in one fixed ordering times all 16 withdrawal subsets. The check compares live receipts to explicit ancestor sets after reconstructing 1,024 snapshots. The custom verifier key now includes Python function source. Older custom stores fail closed. Preserve their original reader and recheck witnesses into a new store. Helpers, captured state and global constants still require host scope versioning. No automatic migration. An initial CHAD regression run timed out after 60 seconds during cut-set checks. Temporary databases on memory-backed scratch completed the five initial tests. The expanded suite passed separately with ordinary local temporary files.

The read-only adapter consumed the authentic CONTROL Lean process return. Six altered fields were rejected individually. Reopening, deduplication and withdrawal passed. This only corroborates local exit and output consistency. The trusted caller must supply the expected identity and command digest. Do not ingest arbitrary JSON as authenticated evidence. No live production writes, signed attestation, cross-host fencing or autonomous authorization. Disable the adapter by omitting the import, retaining the original log. AETHER INTERFACES.md blob 12e912e382bfec530af479ad566fbb2fbeb6c0c7 places serialized exchange at aether_api, history at aether_storage and derivations at aether_explain. Keep custom Python predicates outside production semantics. Defer deployment pending independent conformance and measured incremental value.

## Replay

Use Python 3.12 from this directory and Lean 4.33.0-rc1 in a governed workspace.

```sh
python3 -m unittest -v
python3 cubic.py
python3 pilot.py > replay.json
cmp rows.json replay.json
python3 cost.py
lean Cognition.lean
```

Run control_readback.py only with a trusted local CONTROL JSON result on stdin and its expected command digest and capture ID as arguments. Original internal captures remain in CONTROL custody. The experimental decision is to retain the evidence layer for research, reuse conventional adaptive scheduling and defer standalone language development. No paid calls or deployment.

## Scalability defect

Running python3 scale.py with 8, 16, 32 and 64 valid alternative receipts exposed 92, 376, 1,520 and 6,112 predicate calls. The schedule is one start, one return and one view per receipt. Before the ith receipt these execute the predicate i minus one times twice, then i times once. Total calls grow quadratically. At 64 receipts this is 95.5 executions per accepted witness. Do not scale this implementation with expensive verifiers. First qualify memoization for immutable, pure verifier inputs keyed by contract version and exact ordered evidence. Recompute live support after every withdrawal. Require trace parity including branch cuts before replacing full replay.

The follow-up bounded cache is opt-in for pure checkers only. The cache belongs to one Run and holds up to 256 entries keyed by rule, witness and ordered premise values. Live status and authorization are never cached. With distinct witnesses, 8, 16, 32 and 64 predicate calls sufficed on the same schedules. A separate eighth test compares every visible state after shared support, a failed value and both withdrawals. This corrects verifier amplification on small active sets. Log scans and cache eviction still limit scale.
