# EXT-015 / UC344 — critical review of the continuation test

**Finding on [UC343](TWO_SLOT_WICK_CONTINUATION_TEST_UC343.md) — approved within its declared scope.** The [structured return](AGENT_CRITICAL_REVIEW_TWO_SLOT_TEST_UC344.json) records a separate read-only Codex pass. Author and referee used different contexts within the same system, with shared scientific dependencies. This supplies no external certification or protected action.

## Subject

The referee verified the sole addition at `5fc8a5769c0ff442b6dc5b2005cbec146fe8b969`, parent `8f7b31a5daa184f43f8f05b2675d3a70f05d1793`, tree `830f70af981ee8dc006925418976987ff33e8384`, proof blob `467a0fe7f8fb5e7ed3cd17509ad0cecfa33db452`. Both subject hashes, 55 repository bindings, both cross-repository bindings and the pinned review schema with normalized line endings matched.

## Challenges

1. **Can the cut lose a power or reverse a sign?** UC343 lines 7–35 and 71–75. The cusp is even. The labelled Koszul order is fixed when the spatial order changes. Fixing $m$ true positions in one component costs $\max(m-1,0)$ powers. The direct factors on the side being tested pay for its losses. The remaining partner loss is exactly $q$.
2. **Can several hidden positions create an unrecorded term?** Lines 54–67 and 87–125. The referee checked the marked and unmarked gap rules, including the extension of Taylor coefficients only after expansion and the retention of the tail. The bounds apply to errors on the original interval. A required mark persists throughout a fully marked interval.
3. **What happens on disconnected opens?** Lines 105–145. For direct ties localize on the untouched input side. For retained ties localize on the true partner coordinate, which is either untouched or Gaussian-smoothed. No compact support assumption on the long direct Wick tail is needed.
4. **Do the probes detect every required coefficient?** Lines 105–145 and UC337 §5. Direct Wick tests differentiate the whole cutoff source. Disjoint base intervals isolate a partition. Induction on degree and number of marked gaps followed by Gaussian convolution injectivity detects every ordered interior. One-sided continuity detects the faces.
5. **Do tests on rows really suffice for liquid relations?** Lines 147–169. Complete row targets allow value detection on compact projective tests after local lifting. The scalar pairing factors bilinearly through those targets before currying. This avoids assuming that finite sums exhaust a tensor or that singleton values detect arbitrary quotient sections. The fixed probe rows are constant in ordinary parameters.

## Independent controls

The referee enumerated 5,295 ordered grouping patterns through eight positions, including 5,040 with nonconsecutive groups. Against all choices of marks on the other side the resulting 593,521 comparisons gave no negative power in (UC343.5). Nonconsecutive groups always gave strict excess.

For two hidden positions $0<t<u<d$ and $v=d/\epsilon$, integration of $\exp(-(t+d-u)/\epsilon)$ gives $\epsilon^2[1-(1+v)e^{-v}]$. Multiplication of the integrand by $\exp(-2(u-t)/\epsilon)$ instead gives $\epsilon^2 e^{-v}[v-1+e^{-v}]$. These check respectively the surviving unmarked contribution with a tail and the fully marked case.

Independently, the heat identity gives $\partial_a P_{\epsilon\sqrt{a+2}}=\epsilon^2\kappa_{\epsilon\sqrt{a+2}}/2$. With two direct factors, the first difference for separate smooth tests is at normalized order four. The joint test detects it at order three, giving $(3-\sqrt6)/\sqrt{2\pi}$ before the common sign. At total grade $-2$ this is physical power one. The self-pair and retained-only examples have compatible orientations.

The finding concerns the fixed conservative precision at one common width. It leaves open stable recovery, higher precision, independent scales, general quantum closure and the original degree-two comparison.
