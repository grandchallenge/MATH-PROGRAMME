# CM solid tensor localization and relative derived acyclicity

Status: bounded internal formal reconstruction; author-side replay complete. This is not independent certification or a public claim promotion.

## Result

For the actual full solid subcategory and its previously constructed reflector, this packet establishes:

- The defining free-solid unit tensored with a free profinite probe induces a Hom bijection against arbitrary sums of genuine free-solid objects.
- The internal Hom from a free profinite probe into a solid target is solid; its restriction to solid targets preserves finite colimits (and is left exact by the right-adjoint construction).
- For arbitrary ambient modules, precomposition by the reflector unit induces an isomorphism on internal Hom into solid targets. Day's reflection theorem gives tensor localization and solidness of internal Hom into a solid target.
- The actual solid category carries the coherent symmetric closed monoidal structure from localization at the morphisms inverted by the reflector. Solidification is strong monoidal. The localized tensor is isomorphic to the solidification of the ambient tensor. Genuine free-solid probes tensor to the genuine free-solid probe of the product of profinite spaces.
- Relative Ext acyclicity against every solid target implies vanishing of every positive left-derived solidification functor. This applies to free profinite probes, free-solid probes and the ambient images of solid projectives. Solidification also preserves ambient projectives.

## Proof mechanism

Finite support on the generator sums reduces the free-probe comparison to the previously proved single-generator comparison. Genuine solid presentations and all-positive-degree probe Ext vanishing transfer the comparison to general solid targets. Stonean generator detection upgrades the result to an isomorphism of internal Hom objects for the actual reflector unit. The monoidal structure is then obtained from Mathlib's monoidal localization and reflective closed-category results, rather than postulated.

For derived acyclicity, vanishing of the relative Ext-one class extends the reflector unit on the kernel across a short exact sequence. Adjunction makes this extension a retraction after reflection, so the reflected sequence remains short exact. Dimension shifting propagates the relative acyclicity through all syzygies of an actual ambient projective resolution. Applying the reflector therefore gives zero positive homology. The argument does not assume an ambient splitting or ambient projectivity of solid projectives.

## Evidence

Protected base: `619ab90e2ccf674116955f2ec4f2d9952172af51`.

Pinned Mathlib: `79d0395a1825a6264ad5d269e35e60537518955e`; Lean 4.33.0-rc1.

The five new modules contain 528 lines. Exact inherited Git blob identity was verified for 385 files, including project pins. Inherited SHA256 manifest digest: `61fd3b179b90523e25b40749dd028fdade8dd00650b547359f41be02a801cb39`.

Local execution capture: `781bfe5d5fab41d1a27c1930fab15394`. Sequential replay exited zero with no warnings, errors or sorryAx. All 22 printed theorem/definition axiom reports contain only propext, Classical.choice and Quot.sound. The capture is local author-side execution, not independent attestation.

| New module | SHA256 |
|---|---|
| CMDGCondensedCM4P3CMTensorGeneratorSum | 5ab3c823963ae7b0835f3feb8945793cf6e2163948f487c7cdb0b5eb2e53d32c |
| CMDGCondensedCM4P3CMTensorSolidTarget | 496f3d34852a27a97d0616130ded6030e6b59416f0210c032e9e02cf041fb0f3 |
| CMDGCondensedCM4P3CMTensorLocalization | b948d7437930bb4dc3e606d36428397e9b04a25d42404576226ef1de45e953d4 |
| CMDGCondensedCM4P3CMSolidMonoidal | e3a1baa1b7d8a26bd5bdd6503c7e8f4db70284bb2a828af972a04e11fc985dc3 |
| CMDGCondensedCM4P3CMSolidifyDerivedAcyclic | 3d19420db1c55575210e2c6455fb83c262d7f1975ec16c31b3ba6ec0d3291110 |

## Boundary and next target

This is an underived coherent tensor localization together with a derived solidification acyclicity bridge. It does not yet establish the derived tensor comparison, derived monoidal equivalence, finite Tor amplitude, closure of the bounded derived category under derived tensor, or unbounded derived compatibility. In particular, projectivity alone is not used as a substitute for flatness.

Next prove the precise tensor-acyclicity and resolution comparison needed to identify the derived solid tensor with derived solidification of the ambient derived tensor; state boundedness conditions separately.
