# CM solid projectives and canonical derived Ext comparison (010)

## Result

For every solid condensed module, the free and free-solid profinite probes have vanishing positive ambient Ext in every degree. Genuine free-solid objects are projective in the solid full subcategory, which has enough projectives. All internal projectives are ambient Ext-acyclic relative to solid targets. The actual inclusion preserves finite limits and finite colimits, and its induced map on Ext is bijective in every nonnegative degree. The endpoint `CM.solidExtCompare` is an additive equivalence constructed from that map, not an abstract cardinality comparison.

## Proof and scope

1. Generalize the rectangle argument admitted in #4221 to every positive degree. The compact-box theorem is already degree-unrestricted; the circle theorem applies from degree two onward. The existing real/circle transfer and two target-side dimension shifts give all-degree acyclicity for all solid objects.
2. The complete Stonean generator indexing family lives in Type (u+1), whereas the prior coproduct Ext detector takes Type u. Replay its projective-presentation and long-exact-sequence argument at the larger universe, with native AB4. No shrink assumption on the generator index is used.
3. The inclusion preserves epimorphisms by closure under cokernels and the normal-mono structure. The ambient kernel of an internal epimorphism is solid. Relative Ext-one vanishing against that kernel gives actual lifting, hence internal projectivity of free-solid objects. The large coproduct detector gives all-degree acyclicity of each generator cover. Its epimorphism is reflected by the faithful inclusion. Every internal projective is a retract of its canonical generator cover, so inherits relative acyclicity.
4. The generic closed abelian full-subcategory inclusion preserves finite limits and colimits because it preserves kernels and cokernels. A generic exact fully faithful functor with enough projectives in its source and relative acyclicity of the images of source projectives induces bijections on Ext. Degree zero follows by full faithfulness. In positive degree, use a projective presentation and the two natural contravariant long exact sequences. The connecting maps are surjective by the internal projectivity and relative ambient acyclicity hypotheses. The commuting right-exact diagrams give bijectivity by induction. The map is the actual Mathlib mapExactFunctor.
5. Specialize that comparison to the now-abelian solid category and its ambient inclusion.

No claim is made that solid projectives are projective against arbitrary ambient targets. This packet proves the canonical Ext comparison; it does not assert unrestricted unbounded derived-category full faithfulness, the full derived essential-image characterization, or the remaining analytic-ring and liquid-module results. No external novelty, public promotion or independent mathematical certification is asserted.

## Evidence

Protected source base: `77c9d8c877362239bac4b6c1a26fa36c4e02e8b4`. Preceding closure #4221 merged at `11086ffbf0bba78115859f32bd2f017d4cf7f495`; exact merge-group formal replay passed. Readback capture 1d69bb3a9461409584759f35de8dc376.

356 recursive inherited Lean modules and 3 project/toolchain files matched the protected base by exact blob identity; capture 566e1277e7934edea95b5fb527763f86. Recursive source manifest SHA256: `b7fa10f6cf7f87b872c81a5c42f379dc60355c57c8c39ea151429f5e63ef8096`. Lean 4.33.0-rc1; Mathlib `79d0395a1825a6264ad5d269e35e60537518955e`. Eight missing Mathlib object modules rebuilt locally from pinned sources in an isolated overlay; no package or policy changes (capture 145917a13467467f95c60c37c67579b6). Four-module fresh local replay capture `1c7432535c094a2bb5a39efcae63e0a6`, exit zero, 14 inspected endpoints with only propext, Classical.choice and Quot.sound, no warnings or sorryAx. Author-side local replay is not independent attestation.

| Module (CMDGCondensedCM4P3CM prefix) | SHA256 |
|---|---|
| AllSolidExt.lean | `7fb299ac8e40c81c80eefc7eb267f4c86aff81d71b0927e9a45fc6228ac0d07d` |
| LargeCoproductExt.lean | `6c06bccfdc1202b14053f8a8ee2b1246cf41839e31b45c87844c1c8beaa940ed` |
| SolidProjectiveGenerators.lean | `77e8146fc73dc2e8f4c7c4ea5866b867afd345de54edc6756bc45d28d2163308` |
| SolidDerivedExt.lean | `01350a6e0c05b711973991aef16fc9b312c9929eb5dcf08d51ca3d9efa2e7b47` |

## Next obligation

Use the exact inclusion and relative projectives to establish bounded derived comparison and investigate the remaining derived essential-image and analytic tensor/solidification compatibilities. Distinguish bounded Ext comparison from claims about arbitrary unbounded complexes.
