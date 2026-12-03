# EXT-015 follow-on / UC175 — critical review of relative affine arrangements

**Disposition.** ACCEPT corrected [UC174](RELATIVE_AFFINE_ARRANGEMENTS_UC174.md) at commit dd6d3f226ca98d019f1b2fc53855a08cb7df4645, proof blob b08b8d1ebb6fc97a32b0e4be5b536220cb005121. The distinct same-system non-author reviewer verified the exact UC171 and UC168 dependencies.

The initial draft used Kottke's smooth product-coordinate and b-map assertions. The reviewer asked for the analytic step required by UC171. The corrected source chooses analytic nested coordinates that retain the base coordinate, uses signed projective charts for the radial blowups, and obtains analytic monomial division from the vanishing Taylor coefficients of the smooth b-map factors.

The corrected induction uses relative affine bundles supplied by constant rank and affine consistency. In an inclusion order, the remaining lifts disjoint from the next center are unchanged. For nested lifts one can select the base coordinates among the free coordinates on the deepest center stratum. The blown chart retains them. The vertical primitive margins are computed at positive regulator, where the vertical resolution is a regulator product. The signed five-edge fixture has the claimed precursor, final coefficient, and retained embedding. Independent exact rank calculations confirmed the finite condition for the three-variable example.

Acceptance applies to qualifying tuples of fixed analytic families of ordinary affine arrangements. Earlier scalar amplitudes require their compatible tower lifts. This is a separate logical review with shared dependencies.
