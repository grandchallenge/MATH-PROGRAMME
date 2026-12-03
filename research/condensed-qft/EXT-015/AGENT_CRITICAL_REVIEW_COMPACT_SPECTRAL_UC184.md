# EXT-015 follow-on / UC184 — critical review of compact spectra at a crossing

**Disposition.** ACCEPT [UC183](COMPACT_SPECTRAL_COLLISION_RECORDS_UC183.md) at f2cd253e67290437b2a1a7edd24c4b501cbf75d3, proof blob 90ae44063567e27273a4254b38f2939245dc70f2. A distinct same-system non-author reviewer performed both passes. The UC171 and UC180 source blobs and the inherited rapid-relation source were checked.

The editorial readback at 553080fa34f3ea41a1290c4d4e91559745900de7, source blob 14d8d4a43e3bc09d9b29edc1231d078ebe527012, verified that changing only TeX delimiters preserves the reviewed proof.

A second purely editorial change at cb4cce720e5c02d51818c938024bc76194103ba8, source blob c78a4d532523ff6fbb6be960960e93404021efcb, brought the display spacing and prose adjacency into the accepted source format.

The first pass found a material defect in frozen commit f81c2f23a5cbe7be369cd3db6761b56d0f6b0b2d, proof blob 2284cf72fedb6d7196767caeea7bc1527aa866f9. Multiplication of asymptotic values alone does not establish congruence for a relation that tests all regulator derivatives. The one correction pass restricted the rapid-congruence claim to the actual generated domain and proved every fixed regulator derivative is polynomially bounded there. It also kept the unsigned test pairings separate from the actual slope signs.

| Reviewed claim | Finding |
| --- | --- |
| All-order scalar expansion | Taylor expansion to paired even Gaussian moments yields the required tail to every order. Fixed frequency derivatives only contribute polynomial logarithmic factors to the cutoff error. Successive truncations give the same order-zero coefficient. |
| Frequency division and uniqueness | Division by the simple zero increases distribution order by at most one and preserves compact support up to the origin. Its point-mass ambiguity cancels in the endpoint difference. The one-sided exponential-decay test follows from the Cauchy transform and its distributional jump. |
| Scalar exterior products | Compact convolution preserves coefficient support and finite order. Rapid congruence on the generated actual families follows from the differentiated Gaussian bound, the uniform mass estimate and Leibniz. The value-flat hostile family shows why the added bound is required. |
| Independent controls | The zero-frequency atom gives the ordinary logarithmic divergence. The compact jump gives the weaker iterated-logarithmic growth. Smooth frequencies away from zero recover the earlier endpoint formula by direct division. |

This accepts fixed scalar pairings with the narrow edge or the specified crossing, and disjoint products of such scalar records over one regulator. Chartwise closure and unrestricted finite readout remain open.
