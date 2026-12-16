# CM mixed ambient-solid connective derived mapping law

## Disposition

Locally Lean-verified. Pending sequential protected admission of the preceding exact proof packets. Not certification.

## Result

Write L for derived solidification and I for the fully faithful derived solid inclusion. For every pair A, B of ambient connective derived objects and every solid connective derived object C there is a canonical bijection

$$
\mathrm{Hom}(A\otimes^{\mathbf L}B,I C)
\cong
\mathrm{Hom}(B,I\mathcal H_{L A}(C)).
$$

Here the internal mapping object is the right adjoint furnished by CM-022. It has solid homology in every degree after inclusion into the ambient derived category. The left adjoint in the mixed tensor-Hom law is the actual ambient tensor by A followed by L. Its right adjoint is the intrinsic solid internal Hom out of L A followed by I. This is proved by composing the established derived reflection adjunction with the derived tensor-Hom adjunction, then transporting along the strong monoidal tensorator of L.

## Scope

All objects are connective. This represents the ambient mapping problem for solid targets without assuming ambient derived closedness for general targets or unrestricted unbounded closedness.

## Endpoints

- CM.mixedDerivedTensorHomAdjunction
- CM.mixedDerivedMappingEquiv
- CM.mixedDerivedMapping_solidHomology

## Evidence

Protected baseline 76f5dea3e5a8dbb2b407c919d0493f71312c868b; stacked prerequisite CM-022 4164159a3f96864920abc7fa8d8adf4030dfbd1c.
456 inherited exact source identities; manifest SHA256 f59cc37ac2089c8f4807be557b2bf288b91b1306678d072bd7f842c084f8d064.
New manifest SHA256 a00dab587d67a67df46338d17abd2b7e982872d59a3fcaf355fbcb18e9e08ff5.
Exact replay d8a7e4fb35f841318a745018adff1e40; exit zero; 44 Lean lines and three standard-axiom endpoints. No warnings, errors or sorryAx. Lean 4.33.0-rc1, Mathlib 79d0395a1825a6264ad5d269e35e60537518955e. Local evidence, not independent attestation.
