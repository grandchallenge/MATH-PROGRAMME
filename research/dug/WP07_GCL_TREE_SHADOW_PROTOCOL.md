# DUG WP07 — GCL operational shadow 001: exact edit-footprint reuse

Bounded non-operative test of the Dec 8/10 direction to use real institutional workload, not another numerical benchmark. Complements AETHER GCL flagship SR03, which found no economic advantage for general semantic evaluation over direct coordination. Existing GitHub custody, protected gates and AETHER authority unchanged. No new service. No queue changes.

## Frozen data and question

Observe latest 80 merged MATH-PROGRAMME PR records from GitHub, retaining public number/title, declared base/head SHA, merge SHA and timestamps as returned at capture. Retrospective observed metadata, not evidence of contemporaneous heads at creation or genuine concurrent eligibility. Group by same observed base SHA; include all distinct pairs where both candidate heads descend from that base and are locally available. Record exclusions. These are actual research changes, not simulated modifications. Compare whether the two candidate tree transformations would yield unresolved entries in Git's trivial three-way tree merge at that exact base. This is a narrow structural preflight, not full textual mergeability, build correctness, semantic compatibility, authority, review validity, or certification. Open PR current-main attempt was abandoned because local ancestry/availability was not established within bounded calls; no live admission verdict.

## Contract

For leaf paths without a cross-candidate ancestor/descendant collision, each path's tree entry is its mode and object ID (or absence). A single changed entry commutes with unchanged entry; two edits with identical resulting entries also agree; different results at the same path remain unresolved by the trivial three-way rule. A cross-prefix collision falls back to native Git. The lazy arm initially acquires only changed path names. If paths are disjoint and no cross-prefix collision exists, no object-level comparison is needed. Otherwise acquire raw diff records on demand. Key all retained facts to exact base and head; no reuse across unverified versions.

## Comparators and measurement

Native: actual git read-tree -i -m with private temporary index, then git ls-files -u; independent reference for unresolved path set. Cold: reacquire raw diff for both candidates every pair, exact comparison and native fallback. Eager retained: acquire each raw diff once per exact identity, reuse across pairs. Lazy retained: path-only first, acquire raw records only on overlapping or cross-prefix paths, reuse both. All four must produce identical unresolved-path sets for every fixture. Record actual child-process wall time, local output bytes including stderr, command counts and native temporary index file sizes; no claimed network traffic or total physical I/O. Acquisition of PR metadata common and separately disclosed. Cache setup charged inside each arm, no artificial repetition. No timing superiority claim from one short run or uncontrolled OS caches. Primary comparison lazy vs eager retained, not cold or native alone. No new semantic kernel; a direct Git-based implementation.

## Scope

Read-only shared object store; no fetch intended, no shared index, worktree, ref or branch changes; only private temporary indices. No hooks or builds. Commit evidence to existing DUG candidate branch under protected review. All PRs observed after merge, so findings do not establish actual avoided failures, time saved in production or historical readiness. This is an operational data replay and a possible future preflight, not deployment. No credit for results already explained by ordinary memoization/path intersection. Report negative economic outcome as such.
