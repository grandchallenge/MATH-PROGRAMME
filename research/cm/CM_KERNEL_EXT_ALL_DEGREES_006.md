# CM: All-degree finite-rectangle support for free probes

## Result

For every map between arbitrary ambient generator sums, every profinite source T, and every natural degree q (including zero), each Ext class from the free condensed object on T into the kernel of the map is a pushforward of a class into a finite-rectangle kernel.

The proof introduces a finite class of projectives whose maps into the chosen ambient generator sum have finite target support. This class contains the free objects on the Stonean presentations, contains zero, and is closed under binary biproducts. The existing general finite-projective partial resolution machinery applies.

A simultaneous induction establishes partial resolutions of every finite length for every free-profinite object and every genuine Čech syzygy. The augmentation term is projective; the higher relation terms are free on profinite spaces but are not asserted to be projective. The cokernel closure lemma for finite-projective partial resolutions is applied first to the augmented sequence, then to every syzygy sequence.

For a source admitting a partial resolution of length q in the finite class, degree-zero support follows by cancellation of its projective cover. Positive-degree support follows by contravariant dimension shifting across that cover and naturality of the Yoneda boundary. This gives the desired theorem by induction on q. No commuting Ext with an arbitrary colimit is assumed.

## Exact boundary

The free-probe part of finite-rectangle transport is now unconditional in all degrees, including the required degree three. The corresponding solid-probe transport and finite-rectangle kernel acyclicity have not been proved here. In particular, a free-solid object is not assumed to have an ambient finite-projective resolution. Analytic real/circle arguments remain relevant.

## Verification

- Parent #4004: 27dbf0da0a780238f4b5d9108f2d95a0950f83ac.
- All 339 files in #3945's source closure and the #4004 Lean file matched their recorded SHA-256 values.
- New file: CMDGCondensedCM4P3CMKernelExtAllDegrees.lean (140 lines).
- SHA-256: 16561fed73a2a6072c3593544e609b515c11647e8e39161300ebc0f83aeb5a3e.
- Pinned Lean v4.33.0-rc1 and Mathlib 79d0395a1825a6264ad5d269e35e60537518955e.
- Author-side CHAD execution capture: 22f5254ae4a34c93afc615b0f9470c33, exit zero.
- Endpoints free_syzygy_fp and free_kernelExtSupport depend only on propext, Classical.choice, Quot.sound.
- No independent replay, certification or protected admission is asserted.
