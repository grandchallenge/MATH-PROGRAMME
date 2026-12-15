# CM derived reflective localization

## Disposition

Locally Lean-verified for the actual nonnegative derived categories. Protected admission pending prerequisite CM-018 (PR #4366); no independent certification claimed.

## Mathematical result

The strong symmetric monoidal derived solidification constructed in CM-018 is left adjoint to the derived inclusion of solid objects. The latter is fully faithful, and the counit is invertible. Derived solidification is a localization at its inverse image of the isomorphisms. Its unit is invertible precisely on the essential image of the derived inclusion. A natural isomorphism identifies this inclusion, after forgetting the nonnegative bound, with the exact inclusion's actual mapDerivedCategory. Every object of its image has solid homology in every degree.

## Proof mechanism

- Enlarge the ambient model terms to the relative Ext-acyclic objects (positive Ext into every solid object vanishes). This class contains ambient projectives and the images of solid projectives, is invariant under isomorphism and closed under binary biproducts.
- Solidification carries these terms to solid projectives. It preserves quasi-isomorphisms of nonnegative relative-acyclic complexes, using epimorphic projective replacements and homotopy invariance.
- The degreewise ordinary solidification unit and counit restrict to the model categories and satisfy the adjunction triangles. Both functors preserve model quasi-isomorphisms. Localizing the actual adjunction gives a derived adjunction, whose counit is invertible on models and hence everywhere.
- The tensor-closed probe model class embeds into the relative-acyclic model class. Uniqueness of localization lifts identifies the new left adjoint with CM-018 derivedSolidification. Transport the adjunction along this natural isomorphism.
- Extension by zero commutes naturally with additive functors, by the explicit comparison on each option-valued degree. The exact derived functor factorization and this comparison identify the right adjoint with the restriction of the ordinary exact inclusion.

## Principal endpoints

CM.relativeModelAdjunction, CM.relativeDerivedAdjunction, CM.relativeDerivedCounit_isIso, CM.derivedReflectionCompare, CM.derivedSolidificationAdjunction, CM.derivedSolidInclusionFullyFaithful, CM.derivedSolidificationLocalization, CM.derivedSolid_unit_iff_image, CM.mapExtendFunctorIso, CM.derivedSolidInclusionCompare, CM.derivedSolidInclusion_solidHomology.

## Scope

The theorem is on nonnegative chain representatives (homologically connective objects); it is not an unrestricted unbounded derived adjunction. The converse assertion that every nonnegative ambient derived object with solid homology is in the image, beyond the previously verified bounded case, is not proved here. Derived internal Hom and its tensor-Hom adjunction are not yet constructed.

## Exact evidence

Protected baseline at source verification: 2ba390dee4db524bc292c1bafa9331060c721473.
Exact CM-018 prerequisite candidate: 7b2793c621aec5f30c7a0e5ced9c3946f682628e, PR #4366.
Lean 4.33.0-rc1; Mathlib 79d0395a1825a6264ad5d269e35e60537518955e.
429 inherited files (including 13 from CM-018) verified against these two exact revisions. Identity capture 019f67a3bf7840f893bb8ac845f30a03.
Inherited manifest SHA256 95b27c0a96563267ea8919eecbf910d8fcc72ea9c9034cd76a5b5ca4bd46dcda.
New source manifest SHA256 43579dca8f569dabbfd497f61f9bb371565682baef24072630c021bd62fdc003.
Complete ordered replay capture 0ef04296ab2b44988572fe7faab49ef1; exit 0; 18.359 s. Five new Lean modules, 418 lines, 14 standard-axiom audits. No compiler errors, warnings, or sorryAx. Local execution, not independent attestation.

## New source SHA256 identities

```text
810b49a44536062b1cc4e3b6fdbc89aafb62e53cde31ddec4849aa1de35f3e65  CMDGCondensedCM4P3CMDerivedReflectionAdjunction.lean
1fcd74f9252ac30b377039616e5df335d97165dcc398cdf1ac459e2608765ed8  CMDGCondensedCM4P3CMExactDerivedInclusion.lean
9d7d2f38d69d44e7a3e61598b4a28276565e716598208bc821f8a37e8e5763f5  CMDGCondensedCM4P3CMExtendFunctorComparison.lean
54f2c42f0dcbbc20c11e87dd302a4babee4c00df5b791f0a68600388c86dfefc  CMDGCondensedCM4P3CMReflectiveDerived.lean
120f07b4351cc4510a91f67f8971c9becd9891bc5a84d460179b04ba55bc96de  CMDGCondensedCM4P3CMRelativeModelAdjunction.lean
```
