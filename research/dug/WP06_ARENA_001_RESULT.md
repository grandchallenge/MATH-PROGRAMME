# DUG-ARENA-001 — first cooperative and competitive league

Status: executed and locally verified; candidate for protected admission, not independent certification or hosted service. Frozen protocol and source: 0ab4ce5b7cc342b1633eb07369320be43ab71b15. WP05 #4165, WP06 #4166, Council #129. Source arena.py was not modified after freeze.

## Scoreboard

OpenSpiel 1.6.5, NumPy 1.26.4, seeds 811–813. 480 Hanabi training episodes, 5,760 Hanabi and 6,000 Kuhn poker evaluation episodes, 249,258 evaluation actions. Every terminal return is preserved in evidence/arena/league.json.gz. Each Hanabi row below averages its 960 protocol-designated focal evaluation episodes, both seats, four fixed partners, three seeds.

| Focal policy | Safe | Balanced | Bold | Random | Mean /25 |
|---|---:|---:|---:|---:|---:|
| Safe fixed | 10.292 | 10.883 | 2.379 | .042 | 5.899 |
| Balanced fixed | 10.883 | 9.592 | .938 | .042 | 5.364 |
| Euclidean projected learner | 10.175 | 9.167 | 1.621 | .029 | 5.248 |
| Intrinsic mirror learner | 9.442 | 8.746 | 1.404 | .025 | 4.904 |
| Bold fixed | 2.379 | .938 | 0 | 0 | .829 |
| Random | .042 | .042 | 0 | 0 | .021 |

Euclidean exceeds mirror on all three seed-block means (5.478, 5.116, 5.150 versus 5.138, 4.513, 5.063). Neither beats safe fixed. This is a negative first result, not a general disproof of intrinsic geometry. The weak heuristic family, equal numerical step sizes rather than separately optimized hyperparameters, small number of seed blocks, shared chance seed schedule, duplicated fixed-policy matchups and different action RNG schedules prevent strong statistical or optimizer-wide claims. No state-level update-equivalence replication was attempted. Exploration contributes to the score gap; the learned distribution is evaluated with the same .15 uniform exploration as training. No post-hoc retuning.

Kuhn: 1,200 hands per ordered pairing. CFR (500 iterations) averaged +.1192 as seat 0 and +.1967 as seat 1 against uniform random, mean +.1579 across seats. Against the simple rule, -.0475 and +.0808, mean +.0167. CFR self-play seat 0 mean -.0400. These are observed zero-sum returns, not a certified equilibrium or a resource-matched training comparison.

## Execution and recovery

Single full league command hit the 60-second execution limit (no complete result). Recovered by executing exactly the three frozen seed blocks with arena_shards.py, whose source hash guard restricts changes to the two seed-loop schedules. Reassembled in original league order. OpenSpiel emits an optional pokerkit-wrapper notice on stdout; its known single header was removed before parsing. The arena_cli.py launcher routes dependency import messages to stderr, leaving JSON-only stdout. No modification to frozen arena.py. Four-episode launcher smoke replay byte-identical; reconstructed league merge byte-identical. Full independent tournament replay not claimed.

Shard result SHA-256: 811 86e54852db184984a12e62e1fab281679697c229cb9c65d00b50ac2eec794ac4; 812 4dc45b47baf58f69840d2d2fb0c8a32711c6179c0b6b3e352a55386249fdec4c; 813 48a4d1f1c4355e8ae1894c3b97b675083c95fd51913450591b5f65ba186ed50c. Merged uncompressed SHA-256 a78c84987984f8200784de578a48403ee2dd5b9f45a8c8ac107e25a7ab2312d8. Gzip SHA-256 d7a58f5185ab9dd3a9ca79803d3f1016b51e7eb9913a9c93b1a56b9350ac28de.

Local captures: 811 b920c6636d0540d5a27833d25f690069; 812 7723fab9dac441759fd9112e08c05ee9; 813 107856665c8c4fca8965eda7560b8691; merge 4345be0fb47f4f188705c30f30c24f72; verifier and launcher checks cfb2a245746a4cf28eb2d5df6164161d. These are local OS-account captures, not independent execution attestations.

## Run and inspect

```bash
python -m venv .venv
. .venv/bin/activate
pip install -r requirements-arena.txt
python arena_cli.py --game hanabi --agents mirror balanced --learn --seed 990001 --episodes 40
python arena_cli.py --game kuhn_poker --agents cfr random --episodes 400
for seed in 811 812 813; do
  python arena_cli.py shard --seed "$seed" > "league-$seed.json"
done
python arena_cli.py shard --merge . > league.json
python arena_verify.py league.json
python arena_verify.py evidence/arena/league.json.gz
```

The verifier checks all return ranges, cooperation/zero-sum invariants, simplex probabilities, seed schedule, counts, focal scores and scoreboard recomputation. It does not independently establish isolation or rule correctness beyond the engine contracts and executed checks.

## Next scientific discriminator

WP05: distinguish the square-root embedding from its optimizer. Exact equivalence to exponential mirror updates is not evidence of superiority; explore decision-conditioned finite composition and simultaneous policy updates with matched step quality. Clarification: sampling from an exploratory mixture alone cannot revive an exactly zero coordinate of the underlying multiplicatively updated policy; explicit support repair is required.

WP06: improve partner baselines beyond the hand-authored heuristic family, implement actual information-state decision-time update-equivalence comparisons and independently justified action/query/latency budgets. Add structured agent submission and separate execution isolation before any live or third-party challenge claim. No external player, real network, deployment or PGLib benchmark in this tranche.
