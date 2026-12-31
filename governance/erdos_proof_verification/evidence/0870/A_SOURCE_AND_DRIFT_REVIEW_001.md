# Erdős 870: bounded source reconciliation

**Original.** ErNa88 pp1,6,8 original exact h, f(n) maximal pairwise disjoint representations in Thms4/5, Problem3 refers f(n). Modern total at-most multisets differ, especially k>=3. Exact two pair representations are disjoint at fixed target except identical pair.

**Current.** Maintained #870 OPEN Dec21, negative external claim linked, no FC admitted. Cannot infer historical exact-h/disjoint counterexample from at-most-k theorem.

**New source.** Turturean pinned a732dee4fbbef41e8a300aef264a3bc1bf505862 actual June21-page paper, Theorem1.1, Props2.1,3.2,4.1; Larsen-Larsen arXiv2601.18507 actual Theorem1 exact pair count and no minimal exact order2. Turturean amplifies residue counts and handles k3 clustered shifts. Actual Defs.lean RepAtMost positive multiset, BasisAtMost eventual, LogRepLowerBound, ContainsNoMinimalSubbasis and target; Main.lean final proof, native exact head28247948505/job build success, raw logs unavailable. No kernel replay.

**Scope controls.** 100 target exact vs at-most test; 99 families sharing fixed summand demonstrate all vs disjoint counts. Not full theorem proof.

**Disposition.** Original source state OPEN_RETURNED unchanged; preserve all source/proof holds. No GCL certification or publication.
