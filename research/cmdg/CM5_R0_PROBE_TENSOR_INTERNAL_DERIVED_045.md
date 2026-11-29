# CM5 R0 tranche 045: probe tensors and internal derived Hom

## Result

In the pinned full condensed coefficient category, construct the symmetric closed monoidal structure by sheaf localization of the presheaf tensor. The relative probe functor is naturally isomorphic to tensoring by the sheafified free module on the probe. It is exact, including on arbitrary profinite probes. Write $F_T$ and $G_T$ for the existing genuine free and free solid objects, respectively.

For arbitrary profinite $P,T,S$ and positive $q$, we prove

$$
\mathrm{Ext}^{q}(F_P\otimes G_T,G_S)=0.
$$

Construct the actual internal Hom right derived functors using injective resolutions in the full Grothendieck abelian category. For each positive degree, both the free-source and solid-source internal derived Hom objects with target $G_S$ are zero. In particular the actual right-derived precomposition of the canonical solidification morphism is an isomorphism in all positive degrees. Its degree-zero map agrees with ordinary internal Hom precomposition under the canonical degree-zero identifications. This is not a claim that the degree-zero map is yet invertible.

## Proof structure

- CondensedMonoidal: full symmetric closed structure via the monoidal sheaf reflector.
- ProbeTensor and ProbeTensorNatural: pointwise direct sum/free tensor comparison on generators, restriction compatibility, sheafification and functor naturality; transport of tranche 044's Ext vanishing.
- ProbeTensorExact: exactness via Stonean evaluation and exact indexed sums, giving flat free probes.
- InternalDerivedSetup: Grothendieck abelian structure and actual injective-resolution derived functors, precomposition and canonical degree-zero isomorphisms.
- InternalDerivedAcyclic and InternalDerivedVanishing: the ordinary positive Ext vanishing for tensors by Stonean probes gives epimorphisms after internal Hom on the injective-resolution syzygies. Exactness of the resulting internal Hom complex gives higher internal vanishing.
- FreeProbeTensor: product of two free probes is the free module on the product profinite space. The previous free-source Ext theorem therefore gives higher internal free-source vanishing.
- InternalCanonicalComparison: actual canonical precomposition, isomorphism in positive degrees, and commutation of the degree-zero identification with the ordinary precomposition map (using naturality on cycles and homology of injective resolutions).

## Evidence

Nine new Lean modules, 535 lines. Local SSD compilation at the unchanged Lean and Mathlib pins. The missing pinned Braided.Reflection module and 44 missing injective-resolution dependency modules were rebuilt in the workspace overlay; no shared cache or pin mutation.

Endpoint: CMDGCondensedCM4P3DerivedCM5R0InternalCanonicalComparison.lean.

Endpoint SHA256: 14d3b91cc2d4846f30cfada581f21ffc8a13cead04747fde952ecbc6dce7310a.

All 344 transitive CMDG source files match the compiled workspace byte-for-byte, with corresponding compiled objects present. Sorted source manifest SHA256: 896029389ce35e179ea0ca73f3b5cb12699e0b94dffb0fbc4bfd7ae6e2815f3c. Both pinned configuration files match. Local capture 02cc0da3684d43dbb81509fec30dcfb2.

Endpoint local compiler capture c32481d9b65c49f0b03d5c2b322c920f: both positive and zero comparison theorems depend only on propext, Classical.choice, Quot.sound. Local evidence is not independent certification.

## Residual obligation

Establish invertibility of the ordinary internal precomposition map at degree zero on all Stonean probes, with canonical evaluation compatibility. Then lift the all-degree result to the actual derived category comparison and prove the genuine internal derived biduality statement. The positive-degree theorem alone does not establish this. Independent mathematical and source-semantic reviews remain separate. Native admission is governed by the protected merge process.
