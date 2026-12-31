# DUG Arena 005: retrospective factor-context acquisition audit

Docket #4166. Source-locked follow-up to admitted Arena 005 (#4167, merge 0646169662e17d8c44f0e613c6e0ac7d957eefb3). Observation-only replay of existing trajectories; not a new frozen challenge, deployed codec, coordination policy or certification.

## Question and method

Can a factor service avoid reconstructing the same local context on successive rounds? Test a simple exact predecessor cache before investing in distributed version management. Compare ordinary full-message compression.

The admitted report's uncompressed SHA-256 is 536e551f21019d1190ca95f365f5ba6cd0ee5449b3995e8e9f90b97ab42b6160. Each of six case/seed pairs has four identical exact-policy traces; verify equality and use one per pair (96 distinct rounds, not 384 independent samples). The existing Worker encodes sorted compact JSON and a newline. Each delta contains current unary values, size, explicit base/target round and ordered factor table. An entry is a complete current view or an index into the immediate prior table whose serialized view bytes are identical. Reset per fixture; decode and verify full setup bytes every round.

The singleton factor value is w*(lc(z)-lc(z+d)), with d the exact summed active displacement. Equal round-trip JSON encodings of (z,w,d) give equal finite inputs to the deterministic evaluation on this host. Recompute every value and check byte equality for all potential preceding-round hits; these checks are not saved computation. Local active indices are excluded from the computational key but retained in the view table. Any key change invalidates reuse. No approximate matching, stale certificate reuse or cross-platform numerical equivalence asserted.

## Results

| Quantity | Result |
| --- | ---: |
| Distinct trajectories / rounds | 6 / 96 |
| Exact previous-view hits | 19 / 4259 |
| Singleton predecessor-cache opportunities | 94 / 5179 |
| Full setup logical bytes | 281863 |
| Always-delta setup logical bytes | 283596 |
| Per-round smaller full/delta, including mode byte | 281109 |
| Full setup zlib level 6 bytes | 94917 |
| Always-delta zlib level 6 bytes | 97267 |
| Per-round smaller compressed full/delta, including mode byte | 94852 |

Always-delta increases payload about 0.61%; choosing the smaller form saves only 0.27%. Against compressed full setup the adaptive compressed delta saves 65 bytes (0.07%). Full-message zlib alone reduces setup payload about 66.3% in this offline encoding comparison. Only 1.82% of singleton computations have a matching predecessor input. The setup count of 5179 agrees with the original Arena 005 result. No actual elapsed-time or total owner/coordinator traffic saving established. Compression excludes binary transport, acknowledgments, reset/recovery, integrity/authentication framing and CPU cost; one-byte selector is a modeled minimum, not a production protocol. zlib is not deployed. Byte equality does not establish resilience to corrupt or hostile input. Only the preceding table is retained, not unbounded history or static metadata caching.

## Decision

Do not implement a persistent whole-view cache on this evidence. Changing displacements and active indices make exact view reuse rare. This is negative evidence for the tested naive refresh mechanism, not factor-local persistent ownership in general. Distinguish static model metadata and authoritative owner-held state from transient proposals. A source-local incremental protocol should change what must be transmitted rather than compress fully regenerated views. Compare against ordinary compression and equally cached exact group/term hybrid, including refresh/recovery and actual service costs. Retain the prior cohort unchanged. No actual grid, privacy, timing or deployment claim.

## Replay

From research/dug:

    python factor_context_audit.py evidence/arena/lazy-result.json.gz > factor-context-audit.json
    cmp factor-context-audit.json evidence/arena/factor-context-audit.json

Python standard library only. Source SHA-256 746d0203209ee699e1ad3f5d28f04d8926fb509d7d40f69d62b5973ceab555c9; result SHA-256 cdf3e6aa43c9caea819aec59c2b136b18e1f19f2cff3fd03371cbff7460512f3. Byte-identical replay CHAD receipt df2a8818d6bc470e82155ce43959195c. Initial draft reconstruction failed on JSON insertion order; corrected comparison to actual compact sorted Worker encoder before reported replay. No original trajectory, input or policy changed. Local OS execution, not independent attestation.
