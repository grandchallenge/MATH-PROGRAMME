# CM5 R0: unconditional probe-relative higher Ext (044)

## Exact result

For a profinite space P, let R_P(A) denote the sheafification of the presheaf sending U to the direct sum of A(U) indexed by continuous maps U to P. The functor relativeOnSheaf (probeSet P) implements this construction on genuine condensed modules. For arbitrary profinite P, T, S and positive q, the following holds:

$$
\mathrm{Ext}^{q}(R_P(G_T),G_S)=0,
$$

where G_T and G_S are the genuine free solid coefficient modules. This is the endpoint relativeSolid_genuineTarget_extPositive_zero. No nonemptiness, finite-index or Breen–Deligne package assumption remains.

For arbitrary index sets I, the analogous indexed-presheaf models of integer, real and circle products form an actual short exact sequence after sheafification. Its connecting homomorphism gives an additive equivalence from integer-product Ext in degree n to circle-product Ext in degree n+1. The real model has zero Ext in every degree, including degree zero; the integer model has zero positive Ext; the circle model has zero Ext in degrees at least two. These are the unconditional relative model endpoints. The integer model is identified with the image under R_P of the genuine condensed integer product by relativeIntegerIso.

## Proof structure

- ProbeRelativeExact uses pointwise exactness on Stonean tests, exactness of coproducts of modules, dense-site comparison and sheafification. It does not assume a global lift on arbitrary compact tests.
- ProbeRelativeRealCircle applies this construction to the actual continuous-map presheaves and integer inclusion and circle quotient maps.
- ProbeIndexLocal handles finite supports of free-indexed module coproduct elements and common covering refinements, including coincident indices after restriction. ProbeIndexLocalization handles local injectivity by passing to the indexed kernel and local vanishing; together they show that indexing followed by sheafification respects sheafification equivalences.
- ProbeRelativeDiscrete constructs the additive relative functor on genuine sheaves, identifies the relative integer-product model with its image, and identifies the relative scalar coefficient with the ordinary free condensed coefficient module on the probe.
- ProbeRelativeBoundary transports finite biproducts along the additive functor, invokes the proved relative real vanishing, uses the actual connecting map in the Ext exact sequence, then applies the prior finite-coordinate circle descent to pass from finite products to arbitrary products.
- ProbeRelativeUnconditional instantiates the existing actualUniversalBD from 043. For empty probes it proves the integer model is zero directly, not by choosing a basepoint. The boundary then also gives the circle vanishing.
- ProbeRelativeSolid transports via the genuine solid-integer-product isomorphism and detects Ext classes in the genuine target product coordinatewise.

## Local execution evidence

Pinned Lean 4.33.0-rc1, Mathlib 79d0395a1825a6264ad5d269e35e60537518955e; SSD workspace cmdg-3807-e58a157. One missing cached Mathlib module, Algebra.Category.ModuleCat.Products, was compiled from pinned source (capture f2c799db6720449ba08f30e99d7d1804); the pins were unchanged. All eight new modules compile (619 lines).

| Module suffix | CHAD execution capture |
|---|---|
| ProbeRelativeExact | c2348abdcb5b430abd25d07f8ab6db9c |
| ProbeRelativeRealCircle | 70cb3483044f4424bb5ce3cb49678de6 |
| ProbeIndexLocal | af7b1b22f1454737981eabfe482c1455 |
| ProbeIndexLocalization | 0e441269609c41afa2ffa0197ff50fc1 |
| ProbeRelativeDiscrete | 94abba377bd640d8b67284f4037f0ce0 |
| ProbeRelativeBoundary | d8ee9eb198a94581830566dba928a2e8 |
| ProbeRelativeUnconditional | b7f05f03bc724eb6ab4fea81b8c5d865 |
| ProbeRelativeSolid | 89465c047030497da95ea7ea4a8d8986 |

Endpoint source SHA256: 0262376aecb3128fd825986f270e36087affc1208152fb8536fe4daa3dee1989. The transitive CMDG closure comprises 335 modules, with exact source-byte equality to the compiled workspace, existing compiled objects, and matching toolchain and manifest. Digest of sorted module-name, space, source-SHA256, newline entries: f3434fa2d2a7fc00432cb5ab8b9bc60e5a14a28e9e9f67a87ec92e74c6c48e33 (capture f41bd9530715413d8881053a2667f8ed). The final three genuine-product/solid endpoints print only propext, Classical.choice, Quot.sound. Local records are not independent authenticated replay.

## Boundary and next obligation

This advances the internal duality route but does not identify R_P(A) with the tensor by the free condensed module in a formally constructed closed monoidal category, nor construct the internal derived Hom comparison or identify its degree-zero evaluation map and naturality. Those are separate obligations; full internal biduality is not claimed. Tranche 043 is already protected-admitted (PR #3866); source-semantic and independent certification reviews remain separate. This tranche requires native exact-head replay and protected admission.
