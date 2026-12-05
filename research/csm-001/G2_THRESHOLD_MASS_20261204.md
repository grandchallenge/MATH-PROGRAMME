# CSM-G2-WP46 — direct threshold mass and localized crossing budgets

Internal analytical candidate, not independent mathematical certification, originality adjudication or G3 promotion. WP45 #4056 merged 2f7358de0ed318de05eab1b0f3a13232b9fe172b and public #4057 merged eff88b1b430906a0644069a61ecb91e0658d1ed5; live WP45 heading and figure verified. Base eff88b1b430906a0644069a61ecb91e0658d1ed5. Retain WP44–45 stationary even half-filled ring, half reveal, deterministic shared readings of fixed distinct normalized real Fourier coordinates with positive k<N/4, finite coordinate cuts, and S bounding the stationary spin covariance operator norm. The new interval argument is for equilibrium-averaged conditional signed-law error; no path-uniform or growing-dimensional claim.

## 1. A short interval does not require a full CDF error

Use the classical Selberg interval majorant: for a compact interval I of length l and angular Fourier cutoff T>0, there is a nonnegative continuous integrable majorant F_I with Fourier transform supported in [-T,T] and integral l+2pi/T. Reference: Mukhametzhanov and Pal, *Beurling-Selberg Extremization and Modular Bootstrap at High Energies*, arXiv:2003.14316v3, sections 2.1 and 4, equations (53)–(54), (58), Appendix C; https://arxiv.org/abs/2003.14316. Rescale their cutoff 2pi to T and translate the interval. The majorant of the open interior is at least one at both endpoints by continuity, so it majorizes the closed interval; for a singleton apply the bound to enclosing intervals of lengths tending to zero. We import this standard theorem, not its originality or optimality.

Let P_X be the centered microscopic conditional scalar noise law, G the Gaussian with variance v=17/36, and

$$
d_X(T)=\frac1{2\pi}\int_{-T}^T|\phi_{P_X}(u)-\phi_G(u)|\,du,
\qquad m_v=(2\pi v)^{-1/2}.
$$

Since F_I>=0, the absolute Fourier transform is at most its integral. Fourier inversion and Fubini apply because the transform has compact support and is bounded. Compare the expectation of F_I under P_X and G; the Gaussian cost of the nonnegative excess F_I-1_I is at most m_v 2pi/T. Thus

$$
P_X(I)\le G(I)+m_v\frac{2\pi}{T}
+\left(l+\frac{2\pi}{T}\right)d_X(T).
$$

This holds simultaneously for every interval, including intervals depending on X. It controls atoms as well as interval mass. The global CDF difference does not appear: the characteristic-function discrepancy is multiplied by interval length plus a bandwidth resolution term.

For a normalized sine or cosine of index k, M=N/gcd(N,k)>=32, WP42 gives T=sqrt(2N)M/3, damping E=N/13 beyond |u|=sqrt(N/2), and exact fourth/sixth wave moments 3/(2N), 5/(2N^2). Combining WP40's small-argument magnitude and phase envelopes and spin covariance gives

$$
\mathbb E_X|\phi_{P_X}(u)-\phi_G(u)|
\le e^{-u^2/5}\left[\frac{9u^4}{160N}+
\frac{\sqrt{5S/2}\,|u|^3}{63N}\right]
$$

in the low ball. Write a=1/5. Integrate over the positive half axis, divide by pi, and bound the remaining interval by 2exp(-N/13), to obtain

$$
\bar d=\mathbb E_X d_X(T)
\le\frac1N\left[
\frac{27}{1280\sqrt\pi\,a^{5/2}}+
\frac{\sqrt{5S/2}}{126\pi a^2}
\right]+\frac{2T}{\pi}e^{-N/13}.
$$

The implementation uses the upper expression, pi>3 and outward square roots. If M<32 retain the previous WP45 per-cut budget instead. This is a scalar marginal calculation even when multiple coordinates use the same microscopic readout.

## 2. Crossings of the actual cuts

Retain the WP42 proof-device kernel J with density 3/(8pi) sinc^4(x/4), variance 12, and compact Fourier support [-1,1]. Its first absolute moment has exact value

$$
\mathbb E|J|=\frac{12\log 2}{\pi}<14/5.
$$

Indeed substituting y=x/4 reduces the integral to 12/pi times the integral over y>0 of sin^4(y)/y^3. Two integrations by parts convert that integral to integral (cos(2y)-cos(4y))/y dy=log 2, e.g. insert exp(-epsilon y), differentiate the resulting Frullani integral in the frequency, then let epsilon decrease to zero (Dirichlet convergence). Boundary terms vanish, and the original integral is absolutely convergent. Use log 2<7/10, pi>3 for the rational bound.

Let W be a scalar uncentered reading, with conditional Gaussian comparator G+mu_X, where mu_X=sum_i b_i sigma_i/6. Independently add displacement s=J/T0 as in WP45. At cut c the event of a bin crossing confines W to the closed interval between c and c-s. Its length is |s|; subtract mu_X from its endpoints for the centered noise. Define A_c as the expectation (over X and s) of the Gaussian mass of this interval. The interval-majorant bound applied pointwise and the independence of s from X give an actual crossing probability at most

$$
A_c+\bar d\,j+ (m_v+\bar d)\frac{2\pi}{T},
\qquad j=\frac{14}{5T_0}.
$$

The Gaussian crossing probability is at most A_c, regardless of endpoint convention. Multiply the sum by two for tests taking values in [-1,1]. Thus a valid signed-test removal cost per cut is

$$
B_c=4A_c+2\bar d\,j+2(m_v+\bar d)\frac{2\pi}{T}.
$$

Use the trivial A_c<=m_v j at every cut. In contrast with WP45, no O(N^-1) marginal CDF error is charged just because a cut exists. This comparison is for the same pair of smoothed probability laws as WP45; no assumption of independent microscopic Fourier coordinates is made. Sum over all cuts by the union bound, including repeated cuts for singleton bins. Keep the minimum per cut with WP45's valid removal bound 7/(sqrt(v)T0)+4D_j. At fixed modes and dimension the new crossing term is O(N^-3/2) because T and T0 are of order N^(3/2), and bar d=O(N^-1) under bounded S. This does not prove an O(N^-3/2) full sensor rate, since the leading signed correction remains O(N^-1).

## 3. Explicit dependence on the observer's cut location

The hidden conditional shift has mean zero and second moment at most S/36 from covariance and sum b_i^2=1. For c!=0, choose h,g>0 with h+g<|c|. On |s|<=h and |mu_X|<=g the centered interval is at least |c|-h-g away from zero. Thus its Gaussian mass is at most m_v |s| exp[-(|c|-h-g)^2/(2v)]. If the shift exceeds g use Markov's bound min(1,S/(36g^2)); if the displacement exceeds h use E[|s|1_|s|>h]<=12/(h T0^2). Independence of s and X therefore gives

$$
A_c\le m_v\min\left(j,\,
j\min\left(1,e^{-(|c|-h-g)^2/(2v)}+\min(1,S/(36g^2))\right)
+\frac{12}{hT_0^2}\right).
$$

The inner cap at one is valid because for |s|<=h the expected density factor is itself <=1; on the tail use the second-moment bound. Minimize over any finite admissible grid of h,g. At zero use the global density bound. This is cut-dependent but still uses only a second-moment enclosure of the hidden shift, not its exact distribution. Farther cuts can have smaller crossing costs, but may also remove information from the observer; changing the cut is not a matched accuracy comparison.

## 4. Leading signed bin mass and tighter tensor contraction

The WP45 leading signed density remains c_sigma=ell4 sum_i (b_i dot grad)^4 G_v+theta3 sum_i sigma_i(b_i dot grad)^3 G_v, ell4=-43/5184, theta3=1/81. For binary cuts c_j and supplied shifts mu_j, define F_(j,w,n) as the integral of the nth Gaussian derivative over the left/right centered half-line of word bit w. At n=0 this is the scalar Gaussian probability of that half-line, and for n>=1 it is (+/-) phi_v^(n-1)(c_j-mu_j), plus for left, minus for right. For the ordered index tuples I=(j_1,...,j_m), count alpha_j(I) the occurrences of each coordinate. The exact conditional leading mass of word w is

$$
\ell_4\sum_{I:\,|I|=4}
\left(\sum_i\prod_{a=1}^4 b_{i,j_a}\right)\prod_j F_{j,w_j,\alpha_j(I)}
+\theta_3\sum_{I:\,|I|=3}
\left(\sum_i\sigma_i\prod_{a=1}^3 b_{i,j_a}\right)\prod_j F_{j,w_j,\alpha_j(I)} .
$$

This is a boundary evaluation for each actual binary word, not continuous density quadrature. The reference implements it for supplied finite weights, spins, cuts and shifts in ordinary floating arithmetic and tests zero total mass and a one-coordinate closed form. It is a diagnostic, not an outward interval enclosure; it does not enter the certified finite bounds. It evaluates the unsmoothed signed correction, not a full probability law.

For the certified aggregate leading term improve the deterministic quartic contribution in WP45 for a non-3:1 pair of distinct frequencies. Gaussian Hermite orthogonality identifies its squared weighted norm with 24/v^4 times the squared Frobenius norm of the symmetric fourth tensor Q4=sum_i b_i^(tensor 4). The entries Q1111 and Q2222 are 3/(2N), the six permutations of Q1122 are 1/N, and the remaining eight entries vanish by the non-3:1 condition and discrete orthogonality (4 max k<N). Hence ||Q4||_F^2=21/(2N^2). Use

$$
C_4^{\rm lead}\le|\ell_4|\sqrt{24\cdot21/2}/(v^2 N)
$$

instead of WP45's triangle bound using 5/N. For other mode lists retain the earlier quartic bound. Retain the WP45 covariance-controlled cubic bound for all lists. Both contributions remain valid after smoothing by L1 contraction. The exact binary boundary diagnostic does not substitute for these upper certificates.

## 5. Complete bound and finite comparisons

Keep WP45's residual density and outside-mass terms unchanged. Replace its leading quartic as above and replace the two generic threshold terms by sum_c min(B_c, prior per-cut cost). Thus the sensor signed-law certificate is the leading norm plus residual cube term plus outside mass plus new cut cost, capped at two and minimized with prior applicable certificates. All estimates are on conditional norms before equilibrium averaging; the result permits arbitrary hidden-dependent bounded word tests and bounded hidden targets. The WP36 posterior comparison and deterministic occasion telescoping still apply. It does not yield a uniform path-specific sensor bound for adaptive selection.

The implementation uses WP45's outward rational grid precision, v=17/36, 3<pi<22/7, the exact first-moment upper 14/5, and WP42 scalar radial damping; cut-dependent h/|c| in {1/8,1/4,1/3}, g/|c| in {1/4,1/3,1/2}. Existing comparison grid is R in {3,4,5,6,7,8}, margin r0 in {1/8,1/4,1/2,1}, q in {1/8,1/4,1/2,1}. Fixed grid choices are not asserted optimal. The asymptotics refer to unrounded analytical formulas.

The same WP44–45 experiment uses weak interaction lambda=(101/100)^2, shared first and second cosine at half reveal with one zero cut per coordinate. S is computed from the exact canonical spin covariance row. Upper-rounded results:

| N | WP45 sensor upper | WP46 sensor upper |
|---:|---:|---:|
| 96 | 2 | 2 |
| 192 | 0.358960 | 0.256753 |
| 384 | 0.067749 | 0.033361 |
| 768 | 0.025952 | 0.011845 |

At N384, R=6,r0=1,q=1. The four costs are approximately 0.003076216301 (leading), 0.003752141816 (residual cube), 0.000148573578 (outside mass), 0.026383831683 (crossings). Previously the two WP45 crossing terms totaled about 0.0599364087. Same fixed target cos(Y_(1,s)) and time contract gives complete mean conditional error <=0.107147, using 2 eta+Tf+T1 and WP44's unchanged upward transport values Tf=0.030344890 and T1=0.010079768. This is a bound, not measured error.

For the separate cut-location sensitivity calculation at N384, change both cuts to c:

| c | Sensor upper | Crossing component upper |
|---:|---:|---:|
| 0 | 0.033361 | 0.026384 |
| 1 | 0.033361 | 0.026384 |
| 2 | 0.022174 | 0.015197 |
| 3 | 0.016054 | 0.009077 |
| 5 | 0.013971 | 0.006994 |

The Gaussian shift bound is not informative enough to improve the cost at c=1. These are different quantizers, not matched prediction experiments. At c=5 the cut may carry very little information. No claim of increased informativeness.

For uniform canonical equilibrium S=2 exactly and half reveal, zero binary cuts in the two-cosine list or with third sine added, sensor-only upper certificates:

| N | p=2 | p=3 |
|---:|---:|---:|
| 10000 | 0.000324 | 0.001167 |
| 1000000 | 0.000001382 | 0.000005267 |
| 100000000 | 0.000000013 | 0.000000048 |

No enumerated large sectors, trajectories or measured prediction error. Seven regression groups pass: kernel first moment, scalar Fourier-integral arithmetic, local cut, tensor norm, conditional boundary diagnostic, finite reference and rejections. Floating diagnostic quadrature is not an analytical proof of the imported majorant or the kernel moments. Numerical replay capture 66cb0c62cbea4250b41e578722ce4872 (local, not independent). Remaining work: replace the signed leading aggregate norm by an outward-enclosed equilibrium average of actual bin corrections or exploit its conditional tensor/covariance structure; sharper joint-frequency bandwidth at useful finite N; general reveal; adaptive actual-path sensor costs; and the distinct low-temperature conservative bilayer dynamics. The full analytic sensor rate stays O(N^-1) for fixed mode lists; boundary crossings are now genuinely lower order.
