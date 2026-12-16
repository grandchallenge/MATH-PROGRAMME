# CM connective derived symmetric monoidal closedness

## Disposition

Locally Lean-verified; protected admission remains sequential through CM-020 and CM-021. Not independent certification.

## Result

The actual connective derived category of solid condensed abelian groups, with the signed tensor previously constructed by localization, is monoidal closed. For every connective derived object, tensoring on the left has a right adjoint on that same connective category. This includes objects with arbitrarily many nonzero homology degrees. Together with CM-020 this supplies an intrinsic description by solid homology and the full internal tensor-Hom universal law in the connective range.

## Proof mechanism

The signed chain tensor preserves colimits of every shape for which the component colimits exist. Each degree is a diagonal coproduct of terms whose tensor functors are left adjoints, and the actual signed tensor map has the required coprojection formula. The ordinary solid category has a separator obtained by reflecting a coproduct of Stonean free generators. The chain category consequently has a separator, is cocomplete and co-well-powered. The special adjoint functor theorem supplies the actual chain internal Hom for any nonnegative chain source.

The chain right adjoint respects homotopy: extend a null homotopy across a degreewise split inclusion using its componentwise retractions. The signed tensor preserves such retractions degreewise. For the right adjoint, extend the null-homotopic adjunct from the double copy of its source across the cylinder inclusion, then transpose back; the two cylinder endpoints give the desired null homotopy. Additivity handles arbitrary pairs of homotopic maps. Both adjoints therefore descend to the homotopy category, including the unit, counit and triangle identities.

For a termwise projective source, the tensor preserves termwise projectives. Apply the established projective descent adjunction. The strong monoidal tensorator of the existing localization identifies this derived left adjoint with tensor by the source image; localization of the natural comparison gives the intrinsic adjunction. Essential surjectivity of the projective localization gives the monoidal closed structure on every connective derived solid object.

## Principal endpoints

- CM.signedTensor_preservesColimitsOfShape
- CM.solid_hasSeparator
- CM.solidChainTensorHomAdjunction
- CM.extendNullHomotopic_fac
- CM.signedTensorDegreeRetraction_fac
- CM.solidInternalHomNullHomotopy
- CM.solidInternalHomMapHomotopy
- CM.signedHomotopyTensorHomAdjunction
- CM.signedIntrinsicTensorHomAdjunction
- CM.connectiveSolidClosed

## Scope

The right adjoint is characterized by representability and implemented via the special adjoint functor theorem; an explicit signed product-complex formula and its comparison have not been verified here. The closed structure is connective, not the unrestricted unbounded derived internal Hom. No unbounded K-projective replacement or infinite Postnikov completeness is asserted. No projective flatness assumption is needed.

## Evidence

Protected baseline 76f5dea3e5a8dbb2b407c919d0493f71312c868b; exact stacked prerequisite CM-021 9d2443a3b77d0b0421640a294553cf5eaafae9d3.
Lean 4.33.0-rc1; Mathlib 79d0395a1825a6264ad5d269e35e60537518955e.
450 inherited exact source identities; inherited manifest SHA256 2bb7e2a9fb4914506806971319913d7ad3a14b8513953e469dcf87c4c83183a7.
New manifest SHA256 76f6e20b701bc6466e606101e1314d8d6e336b6b275fec601ca7837805d5e66b.
Complete ordered replay dc278ed541a54538adaab94083e76919; exit zero; 37.179 s; six modules, 400 Lean lines, ten audited endpoints; only propext, Classical.choice, Quot.sound. No errors, warnings or sorryAx. Local execution, not independent attestation.

## New source SHA256 identities

```text
495be8d4c078899a4a6408cc179a72183efb62b9196fe748f8f538d6ad7b3acc  CMDGCondensedCM4P3CMChainInternalHom.lean
555516ec2bee6033923cbb8cc8c5f0850d51e179cb501cfe04cf94b3f4b872bc  CMDGCondensedCM4P3CMConnectiveDerivedClosed.lean
16d63425690ee69005ca8c99065bdafa9098acda0a73fa767b12f2e2fbb1d882  CMDGCondensedCM4P3CMHomotopyExtension.lean
e434a29c8cf3b0289bd2e4de96c89147c5b2378cd6c342fbd82915618d2b2d81  CMDGCondensedCM4P3CMInternalHomHomotopy.lean
daabfe25a4f186100ff5396f1dcdcf3d3b80f0b0dbcca9309a754fb846129423  CMDGCondensedCM4P3CMSignedHomotopyAdjunction.lean
b91d334ef9f61edf11268a168771225970aec3580cfd5b773172746b59ed7247  CMDGCondensedCM4P3CMTensorColimits.lean
```
