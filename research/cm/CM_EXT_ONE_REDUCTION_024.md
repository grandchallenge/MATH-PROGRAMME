# CM5 E3 — degree-one comparison and negative shifts

## Disposition

Bounded formal research return; not a certification or claim promotion. The original E3 proof bytes are unchanged (Git blob 5f1e936e0197b18cf6b393ee48b053fc3a38cb03). The module is filed under the current CM research-module naming convention and accompanied by this substantive research note. No classifier, protected policy, proof statement, or dependencies on earlier admitted E1/E2 are changed. Fresh exact-head formal replay and normal protected admission remain required.

## Why this matters

The negative-degree comparison asks whether passage from a free profinite generator to its solid version preserves the relevant derived maps. The E1 naturality square and E2 identifications allow that question to be reduced exactly to the degree-one Ext comparison. Instead of proving two apparent obstructions separately, we can now study one actual arrow.

For the scientifically curious reader: imagine two ways of measuring the same obstruction. If both vertical translations between the measurements are reversible and the square commutes, one horizontal translation is reversible exactly when the other is. This does not establish that either horizontal translation is reversible.

## Mathematical result

For arbitrary profinite S,T, let f be the solidification-induced Ext-one comparison and g the negative-one shifted Hom comparison. E1 gives the commuting square v(f(a)) = g(u(a)); E2 establishes that u,v are bijections. Elementary injectivity/surjectivity transport proves f bijective if and only if g bijective.

The module proves two endpoints:

- `comparisonAtShift_neg_one_bijective_iff_extOneComparison`: the equivalence of actual comparison bijectivity.
- `comparisonAtShift_neg_one_bijective_of_extOne_subsingleton`: the negative-shift result conditional on both degree-one Ext groups being subsingletons.

The second result uses the subsingleton hypotheses to establish injectivity and the zero element for surjectivity. It does not prove those hypotheses. No finite-to-infinite inference is made.

## Evidence and remaining boundary

The historical E3 candidate ef4fdd937297086e8167c6d5edc5a252f9dc1c51 reported exact Lean replay run 43364564999. That historical evidence is provenance, not current admission evidence. The predecessor module is already present in protected main; the repaired candidate adds only the unchanged reduction source under the current CM naming convention and this note. Both theorem axiom reports are explicit in the source.

The substantive next problem remains proving bijectivity (or the sufficient Ext-one vanishing conditions) for infinite profinite probes. No unrestricted derived solidity, source-semantic certification, or CM5 capstone follows from this reduction.

Source: `fixtures/formal/CMDG-NAT-CONCORDANCE-001/CMDGCondensedCM4P3CM5ExtOneReduction.lean`. Original PR #3211 preserves the original immutable source and all prior replay records.
