# CSM-G2-WP27 — conditioned equilibrium fluctuations and invariant component information

Internal candidate; originality UNADJUDICATED, no MATHCERT. Mathematical dependency: WP26 exact research commit 91f38f695adecee2304d09556d33b87b1fabe7fc; protected-integrated at 33cc9e66e55db0e61571fb5bc8e50fce97ba300d during development, with all three WP26 research and test files verified byte-identical to the original research commit. WP25 gradient and WP26 negative-Sobolev replacement are used for the specified half-filled canonical interacting ring. No non-equilibrium, growing-mode, total-variation, or arbitrary microscopic observation claim.

## 1. Fluctuation coordinates and microscopic activity

Fix lambda>0 independent of even N, K=N/2, equilibrium initial law pi_N. Use a finite fixed list of distinct normalized real nonzero Fourier functions a_j on the unit circle (sqrt(2) times cos or sin at fixed positive integer index k_j). Put a_{j,i}=a_j(i/N), Y^N_j(t)=N^(-1/2) sum_i a_{j,i}(x_i(N^2 t)-1/2). For N large their discrete inner products are orthonormal under averaging. WP25 gives the exact drift, with omega_j=1-cos(2 pi k_j/N), c=(1-lambda)/(2(1+lambda)), D=D_*(lambda):

$$
dY^N_j=-A_{N,j}Y^N_j\,dt+ dM^N_j-2cN^{3/2}\omega_j W^N_j(x(N^2t))\,dt,\qquad A_{N,j}=2N^2\omega_j D.
$$

Here W^N_j=sum_i a_{j,i} [psi_i-1/2-Psi'(1/2)(x_i-1/2)] and M^N is the centered Dynkin martingale, starting at zero. WP26's argument with these coefficients gives ||W^N_j||_-1<=C N^(5/4), and bounded E|Y^N(0)|^2 (see also Section 2). Orthogonal-space gap alone is not the argument.

Let b_i(x) be the actual rate of a swap of unequal bits across i,i+1, zero for equal bits. Its range is [0,1]. With discrete gradient Delta a_{j,i}=a_{j,i+1}-a_{j,i}, the predictable bracket density is

$$
\Gamma^N_{jk}(x)=N\sum_i \Delta a_{j,i}\Delta a_{k,i}\,b_i(x).
$$

All jumps of M^N are bounded in magnitude by C N^(-3/2), and Gamma is bounded uniformly in N. This follows directly from the rate-one heat baths and time change, not from an assumption of Gaussian microscopic noise.

At infinite stationary half density put s=sqrt(lambda), u=1/(1+s), v=s/(1+s). The two-state spatial Markov law has flip probability u and stay probability v. Given the ordered bond 10, the left outer bit is one with probability v, the right outer bit is one with probability u, independently. The expected active swap rate conditional on 10 is uv+(v^2+lambda u^2)/(1+lambda)=s/(1+s^2); the same holds for 01 by reversal. The total active-bond probability is u. Hence the mean activity and compressibility are

$$
\kappa=\frac{s}{(1+s)(1+s^2)},\qquad
\chi=\frac{s}{4},\qquad \kappa=2D\chi.
$$

The static compressibility follows by summing the infinite chain covariance (1/4)((s-1)/(s+1))^|i|. The dynamic variance below is identified independently using stationarity of the limiting process.

## 2. Bracket concentration in the canonical ensemble

We reuse the hypotheses and one-dimensional message contraction in WP26, with Cancrini–Martinelli–Roberto, Ann. IHP 38 (2002), 385–436, Proposition 3.3 (preprint p13, https://perso.pages.math.cnrs.fr/users/cyril.roberto/Articles/Cancrini-Martinelli-Roberto-IHP-02.pdf). It dominates canonical expectations of nonnegative local functions by matched grand-canonical ones on an interval when their support leaves a fixed positive fraction unobserved. Its one-interval case suffices; Proposition 3.3 was visually rechecked on printed page 13. The ring is compared to the cut interval with exterior bits 0,1 using bounded density ratio as in WP26. At half count the matched site factor is 1/lambda by reflection and complement symmetry.

Divide any weighted sum of translates of a bounded fixed-support local function into four consecutive arcs, for N sufficiently large, with each enlarged support leaving at least half the sites unobserved; choose a cut outside that support. Under the matched grand-canonical interval, covariance of translates decays geometrically at disjoint separations by the odds-message bound, and the expectations differ from the stationary infinite ones by geometrically decaying endpoint errors. Thus for any weights |v_i|<=C, the grand-canonical second moment of a sum of centered-at-infinite-mean translates in an arc is O(N): variance O(N), mean O(1). The interval domination and ring comparison transfer this second moment to the canonical ring. The square of the sum of four arc sums is at most four times the sum of their squares. Constants are independent of N, for the fixed interaction and fixed support. Applying this also to the one-site function proves the initial second moment bound for Y^N.

For bracket entries take the weights N^2 Delta a_j Delta a_k, uniformly bounded. The resulting canonical estimate is

$$
\mathbb E_{\pi_N}\left|\Gamma^N_{jk}-\kappa N\sum_i\Delta a_{j,i}\Delta a_{k,i}\right|^2\le C/N.
$$

The deterministic sum tends to the integral of a_j' a_k', with error O(1/N) by smoothness. In particular Gamma^N converges in L1 at equilibrium to diagonal Sigma, Sigma_jj=kappa (2 pi k_j)^2. By stationarity this holds after integrating over any fixed bounded time interval as well. No assumption of independence of microscopic bonds is used.

## 3. Removing the nonlinear drift in finite-time tests

Let W be any mean-zero observable and ||W||_-1^2=<W,(-G)^(-1)W>. For deterministic scalar weights h bounded by H on [0,T], stationarity and reversibility give

$$
\mathbb E\left|\int_0^T h(t)W(x(N^2t))\,dt\right|^2
\le 2H^2 T N^{-2}\|W\|_{-1}^2.
$$

Indeed the covariance is <W,exp(N^2 |t-u|G)W>, nonnegative by self-adjoint spectral calculus, and its time integral is at most N^(-2)||W||_-1^2. Variation of constants for each linear drift gives

$$
Y^N_j(t)=e^{-A_{N,j}t}Y^N_j(0)+
\int_0^t e^{-A_{N,j}(t-u)}dM^N_j(u)+E^N_j(t),
$$

where at each fixed t<=T the L2 norm of E^N_j(t) is O(N^(-1/4)): the drift coefficient 2|c|N^(3/2)omega_j is O(N^(-1/2)), and WP26 supplies the remaining inverse-energy estimate. The bound is uniform in the choice of fixed endpoint in a bounded interval, not a supremum-in-time process bound. It suffices for any fixed finite list of observation times.

## 4. Direct martingale characteristic-function argument

For bounded deterministic piecewise continuous vector weights h_N(t) converging almost everywhere to h(t), let I_N(t)=integral_0^t h_N dot dM^N and gamma_N=h_N^T Gamma^N h_N. Section 2 gives integral E|gamma_N-h^T Sigma h| ->0 by dominated convergence. Write gamma=h^T Sigma h. For any time-zero measurable complex U_N with |U_N|<=1, apply the jump formula to exp(i I_N). Its linear martingale term has expectation zero after multiplication by U_N. The quadratic compensator is -exp(i I_N(t-)) gamma_N/2, and the Taylor remainder has absolute integrated expectation at most C sup|Delta I_N| times integral E gamma_N = O(N^(-3/2)). Thus f_N(t)=E[U_N exp(i I_N(t))] obeys the deterministic integral equation with drift -gamma(t) f_N(t)/2 and an integrable forcing whose L1 norm tends to zero (replace gamma_N by gamma using |exp(i I)|=1). Variation of constants yields

$$
\mathbb E[U_N e^{iI_N(T)}]
-\mathbb E[U_N]\exp\left(-\tfrac12\int_0^T h^T\Sigma h\,dt\right)\longrightarrow0.
$$

This proves the needed joint Gaussian limit of deterministic martingale integrals and their asymptotic independence of initial coordinates, without invoking path tightness or a functional central limit theorem. It is the standard compensated-jump characteristic-function method, not a novel CLT.

The initial coordinates have uniformly bounded second moments, hence tight laws. For a subsequential limiting law mu of Y^N(0), apply the formula with U_N=exp(i u dot exp(-A_N t)Y^N(0)), and the weights from the preceding variation of constants at any fixed t>0. Stationarity forces its characteristic function to satisfy

$$
\widehat\mu(u)=\widehat\mu(e^{-At}u)\exp[-u^T C_t u/2],
\quad A_{jj}=D(2\pi k_j)^2,\quad
C_t=\int_0^t e^{-Av}\Sigma e^{-Av}\,dv .
$$

All entries of A are positive. Iterating the identity, using continuity at zero, identifies the unique initial law as centered Gaussian with covariance diag(Sigma_jj/(2A_jj))=chi I. All subsequences therefore have the same limit. For multiple fixed times and arbitrary real test coefficients, use their linear combination of the exponential-kernel integrands as h_N (zero beyond the respective endpoint), and the corresponding initial exponential as U_N. The drift errors vanish by Section 3. Characteristic functions then identify all joint finite-dimensional distributions as those of the stationary Ornstein-Uhlenbeck process

$$
dY=-AY\,dt+\Sigma^{1/2}dB_t,\qquad Y(0)\sim\mathcal N(0,\chi I)
$$

with Brownian motion independent of Y(0). This establishes the genuine fluctuating equilibrium finite-density limit for this fixed set of modes. It does not establish convergence of the entire spatial field or the trajectory topology. The finite-dimensional distributions, not just their covariances, are controlled.

## 5. Conditioned observation words

Fix finitely many deterministic observation times and positive bounded continuous likelihood functions L_j on the retained mode vector, with positive lower bounds (more generally nonnegative bounded continuous weights with positive limiting evidence). For every bounded continuous test f of finitely many retained-mode time slices, the microscopic conditioned expectation is the normalized ratio of E[f product L_j] to E[product L_j]. The finite-dimensional convergence proves both numerator and denominator converge to the corresponding OU expectations; the positive denominator gives convergence of the ratio. This includes finite-history predictions, smoothing and conditioning initial equilibrium by a fixed retained-coordinate likelihood. No independence of the observed coordinates in the posterior is assumed. The limiting finite-dimensional process is Markov; apply the OU Gaussian transition then multiply by each likelihood and normalize. Arbitrary bounded continuous likelihoods can make the posterior non-Gaussian. Linear Gaussian observation models are a special case with the usual Kalman updates, not a requirement.

This is compositional sufficiency for a fixed finite set of smooth density modes, fixed observation word and bounded continuous tests in the equilibrium fluctuation regime. It is weak convergence, not TV: finite microscopic laws have finite support while the Gaussian law is continuous. It does not permit growing observation counts, shrinking rare-event evidence, arbitrary initial microscopic priors, microscopic observations, or adaptive/discontinuous observation rules without separate estimates.

## 6. Phase information for all finite cylinder contracts

Let nu be the stationary finite-alphabet observed field of WP25 (any of its specified subsequential limits suffices). For each finite pattern cylinder C put A_C=E[1_C|I], where I is the invariant sigma-field under lattice translations, completed modulo null sets. There are countably many cylinders. The multiparameter ergodic theorem identifies A_C almost surely as the spatial average of the pattern indicator over increasing square windows. Removing finitely many observed sites can alter only finitely many translated indicators; each A_C is therefore exterior-tail measurable, including after completion. The collection determines the conditional component law by its finite marginals. It generates I modulo null sets: every bounded I-measurable indicator is approximable in L1 by finite-cylinder functions, whose conditional expectations on I are functions of the A_C; taking L1 limits proves measurability. This also gives the component-law description without assuming there are only two pure phases.

Under the independent erasure channel, if F is a finite set disjoint from the target pattern support, C_F (all erased in F) is independent of (Y_target,I). Indeed all A_C may be calculated using observations outside F, and the independent erasure flags in F are independent of hidden spins and the remaining channel variables. For any I-measurable statistic B, the cylinder prediction is

$$
\mathbb E[1_C\mid B,C_F]=\mathbb E[A_C\mid B].
$$

Here the notation means conditional expectation on the event C_F. It equals A_C for every finite target cylinder and admissible erasure set iff B retains all A_C, equivalently generates I modulo null sets. Necessity already follows for an empty F; for nonempty disjoint F use independence to reach the same conclusion. Thus WP26's minimal sigma(A) for one-site averages becomes the invariant component law for the entire finite-pattern erasure contract. One scalar phase label is not proved sufficient.

For arbitrary finite observed pattern H disjoint from the target, conditional on I and on H, the exact prediction on the event H is A_{C intersect H}/A_H (the denominator is positive almost surely on H). This is ordinary conditional probability inside the invariant component; it follows from the tower property. Taking expanding finite exterior windows, the corresponding conditional expectations given I and the window converge almost surely and in L1 to the full exterior conditional by the martingale convergence theorem, because I is itself exterior-tail measurable. This is an exact reconstruction in the probabilistic, almost-sure sense. It does not assert uniform continuity, a finite-dimensional component-law parametrization, computational tractability, or a local finite-window approximation uniformly over all boundary configurations.

A strict example showing why the single mean A need not suffice in general: mix iid fair hidden spins with a checkerboard field having a uniformly random global shift. Observe through WP25's erasure-plus-noise channel. Both stationary components have the same one-site plus mean (1-r)/2. In the iid component, the neighboring-pair plus-plus probability is (1-r)^2/4; in the checkerboard component it is 2(1-r)^2/9. The spatial pair average identifies distinct values almost surely (conditional on the shift, the independent channel noise and bounded-range pattern overlaps give the spatial law of large numbers). Therefore the one-site mean is insufficient for the all-pattern contract even though the one-site prediction agrees. This is a general stationary counterexample, not a claim about the number of components of the bilayer.

## 7. Reference replay

The microscopic bracket identity is checked exactly against full small-sector generators on rings of 5, 6 and 8 sites (arbitrary rational coefficient tests, attractive and repulsive factors). The 5-site check is of the finite generator identity, not a half-filled limit. Exact four-bit Markov enumeration verifies activity and the Einstein identity at five interaction factors. At lambda=4 the limiting kappa=2/15; exact canonical transfer on N=16,32,64 gives mean activity approximately 0.144411173, 0.138708830, 0.135979300 respectively, without enumerating the sectors. These values are rounded exact rational diagnostics, not empirical evidence of a convergence rate. The scalar OU Gaussian-update reference with chi=1/2, decay 3/4, observations 2 and -1 and noise variances 1/3 and 1/5 yields final mean -121/425 and variance 53/425, exactly matching independent batch Gaussian conditioning. At erasure 1/2 the two stationary pattern examples have one-site plus mean 1/4 but pair probabilities 1/16 and 1/18. Six regression groups cover the algebraic controls. Neither the Gaussian filter check nor the component-pattern control independently replays the infinite-volume convergence theorem.

## 8. Evidence boundary

The classical ingredients are the canonical ensemble domination and replacement estimate used in WP26, compensated-jump martingale characteristic functions, weak convergence under bounded continuous testing, conditional expectation and ergodic averages. The new bounded synthesis is an explicit normalized microscopic activity and covariance, fixed-mode joint fluctuation convergence, its repeated-observation consequence, and an invariant-information characterization of the all-pattern erasure contract. No theorem of novelty, independent certification, general phase-augmented locality, or G3 promotion.

Next: quantitative convergence for classes of likelihoods and extended observation horizons, plus actual within-component uniform conditional locality (or explicit obstruction) in the finite-range bilayer.
