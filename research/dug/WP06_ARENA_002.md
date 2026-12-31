# DUG-WP06 — Arena 0.2: independent execution and persistent match custody

Status: executed local prototype; not public hosting, untrusted-code admission, AETHER integration, independent certification or WP06 closure. Parent #4166 and PR #4167. Arena 001 remains unchanged. This tranche addresses missing independent execution, durable submissions, challenge custody and measured local resource accounting, not another optimization sweep.

## Working boundary

The operator submits a reviewed Python source file. The registry retains the source bytes under SHA-256. Each immutable challenge spec binds ordered agent identities, OpenSpiel/NumPy versions, engine hash, game, seed and episode/action/time/traffic limits. Identical specs deduplicate; a completed challenge returns the stored result. SQLite WAL transactions serialize ready -> running -> complete/failed and append corresponding events. A second executor cannot claim an already running match. After an abrupt process/host failure the running row deliberately remains fenced; automatic lease recovery, adjudicated reissue and migration are not implemented. SQLite is a local execution ledger, not a second GCL or AETHER authority. No global queue, concurrent season scheduling or hosted service has been introduced.

Each seat receives only its own legal-action list, observation, information state if supported and permitted action strings, via framed JSON over subprocess pipes. Lifecycle init(seed), begin(episode), act(observation/info/legal/strings), end(reward). A worker must acknowledge lifecycle calls and produce a legal integer action. Source is copied into a private temporary directory and exposed read-only to bubblewrap; separate namespaces, cleared environment, no host home mount, private tmp and no network namespace sharing. CPU and address-space limits are per worker. Frame limits, per-request timeout, deadline, action count, and actual JSON byte counts are checked. These are defense-in-depth controls for trusted reviewed local submissions only, not a hostile-code sandbox; process tree/resource exhaustion, kernel and system-library exposure, untrusted dependencies and multi-tenant security still require independent review. Byte budget is checked after message boundaries, so a failed match may overshoot; failure receipts currently do not retain partial traffic counters. Elapsed time is measured through game completion, excludes cleanup and ledger persistence, and is not a full end-to-end service latency. Accepted match traces have a digest, not a persisted full transition log. No claim of deterministic wall-clock replay. Match outcomes and action/byte counts replay on the tested source-pinned example.

## AETHER boundary

Inspected AETHER at main revision 0c9c4266fd5248eae95441b922965cfe2aae237a, python/README_TUPLE_FACADE.md and python/aether_tuple_facade/backends.py. The HTTP tuple facade explicitly refuses read/claim/release/complete until backed by kernel rules or endpoints. Do not substitute the in-memory harness as an authority engine. Local export records ordered registration and match events for a future schema-bound AETHER adapter; the JSON is not itself a valid AETHER datom journal and no append or claim against AETHER was attempted. Existing GCL issue/PR custody remains governing authority.

## Executed evidence

CHAD local ledger persisted at ~/.local/state/gcl-dug-arena/v02. Reviewed example scripts safe, balanced, random; illegal-action fixture only in tests. New persistent matches on actual OpenSpiel games:

| Game / ordered seats | Episodes | Score seat 0 | Score seat 1 | Decisions | Measured pipe bytes |
| --- | ---: | ---: | ---: | ---: | ---: |
| Hanabi safe / balanced | 12 | 10.9167 | 10.9167 | 856 | 623337 |
| Hanabi balanced / safe | 12 | 9 | 9 | 873 | 639938 |
| Kuhn random / random | 400 | .0925 | -.0925 | 913 | 159281 |

These are integration exercises, not a new fair scientific policy comparison. Seeds 990201 and 990202. Actual completed execution local receipt da5c580bf94f4b5c84e37d52d0d3edd3. Four unit tests passed, including durable replay/duplicate completion, fencing, illegal action and budget failure, and a namespace visibility probe; receipt aca53b550a134c78b10cbd03fb174e13. Tests compare separate executions' returns, trace digest, decision and pipe byte counters, not elapsed seconds. No independent execution attestation. Full local event and result exports committed; scoreboard includes only completed matches. Engine SHA-256 fb5c0e1660330db66530456ef83f99124a861fa080aa5bd8ded85b79ff34afca.

## Run

Use the pinned requirements-arena.txt on a Linux host with working bubblewrap namespace support. Trusted local operators only.

```bash
python -m unittest -v test_arena_engine
ROOT="$HOME/.local/state/gcl-dug-arena/v02"
python arena_engine.py --root "$ROOT" submit seat_safe.py
python arena_engine.py --root "$ROOT" submit seat_balanced.py
# Supply the returned source digests to enqueue, then run its match digest.
python arena_engine.py --root "$ROOT" enqueue --game hanabi --agents SHA1 SHA2 --seed 990201 --episodes 12
python arena_engine.py --root "$ROOT" run MATCH_SHA
python arena_engine.py --root "$ROOT" scoreboard
python arena_engine.py --root "$ROOT" export
```

Next: implement schema-bound AETHER custody/provenance when the required authority operations are available, operator-reviewed recovery of interrupted matches, persistent campaign scheduling with holdout challenges, independent submissions and reviewable action traces, actual DUG simultaneous composition and decision-time planning benchmark, strong resource-matched baselines, PGLib integration and public exposition. This is not a claim that any of those are implemented. Do not activate unattended public or production execution on this prototype.
