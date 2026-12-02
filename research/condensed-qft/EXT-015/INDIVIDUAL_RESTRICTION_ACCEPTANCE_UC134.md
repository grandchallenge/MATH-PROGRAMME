# EXT-015 follow-on / UC134 — acceptance of the first restriction obstruction

**Disposition.** Accept [UC132](INDIVIDUAL_AFFINE_RESTRICTION_OBSTRUCTION_UC132.md) with the [UC133 critical review](AGENT_CRITICAL_REVIEW_INDIVIDUAL_RESTRICTION_UC133.md). For each nonzero full affine system with first weight $m$, every nonidentity transition fails canonical termwise restriction first in weight $m+2$ whenever the component map is nonbijective. Protected admission and exact readback follow this candidate record.

| Check | Evidence and result |
| --- | --- |
| Leading relative product | Associated grades of the two-sided bar have their first possible term at the sum of the module weights. At that weight every intervening algebra contributes just the common scalar. |
| Actual restriction defect | Tensor the right-module comparison cofiber of UC129 with the corresponding affine coefficient. Its first surviving grade contains a split shift of the first nonzero coefficient grade. |
| Classification and transport | Cutoffs keeping weights below $N\le m+2$ admit direct restriction and agree with transported restriction. A higher cutoff detects failure. The zero system and inclusions with matching components have direct restriction at all weights. |
| Exact controls | CONTROL run `b89d97253c0740a79116611cb9bda373` checked 1,500 matrix entries, 2,700 cutoff cases and 177,300 grade-degree rank evaluations on finite nonsplit examples. The first surviving grade was always two above the first coefficient weight. The public transcript at feed `fbfdde6a6aff34f1b8a4f22310e5ced34754ed7e` matched the output digest `034fa496d72b2c1ae27743c84a6ccc3f579617ea8a8f89a48d2fe39a8c070ded`. The theorem for arbitrary complete systems uses the bar and cofiber proof. |
| Sources and review | Frozen commit `f092b92eef048102fbebd73c9b3c5687af81f061`, proof blob `2b75b5b6cb76b4c9b69a6a0e6e09d9ea8e0221fc`, seven matched inputs and separate same-system critical review. |
| Environment | Local checks used isolated unpinned Windows Python with external GCL caches. The finite control used Bash and AWK through authenticated CONTROL. |

The maintained teaching account and public reader edition give the example beginning at weight three. The restriction theorem is for the declared model, and the original support comparison retains its separate UC088 scope.
