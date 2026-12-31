# CSM-G2-WP49 — complete finite grid-free adaptive prediction

Internal analytical candidate; no independent certification, novelty adjudication or G3 promotion. Base 10b21252da4ab041d799889d58251d8de4c6c8c5 contains admitted WP48 #4084 and public #4085. This closes the finite adaptive calibration objective for a nontrivial fixed physical contract, without pretending that its constants are small at all system sizes.

## 1. The actual likelihood smooths all potential coordinates without paying for them

Retain WP48's stationary autonomous half-filled ring, fixed interaction factor lambda=s^2 (positive rational s for the finite arithmetic), fixed real Fourier bandwidth K<N/4, diffusive horizon H, fresh scalar Gaussian sensor gain a=2t/3 and variance v=t-t^2/9, finite deterministic-time menu and common causal policy, with L actual queries and B actual cuts including the selected future target. Menu size is unrestricted finite. For half-reveal sensor refinement require N>=32K. The continuum comparator has drift A^infty_k=D(2pi k)^2 and stationary variance chi=s/4. We first compare the Gaussian-replaced microscopic sensor to a finite-rate mean-matched OU, then correct its covariance.

For a signed transcript test |h|<=1, let F(y)=E_y h where y represents every potential physical endpoint. At a fixed raw path the selected directions e_i are coordinate unit vectors or zero for padded dummies; WP48's Gaussian likelihood ratio is the product of exp(r epsilon_i e_i dot w-r^2(e_i dot w)^2/2), r=a/sqrt(v). Conditional on the past, epsilon_i is standard normal and e_i fixed. Write D_p for the ordered derivative tensor of the likelihood ratio and use the **entrywise absolute-sum** norm ||D_p||_1 (not its Frobenius norm). The Hermite recurrence of WP48, triangle inequality and ||Sym(T)||_1<=||T||_1 imply

$$
\mathbb E\|D_p^{(i)}\|_1\le
\sum_{j=0}^p {p\choose j} r^j m_j
\mathbb E\|D_{p-j}^{(i-1)}\|_1,
$$

where m_0=1, m_1=sqrt(2/3) upper-bounds E|epsilon|=sqrt(2/pi), m_2=sqrt(2), m_3=sqrt(6) upper-bound the absolute Hermite moments by Cauchy-Schwarz. D_0=1; higher initial derivatives vanish. Independence of each innovation from the past is sufficient, not independence of all chosen coordinates. Define H_p by the same recurrence with equality, or

$$
H_p=p![z^p]\left(\sum_{j=0}^3
\frac{r^jm_jz^j}{j!}\right)^L,\qquad p=1,2,3.
$$

By the change-of-measure and differentiation justification of WP48, ||D^p F(y)||_1<=H_p uniformly in y, menu dimension, seed and bounded test. Gaussian convolution preserves the bound. In particular H_p=O_t(L^p) and no endpoint grid or smoothing parameter is needed. This is a different tensor norm from WP48's Frobenius bound; it pairs with an entrywise maximum over physical defects.

## 2. Uniform physical-time drift remainder

Use WP37–39: D=2/((1+s)(1+lambda)), c=(1-lambda)/(2(1+lambda)), omega_k=1-cos(2pi k/N), A_k=2N^2 omega_k D, mean activity mu, finite comparator chi_N=mu/(2D). E_k encloses the inverse Dirichlet energy ||W_k||_-1^2 of the derivative-subtracted source in the unaccelerated generator G, for either quadrature by translation symmetry and discrete orthogonality. Put

$$
d_k=|c|\sqrt{\frac{2\omega_k E_k}{ND}}.
$$

The remote-past contribution to the filtered source at time zero has L2 norm at most d_k, by WP37's exponential-kernel reversible covariance bound. For the recent contribution, solve -N^2 G u=W_k on the mean-zero sector. Forward and time-reversed Dynkin martingales M,R on [0,H] satisfy at deterministic times

$$
2\int_0^t W_k(X_q)\,dq=M_t+R_H-R_{H-t}.
$$

Indeed their endpoint increments cancel on adding. Their terminal second moments are at most 2HE_k/N^2, by stationarity and the Dirichlet identity. Doob L2 maximal inequality and Minkowski give the L2 norm of the supremum of the additive integral at most (5/2)sqrt(2HE_k)/N. The identity extends to the supremum by continuity of the integral and rational times. For its exponentially filtered integral, integration by parts bounds the supremum by twice the unfiltered supremum (the integrated exponential derivative has mass at most one). Multiplying by the exact drift coefficient 2|c|N^(3/2)omega_k gives recent supremum L2 <=5 sqrt(2HA_k)d_k. Combining both quadratures of each k by the Euclidean bound on a maximum, and applying Minkowski between remote and recent parts, gives

$$
D_{\rm path}=\sqrt{2\sum_k d_k^2}
+5\sqrt{4H\sum_k A_kd_k^2}.
$$

This bounds the expected maximum over every physical endpoint, not a sum over selected times. The microscopic process is stationary and reversible; the approximation is not asserted for feedback-controlled dynamics.

## 3. Transport all potential endpoints by physical-mode envelopes

At endpoint alpha of mode j and time t_alpha in [0,H], the exponential martingale kernel is h_alpha(u)=exp[-A_j(t_alpha-u)] 1_(u<=t_alpha). For u<=0, |h_alpha(u)|<=exp(A_j u); for 0<=u<=H it is at most one. At a finite remote past -R the leftover initial mode vector disappears as R grows, since the finite ring state is bounded. There is no joint limit in menu size and R required.

Let B_jl be WP37's upper enclosure on the RMS normalized bracket discrepancy, normalized by 2sqrt(A_j A_l), using finite mean match chi_N. Let A_min and A_max be extrema over physical modes. For any pair of endpoints the instantaneous bracket difference is the physical discrepancy multiplied by the two kernels. The expected maximum over endpoints is bounded by the square root of the sum of squared physical mode-pair discrepancies (only 2K modes), times 2A_max exp(2A_min u) before zero, or 2A_max thereafter. Integration gives

$$
C_{\rm bracket}=
\left(\sum_{j,l}B_{jl}^2\right)^{1/2}
(A_{\max}/A_{\min}+2A_{\max}H).
$$

For a jump of the endpoint vector, its largest absolute coordinate is at most J=max_k sqrt(4 omega_k/N). Its squared maximum is bounded by the sum of squared jumps over the physical modes, with factors exp(2A_j u) before zero and one thereafter. Stationary expected bracket of mode j is 2chi_N A_j. Thus the integrated rate-weighted expected maximum cubed is at most

$$
C_{\rm jump}=J\chi_N(2K+4H\sum_k A_k).
$$

Apply WP35's compensated jump/backward Gaussian-convolution comparison, now testing the entire adaptive likelihood on the actual deterministic menu coordinates. The drift costs H_1 D_path by the entrywise derivative sum and physical maximum. The Gaussian second-order term cancels the comparator bracket; the remainder is bounded by H_2 C_bracket/2. Taylor's third derivative remainder costs H_3 C_jump/6. Each bound holds for the convolved test at every integration time and state. No selection-dependent physical expectation was replaced by a fixed-time selected expectation. This is a grid-free proof, not an assertion of a path-space coupling or total variation convergence of the discrete latent law.

## 4. Correct the finite-rate reference and compose the certificate

For finite versus continuum rates, with rho=(22/7)^2 K^2/(3N^2), the elementary sin(x)/x Taylor lower bound implies 1-rho<=A_k/A^infty_k<=1. For a time lag t>=0 the exponential difference is bounded by rho/(1-rho), by the mean-value theorem and x exp(-x)<=1. Thus the maximum absolute covariance entry difference for the two OU endpoint laws is at most

$$
C_{\rm cont}=|\chi_N-\chi|+\chi\rho/(1-\rho).
$$

Gaussian interpolation adds H_2 C_cont/2, including repeated endpoints by a vanishing independent Gaussian regularization. For the first replacement use WP48's half-reveal actual-path sensor signed bound eta_path, or its uniform Berry–Esseen fallback at other fixed reveal probabilities. Let E49 denote the sum

$$
E_{49}=\eta_{\rm path}+H_1D_{\rm path}
+\tfrac12 H_2 C_{\rm bracket}
+\tfrac16 H_3 C_{\rm jump}
+\tfrac12 H_2 C_{\rm cont}.
$$

The complete transcript signed L1 discrepancy is <=min(2,E49). WP36's conditional triangle argument gives actual-history mean conditional TV <=min(1,E49), with arbitrary reference conditional on reference-null histories, no evidence floor, and target identity included in history. All terms have explicit finite enclosures. The assumptions include fresh scalar readings, autonomous stationary dynamics, fixed bandwidth/horizon for the rate claim; shared simultaneous readouts or feedback require a distinct theorem.

Under WP33's inherited inverse-energy O(N) bound, WP27's canonical bracket concentration and limiting mean-activity error O(N^-1/2), and fixed physical scales, D_path,C_bracket,C_cont=O(N^-1/2), C_jump=O(N^-3/2). WP48 supplies eta_path=O(B/N) at half reveal (uniform scalar O(B/sqrt(N)) otherwise). Thus fixed depth gives O(N^-1/2), improving WP48's sufficient N^-1/6 sqrt(log N). More generally for L=O(N^ell), B=O(L), 0<=ell<1/4, the bound is O(N^(-(1-4ell)/2)); this is sufficient, not an optimality assertion. The explicit interval comparison used in finite arithmetic can be pessimistic at large N or strong interaction; the asymptotics use the earlier analytical canonical bounds, not that finite comparison's numerical behavior.

## 5. Exact finite replay

Use lambda=(101/100)^2, K=1, H=1/10, L=B=4, t=1/2. Both first quadratures may be chosen adaptively, including future target. Exact pinned transfer gives mean activity, activity covariance and spin covariance; WP39 yields certified inverse energies. Use the existing grouped window covariance to avoid enumerating full sectors, rational cosine/square-root enclosures, WP48 path phase bound, and the full finite-to-continuum correction above. The derivative bounds H_1,H_2,H_3 are about 1.584236069,3.213377471,7.353808398.

| Sites | Sensor signed upper | Complete mean conditional TV upper |
|---:|---:|---:|
| 96 | 0.217631 | 0.713564 |
| 192 | 0.082941 | 0.420357 |
| 384 | 0.036679 | 0.273209 |

At N384 the five unrounded approximate components are 0.0366780914944, 0.0266641064212, 0.2052098739335, 0.0035826653622, 0.0010735560308. The total is 0.2732082932421. These are upper certificates for all policies satisfying the contract, not measured errors. They are not comparable to WP47's predetermined shared pair full mean absolute error, which is a different experiment and metric. The bracket term now dominates (~75%). Seven regression groups passed, including a genuinely adaptive two-query likelihood derivative oracle, additive reversal algebra, grouped activity covariance versus independent pin enumeration, continuum-rate enclosure and nontrivial finite reference. Initial combined replay passed all seven tests and 96–384 evaluations, then timed out on optional N768 (capture ff8f3a0ff224499caff124a6c686d7e3). Separate N768 replay timed out (22f61959a7134cc8b4ea170e10d1f348); profiling (2245b1671f1e470abf58886111b7e69b) located cost already at grouped activity covariance, before near-global energy. No N768 complete numerical claim. The bounded objective is nontrivial finite calibration, achieved at three sizes. Scaling of exact transfer arithmetic is separate engineering debt, not a reason to postpone the programme's dynamic phase frontier. Local evidence is not independent mathematical certification.

## 6. Handoff

The finite calibration closes the immediate WP49 milestone. Next consolidate the exact, uniform and statistical closure contracts; route candidate theorem novelty/review; test the unified principles in the low-temperature conservative bilayer. Do not continue isolated sensor constant refinement as the primary programme trajectory.
