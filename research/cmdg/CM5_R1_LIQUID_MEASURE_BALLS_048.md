# CM5 R1 tranche 048: the actual liquid measure objects

## Terminal target and source lock

Following the Human Steward's 2026-11-29 directive, the proposed exact CM5 capstone is Theorem 6.5, p.35 of Peter Scholze, *Lectures on Analytic Geometry*, May 2026, joint mathematics with Dustin Clausen. The original Liquid Tensor Experiment (LTE) challenge is a mandatory intermediate target, not a substitute for all assertions of Theorem 6.5. Source-concordance and selection intake: https://github.com/grandchallenge/MATHFORGE/issues/657. This is not an independent disposition.

- Source PDF: https://people.mpim-bonn.mpg.de/scholze/Analytic.pdf ; 992948 bytes, SHA-256 1d9fe538cfae023ecae4cac8cfc62fb307dbe4b8a06c8514e1bf8ec422224f8b.
- Historical LTE repository commit ee4795874a99ea5f9d85bd0b364425f07b932377; src/challenge.lean SHA-256 d426789da3e4d4a9f002fcff35410e5734a805ed16a40a68c415a845fc3f3323; src/liquid.lean SHA-256 dfb9bb28588aa86483068952cb73c9a98533e28cc4d5bb2fc6ee0adbf0fc57e7. The historical proof is a comparison reference, not an imported trusted axiom or new GCL certification.

The 2026 source's Lecture IX uses Mac Lane Q complexes; the historical Lean 3 LTE proof uses a suitable bounded Breen-Deligne package. Do not identify these normed complexes just from their unfiltered homological properties. Theorem 9.5 and the deductions through 9.4, 9.1, 6.11, 6.9 and 6.6 require the quantitative constants and the analytic reductions. Theorem 6.5 additionally requires the analytic-ring and categorical assertions, with internal derived Hom as appropriate. The original challenge uses condensed abelian groups and p-Banach targets, not merely the comparison in condensed real modules.

## Executed mathematics

For a finite set S, the positive-power coefficients are integer arrays indexed by the positive powers of T and S. For every positive r and bound c, the finite prefix cost is the sum of the absolute coefficients weighted by r to the corresponding positive power. All prefix costs at most c are equivalent to summability and the full weighted sum at most c. This is the bounded positive-power model of the source p.56, with n=0 indexing T.

Each coordinate has an explicit integer bound, namely the ceiling of c divided by its strictly positive weight. The ball is closed in the product topology, and lies in a compact product of finite integer intervals. Hence it is compact and totally disconnected, and has an actual Profinite object. Pushforward along a finite-set map sums the coefficients in each fiber. The triangle inequality and partition of the sum prove that this pushforward never enlarges the cost. Identity, composition and continuity are verified.

Taking all discrete quotients of a profinite X gives a genuine diagram of these objects, with an actual limiting cone in Profinite. This realizes the bounded inverse-limit family of Lecture IX at the level of profinite objects. The coefficient shift dropping the first coefficient models the T-inverse action on the positive-power quotient; its cost enlarges by at most the factor 1/r. This action is natural under finite pushforward and is lifted to the limiting object with the specified projections. No positive-power representative is treated as an unrestricted Laurent module.

## Formal endpoints and evidence

Four new Lean modules in CMDG-NAT-CONCORDANCE-001, prefix CMDGCondensedCM4P3DerivedCM5LiquidMeasure:

- Balls: ballSet_compact, measureBallProfinite.
- Push: push_prefixCost_le, ballPush_comp.
- Limit: ballSet_iff_summable, measureBallDiagram, profiniteMeasureBallIsLimit.
- Shift: shiftDown_mem, profiniteShiftDown_projection.

327 Lean lines; all four modules compiled on the dedicated Lean SSD, exact source closure five CMDG modules and identical toolchain and lake manifest. Source digest manifest SHA-256 4446278260b4ba834a04ad3df9fd996cb3bbe4aaa1f65bb793d256a0eb7aa204; endpoint SHA-256 08a7e7b93c5a9bcd204f254a0de2cabe0bf79af3d14ab9296996b35836e6dd27. Axiom audit: propext, Classical.choice (also printed as choice), Quot.sound only. Local captures e73875ba5136485e953e7f20869aac41, 60b02f93a96e4dbaae9acd024b9e2ecd, 39bf5c9f27d64462a0e87040875542cc, 09848018aacf4a468fa015e3a3dec19c; closure b8364355c16a48faac9abeb85a22c6b6. Native protected admission and independent review are separate.

## Dependency boundary and immediate next proof

Build the radius inclusions, additive structure of the union of balls, actual polyhedral-lattice coefficient model and its bounded finite-quotient transition maps. Establish the lattice splitting estimate of Lemma 9.8 with a constant depending on the lattice and splitting multiplicity, not on the profinite set or the varying bound. Lift finite splitting to arbitrary profinite S by compactness and cofiltered inverse limits. Then construct the normed cochain system and prove the controlled homotopy/quantitative exactness induction, with all constants tracked. The shift above is an ingredient of the normed T-inverse equivariance, not Lemma 9.2 or Theorem 9.5.

The unfiltered solid duality work (PRs 3886, 3891, now merged) does not prove the analytic estimates. General condensed realization of the Laurent quotient, p-measure comparison and p-Banach targets, bounded resolution, base-change, derived inverse-limit and analytic-ring transport remain open. No LTE or Theorem 6.5 certification is claimed. Existing R0 concordance and independent review remain separate obligations.
