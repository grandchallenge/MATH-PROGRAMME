# EXT-015 follow-on / UC161 — acceptance of stationary power-law composition

**Disposition.** Accept [UC159](STATIONARY_POWER_COLLISION_COMPOSITION_UC159.md) with the [UC160 critical review](AGENT_CRITICAL_REVIEW_STATIONARY_POWER_UC160.md) for protected admission.

| Obligation | Verified result |
| --- | --- |
| Stationary singularities | Compact power/logarithmic densities with integrable primitive powers and finite distributional derivatives compose at every formal weight. |
| Simultaneous collisions | One resolution handles scalar regulator collisions and independent hidden density walls. The full density has strictly positive order at every face over positive regulator. |
| Whole-family consistency | Operations act on actual positive families, preserve the same uniform rapid relation and give a strong joint distributional finite readout. |
| Nonzero controls | The one-cusp example gives a finite value of $1/(2\pi)$ per fixed two-contraction matching. The two-cusp example gives a nonzero joint finite coefficient after a fourth contraction. |
| Evidence | Reviewed commit `8c43d6eb7f5c0ff58730550f9c65002a28c3334f` and exact proof blob `feb8fc09da87bb2d1a9cfcb4ef329839fea72375`. The local checks use the existing isolated unpinned Windows environment and external caches. The seven-page reader PDF was locally checked at SHA-256 `62c8cfd8ecd39e1f669565d5dfbefe5482cbdaf106c7f3eb990df3188e3b14e9`. Protected admission and public readback follow. |

The next composition check is the coupling of these controlled densities to general hidden distributions. Test projection only over the arbitrary distribution variables, including the active power-density walls along with the regulator collision constraints. The local shear should leave the active density normals fixed while making the arbitrary variables passive.
