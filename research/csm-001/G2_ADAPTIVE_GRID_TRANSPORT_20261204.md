# CSM-G2-WP43 — adaptive transport without a potential-menu penalty

Internal analytical candidate, conditional on WP26–35 stationary canonical fluctuation inputs. WP38 #3987 integrated at 3bdfc2e5cdde464d4678a886898cf7b5147d6901; WP41 #4024 integrated at 20dc9e74b29cdca49e998f887dc137c2fa1e636b. WP42 sensor geometry #4033 is a concurrent distinct assignment. Base 788d17b0677fca94d4920b116e4229dc735d9a43. No independent certification, originality, G3 promotion, or low-temperature bilayer dynamics claim.

## 1. Contract and the dependence problem

Consider the stationary half-filled canonical interacting ring with fixed lambda>0, even N, all normalized real sine/cosine density modes of frequencies 1<=k<=K<N/4, and continuum-rate stationary OU comparator of WP28. In this package K and the physical diffusive horizon T>0 are fixed. The reveal probability t in (0,1] is fixed. A policy has a finite menu of possible scalar sensor slots, with deterministic times in [0,T], permitted mode and a finite threshold partition. Each selected slot uses fresh microscopic sensor noise (even at equal times). The policy chooses unused slots in nondecreasing time based on earlier quantized labels and independent common finite-valued randomness, may stop, and may select a future unused quantized target slot. Include that target label in the joint comparison and its identity in the history. Each realized branch queries at most L slots including the target and crosses at most B total quantizer cuts (count multiplicities). The underlying dynamics are autonomous. The menu size and the number of leaves are unrestricted finite numbers and may grow with N. No minimum history probability.

WP38 charges selected slots for replacement by Gaussian sensors, but the physical transport comparison still charged every possible measurement coordinate. We remove the latter menu-size dependence by comparing a single grid of latent physical modes instead of the full sensor menu. The grid is a proof device; the actual policy and its times, slot identities, and quantizers are unchanged.

Write P for the microscopic experiment and Q for the OU experiment with independent Gaussian sensor noise. We use signed L1 discrepancy (twice TV) for complete transcripts. Write a=2t/3, v=t-t^2/9, r=a/sqrt(v). A Gaussian sensor at latent coordinate y has raw law N(ay,v), followed by the specified quantizer. WP38's actual-query coupling with WP36's uniform scalar Berry–Esseen bound yields

$$
\|P-P_G\|_1\le \min(2,C_t B/\sqrt N),
$$

where P_G uses the same microscopic dynamics and Gaussian sensors. We deliberately do not insert the improved averaged sensor bounds of WP39–41 into this path-sensitive step: those need additional selection-dependence arguments.

## 2. Entropy pays for the realized branch

Let two Gaussian-sensor experiments share the same auxiliary latent law U, with deterministic conditional raw means a y_s(U) and a y'_s(U) at each slot and common variance v. Conditional on U and on a shared independent seed, unused sensor noises remain independent of the past; at a common prefix the policy chooses the same slot in either law. Pad a stopped transcript to length L by a common dummy outcome. The KL chain rule, contraction under quantization, and the exact same-variance normal KL formula give

$$
D(P_0^{U,T}\Vert P_1^{U,T})
\le \frac{r^2}{2}\,
\mathbb E_{P_0}\sum_{s\ {\rm queried}} |y_s(U)-y'_s(U)|^2.
$$

Here the superscript denotes the augmented law of U, seed and transcript, and the expectation is in the *first* experiment. Each deterministic action and dummy contributes zero. The derivation is valid for unequal visit probabilities and random stopping; no independence between the chosen slot and the latent trajectory is asserted. The scalar Gaussian densities are everywhere positive, so any nonempty bin of positive Gaussian mass has positive mass under both means; singleton bins have zero Gaussian mass in both. The finite chain rule applies on their common support. Marginalize U and seed and apply Pinsker:

$$
\|P_0^T-P_1^T\|_1
\le r\sqrt{\mathbb E_{P_0}\sum_{s\ {\rm queried}}
|y_s(U)-y'_s(U)|^2}.
$$

This resolves the selection dependence at the sensor interface: the cost is the expected sum of squared errors *along the chosen branch*, not a sum over unused slots. It also handles variable target alphabets by including the target slot identity before its label. The result is an average discrepancy, not a uniform conditional bound on an individual rare prefix.

## 3. Round physical endpoints, not the observer's actions

Let n>=1, Delta=T/n<=1, and grid times u_l=l Delta, l=0,...,n. Replace the hidden value used by a sensor at s by its left-grid value at u(s)=Delta floor(s/Delta), including u(T)=T. Preserve the original time and slot identity in the transcript and keep fresh independent noise at every query. This rounding is made separately in P_G and Q, neither of which changes the distribution of the latent path. For a path Y define

$$
R(Y)=\max_{j,\ell<n}\sup_{u_\ell\le s\le u_{\ell+1}}
|Y_j(s)-Y_j(u_\ell)|.
$$

Then Section 2 bounds each rounding signed error by r sqrt(L E R(Y)^2). The maximum is over the *physical path* and its grid, not over possible policy slots. Even if an observer selects a particularly large increment, its squared contribution is at most R(Y)^2. This step does not assume the observation times are independent of the hidden errors.

For completeness, derive the needed path modulus from the existing stationary ring estimates. The WP27 arc second-moment estimate for a fixed-support centered local function and uniformly bounded Fourier weights gives E|Y_j|^2<=C_lambda and E|W_j|^2<=C_lambda N, where W_j is the derivative-subtracted source. The exact WP27 drift is -A_j Y_j - 2c N^(3/2) omega_j W_j, with A_j=O_lambda(k_j^2) and omega_j=O(k_j^2/N^2). Therefore the instantaneous drift b_j has E|b_j|^2<=C_lambda k_j^4. Cauchy–Schwarz on each grid cell and summation over cells/modes bounds the expected squared maximum drift integral by C_lambda T Delta sum_j k_j^4.

The diffusive martingale coordinate has bracket density bounded deterministically by C k_j^2 and jumps bounded by J_j<=C k_j N^(-3/2), by the exact WP27 Fourier-gradient bracket and active bond rate<=1. For its increment Z over one cell, E Z(u)^2<=C k_j^2 (u-u_l). The compensated jump formula for Z^4 gives second through fourth order terms 6 Z^2 z^2+4 Z z^3+z^4; use 4|Z z^3|<=2 Z^2 z^2+2 z^4 and the bracket and jump bounds. Integration yields E|Z(end)|^4<=C(k_j^4 Delta^2+J_j^2 k_j^2 Delta). Doob's L4 maximal inequality gives the same bound up to a constant for the cell supremum. Summing fourth moments over all cells/modes and taking the square root bounds the expected squared maximum martingale increment. OU coordinates obey the same drift bound and Brownian fourth-moment estimate without the jump term. Hence, for fixed lambda,K,T,

$$
\mathbb E R(Y)^2\le C_{\lambda,K,T}\left[\Delta+
\sqrt{\Delta+N^{-3}}\right]
$$

for the microscopic path; omit N^(-3) for the OU path. Stationarity is used for the drift L2 and source bounds, not to identify paths under adaptive conditioning. This is a path-modulus estimate proved from the finite ring generator, not an assumed path-space invariance principle. The two rounding errors together are at most C_(lambda,K,T,t) sqrt(L) (Delta^(1/4)+N^(-3/4)) for Delta<=1.

### Exponential refinement of the modulus

The bounded bracket and jump envelope give a sharper estimate without assuming Gaussian microscopic increments. On one grid cell let M be the martingale increment starting at zero, V=C K^2 Delta the deterministic integrated bracket upper bound, and J=C K N^(-3/2) its jump bound. For 0<theta<=1/J, the inequality exp(x)-1-x<=x^2 for |x|<=1 implies that the exponential of theta M minus theta^2 times its predictable bracket is a nonnegative supermartingale (apply the jump compensator; localization and Fatou suffice). Stopping on the first crossing and using the bracket bound gives P(sup M>=z)<=exp(-theta z+theta^2 V). The same holds for -M. For x>0 choose theta=min(sqrt(x/V),1/J); then z=2 sqrt(Vx)+2Jx gives

$$
\Pr\left(\sup |M|>2\sqrt{Vx}+2Jx\right)\le 2e^{-x}.
$$

If J=0 the Brownian exponential martingale yields the same estimate with the J term omitted. Take the union bound over 2K n cell/mode pairs, with x=log(4Kn)+y, y>=0. The resulting tail bound is e^(-y). Integrating it, or bounding the maximum by the increasing quantile 2 sqrt(V(log(4Kn)+E))+2J(log(4Kn)+E) for a standard exponential E, gives its squared mean bounded by C[V(1+log(4Kn))+J^2(1+log(4Kn))^2]. The preceding drift estimate remains O_(lambda,K,T)(Delta). Put l_n=1+log(4Kn). The sharper rounding bound for both experiments together is therefore

$$
C_{\lambda,K,T,t}\sqrt L
\left[\sqrt{\Delta l_n}+N^{-3/2}l_n\right].
$$

The bound includes all times within each grid interval, not just the predeclared slots. It is valid at the finite microscopic jump rate; the small jump term has not been dropped.

## 4. Smooth the grid once, not each possible sensor

The rounded experiment has a hidden vector of dimension d=2K(n+1), comprising the physical modes at grid times. Its sensor means are functions of this vector, with potentially many distinct fresh slots using the same coordinate. For any transcript test |h|<=1 let F(y) be its conditional expectation under the rounded Gaussian policy given grid vector y, with seed averaged. This is a bounded measurable function; no derivative bound or decision-tree size bound is assumed.

Add a common independent Gaussian vector sigma Z to the grid before computing all sensor means, where Z has independent standard normal coordinates and sigma>0. The smoothing noise is shared by slots using a common grid coordinate; the original fresh sensor noises remain independent conditional on the perturbed grid. Compare the rounded experiment to this perturbed one using Section 2, augmenting both by the same independent Z. Orient the relative entropy from the unperturbed experiment. Its query choices are independent of Z conditional on the original grid (indeed its entire transcript and grid are independent of Z). Consequently

$$
\mathbb E_{\rm unperturbed}
\sum_{s\ {\rm queried}}\sigma^2 Z_{i(s)}^2
=\sigma^2\mathbb E_{\rm unperturbed} L_{\rm actual}
\le\sigma^2 L.
$$

This equality is valid even when the selected grid indices are correlated with the hidden grid, and even with repeated use of one index. The signed discrepancy is at most r sigma sqrt(E L_actual) for each experiment. No maximum over Z, grid coordinates, or menu is needed. This equality would generally fail if the entropy were oriented from the perturbed experiment.

The conditional test in the perturbed experiment is F_sigma(y)=E F(y+sigma Z). For every multi-index alpha of total degree p<=3, differentiation of the Gaussian density expresses its derivative as sigma^(-p) times the inner product of F(y+sigma Z) with the product probabilists' Hermite polynomial He_alpha(Z). Their squared norms are alpha! and distinct multi-indices are orthogonal (Gaussian product moments). Bessel's inequality and the multiplicities p!/alpha! of ordered derivatives give

$$
\sum_{|\alpha|=p}\frac{|\partial^\alpha F_\sigma(y)|^2}{\alpha!}
\le\sigma^{-2p},
\qquad
\|\nabla^p F_\sigma(y)\|_F\le\sqrt{p!}\,\sigma^{-p}.
$$

Here F denotes the Frobenius norm over the full ordered tensor, including the gradient Euclidean norm. Differentiation is justified by integrability of Gaussian density derivatives; no regularity of F itself is needed. Averaging F_sigma against any further Gaussian convolution preserves these derivative tensor bounds.

## 5. Compare the grid dynamics using Hilbert tensor contraction

We give the needed dimension-sensitive extension of the WP35 comparison, so no unpublished WP38 supplement is required. Use its remote-past deterministic exponential kernels h_alpha for the d physical grid endpoints and the finite-rate OU with infinite-volume stationary variance chi. The WP33 inverse-energy bound gives L2 drift remainder at most C_lambda k_alpha/sqrt(N) uniformly in deterministic endpoints. Thus the Euclidean norm of the vector of remainders has mean at most C_lambda K sqrt(d/N). The stationary initial vector from time -R disappears as R tends to infinity at fixed N and d.

For an ordered pair of endpoints alpha,beta let B_alpha,beta be the L2 normalized bracket discrepancy from the finite-rate comparator, where the normalization is 2 sqrt(A_alpha A_beta). The WP27 arc second-moment bound applied to the gradient-product weights divided by the two frequencies gives max B<=C_lambda/sqrt(N) uniformly in k<=K, including the bias from the limiting mean activity. Put x_alpha(u)=A_alpha h_alpha(u)^2. Its time integral is at most 1/2. The physical bracket error matrix L(u) has mean Frobenius norm bounded by

$$
\mathbb E\|L(u)\|_F\le
2\sqrt{\sum_{\alpha,\beta}B_{\alpha\beta}^2 x_\alpha x_\beta}
\le 2\max B\sum_\alpha x_\alpha .
$$

Its integrated bound is C_lambda d/sqrt(N). For each martingale-integral vector jump z, the Euclidean norm is at most C K sqrt(d) N^(-3/2), while the time-integrated expected squared jump norm summed over transition rates equals the integrated trace bracket, bounded by C_lambda d. Thus the integrated absolute cubic tensor contraction against a test with third derivative Frobenius norm H_3 costs at most C_lambda H_3 K d^(3/2) N^(-3/2). These estimates use unconditional stationary errors and no selected-slot independence.

In the compensated jump proof of WP35, convolve the terminal test backward with the remaining Gaussian covariance. Its derivative norms stay bounded under averaging. The backward heat equation cancels the Gaussian second-order term; the drift remainder is bounded by the gradient norm, the bracket difference by the Frobenius inner product with the Hessian, and the jump Taylor remainder by the cubic bound just obtained. Let the remote-past horizon tend to infinity at fixed grid. WP28's continuum-rate covariance difference has each entry at most C_lambda K^2/N^2, and Gaussian covariance interpolation with the Frobenius Hessian bound adds at most C_lambda H_2 d K^2/N^2. Singular covariance is handled by adding small independent Gaussian noise and taking its limit as in WP35.

Apply these estimates with the derivative bounds of Section 4. The two smoothed rounded experiments differ on every signed test by at most

$$
C_\lambda\left[
\frac{K\sqrt d}{\sigma\sqrt N}
+\frac{d}{\sigma^2\sqrt N}
+\frac{K d^{3/2}}{\sigma^3N^{3/2}}
+\frac{dK^2}{\sigma^2N^2}
\right].
$$

This comparison is of latent physical grid laws tested by the *entire* policy. It never needs to compare a physical generator conditional on a rare history. The auxiliary grid dimension d is determined by bandwidth, horizon and chosen resolution, not by the menu size or branch count.

## 6. Menu-independent adaptive prediction theorem

For the contract in Section 1 let d=2K(n+1), Delta=T/n<=1 and l_n=1+log(4Kn). Adding the actual sensor replacement, both rounding errors, both independent-grid smoothing errors, and the smoothed grid transport error bounds the signed L1 discrepancy of the complete history and selected future quantized label by min(2,E), where

$$
\begin{aligned}
E={}& C_t B/\sqrt N\
&+C_{\lambda,K,T,t}\sqrt L
\left(\sqrt{\Delta l_n}+N^{-3/2}l_n+\sigma\right)\
&+C_\lambda\left(
\frac{K\sqrt d}{\sigma\sqrt N}
+\frac{d}{\sigma^2\sqrt N}
+\frac{K d^{3/2}}{\sigma^3 N^{3/2}}
+\frac{dK^2}{\sigma^2N^2}\right).
\end{aligned}
$$

The constants are not numerically calibrated. The entropy bounds hold separately for each common-latent comparison, rather than presupposing a coupling of the entire microscopic and OU paths. Every term is uniform over policies meeting the stated horizon, bandwidth, scalar fresh-sensor and realized depth/cut caps. The original quantized words, actions and timestamps are preserved. There is no potential-menu size or number-of-leaves factor.

By the WP36 triangle inequality for finite signed laws, inserting the joint law with actual history marginal and reference future conditional, we obtain

$$
\mathbb E_{H\sim P}\mathrm{TV}(P(Z\mid H),Q(Z\mid H))
\le \min(1,E).
$$

Here Z is the selected future label, not the independent smoothing vector from Section 4. At reference-null histories choose any reference conditional probability law on the history's target alphabet. The estimate includes those histories. If the policy stops with no target, use a common dummy future label. This is full conditional quantized-law accuracy averaged over actual histories, not a uniform conditional guarantee.

For fixed lambda,K,T,t and bounded cuts per query let L=O(N^ell), B=O(L), for 0<=ell<1/4. Choose n=ceil(N^a) (increase to ceil(T) if needed), sigma=N^(-b), a=(1+ell)/5, b=(1+ell)/10. Then d=O(N^a) and l_n=O(log N). The rounding and smoothing powers are at most O(N^(-c) sqrt(log N)), with c=(1-4ell)/10>0. The bracket term is O(N^(-c)); drift, cubic, continuum correction and sensor terms decay strictly faster. In particular the error tends to zero uniformly over all such policies, even when the menu is exponential in the depth. For fixed depth the bound is O(N^(-1/10) sqrt(log N)). The grid and sigma are analytic approximation parameters, not additional physical observations or a computational runtime claim. The sufficient exponent is not asserted optimal.

For a concrete growing menu, use one mode, binary quantizers, depth m=floor(N^ell) with ell in (0,1/4). At stage j=0,...,m-1 choose a distinct time in the jth subinterval [jT/m,(j+1)T/m) according to the binary prefix of length j; one may use the left endpoint plus (T/m) times the prefix's integer value divided by 2^j. Predict a fresh reading at T. The complete menu has 2^m distinct slots including the final target; only m+1 are queried. The theorem applies despite this exponential menu. This is a nonempty family of allowable experiment designs, not a lower bound on the information content of their readings.

The fixed-bandwidth and fixed-horizon restriction matters. Arbitrary feedback into the dynamics, growing horizon/bandwidth without controlling their constants, shared-noise simultaneous mode slots, pathwise certification of individual rare histories, and uniform relative errors for a prescribed rare word remain outside the result. Policies are finite predeclared menus, with finite-valued independent randomization; no measurable-selection claim for unrestricted stopping times. The prior WP41 improved averaged sensor error is not transferred to selected paths. The low-temperature conservative bilayer is a separate frontier.

## 7. Reference replay

The accompanying reference tests check the finite entropy chain identity with branch-specific slot laws and stopping, actual-law versus perturbed-law orientation, repeated-coordinate independent smoothing cost, the exponential crossing-tail algebra, and exact rational scaling exponents. These checks validate the finite identities and the budget arithmetic, not an independent replay of the interacting fluctuation hypotheses or the infinite-volume limit. No trajectories or large sectors are simulated. The mathematical result is conditional on the earlier canonical and inverse-energy estimates.
