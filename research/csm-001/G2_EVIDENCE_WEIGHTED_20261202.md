# CSM-G2-WP36 — evidence-weighted posterior accuracy for complete quantized histories

Internal analytical candidate. WP35 #3939 merged 79730f30a76f658f2d848feb0d0e18730e535eef; base 4ee8eb64def27f2b895c1756a86a9d83b7ac8840. Inherit WP26–35 equilibrium and derivative estimates where invoked. No originality adjudication, independent certification, G3 promotion or low-temperature bilayer dynamics claim.

## 1. Change the prediction contract

WP35 established that fixed-width rectangles can have exponentially small evidence even when the approximation of the hidden dynamics is good. Instead of demanding a relative error guarantee on every rectangle, compare the entire distribution of the quantized history. Let Y denote a finite word of bins, P its microscopic joint law with a target f, and Q the Gaussian-sensor OU reference law. Fix |f|<=1. We seek the actual-law expectation of |P(f|Y)-Q(f|Y)|. A history can be rare without making this objective ill conditioned. This is not a uniform relative-error guarantee at a prescribed rare word.

Use the stationary half-filled ring and deterministic endpoint/measurement occasions of WP35, with normalized real Fourier weights, 1<=k<=K<N/4, distinct modes within each occasion. Measure m coordinates total, m_s at occasion s, and retain d endpoints including any target coordinates (duplicate representation coordinates are allowed). On each measured coordinate choose an arbitrary finite partition of the real line by ordered thresholds, with the endpoint assigned to either adjacent interval; singleton cells can be accommodated by two cuts at the same location with opposite conventions. Let b be the total number of cuts, counting multiplicity. The partition includes unbounded end intervals. No bin-width restriction or evidence floor. The channel has a=2t/3 and v=t-t^2/9>0 for fixed reveal probability t. All noise is independent across sites and occasions conditional on the hidden path. The target f is a bounded C^3 function of the hidden target coordinates with bounded ordered coordinate partials. A different extension below handles future quantized readouts as targets.

## 2. A sensor comparison uniform over every function of the word

Let h be any function of the complete word with |h|<=1; write H(o)=h(bin(o)). To compare conditional microscopic and Gaussian sensors, define H^+(o) and H^-(o) as the supremum and infimum of H on the closed sup-norm delta-neighborhood of o. They are measurable because the range and rectangular cells are finite. Average each envelope with independent sums of four uniform variables on [-delta/4,delta/4] in every coordinate, writing G^+,G^-. The smoothing support is [-delta,delta]^m, so G^-<=H<=G^+ everywhere, even at atoms on thresholds. Outside the bands within 2delta of any cut the brackets coincide with H. They are bounded by one in absolute value; the difference is at most two times the sum of the band indicators.

For any ordered coordinate partial of order p<=3, the sup norm of the smoothed envelopes is bounded by (4/delta)^p. Differentiating a uniform averaging kernel in one coordinate is a difference of translates divided by its width; after up to three differentiations a remaining averaging kernel gives continuous derivatives (translation continuity in L1). The third derivative in a direction w is thus bounded by (4/delta)^3 ||w||_1^3.

Condition on the full hidden trajectory. At each occasion the centered microscopic scores have absolute value <=4/3 and variance v, hence third absolute moment <=4v/3. Their Gaussian replacements have third absolute moment <=2v^(3/2) by normal moments and Cauchy-Schwarz. Each scalar score multiplies a weight vector w in the m_s coordinates with entries a_{j,i}/sqrt(N). The orthogonality normalization gives sum_i ||w||_2^2=m_s; Cauchy-Schwarz gives sum_i ||w||_1^2<=m_s^2, and max_i ||w||_1<=sqrt(2)m_s/sqrt(N). Thus sum_{s,i} ||w||_1^3<=sqrt(2) sum_s m_s^3/sqrt(N). Lindeberg replacement through order two cancels constant, linear and quadratic terms by matched moments. The Gaussian replacement noise has independent coordinates, exactly variance v per coordinate by discrete orthogonality, and is independent of the path. Each marginal Gaussian band has probability at most its length times 1/sqrt(2 pi v). Sandwiching yields, for every hidden trajectory and every h,

$$
|\mathbb E_{\rm micro}h-\mathbb E_{\rm G}h|
\le \eta_{\rm all}:=\min\left(2,
\frac{8b\delta}{\sqrt{2\pi v}}+
\frac{C_v\sum_s m_s^3}{\sqrt N\,\delta^3}\right),
\quad C_v=\frac{64\sqrt2}{6}(4v/3+2v^{3/2}).
$$

This is a signed-test (L1) bound, not half-L1 TV. No factor for the number of words appears. If b=0 the sensor discrepancy is zero. Otherwise any delta>0 is allowed; choosing delta proportional to (sum_s m_s^3/(b sqrt N))^(1/4) gives order b^(3/4)(sum_s m_s^3)^(1/4)N^(-1/8) for fixed t. For b=O(m), sum_s m_s^3<=m^3 gives O(m^(3/2)N^(-1/8)). Taking supremum over h is legitimate because all constants are uniform, not because each bin error is summed separately.

### A sharper explicit sensor route for one coordinate per occasion

If every occasion measures only one normalized mode, apply the classical uniform Berry–Esseen inequality to the conditionally independent, not necessarily identically distributed centered scores. Use the general-case constant 0.56, an upper bound verified in I. G. Shevtsova, On the absolute constants in the Berry–Esseen inequality and its structural and nonuniform improvements, Inform. Primen. 7:1 (2013), 124–125, https://www.mathnet.ru/eng/ia252 (abstract gives 0.5583 general-case upper bound). This is an imported classical result, not a new CSM CLT. Let tau_3=E|Z-E Z|^3 for a single score conditional on either occupation; reflection makes it independent of the bit. The third absolute moments of weighted scores sum to at most tau_3 sqrt(2)/sqrt N, and the conditional variance is v. The uniform CDF discrepancy (including left limits since the Gaussian CDF is continuous) is <=0.56 sqrt(2) tau_3/(v^(3/2) sqrt N). Any bounded bin test is its first cell value plus a sum of at most b_s jumps, each of magnitude <=2, times threshold indicators. The conditional sensor noises at separate occasions are independent, so telescoping their product distributions gives

$$
\eta_{\rm single}\le \min\left(2,\frac{1.12\sqrt2\,b\,\tau_3}{v^{3/2}\sqrt N}\right).
$$

This holds for arbitrary bounded word tests and all hidden shifts. It does not apply to multiple Fourier coordinates sharing one microscopic reading occasion. Use the minimum of valid bounds. At t=1/2, v=17/36 and tau_3=149/324.

## 3. Transport for an arbitrary quantized-word test

With the Gaussian sensor fixed, let g(y)=E[h(bin(ay+xi))] for the entire measured vector and independent N(0,v) noises. Unlike WP35's rectangle product, h is now arbitrary and g need not factor. Differentiate the product Gaussian density, not h. For any ordered p-fold partial (p<=3), Hermite polynomials appear with multiplicities n_j summing to p. Independence and Cauchy-Schwarz give L1 norm at most (a/sqrt v)^p sqrt(product_j n_j!)<= (a/sqrt v)^p sqrt(p!). Define H_p by this last bound, H_0=1. Thus sup norm of every derivative is bounded independently of the number and shape of bins.

For f on separate target coordinates, put B_0=1 and let B_p bound its p-fold ordered partials. Any mixed partial of f g has bound D_p=max_{0<=r<=p} B_{p-r} H_r: there is no product-rule combinatorial cost across disjoint representation coordinates. For evidence alone take f=1, omit unused target coordinates. Apply WP35 to f g. Conditional sensor replacement after multiplication by the bounded hidden-path target costs at most eta (the appropriate bound in section 2). Hence uniformly in h,

$$
|E_P[f h(Y)]-E_Q[f h(Y)]|\le e_f
:=\min\{2,\eta+C_\lambda[D_1 dK/\sqrt N+
D_2 d^2(N^{-1/2}+K^2/N^2)+D_3 d^3 K/N^{3/2}]\}.
$$

The same statement for f=1 defines e_1 (d=m). This is a norm bound on finite signed measures on the entire word space. Constants are uncalibrated in this asymptotic version.

## 4. Evidence-weighted accuracy and typical relative evidence

Write p_y=P(Y=y), q_y=Q(Y=y), u_y=E_P[f1_{Y=y}], z_y=E_Q[f1_{Y=y}]. The uniform h estimate is exactly sum_y |u_y-z_y|<=e_f, by choosing the sign of the difference at each word. Likewise sum_y |p_y-q_y|<=e_1. Define the Q predictor arbitrarily in [-1,1] on q_y=0, and put m_Q(y)=z_y/q_y otherwise. Then for p_y>0, p_y|m_P(y)-m_Q(y)|=|u_y-p_y m_Q(y)|<=|u_y-z_y|+|q_y-p_y|. This also holds on zero reference evidence, since z_y=q_y m_Q(y)=0. Summation proves

$$
E_P|m_P(Y)-m_Q(Y)|\le\min(2,e_f+e_1).
$$

The probability under P that the conditional error exceeds tau>0 is at most min(1,(e_f+e_1)/tau). Also E_P[|1-q_Y/p_Y|]<=e_1, hence the probability of a relative evidence discrepancy greater than tau is <=min(1,e_1/tau). No minimum evidence appears. The rare words are weighted by their actual occurrence, not certified individually; the theorem cannot be interpreted as a uniform rare-event relative bound. The observation law TV is <=e_1/2.

For a future quantized reading target, include its coordinates in the fixed list of measured coordinates and take f=1, with h arbitrary on the concatenated past and future word. If its joint TV discrepancy is <=e/2, adding and subtracting the reference conditional with the true past marginal gives E_P TV(P(future|past),Q(future|past))<=e. This is full conditional law prediction for finite quantized future readings, not TV for continuous hidden coordinates. Deterministic schedules allow different times and repeated occasions with independent sensors. No arbitrary adaptive scheduling or path topology.

For bounded cuts per coordinate, bounded target derivatives, fixed t and lambda, and d,K=O(N^(1/16)), the general sensor bound tends to zero as O(N^(-1/32)); all transport terms tend to zero. Thus typical posterior accuracy holds for polynomially many fixed-precision readings, even when every particular fixed-width history has exponentially small reference evidence. In the single-coordinate-per-occasion contract the BE term is O(m/sqrt N); for d,K=O(N^alpha), any fixed alpha<1/4 suffices for all errors to vanish. This does not assert any minimum information gain or optimal capacity.

## 5. Finite-rate calibrated derivative certificate

For finite-system error budgets use WP29's finite discrete OU rates A_j, variance chi for normalized modes, and reference constants
d1=max_j 2|c|sqrt(N) omega_j sqrt(E_j/A_j),
b0=max_ij B_ij/(2 sqrt(A_i A_j)), J=max_ij |a_{j,i+1}-a_{j,i}|/sqrt N.
Here E_j bounds the squared inverse-energy norm, B_ij bounds the equilibrium mean absolute bracket discrepancy from Sigma_ij=2chi A_i delta_ij; WP29–33 supply possible upper enclosures. The cut count b is distinct from b0. In WP35's construction start at -T and take T to infinity at fixed N,d. Each endpoint's drift replacement costs at most d1; integrated entrywise expected absolute bracket discrepancy is at most b0 by weighted Cauchy-Schwarz. For each ordered pair of coordinates the time integral of the expected sum of rates times absolute jump products is <=chi+b0, using Cauchy-Schwarz over rates, time and stationary path law, since the corresponding integrated diagonal brackets are <=chi+b0. Every coordinate jump is <=J. Taylor's second and third terms therefore give the fully dimensioned bound

$$
\mathcal T_d=D_1 d d1+\tfrac12 D_2 d^2 b0
+\tfrac16 D_3 d^3 J(\chi+b0).
$$

No factor from a stationarity iteration: the remote-past Gaussian-convolution proof already incorporates the stationary reference. For this certificate compare to the finite-rate OU, not continuum rates. Use e_f=min(2,eta+T_d), and e_1 similarly. Constants need valid numerical upper enclosures; the certificate can be vacuous with crude inputs.

### A scalable, explicit noninteracting reference

Take lambda=1, even N>=6, first normalized cosine (one distinct mode, any deterministic endpoint times), t=1/2. Uniform canonical equilibrium gives chi=1/4, A=N^2 omega and c=0, hence d1=0. Let I_i indicate unequal adjacent occupations and p=N/[2(N-1)]. For the bracket of this one mode, Gamma/A=sum_i r_i I_i where r_i=(Delta a_i)^2/(2N omega), sum r_i=1, max r_i<=2/N. Under uniform half-filled sampling, P(I_i=I_j=1)=N/[4(N-1)] for adjacent distinct edges, and N(N-2)/[4(N-1)(N-3)] for disjoint edges. These follow by counting the two alternating triples and four disjoint active pair assignments. Adjacent covariance is nonpositive; disjoint covariance equals N/[2(N-1)^2(N-3)]. With sum r_i^2<=2/N and Var(I_i)<=1/4, this yields

$$
b0\le\frac12\sqrt{\frac1{2N}+\frac{N}{2(N-1)^2(N-3)}+
\frac1{4(N-1)^2}}.
$$

The last term is the squared bias (p-1/2)^2. The Fourier difference bound gives J<= (66/7)N^(-3/2), using sqrt(2)<3/2 and pi<22/7. These are analytic upper enclosures without sector enumeration; same mode at repeated target times is allowed. At t=1/2 all H_p<=1 for p<=3. For f=cos(Y at a fixed target time), all D_p<=1. Use one measurement occasion with bins (-infinity,-1),[-1,1],(1,infinity), so b=2 and d=2 for f, d=1 for evidence. The single-coordinate sensor bound and T_d now provide an explicit finite expected conditional error bound without an unknown interaction constant. Numerical reference uses upward rational square-root enclosures and conservative sqrt(2)<=3/2, not a simulation.

## 6. Scope and next step

The aggregate contract is a different criterion from WP34–35 individual-evidence bounds; neither implies a uniform relative guarantee for arbitrary rare histories. Full joint TV applies only after quantization, and observation histories must be generated at fixed deterministic times. Interacting model quantitative constants remain conditional on computable energy and bracket bounds. The new explicit calibration is a restricted noninteracting one-mode reference. Regression checks cover smoothing-budget arithmetic, finite signed-measure duality including zero-mass reference events, exact uniform-sector bracket counting, scalar sensor moments and calibrated bound arithmetic. They do not independently certify the earlier interacting fluctuation theorem. Next: exploit scale-resolved bracket covariance for multi-mode finite calibration and extend to an adaptive observation schedule; low-temperature conservative bilayer dynamics remains a separate frontier.

## 7. Reference results

The eight scoped regression groups pass: exact score moments, uniform-sector active-edge counts and weighted bracket enclosure, finite signed-measure duality including zero reference mass, a rare-word counterexample, explicit calibration, smoothing-budget arithmetic and rejection checks. The smoothing tests exercise the envelope arithmetic, not an independent proof of the multivariate smoothing argument. For the Section 5 noninteracting reference, upward rational square-root arithmetic gives the following upper bounds (decimal display rounded upward):

| N | Sensor signed-test error | Target transport error | Evidence transport error | Mean conditional error |
|---:|---:|---:|---:|---:|
| 10000 | 0.047616877 | 0.007074786 | 0.001768298 | 0.104076837 |
| 1000000 | 0.004761688 | 0.000707111 | 0.000176778 | 0.010407263 |
| 100000000 | 0.000476169 | 0.000070711 | 0.000017678 | 0.001040726 |

These finite analytic guarantees are for a single measured first mode and a bounded cosine target at a deterministic time under uniform half-filled equilibrium, comparing to the finite-rate OU with Gaussian readout. They do not assert this accuracy in a genuinely interacting ring, multiple modes sharing an occasion, every history, or an actual simulated system. The bound is uniform in the two deterministic times. No N-site state or trajectory is constructed; the exact combinatorial probabilities and classical Berry–Esseen constant supply the certificate. At N=10^6 the mean error is at most 0.010408. The actual-law probability of error above 0.2 is thus at most 0.05204. This is a conservative risk guarantee, not a measured error or confidence interval.

A finite signed-law control shows why the average contract cannot imply uniform relative accuracy: if both word laws give probability 10^(-6) to one word and the conditional target means there are opposite (+1 versus -1), with agreement elsewhere, the mean absolute discrepancy is 2*10^(-6) despite maximal error on that word. The example is a finite probability construction, not a ring trajectory.
