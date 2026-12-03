# CM: Ambient exact closure, generator presentations and the remaining Ext test

## Mathematical result

Write F(T) for the actual free condensed integer module, G(T) for its profinite free-solid counterpart, and eta for their canonical comparison. Solidity means that precomposition with eta is bijective for every profinite T.

The formalization establishes the following in the pinned integer-coefficient ambient category:

- The full solid subcategory contains zero and is closed under isomorphisms, finite products, kernels and coproducts indexed in Type (u+1).
- For every profinite T, F(T) and G(T) have vanishing positive Ext into G(S), using the existing formal acyclicity theorems. Products of probe-acyclic objects are probe-acyclic in degree one.
- A short exact sequence with probe-acyclic solid left term and solid right term has solid middle term. With solid middle term instead, its right term is solid. In particular extensions by G(S) and ambient cokernels of monomorphisms from G(S) into solid objects are solid.
- Every solid A has an actual ambient exact presentation P1 -> P0 -> A -> 0, where both P1 and P0 are coproducts of genuine free-solid objects. The two covers are constructed from the existing Stonean generator covers and the defining solid extension property.
- All positive Ext from F(T) and its actual Stonean Cech syzygies into arbitrary such coproducts vanish. The proof transfers Hom extension from summands by finite support, then dimension shifts through the actual Cech short exact sequences. No projectivity of nonzero-degree Cech terms is assumed.

## Finite-degree sufficient criterion

For any solid A, let K1 be the kernel of the constructed cover P0 -> A and K2 the kernel of P1 -> K1. The latter identifies with the kernel of the presentation map P1 -> P0. Target-side dimension shifting twice shows that universal probe Ext^1 vanishing follows from:

1. Ext^1(G(T),P) and Ext^2(G(T),P) vanish for every generator sum P.
2. Ext^3(F(T),ker d) and Ext^3(G(T),ker d) vanish for every map d between generator sums.

The corresponding positive Ext from F(T) into generator sums is already proved. These two remaining hypotheses are sufficient, not asserted necessary or already established. If they hold, the new exact-sequence lemmas give closure under all ambient cokernels and extensions, and construct the Abelian instance for the full solid subcategory.

This is a partial formal reconstruction of the ordinary closure component of Clausen--Scholze, Lectures on Condensed Mathematics (May 2026), Theorem 5.8 and Lemmas 5.9--5.10. The source gives the stronger derived comparison. Source: https://people.mpim-bonn.mpg.de/scholze/Condensed.pdf, pp. 35--38. Do not conflate these results with a formalization of the full derived theorem or Liquid Tensor.

## Exact Lean results

- CMDGCondensedCM4P3CMSolidExactClosure.lean: exact-sequence criteria, solid_abelian_of_all_acyclic, unconditional kernel closure.
- CMDGCondensedCM4P3CMSolidCoproduct.lean: solid_coproduct, freeAndSyzygy_extPositive_sumG_zero.
- CMDGCondensedCM4P3CMSolidGeneratorPresentation.lean: freeSolid_probeAcyclic, solid_extension_freeSolid, solid_mono_cokernel_freeSolid, solidPresentation_exact, generatorSum_freeExt_zero, all_solid_acyclic_of_solidSource_and_kernel.

Author-side pinned Lean replay passed: a15131003aae436090c82bd907e8a3df (ExactClosure), a0fc841fc6f6413dbec9ed6b08d4ac93 (Coproduct), ec4ccfc3bcdd4fd9926b9c72587394c3 (GeneratorPresentation). The printed endpoint axiom sets are propext, Classical.choice, Quot.sound. No independent certification is asserted. The preceding reflector contribution is PR #3926; the new proofs depend on its actual source, not on a surrogate.

Pinned source base: 4d3bd83d89de5cc812e74ee02a2253ac38478d19.

Source closure (sorted SHA-256 manifest): c1a0af155fd7161b41af1c024f7c7c12c3ca75be827a0af1febbb93acb3fe7c8; 333 Lean modules.
