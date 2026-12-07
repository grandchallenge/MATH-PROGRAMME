# CM compact and circle kernel support (007)

## Result and scope

The admitted finite-rectangle argument for free probes extends to compact free sources and arbitrary circle products, in every Ext degree. The compact Cech tower has finite partial resolutions in every degree, using the proved free-probe FP results and short exact tower sequences. The circle result uses the actual Breen–Deligne resolution with finite coproducts of compact free terms, not an approximation by finite-dimensional tori.

For a map between explicit sums of solid generators, let K denote its kernel. Compatible finite source/target rectangles give kernels with maps into K. Every Ext class from a compact free source or circle-product source into K lifts from such a finite rectangle. Solid-probe Hom has unconditional finite-rectangle support as well. Individual generators need not have finite rank.

The real-product source has zero Ext into K in degrees zero and one: use the vanishing into generator sums, the image subobject of the target sum, and the short exact sequence from source to image. For higher degrees the new solid-probe reduction uses the actual integer/real/circle short exact sequence and the genuine integer-product model of a solid probe. Finite-rectangle solid Ext support in degree q follows from global real Ext vanishing in degree q and real Ext vanishing at each compatible rectangle in degree q+1.

The direct vanishing criterion is weaker than requiring all solid-probe support: for any degree q, it combines finite-rectangle free Ext vanishing in degree q, global real Ext vanishing in degree q, and finite-rectangle circle Ext vanishing in degree q+1. Thus at q=3 the remaining inputs are free degree 3 on rectangles, real degree 3 globally, and circle degree 4 on rectangles. None of these three inputs is asserted here. In particular, this does not establish unrestricted positive-degree solid Ext vanishing or abelian closure.

## Verification

- Parent admission: #4006, merge `2beef44f4ba664e14bebe5d58e4715cdac343fad`.
- Source checkout: `9ba7355fff1cdc4223d00cca9c257bee25e84280`; admission base `b90d9af131d01ef33b3dd1d23534f03359f2307e`. All 341 source-closure hashes match both bases (manifest SHA256 `d2d06a14a4ee03cb03276ecc773aa22158df46356ddc84ce7cfc4e468fae80d6`).
- Lean `4.33.0-rc1` (`62eed1db4d67327ec8120be05f1a1b0847d74561`); Mathlib `79d0395a1825a6264ad5d269e35e60537518955e`.
- Governed author-side replay: `gcl-lean-work run cmdg-cm-compact-support-9ba7355 lake env bash ./verify-final.sh`, capture `a702484db86a49d5bd8414b09e5ee5b5`, exit 0. Private SSD overlay recovered missing pinned runtime objects; shared caches were not modified.

| Module (CMDGCondensedCM4P3 prefix) | SHA256 |
|---|---|
| CMCompactKernelSupport.lean | `045f2d38fe751fd55985d6f42df1948e629f0b653adcb7a94280f7dbc0869f9b` |
| CMCircleKernelSupport.lean | `27a2ef07570438a0e2b89734901e17ca89beb5004ea322488151662771f68aa0` |
| CMSolidKernelSupportReduction.lean | `e375656f33fe64cefefc1633b6b87f7596535d979b24cd8b04685601e51fcbe9` |

All nine printed endpoint axiom sets consist of `propext`, `Classical.choice`, and `Quot.sound`: `compactFree_kernelExtSupport`, `solidProbe_kernelHomSupport`, `circleProduct_fp`, `circleProduct_kernelExtSupport`, `realGroup_kernelExtZero_zero`, `realGroup_kernelExtZero_one`, `solidProbe_kernelExtZero_of_real_circle_rect`, `probeExtZero_kernel_of_real_circle_rect`, and `solidProbe_kernelExtSupport_of_real`.

This is bounded mathematical research with local author-side verification, not independent certification. Protected checks and admission remain required.
