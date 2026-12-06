# CSM-G2-WP44 — distinct harmonic angular damping and finite shared observations

Internal analytical candidate; no independent certification, originality adjudication or G3 promotion. WP42 research #4033 merged bd76e3c92f15faa0e2b465d77a8cee7eb0a79a2a and public #4035 merged f3e04b5dc9894116a391ba9d9e658527194128fb; live verified. Base 4d47fffa1b47c3dcec489aad9c9cec529c416d9d. WP43 #4039 is a separate adaptive-transport lane; this package does not modify or supersede it. Adopt WP40–42 stationary even half-filled ring, reveal t in (0,1], and deterministic shared microscopic reading of p distinct normalized real Fourier coordinates (positive frequencies less than N/4), with S a bound on stationary spin covariance operator norm. Distinct coordinates may be sine and cosine of one frequency or belong to different frequencies. All new sensor guarantees are equilibrium averages of conditional signed-law discrepancies.

## 1. A polynomial replaces the rotated wave

For a unit direction u in R^p, let

$$
f(\theta)=\sqrt2\sum_{j=1}^p u_j h_j(\ell_j\theta),
$$

where h_j is sine or cosine, d=gcd(N,k_1,...,k_p), M=N/d and ell_j=k_j/d. Set K=max ell_j and D=(2 sum_j ell_j^2)^(1/2). Then f is a real periodic trigonometric polynomial with continuous mean zero, mean square one, sup norm <=sqrt(2p), and derivative sup norm <=D by Cauchy–Schwarz. The actual site weights in a Fourier test vector of norm r are r f(2 pi i/M)/sqrt(N), with each orbit site repeated d times. Since 4K<M, the discrete mean square is exactly one and the continuous/discrete fourth moments agree. Generic fourth and sixth moment upper bounds are Q=2p and 2pQ, respectively, from the sup norm and mean square.

For the special case p=2 with distinct frequencies and neither three times the other, cubic-linear products have zero circular mean, and the squared-wave cross moment is exactly one (use trigonometric product identities and the distinct frequencies). Writing u=(u_1,u_2), the fourth moment is

$$
\frac32(u_1^4+u_2^4)+6u_1^2u_2^2
=\frac32+3u_1^2u_2^2\le\frac94.
$$

Thus Q=9/4 is valid in this nonresonant case. The sixth moment is bounded by 2pQ=9, without asserting the absence of sixth-order resonances. If the frequencies are in ratio 3:1 or p is larger, retain the generic moment bound. None of these statements treats the shared microscopic noise coordinates as independent.

## 2. Continuous angular damping from the range

Let a0 be a nonnegative angular amplitude (not the decay constant below). The zero mean and unit mean square imply that the range of f has length at least two: if m<=f<=b, averaging (f-m)(b-f)>=0 gives -mb>=1 and then b-m>=2. There are two arcs from a minimum to a maximum around the circle. On either arc, for the nonnegative function sin^2(a0 f), its integral is at least 1/(a0 D) times the integral of sin^2 over the interval [a0 m,a0 b]. Indeed multiply the integrand by |a0 f'|/(a0 D)<=1, then apply the fundamental theorem to an antiderivative and the triangle inequality. Therefore for a0>0,

$$
\frac1{2\pi}\int_0^{2\pi}\sin^2(a_0 f(\theta))\,d\theta
\ge\frac{a_0-|\sin(2a_0)|/2}{\pi a_0 D}.
$$

The numerator is the minimum integral over a length-2a0 interval; any larger interval contains such a subinterval. For a0<=1 the numerator equals the integral over [-a0,a0] and is >=25 a0^3/54, using |sin z|>=5|z|/6 for |z|<=1. For a0>=1 the numerator is >=a0-1/2>=a0/2. Thus for a0>=1/sqrt(2p) the continuous average is at least 25/(108p pi D). The discrete average in the remaining small-amplitude range 1/sqrt(8p)<=a0<=1/sqrt(2p) is >=25/(288p) by the same small sine inequality and exact discrete mean square one.

In the special nonresonant p=2 case use a stronger transition. The global inequality sin^2 z>=z^2-z^4/3 follows from the Taylor bound cos x<=1-x^2/2+x^4/24 (integrating 1-cos x>=0 four times, or the Taylor integral remainder). For 1/4<=a0<=1, the discrete mean is >=a0^2-3a0^4/4>=61/1024 by concavity in a0^2 and checking the endpoints. For a0>=1 the continuous mean is >=1/(2 pi D). This avoids charging the entire orbit the small-amplitude bound appropriate to many harmonics.

## 3. Analytic aliasing transfers the angular lower bound to the finite ring

The entire periodic function F(theta)=sin^2(a0 f(theta)) has nonzero Fourier coefficients bounded by (1/2)exp(2 a0 sqrt(2p) sinh(1)-|n|/K), by contour shift of height 1/K. Indeed |Im f(theta+i/K)|<=sqrt(2p) sinh(1) by Cauchy–Schwarz and ell_j<=K, and the same holds for the negative shift. Periodicity cancels the vertical sides, and |cos z|<=exp(|Im z|). Absolute convergence justifies summing aliased coefficients. The discrete orbit average differs from the continuous one by at most

$$
\epsilon_{\rm alias}
=\frac{\exp[-2M/(5K)]}{1-\exp[-M/K]},
\qquad a_0\le A_{\max}=\frac{M}{4K\sqrt{2p}},
$$

since sinh(1)<6/5. The calculation uses upper rational enclosures for this expression. With pi<22/7, a sufficient uniform discrete mean lower c_* is the minimum of the applicable small-amplitude bound and the continuous large-amplitude bound minus epsilon_alias. For the general case use 175/(2376 p D) and 25/(288p); for the special case use 7/(44D) and 61/1024. Require c_*>0 and A_max>=1/sqrt(8p); otherwise no new disk certificate is returned. This explicitly controls aliases rather than presuming a nonresonant orbit at arbitrary frequencies.

At half reveal, WP40's modulus bound uses a0=r/(2sqrt N). At general reveal, WP41 uses a0=r/sqrt N. In the annulus U<=r<=T put

$$
\begin{array}{c|cc}
 &t=1/2&\text{general }t\\
U^2&N/(2p)&N/(8p)\\
T&2\sqrt N A_{\max}&\sqrt N A_{\max}\\
E&\min(17Nc_*/18,vN/(4p))&\min(vNc_*/2,vN/(16p)).
\end{array}
$$

Here v=t-t^2/9. Both the conditional microscopic CF modulus and the Gaussian CF modulus are <=exp(-E) on that annulus, the second entry of each minimum controlling the Gaussian at the inner radius. The bound is uniform in direction and hidden configuration. At fixed finite mode list p,K and t, M/K=N/max k_j grows linearly with N, and c_* is eventually bounded away from zero. The frequency disk radius grows as N^(3/2). This does not rule out recurrences outside it or give a uniform growing-bandwidth result.

## 4. Low frequencies, compact support, and actual bins

For r<=U apply the WP40–41 log-magnitude and phase envelopes sitewise, with the exact squared magnitude/phase decomposition of WP42. Let a=2/5, A=3Q/80, B2=2pQ/63^2 for half reveal, and a=2v/3, A=vQ/2, B2=2pQ/36 for general reveal. The fourth and sixth moment bounds from section 1 yield

$$
\mathbb E_X|\phi_{C|X}(u)-e^{-v r^2/2}|^2
\le e^{-a r^2}(A^2r^8+S B2 r^6)/N^2 .
$$

For phase, use the spin covariance quadratic form, not absolute summation of signed phases. The finite Gaussian comparator covariance is vI by Fourier orthogonality; the conditional microscopic coordinates need not be independent.

Use WP42's positive sinc^4 probability kernel with CF supported in [-1,1], variance 12 and E|J|<=7/2, independently in p coordinates scaled by 1/T0, where T0=q T/sqrt(p), 0<q<=1 and sqrt(p)T0>=U. The frequency cube lies inside the controlled ball. Its entire complement is removed by compact Fourier support. By Plancherel, Tonelli, and the radial Gaussian moments I_(p,j)(a) of WP41,

$$
L=\frac{A^2 I_{p,4}(a)+S B2 I_{p,3}(a)}{N^2},
\qquad H=4(T_0/\pi)^p e^{-2E}
$$

bound the equilibrium-averaged squared smoothed density discrepancy. The coefficient of H is the frequency cube volume times the squared-CF bound and Fourier normalization. The original microscopic law is discrete; we do not claim continuous TV convergence of that law.

On a comparison cube [-R,R]^p, apply Cauchy–Schwarz and Jensen. Outside, use the conditional Hoeffding bound for the centered original coordinate, Gaussian reference tail, and Markov for the scaled kernel second moment. For 0<r0<R, b_j finite cuts in coordinate j and b=sum b_j, removal of jitter by actual threshold crossings as in WP42 gives the signed-law upper

$$
\eta\le\min\left(2,\,
(2R)^{p/2}\sqrt{L+H}
+4p e^{-(R-r_0)^2/2}+\frac{24p}{T_0^2r_0^2}
+\frac{7b}{\sqrt v T_0}+4\sum_j b_j D_j\right).
$$

Here D_j is the minimum of valid scalar expected conditional CDF certificates from WP42 and earlier. It includes atoms/left limits by continuity of the Gaussian CDF. Any admissible parameters give an upper bound; compare with WP41 and, where applicable, WP42. Zero cuts give zero signed discrepancy. The proof is a bound on the conditional signed norm averaged over equilibrium, so arbitrary bounded hidden-dependent tests of the quantized word are allowed, including a bounded hidden target. Fixed deterministic occasions add by conditional product telescoping. A uniform adaptive actual-path maximum cannot substitute these averaged costs without further work; WP43 is separate.

For fixed mode list, t, cuts, bounded S, q=1, r0=1/4 and R=r0+sqrt(6 log N), T0 grows as N^(3/2), E grows linearly, and L=O(N^-2). The density term is O((log N)^(p/4)/N), outside mass O(N^-3), kernel crossings O(N^-3/2), scalar corrections O(N^-1). Hence

$$
\eta=O((\log N)^{p/4}/N)
$$

for every fixed finite set of distinct normalized real modes, including different frequencies and resonances. This is not a dimension-uniform statement. The constants and density conversion can become poor with many coordinates or high frequencies. The proof uses a frequency-region certificate rather than an assumption of joint rotational invariance.

## 5. Rational reference and finite prediction

The implementation uses pi>3 in the radial moments and H, pi<22/7 in the damping constant, outward rational square-root enclosures, and WP40's rational exponential upper. Geometry, scalar CDF corrections and radial integrals are evaluated once per grid, the remaining spectral terms once per width. The initial implementation replay passed the seven regression groups but timed out before the numerical table; caching common exact expressions reduced the regression execution from 38.790 seconds to 0.997 seconds on the recorded CHAD runs. It changes no mathematical formula. Grid R in {3,4,5,6,7,8}, r0 in {1/8,1/4,1/2,1}, q in {1/8,1/4,1/2,1}; select the smallest valid upper, not a global optimum. The code returns None for unavailable geometry; the previous general bound remains available. Exact spin covariance via WP40 pinned integer path transfer, with no full sector enumeration.

Use weak interaction lambda=(101/100)^2, half reveal, first and second cosine on the same microscopic reading, one binary cut at zero each. These are distinct frequencies, not WP42's quadrature pair. Upper-rounded signed sensor certificates:

| N | WP44 sensor upper |
|---:|---:|
| 96 | 2 |
| 192 | 0.374429 |
| 384 | 0.092436 |
| 768 | 0.039192 |

At N384 the earlier WP41 joint certificate on the comparison grid (delta=x/y for x=1,2,4,8, y=1,10,100,1000, R=4,6,8) is still 2. S is approximately 2.0094564963, E approximately 18.245384, and the selected R=5,r0=1/2,q=1. The respective costs inside density, outside mass, displacement crossings and microscopic marginal correction are approximately 0.0316756753, 0.0008236004, 0.0306311268, 0.0293052818. The sensor sum is about 0.0924356844. This is not observed error.

For the full finite prediction example, retain that simultaneous observation and predict f=cos(Y_(1,s)) at any deterministic target time. Recompute WP37 coordinate-specific bracket and Hermite derivative budgets with WP39 inverse-energy hierarchy for the mode list [(1,c),(2,c),(1,s)], first two measured. The finite-rate mean-matched OU comparator has the same common Gaussian readout shift and independent Gaussian noise coordinates. The inherited transport certificate is uniform in these deterministic times and permits the simultaneous measured endpoints. At N384 the computed numerator and evidence transport upper values are 0.0303448892295 and 0.0100797673070 approximately, respectively. Applying the WP36 actual-law posterior inequality with the shared sensor charged once in each signed comparison gives

$$
\mathbb E_P|m_P-m_Q|\le \min(2,2\eta+T_f+T_1)\le 0.225297.
$$

This is a different experiment from WP42 (whose target was second cosine); the transport terms were recomputed rather than reused across the changed observation assignment. The earlier WP41 grid gave only the trivial full bound two. The finite upper remains coarse, not a stringent accuracy guarantee. It uses no simulated trajectories.

For uniform canonical equilibrium S=2, sensor-only reference with one cut per coordinate; mode lists [(1,c),(2,c)] and [(1,c),(2,c),(3,s)]:

| N | p | t=1/2 | t=3/4 | t=1 |
|---:|---:|---:|---:|---:|
| 10000 | 2 | 0.002123 | 0.012288 | 0.008697 |
| 10000 | 3 | 0.012478 | 0.342047 | 0.050614 |
| 1000000 | 2 | 0.000020154 | 0.000133035 | 0.000092546 |
| 1000000 | 3 | 0.000149476 | 0.000843065 | 0.000581051 |
| 100000000 | 2 | 0.000000220 | 0.000001483 | 0.000001026 |
| 100000000 | 3 | 0.000001848 | 0.000010142 | 0.000006742 |

These symbolic size evaluations are sensor-only upper bounds, not full interacting-system prediction accuracy or sector simulations. Note the weaker constants for the general three-mode geometry at non-half reveal.

Seven scoped regression groups check geometry, fourth/sixth moment envelopes, angular damping diagnostics, finite interacting sensor reference, general three-mode reference, empty quantizer and invalid inputs. Floating trigonometric diagnostics are not proofs of the inequalities. No independent mathematical attestation. Next: reduce dimensional density conversion and sharpen the actual cut probabilities without smoothing, or turn to integrating adaptive transport and the still separate low-temperature conservative phase dynamics. Strong interaction interval comparisons remain open.
