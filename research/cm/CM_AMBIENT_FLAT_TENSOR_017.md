# CM ambient flat tensor and localized associator

## Disposition

Locally Lean-verified on nonnegative chain complexes; protected admission pending. This is not independent certification.

The actual ambient condensed module tensor now preserves quasi-isomorphisms between nonnegative complexes when the other factor is termwise flat. Every ambient projective is flat. In particular, both intermediate projective replacements used in the reflected associator comparison are genuine ambient quasi-isomorphisms after tensoring with the remaining projective complex.

## Proof

* The free-forgetful counit is epimorphic by faithfulness. An ambient projective is a retract of a free condensed module. The previously established exactness of free tensor transfers to the retract.
* Finite diagonal projections and inclusions decompose the actual total complex in every degree. The signed differential has precisely the horizontal and vertical coordinate contributions.
* For a cycle from a projective source, its highest remaining row is a vertical cycle. Flatness and exactness supply a lift; subtract its boundary, which leaves higher rows zero. Finite descending elimination lifts the whole cycle. A projective cover of the cycle object then proves exactness of the total complex.
* Termwise flat tensor preserves short exact sequences of complexes by the finite diagonal coproduct. The acyclic kernel argument gives preservation of epimorphic quasi-isomorphisms.
* Projective replacements of source and target, the derived morphism bijection, and homotopy invariance extend this to arbitrary quasi-isomorphisms between nonnegative complexes. The natural involutive Koszul braid gives the other tensor position.
* For intermediate quasi-isomorphisms into the two tensor products, both localized denominator maps are invertible. The ambient associator roof is an actual isomorphism in the ambient derived category, uniquely characterized by its commuting square with the canonical total-complex associator.

## Relationship to the preceding comparison

PR #4352 established the reflected roof comparison with the solid associator. The new ambient denominator theorems and ambient roof identify the ambient localized model diagram that underlies that comparison. No relative-only equivalence is needed to invert the ambient replacements.

The construction is on iterated tensor models with projective outer factors. This packet does not assert a bundled monoidal structure on the whole derived category, a bundled derived solidification monoidal functor, the derived coherence laws, or unbounded K-flatness.

## Exact replay

Protected baseline: 3ad8600474de613628be30ecf429165da4a2b975.
Lean: 4.33.0-rc1. Mathlib: 79d0395a1825a6264ad5d269e35e60537518955e.
Inherited identity: 405 files; SHA256 manifest digest 2711dd78303fcfee7081a4f76fbe06606123d3d9797b19c304366ceff2809b11.
Source identity capture: 8831816d3f964e11b3e3b850df9d0495.
Ordered replay block 1 (modules 1–5): a557e3e977a6483b8d00e9e90a8ed9c5, exit 0, 41.921 s.
Ordered replay block 2 (modules 6–10): b5ee18c5246d44b79c13002d08e8f049, exit 0, 57.000 s.
Both blocks checked the same source manifest. All 21 reported endpoints depend only on propext, Classical.choice and Quot.sound; no compiler errors, warnings or sorryAx.
Local execution captures are not independent attestations.

## New source SHA256 identities

```text
89d4be8a381b25aaf689df2279cc205d122ffc2ed1c12ab200ad249c1a86d2d4  CMDGCondensedCM4P3CMAmbientFlat.lean
28ff2edb9915d04dada68ed70165ff458e577971b3a9824e07609a1c2d094e0d  CMDGCondensedCM4P3CMTensorDiagonal.lean
28b34b1718ad054aa353a5c96e06fd33144951073dcf1d88a98e7f3ddb83b1c9  CMDGCondensedCM4P3CMTensorDiagonalDifferential.lean
14438ae78081ec9d92f8034a43fbb91141594b4e4d430754d9acbd4f43380b5a  CMDGCondensedCM4P3CMTensorCycleLift.lean
4bbf6aefb9261b5b8924695e6bbcf3b41032e46bae6d9406b319d294efb6a805  CMDGCondensedCM4P3CMTensorAcyclic.lean
d100a566ada5405369dca89bb7dab7faf7b550a23bcb5a576760d3fdd3fae206  CMDGCondensedCM4P3CMAmbientTensorExact.lean
13d41296f0a178782eb149396addadaa934160894b3f74c5bc50fdf8fbd53bb2  CMDGCondensedCM4P3CMAmbientTensorQuasiIso.lean
96bdb438006cbf774239753852cfda079110ac13e61151d38ab46fc309b5c7d1  CMDGCondensedCM4P3CMAmbientBraidIso.lean
6ee8b0dcd11220a66880eae48a66bad49f09387d1740d6c01eeedc0e37206c67  CMDGCondensedCM4P3CMAmbientKFlat.lean
935a6cea79f4f12ec6a8ba86f13cceda70f89e03fbb1fd4c5285ce8fc61b436c  CMDGCondensedCM4P3CMAmbientAssociator.lean
```
