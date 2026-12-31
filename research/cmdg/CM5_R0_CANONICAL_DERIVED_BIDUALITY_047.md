# CM5 R0 tranche 047: canonical derived biduality

## Result

For arbitrary profinite probes and integer products, relative scalar morphisms factor through finite coordinate restrictions. This is uniform over each entire probe, including the empty probe. The boundary map of the actual relative real-circle short exact sequence is natural under those restrictions. Transport through the natural tensor comparison yields the corresponding finite-support theorem for genuine free-probe tensors.

The canonical map from the coproduct of scalar duals to the internal dual of the integer product is an isomorphism. Surjectivity follows from finite support on Stonean probes and the finite biproduct identities. Injectivity follows from joint detection by the discrete finitely supported coordinates, and compatibility of the canonical map with coordinate inclusions.

The evaluation-transpose unit is an isomorphism on integer products and hence on genuine free solid objects. This is a statement about the specified unit, not merely an abstract isomorphism of objects. Its naturality and the scalar-unit case are proved using actual closed monoidal evaluation and adjunction identities.

Both the genuine free solid object and its ordinary scalar dual are acyclic for scalar internal Hom. In the latter case, the canonical product-dual isomorphism reduces the assertion to coproducts of the scalar object. For every injective resolution of the discrete integer coefficient, the canonical augmentation from the ordinary dual in degree zero is a quasi-isomorphism. The evaluation-induced cochain morphism into the second dual resolution is also a quasi-isomorphism, and its localization is an isomorphism in the actual derived category. Its degree-zero component uncurries to the evaluation pairing followed by the resolution augmentation.

## Formal endpoints

- RelativeBoundarySupport: relativeIntegerHom_finiteSupport_all.
- RelativeIntegerNatural: tensorIntegerHom_finiteSupport.
- ProductDual: productDualMap_coord.
- ProductDualEpi: productDualMap_epi.
- ProductDualMono: productDualMap_isIso.
- CanonicalBidualUnit: bidualUnit_natural, bidualUnit_solid_isIso.
- BidualAcyclic: solidScalarDual_higherZero, solidScalarBidual_higherZero.
- DerivedBidualUnit: solidDerivedDualAugmentation_isIso, bidualEvaluationComplex_pairing, solidDerivedBidualEvaluation_isIso.

All files use prefix CMDGCondensedCM4P3DerivedCM5R0 in the existing CMDG-NAT-CONCORDANCE-001 fixture. The proof uses the protected tranche 045 and earlier dependencies; no unmerged tranche 046 declaration is imported.

## Evidence and limits

Eight new Lean modules, 792 lines. The full transitive CMDG source closure (350 modules) is byte-identical to the compiled SSD workspace, with corresponding compiled objects and identical Lean toolchain and lake manifest. Sorted source-digest manifest SHA-256: e209edd81b6ed14b4ecd7b4e42f506d8d688e5726b09c5fd827f011da229ab0c. Endpoint SHA-256: c309453e15d30aba07035083f7b18f1664e569c16fcda6dba3c63af367bb93d1.

Local execution captures: bb5dbd907d9042ce9ccbb51364135fb3, 644d5d7a7be94e74b61005c60e9fe658, 7b06d330b9174705af45783e6fb9fd91, 3f7168b842a14998a0a57729b317717c, a6763a0122854dd0aa89623d8b797e60, e6a4d5f6fcb64e9fb879d330855b0392, 70ac669150af49738939af388c4c751a, d7a69701177040cd96e27f1f9db5b8d9. Closure capture cc09587cb2f34e12ba42c1bfc6d59a52. Endpoint axiom audit: propext, Classical.choice, Quot.sound only. These captures are local execution evidence, not independent certification.

The derived bidual is represented using the proved canonical degree-zero replacement for the first dual and a genuine injective resolution for the second. This does not construct a general unbounded derived closed monoidal bifunctor or prove agreement with a separately formalized unrestricted derived tensor-Hom adjunction. Source-semantic concordance and independent adjudication remain separate obligations. No Liquid Tensor theorem or general CM5 capstone certification is claimed.

Next mathematical task: establish the comparison with the unrestricted derived evaluation/adjunction construction, with the precise source theorem and its hypotheses locked before capstone admission.
