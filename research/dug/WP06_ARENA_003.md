# DUG Arena 0.3 — persistent campaigns and fenced recovery

Status: local operator-driven campaign runner implemented and exercised; candidate only, no hosted service, independent certification, or WP06 closure. Parent #4166, PR #4167. Arena 0.1 and 0.2 source and evidence unchanged.

## Contract

A campaign binds a canonical manifest to a SHA-256 identity including engine, package versions, campaign source, ordered distinct agent source identities, game, seeds and per-fixture limits. The entire ordered round-robin fixture set is inserted in one SQLite transaction. Same manifest deduplicates. Fixtures run in bounded batches, each with a durable numbered attempt. Single local executor per database root is enforced by a nonblocking advisory file lock on the trusted Linux host. Attempt transitions and event records commit in one transaction. A failed attempt is retained; no automatic retry of failed games or exclusion of unfavorable outcomes. Report is a consistent transaction snapshot; final rankings withheld unless every frozen fixture completes. Completed fixtures are not rerun. This is a schedule of fixed challenge fixtures, not adaptive challenge generation or a permanent daemon.

Interrupted running attempts deliberately stop further execution for that campaign. Operator recovery requires exact campaign, ordinal, attempt epoch and explicit reason, with executor lock free; it records the old attempt as interrupted and makes the fixture ready. Next claim increments epoch; a stale completion cannot publish. The lock is local and advisory, not distributed lease authority. It does not protect against hostile operators or direct database modifications. Recovery restarts a fixture from its initial seed, not from an intermediate game state. A lost process may have consumed resources before interruption; partial-attempt traffic is not retained. No automatic requeue of arbitrary failures, cross-host ownership or live AETHER authority claim.

Arena 0.2 trusted reviewed player code only; process isolation is not independently certified for untrusted submissions. Same measured pipe-byte and local game execution elapsed counters and limitations as WP06_ARENA_002.md. No measured full distributed service latency. AETHER remains blocked by its incomplete HTTP tuple claim/completion boundary; local event export is not a kernel datom journal.

## Verification

Seven tests passed (four inherited engine, three campaign), local execution receipt af3ddd8183374618afaddf9c013d1aaa. The recovery test starts a child that claims a real fixture and holds the executor lock, then kills it before gameplay. Recovery is refused during live custody; after SIGKILL normal drain is refused pending review; explicit recovery succeeds once; new attempt completes and stale epoch completion is rejected. This verifies interrupted custody and restart, not full recovery of in-flight gameplay or orphaned workers. Other tests exercise reopening, bounded resume, deduplication, consistent completion and no ranking after a failed fixture. No independent execution attestation.

## Frozen integration campaign

Pre-execution commit 9376ca2dfa6dc60f5a2c69b8e684ffe469ef1881 preserved runner, tests and empty schedule. Campaign b003fc94a4117c4044c0583db8f521376db4ea5ec342f47007343fed04d5b8df. Persistent local root ~/.local/state/gcl-dug-arena/v03. Three existing trusted Hanabi policy examples safe/balanced/random, seeds 991101 and 991201, eight games per ordered distinct pair per seed. Twelve fixtures, 96 games. These are established local example policies, not independent third-party submissions or new DUG composition algorithms. The campaign is an orchestration integration test, not a scientific comparison with strong baselines.

First drain completed five fixtures, seven ready, no final ranking. Separate drain completed remaining seven. A third drain executed zero additional fixtures; reopening report matched stored result. 3,716 legal decisions, 2,732,159 measured pipe bytes, sum of per-fixture elapsed game-service times 2.516 seconds (not whole campaign wall time). 64 focal seat episodes per policy: safe 6.015625/25, balanced 6.015625/25, random 0/25. Because the three-policy league has only one other nonrandom partner per heuristic and all games with random scored zero, equal focal means here do not distinguish the heuristics. No optimizer or composition advantage claim.

Execution receipt d891a0a5f745435aae8db65532343179. Result SHA-256 151b327a25786334e29da8320b4732ad6cb5286dff86bcbcb4568325c8e679de; events 0ec785a4317ae89aace8f4e4d32f77c15a8fa9bedfc7dcacd2c2c6815d21dd26. Partial and full snapshots, frozen manifest, tests and events retained. Local OS captures only.

## Operator interface

Use the same reviewed Linux environment and pinned Arena 0.2 dependencies. New root, not an in-place migration of the old database.

```bash
python -m unittest -v test_arena_engine test_arena_campaign
ROOT="$HOME/.local/state/gcl-dug-arena/v03"
python arena_campaign.py --root "$ROOT" plan evidence/arena/campaign-manifest.json
python arena_campaign.py --root "$ROOT" drain CAMPAIGN_SHA --limit 5
python arena_campaign.py --root "$ROOT" report CAMPAIGN_SHA
# Only after verifying original executor is gone:
python arena_campaign.py --root "$ROOT" recover CAMPAIGN_SHA ORDINAL EPOCH --reason "reviewed interruption"
```

Use submit for each reviewed source before planning a new database. Recovery requires exact current interrupted epoch, not a blind retry. Do not expose the service publicly or execute unreviewed submissions.

## Next boundary

The next milestone is not another infrastructure-only match count. Define a task and proposal interface that admits genuinely competing coordination algorithms, including DUG finite composition, sequential and exact centralized selection, under equivalent observation authority and actual resource accounting. Preserve independent hard feasibility and episode/campaign budgets; support action-level decision-time planning and matched strong baselines. Existing Hanabi policy wrappers and round-robin schedule do not constitute that scientific milestone. PGLib and Hanabi update-equivalence replication, adaptive challenges, continuous scheduling, dashboard, full in-flight recovery and AETHER authority remain outstanding. Protected specialist review failure on the prior candidate is not bypassed; candidate changes require normal review.
