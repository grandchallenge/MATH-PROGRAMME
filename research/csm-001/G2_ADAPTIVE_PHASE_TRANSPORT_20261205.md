# CSM-G2-WP48 — realized-path sensor phase and direct adaptive Gaussian likelihood derivatives

Internal analytical candidate, conditional on the earlier stationary canonical fluctuation and transport estimates of WP26–35 and WP43. WP47 research #4066 merged 6b78e37dcc83f4f73c5607ea5c7bc8e0ea2e9a2e and public #4067 merged 45a55e57b0abb0000be9f956e752fdec15fa8b53; live heading and figure verified capture 3ecec9d632f7498d9c7cf7a471175596. Base e06f7c6b5cecd29fb2206b6367bcf5ffa85814fc. No independent certification, originality adjudication or G3 promotion.

## 1. Contract

Retain WP43's stationary, autonomous, reversible half-filled canonical ring, even N, fixed interaction lambda>0, fixed physical diffusive horizon H>0, fixed scalar real-mode bandwidth K, and continuum-rate stationary OU comparator. A finite menu comprises deterministic times in [0,H], normalized real sine/cosine modes of frequencies 1<=k<=K, finite threshold partitions, fresh sensor noise per selected slot (even at coincident times), and no feedback into the hidden dynamics. A common finite-valued independent seed and earlier quantized outcomes select unused slots in nondecreasing time; stopping and a selected fresh future target are allowed. Each realized branch has at most L queries and B finite cuts including the target, counted with multiplicity. The target identity belongs to the history; if no target is chosen use a common dummy label. There is no menu size, branch count, or minimum history evidence restriction.

The new sensor phase argument requires half reveal t=1/2 and N>=32K, and bounded stationary spin covariance for its asymptotics. The new direct Gaussian likelihood derivative and transport argument works for every fixed reveal t in (0,1] under WP43's original scalar contract, retaining its uniform sensor Berry–Esseen bound outside the half-reveal refinement. Shared simultaneous readouts from a single noise vector are not the fresh scalar contract and are not covered here. WP47's stationary averaged shared-pair bounds must not simply be inserted into a selected path.

## 2. Conditional sensor phase is a physical harmonic observable

At half reveal the centered conditional microscopic score characteristic function has log magnitude L(x) independent of the hidden spin sigma, and signed phase sigma theta(x). WP40–45 establish, for |x|<=1, the magnitude envelope |L(x)+vx^2/2|<=3x^4/80, L(x)<=-x^2/5 and

$$
\theta(x)=x^3/81+\epsilon(x),\qquad |\epsilon(x)|\le |x|^5/300,\qquad v=17/36.
$$

Use normalized real scalar weights b_i=sqrt(2/N) h(2pi ki/N), with h sine or cosine. Define Z_(k,h)=sum_i sigma_i b_i (twice the centered density fluctuation Y_(k,h) of WP27). The exact cubic trigonometric identities give

$$
2N\sum_i\sigma_i b_i^3=F_{k,h}:=
\begin{cases}
3Z_{k,c}+Z_{3k,c}, &h=c,\\
3Z_{k,s}-Z_{3k,s}, &h=s.
\end{cases}
$$

Both harmonics are nonzero, distinct and less than N/4 in our contract. No summation of absolute cubic terms is required. The conditional characteristic function of centered scalar noise at physical time s differs from exp(-vu^2/2) on |u|<=sqrt(N/2) by at most

$$
e^{-u^2/5}\left[
\frac{9|u|^4}{160N}+\frac{|F_{k,h}(X_s)|\,|u|^3}{162N}
+\frac{9|u|^5}{1200 N^{3/2}}\right].
$$

Indeed exact real-wave fourth moment is 3/(2N), sum |b_i|^5 <= max|b_i| sum b_i^4 <=9/(4N^(3/2)), and use the real exponential mean-value bound and |exp(iTheta)-1|<=|Theta|. This is pointwise in the hidden configuration, not an averaged scalar CF estimate. For M=N/gcd(N,k)>=32 WP42's annular estimate bounds both moduli by exp(-N/13) for sqrt(N/2)<=|u|<=T_k=sqrt(2N)M/3. Apply the same Esseen inequality as WP42. Integrate the low envelope using 2/pi<2/3 and integrals of u^3,u^2,u^4 against exp(-u^2/5) on [0,infty) at most 25/2,21/4,40 respectively. This gives a conditional CDF supremum bound

$$
D_{k,h}(X_s)
\le \frac{15}{32N}+\frac{7|F_{k,h}(X_s)|}{324N}
+\frac1{5N^{3/2}}
+\frac43e^{-N/13}\log(2M/3)+\frac5{T_k}.
$$

Left limits follow from Gaussian continuity; singleton bins count both endpoints. The common hidden conditional mean of the two scalar observations merely translates the cuts, so the CDF estimate applies without conditioning on a selected outcome.

## 3. Reversibility controls the entire physical path

Let S_k denote the nonnegative stationary spin covariance eigenvalue at spatial frequency k, as in WP47. Write omega_k=1-cos(2pi k/N) and mu=E b_i for the mean microscopic active swap rate, with b_i=0 on equal neighboring occupations (notation b_i for rate in this paragraph only, not the scalar weights of section 2). The exact variance of F_(k,h) is V_k=9S_k+S_(3k), since the normalized real modes are orthogonal eigenvectors. Complement symmetry makes its mean zero.

For the diffusive generator N^2 G, let Gamma be the instantaneous predictable bracket of the forward martingale associated with F. The jump of a spin weighted sum across an active bond is twice the discrete difference of its site weights, up to a sign. Gradient orthogonality and rate<=1 give

$$
\Gamma_{k,h}(x)\le G_k=8N^2(9\omega_k+\omega_{3k}),
\qquad \mathbb E\Gamma_{k,h}=\mu G_k,
$$

$$
|\Delta F_{k,h}|\le J_k=\frac4{\sqrt N}(3\sqrt{\omega_k}+\sqrt{\omega_{3k}}).
$$

The expected bracket equality follows from stationarity and translation-invariant mean activity; the sign of the sine third harmonic does not affect the gradient norm. These are finite constants, not an assumption of diffusive Gaussian paths. Exact pinned transfer of the four-site bond configuration gives mu; WP47's pinned spin covariance and rational cosine intervals enclose S_k and omega_k.

To avoid a large deterministic-time menu, use the following forward/reverse martingale identity. On any cell [a,a+h], let M_s be the martingale increment for F from its left endpoint, and R_u the corresponding martingale of the reversed stationary path from its right endpoint. Detailed balance makes the reversed path Markov with the same generator; the forward and reverse drift integrals over the same physical interval cancel:

$$
F(X_{a+s})-F(X_a)=\tfrac12[M_s-(R_h-R_{h-s})].
$$

For deterministic times this is the usual decomposition obtained by writing the two martingale definitions and subtracting. For a finite-state jump path choose right-continuous versions in each time direction; equality at rational deterministic times (no jump there almost surely), followed by right or left limits, suffices for the stated supremum bounds. No independence of the two martingales is needed.

Define A=E sup_(0<=s<=H,k<=K,h=c,s)|F_(k,h)(X_s)|, and constants S_sum=2 sum_k V_k, G_sum=2 sum_k mu G_k, G_max=max G_k, J_max=max J_k. The deterministic cap is sqrt(10N) by orthonormality and ||sigma||=sqrt(N). For the vector of all 2K functions the L2 norm of the initial vector is sqrt(S_sum), the terminal martingale L2 norm is <=sqrt(H G_sum) in either direction, and the expected L2 maximal norm is bounded by twice this by Doob's inequality. The reverse increment has supremum norm bounded by terminal norm plus supremum norm. Minkowski with the factor one half therefore gives

$$
A\le \min\left\{\sqrt{10N},\sqrt{S_{\rm sum}}+
\tfrac52\sqrt{H G_{\rm sum}}\right\}.
$$

A second admissible bound uses a uniform physical grid of m cells of size H/m. The expected maximum at the m+1 endpoints is at most sqrt((m+1)S_sum), by summing second moments; this uses stationarity only, not independence. Apply WP43's two-sided martingale maximal estimate on every cell, in each direction and each coordinate, with integrated bracket budget V=G_max H/m and jumps J_max. A union bound over 2 directions, 2K coordinates, m cells and 2 signs gives for the maximum martingale supremum a tail e^(-y) above 2 sqrt(V(log(8Km)+y))+2J_max(log(8Km)+y), y>=0. Integrate by stochastic comparison with a unit exponential variable and Jensen. The forward/reverse identity bounds the physical maximum cell increment by 3/2 times this martingale maximum. Thus an additional bound is

$$
A\le\sqrt{(m+1)S_{\rm sum}}+
3\sqrt{G_{\max}H\ell_m/m}+3J_{\max}\ell_m,
\qquad \ell_m=1+\log(8Km).
$$

Take the minimum of these valid bounds over any finite positive grid counts. These path envelopes are over the physical functions and time interval, never over possible policy slots. For fixed K,H and bounded stationary spin covariance, G_k=O(k^2), J_k=O(k N^(-3/2)) and V_k=O(1); the unrounded global forward/reverse bound is O(1) in N. The deterministic cap is useful for small N but does not establish that asymptotic rate.

## 4. Charge only the cuts the observer actually queries

For a scalar quantizer with b cuts the conditional signed-law norm difference is <=2b D_(k,h)(X_s), also for arbitrary threshold locations and conventions. Augment both microscopic and Gaussian-sensor experiments by the same hidden path and seed. Conditional on that path, at any common prefix the next slot and its quantizer agree, and unused noises are independent of past outcomes. Couple its labels maximally until the first mismatch. The probability of a first mismatch is at most the expected actual-law sum of conditional TV costs along the realized path: the contribution at a query is multiplied by the event that the coupled prefix still agrees, and dropping that indicator only increases a nonnegative cost. This preserves the first marginal's actual choices; after divergence run each correct conditional law separately. Equivalently this is the finite conditional telescoping argument from WP38. Padding stopping by a dummy incurs zero cost.

If the total actual cuts are at most B, use the common phase maximum for every chosen time and mode *before* averaging over the stationary path. With A bounded by section 3, the complete signed sensor replacement norm is at most

$$
\eta_{\rm path}=\min\left\{2,\eta_{\rm BE}(N,B,1/2),
2B\max_{1\le k\le K}\left[
\frac{15}{32N}+\frac{7A}{324N}+\frac1{5N^{3/2}}
+\frac43 e^{-N/13}\log(2M_k/3)+\frac5{T_k}
\right]\right\}.
$$

Here eta_BE is WP36's valid uniform scalar Berry–Esseen certificate, M_k=N/gcd(N,k), T_k=sqrt(2N)M_k/3. The maximum is over the physical bandwidth, not query choices. With B=0 the cost is zero. This yields O(B/N) at half reveal and fixed K,H, bounded spin covariance. It does not assign an averaged fixed-time certificate to an adaptively selected time. The expectation of a selected cost need not equal the selected probability times the unconditional cost: the two-fiber test in the reference recovers WP43's exact 3/4 actual cost versus 1/2 under a false independence substitution. The new theorem controls the bias by the physical supremum. It is an expected transcript bound, not a uniform per-hidden-path O(N^-1) bound.

## 5. Direct Gaussian policy derivatives remove auxiliary grid smoothing

The sensor replacement above connects the actual microscopic experiment to the Gaussian-sensor experiment on the same dynamics. WP43 rounds each sensor's hidden physical value to its left-grid coordinate on n physical time cells, preserving the actual times, decisions, fresh noises and quantizers. Its entropy chain argument and path modulus bound charge the two experiments together at most

$$
C_{\lambda,K,H,t}\sqrt L
\left(\sqrt{\Delta\ell_n}+N^{-3/2}\ell_n\right),
\quad\Delta=H/n\le1,\quad\ell_n=1+\log(4Kn).
$$

The rounded hidden grid has d=2K(n+1) coordinates. Instead of smoothing a bounded conditional transcript test by adding auxiliary Gaussian grid noise, exploit the actual Gaussian sensor likelihood.

Fix the grid vector y and the independent seed. Generate raw Gaussian observations before quantization. The policy uses only previous raw observations through their quantized labels (and deterministic metadata). Pad after stopping to L steps with dummy standard Gaussian noise whose law is independent of y and whose value is ignored. The selected grid-coordinate direction e_i is either a coordinate unit vector or zero (dummy), predictable from the raw prefix. For y define epsilon_i=(raw_i-a y_(selected))/sqrt(v) on actual reads, and the common standard normal on dummy steps. At fixed y these are conditionally standard normal given the past. Put r=a/sqrt(v), a=2t/3, v=t-t^2/9 for general positive reveal t.

On the space of raw paths at fixed y and seed, the likelihood ratio for y+w versus y is exactly

$$
\Lambda_L(w)=\prod_{i=1}^L
\exp\left(r\epsilon_i(e_i\cdot w)-\tfrac{r^2}2(e_i\cdot w)^2\right).
$$

At the same raw path the choices, stopping time and quantizer outputs are identical functions of that path, independent of the parameter used to assign it probability. The common path density is a product of the selected Gaussian conditional densities; the ratio is the displayed expression even when the same grid coordinate is repeatedly selected. No independence of e_i and the *past* is required. Conditional on the past, e_i is fixed and epsilon_i is standard normal.

Let D_p^(i) be the ordered derivative tensor of degree p of Lambda_i at w=0, D_0^(i)=1, D_p^(0)=0 for p>0. The generating function exp(z epsilon-z^2/2)=sum He_j(epsilon) z^j/j! gives the exact recurrence

$$
D_p^{(i)}=\sum_{j=0}^p {p\choose j}r^j
\mathrm{He}_j(\epsilon_i)\,
\mathrm{Sym}\big(D_{p-j}^{(i-1)}\otimes e_i^{\otimes j}\big),
$$

where Sym is the orthogonal projection onto symmetric tensors, so it contracts Frobenius norm. Gaussian Hermite orthogonality makes all distinct j terms orthogonal in conditional squared norm. Since ||e_i||<=1,

$$
\mathbb E\|D_p^{(i)}\|_F^2
\le\sum_{j=0}^p {p\choose j}^2 j! r^{2j}
\mathbb E\|D_{p-j}^{(i-1)}\|_F^2.
$$

Induct on i simultaneously for all p<=3 (or any fixed p). The bound p!(i r^2)^p follows by the binomial theorem, because binom(p,j)^2 j!(p-j)!=p! binom(p,j). Base case is 0^0=1 for p=0 and zero otherwise. Dummy steps only reduce the cost.

For a bounded signed test h of the complete quantized transcript, including target identity/label, write F(y)=E_y h. The change-of-measure identity F(y+w)=E_y[h Lambda_L(w)] holds with seed averaged. Differentiation under the integral is valid for any finite L: on a compact w-neighborhood each likelihood derivative through fixed degree is bounded by a polynomial in sum |epsilon_i| times exp(C sum |epsilon_i|+C), integrable since the conditional Gaussian innovations form an independent standard-normal sequence at fixed y. The raw path test is bounded and depends only on the path and seed, so need not be smooth. Hence D^p F(y)=E_y[h D_p^(L)], and Jensen/Cauchy–Schwarz yields

$$
\|\nabla^p F(y)\|_F\le \sqrt{p!}(r\sqrt L)^p,\qquad p=1,2,3.
$$

This is uniform in y, dimension d, menu size, seed, thresholds, and bounded tests. It does not count possible actions or histories. It is a derivative bound for the *whole* adaptive Gaussian test rather than one derivative estimate per possible slot. Further Gaussian convolution in the backward transport argument preserves these bounds by averaging. No auxiliary perturbation sigma Z of the latent grid, and therefore no sigma error, is necessary. This step is independent of the half-reveal phase improvement.

## 6. Integrated adaptive prediction theorem

Apply WP43 section 5's latent-grid transport comparison with derivative bounds H_p=sqrt(p!)(r sqrt L)^p instead of sqrt(p!) sigma^(-p). The WP33 drift vector, WP27 bracket comparison, jump cubic contraction, and finite-to-continuum covariance correction used there then give the complete signed transcript bound min(2,E_48), with

$$
\begin{aligned}
E_{48}={}&\eta_{\rm path}
+C_{\lambda,K,H,t}\sqrt L\left(
\sqrt{\Delta\ell_n}+N^{-3/2}\ell_n\right)\\
&+C_{\lambda,t}\left[
\frac{K\sqrt{Ld}}{\sqrt N}
+\frac{Ld}{\sqrt N}
+\frac{K(Ld)^{3/2}}{N^{3/2}}
+\frac{LdK^2}{N^2}\right].
\end{aligned}
$$

At general fixed reveal probability use WP43's eta_BE(N,B,t)=O(B/sqrt(N)) in place of eta_path; the other terms are unchanged. Constants in the physical rounding/transport terms remain uncalibrated here, just as in WP43; the sensor term and score derivative bounds have explicit finite constants. Do not interpret the finite sensor comparisons below as full prediction upper values. The proof relies on WP43's inherited stationary canonical fluctuation hypotheses and its continuum-rate stationary OU target. No new path coupling or simulation is asserted. Its actual-law evidence-weighted conditional comparison (WP36) gives

$$
\mathbb E_{H_{\rm obs}\sim P}
\mathrm{TV}(P(Z\mid H_{\rm obs}),Q(Z\mid H_{\rm obs}))
\le\min(1,E_{48}).
$$

At reference-null histories choose any reference conditional law on the selected target alphabet. No individual history evidence floor is required. The estimate concerns actual-law mean conditional TV, not a uniform error for every rare history.

For fixed lambda,K,H,t, bounded cuts per query, L=O(N^ell), B=O(L), 0<=ell<1/4, take n=ceil(N^a), increasing to ceil(H) if necessary, a=(1-ell)/3. The rounding and bracket exponents balance at c=(1-4ell)/6. The remaining positive exponents are sensor 1-ell at half reveal or 1/2-ell generally, drift (1-a-ell)/2, cubic 3(1-a-ell)/2, continuum 2-a-ell, jump modulus 3/2-ell/2; all exceed c. Hence

$$
\mathbb E_{H_{\rm obs}\sim P}
\mathrm{TV}(P(Z\mid H_{\rm obs}),Q(Z\mid H_{\rm obs}))
=O(N^{-(1-4\ell)/6}\sqrt{\log N}).
$$

At fixed depth this improves WP43's sufficient N^(-1/10) sqrt(log N) rate to N^(-1/6) sqrt(log N). The sufficient depth regime is unchanged and not asserted optimal. The total result remains menu-independent, including exponential finite potential menus. Fixed bandwidth/horizon, scalar fresh readouts and autonomous dynamics are essential; arbitrary growing bandwidth, shared-noise slots, unbounded stopping, feedback control and uniform rare-word accuracy remain outside the proof.

## 7. Finite reference and replay

Use lambda=(101/100)^2 and the exact canonical spin covariance via WP47's cached cosine intervals and pinned transfer. Mean rate mu is computed from the four-site pinned probabilities using odds lambda^((d-a)(b-c)) for central unequal occupations b,c, and rate odds/(1+odds). The mean rate at N384 is approximately 0.249396590211. Use the path grid counts 1,2,4,8,16,32,64,128 plus global bound and deterministic cap. Every grid value is admissible; no global optimum claim. The following upper-rounded sensor-only comparisons use K=1, both first-mode quadratures as possible choices, B=4 actual cuts (including target), half reveal, horizon H=1/10 in diffusive time. WP43's baseline is its WP36 uniform scalar Berry–Esseen expression. The uniform-phase column is the new pointwise Fourier certificate using only the deterministic sqrt(10N) cap; it distinguishes the channel refinement from the actual path improvement.

| N | WP43 sensor upper | Uniform phase upper | WP48 path sensor upper |
|---:|---:|---:|---:|
| 96 | 0.971976 | 0.217631 | 0.217631 |
| 192 | 0.687291 | 0.091503 | 0.082941 |
| 384 | 0.485988 | 0.049147 | 0.036679 |
| 768 | 0.343646 | 0.028668 | 0.016652 |

At N384, the selected global forward/reverse A upper is approximately 34.266531833 (deterministic cap 61.967733540); the worst scalar CDF terms are 0.001220703125 (magnitude), 0.001927933087 (phase), 0.000026578665 (fifth remainder), 0.000000000005401 (annulus), 0.001409546556 (cutoff), and the four-cut signed total is approximately 0.036678091495. These numbers are not measured errors or full conditional prediction upper bounds. For the same N384,K=1,B=4 but H=1/100 and H=1, the path upper is respectively 0.027518 and 0.049147. At H=1 the deterministic cap is selected, so no finite path gain over the uniform-phase estimate is claimed there. At K=2,H=1/10 the bound is 0.060423 (same cap), versus WP43 0.485988. These contracts differ from WP47's predetermined shared simultaneous readout; do not directly compare their upper values.

For uniform canonical equilibrium S_k=N/(N-1) for nonzero frequencies in the contract and exact mu=N/(4(N-1)) (the active-bond probability is N/(2(N-1)), and swap rate is 1/2). K=1,B=4,H=1/10:

| N | WP43 sensor upper | WP48 path sensor upper |
|---:|---:|---:|
| 10000 | 0.095233754 | 0.001053906 |
| 1000000 | 0.009523376 | 0.000009761 |
| 100000000 | 0.000952338 | 0.000000098 |

These are formula evaluations using rational upper cosine and square-root intervals, not simulated systems or enumerated large sectors. The analytical asymptotics use exact trigonometric/exponential formulas, not fixed-precision arithmetic as N tends to infinity. The initial symbolic uniform diagnostic used the active-bond probability as a conservative upper on mu rather than the exact half-rate activity; corrected to exact mu and regression added comparing pinned uniform rate. Interacting numbers already used exact pinned mean activity and are unchanged. Full sensor replay capture 9db0d7dd8492446d88ded38b5bdd96a8; corrected uniform replay capture 1132af18b340476aa1c10ed6819f77cd. At half reveal r^2=4/17; for L=40 score derivative norm bounds are approximately 3.067860,13.310246,70.726509. This is independent of how large the finite menu is. The exponent diagnostics verify fixed depth and growing depth examples, not asymptotic performance measurements.

Eleven scoped regression groups pass: cubic harmonic and gradient/jump identities, reversal algebra, exact selection-bias fixture, path budget and finite interacting reference, symbolic scaling, invalid contracts, Gaussian score tensor recurrence, analytic derivatives of a genuinely adaptive two-step Gaussian policy, and integrated exponents. Floating diagnostics do not prove the analytic inequalities. Local execution not independently authenticated. Next: finite numerical calibration of the entire adaptive physical grid transport budget with the direct derivative bounds, extension to shared-noise simultaneous slots using realized-path polynomial phase control, and separate low-temperature conservative bilayer dynamics. Strong interaction interval and growing physical scale remain distinct obligations.
