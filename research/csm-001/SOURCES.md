# CSM-001 — source-critical prior-art and novelty register

**Edition:** 2026-11-04. **Status:** preliminary abstract/metadata-level source reconstruction; complete theorem-by-theorem source-semantic audit remains OPEN. This ledger does not certify the cited proofs or GCL novelty.

| Key | Primary material | Source-grounded scope | Research boundary |
| --- | --- | --- | --- |
| CSM-S01 | Tobias Fritz, [A synthetic approach to Markov kernels, conditional independence and theorems on sufficient statistics](https://arxiv.org/abs/1908.07021), *Advances in Mathematics* 370 (2020), article 107239, [DOI](https://doi.org/10.1016/j.aim.2020.107239) | Markov categories, conditioning/disintegration, conditional independence and probability semantics | Do not assert categorical probability was invented by CSM. Weighted non-normalized partition kernels require an explicit bridge. |
| CSM-S02 | John C. Baez, Owen Lynch, Joe Moeller, [Compositional Thermostatics](https://arxiv.org/abs/2111.10315) | Operadic composition of entropy-bearing convex state spaces, covering classical, quantum and generalized probabilistic thermostatic systems | Do not present entropy maximization or its compositional treatment as new. Compare precise compositional operations before a claimed extension. |
| CSM-S03 | Grégoire Sergeant-Perthuis, [Compositional statistical mechanics, entropy and variational inference](https://arxiv.org/abs/2403.16104) (2024) | A-specifications as poset representations, invariant Gibbs states, extremality and variational/message-passing structures | Gibbs specifications as categorical invariants are existing work. A new Gibbs reconstruction result must be stronger/different in exact hypotheses and conclusion. |
| CSM-S04 | A. C. D. van Enter, R. Fernández, A. D. Sokal, [Regularity Properties and Pathologies of Position-Space Renormalization-Group Transformations](https://arxiv.org/abs/hep-lat/9210032); [1991 PRL DOI](https://doi.org/10.1103/PhysRevLett.66.3253) | Non-Gibbsian effective measures under certain renormalization transformations, with specific dimensions and conditions | A claim that coarse-graining can destroy Gibbsianness is known. Need exact model, hypotheses, locality class and transformation before claiming novelty. |

## Explicit non-novelty ledger

| Statement | Status |
| --- | --- |
| Nonnegative weighted matrices compose by sum-product | Classical linear-algebraic fact |
| Finite periodic Ising partition function is a transfer-matrix trace | Classical statistical mechanics |
| Pushforward of finite weights preserves total weight | Elementary finite identity |
| Gibbs variational principle and KL gap | Established information/statistical mechanics |
| Markov categories provide a synthetic probability framework | Established prior research (CSM-S01) |
| Entropy-maximizing systems compose operadically | Established prior research (CSM-S02) |
| Gibbs phases admit categorical invariant descriptions in A-specification framework | Established prior research (CSM-S03) |
| Certain renormalizations produce non-Gibbsian measures | Established prior research (CSM-S04) |
| A unified necessary/sufficient categorical preservation/obstruction theorem covering a new physical class | **PROPOSED; UNPROVED; novelty not established** |

## Source audit obligations (G0)

1. Read and pin precise final theorem/proposition numbers and definitions in CSM-S01–S04, including publication-version differences.
2. Compare categorical probability vs unnormalized semiring-weighted semantics and clarify when normalization is well-defined.
3. Extract exact DLR hypotheses, quasilocality and extreme-phase definitions from existing Gibbs-specification work.
4. Map existing RG preservation and non-Gibbsian counterexample classes; identify what the proposed new theorem would genuinely add.
5. Record a negative novelty verdict as a valid result if the candidate is already implied by cited theorems.

All source links above are discovery anchors; no independent proof-semantic replay is asserted. Citation corrections should update this ledger before mathematical claim promotion.


## WP58 transport comparison (2026-12-10)

Targeted theorem/hypothesis comparison, not exhaustive proof audit. The fixed-A bilayer has two interacting Ising layers, a shared conserved physical count and rung exchanges. The periodic equilibrium retains a two-phase mixture; WP57's pure-orientation clustering and count-collision bounds are not uniform arbitrary-boundary grand-canonical mixing. A theorem for a single phase or a Bernoulli reference measure cannot be applied merely by identifying the conserved density. 

| Key | Primary source and inspected locations | Comparison with WP58 |
| --- | --- | --- |
| CSM-T01 | Varadhan and Yau, [Diffusive Limit of Lattice Gas with Mixing Conditions](https://intlpress.com/site/pub/files/_fulltext/journals/ajm/1997/0001/0004/AJM-1997-0001-0004-a001.pdf), Asian J. Math. 1 (1997), 623–678. Section 2, Assumption A (2.7), variational formula (2.22), Theorem 2.1; Sections 6–9 proof outline. | Assumption A imposes uniform local covariance decay over boundaries, chemical potentials and box sizes. Theorem 2.1 gives hydrodynamics under that assumption, convergence of initial empirical density and uniqueness of the weak PDE solution. The local-corrector variational principle, fluctuation-dissipation decomposition and block replacement are prior art. Our equilibrium fixed-mode residual test is not the same conclusion as their hydrodynamic law of large numbers. Their mixing hypothesis is not established for the bilayer. |
| CSM-T02 | Lu and Yau, [Spectral Gap and Logarithmic Sobolev Inequality for Kawasaki and Glauber Dynamics](https://deepblue.lib.umich.edu/bitstream/handle/2027.42/46486/220_2005_Article_BF02098489.pdf?sequence=1), CMP 156 (1993), 399–433, Theorem 2, (1.22)–(1.23). | Under A.1–A.3 the canonical variance/Dirichlet ratio is bounded by a constant times the square of box side, uniformly in particle count and boundary. WP58 section 11 uses a much weaker exponential-in-volume bound with no such mixing assumptions. This is not an improvement of the classical gap estimate in its regime. |
| CSM-T03 | Cancrini, Cesi and Martinelli, [The spectral gap for the Kawasaki dynamics at low temperature](https://ricerca.univaq.it/handle/11697/19621) (1999); institutional abstract with precise scope at [Sapienza](https://iris.uniroma1.it/handle/11573/66647). | The two-dimensional free-boundary coexistence-density example has an exponentially small gap; the all-boundary lower gap bound is exponentially small in surface size. Neither is a proof that a particular layer-even Fourier current couples to a slow mode in our periodic bilayer. Abstract-level only; full theorem audit outstanding. |
| CSM-T04 | Benois, Esposito and Marra, [Equilibrium fluctuations for lattice gases](https://www.numdam.org/article/AIHPB_2003__39_5_743_0.pdf), AIHP 39 (2003), 743–777, abstract and Theorems 2.1, 3.1, 3.2. | A thermal lattice gas with density, momentum and energy in dimension three; generator correctors and a Boltzmann–Gibbs estimate lead to a modified vector fluctuation field with an OU limit. The current correction and dynamical fluctuation program are known. WP58's static Gaussian theorem is strictly weaker than a dynamical CLT; its distinct two-layer canonical measure and conserved variables prevent direct application. |
| CSM-T05 | Funaki, Gu and Wang, [Quantitative Homogenization and Hydrodynamic Limit of Nongradient Exclusion Process](https://doi.org/10.1002/cpa.70034), CPAM 79 (2026), 1562–1672; [preprint](https://arxiv.org/abs/2404.12234). Publisher abstract and [arXiv v3](https://arxiv.org/html/2404.12234v3), section 1.1, formulas (1.13)–(1.15), (1.24)–(1.28), Hypothesis 1.2 and section 7.1. | Quantitative local correctors and density-uniform approximation for a nongradient exclusion process with Bernoulli equilibrium; quantitative hydrodynamics. General Gibbs-reversible models are identified as a further direction. No implication for our ordered canonical bilayer has been established. Local-corrector homogenization is prior art, not CSM novelty. |

**Novelty disposition:** the Schur-complement spectral identity, affine Dirichlet minimization, conditional variance, resolvent order, block comparison and semigroup smoothing are standard mathematical tools. The specific reflected-defect lower bound, canonical two-layer fluctuation analysis, energy-controlled coarse lift and one-pair observable-weighted tail bracket are model-specific candidates for comparison, not established novel general theorems. The decisive fixed-A current estimate is open. The joint dilute limit is a separate controlled scaling regime, not a resolution of that target. Further source work should examine low-temperature phase-restricted nongradient transport and multicomponent conservative reaction-diffusion models. Do not substitute the absence of a matching theorem in this limited search for a novelty proof. PDF text was inspected at the stated locations; page-image retrieval for the Varadhan–Yau, Lu–Yau and Benois–Esposito–Marra PDFs failed, so exact formula typography and complete source-semantic replay remain outstanding.
