# CM: Positive-degree Ext vanishes into generator sums

## Result

For every profinite T and every ambient coproduct P of genuine free-solid integer objects indexed by Type (u+1), all positive Ext from both F(T) and G(T) into P vanish. F(T) is the free condensed module and G(T) its actual free-solid comparison object. The assertion extends to every object isomorphic to such a sum. This discharges both remaining generator-sum degree tests in CM_SOLID_EXACT_CLOSURE_002.

## Proof spine

1. For compact Hausdorff X the actual profinite-cover Cech tower expresses each positive Ext class out of Z[X] by successive Yoneda boundaries, using the already checked free-profinite-to-sum acyclicity. A terminal Hom class factors through a finite target subsum by its free profinite cover. Consequently every Ext class has finite target support.
2. Finite target support implies detection by summand projections; it transfers through exact augmented resolutions whose terms have finite target support. The proof uses naturality of the Yoneda boundary and enlarges finite supports by union. No arbitrary exchange of Ext with coproducts is assumed.
3. The actual finite-type circle resolution has terms finite sums of compact free objects. The support theorem and the scalar circle calculation, transported via the genuine coefficient products, give vanishing in all degrees at least two into generator sums.
4. For real boxes, Hom into generator sums is constant along connected fibers: detect equality by each integer coordinate of each summand. Compact-box positive Ext vanishes by finite target support and scalar box acyclicity. The existing exact Cech box resolution has the same contracted cochain complex with generator-sum coefficients. This proves the real free-power positive Ext vanishing.
5. The actual split finite-type real Breen-Deligne resolution now gives real-product Ext vanishing in every degree, including Hom. The genuine real-circle short exact sequence and the established integer-product isomorphism give the claimed free-solid-source positive Ext vanishing.

Additionally every morphism from a free-solid object to a generator sum has finite target summand support, by applying finite support to its free-source restriction and using locality of the target for uniqueness.

## Remaining precise criterion

It now suffices to show, for every morphism d between generator sums and every profinite T, that Ext^3(F(T),ker d) and Ext^3(G(T),ker d) vanish. The theorem solid_abelian_of_kernelExtThree constructs the Abelian instance from precisely this hypothesis. The corresponding cokernel and extension closure theorems are checked conditionally. The kernel hypothesis itself is NOT proved here; termwise acyclicity alone must not be extended to arbitrary unbounded connective complexes without a convergence argument.

The source route in Clausen--Scholze, Lectures on Condensed Mathematics, May 2026, pp. 36--42 (Lemma 5.10 and proof of Theorem 5.8), uses a connective-complex comparison, real and circle lifts of differentials, and bounds on kernels. The present degree-zero coefficient calculation is a component of that route; it is not a reconstruction of the entire theorem.

## Verification

All six new modules passed pinned local Lean checks. Endpoint declarations have only propext, Classical.choice, Quot.sound. No independent review or certification is asserted.

Replay captures (author-side, local OS authority): 
- CompactSumExt: 6cc51b05b62b42efb393fbda8266c731
- TargetSupportTransfer: 81d4e7171c92485b8e19c6bac8b23b43
- CircleSumExt: 5b6aac6cbd294dd2b3e72a7e1d3db216
- RealBoxSumExt: 3ae49c76de1941a4809233a94778d27d
- RealSumExt: a80fa7d61bab444da0ae2e81d234a189
- GeneratorSumAcyclic: f42cb073a7f8457791f6a0f3e235ebfe


Exact source base: 30c2c60c48d8bf42111b7a7b63d4d55528db2899.

Sorted SHA-256 source closure: 2bb48423f9b35299c7b0785ff98a518a9bc14cd9e6f09c2f612def871a7b2ded (339 Lean modules).
