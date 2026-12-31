# CM derived symmetric monoidal coherence

## Disposition

Locally Lean-verified on the actual nonnegative derived essential images of ambient condensed modules and solid modules. Protected admission pending; no independent certification claimed.

## Mathematical closure

* For an abelian category with enough projectives, a full termwise model class containing projectives and closed under isomorphisms and binary biproducts presents the nonnegative derived essential image by localization at quasi-isomorphisms. The restricted cylinder proves descent through homotopy; the projective replacement adjunction supplies universal localization.
* Ambient models are retracts of coproducts of free profinite probes. They contain projectives, are flat, are closed under coproducts and tensor, and solidify to solid projectives. The ambient and solid units are projective. Solid projective complexes are tensor-closed.
* The actual signed chain tensor preserves quasi-isomorphisms in both model categories. Their monoidal localizations give intrinsic tensor bifunctors on the actual nonnegative derived categories and strong monoidal localization functors. The pentagon and triangle identities hold on all objects.
* Solidification on chains and on the model categories is strong monoidal, with the previously verified tensor and unit comparisons. Reflection inverts every model quasi-isomorphism, not just epimorphisms, by comparison with projective replacements and homotopy invariance. The localization universal property constructs the derived solidification functor, and its comparison with model reflection is monoidal.
* The Koszul hexagon is proved on the actual triple summands of the signed total tensor. The forward hexagon follows from the scalar sign identity and ambient braiding coherence; the reverse follows by inversion. Together with naturality and involutivity this gives a symmetric chain tensor. Symmetric localization gives both derived symmetric monoidal structures. The monoidal comparison descends the braiding law to all derived objects by essential surjectivity.

## Principal endpoints

- CM.modelChainLocalization_isLocalization
- CM.probeModel_tensor, CM.probeModel_flat, CM.probeModel_reflect_projective
- CM.ambientDerivedTensorBifunctor, CM.solidDerivedTensorBifunctor
- CM.ambientDerived_pentagon, CM.solidDerived_pentagon
- CM.ambientDerived_triangle, CM.solidDerived_triangle
- CM.derivedSolidificationMonoidal
- CM.chainKoszul_hexagon_forward, CM.chainKoszul_hexagon_reverse
- CM.ambientDerivedSymmetric, CM.solidDerivedSymmetric
- CM.derivedSolidificationBraided

This packet constructs the complete ordinary symmetric monoidal coherence of the nonnegative derived categories. It does not assert unbounded derived tensor, derived internal Hom, higher categorical enhancement, or a derived reflector adjunction.

## Exact replay

Effective prerequisite merge-group candidate: 95b4d10f5e0ead48e1f2386ef51cad7c6e03683f (PR #4357 exact head 04d5aa98fea4efca22f4b3e1c0f074201dc899a0; protected base fd6fd206d3b619770e78fe67f07b2cd96dcac1fc). Its protected admission must be confirmed before successor admission.

Lean 4.33.0-rc1; Mathlib 79d0395a1825a6264ad5d269e35e60537518955e.
Inherited source identity: 415 files; manifest SHA256 25e44e345d798357223d73ed45013c2fd1584db2ab68e5dbe5aa06b3807c357b.
New source manifest SHA256 57eae8c1679c0b64c48c10a891c26f622c27052dda61e4021802f70f439b5f9a.
Source identity capture e12c6b3f32ac40e9b47502901e3fe153.
Replay blocks (same verified source manifests):

- Modules 1–5: d460e1e08635470ea9e7c11c7aa274ca, exit 0, 22.054 s.
- Modules 6–9: d90245c6dd20456ba009d8ce15886f6a, exit 0, 50.408 s.
- Modules 10–13: 5b4f525058ec40888508ba98d4d9f76a, exit 0, 60.504 s.

Thirteen new modules, 1147 Lean source lines; 31 endpoint axiom audits, all only propext, Classical.choice and Quot.sound. No compiler errors, warnings or sorryAx in the complete replay. These are local execution captures, not independently authenticated attestations.

## New source SHA256 identities

```text
81f094ce985f617f751878a4ffcb307a6310d2f78f8b8fc376e7430c8561d780  CMDGCondensedCM4P3CMChainLocalization.lean
b653e9373b66ceb8c7110708c3fd7ebc3227a704132c35876b80670d6b6d3d9d  CMDGCondensedCM4P3CMChainSymmetric.lean
9e13c1560f4ec8ff80fd9b7dcc3c7701934b4ec8ce2d1a871d4cee557d0ba103  CMDGCondensedCM4P3CMDerivedMonoidal.lean
509166d721f6a3664de1a9bb2373a6c5c9f0ccebdbb76db0743dc2057ce00d74  CMDGCondensedCM4P3CMDerivedSymmetric.lean
d985f5aedbed4042a1acf73a763c2bc966cf9b93a3a5e0b8a0be404ce15f739c  CMDGCondensedCM4P3CMKoszulHexagon.lean
0a027b3b4aed267c3244f7e96f2123660a405a5b0cf4a232352dbc5ca4f935a7  CMDGCondensedCM4P3CMModelCylinder.lean
58ac329346b6ef4f4710a6e706cd5dd1b2d601477f77d40f0c2b02b9cdd02334  CMDGCondensedCM4P3CMModelLocalization.lean
c57b2cb2e288d77333fe2839181b5fae1ab208ce03403f6c0c9e33195f59925d  CMDGCondensedCM4P3CMMonoidalModels.lean
9a7b33c7db2739dbeda4ec7b759ab75a4fbb5b355d93ef4dee7ed70ae9e3258e  CMDGCondensedCM4P3CMMonoidalReflection.lean
970bb48994b38125a2a20c8351d907f5f30b891a3b6d2a9c23a59a82907cb642  CMDGCondensedCM4P3CMProbeModelFlat.lean
ecfc67139e859f8450d30325f115a25fd45e46066db2c5687cac0a398c95f72a  CMDGCondensedCM4P3CMProbeModels.lean
9143aa3a9511387ec243db47e047eb9d0bca8ea49db58104848147f48178ce89  CMDGCondensedCM4P3CMReflectionDescent.lean
5d92a2c1036427fb285e763eb009c553bd5e1ab440d4dd883a01fa35b25b9d00  CMDGCondensedCM4P3CMReflectionSymmetric.lean
```
