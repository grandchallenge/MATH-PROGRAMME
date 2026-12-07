# CM real-kernel localization (008)

For each explicit generator-sum map, the global real-product kernel obstruction is replaced by a finite-rectangle sufficient criterion. Compact-box Ext vanishing in degrees one through three, together with circle-product Ext vanishing in degree four on compatible finite rectangle kernels, suffices for degree-three free and solid probe Ext vanishing on the global kernel.

The natural zero-section formula for the real-box Cech Hom contraction restricts to subobjects of a generator sum by monomorphism cancellation. All compact-box Ext classes into the global kernel factor through compatible rectangles by the admitted compact-free support theorem. Bounded tower induction transports term acyclicity through the box Cech resolution; finite coproducts and the reduced Breen–Deligne resolution then transport it to arbitrary real products. Reduced term Hom vanishes by embedding the kernel in the source sum. Free probes are retracts of zero-radius boxes, eliminating the separate free-probe condition.

Neither remaining acyclicity input is proved. Finite rectangles have finitely many generator summands, not necessarily finite coordinate rank. No unconditional abelian closure or independent certification is asserted.

## Evidence

Parent #4156 merged at `512d3960f5bbd974a75670470445c00f1cf2f58b`; source base `123d7521dd5347586f02c458ab3fdab001874d62`. All 344 inherited Lean source hashes match; closure manifest SHA256 `03bd7615bf3e05eee74d5f3f20673e62119fd2394c01191f8e4e965c418bdec3`. Lean 4.33.0-rc1; Mathlib 79d0395a1825a6264ad5d269e35e60537518955e. Governed author-side SSD replays f7af534eaef544ed9ec6c94cdd520187 and 1a5426cb128447358ffe0c0c58d5b432 exited zero. All eight printed endpoint axiom sets contain only propext, Classical.choice and Quot.sound.

| Module (CMDGCondensedCM4P3 prefix) | SHA256 |
|---|---|
| CMRealBoxKernelSupport.lean | `ef8b3380769b798ecbf09b6b860f9dfb96473d81efbe26c45a8716913fae82bd` |
| CMRealKernelLocalization.lean | `c9eaad8dbf2d3cf3a65f54c05cc42eacc350a62ce52ee3baccd995a1a67c4f1e` |

Next independent obligation: represent finite rectangle kernels by row-finite integer matrices and prove the remaining bounded acyclicity inputs.
