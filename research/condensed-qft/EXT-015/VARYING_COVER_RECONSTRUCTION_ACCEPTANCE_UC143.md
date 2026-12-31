# EXT-015 follow-on / UC143 — acceptance of complete reconstruction with varying covers

**Disposition.** Accept [UC141](COMPLETE_RECONSTRUCTION_VARYING_COVERS_UC141.md) with the [UC142 critical review](AGENT_CRITICAL_REVIEW_VARYING_COVER_TOWER_UC142.md). The complete collision coefficients can be recovered from coherent finite presentations whose physical covers and affine depths vary with the weight cutoff. Protected admission and exact readback follow this candidate record.

| Check | Evidence and result |
| --- | --- |
| Actual comparisons | Move to the common patch refinement at the lower cutoff and the smaller retained affine degree. Naturality and transport identify these maps with canonical cutoff maps and give the full coherences. |
| Reconstruction | The category limit of the finite patch equivalences recovers complete filtered modules, coherent actions and all maps. Any cofinal sequence of adequate presentations gives the same answer. |
| Operations | Restriction is compatible with the common refinement. Separated products are computed with the shared vacuum at each cutoff. |
| Hostile example | Unboundedly many components can contribute over the full weight range. No Weiss cover refines the first single-component presentation in the example. |
| Exact controls | CONTROL run `95f249d1d7fb4419abb9a38ecd3b4595` checked seven varying cover stages and 11,424 adjacent common-refinement patch pairs. The public transcript at feed `e16f7cc065354b5b9fbdcfd44d99e2557d530169` matched the source and output digest `ee543221d252811964271dc41c19dc2e9a27f2034ca4f77a677d15d943a61c70`. This is an exact finite support control. |
| Sources and review | Frozen commit `4bd45771104d7d001e71bed4b31df46d7792d458`, proof blob `d4b3749bd40a54454a4c4cf9bd145d90cf946a87`, seven matched inputs and distinct same-system critical review. |
| Environment | Local checks used isolated unpinned Windows Python with external GCL caches. The finite arithmetic used Bash and AWK through authenticated CONTROL. |

Together with UC138, this gives the finite-to-complete reconstruction of coefficient systems on the declared model. The teaching guide and reader edition give the comparison of successive covers. The original support comparison retains its separate UC088 scope.
