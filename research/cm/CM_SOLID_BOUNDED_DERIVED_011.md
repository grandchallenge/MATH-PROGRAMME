# CM bounded solid derived equivalence (011)

## Result

The exact solid inclusion induces a fully faithful functor on bounded derived categories. Its essential image is precisely the bounded condensed complexes whose cohomology objects are solid. The endpoint `CM.solidBoundedEquivalence` is an actual categorical equivalence with the full subcategory `CM.ambientBoundedSolid.FullSubcategory`, whose forward functor is induced by the admitted exact inclusion. The cohomological bounds are preserved and reflected.

## Construction

1. Use the admitted canonical all-degree Ext comparison (#4266) and Mathlib's compatibility of the actual derived map with Ext morphisms to obtain comparison on shifted single objects. Nonnegative shifts use the Ext isomorphisms; negative shifts use t-structure orthogonality. The cohomology of the actual derived functor agrees objectwise with the image of cohomology.
2. Prove covariant and contravariant five-term comparison for distinguished triangles from the exact Hom sequences of the triangle and its two rotations. Applying the exact functor to those rotations avoids any unverified sign or shift convention.
3. Construct every bounded derived object from single objects and zero by finite truncation triangles and isomorphism. This finite extension closure is stable under shifts. Two independent inductions through those constructions prove bijectivity on actual derived morphisms.
4. In a truncation triangle the low cohomology of the first term and the high cohomology of the third term agree with the corresponding degrees of the middle term; the omitted degrees vanish. The needed isomorphisms follow from exactness and the zero groups on either side.
5. Lift the connecting morphism between the two already-lifted endpoints using the actual fully faithful comparison. Complete that lifted morphism to a distinguished triangle and compare triangles by an isomorphism on their first and third terms. This reconstructs a preimage of the middle term without splitting any extension. Induct on the finite cohomological interval to lift every bounded object with solid cohomology.
6. Specialize to the actual solid full subcategory. Cohomology comparison, faithful reflection of zero and preservation of zero establish both directions of the bound test. The bounded essential-image theorem returns a witness with the original bounds. The induced bounded functor is full, faithful and essentially surjective, giving the stated equivalence.

The packet establishes an ordinary categorical equivalence induced by an exact triangulated functor on the ambient derived categories. No separate formal claim is made here about an equivalence equipped with a specified triangulated structure on the target full subcategory, unrestricted unbounded derived equivalence, derived monoidal compatibility, or liquid analytic modules. No external certification or novelty claim is asserted.

## Evidence

Protected base `6776030840bff200f024a7bcd2f6d387c070ec19`; #4266 merged at `3833c4ba33a963316308a50bfb28fefc14ad0dc9`, effective merge-group formal replay 48544052495 PASS, exact protected readback capture 095644ecd19e4456a26c0cd3cf410169.

363 inherited proof/project/toolchain blobs matched protected base. Inherited source manifest SHA256 `6786885d66f5b7cab902d2490abca5cd7f0bb15c34f210fd38a25e4fb5de1a4f`. Lean 4.33.0-rc1; Mathlib `79d0395a1825a6264ad5d269e35e60537518955e`. One additional missing pinned Mathlib object module (TruncLTGE) rebuilt into the private overlay; capture f3a79a68582c468aa1b3e1b3f46a7cd4. No changed package or policy pins.

Complete seven-module author replay capture `76bb6b6bffc5422585bd82748b013f77`, exit zero, 20 inspected endpoints with only propext, Classical.choice, Quot.sound, no warnings or sorryAx. 739 new Lean lines. Local execution is not independent attestation.

| Module (CMDGCondensedCM4P3CM prefix) | SHA256 |
|---|---|
| DerivedHeart.lean | `285c702360d6ac9c8d04732dd4ae3f6182df16a1fa5fcbf55bd5edd6997c928a` |
| TriangleComparison.lean | `66b456f07e129d078494be0599ff8ef2247d7ee03e6eb776c0d2ce6540274acd` |
| FiniteHeartComparison.lean | `b6e547d0af53be43b595be25b0cb34d74af0ebe06f4fb494393b9e9b0d54754a` |
| BoundedDerivedComparison.lean | `ad876cc3628a535b50d9799916137ac84351cf63c6bd2f5d648b35f2df16344a` |
| TruncationCohomology.lean | `a1c659a4c9a9d84bec608763417098821d0e83eeb208cabc01269ab83076a6ae` |
| BoundedEssentialImage.lean | `47b06693420c4771888197610f8c9db27e029d37fc824abb24e5f20589908916` |
| SolidBoundedDerived.lean | `f75f31c6a8c01f94b5a325b48cb5307eafe102f11efd003665d26680446b1017` |

## Next objective

Develop the derived tensor and solidification comparison, keeping the distinction between ordinary categorical equivalence, triangulated compatibility, and monoidal compatibility explicit. Establish the analytic tensor conditions for the liquid foundation separately.
