# CSM-G2-WP53 — conserved-mode predictive retention in the phase-coexistent bilayer

Internal analytical candidate. WP52 research #4127 and public #4128 verified merged at 766a96a95309429dccd4ca0f09466613c197961e and 556df1d4a72658025a8437c5145bae1c12905140, with live heading and figure verified by capture cb2b05f4fbb6499aad10edc8c95a0383. Protected base 2beef44f4ba664e14bebe5d58e4715cdac343fad. This proves a diffusive-scale retention obstruction, not a hydrodynamic limit or independent certification.

## 1. Observation contract and phase separation

Retain WP24's even n by n periodic conservative bilayer, m=n^2 cells, N=2m physical occupations, total count m, aligned bond weight A=exp(2 beta), beta>=0 fixed and finite. The physical Gibbs law pi is the product of the two transformed ferromagnetic Ising weights conditioned on equal transformed magnetizations. The generator G has one rate-one heat-bath clock per physical horizontal/vertical intralayer nearest-neighbor edge and per rung. All rates are autonomous. For low-temperature phase persistence use exactly WP24/50/52's inherited sufficiently-low-temperature surface-order regime. The finite variance and dynamical retention inequalities below hold at every fixed finite beta>=0, irrespective of phase coexistence.

Write q_i=x_i+y_i-1, the centered physical cell count, so sum_i q_i=0 exactly. For a real cell weight b with zero sum, define the density observable F_b=sum_i b_i q_i. Use real Fourier modes of nonzero integer wave vectors k with squared Euclidean norm <=K^2, K fixed, n>4K (or any subspace of their span). Choose one sine and one cosine for each +/- pair, normalized in the cell counting inner product. Denote the real weight space V, dimension d. All its weights have zero sum on EACH parity class i_1+i_2 mod 2, because the checkerboard character is the lattice wave vector (n/2,n/2) and is absent from the band. The finite proof more generally needs only these two zero-sum conditions and a bound on the discrete Laplacian Rayleigh quotient.

Layer exchange maps (x,y) to (y,x), preserves the canonical energy, conjugates the physical clocks and reverses M=sum_i(2x_i-1). It leaves the entire cell-count trajectory invariant. With WP50's independent fair tie-break on M_0=0, the initial sign S_0 is fair, and the law of the entire density trajectory conditional on S_0=+ is IDENTICAL to that conditional on S_0=-, and to the unconditional density trajectory law. No stationary phase-conditioned chain or within-phase mixing is assumed. Thus the obstruction holds even when the observer is given S_0. At sufficiently low temperature S_0 also agrees with the physical phase throughout any polynomial horizon except on WP24's central-band event with vanishing probability; the exact L2 statements use the initial phase label, not conditioning on a future no-slip event.

Translation invariance and the fixed total count imply E_pi q_i=0. The same expectation holds conditional on either initial sign, for every future time by the trajectory symmetry. The observation and prediction contract here is real-valued density-mode measurements and squared loss, with optional independent additive centered finite-variance readout noise. It is not a bounded binary-label TV theorem. The physical fluctuation normalization is the cell l2 norm of b (for a cosine this means sqrt(2/m)); for the prediction obstruction we may additionally standardize by the true stationary variance or whiten a finite set of modes.

## 2. A uniform positive variance from the conservation constraint itself

The main difficulty is to prove that a long-wave mode has nonzero variance uniformly in system size in the canonical low-temperature law. Local pure-phase convergence alone does not justify a statement about fluctuations of growing spatial support. We give a finite-energy argument without invoking a CLT, susceptibility formula, mixing rate or equivalence of ensembles at that scale.

For any two distinct physical sites i,j, let T_ij exchange the two occupations. The physical measure is invariant in support under this operation. Its Radon-Nikodym ratio in either direction is at most C=A^8, because a swap flips at most two bits and each bit is incident to at most four interaction bonds. This holds also for interlayer or nonlocal transpositions; it is only a measure comparison, not an additional physical clock. Let p_ij=pi(eta_i != eta_j). For k distinct from i, exchanging j and k maps the event eta_i != eta_k to eta_i != eta_j (the identity if k=j). Thus p_ij >= p_ik/C. For every configuration, exactly m physical sites differ from eta_i because there are m particles and m holes. Summing over k distinct from i gives

$$
p_{ij}\ge \frac{m}{(2m-1)C}.
$$

Select one cell parity class and both layers over it. It has m physical sites, an even number. There are NO interaction bonds between sites in this selected class: nearest-neighbor intralayer edges connect opposite parities and the physical rung has no energy term. Pair these selected sites arbitrarily into a perfect matching. Condition on every bit outside this class and on the occupation sum of each pair. This fixes the total count of the selected class, so the canonical constraint adds no further coupling. Given these data the pair placements are independent: their energy consists of one-site fields from the fixed complement. On an active pair (sum one), the odds ratio of the two placements belongs to [1/C,C]. Its conditional Bernoulli variance is at least C/(1+C)^2.

Let w_i=b_(cell(i)) be the physical-site weight (same in the two layers). For each pair the weighted occupation sum varies by w_i-w_j. The law of total variance and the preceding activation lower bound give, for every matching in the selected class,

$$
\mathrm{Var}_\pi(F_b)\ge
\frac{m}{(2m-1)(1+C)^2}\sum_{(i,j)\ {\rm paired}}(w_i-w_j)^2 .
$$

The random matching is an averaging proof device, not an assumed dynamics. For a uniform perfect matching, each other site is the partner of i with probability 1/(m-1). The expected sum of squared differences is m/(m-1) times sum_i (w_i-bar w)^2. In our weight space the selected-class mean bar w vanishes. Perform this bound for each of the two parity classes and use the larger, which is at least their average. Since the physical weights have squared norm 2||b||_cell^2, this proves

$$
\mathrm{Var}_\pi(F_b)\ge v_{n,\beta}\|b\|_{\rm cell}^2,\qquad
v_{n,\beta}=\frac{m}{m-1}\frac{m}{2m-1}\frac{1}{(1+A^8)^2}
\ge v_\beta=\frac{1}{2(1+A^8)^2}>0 .
$$

This is a coercive lower bound for EVERY linear combination in the band, not merely each basis vector separately. The dependence on temperature is deliberately conservative; it is not a sharp thermodynamic susceptibility estimate. At fixed finite beta it has no dependence on growing spatial volume in the limit. Phase-independence in Section 1 transfers the same variance to either initial sign. The argument fails as beta tends to infinity with n if the floor vanishes; the zero-temperature frozen system is outside the conclusion.

## 3. Conservation limits how quickly these modes can change

Use the equilibrium Hilbert space L2(pi) and Dirichlet form E(F,F)=-<F,GF>. For the bond heat-bath operator K_e, an orthogonal conditional-expectation projection onto the exterior and bond sum, its Dirichlet contribution is E Var(F | exterior,bond sum). On a rung, F_b is unchanged because both sites carry the same weight. On an intralayer edge between cells i,j, its two active placements differ by b_i-b_j, so the conditional variance is at most (b_i-b_j)^2/4. Summing both layers yields

$$
\mathcal E(F_b,F_b)\le \frac12\sum_{\langle i,j\rangle}(b_i-b_j)^2.
$$

Each unordered torus cell edge is counted once. The cell graph Laplacian eigenvalue at k is 4[sin^2(pi k_1/n)+sin^2(pi k_2/n)], at most 4 pi^2 |k|^2/n^2. Hence for every b in V

$$
\frac{\mathcal E(F_b,F_b)}{\|F_b\|_2^2}
\le\frac{2\pi^2K^2}{n^2 v_{n,\beta}}
\le \frac{2\pi^2K^2}{n^2 v_\beta}.
$$

In particular the transport scale arises from the discrete spatial gradient of the conserved observable, not from a postulated macroscopic equation.

Let H_n=-G, self-adjoint nonnegative. For any centered F_b with nonzero norm the normalized spectral measure of H_n has mean E(F_b,F_b)/||F_b||^2. Convexity of exp(-t lambda) gives the spectral Jensen lower bound

$$
\frac{\mathbb E_\pi F_b(X_0)F_b(X_{n^2\tau})}{\mathbb E_\pi F_b(X_0)^2}
\ge \exp[-n^2\tau\,\mathcal E(F_b,F_b)/\|F_b\|_2^2]
\ge \rho_\beta(K,\tau):=\exp[-2\pi^2K^2\tau/v_\beta].
$$

This is strictly positive for fixed K,beta and finite diffusive time tau, uniformly in n satisfying the band contract. It is a lower bound, not an asserted exponential time law or diffusion coefficient. The phase-conditioned correlation is identical by layer exchange. For each single nonzero wave vector one may use K^2=|k|^2 in the bound. If exact finite variance and Dirichlet data are available, the first exponential is often far stronger.

There is also a spectral multiplicity consequence. The image U={F_b:b in V} is d-dimensional by Section 2 and lies in the layer-even, mean-zero subspace. Every vector in U has Rayleigh quotient bounded by 2 pi^2 K^2/(n^2 v_{n,beta}). By the finite-dimensional min-max principle H_n restricted to that symmetry subspace has at least d eigenvalues, counting multiplicity, no larger than this scale. These are separate from WP24's layer-odd phase mode. This does not identify individual eigenvectors as exactly Fourier densities or exclude further slow modes.

## 4. Operational obstruction to phase-only prediction

Take a stationary-variance standardized density mode Z=F_b/||F_b||_2. It has zero mean and unit variance even conditional on the given phase. Let Z_0 and Z_t be its initial and future values, t=n^2 tau. A predictor using only the initial phase has best squared-loss prediction zero and risk one. The linear predictor a Z_0 with a=E Z_0 Z_t has risk 1-a^2. Thus access to the initial density mode reduces the optimal achievable risk by at least

$$
\rho_\beta(K,\tau)^2 .
$$

This is an absolute positive excess risk in standardized units, independent of n. An exact linear readout is not required: if the observer receives Y=Z_0+xi where xi is independent centered noise with variance sigma^2, the best scalar linear predictor has risk 1-a^2/(1+sigma^2), so the improvement is at least rho^2/(1+sigma^2). The risk here is averaged under the stationary canonical experiment (equivalently under either given initial phase). The readout noise must have bounded variance in the standardized units; at very low temperature this can require resolving a small physical fluctuation. No uniform bounded-score or finite-bit observer claim follows merely from this L2 result.

For simultaneous modes choose an L2(pi)-orthonormal basis Z_1,...,Z_d of U (equivalently covariance-whiten the physical Fourier list; its covariance is positive definite). The vector Z_t has covariance I_d, and the lagged cross-covariance matrix C_t with entries <Z_i,P_t Z_j> is symmetric. Spectral Jensen for every linear combination yields the operator inequality

$$
C_{n^2\tau}\succeq \rho_\beta(K,\tau) I_d.
$$

Hence all d singular values are at least rho. With all d initial coordinates, the best linear predictor C_t Z_0 improves the phase-only total squared error d by ||C_t||_F^2 >= d rho^2. With independent isotropic noise of variance sigma^2 per standardized coordinate, improvement is at least d rho^2/(1+sigma^2).

For a more precise retention obstruction, consider any common r-dimensional linear predictive feature space at initial time, r<d. Its basis can be arbitrary square-integrable functions of the observed initial information, even nonlinear functions of the microscopic state, but all d predictions must be linear combinations of those r features. In each given phase use the conditional Hilbert space, where the density coordinates have the same orthonormality and lagged cross-covariance. The orthogonal projections of the d predictors onto U form a coefficient matrix B of rank <=r. If m_j is the conditional mean of the future j-th density coordinate given all the initial density coordinates (and the phase), then its projection onto U is row j of C_t. The same is true of the conditional mean given the full microscopic initial state and phase. For predictors that use information outside the chosen conditioning, use the latter full-state conditional mean (independent external randomization cannot improve squared loss). Bessel's inequality and the singular-value variational bound give

$$
\sum_{j=1}^d\|m_j-\widehat m_j\|_2^2\ge
\|C_t-B\|_F^2\ge(d-r)\rho^2 .
$$

The comparison to the conditional mean is the excess squared prediction risk when the predictors are measurable with respect to that conditional mean's input. For an elementary proof of the matrix inequality take an orthonormal basis of a (d-r)-dimensional subspace of ker B, on each of which ||C_t v||>=rho||v||. The conclusion concerns dimension of the common predictive linear span, NOT the number of unrestricted real-valued storage variables: a pathological nonlinear code can encode a finite high-dimensional vector in one real number, so no general bit-complexity theorem is asserted. A phase-dependent feature space with rank <=r in each phase obeys the same conditional bound. This is a mode-resolved, quantitative retention obstruction with exact rank accounting under its stated L2 contract.

## 5. Exact finite arithmetic, not a transport simulation

For n=4, choose k=(1,0), b_i=cos(2 pi i_1/4)/sqrt(8). The oracle enumerates the 65536 configurations of ONE transformed Ising layer, accumulating integer aligned-bond weights by its up count. Given the common up count, the two transformed layers are independent identically distributed; translation invariance makes each weighted sum mean zero. The physical cell mode is the difference of these two sums. Its variance is therefore twice the conditional one-layer second moment, averaged with squared count weights. Its Dirichlet energy is computed by summing all one-layer active nearest-neighbor swap rates times squared changes, with the second layer canceling the factor 1/2 in the Dirichlet jump identity. Rungs make no contribution. All expressions are exact rational numbers, using integer aligned weight A; no full 32-site canonical sector enumeration.

For the uniform reference A=1, variance and energy both equal 16/31, consistent with the half-filled finite population covariance and exact cosine relaxation rate one (microscopic time). For interacting references the exact Rayleigh ratio yields the first exponential bound of Section 3. Use (1-x/256)^256 <= exp(-x) for 0<=x<=256 to obtain rational lower enclosures (zero otherwise). Selected exact results below are rounded for display; lower columns are rounded downward.

| Aligned weight A | Variance (approx.) | Dirichlet energy (approx.) | Correlation lower at tau=0.05 | Standardized risk improvement lower |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 0.5161290323 | 0.5161290323 | 0.448766 | 0.201391 |
| 2 | 0.3339442230 | 0.1332506644 | 0.726573 | 0.527908 |
| 4 | 0.000517484947 | 0.000492047417 | 0.466821 | 0.217922 |
| 16 | 0.00000000745196659 | 0.00000000745059810 | 0.448832 | 0.201450 |

At A=4, microscopic time 16*0.05=0.8, the exact rational lower on correlation is approximately 0.4668218775 and improvement 0.2179226653. At A=16 the finite mode has extremely small absolute variance; standardized improvement remains about 0.20145. This is not a statement about an instrument with fixed absolute noise resolving those fluctuations. The finite results do not establish a diffusion coefficient or a large-volume covariance limit, and are not measured correlation or risk. The general finite-energy floor is intentionally very weak at low temperature (A=4,n=4 approximately 1.2818e-10 versus actual variance 5.1748e-4); the theorem's strength is its uniform positivity, scaling and rank, not optimal constants.

Seven regression groups passed, including exact random-matching identity, independent conditional pair-variance arithmetic, finite-energy floor, uniform and interacting canonical oracles, risk/rank/noise bounds, invalid input rejection. Numerical capture 712d8c941ac348bf98aacce489dc9623, tests 3.757 seconds, sweep 13.004 seconds. Local tests are not independently attested; they do not prove the asymptotic theorem.

## 6. A calculus of physical memory

WP24/50 retain a layer-odd phase mode over polynomial times. WP51 shows a strictly positive within-phase short-lag spatial prediction obstruction. WP52 proves phase-centered bounded local observables relax across any growing gap, enabling a phase-only interface for separated bounded local episodes. WP53 supplies a complementary layer-even d-dimensional space with uniformly nonvanishing stationary variance and correlation lower bounds on diffusive horizons, and an operational L2 retention obstruction. The three contracts are compatible because the WP53 observables grow in spatial support and are normalized fluctuations, not fixed cylinder tests. The density observation does not reveal which phase is present; even a perfect phase label cannot replace its memory.

The next transport target is an upper as well as lower approximation for the density fluctuation dynamics in the bilayer: identify the phase-resolved susceptibility, projected microscopic currents, non-gradient corrector and effective diffusion (or exhibit additional persistent fields). Seek a two-sided covariance/semigroup or martingale comparison under a precisely admitted observation contract. The present bound does not establish a Gaussian law, finite limiting susceptibility, fluctuation CLT, hydrodynamic closure, or arbitrary nonlinear information dimension. Source-semantic and non-author specialist review should compare finite-energy variance estimates, spectral Jensen/min-max and equilibrium conservative hydrodynamics; classical ingredients are acknowledged, the particular phase-even retention/rank synthesis is a scoped analytical candidate, originality unadjudicated.
