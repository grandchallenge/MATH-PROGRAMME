# CM solid abelian closure (009)

## Result and scope

The actual solid condensed-module full subcategory is abelian, unconditionally in the previously developed Lean model. The formal endpoint is `CM.solid_abelian_unconditional : Abelian solidObjects.FullSubcategory`. Both ambient closure under cokernels and extensions and degree-one free/solid probe acyclicity for every solid object are proved. This is a local kernel-checked research reconstruction, not independent certification, an external novelty assertion, a universal liquid-module theorem or a completed derived-category comparison.

## Mechanism: split the computation, not the object

The earlier finite-rectangle reduction (#4184) required compact-box Ext vanishing in degrees one through three and circle-product Ext vanishing in degree four. A decomposition of arbitrary closed integer-product kernels into products of integers is neither assumed nor needed.

1. Over the integers, every submodule of an arbitrary-rank free module is free. Choose a well-order on a basis. For each index, take the image ideal of the corresponding coordinate on vectors supported at or below that index; choose a vector realizing its principal generator whenever nonzero. Triangularity proves independence by the largest nonzero index of a finite relation. Well-founded induction proves spanning by subtracting a multiple of the leading vector and decreasing the largest support index. This supplies the arbitrary-rank theorem absent from the previously used finite-rank library interface.
2. In an exact scalar cochain segment with free middle module, the cocycle module is free and hence projective; the differential onto it has a linear section. Applying Hom from any discrete abelian group preserves this splitting. Equivalently, coordinatewise application of a single additive primitive preserves every finite integer row relation. The categorical version constructs a lift into the actual kernel using the universal property of the product fans and monomorphism cancellation.
3. Use finite partial projective resolutions with the stronger property that each covering projective has a free scalar Hom group. For a free profinite source this group is the locally constant integer-valued function module, with the protected Nöbeling basis. The class is closed under zero and binary sums. The genuine augmented Stonean and compact-cover resolutions and Breen–Deligne circle resolution supply arbitrary finite degrees via the existing FP closure arguments. Higher relation terms are not presumed projective.
4. For a source X with such a partial resolution, vanishing of scalar Ext in any single positive degree implies vanishing in that degree into every row-finite integer-product kernel. At degree one, a projective cover P onto X and a further scalar-free projective cover Q onto its kernel make the scalar Hom of the syzygy a submodule of the free scalar Hom of Q. Scalar Ext-one vanishing makes the scalar restriction from P surjective; the syzygy scalar Hom is free, so restriction has an additive section. Transport the section through all row relations, then apply the actual long exact Ext sequence. Higher degrees reduce to degree one by projective dimension shifting. No acyclicity of the new kernel is used in forming the resolutions or splitting.
5. Actual finite generator rectangles are isomorphic to genuine integer products by finite coproduct induction and binary product cones, using the already admitted free-solid integer product comparison. The protected row-finite recovery identifies every conjugated rectangle morphism with its matrix map. The row equation holds as an equality of condensed morphisms on the genuine product fans, verified on the Stonean sheaves and transported by the additive equivalence.
6. The admitted scalar compact-box and circle Ext calculations now give compact-box kernel Ext vanishing in all positive degrees and circle-product kernel Ext vanishing in all degrees at least two. Thus both #4184 hypotheses are discharged, giving degree-three probe Ext vanishing on all generator-map kernels. The earlier unconditional generator-sum acyclicity and generator-presentation argument give the abelian endpoint without further premises.

## Exact evidence

Protected source base: `8e6b5fcad22bd9ca591a7a313ff9525852a787e5`. Parent #4184 protected merge: `ee37ea43cef9cd20b3b0fccd2f8ed48aeb542c70`. The recursive matrix dependency manifest contains 347 inherited Lean sources; these, the two #4184 modules and three project/toolchain files match the protected base by exact Git blob identity (352 matches, capture e7eb629593c949beae081c19ebfb9669). Manifest SHA256: `331862d2b7e9975a3055be5272e435bc94936b54929bced4ac20fd7d6ce7c146`.

Lean 4.33.0-rc1; Mathlib 79d0395a1825a6264ad5d269e35e60537518955e. Governed author-side SSD combined replay capture `735165f1c69c49a9952fad4ced8f965e`, exit zero. All seven modules compiled in dependency order; 26 endpoint axiom sets consist only of propext, Classical.choice and Quot.sound. No warning or sorryAx. Local OS execution is not independently authenticated replay. Hosted formal validation and protected readback remain distinct.

| Lean module (CMDGCondensedCM4P3CM prefix) | SHA256 |
|---|---|
| IntegralSubmoduleFree.lean | `d9eeab7ac627bb4bade8b85964d8ffeceebc5d61d325a717735fc9c42e70fba4` |
| ScalarSplitTransport.lean | `a2e2167d1e2ef2d086668d1713ea487c0f5424cb44504763e35f886d0a7e898b` |
| ScalarFreeFP.lean | `7d8405a4bd0f69f33cca2432069a6b7cac48e818445fde685c11693370a5c11c` |
| RowKernelExtTransfer.lean | `fdbea93cc7081a986d409c8c2e7246527990198b0fceca55687c66f717507089` |
| RectangleMatrix.lean | `7b8d60cc08a8d53a6e9dd8ee898496bdc1c3b051f5f44c2d5fce8a09b66b00f3` |
| MatrixRows.lean | `dc7146c01d9554ee177e4cf7b9a16ff97a2aa52621c1d790dcfc5cdfc8aeeb7f` |
| SolidAbelianClosure.lean | `f5a5e7117f2e1c3b4551d984ccf10eec09349eef1f8219937484cd6e2aeefb13` |

## Next mathematical obligation

Develop the derived comparison and analytic liquid-module consequences on the genuine now-abelian solid source. The present proof does not establish every remaining liquid or derived biduality theorem. No public certification or promotion requested.
