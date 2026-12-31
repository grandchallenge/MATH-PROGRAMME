# CM: Finite kernel rectangles

## Result

For an arbitrary morphism between ambient generator sums, each finite source subsum maps into a finite target subsum. Both inclusions are explicitly split monomorphisms. The induced finite-rectangle kernel maps canonically into the original kernel.

Every morphism into the original kernel from an object with an epimorphism from a free profinite object factors through such a finite-rectangle kernel. The proof first factors the composite with the ambient kernel inclusion using the established finite-support theorem, then restricts the original map to a finite target subsum. Cancellation of the target split monomorphism establishes the actual kernel condition.

The result extends unconditionally to degree-one Ext classes from free profinite probes. The Stonean presentation of the probe has projective middle term and a kernel covered by the free profinite object on its Čech relation space. Hence each extension class is the Yoneda boundary of a morphism from that presentation kernel. The preceding finite-rectangle factorization and naturality of the Yoneda boundary give a degree-one class on the finite-rectangle kernel whose pushforward is the original extension class.

## Scope and frontier

This discharges finite-rectangle support for Hom with a free-profinite-covered source and Ext degree one with a free-profinite probe. It is not an arbitrary higher-degree Ext continuity theorem; nor does it assert vanishing on finite rectangles. The generator objects in a rectangle can themselves be infinite products of integers.

The next obligation is to extend support to the higher free and solid probe degrees required by the kernel criterion, or obtain the analogous bounded-degree statements for the analytic lifts. The real and circle matrix geometry in #3984 is complementary. Neither that geometry nor this finite-support result alone supplies the necessary cohomological bounds or the full connective-complex comparison in Lecture VI, page 40 of the May 2026 Clausen–Scholze lecture notes (arXiv:2605.03658v1).

## Local verification

- Parent #3945: 93f00cbb9b0893fc911d1ff381b18b59a1ae95ff.
- All 339 files in its recorded transitive source closure matched the SHA-256 manifest.
- New file: CMDGCondensedCM4P3CMFiniteKernelRectangle.lean (137 lines).
- SHA-256: 13f5a06ff36be1a9bf98aa2802e2b7d4c64629f20bd4be92c2041646c7812259.
- Pinned Lean v4.33.0-rc1 and Mathlib 79d0395a1825a6264ad5d269e35e60537518955e.
- CHAD author-side execution capture 77f2e036ff9c49a3b95518cbdaa0d1ba, exit zero, using existing private SSD dependency overlay.
- Endpoints rectMap_finite, rectKernel_hom_factor, rectKernel_freeExtOne_factor: only propext, Classical.choice, Quot.sound.
- Independent replay, certification and protected admission are not asserted.
