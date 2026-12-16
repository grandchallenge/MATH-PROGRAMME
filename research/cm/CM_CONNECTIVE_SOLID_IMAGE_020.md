# CM intrinsic connective solid image and internal projectivity

## Disposition

Locally Lean-verified, subject to protected admission of CM-018 and CM-019. Not independent certification.

## Theorem

The actual nonnegative derived image is the standard cohomological bound at zero (equivalently, homological connectivity). An ambient connective derived object is in the essential image of the fully faithful exact derived solid inclusion if and only if all its homology objects are solid. Equivalently, the unit of derived solidification is invertible. The bundled equivalence identifies the actual connective solid derived category with the full subcategory of connective ambient objects having solid homology.

## Proof

For any ambient object with solid homology, every finite cohomological truncation above a given degree has solid homology and is bounded on both sides. The already verified bounded essential-image theorem therefore places it in the derived solid image. Apply this to the object and to its reflection. The reflection unit induces bijections on maps into both truncated objects by the adjunction. The universal property of truncation forces each truncation of that unit to be invertible. Homology detects isomorphisms, so the original unit is invertible. No completeness or convergence of an infinite Postnikov tower is assumed.

## Internal mapping algebra

For every solid projective P, the actual solid internal Hom functor out of P is exact. Given an epimorphism E to B, choose a projective cover of the internal Hom from P to B. Its adjunct lifts across E to B because the tensor of P with the projective cover object is projective. Currying shows the internal-Hom map is an epimorphism. Since internal Hom is right adjoint, it preserves finite limits, and the epi result gives finite-colimit preservation.

## Principal endpoints

- CM.nonnegativeDerivedObjects_iff_isLE
- CM.truncGE_precomp_bijective
- CM.truncGE_map_isIso_of_precomp
- CM.isIso_of_truncGE_map_isIso
- CM.boundedSolid_isConnectiveImage
- CM.connective_solid_unit_isIso
- CM.connective_solid_essImage_iff
- CM.connectiveSolidEquivalence
- CM.solidProjective_ihom_preservesEpi
- CM.solidProjective_ihom_preservesFiniteColimits

## Scope

This closes the connective essential-image theorem, with no finite homological amplitude requirement. It does not assert the unrestricted unbounded equivalence, nor representability of the internal mapping object for arbitrary complexes. The unrestricted derived internal Hom may not be connective; the connective right adjoint must account for the truncation at degree zero.

## Exact evidence

Protected baseline at source verification: 11447d7ba394de7b0ffdbbf698f7ca2103beee3f.
Exact prerequisite CM-018: 7b2793c621aec5f30c7a0e5ced9c3946f682628e (PR #4366).
Exact prerequisite CM-019: ecee32ee95228d18c5a5e10dd0d3eb97a8c2ca62.
Lean 4.33.0-rc1; Mathlib 79d0395a1825a6264ad5d269e35e60537518955e.
439 inherited source identities including 18 CM-018/019 sources. Source check capture d822aee42d4344448fcbea8373d45628.
Inherited manifest SHA256 84aeadd0b227fd285a74c42b9e4df9d9ca9adf246354c9d9fed41da9ac6aacfe.
New manifest SHA256 442a84a4f8df8330b50aa4eeb4603c1a1fab8db5635f398960ae419937a8c69a.
Complete ordered replay capture 3a7c57046e3141a1818ea0ddaa1e9df6; exit zero, 19.667 s; six modules, 356 Lean lines, 13 endpoint axiom audits, only propext, Classical.choice, Quot.sound. No errors, warnings or sorryAx. Local execution, not independent attestation.

## New source SHA256 identities

```text
f9f925d2ab31290f8b24d272534dd8617dbeafbda47fce2e4a14da11f5b4c9e5  CMDGCondensedCM4P3CMConnectiveSolidEquivalence.lean
05212e3f10b22a12cb04b7faee56735ee085a53074d20f5d138330dd6e75883e  CMDGCondensedCM4P3CMConnectiveSolidImage.lean
949f7058246a8719f86a87687b69fdd1e4a612f52ef9f577e4decca33c949a9f  CMDGCondensedCM4P3CMConnectiveTBound.lean
e4505ca91e41d95d05fc0b68da7bcadf11ee18dc31546e55f1fab691350cdfe6  CMDGCondensedCM4P3CMIntrinsicSolidImage.lean
f7cac28cde56d13ef2c691cb07cdd6b2c382cf308314e8a072160ee0756db3da  CMDGCondensedCM4P3CMProjectiveInternalHom.lean
69265101595e80618f47637bbc2ebd3e34ab84009e6d3e63c13eeb4f89e2cef4  CMDGCondensedCM4P3CMTruncationDetection.lean
```
