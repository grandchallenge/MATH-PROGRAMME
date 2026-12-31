# CSM-G2-WP40 — half-reveal scalar sensor phase and quantized-law certificate

Status: internal analytical candidate; no independent certification, priority adjudication or G3 promotion. WP39 #3996 merged 2741097bd41a6b7dfba0d28c3b2bff758f9719d9; public #3998 merged c503d55af1f1e75dcb4f4043a467697ff63b5cb7; live WP39 heading and figure verified. Base 87f0cd37e23a6f40f85c5e1727b5837270fef8cf. Work in the stationary half-filled even interacting ring, normalized real Fourier coordinates, 1<=k<N/4, WP36–39 observation contract. Restrict to reveal probability exactly 1/2 and scalar slots with conditionally independent sensor noise between occasions. No assumption of independent hidden modes.

## 1. The actual channel has a fair binary component

Let sigma_i=2x_i-1. A single ternary reading Z_i has probabilities P(Z=0)=1/2 and P(Z=+/-1)=(3+/-sigma_i)/12. Equivalently Z=(R+B)/2 with independent R,B in {-1,1}, R fair and E[B|sigma]=sigma/3. Its mean is sigma/6, variance v=17/36. For a normalized sine or cosine a_i=sqrt(2) cos(2 pi k i/N+phase), set b_i=a_i/sqrt(N); sum b_i^2=1, max |b_i|<=sqrt(2/N). The centered noise C=sum_i b_i(Z_i-sigma_i/6) has conditional variance v. Its uncentered readout is C+sum_i b_i sigma_i/6, exactly C+Y/3 with Y the normalized hidden density mode.

Conditional on the spin configuration, the uncentered single-score characteristic function is

$$
\phi_\sigma(u)=\cos(u/2)\left(\cos(u/2)+i\sigma\sin(u/2)/3\right).
$$

The centered function multiplies this by exp(-i sigma u/6). Its modulus is independent of sigma at all frequencies. At |u|<=1, it has log modulus L(u) and signed phase sigma theta(u) with

$$
L(u)=\tfrac12\log(1-y)+\tfrac12\log(1-8y/9),
\quad y=\sin^2(u/2),\qquad
\theta(u)=\arctan(\tan(u/2)/3)-u/6.
$$

The common fair binary component makes high-frequency damping independent of the hidden state, while phase cancellation uses the equilibrium spin covariance. This distinction is lost in a generic absolute-third-moment bound.

## 2. Small frequencies: cancel the signed skew in expectation

For z=|u|/2<=1/2, z^2-z^4/3<=sin^2 z<=z^2 (the alternating cosine expansion). For 0<=q<=1/4, 0<=-log(1-q)-q<=q^2/[2(1-q)], from the power series. Apply this to y and 8y/9. The difference L(u)+17u^2/72 is at most (1+8/9) z^4/6 and at least -(1+(8/9)^2)z^4/3. Consequently

$$
|L(u)+17u^2/72|\le 3u^4/80,\qquad L(u)\le-u^2/5.
$$

The derivative with respect to z of arctan(tan(z)/3)-z/3 is (8/27)sin^2 z/(1-8 sin^2 z/9)<=8z^2/21. Integrate from zero and use oddness to get |theta(u)|<=|u|^3/63.

Let S bound the operator norm of the covariance matrix of the stationary spins (mean zero by complement symmetry). The translation-invariant matrix has entries C_sigma(j-i)=E sigma_i sigma_j. We use the exact row absolute sum S=sum_r |C_sigma(r)| as a valid operator norm upper bound (Cauchy-Schwarz or the induced row/column norm bound). No asymptotic susceptibility estimate is needed.

For |u|<=U=sqrt(N/2), every |u b_i|<=1. The conditional CF of C is exp(sum L(u b_i)+i sum sigma_i theta(u b_i)). Its Gaussian comparator is exp(-v u^2/2). Both real log magnitudes are <=-u^2/5. The real exponential mean-value inequality bounds their magnitude difference by exp(-u^2/5)(3/80)sum |u b_i|^4. The phase difference is bounded by |sum sigma_i theta(u b_i)|. In equilibrium its expected absolute value is at most sqrt(S sum theta(u b_i)^2), since the spin covariance controls every deterministic linear functional. Sum b_i^4<=2/N and sum b_i^6<=4/N^2. Thus

$$
\mathbb E_X|\phi_{C|X}(u)-e^{-v u^2/2}|
\le e^{-u^2/5}
\left[\frac{3u^4}{40N}+\frac{2\sqrt S\,|u|^3}{63N}\right].
$$

The estimate is for an expectation over the stationary hidden configuration at the specified deterministic measurement time, not a uniform conditional bound on every configuration. For a sign-pattern chosen adversarially to align with theta, the cancellation need not occur.

## 3. Large frequencies: a uniform Fourier orbit damping bound

Let M=N/gcd(N,k) be the number of distinct angular positions of the mode. At a fixed frequency u set A=|u|/sqrt(2N), so u b_i/2 has magnitude represented by A cos(2 pi k i/N+phase). From the modulus formula and log(1-y)<=-y, including possible zeros by continuity,

$$
|\phi_{C|X}(u)|\le
\exp\left[-\frac{17}{18}\sum_i\sin^2(A\cos(2\pi k i/N+\mathrm{phase}))\right].
$$

When 1/2<=A<=pi/2, sin^2(A cos theta)>=(4/pi^2) A^2 cos^2 theta and the mode average of cos^2 is exactly 1/2. The negative exponent has magnitude at least 17N/(36 pi^2)>N/22. When pi/2<=A<=M/20, the angular function sin^2(A cos theta) is A-Lipschitz. Compare the equally spaced M-point average (with arbitrary shift) to its integral using nearest arcs of radius pi/M; the discrepancy is at most pi A/M<=pi/20. The continuous angular average is at least (1/pi) integral_{-1}^1 sin^2(A x) dx, by the arcsine density, which equals (1-sin(2A)/(2A))/pi. For A>=pi/2 this is at least (1-1/pi)/pi. Using 3<pi<22/7, the discrete average is at least 7/33-11/70; multiplication by 17/18 gives more than 1/22. Repeated orbit positions have equal multiplicity. Therefore, for M>=10 and U<=|u|<=T=sqrt(2N) M/20, both the microscopic CF modulus and Gaussian CF are <=exp(-N/22). If the second range is empty the first range suffices. This uniform tail bound is independent of the hidden configuration. The cutoff is finite: the microscopic sensor is discrete, so no absolute integrable bound over all frequencies is asserted.

## 4. Expected conditional CDF error and quantized signed law

Use the classical Esseen smoothing inequality (for instance the stated form in https://trung-tinnguyen.github.io/courses/nps/ch01-introduction.html, Chapter 1, classical Berry–Esseen proof): for CDFs F,G with G density bounded by m, the supremum discrepancy is bounded by (1/pi) integral_{-T}^T |phi_F(u)-phi_G(u)|/|u| du +24m/(pi T). We import this inequality, not an assertion that it is a novel result. Here the Gaussian density maximum is 1/sqrt(2 pi v). A hidden-dependent shift changes neither the supremum CDF difference nor the characteristic-function modulus difference. Left limits of the CDF obey the same bound since the Gaussian is continuous, so atoms at thresholds cause no omitted case.

Take expectation over the stationary spin law before integrating the low-frequency part; Tonelli applies to the nonnegative integrands. The integrals from zero to infinity of u^3 exp(-u^2/5) and u^2 exp(-u^2/5) are 25/2 and 5 sqrt(5 pi)/4<21/4, respectively. Using 2/pi<2/3, the low-frequency contribution is bounded by 5/(8N)+sqrt(S)/(8N). For the tail use the sum of the two moduli, and T/U=M/10. The smoothing constant 24/(pi sqrt(2 pi v)) is less than five (using pi>3). A complete expected CDF bound is

$$
\mathbb E_X\sup_z |F_{C|X}(z)-\Phi_v(z)|
\le L_N+H_N+J_N,\qquad
L_N=\frac{5+\sqrt S}{8N},\quad
H_N=\frac43 e^{-N/22}\log(M/10),\quad J_N=\frac5T .
$$

Phi_v is the centered Gaussian CDF with variance v. Here J_N denotes a smoothing truncation term, not WP37's physical jump envelope. For any finite scalar quantizer with b cuts (including both one-sided conventions at repeated cuts), and any signed test bounded by one, telescope its jumps, each of magnitude at most two. The conditional supremum signed-test difference averaged over the stationary spin law is <=2b(L_N+H_N+J_N), capped at two. Retain the minimum with WP36's old uniform Berry–Esseen bound. For a binary zero-threshold reading b=1; the argument actually works at any threshold. This is a channel-specific quantized-law certificate, not a new pointwise nonuniform CDF theorem.

For fixed deterministic scalar measurement occasions, conditional sensor laws are independent along the whole hidden trajectory. A telescoping product comparison in the signed-measure norm adds the per-slot expected costs, even when a bounded hidden target multiplies the test and the test depends arbitrarily on the complete quantized word. The actual-law mean conditional error is still bounded by the sum of signed numerator and evidence discrepancies (WP36). One must not simply insert the new *averaged* slot bound into WP38's maximum adaptive path formula, which requires path-uniform per-slot bounds. A safe adaptive application is full-menu summation or using the old uniform path-specific bound, retaining the minimum. No shared-noise multimode occasion, general reveal probability, or arbitrary nonstationary hidden path is covered by the new constant.

At fixed k, M grows proportionally to N. If S is uniformly bounded, the new term is O(N^-1) rather than the generic O(N^-1/2); without that hypothesis the displayed finite bound remains valid. No assumption of bounded S is needed for finite evaluation. For varying k with short angular orbit the bound may be worse; M<10 uses the old bound.

## 5. Exact finite comparison

At half filling C_sigma(0)=1 and C_sigma(r)=4 P(x_0=x_r=1)-1 for r>0. Calculate these pinned probabilities with WP37's integer arc polynomials. The row is symmetric; compute N/2 displacements. The rational implementation encloses sqrt(S) above and sqrt(2N) below, uses exp(-x)<=(1+x/256)^(-256), and bounds log(z) by 0.7 ceil(log_2 z) for z>=1 (ln 2<0.7). The latter uses only integer comparisons. This is outward rational arithmetic. The first attempt at cutoff M/32 missed the intended 0.03 slot upper bound at N=384; the proven angular margin permits M/20 and the corrected replay passes. No observed prediction errors or trajectories enter the evaluation.

Use exactly the WP39 weak interaction lambda=(101/100)^2, two scalar binary readings at separate deterministic occasions of first cosine and first sine, and bounded cosine target of second cosine mode. Both measured modes have k=1 and M=N. Use outward-rounded WP39 numerator/evidence transport upper values unchanged; the full mean error certificate is min(2, four times the single-slot bound + the two transport upper values). The factor four is two slots for each of numerator and evidence, not four physical readings. Decimal displays below are upper-rounded.

| N | Old single-slot signed upper | New single-slot signed upper | Complete mean error upper |
|---:|---:|---:|---:|
| 24 | 0.485988 | 0.485988 | 2 |
| 48 | 0.343646 | 0.343646 | 1.500963 |
| 96 | 0.242994 | 0.242994 | 1.056206 |
| 192 | 0.171823 | 0.063260 | 0.310687 |
| 384 | 0.121497 | 0.022973 | 0.132427 |

At N=384, S=2.0094564963 approximately. The low-frequency CDF term is about 0.0020890472, the orbit-tail term 0.00000026003, and the smoothing term 0.0093969770. The single-slot signed bound is twice their sum. The corresponding WP39 full mean upper was 0.526523. The new complete upper is approximately 75% smaller; still not a high-accuracy guarantee. The smoothing truncation penalty now dominates the sensor contribution, suggesting tighter signed threshold smoothing or better angular damping at larger cutoffs. The new certificate does not need to simulate an underlying trajectory or enumerate the canonical sector.

Seven scoped regression groups check exact binary factorization, low-frequency envelopes and angular orbit tail (floating diagnostics, proof above), exact spin covariance versus small-sector sums, rational enclosures, finite reference improvement and input rejection. Tests are local and do not independently certify the theorem. Next: refine threshold smoothing and extend to multiple shared-noise modes or other reveal probabilities; retain separate interval-gap, realized adaptive transport and bilayer dynamic phase obligations.
