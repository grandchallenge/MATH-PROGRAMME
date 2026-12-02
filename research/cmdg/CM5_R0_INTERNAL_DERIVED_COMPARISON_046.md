# CM5 R0 tranche 046: canonical internal derived comparison

## Result

For every pair of profinite spaces $T,S$, let $F_T$ and $G_T$ denote the genuine free and free solid objects, with the existing canonical solidification map. In the full condensed coefficient category equipped with the closed symmetric monoidal structure of tranche 045, ordinary internal Hom precomposition by this map is an isomorphism.

The canonical precomposition maps of right-derived internal Hom are isomorphisms in every nonnegative degree. For every injective resolution of $G_S$, the actual internal Hom cochain map induced by solidification is a quasi-isomorphism. Extension from natural-number to integer degrees and the canonical derived-category localization therefore yield an isomorphism

$$
\mathbf{R}\underline{\mathrm{Hom}}(G_T,G_S)\longrightarrow
\mathbf{R}\underline{\mathrm{Hom}}(F_T,G_S).
$$

Here the two objects are represented by internal Hom into the same injective resolution, extended by zero in negative degrees. No assumption of derived solidity or invertibility of the solidification morphism itself is made.

## Proof

- ProbeScalarSlices: compactness gives locally constant slices of any locally constant scalar function on a product. A scalar morphism from the genuine probe-indexed presheaf is determined by its constant-probe slices, by naturality at point maps.
- ProbeScalarReconstruction: the universal free-profinite section proves local constancy of the slice family. A locally constant family of scalar morphisms reconstructs a linear natural transformation, and slicing the reconstruction recovers the family.
- ProbeScalarPrecomp: protected CM4 scalar solidity extends each free-source slice uniquely to the solid source. The extension preserves local constancy. The actual sheafification adjunction transports the bijective precomposition to the relative sheaf functor.
- InternalZeroIso: natural probe tensor identification and braiding preserve the exact precomposition square. The product presentation of $G_S$ extends the scalar theorem coordinatewise. Currying and the free Stonean generators establish that the canonical internal Hom map is both monic and epic. The degree-zero compatibility from 045 and the positive-degree result give every degree.
- InternalDerivedComparison: the injective-resolution homology comparison identifies the actual cochain map with the established right-derived precomposition maps. It is a quasi-isomorphism for every injective resolution, and its integer-graded extension becomes an isomorphism under the genuine derived localization.

## Evidence

Five new Lean modules, 534 lines. All compiled locally on the designated Lean SSD with unchanged pins. No new axioms, admitted proofs or trusted bypasses.

Endpoint: CMDGCondensedCM4P3DerivedCM5R0InternalDerivedComparison.lean.
Endpoint SHA256: fd84eab644758f1289ff7d91e60f90b9b3b184318a588c7ee854198a438fe459.

The 349 transitive CMDG sources and both pinned configuration files match the compiled workspace byte-for-byte. Sorted source manifest SHA256: 9651eaf22b3da32355be6769a8c5c34d72f577c1ce0de313d76f511ea310ae00. Capture 056299b045724b529d6286568037a6c1.

Endpoint compiler capture 5a9264e85bd7438a8a38471b1dc7be5f: both the quasi-isomorphism and derived localization isomorphism depend only on propext, Classical.choice, Quot.sound. The all-degree and ordinary internal comparison capture is f80df61f1594441c80f712930f5dccef. Local verification is not independent certification.

## Boundary

This closes the internal derived solidification comparison for genuine free solid targets and degree-zero sources. It is not a general unbounded closed derived tensor-Hom construction, and does not independently establish the canonical internal derived biduality unit. The latter is the next substantive mathematical obligation. Source-semantic and independent mathematical adjudication remain separate.
