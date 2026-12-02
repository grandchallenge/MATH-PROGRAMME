# CM: bounded measure algebra

Human Steward direction, 2026-12-02: continue condensed mathematics formalization as a subsidiary research lane, independent of the pace of CMDG's dependency-graph objective. [Live CM task #3924](https://github.com/grandchallenge/MATH-PROGRAMME/issues/3924). CMDG's charter and mathematical certification boundaries remain unchanged. Reuse the existing formal library and source identities; no new repository or toolchain. CM results can become CMDG inputs when needed, not automatic new graph obligations.

## Mathematical result

For the actual positive-power coefficient families of tranche 048, the cost of a sum is bounded by the sum of the costs, by the absolute-value triangle inequality at each coefficient and summation over the finite prefix. Negation preserves cost; zero has zero cost. If a family is bounded at a radius, it is bounded at every smaller nonnegative radius with the same budget, because each positive power is monotone. Allowing larger budgets also preserves membership. Consequently the union over real budgets, for each nonnegative radius, is an actual additive subgroup of the integer coefficient product. A fixed ball is not generally an additive subgroup.

This is the beginning of an additive bounded system, not a proof of analytic exactness or a comparison with the historical real p-measure object. Next establish the bounded maps and naturality on finite quotients and the genuine profinite limit; then address the uniform lattice splitting estimate. The historical LTE and the 2026 broader analytic-ring source remain distinct.

## Checked formal statements

The new file `CMDGCondensedCM4P3DerivedCM5LiquidMeasureAdd.lean` in the existing pinned fixture proves radius and budget monotonicity (`ballSet_mono`), cost subadditivity (`prefixCost_add_le`), negation invariance (`prefixCost_neg`), bounded addition (`add_mem_ballSet`), and constructs `boundedCoefficients` as an `AddSubgroup`. The remaining auxiliary zero and negation membership statements are included.

Lean 4.33.0-rc1, mathlib 79d0395a1825a6264ad5d269e35e60537518955e. Local SSD replay succeeded (capture 2f4e3e0b6c0b495682228eae0e0fa103); the three printed endpoints depend only on propext, Classical.choice, Quot.sound. The six CMDG source files in the import closure, including the new file, plus the toolchain and manifest bind to sorted filename/hash manifest SHA-256 497d784bb3e1280ce27cd414af9c5661d51e168669388418dddf078d71c01001. Predecessor files and environment compared against protected main fc11495858d20b2015b82377244d6fc1d12e10f8. New source SHA-256 8a5b737a0769250447b4151d7cea6df6752d49427b9e2ce9b15c571f0e520d84. Author-side replay is not independent certification.

The public reader explanation is in [Condensed Mathematics for the Perplexed](https://grandchallenge.ai/MATH-PROGRAMME/CONDENSED_MATHEMATICS_FOR_THE_PERPLEXED/).
