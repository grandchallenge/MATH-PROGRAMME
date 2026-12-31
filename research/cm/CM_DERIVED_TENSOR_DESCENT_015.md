# CM derived tensor descent

## Verified results

The projective homotopy category is equivalent to the full subcategory of the actual derived category represented by extensions of nonnegative chain complexes. For a degreewise projective source, the localization map on homotopy classes is bijective, using the fully faithful extension to integer-indexed complexes and K-projectivity. Equality of localized chain maps is equivalent to chain homotopy.

The roof-normalization theorem produces a chain-map representative for a derived morphism with projective source, unique up to homotopy. The tensor map on derived morphisms with projective models is independent of representatives and preserves identities and composition.

The actual nonnegative derived image is a localization at quasi-isomorphisms (CM.nonnegativeLocalization_isLocalization). The proof constructs a natural replacement counit in the homotopy category and compares the image with Mathlib's constructed localization. This establishes the universal property, not only a bijection of individual Hom sets.

CM.tensorTotalIso_associativity proves the associativity diagram for the actual total-complex tensorator, including the canonical ambient and solid associators. The proof compares the triple summand injections and uses the ordinary monoidal associativity of solidification.

## Scope boundary

This packet proves universal descent and chain-level associativity. It does not assert a bundled strong symmetric monoidal derived functor. The ambient intermediate tensor of projectives has not been established degreewise projective or K-flat in this development. Coherence through intermediate projective replacement requires a further argument. Unit and Koszul symmetry diagrams remain to be verified. No independent certification is claimed.

## Evidence

Protected source baseline: dd0672ccf7887fed411eecb8673278546f781024.

Sequential local Lean replay: capture 81c4d9fa5a4f45138b4706fd5337e311, exit 0, 43.573 seconds. All twelve endpoint axiom reports contain only propext, Classical.choice and Quot.sound. No errors, warnings or sorryAx. Four new modules, 481 lines. Exact inherited closure: 397 files, manifest SHA256 efbdced2928abc0f345a7bee9132f9d391b331493eeda0a5ae6ccd53944bf4d8.

Lean 4.33.0-rc1; Mathlib 79d0395a1825a6264ad5d269e35e60537518955e.

| Module suffix (CMDGCondensedCM4P3CM prefix) | SHA256 |
|---|---|
| ProjectiveDerivedDescent.lean | 30140902a4588393565624e45fda468e1a4979f818c412bc7a9b340da35ac180 |
| DerivedMorphismTensor.lean | 896dad63ce6e71912f43038cac05928407adc0d8c354b5ea305529cbfa172357 |
| UniversalDerivedDescent.lean | daf9cf262793d236be1c52404358c4069c0fe753b7486c969a7fb8216cf83f2f |
| TensorAssociativity.lean | ae2e9e5e59ea454acccb5ad286232e278104fc771a7f0fbd705d46841446857d |
