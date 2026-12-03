# CSM-G2-WP37 — mode-resolved finite interacting calibration and adaptive menus

Status: internal analytical candidate, conditional on admitted finite gap and fluctuation inputs; no independent certification, priority claim or G3 promotion. WP36 #3946 protected merge f8e853c04baa048d23af199508d6e61d6cb77d7f; public #3947 merged f25b6abd8ec4d06971160ef8a5185e50f922a95c. WP37 protected base 59e471e506a2a7fb91508bd64ea9ef65ac0a9774. The conservative bilayer phase problem remains separate.

## 1. Finite interaction, not an unknown asymptotic constant

Use the homogeneous even half-filled nearest-neighbor ring, rate-one physical bond heat bath, positive interaction factor lambda=s^2, s positive rational. As in WP25–36 let c=(1-lambda)/(2(1+lambda)), d=1+2/(1+s)^2, D=2/((1+s)(1+lambda)), and w_i=psi_i-1/2-d(x_i-1/2), with psi the local triple majority. Complement symmetry gives E w_i=0. Write b_i for the actual active swap rate, zero for equal bits; for unequal bits its odds are lambda^((x_(i+2)-x_(i-1))(x_i-x_(i+1))). Let mu=E b_i, and define the translation-invariant centered covariance rows C_w(r)=E[w_0 w_r], C_b(r)=Cov(b_0,b_r). Their real spectra S_w(q), S_b(q) are sums of C(r) cos(2 pi q r/N). The rows are even by stationarity; their spectra are nonnegative by covariance positivity.

Use distinct real normalized sine/cosine modes indexed j=(k,type), 1<=k<N/4, as in WP35. Define omega_j=1-cos(2 pi k_j/N), A_j=2N^2 omega_j D. The bracket of the density martingales at diffusive scale is Gamma_jl=N sum_i Delta a_(j,i) Delta a_(l,i) b_i. Set

$$
\chi_N=\frac{\mu}{2D}.
$$

This is the variance of our *finite-rate mean-matched OU reference*, with drift A_j and diffusion coefficient sqrt(2 chi_N A_j). It is not asserted equal to the actual microscopic stationary variance for interacting lambda. It differs from the infinite-volume chi=s/4 used by WP35. Mean-matching removes the bracket bias exactly, at the cost of using a different finite comparator. The proof below compares directly to that comparator and does not silently identify it with the continuum OU. Under the earlier equilibrium inputs mu converges to 2D chi; no new limiting proof is needed for the finite calculation.

## 2. A spectrum rather than a separate calculation for every pair

Write Delta a_(j,i)=sqrt(2 omega_j) f_(j,i), with f_j a normalized sine or cosine evaluated at the half-bond angle (including an irrelevant sign). Orthogonality gives average_i f_j f_l=delta_jl. Hence

$$
\frac{\Gamma_{jl}}{2\sqrt{A_j A_l}}
=\frac{1}{2ND}\sum_i f_{j,i}f_{l,i} b_i .
$$

Its expectation is chi_N delta_jl. To compute the variance, expand the product f_j f_l using the trigonometric product identities. A nonzero sinusoid of unit amplitude contributes half of the spectral weight; a constant contributes all of S_b(0). Different frequencies are orthogonal, also for the circulant covariance quadratic form, by discrete Fourier diagonalization. The condition k<N/4 makes all positive sum frequencies strictly less than N/2, preventing Nyquist aliasing. With k and h the frequencies of j,l,

$$
V_{jl}=
\begin{cases}
S_b(0)+S_b(2k)/2,&j=l,\\
S_b(2k)/2,&k=h,\ j\ne l,\\
(S_b(|k-h|)+S_b(k+h))/2,&k\ne h.
\end{cases}
$$

The variance of the normalized bracket is V_jl/(4D^2 N). In particular sine and cosine of one frequency have different cross-bracket and diagonal budgets, even though their physical drift and jump envelopes agree. The proof uses the covariance, not independence of distinct microscopic modes. Define B_jl=sqrt(V_jl/(4D^2 N)) or an upper enclosure. One activity covariance spectrum now supplies every mode pair.

For drift, the weighted source W_j=sum_i a_(j,i) w_i has equilibrium variance N S_w(k_j). The inherited positive physical gap g from WP30 gives ||W_j||_-1^2<=N S_w(k_j)/g. Inserting it in WP36's endpoint estimate yields the computable per-mode bound

$$
d_j=|c|\sqrt{\frac{2\omega_j S_w(k_j)}{D g}} .
$$

One may substitute a sharper certified inverse-energy upper bound E_j in place of N S_w(k_j)/g, giving d_j=|c|sqrt(2 omega_j E_j/(ND)). The present implementation uses the conservative global gap, not an asymptotic unknown constant. This can leave a nonvanishing drift upper bound as N increases even though WP33's asymptotic estimate proves decay. The discrepancy is a limitation of the certificate, not a lower bound on actual error.

The largest coordinate jump is bounded by J_j=sqrt(4 omega_j/N), using the amplitude sqrt(2) of normalized modes.

## 3. Coordinatewise derivative calculus

Let endpoint alpha correspond to physical mode j_alpha at any deterministic diffusive time. Repeat coordinates if target and observation use the same physical endpoint. In WP35–36's remote-past comparison, the exponential-kernel Cauchy-Schwarz bound makes the integrated expected absolute bracket error for alpha,beta at most B_(j_alpha,j_beta). The integrated expected diagonal bracket of each coordinate is at most chi_N, since its mean is matched exactly. Cauchy-Schwarz over time, transition rates and stationary paths gives integrated expected absolute jump-pair products at most chi_N for each pair. A third jump can be bounded pointwise by its J; choose the smallest of the three such envelopes. Consequently, if D_alpha, D_alphabeta, D_alphabetagamma bound the corresponding ordered derivatives of a bounded smooth endpoint test, the finite-rate transport error is at most

$$
\sum_\alpha D_\alpha d_{j_\alpha}
+\frac12\sum_{\alpha,\beta}D_{\alpha\beta} B_{j_\alpha j_\beta}
+\frac{\chi_N}{6}\sum_{\alpha,\beta,\gamma}
D_{\alpha\beta\gamma}\min(J_{j_\alpha},J_{j_\beta},J_{j_\gamma}).
$$

The initial term vanishes as the remote past tends to minus infinity at fixed finite N; the stationary microscopic variance is finite. WP35's backward Gaussian-convolution proof preserves each individual derivative bound, so this is the same proof with no replacement by a maximum over mode pairs. For uniform derivative bounds, this is never worse than WP36's maximum-based expression evaluated with the same mean-matched comparator and d_j,B_jl,J_j inputs (WP36's cubic factor used chi+b0, which is at least chi). In the numerical comparison below we use exactly the WP36 max expression, with chi_N and max B in that cubic factor.

For arbitrary bounded tests of a quantized observation word and a separate bounded smooth target f, use the Gaussian sensor of WP36 with a=2t/3, v=t-t^2/9. A derivative of total order p<=3 using r measurement-coordinate derivatives, with multiplicities n_i (sum n_i=r), and p-r target-coordinate derivatives has bound

$$
D_I=B_{p-r}(a/\sqrt v)^r\sqrt{\prod_i n_i!}.
$$

Here B_l bounds the ordered target derivatives of order l, B_0=1 for |f|<=1. This follows from independence of Gaussian noise coordinates and the Hermite squared-norm identity in WP36. Coordinates are separate in the test representation even when physical mode/time is duplicated. For evidence alone all coordinates are measurement coordinates and B_0=1. The refined coefficients often matter more than the pairwise bracket reduction. Combined with either valid WP36 sensor estimate eta, the signed numerator and evidence bounds are min(2,eta+T_f) and min(2,eta+T_1); their sum capped at two bounds actual-law mean conditional target error. There is no minimum evidence requirement. No continuous hidden-variable total variation result follows.

## 4. Exact pinned transfer at scale

The original WP30 integer transfer recomputed an entire count recurrence for each pinned assignment. Here put lambda=p/q with positive integers p,q. Use the polynomial matrix T(z) with entries T_ab=q z^b unless a=b=1, in which case p z^b, for a,b in {0,1}. A path of length ell contributes the (a,b) entry of T(z)^ell; its polynomial counts the destination sites, including b but not a. The trace of T(z)^N at coefficient z^(N/2) is the exact ring normalization. For prescribed spins, split the ring into successive arcs from one pin to the next; multiply their path polynomials and extract that same coefficient. Each destination site is counted exactly once, including the wraparound edge. All coefficients are integers. Precompute both starting-state path polynomials for lengths up to N by the two-state recurrence. A pinned cylinder supported on two translated four-site intervals has at most two arcs longer than one. Strip the degree-one-step monomials, then extract a single coefficient or a two-polynomial coefficient dot product. Overlapping supports and wraparound require no special probability approximation. This gives O(N^2) arithmetic at fixed cylinder support for both covariance rows (the path precomputation and the O(N) displacements with O(N) coefficient products per assignment). Integer bit complexity grows with N and lambda numerator/denominator; the claim is not constant-time exact arithmetic or memory-linear. No full microscopic sector enumeration.

The spectral upper enclosures are rational: bracket the angle pi using Machin's identity and alternating arctangent series, reduce cosine angles to [0,pi], evaluate its alternating Taylor polynomial with remainder, account for the angle uncertainty using the cosine Lipschitz constant one, and round outward to a rational grid. For a covariance coefficient of either sign, select the appropriate cosine endpoint in the upper spectral sum. Covariance positivity permits capping a negative upper at zero. Square roots use the existing WP36 rational upward/downward enclosures. The numerical reference therefore uses exact pinned probabilities and rigorous rational upper budgets; the cosine tests against floating values are only diagnostics of the implementation, not the source of rigor.

## 5. First interacting finite example

Use lambda=(101/100)^2 (weak but nonzero interaction), the first cosine and sine as two scalar readings at distinct deterministic occasions, each quantized at zero into two bins; predict cos(Y) for the second cosine mode at any deterministic target time. Reveal probability t=1/2. There are two cuts total, so the scalar-per-occasion Berry–Esseen estimate of WP36 applies (not the multi-coordinate-per-occasion route). All target ordered derivatives are bounded by one. The three-mode transport comparison uses the same inputs and finite-rate mean-matched comparator for all three columns. Old max means WP36's uniform maximum expression; pair-specific uses all B_jl and J_j with derivative bounds one; weighted uses the actual sensor derivative bounds for numerator and target. Display rounded upward:

| N | Max transport | Pair-specific transport | Weighted numerator transport | Weighted evidence transport | Mean conditional error upper |
|---:|---:|---:|---:|---:|---:|
| 24 | 0.702425 | 0.453921 | 0.239565 | 0.066180 | 2 (vacuous) |
| 48 | 0.478671 | 0.333419 | 0.190729 | 0.055747 | 1.621057 |
| 96 | 0.375614 | 0.267613 | 0.162723 | 0.049128 | 1.183826 |
| 192 | 0.319515 | 0.227328 | 0.144819 | 0.044673 | 0.876782 |
| 384 | 0.285228 | 0.200951 | 0.132773 | 0.041585 | 0.660345 |

At N=192, the mean-matched variance is 0.2538285679 and the diagonal bracket bound for the first cosine is about 0.02261489; its sine cross bound is about 0.01301076. The second cosine cross with either first-mode coordinate is about 0.01839995. The drift terms are approximately 0.03491247 for either first-mode coordinate and 0.06981318 for the second. At N=384 the sector contains a 115-digit number of configurations. The computation did not enumerate them. At N=384, the weighted numerator transport contributions are approximately 0.10412754 drift, 0.02815406 bracket, 0.00049059 jumps, and the scalar sensor bound alone is about 0.24299386. The result is a nonvacuous but very coarse finite expected-error certificate. It is not a measured prediction error or a small-error guarantee; the two sensor errors dominate the complete bound, and the global gap makes the nonlinear drift term plateau. No actual trajectories were simulated at these sizes. Stronger interactions can make the inherited gap much worse. These limitations identify the next bottlenecks.

Eight scoped regression groups check pinned arc coefficient extraction against WP30 including overlapping pins, exact local covariances against full six/eight-site sectors at four interaction factors, rational trigonometric enclosures, the spectral pair formula against direct covariance products, inverse-energy drift upper bound against six-site Poisson inversion, weighted-budget improvement, finite adaptive pushforward, and invalid inputs. Floating direct-spectrum comparisons are diagnostic. This is local execution, not independent mathematical certification.

## 6. Adaptive selection from a bounded measurement menu

Fix a finite menu of deterministic measurement occasions, each with its preassigned quantizer and normalized mode list. Conditional on the hidden path generate independent readouts for different menu occasions, including independent repeated measurements at equal times when specified. Observations do not influence the physical dynamics. A shared policy reads a previously unused menu slot, chooses subsequent slots in nondecreasing time based on its previous readings, and stops according to a fixed rule. It can use independent shared finite-valued randomness. Pre-generating the menu does not change the law of the actually selected readings: unused sensor noise is independent of the past conditional on the hidden path, and the choice uses only the past. The transcript is a deterministic function of the full menu and the seed.

For a fixed bounded smooth hidden target at deterministic endpoints, any bounded function of the transcript, composed with that policy, is a bounded function of the full quantized word for each seed. Apply WP36's signed-test comparison and average over the common independent seed. Equivalently, pushforward cannot enlarge a signed measure's total variation norm. The mean conditional prediction theorem therefore holds with the full-menu calibration, even if the realized sequence of measurements differs between histories. Future quantized targets preassigned in the menu can also be included in the joint word comparison. The finite signed-law test illustrates the contraction for a policy selecting one of two slots after its first read.

This is a finite-menu adaptive observation theorem, not a bound depending only on the realized number of queries. A huge menu or a dense set of candidate times may make the full-menu bound vacuous. No feedback control of dynamics, arbitrary stopping times, or adaptive hidden targets are claimed. An adaptive policy whose candidate set grows exponentially must still pay for that set under this argument. Next: sharpen the local inverse energy without a global gap, tighten scalar sensor constants/threshold costs, and obtain a genuinely policy-sensitive bound charging actual decisions rather than all possible menu slots. The separate low-temperature conservative bilayer phase dynamics remains open.
