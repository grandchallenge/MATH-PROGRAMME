# CSM-G2-WP34 — quantitative capacity for actual quantized observations

Status: internal analytical candidate, conditional on WP26–28 and WP33 canonical/fluctuation inputs; originality unadjudicated; no MATHCERT or G3 promotion. WP33 PR #3911 merged at 1e5c54f9b9c7f2102719025da799cf22a2254c0c; specialist classification job failed, not independent proof review. WP34 base 1a6581dc2688379029f3b9b8666f3b29a5043239. Static phase and dynamical transport models remain distinct.

## 1. The problem

WP28 quantifies smooth likelihood words on hidden Fourier modes. WP33 constructs actual noisy microscopic readouts and proves fixed-dimensional bin conditioning. An indicator of a bin has a discontinuity and is not in the former Fourier test class. Simply substituting it into the WP28 estimate is invalid. We separate the conditional sensor approximation from the transport approximation. The Gaussian sensor then provides a genuinely smooth likelihood for the latter, with a Fourier norm that does not grow as the bin-edge approximation is sharpened.

Use the stationary half-filled interacting ring, fixed lambda>0, normalized real sine/cosine modes, indices 1<=k<=K<N/4, as in WP27–33. At each deterministic diffusive measurement occasion, independently read every site through the original erasure/noise channel (fixed reveal probability t in (0,1]). Distinct Fourier coordinates within each occasion use the same readings; different occasions use independent readings even if their times coincide. Observe m scalar coordinates total, at finitely many occasions; both m and K may depend on N. Each coordinate is constrained to an interval I_j of length at most 2L, where L>0 is fixed. Endpoints may vary; open/closed/half-open conventions are all allowed. The event E is their rectangular intersection. Target f is a real bounded test of finitely many hidden Fourier coordinates at arbitrary deterministic diffusive times, |f|<=1, with a finite Fourier representing measure and uniformly bounded absolute moments of orders 0,1,2,3 (WP28 convention). The number of target coordinates may vary subject to these bounds. No assumption of independence across measurement times is made for the hidden process.

## 2. Uniform transport input

By WP33, the derivative-subtracted source obeys ||W_a||_-1<=C_lambda sqrt(N)||a||_2. For normalized coefficients its bound is C_lambda N, uniformly in all permitted indices. In WP28's endpoint argument the drift remainder is then <=C k/sqrt(N), uniformly in time; the bracket estimate and jump bound are unchanged. Repeating its stationarity fixed-point iteration gives, for arbitrary finite hidden-time vectors with S=sum of absolute Fourier coefficients,

$$
|\widehat P_N(u)-\widehat Q(u)|
\le C_\lambda \left[KS N^{-1/2}+
S^2(N^{-1/2}+K^2/N^2)+KS^3 N^{-3/2}\right].
$$

Q is the stationary continuum-rate OU comparator, drift D(2 pi k)^2, variance chi, with D and chi as in WP33. This follows from the WP28 proof with the single uniform replacement of the inverse-energy estimate; there is no exchange of growing-dimensional limits. Distinct normalized sine/cosine modes remain discretely orthogonal. The constant is not calibrated.

## 3. Sensor replacement for sharp rectangles

Put a=2t/3, v=t-t^2/9>0. Conditional on the whole hidden path, every centered microscopic score is independent, mean zero, variance v, absolute value <=2. Represent the readout vector as a times the hidden vector plus a sum of independent centered scalar scores multiplied by deterministic vectors b_{s,i}. Each b has entries a_{j,i}/sqrt(N) in the m_s coordinates measured at occasion s, zero elsewhere. Thus ||b||_1<=sqrt(2)m_s/sqrt(N), and sum_{s,i}||b||_1^3<=2 sqrt(2)m^3/sqrt(N). Replace the centered scores by independent N(0,v) scalars one at a time. Discrete orthogonality gives exactly independent N(0,v) noise in each readout coordinate of this Gaussian replacement, also across occasions. This is conditional on the hidden path; it does not assert Gaussian hidden dynamics yet.

For delta>0, let U be the averaging operator for a uniform random variable on [-delta/5,delta/5]. Smooth each interval's enlarged and contracted versions by U^5: g_j^+=U^5 1_{[l_j-delta,r_j+delta]}, g_j^-=U^5 1_{[l_j+delta,r_j-delta]}, with empty or singleton contraction taken as zero. Then 0<=g_j^-<=1_{I_j}<=g_j^+<=1 pointwise, including endpoints (the smoothing law has no atoms). Their difference is supported within distance 2delta of either endpoint. Since differentiation of one uniform convolution is the centered finite difference divided by 2delta/5, the sup norm of the jth derivative for j=1,2,3 is at most (5/delta)^j, with continuous derivatives because at least two averages remain. For products G^+ and G^- of these one-dimensional tests, the third directional derivative in direction b has sup norm at most (5/delta)^3 ||b||_1^3 by the product rule (no extra factor depending on m).

In a Taylor expansion through order two along b, the two scalar noise variables have matching mean and variance; the sum of absolute third moments is <=11 (centered score <=2; Gaussian variance <=1 and absolute third moment <3). Conditional Lindeberg replacement for either product costs <= (125/6)*11*2sqrt(2) m^3/(sqrt(N)delta^3) <=1000 m^3/(sqrt(N)delta^3). Under the Gaussian replacement, every marginal has density <=1/sqrt(2 pi v), regardless of hidden shift. The sum of the lengths of both endpoint bands is <=8delta, hence the difference of the two smoothed product expectations is at most 8m delta/sqrt(2 pi v). Sandwiching the sharp event yields uniformly in the entire hidden path,

$$
|P_N(E\mid X)-G(E\mid X)|\le
\eta=\min\{1,8m\delta/\sqrt{2\pi v}
+1000m^3/(\sqrt N\delta^3)\}.
$$

Here G is the artificial independent Gaussian sensor on the same hidden path. The estimate is for probabilities of rectangles and does not claim TV convergence of discrete readouts to continuous readouts. It holds after multiplying by any bounded hidden-path target, without an independence assumption on hidden states. Choosing delta=m^(1/2) N^(-1/8) gives eta<=min(1,(1000+8/sqrt(2 pi v))m^(3/2)N^(-1/8)). The coefficient is deliberately conservative.

## 4. The sensor supplies smooth likelihoods

For an interval I, define g_I(y)=P(ay+xi in I), xi~N(0,v). Fourier inversion of the convolution with the Gaussian is justified by the integrable Gaussian multiplier. Under the convention e^(iuy), its finite representing measure is the pushforward under u->au of (2 pi)^(-1) hat(1_I)(u) exp(-v u^2/2) du, with hat defined using exp(-iux). Since |hat(1_I)|<=2L, define A=max(1,2L/sqrt(2 pi v)) and d_p=(a/sqrt(v))^p E|Z|^p for Z~N(0,1). Then M_0(g_I)<=A and M_p(g_I)<=A d_p for p=1,2,3, independently of the position of I. The smoothed sensor likelihood is a property of the channel, not a freely assigned likelihood or an approximation with vanishing smoothing width.

For f times the product of m such factors, the WP28 convolution bound gives

$$
M_p(f\prod_j g_{I_j})\le
A^m(m+1)^{p-1}[M_p(f)+m M_0(f)d_p],\quad p=1,2,3.
$$

For evidence take f=1. The representation is on the joint hidden-time coordinate space, with each factor lifted to its coordinate. Let B>=1 bound all four target moments, and D_* = max(1,d_1,d_2,d_3). Then both numerator and evidence discrepancies from hidden transport, after Gaussian sensor replacement, are <= C_lambda B D_* A^m R where

$$
R=K(m+1)N^{-1/2}+(m+1)^2(N^{-1/2}+K^2/N^2)
+K(m+1)^3N^{-3/2}.
$$

With q=Q(E) the evidence of the limiting OU plus independent Gaussian sensor, set e=eta+C_lambda B D_* A^m R. Then |P_N(E)-q|<=e, and |E_{P_N}[f 1_E]-E_Q[f 1_E]|<=e. Here P_N includes actual microscopic readings. If q>=epsilon>e, microscopic evidence is positive and by the ratio identity of WP28,

$$
|\mathbb E_{P_N}[f\mid E]-\mathbb E_Q[f\mid E]|
\le \min(2,2e/\epsilon).
$$

The numerator comparison uses |f|<=1 to control the conditional sensor step. No path-space convergence, uniform over events of arbitrarily low evidence, or all-microscopic-output closure follows.

## 5. A growing contract, not just a fixed-dimensional limit

With lambda,t,L fixed and B bounded, choose K<=N^(1/8), m<=c log N for fixed c>0 satisfying c log A<=1/16, epsilon>=N^(-1/32), delta=m^(1/2)N^(-1/8). Then eta/epsilon=O((log N)^(3/2) N^(-3/32)); A^m<=N^(1/16); the transport part divided by epsilon tends to zero (the first term is O(log N N^(-9/32)), other terms smaller). Thus the conditional prediction error tends to zero uniformly over the specified rectangles, times and targets meeting the moment and evidence conditions. The positivity condition holds eventually. This is a sufficient growing-budget theorem, not sharp, with no lower bound on required resources.

A concrete nonempty growing family: lambda=1,t=1/2, observe distinct first m cosine modes at a single time, intervals [-1,1], with m=floor(log N/32) for sufficiently large N. In the limit each readout has variance (1/3)^2(1/4)+17/36=1/2, and the coordinates are independent. Chebyshev bounds each bin probability below by 1/2, so q>=2^(-m)>=N^(-1/32) (log is natural). Here A=2/sqrt(2 pi *17/36)<2, so A^m<=N^(1/16). The mode and evidence conditions hold. This example is asymptotic and does not claim useful finite N accuracy with the large constants.

## 6. Scope and replay

The sensor step is elementary finite Lindeberg replacement, compact convolution and Gaussian marginal anti-concentration, not an imported multidimensional CLT. The transport step is conditional on the previously stated equilibrium/canonical estimates. Finite fixtures verify exact rational smoothing brackets including atoms on bin endpoints, the score and replacement variance identities, Fourier-moment and budget arithmetic, and the ratio denominator control. They do not certify thermodynamic asymptotics. Candidate reference examples may be vacuous at modest N; do not present them as measured errors. Next: improve dimension dependence by exploiting the independent sensor factors without multiplying all Fourier norms, and address space-time collective phase closure separately. Public pedagogy is maintained in a distinct editorial PR to avoid mixed admission classification.
