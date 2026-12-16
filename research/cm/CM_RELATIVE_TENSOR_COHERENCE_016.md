# Relative derived tensor coherence

## Results

For degreewise projective nonnegative ambient complexes P, Q, R and U, let f be an epimorphic quasi-isomorphism from U to the ambient tensor total complex of P and Q. The reflected intermediate tensor is degreewise projective. Both the left and right whiskerings of f by R become quasi-isomorphisms after termwise solidification. This uses the established relative Ext acyclicity and the actual tensorator, not an ambient K-flatness assumption.

The canonical chain unit comparison is the monoidal unit comparison in degree zero, transported through the single-complex comparison. Both unit diagrams of the chain tensorator commute.

The nonnegative total-complex symmetry is constructed from the bicomplex braiding and signed flip, with Koszul sign $(-1)^{ij}$ on bidegree $(i,j)$. Both differential sign identities are checked. The chain tensorator commutes with this signed interchange.

The two intermediate-replacement associator diagrams commute as actual chain maps. The theorem CM.relativeAssociator_roof identifies the reflected roof through the left and right intermediate ambient tensor products with the canonical solid associator comparison in the actual solid derived category. The inverse denominators are justified by the proved quasi-isomorphism statements.

## Scope

These statements do not assert that the ambient whiskered replacements are quasi-isomorphisms before reflection. In particular they do not identify the ambient roof with an ambient derived tensor associator without a further argument. The chain symmetry compatibility is not a bundled symmetric monoidal category instance or a proof of all hexagon and involution laws. A bundled strong symmetric monoidal derived solidification functor remains outstanding. Independent certification is not asserted.

## Evidence

Protected source baseline: 2c539d730bf7fb571b650979c39ce7a6221da6a4.

Sequential local Lean replay: capture 96a7d6838a974ea6bf61bded8731c272, exit 0, 41.17 seconds. Eight endpoint reports use only propext, Classical.choice and Quot.sound; no errors, warnings or sorryAx. Four new modules, 550 lines. All 401 inherited files matched the protected baseline; manifest SHA256 0512f054f5687d8e03313963769521d9f77b73640057a65fafe7b405db9eb527.

Lean 4.33.0-rc1; Mathlib 79d0395a1825a6264ad5d269e35e60537518955e.

| Module suffix (CMDGCondensedCM4P3CM prefix) | SHA256 |
|---|---|
| RelativeTensorCoherence.lean | f6795905e626c1a7f74fda0a668237ca1ca71c027b15518d520dfbc7c2edda9d |
| TensorUnit.lean | 859cc47fe061b30e073951bca36fbaf44c09c667e093a8d76422d7c38e37c531 |
| TensorSymmetry.lean | 222fd2576117d84ef0d89c6f3b672cb06c7dba0ca85a57756ac79cd782fb06ff |
| RelativeAssociator.lean | 9359f488629fa18c1e66da5f194ed256a431d5f31251b30de0b617ae97bfb5cf |
