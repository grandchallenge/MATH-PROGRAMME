# CM intrinsic derived mapping law for degree-zero projectives

## Disposition

Locally Lean-verified, subject to protected admission of CM-019 and CM-020. Not independent certification.

## Theorem

For every projective solid module P, tensoring by its degree-zero image in the actual connective solid derived category has a right adjoint. The right adjoint is constructed by taking a projective chain representative, applying the ordinary solid internal Hom out of P degreewise, and passing to the derived category. This is the actual signed localized tensor of CM-018, not an independently stipulated tensor.

## Proof

Additive adjunctions lift degreewise to chain complexes and descend to homotopy categories. The projective representative section is left adjoint to nonnegative localization, by the bijectivity theorem for maps out of projective complexes. A homotopy adjunction whose left functor preserves termwise projectives thus restricts to an adjunction on the actual connective derived category. In the solid case, the tensor of projectives is projective. CM-020 independently establishes exactness of the right internal Hom out of P. A natural chain isomorphism identifies degreewise tensor with signed totalization against P in degree zero; it has explicit mutually inverse components on the sole nonzero summand and respects the differential and chain morphisms. Localization of this comparison, using the strong monoidal tensorator, transports the adjunction to the established derived tensor.

## Principal endpoints

- CM.additiveChainAdjunction
- CM.additiveHomotopyAdjunction
- CM.projectiveSectionAdjunction
- CM.derivedProjectiveAdjunction
- CM.projectiveDerivedTensorHomAdjunction
- CM.zeroDegreeChainTensorNatIso
- CM.zeroDegreeDerivedTensorCompare
- CM.intrinsicProjectiveTensorHomAdjunction

## Scope

The source P is a projective solid module in degree zero. Both other arguments may be arbitrary connective derived solid objects. The general signed mapping complex for arbitrary projective chain sources, its connective truncation and the unrestricted unbounded internal mapping algebra are not asserted. The generic restriction theorem reduces the remaining connective closedness problem to constructing the signed tensor right adjoint on homotopy categories. No assertion of projective flatness is required.

## Exact evidence

Protected baseline: a27570cef05ee09c42d1b576f7561fe83823ef9a.
Exact stacked prerequisite CM-020: f386e3dedd6d67281c2deed5c679dbfed4cf2acc.
Lean 4.33.0-rc1; Mathlib 79d0395a1825a6264ad5d269e35e60537518955e.
445 inherited exact source identities; manifest SHA256 5082a680defcbb59ff94596dde0c74483612594f06e5e8c941ff1749e7e9eee5.
New manifest SHA256 9791beee118348f36bc720e2a7dc17ee69752dc642ad15547ea9b6719dc42472.
Complete ordered replay capture 713eb491a32044c787411e4552f69174; exit zero; 34.404 s including source identity checks. Five modules, 397 Lean lines, ten audited endpoints with only propext, Classical.choice and Quot.sound. No errors, warnings or sorryAx. Local execution, not independent attestation.

## New source SHA256 identities

```text
83172614ebde1e8e85a0062aa8c48c54112ac7fab9a9d8b9fd88c5975eec1dc4  CMDGCondensedCM4P3CMHomotopyAdjunction.lean
5e810ec1e6927e622698b9bbd1ed883b8dff489346bcc68210f9e432dda2633b  CMDGCondensedCM4P3CMIntrinsicProjectiveMapping.lean
1dfe7b92fb8d1470702b95b4ee2180928d1b61f893ef364a65e8fe5c02f98908  CMDGCondensedCM4P3CMProjectiveDerivedInternalHom.lean
4775ba9bd5d3561c3f87d32fd226402f0ed551ffac7e1f3289ad3e70d3566f57  CMDGCondensedCM4P3CMProjectiveHomotopyAdjunction.lean
a04e9019520057a8de865f4f2061bdef85b6c3a01d3a1b56c07b46bc131a99b8  CMDGCondensedCM4P3CMZeroDegreeTensor.lean
```
