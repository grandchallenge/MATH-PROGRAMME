# CM: Integer matrix reconstruction and analytic kernel geometry

## Verified results

For an arbitrary condensed morphism between products of discrete integers, the map on Stonean probes is uniquely determined by its map on points. The established finite-coordinate factorization of Hom into the scalar integers implies continuity of this point map, and gives a finitely supported integer row for each output coordinate. Neither index set is required to be finite.

The very same matrix gives continuous additive maps on real products and circle products. These constitute a morphism of the genuine condensed real--circle short exact sequences, with its integer component exactly the original morphism.

For every continuous additive homomorphism between the topological groups used here, the ambient categorical kernel is represented by the topological kernel. The proof constructs the universal lift on Stonean probes and transfers it through the Stonean--CompHaus sheaf equivalence.

Consequently the kernel of the circle matrix is represented by a compact Hausdorff abelian group: it is a closed subgroup of the compact circle product.

For the real matrix, let V be the free real vector space on the input index set and W the span of the finitely supported rows. A real point of the kernel is precisely a linear functional on V/W. Choose a basis of V/W. Evaluating on chosen finite-support representatives gives a continuous homomorphism into the corresponding real product. The inverse evaluates the basis functional on each image of an input basis vector, again using a finite sum. Both inverse identities and both continuity claims are checked. The categorical real kernel is thus isomorphic to an actual real product.

The three analytic kernels form a left-exact row in CondensedAb. Surjectivity onto the circle kernel is not asserted. For multiplication by two on the three scalar groups the integer and real kernels are zero and the circle kernel is nonzero, so such a claim would be false.

## Scope and remaining mathematical obligation

This is the product-to-product geometric component of the kernel analysis in Lecture VI of Clausen--Scholze, Lectures on Condensed Mathematics (May 2026), pp. 41--42. It does not prove the cohomological bounds for compact circle kernels, passage from finite subsums to arbitrary generator sums, or the connective-complex comparison of Lemma 5.10. The outstanding degree-three Ext condition into the integer kernels of maps between generator sums remains open. No general abelian closure or certification is claimed.

## Formal replay

Five new modules passed pinned local Lean checks, with endpoint axiom sets propext, Classical.choice, Quot.sound.

- IntegerMatrix: 209b798fa7ab4518b94c36c52a40afe3
- MatrixAnalyticLifts: 48a7102d03744a59bf183a337a670230
- TopologicalKernel: c951a7434d9847cf875a4d0c5f5e76d8
- RealMatrixKernel: 2e80cedd0bd1418dada15930ab60227e
- KernelLeftExact: 3c580028f64a40f7bbd70f8bdc15f0f2

Author-side execution only; no independent replay is asserted.

Exact source base: 93f00cbb9b0893fc911d1ff381b18b59a1ae95ff.

Sorted SHA-256 source closure: b996e581ae2e1124f3869958718894e27b38982972a83eccd6a9ace00b393c46 (344 Lean modules).
