# CM: the solidification reflector

The Human Steward approved continued CM research and the solidification objective on 2026-12-02. This is a CM mathematical contribution, not a modification of the CMDG charter or a graph certificate. It reuses the protected CM4 theorem and existing Stonean generator infrastructure.

## Mathematical result

For the pinned integer-coefficient condensed module category, define the full subcategory by the actual mathlib IsSolid predicate. Solidity is exactly locality with respect to the family of canonical maps from free condensed to free solid objects on profinite spaces. That family is small in the required universe; local objects are closed under existing ambient limits.

The free modules on Stonean tests are presentable at every regular cardinal of the relevant universe: their Hom functors are naturally identified with evaluation on the equivalent extensive-sheaf site followed by the module forgetful functor. Extensive sheaf colimits are pointwise in the preadditive setting; evaluation preserves colimits, and forgetting module structure preserves filtered colimits. The existing generator cover is epic. In the abelian ambient category it is extremal epic, hence the small Stonean family is a strong generator. The strong-generator theorem gives local presentability. Every free and free-solid object is therefore presentable, and a common regular cardinal for this small family is obtained by bounding the individual cardinal witnesses.

The orthogonal reflection theorem now applies unconditionally. We construct an actual functor into the full solid subcategory and an actual adjunction to inclusion. The unit induces the unique mapping-out bijection into every solid target. The counit is an isomorphism; reflection fixes solid objects up to canonical isomorphism. Limits and colimits exist internally for each shape available in the ambient category, and the reflector preserves colimits.

For every profinite S, CM4 supplies the solidity of the genuine free-solid object. Both the newly reflected free object and the prior free-solid object have the same mapping-out universal property, so the comparison is an isomorphism commuting with the specified canonical free-solidification map. This is not merely an abstract equivalence of unrelated objects.

## Checked formal endpoints

- CMSolidLocal: isSolid_iff_local, isSolid_of_isLimit, smallness.
- CMSolidReflector: common_presentability_cardinal, solidificationAdjunction under the explicit cardinal hypothesis.
- CMSolidPresentable: stoneanFree_presentable, stoneanGenerators_strong, ambient_locallyPresentable, solid_inclusion_isRightAdjoint_unconditional.
- CMSolidification: solidify, solidifyAdjunction, solidReflective, solidifyUnit_bijective, solidify_counit_isIso, solid_hasLimitsOfShape, solid_hasColimitsOfShape, solidify_preservesColimitsOfShape, freeSolidCompareIso, freeSolidCompareHom_fac.

All four files use the existing CMDGCondensedCM4P3 prefix for the existing formal-validation route, while the new declarations use the CM namespace. This is library reuse, not a new graph obligation.

Pinned Lean 4.33.0-rc1, mathlib commit 79d0395a1825a6264ad5d269e35e60537518955e/tree d76f5e09b832a08949f6d8ad4fb80ce30527da64. Local SSD captures 34601fb7cbf544ac9168e0e00e0c359c (Local and Reflector), 2e40916cc36a44189440d35d526600c1 (Presentable), e28f07c4290c4db491ca0da8fe16f8cc (final Solidification). Printed endpoints use only propext, Classical.choice, Quot.sound. Prior imports checked byte-for-byte against the protected blob table at fc11495858d20b2015b82377244d6fc1d12e10f8. All closure compiled objects present; sorted source SHA-256 manifest (including toolchain and lake manifest) da69e06bdd150e42ddb8bad701409f8d9f7373b97d0d7f7a4d7057538d89a8d0. Source closure: 178 modules; four new. Final endpoint SHA-256 8917283e960d367d3107ca433c02c597b5c76744b8a3edd452e5b73389a61802.

## Boundary and next mathematics

Integer coefficients at the pinned universe convention, ordinary category. No arbitrary-ring solidity, ambient closure under all colimits, closure under extensions, abelianity of the solid subcategory, exactness of the reflector, tensor-Hom construction, derived solidification or Liquid Tensor theorem is claimed. Internal colimits are obtained through reflection, not assumed to agree with ambient colimits. Independent certification and upstream acceptance remain distinct. The next useful target is ambient cokernel and extension closure, followed by the solid tensor and internal Hom.

Public explanation: [Condensed Mathematics for the Perplexed](https://grandchallenge.ai/MATH-PROGRAMME/CONDENSED_MATHEMATICS_FOR_THE_PERPLEXED/).
