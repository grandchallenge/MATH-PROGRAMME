# EXT-015 follow-on / UC140 — acceptance of joint coefficient reconstruction

**Disposition.** Accept [UC138](BOUNDED_JOINT_COEFFICIENT_RECONSTRUCTION_UC138.md) with the [UC139 critical review](AGENT_CRITICAL_REVIEW_JOINT_RECONSTRUCTION_UC139.md). For the declared free scalar, the exact physical cover bound and finite affine bound give one reconstruction from compatible patch data. Protected admission and exact readback follow this candidate record.

| Check | Evidence and result |
| --- | --- |
| Weight bands | At weights at least $m$ and below $N$, reindex the coefficients and use cutoff $N-m$. The equivalence preserves coherent module actions, algebra restriction and extension. |
| Joint reconstruction | Recover a collision module on each patch by finite affine descent, then glue the actions by the associative physical colimit over the common vacuum. Maps and compatibility data are part of the equivalence. |
| Restriction and products | The transported transitions, lower weight cutoffs and separated external products agree with the canonical comparisons. Empty intersections carry the common vacuum. |
| Independent sharpness | A one-patch cover tests the affine bound. Proper maximal subunions of disjoint intervals test the physical bound with unrestricted affine data. |
| Finite controls | CONTROL run `f29aa1e578ca4e11b7c33cb5d5d01345` checked 28,196 module actions, 337,848 nested cutoffs and 73,080 shared-vacuum coefficient grades. Output digest `347ed072f9d74143aa10b32a5f377301c25820904e2ea7ca95fba47b565d024d`. The invocation used the native public designation; the console row was pending at the evidence cut. The model controls test arithmetic and balancing. |
| Sources and review | Frozen commit `149ce6134ee15a0b9ebf7a4ec66a543a67e856ce`, proof blob `e94b3324e559a216260135482e442145a98bba3f`, eight matched inputs and distinct same-system critical review. |
| Environment | Local checks used isolated unpinned Windows Python with external GCL caches. The finite arithmetic used Bash and AWK through authenticated CONTROL. |

This completes the finite reconstruction result for the declared collision model. The maintained teaching guide and public reader edition explain both requirements with a working example. The original support comparison retains its separate UC088 scope.
