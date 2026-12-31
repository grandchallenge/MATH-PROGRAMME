# EXT-015 follow-on / UC137 — acceptance of sharp finite affine descent

**Disposition.** Accept [UC135](SHARP_FINITE_AFFINE_DESCENT_UC135.md) with the [UC136 critical review](AGENT_CRITICAL_REVIEW_FINITE_AFFINE_DESCENT_UC136.md). With weights below $N$ and none below $m$, the canonical comparison to compatible affine data through degree $n$ is an equivalence exactly when $m+2(n+1)\ge N$ on a nonempty open. Protected admission and exact readback follow this candidate record.

| Check | Evidence and result |
| --- | --- |
| Finite data and actual right adjoint | Use all ordinal maps among the retained degrees. Underlying totalization is right adjoint to extension of scalars on these diagrams. |
| Arbitrary partial systems | The first nonzero grade of a partial system is constant up to equivalence on the contractible index. Its totalization retains that grade. Conservativity and the adjunction unit give the counit equivalence. |
| Sharp cutoff | The punctured-cube fiber begins at weight $m+2(n+1)$ for a system with first weight $m$ on a nonempty open. The scalar pair summand proves genuine failure below the necessary degree bound. The empty-open diagram is constant. |
| Spatial transport | The finite right adjoint followed by collision restriction and affine extension works on arbitrary compatible partial data in range. Restriction and subsequent extension preserve the first grade of the truncation error. |
| Exact controls | CONTROL run `cf21545c1e574bf49ec9f015a54c7ddf` checked signed differentials and exact ranks modulo 101 for 60 cube cases, 2,546 basis terms and 260 grade-degree dimensions. The transcript at public feed `bb5630e4fe67921c726cc3c2896f6d2298d80031` matched output digest `296503a240303be736dacf7205eaa6cb07cfe69bd54676147cd73b4154ed2e04`. These finite controls test the cube calculation. |
| Sources and review | Frozen commit `69b05f5516b94a6e4fd8a92d6044fe382c0695f3`, proof blob `93853fa61b0efde24b4ac580e788626504e67e33`, seven matched inputs and distinct same-system critical review. |
| Environment | Local checks used isolated unpinned Windows Python with external GCL caches. The finite control used Bash and AWK through authenticated CONTROL. |

The maintained teaching account and public reader edition distinguish recovering a known system from extending arbitrary partial data. The original support comparison retains its separate UC088 scope.
