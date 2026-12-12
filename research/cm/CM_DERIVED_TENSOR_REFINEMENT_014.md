# CM projective replacement, common refinement and tensor naturality

Status: bounded internal formal reconstruction; not independent certification.

## Results

Every nonnegative chain complex in an abelian category with enough projectives admits an epimorphic quasi-isomorphism from a termwise projective nonnegative chain complex. The construction uses the pinned Mathlib injective replacement on the opposite category. Good truncation retains projective terms; the degree-zero monomorphism on the dual side follows from the monomorphism in degree one and the homology isomorphism in degree zero. This closes the replacement-existence hypothesis in the previous tensor packet.

Any two epimorphic quasi-isomorphisms into a common complex admit a common termwise projective refinement with epimorphic quasi-isomorphisms to the two source complexes. The proof uses the pullback, identification of the kernels, the long exact homology sequence, and the new replacement-existence theorem.

The signed total tensor bifunctor preserves homotopy equivalences and consequently quasi-isomorphisms between termwise projective nonnegative complexes. This applies on both the ambient and solid sides. The actual solidification tensorator commutes with arbitrary chain maps, and the replacement comparison is natural for commuting replacement diagrams. Two choices of epimorphic projective models of each tensor input yield a common refinement with quasi-isomorphisms on the ambient and reflected tensor sides.

The principal endpoints are CM.exists_epi_quasiIso_projective_nat, CM.exists_common_projective_refinement, CM.tensorMap_quasiIso_of_projective, CM.tensorTotalIso_natural, CM.derivedTensorReplacement_exists, CM.derivedTensorReplacementComparison_natural and CM.exists_common_reflectedTensor_model.

## Scope

The object-level comparison for nonnegative projective models now has unconditional replacement existence and compatibility under common refinement. It does not yet package the functor on a localized derived category, establish uniqueness of all induced morphisms independently of roofs, or verify the associator, unitors and symmetry coherence there. No claim of unbounded compatibility, finite Tor amplitude or bounded-derived closure is made.

## Evidence

Protected base: 2aebdfa570c726a06ae2c806baf92782d211884e.
Lean 4.33.0-rc1; Mathlib 79d0395a1825a6264ad5d269e35e60537518955e.

394 inherited files verified against the protected base. Inherited manifest SHA256: 6f028354a8a6a2a3f8252f4a672d2d3005a9fa62246cbcd88a95607e973cbe62.

Three missing Mathlib compiled artifacts were rebuilt from the pinned source (EpiWithInjectiveKernel, Factorisation, IsPullback.Kernels); no source or toolchain substitutions. Source blob identity checked against the pinned Mathlib tree.

Sequential local replay capture 4fbe1aff1dd34086b6b2662fa3a746a5: exit 0, 18.789 seconds, three modules, 402 lines, eight printed axiom reports, only propext, Classical.choice and Quot.sound. No errors, warnings or sorryAx.

| Module suffix (CMDGCondensedCM4P3CM prefix) | SHA256 |
|---|---|
| ProjectiveReplacement.lean | c7f93ae7573c1daa55d11ae9d7671d4d3fe587cf6dc0689176b611f747b552a6 |
| ProjectiveRefinement.lean | b28c6f94dcf6c3bde5d1b66062d93289a6eae7f81d70ec289a98c501c64429c1 |
| TensorModelNaturality.lean | f4ceef2ca1bf14d6ba1a3df0bb974710d6c55bb1b81525826ae2d8127a7f6fb8 |

Next: prove the universal descent through localization (including uniqueness of morphisms represented by roofs), and transport monoidal coherence.
