# CM: Kernel/cokernel Ext vanishing equivalence

## Checked result

For an arbitrary map $d:P_1\to P_0$ between ambient generator sums, the simultaneous free and solid probe vanishing test in degree $q+3$ on the kernel is equivalent to the corresponding degree $q+1$ test on the cokernel, for every natural number $q$.

This follows from the two short exact sequences through the ambient image of $d$. In each sequence, #3945 establishes vanishing in the two adjacent positive degrees on the middle object. Exactness of the covariant Ext sequence then proves both implications. The proof transports the tests along the genuine kernel and cokernel comparison isomorphisms.

In particular, the degree-one cokernel test is sufficient for the previously constructed conditional Abelian instance. This is a change of formulation, not a proof of unconditional closure. No solidity of the ambient image or cokernel is assumed.

## Verification

- Parent: 93f00cbb9b0893fc911d1ff381b18b59a1ae95ff (#3945).
- All 339 source files in the parent's recorded transitive closure matched its SHA-256 manifest before checking.
- New file: CMDGCondensedCM4P3CMKernelCokernelExt.lean.
- SHA-256: 957fbadc725a2be903aabcb4887ee41603dc0a3d0b9c87cd091a76bf608c644b.
- Pinned Lean v4.33.0-rc1, Mathlib 79d0395a1825a6264ad5d269e35e60537518955e.
- Author-side CHAD execution capture: 9355f4ee82ba4618af46b09c4dbbb770; exit 0.
- Both endpoint declarations depend only on propext, Classical.choice, Quot.sound.
- A missing shared-cache dependency prevented the initial check. A private SSD overlay restored missing pinned Mathlib objects without modifying the read-only shared cache. No independent replay or certification is asserted.

## Next mathematical obligation

Prove positive-degree acyclicity in degree one for both probes against arbitrary ambient cokernels of generator maps, or discharge the equivalent kernel criterion using real and circle lifts. The known generator-sum calculation alone does not give either conclusion.
