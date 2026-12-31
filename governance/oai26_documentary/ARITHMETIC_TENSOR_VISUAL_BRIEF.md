# Arithmetic tensor geometry — visual production brief

Editorial direction supplied by the Human Steward on 16 December 2026: Axler is the pedagogical reference; Abraham and Shaw are the visual reference. Apply these as intellectual design principles, not by reproducing any published artwork.

## Pedagogical and visual contract

Introduce the object; vary one structural feature; let the reader observe what changes; state the result and its assumptions; then explain why it follows. Prefer exact small examples to decorative illustrations. Use clean geometric objects, direct labels, thin lines, negative space, grayscale and a restrained ochre accent. Establish the invariant through contrasts at identical placement. Avoid photorealism, ornamental icons, faux mathematical notation, and color as the sole carrier of information. Set text in the document, not inside an image where possible. Responsive panels reflow rather than shrink below legibility. The figures are original, deterministic vector or native HTML/CSS constructions.

The complete implementation-ready HTML/Markdown blocks, captions, and alternative descriptions reside in docs/oai26/arithmetic_tensor_geometry.md. The vector renderer is docs/assets/oai26/arithmetic-tensor/render_pedagogy.py. The opening map and two existing finite exhibits are retained; the latter are renumbered and the joint-choice plate expanded. Figure IDs are stable.

## Figure specifications / artwork prompts

Use the global contract above with each prompt. Numerical marks, equations and support positions are to be typeset or computed deterministically, never inferred from generated artwork. These prompts are production instructions, not assertions of new mathematical results.

| Figure and location | Geometry and artwork specification | Exact content / boundary |
| --- | --- | --- |
| 1. Two indices, then three — I, following the diagonal definition | Side-by-side three-by-three square and three separate aligned matrix slices. Highlight row two, column two, then the same cell in slice two. Directly label row, column, and slice. | A matrix has two addresses; a tensor has three. Illustration of array indexing only. |
| 2. Same placement, different relationships — I, replaces price table | Three identical unit equilateral triangles, faint dashed placement. One solid edge; one central common-label hub with three spokes; three independent edges. Label common index a and distinct independent a, b, c. | Prices 1, 3/2, 3. Hub is a symbolic hyperedge, not a network cost or Steiner tree. Values conditional on the imported price theorem. |
| 3. Identical cut ranks — I, after definition and rank argument | Two sets of four matrix slices (dimension four); fill exactly the supported cells for the diagonal and U. Below each, display all three ranks d. Separate comparison at dimension 256, with full solid bar 12 and hatched bound bar at 10.372 on the same scale. | Supports and ranks are exact; bar for U is an upper bound, not equality. No depiction of dimension-256 supports. |
| 4. Two different notions of error — II, after hypotheses | Target splits into three labeled terms; reunite under addition. Show denominator lattice, divisible lattice and norm error as different controls. Follow with two limiting conditions and per-copy lower bound. | Theorem 1.1 and Corollary 1.2; wire conclusion additionally requires subexponential sum count. No random-noise interpretation. |
| 5. Many embeddings, one trace — III, after trace decomposition | Three contribution streams from the scaled tensor: distinguished target, selected low-price auxiliaries, residual errors. Combine in trace node and rearrange. | G = Y + A + R, then Y = −A + G − R. Complex conjugate contributions, height and uniform certificate conditions are not waived. Schematic only. |
| 6. Many places, one budget — IV, after exact inequality | Parallel archimedean and finite-place measurements, nonnegative weighted expectation terms, merge to one sum, bound by height. A segmented schematic ledger depicts local contributions and unused budget. | Conditional consequence of A.1. Bound is on weighted expected sum, not individual samples. Segment widths are schematic, not observations. |
| 7. Same rank, different arithmetic deficit — IV, existing numerical plot | Preserve original curve for m from 0 through 12, asymptote log 2. Label the exponent axis; serve a compact version on narrow screens. | Formula at prime two and parameter one; no numerical test of general adelic theorem. |
| 8. Separate choices versus one common choice — V, extends existing subgroup plate | Exact horizontal, vertical and diagonal points in three separately reflowing 8-by-8 coordinate grids. Compare separate zero-coordinate choices with the common choice requirement. | Image sizes (8,1), (1,8), (8,8); joint size 8 in each case. Not a proof of H.1. |
| 9. A relation must persist on the orbit — VI, after orbit theorem | Dashed enclosing locus, ochre orbit curve inside, marked points M and gM on the curve. Beside it, show containment, dimension and transcendence-degree consequence in order. | Schematic; curve does not encode actual orbit dimension. Containment is the substantive theorem. |
| 10. Two applications — VII, after both routes | Fork into variable exponential endpoints and motivic iterated integrals. First branch excludes differential-rank deficit; second identifies monodromy and establishes period-map injectivity. | Distinct application obligations; selected endpoint checks do not validate entire proof chain. |

## Wolfram computational receipt (16 December 2026)

Wolfram Language evaluator returned the following finite results. Replay code is in ARITHMETIC_TENSOR_VISUAL_CHECKS.wl. This is a computational cross-check of the exhibits, not an independent verification of the paper's general spectral, adelic or orbit theorems.

- For each d from 2 through 8, the three flattening ranks of both tensors were exactly (d,d,d).
- Triangle prices: (1,3/2,3), supplied from the source formula.
- Exact conditional separation: 255^2 * 3^3 < 256^3 is True; numerical upper bound 10.371797187940592.
- Coordinate image sizes and joint cardinalities: (8,1,8), (1,8,8), (8,8,8).
- Deficit ratios before logarithm, m from 0 through 12: 1, 4/3, 8/5, 16/9, 32/17, 64/33, 128/65, 256/129, 512/257, 1024/513, 2048/1025, 4096/2049, 8192/4097.

The original two-error, comparison, transport and orbit theorems remain outside the stated general Comparator scope. No new mathematical claim, authority, or certification is introduced by this editorial brief.
