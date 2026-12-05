# CSM-G2-WP42 — rotational quadrature geometry and compact spectral smoothing

Internal analytical candidate, not independent certification, originality adjudication or G3 promotion. WP41 research #4024 merged 20dc9e74b29cdca49e998f887dc137c2fa1e636b and public #4025 merged 7d5e8f856b2fadba21a517295146325fed2c72fe; live heading and figure verified. Base e70e06285d0267fe5600341263988b83474282ed. Stationary even half-filled ring, reveal t in (0,1], scalar or simultaneous first-class quadrature pair at a deterministic occasion. Use the exact WP40–41 sensor, centered conditional scores, and S bounding the stationary spin covariance operator norm. No arbitrary hidden-path uniformity or general multimode claim.

## 1. A whole frequency disk is one rotated scalar wave

Measure normalized cosine and sine of the same frequency k, 1<=k<N/4, on the same microscopic score vector. The centered noise has independent site contributions with vector weights B_i=sqrt(2/N)(cos theta_i,sin theta_i), theta_i=2 pi k i/N. For any test vector u in R^2 of norm r,

$$
B_i^\top u=r\sqrt{2/N}\cos(\theta_i-\varphi).
$$

This is an exact rotational identity, for every angle phi, not an assumption of rotational invariance of the finite law. With M=N/gcd(N,k)>=32, discrete trigonometric orthogonality (all nonconstant harmonics of degree <=6 vanish on the orbit) gives

$$
\sum_i (B_i^\top u)^2=r^2,\quad
\sum_i (B_i^\top u)^4=3r^4/(2N),\quad
\sum_i (B_i^\top u)^6=5r^6/(2N^2).
$$

The same formulas hold for a single normalized real wave. They improve the generic WP41 fourth/sixth moment bounds.

The half-reveal small-argument WP40 log-magnitude bound 3x^4/80 and phase bound |x|^3/63 hold for |x|<=1. For general t, WP41 gives v x^4/2 and |x|^3/6 for |x|<=1/2, v=t-t^2/9. Let U^2=N/2 at half reveal, N/8 otherwise. For r<=U every scalar argument is within the appropriate region. Write the conditional CF as a positive magnitude h times exp(i theta) and the Gaussian CF as a positive magnitude g. Exactly

$$
|he^{i\theta}-g|^2=(h-g)^2+2hg(1-\cos\theta)
\le (h-g)^2+hg\theta^2 .
$$

Thus no factor of two is needed for combining magnitude and phase errors. Both magnitudes are bounded by exp(-a r^2/2), where a=2/5 at half reveal and 2v/3 otherwise. The mean-value inequality bounds their difference by exp(-a r^2/2) A r^4/N, with A=9/160 at half reveal and 3v/4 otherwise. Stationary mean-zero spins and the covariance bound give E theta^2 <= S B2 r^6/N^2, with B2=5/(2*63^2) at half reveal and 5/72 otherwise. Therefore

$$
\mathbb E_X|\phi_{C|X}(u)-e^{-vr^2/2}|^2
\le e^{-a r^2}(A^2 r^8+S B2 r^6)/N^2.
$$

This is a joint conditional discrepancy estimate averaged in equilibrium. The phase signs can depend on the hidden configuration.

## 2. Stronger uniform damping throughout a disk

WP41's analytic alias bound holds for any shifted orbit of length M>=32 and angular amplitude A0<=M/3. For A0>=pi/2 it gives mean sin^2(A0 cos theta)>=7/33-1/100. Strengthen the small-angular interval as follows. If 1/2<=A0<=1, then |sin z|>=(5/6)|z| for |z|<=1, by sin z>=z-z^3/6. The discrete mean is at least 25 A0^2/72>=25/288. For 1<=A0<=pi/2, use sin^2 z>=4z^2/pi^2 to obtain mean >=2/pi^2. All three lower bounds exceed 25/288. At half reveal A0=r/sqrt(2N); the modulus bound of WP40 has exponent (17/18)N times this mean, which is at least N/13. For general t use A0=r sqrt(2/N) and WP41's exponent (v/2)N times the mean, at least vN/24. The Gaussian modulus at r=U is also at most the resulting exponential. Denote E=N/13 at half reveal and E=vN/24 otherwise. Uniformly in hidden state and direction, both CF moduli are <=exp(-E) on U<=r<=T, where T=sqrt(2N) M/3 at half reveal and sqrt(N/2) M/3 otherwise.

The strengthened scalar CDF upper uses exactly the WP41 Esseen comparison, but with exact wave moments and the stronger tail. At half reveal the low term is (15/32+4 sqrt(S)/45)/N: use 2/pi<2/3, the two integrals 25/2 and 5 sqrt(5pi)/4<21/4, and sqrt(5/2)<8/5 for the phase coefficient. For general t set a0=v/3: the low term is [v/(4a0^2)+4 sqrt(S)/(45 a0^(3/2))]/N using the same Gaussian integral bounds as WP41. The tail is (4/3) exp(-E) log(2M/3); smoothing is 5/T at half reveal and 4/(sqrt(v)T) otherwise. Take the minimum with all applicable preceding bounds; call this D_j for each of the two scalar marginals (the uniform phase bound makes their budgets equal here). Threshold conventions and left limits are covered as in WP40. All scalar results retain equilibrium averaging.

## 3. Compact Fourier support instead of wide Gaussian jitter

Use an independent real random variable J with density

$$
K(x)=\frac{3}{8\pi}\left(\frac{\sin(x/4)}{x/4}\right)^4,
$$

with the value at zero by continuity. This is a positive probability density. For completeness, put y=x/4: integral sinc^4(y) dy=2pi/3 by Plancherel applied to the convolution of two uniform densities on [-1,1] (the triangular density). The second-moment integral of sin^4(y)/y^2 is pi/2, from sin^4(y)=(1-cos(2y))/2-(1-cos(4y))/8 and integral (1-cos(by))/y^2 dy=pi|b|; the latter follows from Plancherel for an interval indicator. Hence E J^2=12 and E|J|<=sqrt(12)<7/2. Its characteristic function is supported on [-1,1]: sinc^4(x/4) is the characteristic function of the sum of four independent uniforms on [-1/4,1/4], whose density has that support, and Fourier inversion gives the claim. All integrals here are over the real line. No imported smoothing theorem beyond the previous scalar Esseen inequality and standard Fourier identities.

Let T0=T/sqrt(2). Add independent copies of J/T0 in each coordinate to both conditional noise laws. The product characteristic function of this proof-device jitter vanishes outside [-T0,T0]^2, a square inside the damped frequency disk. On the low ball discard its modulus, which is at most one. Outside the low ball but inside the square use the uniform bound 2exp(-E) on the CF difference. By Plancherel and Tonelli the squared L2 density difference averaged over stationary spins is bounded by L+H, where

$$
L=(A^2 I_{2,4}(a)+S B2 I_{2,3}(a))/N^2,\qquad
H=4T_0^2 e^{-2E}/\pi^2,\qquad
I_{2,j}(a)=j!/(4\pi a^{j+1}).
$$

The area of the frequency square is 4T0^2; the squared difference bound is 4 exp(-2E) and the Plancherel factor is (2pi)^-2. The low radial moments include that factor. No uncontrolled Fourier tail beyond the square remains. The original discrete observation law is not being compared in continuous TV.

For a centered comparison cube [-R,R]^2, Cauchy–Schwarz and Jensen bound expected density L1 discrepancy inside by 2R sqrt(L+H). For 0<r0<R, each smoothed coordinate leaves the cube only if the original coordinate exceeds R-r0 in magnitude or the independent jitter exceeds r0. WP41's conditional Hoeffding bound is 2exp[-(R-r0)^2/2] for the centered microscopic coordinate, valid for the Gaussian reference also since v<=1. The second moment of the jitter gives probability <=12/(T0^2 r0^2) by Markov. Sum over two coordinates and two distributions. This costs 8exp[-(R-r0)^2/2]+48/(T0^2 r0^2). All density comparisons remain valid after translating by the common hidden mean.

## 4. Compare the actual quantized words

Each coordinate has b_j finite cuts, b=b_1+b_2, with arbitrary endpoint convention and unbounded outer bins. For any fixed displacement, crossing a cut confines the original coordinate to an interval of length at most the displacement magnitude (including possible endpoint atoms). The Gaussian conditional marginal density is bounded by 1/sqrt(2pi v)<=1/(2sqrt(v)). The actual microscopic interval probability has the extra term 2 times its conditional CDF discrepancy. Average over the displacement and spin configuration, then union bound and multiply by two for signed tests bounded by one. Removing the jitter from both laws costs <=7b/(sqrt(v) T0)+4 sum_j b_j D_j. The jitter is independent of both laws, not additional physical measurement noise.

Consequently the expected conditional signed-measure error on the joint quantized pair is at most

$$
\eta_{\rm pair}\le\min\left(2,\,
2R\sqrt{L+H}
+8e^{-(R-r_0)^2/2}+\frac{48}{T_0^2r_0^2}
+\frac{7b}{\sqrt v T_0}+4\sum_j b_jD_j\right).
$$

Retain the minimum with the WP41 Gaussian-jitter and WP36 general sensor bounds. If b=0 the observation is constant and the error zero. The conditional measure comparison is valid for arbitrary bounded hidden-dependent word tests and thus for multiplication by any bounded hidden target. The full posterior mean error follows by WP36: if this is the only measurement occasion and Tf,T1 bound the two transport discrepancies, use min(2,2 eta_pair+Tf+T1). For multiple deterministic occasions add their expected sensor budgets, by conditional product telescoping. This is not a uniform conditional sensor cost usable in the adaptive actual-path maximum of WP38.

At fixed t,k,b and bounded S, T0 is of order N^(3/2), and H decays exponentially times a polynomial. Set r0=1/4 and R=r0+sqrt(6 log N). The outside probability term is O(N^-3), the cube L1 term O(sqrt(log N)/N), crossings O(N^-3/2), and the marginal discrepancy terms O(N^-1). Thus eta_pair=O(sqrt(log N)/N) for this specific same-frequency pair, improving WP41's generic fixed-dimensional O(sqrt(log N/N)). This does not cover multiple distinct frequencies simultaneously, short angular orbits, or t varying toward zero. At finite short orbit use WP41 and WP36. The method reduces but does not eliminate artificial smoothing; it never requires Gaussian jitter with variance large enough to suppress all high frequencies.

## 5. Numerical reference

The rational implementation reuses WP41 radial moment bounds with pi>3, WP40 exponential/log upper enclosures, and outward square roots. T0^2 is exact N M^2/9 at half reveal and N M^2/36 otherwise. Evaluate R in {3,4,5,6,7,8}, r0 in {1/8,1/4,1/2,1}. Any pair of admissible parameters gives a valid upper bound. WP41 comparison grid uses delta=x/y for x in {1,2,4,8}, y in {1,10,100,1000}, R in {4,6,8}, including the WP36 bound at each width. This is a fixed grid, not a global optimization.

Use the same weak interaction lambda=(101/100)^2, half reveal, first sine/cosine binary cuts at zero and second cosine target as WP39. **Both modes now come from a single shared microscopic occasion**, instead of the two distinct occasions used in WP39–41's scalar prediction example. The existing WP39 transport upper bounds apply at coincident deterministic endpoints (they are uniform in the times), with the same independent-coordinate Gaussian reference sensor. The complete certificate therefore uses two times the shared slot cost, not four times a separate scalar slot cost. Compare to WP41's vacuous shared bound on the stated grid, not its separate-slot 0.068528 full bound.

| N | WP41 shared sensor upper | WP42 shared sensor upper | WP42 shared full mean upper |
|---:|---:|---:|---:|
| 96 | 2 | 1.356530 | 2 |
| 192 | 2 | 0.122060 | 0.301770 |
| 384 | 2 | 0.052918 | 0.146371 |

The complete bound uses the earlier outward-rounded Tf,T1 values, with the final cap at two. At N384 S is approximately 2.0094564963, R=5 and r0=1/4. The four shared certificate contributions are approximately 0.020877266 (inside density), 0.000250477 (outside), 0.008122305 (jitter crossing), 0.023667096 (microscopic CDF correction). The transport total 0.040536 is unchanged. The prior scalar-only WP41 full upper 0.068528 is not a direct comparison for the shared experiment. The new scalar signed slot bound at N384 is 0.005917 (WP41 0.006998); two separate slots would instead give mean upper 0.064204. All displays are outward-rounded upper certificates, not measured errors or simulations. The shared bound is nonvacuous, not a high-accuracy guarantee.

For uniform canonical equilibrium S=2, the corresponding shared first sine/cosine sensor-only certificates are:

| N | t=1/2 | t=3/4 | t=1 |
|---:|---:|---:|---:|
| 10000 | 0.001496 | 0.009151 | 0.006522 |
| 1000000 | 0.000014968 | 0.000099404 | 0.000069975 |
| 100000000 | 0.000000162 | 0.000001094 | 0.000000766 |

These symbolic-size evaluations use S=2 exactly, not canonical enumeration. They are much smaller than WP41's general jitter bounds but for the special quadrature pair only.

Seven scoped regression groups check rotational moments, angular damping diagnostics, complex squared-error identity, kernel moment quadrature, scalar improvement, exact-rational 384-site shared reference, and invalid inputs. Numerical tests of trigonometry and kernel integrals are diagnostics of analytical identities, not proofs. Local execution is not independent certification. Next: extend the frequency-disk damping to multiple distinct harmonics or direct rectangle comparisons, and optimize the remaining inside-density and marginal costs. Strong-interaction interval, realized adaptive transport and bilayer dynamic phase obligations remain distinct.
