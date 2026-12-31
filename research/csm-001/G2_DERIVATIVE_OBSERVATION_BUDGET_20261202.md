# CSM-G2-WP35: dimension-sensitive observation capacity without a Fourier product penalty

Status: conditional analytical candidate, not independent certification or novelty adjudication. WP34 #3936 merged at c080aee4ab2cddc795a05f2581c55117b2511d07. Inherit the WP26 canonical estimates, WP27–28 bracket and reversible fluctuation calculus, WP33 nested inverse-energy bound, and WP34 conditional sensor replacement. No G3 promotion or dynamic bilayer phase claim.

## 1. A transport estimate in derivative norms

Use the stationary half-filled canonical ring of WP33 with fixed interaction factor lambda>0. Take d scalar hidden Fourier endpoints at arbitrary deterministic times, allowing repetitions, with frequencies between 1 and K<N/4. Write P for their law and Q for the stationary continuum-rate OU law. For a bounded C^3 test F on the endpoint vector, let B_p be the maximum sup norm of any ordered p-fold coordinate partial derivative, p=1,2,3. No Fourier representing measure is assumed.

We claim, with a constant depending only on lambda,

$$
|P(F)-Q(F)|\le C_\lambda\left[
B_1 d K N^{-1/2}+B_2 d^2(N^{-1/2}+K^2/N^2)
+B_3 d^3 K N^{-3/2}\right].
$$

The key is to compare martingale increments acting on a bounded smooth test instead of separately comparing every Fourier exponential and integrating absolute coefficients.

### Removing initial and nonlinear drift terms

Index endpoints by alpha, with time s_alpha and mode j_alpha. By stationarity start the microscopic process at time -T, before all endpoints (shift the earliest endpoint to zero). Set A_j=2N^2 omega_j D, the discrete OU rates of WP28. These satisfy c k_j^2 <= A_j <= C k_j^2. Variation of constants writes each endpoint as its exponentially attenuated initial value, a deterministic-kernel martingale integral, and the nonlinear drift remainder. WP33 and the WP28 exponential-weight inverse-energy estimate bound the remainder in L2 by C k_j/sqrt(N), uniformly in elapsed time. The initial L2 norm is <=C by WP27. Therefore replacing the endpoint vector by the martingale integral vector costs at most

$$
C B_1 d\,(e^{-cT}+K/\sqrt N).
$$

This uses the coordinatewise mean-value inequality and does not require joint independence of drift errors.

### Martingale comparison for the entire endpoint vector

On the interval from -T to the latest endpoint set h_alpha(u)=exp(-A_j(s_alpha-u)) for u<=s_alpha and zero otherwise. The vector martingale I has increments h_alpha dM_j. For each alpha,

$$
\|k_j h_\alpha\|_{L^2(du)}\le C,
\qquad |h_\alpha|\le1.
$$

Its predictable bracket density H has entries h_alpha h_beta Gamma_{j_alpha,j_beta}. The deterministic Gaussian comparator has density H0 with entries h_alpha h_beta 2 chi A_j delta_{j_alpha,j_beta}. These matrices are positive semidefinite, including for repeated modes/endpoints. By WP28 the integrated expected absolute discrepancy of every entry is <=C N^(-1/2), using Cauchy–Schwarz on the weighted kernels. Also, directly from the rate bound and discrete Fourier gradients, the sum of jump rates times |Delta I_alpha Delta I_beta|, integrated over time, is <=C. Here the sum is over the finite microscopic transition rates on diffusive time. Every coordinate jump has magnitude <=C K N^(-3/2). Consequently for every triple the time integral of the sum of rates times |Delta I_alpha Delta I_beta Delta I_gamma| is <=C K N^(-3/2), pathwise.

For terminal time b, form the backward Gaussian convolution

$$
U(u,z)=\mathbb E F\left(z+G_{u,b}\right),\qquad
G_{u,b}\sim\mathcal N\left(0,\int_u^b H_0(w)\,dw\right).
$$

Its coordinate derivatives through order three are bounded by B_p, because Gaussian convolution is averaging. Between the finitely many endpoint times it obeys the backward heat equation with coefficient H0; this follows by Gaussian convolution and the second-order Taylor formula, also for degenerate covariance. Apply the compensated jump formula to U(u,I(u)). The first-order martingale term has zero expectation; the second-order drift combines with the backward equation into half the entrywise sum of (H-H0) times second derivatives. Taylor's integral remainder in the jump vector is bounded by B_3/6 times the sum of all ordered absolute triple products. All bounds are integrable by the preceding estimates. Integrating between endpoints and summing gives

$$
|\mathbb E F(I(b))-\mathbb E F(G_{-T,b})|
\le C_\lambda\left(B_2 d^2 N^{-1/2}
+B_3 d^3 K N^{-3/2}\right).
$$

The endpoints of the time pieces do not add jumps: U is continuous in time, and the underlying finite-rate process almost surely has no jump at a specified deterministic time. The argument applies to complex tests by components, although only real tests are needed here.

For each fixed finite N,d,K and time list, take T to infinity. The deterministic Gaussian covariance converges to the stationary discrete OU covariance; bounded continuity of F suffices. The initial term vanishes and all error constants are independent of T. This ordering of limits does not invoke a uniform convergence assertion for a growing-dimensional sequence.

The covariance difference between stationary discrete and continuum OU is bounded entrywise by C K^2/N^2 (WP28). For two centered Gaussians with covariance matrices C0,C1, interpolate linearly between covariances. The derivative of the expectation is half the sum of (C1-C0) entries times expected second coordinate derivatives. This follows from Gaussian integration by parts for positive definite covariances and by adding an independent small Gaussian then passing to the limit for singular covariances. Thus changing rates costs <=C B_2 d^2 K^2/N^2. Combining establishes the asserted estimate.

## 2. Application to actual bins

Use the WP34 sensor channel with fixed reveal probability t>0, a=2t/3 and v=t-t^2/9. Let m<=d of the endpoint coordinates be measured, each in a finite interval I_j of arbitrary length and location (distinct modes within an occasion, independent reading occasions). Repeat endpoint coordinates in the vector if a target and a measurement use the same hidden mode/time. Let f be a bounded C^3 function of the target coordinates, |f|<=1 and all ordered coordinate partials through order three bounded by B>=1.

Conditional Gaussian sensor replacement gives a product of one-coordinate likelihoods g_j(y)=P(ay+xi in I_j), xi~N(0,v). For every interval, 0<=g_j<=1. Differentiating the Gaussian convolution and applying Cauchy–Schwarz to the first three Gaussian Hermite polynomials gives

$$
\|g_j^{(p)}\|_\infty\le (a/\sqrt v)^p\sqrt{p!},\qquad p=1,2,3.
$$

Indeed the derivative of the Gaussian density equals its density times a scaled Hermite polynomial, with squared Gaussian norm p! (direct normal moments suffice for p<=3). These estimates do not depend on bin length or location. Because the product has one factor per separate measurement coordinate and f uses the separate target coordinates, every ordered p-fold partial derivative of f times the product is bounded by B C_t^p with C_t=max(1,sqrt(6) a/sqrt(v)). The same is true for evidence alone with f=1. Repeated physical endpoints cause no difficulty because their joint distribution, not their representation coordinates, is degenerate.

WP34's conditional sensor replacement error, independent of interval length, is eta<=min(1,(1000+8/sqrt(2 pi v)) m^(3/2) N^(-1/8)) for m>=1, and zero for m=0. Multiplying by |f|<=1 preserves the error. Put

$$
e=\eta+C_{\lambda,t}B\left[dKN^{-1/2}
+d^2(N^{-1/2}+K^2/N^2)+d^3KN^{-3/2}\right].
$$

Both numerator and evidence errors are <=e. If Q(E)>=epsilon>e, microscopic evidence is positive and the conditional error is <=min(2,2e/epsilon). The exponential Fourier product factor from WP34 has disappeared. This estimate is not a calibrated finite-size error.

## 3. Intrinsic evidence cost and a polynomial observation family

Even under the OU comparator, a fixed upper bound 2L on every bin width implies

$$
q=Q(E)\le \rho^m,\qquad
\rho=\Pr(|Z|\le L/\sqrt v)<1,
$$

where Z is standard normal. Indeed a Gaussian's probability in an interval of fixed length is maximized when centered at its mean; this follows by differentiating with respect to the interval center. Conditional on the full hidden vector, the independent sensor factors are each at most rho. Thus an evidence floor q>=N^(-b), b>0, forces m<=b log(N)/log(1/rho). This is an intrinsic restriction of fixed-width noisy rectangles, not a transport proof artifact. It does not prohibit other event classes, relative-error estimates, or polynomially many observations with expanding widths.

In contrast, with arbitrary widths the derivative estimate has no length penalty. A sufficient budget is d,K<=C N^(1/16) and epsilon>=N^(-1/64), with fixed bounded target derivatives. The sensor error divided by epsilon is O(N^(-1/64)); the leading drift and bracket contributions divided by epsilon are O(N^(-23/64)); the continuum-rate and cubic terms decay faster. All constants are fixed in the stated model. This is sufficient, not optimal.

A concrete nonempty polynomial family: lambda=1, reveal probability t=1/2; measure distinct first m=floor(N^(1/16)) cosine coordinates at one time, with K=m, and predict one smooth bounded hidden-mode test, for example cos(y) on the first mode (hence d=m+1). At all sufficiently large N, the permitted mode condition holds. Every OU observation has variance a^2 chi+v=1/2. Choose symmetric bins with half-width L_m=sqrt(log(4m)). The Gaussian Chernoff tail bound gives P(|O_j|>L_m)<=2 exp(-L_m^2)=1/(2m). A union bound gives q>=1/2, without needing hidden independence. Therefore the conditional prediction discrepancy tends to zero for this actual microscopic readout family, whose observation count grows as a power of N. The broader bins are crucial; this is not a claim of polynomial capacity for fixed precision and a polynomial evidence floor. The example does not certify a nontrivial conditional information gain as m grows; some broad-bin events may be weakly informative.

## 4. Replay and debt

The finite fixtures verify the exact integrated kernel overlap (including unequal rates and endpoint offsets), a uniform pair/triple moment envelope, the small Gaussian Hermite moment identities, the polynomial budget arithmetic and the fixed-width versus expanding-width evidence bounds. These are reference tests, not a replay of the interacting-ring limit. All asymptotic transport inputs remain conditional on the earlier CSM canonical estimates. No finite calibrated tolerance, total-variation convergence, adaptive histories, general rare-event relative-error estimate, originality or MATHCERT is claimed. Next: seek relative sensor and transport errors at small evidence; alternatively quantify within-component dynamics of the distinct conservative bilayer. Static phase and dynamic ring models have not been unified.
