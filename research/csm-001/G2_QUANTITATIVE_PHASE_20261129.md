# CSM-G2-WP28 — quantitative observation words and within-phase nonlocality

Internal candidate; originality UNADJUDICATED, no MATHCERT. WP27 PR 3877 merged at 169960bdc4f92377175bca096a74668215a12e92. Current protected base 2efd261ea5c17351c2bab1d4583b79afdd602a22 contains byte-identical WP27 research and test files (local history is shallow, so ancestry traversal alone did not establish this). Reuses WP24–27 mathematical inputs.

## 1. Uniform characteristic-function estimate

Use WP27 notation, half-filled equilibrium, fixed lambda>0, and real normalized Fourier coordinates at distinct sine/cosine indices 1<=k<=K<N/4. Let A_j=2N^2 omega_j D, omega_j=1-cos(2 pi k_j/N), and let the finite-rate OU comparator have drift A and stationary covariance chi I. Constants below depend on lambda but not K,N or the time horizon. WP26's block estimate ||W_j||_-1<=C N^(5/4) is uniform in the chosen index: its proof uses only |a_{j,i}|<=sqrt(2), not a derivative bound. WP27's arc argument similarly gives E|Y_j(0)|^2<=C. Discrete trigonometric orthogonality holds in the specified index range. The mean infinite activity kappa=2D chi.

For endpoint t, the drift-error convolution uses h(u)=exp(-A_j(t-u)). By extending h by zero and applying Cauchy-Schwarz to its translated products, stationarity and the nonnegative reversible covariance give variance <=2 N^(-2)||W_j||_-1^2 integral h^2. Since integral h^2<=1/(2A_j), WP27's variation-of-constants remainder has L2 norm <=C k_j N^(-1/4), uniformly in t>=0. Here A_j is bounded above and below by positive lambda-dependent multiples of k_j^2.

For an arbitrary finite list of endpoints t_l>=0 and real coefficients u_lj, define S=sum_lj |u_lj| and deterministic integrand h_j(v)=sum_l u_lj exp(-A_j(t_l-v)) 1_{v<=t_l}. Then ||k_j h_j||_{L2(dv)}<=C sum_l |u_lj|, and ||h_j||_infty<=sum_l |u_lj|. WP27's bracket estimate, applied with weights N^2 Delta a_j Delta a_k/(jk) bounded uniformly (j,k here denote frequencies in this estimate), gives

$$
\mathbb E|\Gamma_{ij}-2\chi A_i\delta_{ij}|\le C k_i k_j N^{-1/2}.
$$

The deterministic comparator bracket is exact by discrete orthogonality. Hence the integrated scalar bracket discrepancy is <= C S^2 N^(-1/2), and integrated expected bracket <=C S^2. A jump of the integrated martingale has magnitude <=C K S N^(-3/2). The compensated exponential proof in WP27, keeping its Taylor remainder and integrating the scalar error with the nonexpansive integrating factor, bounds its characteristic-function error, even with a time-zero multiplier of modulus <=1, by C(S^2 N^(-1/2)+K S^3 N^(-3/2)). Replacing all endpoint drift errors costs <=C K S N^(-1/4) by |exp(ix)-exp(iy)|<=|x-y|.

For the initial vector, apply the one-endpoint formula at time one and stationarity. Its characteristic function differs from the Gaussian fixed-point equation by the sum of these three errors with S=||u||_1. Iterate with u replaced by exp(-A)u: its l1 norm shrinks by a common factor strictly below one, independent of N and K. Each power of S is summable, and continuity at zero yields the same bound up to a constant against the stationary Gaussian initial law. Insert this in the multi-endpoint formula (the initial coefficient l1 norm is <=S). The resulting joint characteristic-function bound against the stationary OU with finite rates A is

$$
|\widehat P_N(u)-\widehat P_{\rm OU,N}(u)|
\le C_\lambda(K S N^{-1/4}+S^2 N^{-1/2}+K S^3 N^{-3/2}).
$$

It is uniform over endpoint times and their number, with dependence on the test explicitly through S. For the continuum rates D(2 pi k)^2, the relative rate discrepancy is O(K^2/N^2). The difference of the two Gaussian covariances at any lag is bounded entrywise by C K^2/N^2 using sup_{v>=0} v exp(-v)=1/e and the mean value theorem. Comparing their nonpositive characteristic exponents adds at most C S^2 K^2/N^2. No path-space metric is asserted.

## 2. Observation budget via Fourier test norms

For a bounded test g represented as integral exp(i u dot y) d mu(u) with a finite complex measure mu, let M_p(g;mu)=integral ||u||_1^p d|mu| for p=0,1,2,3. Integrating Section 1 gives error <=C [K N^-1/4 M_1+(N^-1/2+K^2/N^2) M_2+K N^-3/2 M_3]. Products have representing measures given by convolution after lifting each factor to the joint time-coordinate space. For p>=1 the moment of a product of m factors is bounded by m^(p-1) sum_i M_p(i) product_{j!=i} M_0(j), by triangle inequality and the power mean inequality. No assertion that arbitrary bounded continuous tests admit these representations.

Let W be the product of H nonnegative likelihoods, each <=1, and let |f|<=1. If microscopic evidence e_N=E_N W>0 and OU evidence e=E_OU W>0, the normalized error is <= (error(fW)+error(W))/max(e_N,e), by the ratio identity in either direction. In particular if e>=epsilon>0, this gives a certificate without an independent microscopic denominator lower bound except positivity. If e_N=0, the microscopic posterior is undefined; error(W)<e ensures positivity. With M_0<=1 and M_p<=B for all factors (including the target) and p=1,2,3, the bound is

$$
C_\lambda B \epsilon^{-1}[K(H+1)N^{-1/4}+(H+1)^2(N^{-1/2}+K^2/N^2)+K(H+1)^3 N^{-3/2}].
$$

This allows growing finite words and mode sets when the displayed quantity tends to zero, without a restriction on their deterministic elapsed time. Example K=O(N^1/16), H=O(N^1/16) and epsilon bounded below give convergence; if only likelihood lower bound m<1 is available, e>=m^H, and a logarithmic observation budget can suffice (fixed K, H<=a log N with a log(1/m)<1/4). The constants are not numerically calibrated; these are sufficient asymptotic budgets, not sharp or necessary capacities. The Fourier norm assumption may itself become harder as dimension grows. Exact finite support versus Gaussian continuity still forbids TV convergence.

## 3. Canonical upper-layer limit is exactly the symmetric Ising mixture

Let m=L^2, and let q_L be the periodic zero-field Ising law of a single transformed layer in WP24. Write p_a=q_L(M=a), Z=sum_a p_a^2. The upper-layer marginal mu_L of the canonical bilayer has density p_M/Z relative to q_L, hence relative entropy H(mu_L|q_L)<=log(m+1), since Z>=1/(m+1). This subextensive entropy cost and translation invariance imply the zero-field DLR equations in every subsequential local limit. Here is a direct local proof, avoiding an unverified equivalence-of-ensembles assumption.

Fix a finite target region B and a finite exterior window W containing its nearest-neighbor boundary. Place J_L>=c(B,W)m translates of B on the torus, with their enlarged windows pairwise disjoint and no interactions between blocks. Let D be the complement of their union. The reference conditional law q_L on the union given D is the product of zero-field Ising kernels gamma_B at the translated boundaries. Relative entropy chain rule and superadditivity against a product reference give

$$
\log(m+1)\ge \sum_{j=1}^{J_L}
\mathbb E_{\mu_L} H(\mu_L(\sigma_{B_j}\mid \sigma_D)\mid\gamma_{B_j}).
$$

Indeed subtracting the sum of marginal divergences from the joint divergence leaves the nonnegative mutual information relative to the product of its own marginals. Each translated window W_j lies in D and contains the kernel's boundary. Convexity of relative entropy under mixing reduces each divergence to the corresponding conditional on W_j. By translation invariance these reduced expectations agree with the one on B,W. Therefore the latter tends to zero, and Pinsker's inequality gives vanishing mean TV error. For any cylinder test of exterior spins in W this proves the local DLR identity in the limit; varying finite W and using the monotone class theorem proves the full identity. The local kernel is continuous because the interaction is finite range.

The limiting marginal is spin-flip symmetric. Import the Aizenman–Higuchi theorem: every zero-field nearest-neighbor ferromagnetic Ising Gibbs state on Z^2 is a mixture of the plus and minus pure phases (Coquille–Velenik, PTRF 153 (2012) 25–44, https://www.unige.ch/~velenik/papers/abs_CV10.html ; Friedli–Velenik, Statistical Mechanics of Lattice Systems, Ch.3 p155). Thus at WP24's fixed sufficiently low beta the only possible limiting upper marginal is (mu_plus+mu_minus)/2. This establishes convergence of that marginal, not the joint two-layer law. The two phases have opposite nonzero spontaneous magnetization m_star. The pure phases are translation ergodic (extremal Gibbs states and translation invariant); the independent iid observation noise preserves ergodicity of each component. The two observed laws nu_plus and nu_minus are distinguished by the spatial plus average, whose almost-sure values are (1-r)(1/2 +/- m_star/6). Consequently the observed invariant component law is precisely this binary phase for this upper-layer observation, unlike the general counterexample in WP27.

## 4. Even a known equilibrium component is nonquasilocal

Fix either pure starting phase mu_s, s=+ or -. Use the WP25 erasure-plus-binary-noise channel with r in (0,1). Let B_R be a square containing the origin. Condition on all observations in B_R excluding the origin being erased, and all observations in B_M minus B_R (M>R) being +, respectively -. These finite exterior events have positive probability in either observed pure component. Erasures contribute only constants to the hidden law. A plus observation multiplies the hidden-spin weight by a constant times exp(h sigma), h=(log 2)/2, and minus by exp(-h sigma). Thus the hidden posterior is the pure starting Gibbs measure tilted by a finite annulus field of sign +/-.

For fixed R and M tending to infinity, every local subsequential limit of this posterior is Gibbs for the field +/-h outside B_R and zero inside B_R: each fixed local specification eventually agrees and is finite range. Import nonzero uniform field uniqueness (Friedli–Velenik, Statistical Mechanics of Lattice Systems, Theorem 3.25(1), p104, https://www.mat.uniroma3.it/users/betta/ME440/Velenik_Friedly_Statistical_Mechanics_of_Lattice_Systems.pdf). The field with a finite hole is a bounded finite perturbation of this uniform-field specification. Multiplying Gibbs measures by exp of the finite energy difference and normalizing gives a bijection of Gibbs sets, with inverse tilt (check the finite-volume conditional equations), so it too has a unique Gibbs state. Hence the tilted finite-annulus posteriors converge to that unique state independently of the original pure phase.

Ferromagnetic monotonicity in fields and boundary conditions now compares the positive hole-field state with the zero-field plus state, taking plus boundary in both finite-volume approximations. Its origin magnetization is at least m_star; the negative hole-field state analogously has magnetization at most -m_star by minus boundary comparison. Therefore the difference of the two finite-annulus predictions of Y_0=+ has limiting lower bound (1-r)m_star/3. For any version of the full exterior conditional under either fixed nu_s, these finite-event predictions are averages of that version. They lie in the essential range over the all-erased B_R exterior cylinder, giving

$$
\mathrm{ess\,osc}_{C_R}\ \nu_s(Y_0=+\mid Y_{\ne0})
\ge (1-r)m_\star/3 .
$$

Every finite exterior neighborhood of the all-erasure configuration contains such a cylinder. Full support follows from strictly positive channel probabilities. Thus neither observed pure component is quasilocal; even retaining the full original invariant component does not eliminate observation-induced hidden phase selection. This is a conditional locality obstruction for the actual upper-layer marginal of WP24, with the specified erasure channel, not a claim for ordinary binary noise or both-layer observations. Rare annuli are enough to obstruct uniform locality; no claim that typical histories have large error.

Classical inputs: Aizenman–Higuchi, Lee–Yang uniqueness and ferromagnetic monotonicity, entropy chain rule/Pinsker, and the canonical estimates of WP26. The source abstracts/text explicitly state the first two theorems; textbook PDF screenshot attempts failed (timeout/cache miss), so the relevant pages were checked from extracted text. No independent proof of those classical inputs. The CSM synthesis is the entropy packing transfer from the canonical collision measure and the finite-annulus posterior obstruction.

## 5. Remaining scope

The quantitative Fourier certificate is a sufficient budget with uncalibrated interaction constants, not an optimal capacity result. The phase result identifies an irreducible distinction between the equilibrium component and the hidden Gibbs specification induced by observations. Next: observation-dependent posterior phase selection and restricted classes of histories admitting uniform conditional locality, plus calibrated finite-size error bounds. No MATHCERT or G3 promotion.

## 6. Reference evidence

Six regression groups check finite Fourier-measure convolution moments, the asymptotic budget arithmetic, normalized ratio inequality, the canonical collision marginal and entropy bound, invertible finite field tilts and their monotonicity on a finite star, and invalid inputs. Rational arithmetic is used except for the logarithms in the finite entropy diagnostic. At K=H=N^(1/16) for N=2^16,2^32,2^48,2^64, the envelope before the unknown constant and evidence amplification is respectively about 0.4101595, 0.0785065, 0.0175830, 0.0041505. These are symbolic budget evaluations, not simulations at those sizes or calibrated accuracy promises. The finite star is an algebraic reference for the field reweighting, not an empirical replay of the infinite-volume nonquasilocality theorem.
