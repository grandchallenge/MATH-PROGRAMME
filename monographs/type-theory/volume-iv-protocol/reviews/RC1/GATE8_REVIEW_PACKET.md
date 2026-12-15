# Gate 8 mathematical review — Volume IV PROTOCOL RC1

The target is the exact admitted fourteen-chapter Volume IV, not the earlier two-chapter development preview and not a new mathematical revision. The governing question is what changes when computation becomes interaction between independently evolving peers.

## Exact target

- Source archive: 123,466 bytes, SHA-256 `48e2d1f32b1cbf8349ddd3a0f5a807781c6e75b50a411fba8a8f8f038302508e`.
- Original built source commit: `9e7d817daf388e020ceb2b4d83bb7543d8c57f12`.
- Gate 7A protected admission: `f9a017327a7df5b34e110fa00ce5e21e33742cd0`; release tree `7247ac97fe85ff4eff17daf8e76a7b648e63dffd`.
- [Protected admission readback](https://github.com/grandchallenge/MATH-PROGRAMME/issues/877#issuecomment-5577503947).
- Historical Gate 7 run 34170916991; fresh confirmation run 34172439037. Historical reference output checksums are in [RELEASE_RECORD.json](../../releases/RC1/RELEASE_RECORD.json).
- Reviewer-rendering recovery [run 49421770470](https://github.com/grandchallenge/MATH-PROGRAMME/actions/runs/49421770470); the historical workflow artifact is unavailable. Historical PDF hashes must not be overwritten by reviewer-rendering hashes.

## Review scope

The independent reader should inspect the definitions, operational and typing rules, proof dependencies and exact limitations of all 24 rows in [THEOREM_REVIEW_MATRIX.json](THEOREM_REVIEW_MATRIX.json). Treat local results, conditional preservation, finite evidence, imported theorems and non-results distinctly.

Prioritize the finite PROTO-0 subject reduction chain (T4.1–T4.6, T4.22), including the environment-step premise and freshness in scope extrusion; the restricted one-session progress proof and two-session stuckness witness (T4.7–T4.9); guarded unfolding and one-step recursion (T4.10–T4.12); and FIFO frontier/typing compatibility (T4.13–T4.15). Review the finite projection evidence and imported MPST boundary separately (T4.16–T4.17). In T4.18, scrutinize the direction of external choice and whether “every first communication action” means a jointly enabled action, not every extra accepted input label. Examine the observed-trace monitor and application/runtime boundaries (T4.19–T4.24).

These are review questions, not dispositions. Record any missing rule, ambiguity, proof gap, counterexample or material revision required against the exact chapter/theorem. Do not silently repair the text or promote an internal audit to a mathematical finding.

## Evidence and limits

The recorded 14 passing laboratories are finite executable evidence; check their correspondence to the manuscript and especially Lab 06 (cyclic wait), Lab 08 (queue consistency), Lab 09 (finite projected traces), Lab 10 (subtyping), and Lab 12 (monitoring). Inspect a representative cross-section of the 168 exercises/solutions and 42 plates for mathematical and pedagogical consistency; specify the sample and any unexamined material. Check bibliography against the claims actually imported, not merely presence of citations.

Do not infer global deadlock freedom, scheduler independence, fault tolerance, transport reliability, physical ownership, security or application correctness from local typing. The ten-volume unification thesis remains a research hypothesis. Gate 8 is independent mathematical review only; Gate 9 is separate publication authority.
