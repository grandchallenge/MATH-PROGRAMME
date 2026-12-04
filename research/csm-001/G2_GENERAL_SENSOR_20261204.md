# CSM-G2-WP41 — longer scalar Fourier cutoff and general-reveal shared-sensor modes

Status: internal analytical candidate and finite rational reference; no independent certification, originality or G3 promotion. WP40 research #4007 merged ab21eac7c39fcb9e09478136fa3ddb4b72163bad; pedagogy #4008 merged 04601fcc67bb74714a3cbf8165c6cd7ffa131d51; live WP40 section and figure verified. Base 2adb45b7b593cd19a4d0d2394f92c9ffb9090c25. Stationary half-filled even interacting ring, normalized distinct real Fourier modes with positive indices less than N/4, deterministic reading occasions, independent microscopic sensor draws at different occasions conditional on the whole hidden trajectory. All new sensor comparisons below are equilibrium averages of conditional discrepancies, not uniform-in-path bounds.

## 1. Sharper angular alias bound at the same half-reveal channel

Recall WP40's log-modulus and signed phase envelope for the half-reveal sensor and its low-frequency CDF term (5+sqrt(S))/(8N), where S bounds the spin covariance operator norm. The high-frequency angular mean was estimated by a Lipschitz quadrature error, restricting A=|u|/sqrt(2N) to M/20, M=N/gcd(N,k). The new bound uses exact aliasing of a periodic analytic function.

For the 2pi-periodic function f_A(theta)=sin^2(A cos theta), its continuous average is its zeroth Fourier coefficient. The average over a shifted regular M-point orbit differs from this by the sum of its nonzero Fourier coefficients at multiples of M, with phase factors of modulus one. Absolute convergence holds because f_A is entire and periodic. For the nonzero coefficient at n, shifting the contour by imaginary height 1 with the appropriate sign gives

$$
|\widehat f_A(n)|\le \frac12 e^{2A\sinh(1)-|n|}.
$$

Indeed f_A=(1-cos(2A cos theta))/2, and on either shifted contour the modulus of the latter cosine is at most exp(2A sinh(1)). Vertical contour edges cancel by periodicity. Thus the alias error is at most

$$
\frac{e^{2A\sinh(1)-M}}{1-e^{-M}}.
$$

For M>=32 and A<=M/3, sinh(1)<6/5 gives the upper bound e^(-M/5)/(1-e^-M)<1/100. These numerical inequalities follow directly from the exponential series. For A>=pi/2 the continuous average is at least (1-1/pi)/pi>=7/33 as in WP40, so the discrete mean exceeds 7/33-1/100. For 1/2<=A<=pi/2, the mean is at least 2A^2/pi^2>=1/(2pi^2), using exact discrete mean cos^2=1/2. Both bounds give 17/18 times the discrete mean greater than 1/22. The Gaussian comparator has at least the required damping on the same range. WP40's exponential tail exp(-N/22) therefore extends to

$$
T=\sqrt{2N}\,M/3,\quad
\sqrt{N/2}\le|u|\le T.
$$

Using the same imported Esseen inequality and low-frequency bound as WP40 gives an expected conditional CDF discrepancy at most

$$
D_{N,k,1/2}=
\frac{5+\sqrt S}{8N}
+\frac43 e^{-N/22}\log(2M/3)
+\frac5T .
$$

Retain the minimum with WP40 and WP36, and use the old bounds for short orbits. The smoothing cutoff is 20/3 times larger than before; the low-frequency term is unchanged. There is no all-frequency decay claim for the discrete finite sensor.

## 2. General reveal probability

Let t in (0,1] denote reveal probability, sigma=2x-1, m=t/3 and v=t-t^2/9. The exact score CF and centered CF are

$$
\phi_\sigma(u)=1-t+t\cos u+i\sigma m\sin u,\qquad
\phi^c_\sigma(u)=e^{-i\sigma m u}\phi_\sigma(u).
$$

The magnitude is spin-independent for every t, not only t=1/2. Set r=1-cos u and z=1-|\phi_\sigma(u)|^2. Then

$$
z=2vr-\frac{8t^2}9r^2
=2t(1-t)r+\frac{8t^2}9\sin^2u
\ge v\sin^2u.
$$

The last inequality uses 2r>=sin^2 u. Thus modulus <=exp(-v sin^2 u/2) everywhere, including zeros. For |u|<=1/2, z<=v u^2<=2/9 and the real part of phi is positive. With L=log|phi|, theta the centered phase for sigma=1, the following envelopes hold:

$$
|L(u)+vu^2/2|\le vu^4/2,\qquad
L(u)\le-vu^2/3,\qquad
|\theta(u)|\le|u|^3/6.
$$

For the first, use 0<=u^2/2-r<=u^4/24, r<=u^2/2, and 0<=-log(1-z)-z<=z^2/[2(1-z)]. The total modulus error is bounded by (v/24+t^2/9+v^2/[4(1-2/9)])u^4<=vu^4/2 since t^2/v<=9/8 and v<=8/9. For the second, r>=47u^2/96 and z>=2vr(1-r/2) give z>=2v u^2/3. For the phase, differentiation gives theta'=m[z-(1-t)r]/(1-z). Its numerator in absolute value is at most 2mr (both z and (1-t)r lie in [0,2r]); 1-z>=3/4. Integration gives |theta|<=4m|u|^3/9<=|u|^3/6.

For one normalized real mode with weights b_i=a_i/sqrt(N), the low-frequency region is |u|<=sqrt(N/8). Sum b_i^2=1, sum b_i^4<=2/N, sum b_i^6<=4/N^2. Using stationary complement symmetry and covariance as in WP40 gives

$$
\mathbb E_X|\phi_{C|X}(u)-e^{-vu^2/2}|
\le e^{-vu^2/3}\left[\frac{v u^4}{N}+\frac{\sqrt S\,|u|^3}{3N}\right].
$$

The high-frequency bound just proved and the angular result in section 1 apply with A=|u| sqrt(2/N), up to A=M/3. The discrete mean is at least 1/(2pi^2) throughout 1/2<=A<=M/3. Since pi^2<10, both microscopic and Gaussian CF moduli are bounded by exp(-vN/40) on sqrt(N/8)<=|u|<=T, T=sqrt(N/2) M/3. For Gaussian this uses its exponent at the lower endpoint vN/16. With a=v/3, integrating the low-frequency terms in Esseen (using 2/pi<2/3, sqrt(pi)<2) gives

$$
D_{N,k,t}=
\frac{v}{3a^2N}+\frac{\sqrt S}{9a^{3/2}N}
+\frac43 e^{-vN/40}\log(2M/3)
+\frac4{\sqrt v\, T}.
$$

The smoothing constant 24/(pi sqrt(2pi v)) is less than 4/sqrt(v). The half-reveal special bound is sharper and remains selected there. Take minima with all applicable prior bounds; b cuts cost at most 2bD in expected conditional signed-test discrepancy, capped at two. Left limits are included by Gaussian continuity. For fixed t and k with bounded S, this certificate is O(N^-1); for tiny t its constants may be poor. No uniform statement as t tends to zero is claimed.

## 3. Several modes sharing the same microscopic scores

Take p distinct normalized real modes at one occasion. Write B_i=(a_{1i},...,a_{pi})/sqrt(N) in R^p. Then sum_i B_i B_i^T=I and ||B_i||^2<=2p/N. The centered readout noise vector C=sum_i B_i(Z_i-sigma_i m) has exact conditional covariance vI, but its finite coordinates need not be independent. Its reference noise is a Gaussian vector G with covariance vI, independent of the hidden state. Both observations include the same hidden mean vector (2t/3)Y. Conditional independence is only across microscopic sites, not modes.

For a Fourier test vector u with Euclidean norm r, replace each scalar argument above by B_i dot u. Their squared sum is r^2, fourth powers sum to at most 2p r^4/N and sixth powers to at most 4p^2 r^6/N^2. For r<=U=sqrt(N/(8p)), all individual arguments are <=1/2. The log-modulus and phase inequalities from section 2 imply, now using the *second* moment of the spin phase sum,

$$
\mathbb E_X|\phi_{C|X}(u)-e^{-vr^2/2}|^2
\le \frac{2e^{-a r^2}}{N^2}(A^2r^8+S B^2r^6),
\quad a=2v/3,\quad A=vp,\quad B=p/3.
$$

Here A and B are numerical constants, not the angular A or the vectors B_i. This follows by bounding squared sum of the real magnitude and phase errors by twice the sum of squares, and applying covariance to the phase as in WP40. At t=1/2 the sharper WP40 envelopes permit U^2=N/(2p), a=2/5, A=3p/40 and B=2p/63. No coordinate-independence assumption enters either bound.

## 4. Quantization via independent Gaussian jitter and L2 density comparison

A direct comparison of the continuous reference with the unsmoothed discrete vector in total variation is impossible. Introduce independent isotropic Gaussian jitter of variance delta^2 per coordinate in both noise vectors, only as a proof device. Write p_X^delta and q^delta for their centered, smoothed conditional densities. Plancherel with the usual characteristic-function convention gives

$$
\mathbb E_X\|p_X^\delta-q^\delta\|_2^2
\le L+H ,
$$

where

$$
L=\frac2{N^2}(A^2 I_{p,4}(a)+S B^2 I_{p,3}(a)),\qquad
I_{p,j}(a)=(4\pi a)^{-p/2}a^{-j}\prod_{\ell=0}^{j-1}(p/2+\ell),
$$

and

$$
H=4(2\pi\delta^2)^{-p/2}\exp(-\delta^2 U^2/2).
$$

For L, discard the jitter multiplier on the low-frequency ball and integrate the previous bound over all R^p; the displayed moment formula follows from Gaussian radial integration, including the Plancherel factor (2pi)^-p. For H, on r>U bound the squared CF difference by four and split exp(-delta^2 r^2) into exp(-delta^2 U^2/2) times exp(-delta^2 r^2/2); integrate the second Gaussian. Tonelli justifies taking expectation under the integral. This argument does not require a multivariate angular tail estimate.

On the centered cube [-R,R]^p, Cauchy–Schwarz and Jensen bound the expected L1 discrepancy by (2R)^(p/2) sqrt(L+H). Outside the cube, the sum of the two masses is at most 4p exp[-R^2/(2(1+delta^2))]. Indeed, each centered microscopic score has range of length two; the elementary Hoeffding exponential-moment bound gives a coordinate mgf at most exp(s^2/2) because sum of squared weights is one. Adding jitter changes this variance proxy to 1+delta^2. The Gaussian reference has v<=1, so satisfies the same tail bound. Apply the two-sided Chernoff bound and union bound over coordinates. This yields the expected signed-test bound for all bounded functions of the smoothed vectors, and therefore for all bounded tests of their quantized words, also after a hidden-dependent translation by their common mean.

It remains to remove the jitter. Let the coordinate quantizers have b_j finite cuts and b=sum b_j. Conditional on a jitter displacement, crossing a cut confines the original coordinate to an interval of length at most the absolute displacement, including endpoint atoms. With Gaussian marginal density bound m_v=1/sqrt(2pi v) and conditional CDF discrepancy D_X,j, the probability of that interval is at most m_v times its length plus 2D_X,j. For the Gaussian reference the second term is zero. Average over the displacement (mean absolute value <=delta), union bound over cuts and multiply the crossing probabilities by two for signed tests in [-1,1]. Removing the jitter from both laws therefore costs at most 4b m_v delta+4 sum_j b_j E D_X,j. Use m_v<=1/(2sqrt(v)) and the valid scalar bounds D_j from sections 1–2, WP40 or WP36.

Combining proves the expected conditional signed-measure certificate

$$
\eta_{\rm shared}\le \min\left(2,\,
(2R)^{p/2}\sqrt{L+H}
+4p e^{-R^2/[2(1+\delta^2)]}
+\frac{2b\delta}{\sqrt v}
+4\sum_j b_jD_j\right).
$$

The supremum over all bounded tests of the complete finite quantized word may be taken inside the expectation: every step is a norm or coupling bound on the conditional measures. Thus hidden-dependent tests or a bounded hidden target do not invalidate the comparison. No term counts the exponentially many possible words. The constants do depend on p. Quantizer cells can have unbounded outer intervals and arbitrary threshold conventions, since only crossings of finite cuts are counted. A quantizer without cuts has zero discrepancy.

For fixed p,t,b and bounded S, take delta^2=16p(p+4)log N/N and R^2=8(1+delta^2)log N. Using the general U^2=N/(8p) (also valid as a smaller region at half reveal) makes H=O((N/log N)^(p/2)N^(-p-4)); the density term is O((log N)^(p/4)/N), the outside mass O(N^-4), and the crossing term O(sqrt(log N/N)). D_j<=old WP36 CDF bound O(N^-1/2) for fixed t regardless of the orbit. Therefore the complete joint signed comparison is O(sqrt(log N/N)) under this fixed-dimensional contract. This improves the earlier general smoothing rate O(N^-1/8) for fixed simultaneous coordinates, not an O(N^-1) multimode theorem. It neither permits an arbitrary growing p nor gives total variation convergence of the original discrete noise to a continuous Gaussian. Take the minimum with WP36's general bound for any positive smoothing width; the same delta is one admissible width in the numerical search.

For fixed deterministic occasions, conditional independence of microscopic draws across occasions gives a sum of their expected joint slot bounds by signed-law telescoping, including arbitrary bounded hidden targets. The WP36 posterior comparison then applies with the appropriate transport certificate. WP38's actual-path maximum sensor sum requires uniform conditional bounds and cannot use the new equilibrium averages without a new argument; summing over a full finite menu remains valid.

## 5. Finite numerical comparisons

The exact rational code uses WP40's exp/log upper enclosures, pi>3 in I and H, outward square roots for half powers, and evaluates a fixed grid of positive rational delta,R values, retaining the minimum with WP36. Any grid point is a valid upper certificate; no claim of globally optimal jitter. Small-sector spin covariance uses WP40's pinned transfer.

For the unchanged WP39–40 weakly interacting two-separate-slot example lambda=(101/100)^2, t=1/2, the first-mode binary signed-slot and full mean-error upper bounds are:

| N | WP40 full upper | WP41 scalar signed slot upper | WP41 full upper |
|---:|---:|---:|---:|
| 96 | 1.056206 | 0.187197 | 0.833015 |
| 192 | 0.310687 | 0.018776 | 0.132752 |
| 384 | 0.132427 | 0.006998 | 0.068528 |

The full bound uses four times the slot bound (two slots in each signed comparison), plus the same outward-rounded WP39 numerator and evidence transport bounds. At N=384 the three CDF terms are about 0.0020890472, 0.000000346706 and 0.0014095466. The new sensor total is about 0.02799152 and transport total 0.040536. Transport now dominates this particular combined upper certificate. It is a calculated guarantee, not a measured prediction error.

For shared first sine and cosine, one binary cut each, use **uniform canonical equilibrium** lambda=1, where S=2 exactly: C_sigma(0)=1 and C_sigma(r)=-1/(N-1) for r nonzero by exchangeability and zero total spin. These sizes are analytic reference sizes, not enumerated sectors or simulations. Grid delta=x/y for x=1,2,4,8 and y=10,100,1000,10000, R=4,6,8. The following are outward-rounded expected signed sensor-only upper certificates:

| N | Reveal t=1/2 | Reveal t=3/4 | Reveal t=1 |
|---:|---:|---:|---:|
| 10000 | 0.732289 | 1.048522 | 0.930116 |
| 1000000 | 0.116461 | 0.193253 | 0.169902 |
| 100000000 | 0.011643 | 0.019300 | 0.016973 |

For N=10^8,t=1/2 the selected delta=1/500,R=6, four respective terms are approximately 0.000000694129, 0.000000223052, 0.0116417100 and 0.000000064227. For t=3/4 and 1 the selected delta=1/250,R=6; these are sensor comparisons only, not claims of full conditional accuracy at those sizes. In the weakly interacting N=384 shared-mode example the tested grid still yields only the trivial bound two; do not transfer the separate-slot improvement to shared noise. A sharper multivariate angular damping and threshold comparison is needed for practical small-system simultaneous readings.

Seven regression groups verify general-reveal scalar envelopes, angular alias diagnostics, exact two-coordinate conditional covariance by finite sum, scalar refinement, radial integral arithmetic, joint reference bounds and rejection cases. Floating checks are diagnostics, not proofs of analytic inequalities. No independent mathematical certification. Next: exploit joint angular damping or direct quantizer geometry to reduce the shared jitter crossing cost at finite N; separately improve strong-interaction interval gaps, actual-decision transport and low-temperature bilayer dynamic phase closure.
