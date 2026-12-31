# Family 379 hierarchy replay: material review and documentary disposition

**Scope:** accepted exact formal endpoint; NO_CERTIFICATION. Review performed as a separate non_authoring_read_only logical pass, not independent certification or a fresh mathematical replay.

Subject article SHA-256: `05f3f16f4aa9c4d10b81236effa9904a651bd562879f4a275861f0b26ec1b549`.
Logical pass IDs: F379-20261209-PROVENANCE, F379-20261209-CHECKER-SEMANTICS, F379-20261210-EDITORIAL.
Exact execution evidence: [tracker comment 7569679501](https://github.com/grandchallenge/MATH-PROGRAMME/issues/2850#issuecomment-7569679501).

## Statement and checker

Publisher source: openai/math commit 3344da59991ed94f9ba711217b29c1d760badfa6, tree ce9e13b482e0ca6a1ca030a4f15294aae7978107. Challenge blob 3d83fc143c44e8c8c01b163dcc84e898bc5aa01c; config blob 826e1a5af6e25a458cfb26c09580479b23b7cccf; solution blob 113ff541d3664db36bc20f3c477835f387ff785f. Endpoint OAI.Hierarchy.Valiant.strict_inclusions. The independent challenge defines exact formal polynomial families, polynomial bounds, expression trees, affine ABPs, circuits and Boolean summation. Its statement over every field is the three consecutive strict inclusions, not the explicit graph-witness growth rates or border estimates.

Comparator d03acab154d269c06e60e4de7e4cc85deebff94b; exporter 076e8e57707e813375e8f9da8bf989799ace9680; Lean 4.34.1 commit 5045d0056413266e57c625dcd7c365b10e377c52. Original pinned challenge preparation [run 45830340282](https://github.com/grandchallenge/MATHFORGE/actions/runs/45830340282), artifact 15122437337, archive SHA-256 7e72e5061b87e859fc27d379680222d713347e327962571e69a3ba976a02276a. Challenge export digest 7fd038ef781f471adbefaeb3655487837ff22923adb95ff9ebb9998cbb05f776.

Review of retained parser.diff and checker.diff: replacing the whole-string stream with a file-handle stream does not change the NDJSON grammar; expression insertion requires the next consecutive index and stores exactly that expression at that index. For dense legal exports the two representations have the same lookup result by induction on insertions. Missing and repeated indices cannot silently overwrite entries. The original comparison and recursive dependency checks remain, including primitive constants and the declared legal axioms. Default kernel replay begins in a new empty environment; quotient post-check remains. External kernel configurations fail closed. The selected configuration requires no external kernel. No changes to theorem statements or proof objects. This is an inspection-based equivalence argument for the changed ingestion path, not a formally verified implementation equivalence theorem.

The retained local and remote controls reject statement mismatch, an illegal axiom, a synthetic forbidden axiom named sorryAx, and a duplicate expression index. Valid control accepted. The separately tested resource wrapper does not change checker logic. See exact diffs, controls and hashes in the accompanying evidence directory.

## Source reconciliation

The retained publisher tree has 190,020 checked tracked blobs, zero changed and zero missing. All 59 dependency commits match the manifest. The 27 published compatibility patches account for 760 changed/added/deleted paths: the audit applied each exact pinned patch to a temporary Git index and compared expected post-patch blob identities to retained content, rejecting unexpected tracked changes. No missing or unexplained tracked-source changes in this scope. Total 228,214 tracked blobs including exporter. Exporter source differs solely in its lean-toolchain from 4.34.0 to 4.34.1. The source-audit.jsonl records pre-patch deltas, and source-reconciliation.json records the exact patch reconciliation. This is a retrospective check of retained bytes, not a historical derivation certificate for every cached object. The kernel accepts the actual exported terms independently of intermediate compilation provenance.

Manifest SHA-256 b0848e3682e0e50761a717d4ea92a40321db8d695a22d3790b3e8b8b13814168. Original solution export SHA-256 7b7e6bafa4c5036367650ca9c78b15d78147e486de6be5df750c8f46435feee5; compressed SHA-256 303c68688c2f4a272a0dd5280c81183df89dbe3f6668a887d85e351a697f900c. All 61 chunk digests matched. No original proof recompilation.

## Actual result and limitations

The exact optimized binary digest 7243ecddb7db78b5b71e9f6f1b90aee8d523fe3ea93b270ccddae05c2ab3583a was checked before replay. Bundle SHA-256 4bee2163d217730e15f9630c815b94a1d0f8093f86fdbc2bd856e9b592f88f8a. Replay began December 9 06:21:02 UTC, accepted 20:43:08 UTC; terminal result captured and runtime released at 20:43:22 UTC. Exit 0, peak RSS 26,905,124 KiB. Exact full log SHA-256 d29faf2652cbc632777bd7979cc899ff17b286e7ef809fed5683742233a21488. Terminal JSON SHA-256 fcc858ae824c349e26855f4e14e045d77c62fea1c663509699d78973e1c53ef3 and 4,048 diagnostic snapshots SHA-256 27d0720ecc4ab0b74d97c46bbf428f364d08a8e22aa17cb47afdd804e5f4d719 retained on CHAD. The evidence directory contains the compact terminal and control records, patch reconciliation, exact diff and transfer receipts; the large exports and full diagnostic snapshots remain in the retained evidence vault.

The local optimized-checker build used an isolated home-directory workspace rather than the mandated SSD launcher; this placement deviation is recorded and is not a precedent. The recovered split replay was not the original single-run hardened procedure. No claim of independent attestation, MATHCERT disposition, full-paper correctness, or certification. Prior original matrix replay remains unchanged. No extra scientific replay is required for this documentary admission.

## Editorial review

The article adds three levels of explanation, distinguishes witness strategy from formal endpoint, explains polynomial families and reuse, retains the earlier matrix evidence and source links, and states the verification method and its limits. The article is suitable for ordinary protected editorial admission at the stated digest; no new mathematical claim status is authorized. Earlier matrix editorial review remains in the historical record.

Disposition: ACCEPT_SCOPED_DOCUMENTARY_RECORD, subject to protected admission and live publication readback.
