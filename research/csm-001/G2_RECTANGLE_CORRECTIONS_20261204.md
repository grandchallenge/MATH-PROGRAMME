# CSM-G2-WP45 — Gaussian derivative corrections on quantized rectangles

Internal analytical candidate, not independent certification, originality adjudication or G3 promotion. WP44 #4049 merged 79ecf04dacb7725007d3d89ecbfe37aa92fdb542, public #4050 merged c73ca3023c1a916fd13496b36e2a91871193bd7e, live section and figure verified. Base 77ea8fce11ed3d62fdcc48872e2469d206bf469f. Continue the WP44 stationary half-filled even ring and a deterministic shared observation of p distinct normalized real Fourier modes, positive indices less than N/4. This refinement restricts reveal probability to t=1/2. S bounds the equilibrium spin covariance operator norm. Conditional site noises are independent; shared Fourier coordinates need not be independent. WP43 #4039 is a separate adaptive transport lane.

## 1. Retain the first signed non-Gaussian corrections

Let v=17/36 and b_i be the normalized vector of Fourier weights at site i. Write x_i=b_i dot u for a joint CF argument u, r=||u||. WP44 gives sum x_i^2=r^2, sum x_i^4<=Q r^4/N and max x_i^2<=2p r^2/N, with Q=2p or Q=9/4 for its nonresonant distinct pair. In the low ball r^2<=U^2=N/(2p), |x_i|<=1. For the single centered score at half reveal WP40 gives log magnitude L and signed phase sigma theta. Put z=x/2 and y=sin^2 z. Then

$$
L(x)=\tfrac12\log(1-y)+\tfrac12\log(1-8y/9),\qquad
\theta(x)=\arctan(\tan z/3)-z/3.
$$

For |x|<=1, Taylor with explicit remainder yields

$$
L(x)=-vx^2/2+\ell_4 x^4+\epsilon_L(x),
\quad \ell_4=-43/5184,\quad |\epsilon_L(x)|\le |x|^6/80,
$$

$$
\theta(x)=\theta_3 x^3+\epsilon_\theta(x),
\quad \theta_3=1/81,\quad |\epsilon_\theta(x)|\le |x|^5/300.
$$

For the first, y=x^2/4-x^4/48+e with |e|<=|x|^6/1440 by the cosine series. Also |y^2-x^4/16|<=|x|^6/96, using y<=x^2/4 and 0<=x^2/4-y<=x^4/48. For 0<=q<=1/4 the remainder of log(1-q)+q+q^2/2 is at most q^3/[3(1-q)] in absolute value, by the series. Substitution gives the coefficient 17/864-145/5184=-43/5184 and remainder coefficient at most 17/(18*1440)+145/(324*96)+2(1+(8/9)^3)/(9*64)<1/80. For the phase, its derivative in z is (8/27)y/(1-8y/9). The difference between y/(1-8y/9) and z^2 is at most (1/3+8/7)z^4 for |z|<=1/2: use 0<=z^2-y<=z^4/3 and the geometric denominator. Integrate the derivative from zero to z; the cubic coefficient is 1/81 in x and the error coefficient 8(1/3+8/7)/(27*5*32)<1/300. Oddness handles negative arguments.

Set g(u)=exp(-v r^2/2), h=exp(sum_i L(x_i)), Delta=sum_i L(x_i)+v r^2/2, Theta=sum_i sigma_i theta(x_i). The exact conditional microscopic CF is h exp(i Theta). Define the leading signed CF correction

$$
C_\sigma(u)=g(u)\left[\ell_4\sum_i x_i^4
+i\theta_3\sum_i\sigma_i x_i^3\right].
$$

This keeps the deterministic kurtosis term and the signed, hidden-configuration-dependent skew term. It is a signed correction, not a probability law. Its mass is zero.

## 2. Integrate the leading term on the actual rectangles

Let G_v be the centered isotropic Gaussian density in p dimensions with covariance vI. With the convention CF=integral exp(i u dot x) density(x) dx, the signed density with CF C_sigma is

$$
c_\sigma=\ell_4\sum_i (b_i\cdot\nabla)^4G_v+
\theta_3\sum_i\sigma_i(b_i\cdot\nabla)^3G_v.
$$

The sign of the odd derivative follows because the transform of the third directional derivative is i(b_i dot u)^3 times g. For a product of intervals B=prod_j (a_j,b_j] and multi-index alpha, its Gaussian derivative mass is the product over j of

$$
\int_{a_j}^{b_j}\varphi_v^{(\alpha_j)}(x)\,dx
=\begin{cases}
\Phi_v(b_j)-\Phi_v(a_j),&\alpha_j=0,\\
\varphi_v^{(\alpha_j-1)}(b_j)-\varphi_v^{(\alpha_j-1)}(a_j),&\alpha_j\ge1.
\end{cases}
$$

At infinite endpoints the derivatives vanish. Expand each directional derivative by the multinomial theorem. This computes the leading signed correction of each rectangular bin directly from its boundaries, with no continuous comparison cube. The observation shift (2t/3)Y changes only these endpoints. After convolution with the product compact kernel from WP42, the same formula holds with the one-dimensional Gaussian density replaced by its convolution with the scaled kernel, since convolution commutes with these derivatives and the density is a product. The finite implementation below bounds the aggregate absolute correction rather than evaluating every bin-specific integral; the latter is an available formula, not a claimed implemented improvement.

To bound all rectangular words together, use Gaussian Hermite orthogonality. If D_b^m denotes a directional derivative of order m, the inner product of D_b^m G_v/G_v and D_a^m G_v/G_v in Gaussian L2 equals m!(a dot b)^m/v^m. This follows by differentiating the generating identity for shifted Gaussian densities, whose inner product is exp(a dot b/v) with the shift parameters inserted. Cauchy–Schwarz then gives ||D_b^m G_v||_1<=sqrt(m!)||b||^m/v^(m/2). For the cubic sum, the matrix of these inner products is positive semidefinite (a Gram matrix), so its trace times S bounds the expected squared Gaussian L2 norm under the mean-zero spin covariance. Jensen gives an expected L1 bound. Let C4 satisfy sum_i ||b_i||^4<=C4/N; sum_i ||b_i||^6<=2pC4/N^2. Then

$$
\mathbb E_\sigma\|c_\sigma\|_1
\le C_{\rm lead}
=\frac{|\ell_4|\sqrt{24}\,C_4/v^2+
\theta_3\sqrt{12S p C_4/v^3}}{N}.
$$

Use C4=2p^2 generically by the uniform row norm and sum_i ||b_i||^2=p. For a single real mode C4=3/2; for a same-frequency quadrature pair C4=4 by the exact constant site norm; for two distinct frequencies C4=5 by the squared-mode cross moment one and individual fourth moments 3/2. These identities use 4 max k_j<N. Convolution with a probability density contracts signed L1, so the same leading bound holds after compact smoothing. The leading term is controlled globally without a cube or word-count factor.

## 3. Bound only the higher-order residual on a comparison cube

Set a=2/5, A=3Q/80, B=sqrt(2pQS)/63 and C=sqrt(Q)/63. WP40's low envelopes give |Delta|<=A r^4/N, (E Theta^2)^(1/2)<=B r^3/N, and |Theta|<=C r^3/sqrt(N) by Cauchy–Schwarz on the sum of absolute cubes. Both h and g are <=exp(-a r^2/2). Let Delta4=ell_4 sum x_i^4, Theta3=theta_3 sum sigma_i x_i^3. Exactly

$$
h e^{i\Theta}-g-C_\sigma
=(h-g-g\Delta_4)+i\Theta(h-g)+ig(\Theta-\Theta_3)
+h(e^{i\Theta}-1-i\Theta).
$$

For the first term Taylor's real exponential remainder along the segment between the real logarithms is bounded by exp(-a r^2/2)(|Delta-Delta4|+Delta^2/2). The second uses the real exponential mean value bound. The phase remainder uses the covariance bound and sum x_i^10<= (2p)^3 Q r^10/N^4. Finally |exp(iTheta)-1-iTheta|<=Theta^2/2, and (E Theta^4)^(1/2)<=max|Theta| (E Theta^2)^(1/2); no fourth spin-cumulant assumption is needed. Thus in the low ball the equilibrium L2 norm of the residual CF is bounded by exp(-a r^2/2) times

$$
\frac{2pQ r^6}{80N^2}+\frac{A^2 r^8}{2N^2}
+\frac{AB r^7}{N^2}
+\frac{\sqrt{S(2p)^3 Q}\,r^5}{300N^2}
+\frac{CB r^6}{2N^{3/2}}.
$$

Define I_(p,j)(a)=(4pi a)^(-p/2) a^(-j) prod_{l=0}^{j-1}(p/2+l), as WP41, and let L_res be the sum of the five coefficients of r^j above multiplied respectively by sqrt(I_(p,j)(a)). Minkowski in joint frequency/equilibrium L2 bounds the integrated low residual norm by L_res (rather than squaring and charging five cross terms).

Outside the low ball, WP44's annular damping gives |h exp(iTheta)-g|<=2exp(-E) within its controlled radius T. Use the positive product sinc^4 kernel of WP42, with variance 12, E|J|<=7/2 and compact Fourier support in the cube [-T0,T0]^p, T0=qT/sqrt(p), 0<q<=1, sqrt(p)T0>=U. The high part of the residual norm is bounded by the sum of

$$
H_{\rm cf}=2(T_0/\pi)^{p/2}e^{-E}
$$

and the leading correction's Gaussian tail norm

$$
H_{\rm lead}=\frac{e^{-vU^2/4}}{N}
\left[|\ell_4|Q\sqrt{I_{p,4}(v/2)}
+\theta_3\sqrt{2pQS}\sqrt{I_{p,3}(v/2)}\right].
$$

For the latter, split exp(-v r^2) in the squared integral into exp(-vU^2/2) times exp(-v r^2/2), and use Minkowski for the two polynomials and the spin covariance. Discarding kernel CF modulus (at most one) preserves the bound. By Plancherel and Jensen the expected L2 residual density norm is <=L_res+H_cf+H_lead. Only this remainder is multiplied by comparison cube volume to convert to L1.

## 4. Complete quantized-law certificate

Inside [-R,R]^p use the leading global L1 bound plus (2R)^(p/2) times the residual norm. Outside the cube bound the mass of the original two *smoothed probability laws*, not the leading signed correction or the residual separately; this avoids an additional tail of the signed correction. WP44 supplies outside mass <=4p exp(-(R-r0)^2/2)+24p/(T0^2 r0^2) for 0<r0<R. Its threshold-removal bound for b finite cuts, b_j in coordinate j, is 7b/(sqrt(v)T0)+4 sum b_j D_j, with D_j the valid expected marginal CDF discrepancy from WP42 or earlier. The combined conditional signed-law norm averaged in equilibrium is therefore bounded by

$$
\eta\le\min\left(2,\,
C_{\rm lead}+(2R)^{p/2}(L_{\rm res}+H_{\rm cf}+H_{\rm lead})
+4p e^{-(R-r_0)^2/2}+\frac{24p}{T_0^2r_0^2}
+\frac{7b}{\sqrt v T_0}+4\sum_j b_j D_j\right).
$$

For no cuts the observation is constant and discrepancy zero. Use the minimum with all applicable previous bounds. The signed-test supremum may depend on the hidden configuration, as every bound applies to the conditional norm before averaging. Consequently bounded hidden targets, deterministic separate reading occasions, and WP36 posterior comparisons remain valid with the same contracts. The bound is still not uniform over hidden configurations and cannot be substituted into the WP38 uniform adaptive maximum path cost. The result does not eliminate smoothing: it removes its leading volume penalty, leaving marginal threshold corrections and the residual cube.

For fixed p and fixed mode list, half reveal, bounded S and fixed cuts, WP44 gives T0 of order N^(3/2) and E of order N when q=1 and N sufficiently large. L_res=O(N^-3/2); both high-frequency terms decay exponentially times a polynomial. With r0=1/4 and R=r0+sqrt(6 log N), the residual cube contribution is O((log N)^(p/4)/N^(3/2))=o(N^-1). The leading term and scalar marginal corrections are O(N^-1), and the other tail and crossing costs O(N^-3/2) or smaller. Hence

$$
\eta=O(N^{-1}).
$$

This is a fixed-dimensional half-reveal statement; not a growing-dimension theorem and not a general-reveal Edgeworth expansion. The unrounded analytic formula establishes the rate. The finite rational code rounds positive upper intermediates upwards to a grid of spacing 10^-40 to prevent denominator growth; that fixed precision is not claimed to preserve the rate as N goes to infinity. No claim of continuous TV convergence of the unsmoothed discrete law.

## 5. Finite rational comparisons

The code uses WP44 geometry and scalar corrections, the existing outward square-root, radial and exponential enclosures, and the same finite grid R in {3,4,5,6,7,8}, r0 in {1/8,1/4,1/2,1}, q in {1/8,1/4,1/2,1}. Keep previous valid certificates if better. A first replay timed out during the three-mode large reference because intermediate exact fraction denominators proliferated; fixed-precision outward rounding of the positive upper terms recovered the run. The successful replay recorded seven regression groups in 0.746s, compared to the timed-out first run. No approximation rounded downward.

Same weak interaction lambda=(101/100)^2, first and second cosine measured together, half reveal and one binary cut at zero each. Exact spin covariance from WP40 pinned transfer. All figures below upper-rounded, not measured errors.

| N | WP44 sensor upper | WP45 sensor upper |
|---:|---:|---:|
| 96 | 2 | 2 |
| 192 | 0.374429 | 0.358960 |
| 384 | 0.092436 | 0.067749 |
| 768 | 0.039192 | 0.025952 |

At N384 the selected R=6,r0=1,q=1. The five terms are approximately 0.0039112544 (leading signed correction), 0.0037521418 (residual cube), 0.0001485736 (outside mass), 0.0306311268 (kernel crossing), and 0.0293052818 (microscopic marginal CDF correction). Their sum is approximately 0.0677483785. WP44's inside-density cost was about 0.0316756753; the sum of the first two new terms is about 0.0076633962. The marginal and kernel costs dominate now. For the same deterministic first-sine cosine target as WP44, reuse its exact mode-specific transport budgets Tf<=0.030344890,T1<=0.010079768 (same mode assignment, reveal and measurement schedule contract); using upward-rounded combined certificate gives E_P|m_P-m_Q|<=0.175922 versus 0.225297. No new trajectory simulation or physical transport calculation is needed.

In uniform canonical equilibrium S=2 exactly, use the same one-cut mode sets as WP44, two cosines and then the addition of third sine. Sensor-only upper bounds:

| N | p | WP44 | WP45 |
|---:|---:|---:|---:|
| 10000 | 2 | 0.002123 | 0.000992 |
| 10000 | 3 | 0.012478 | 0.002256 |
| 1000000 | 2 | 0.000020154 | 0.000006618 |
| 1000000 | 3 | 0.000149476 | 0.000012777 |
| 100000000 | 2 | 0.000000220 | 0.000000063 |
| 100000000 | 3 | 0.000001848 | 0.000000119 |

These are symbolic-size formula evaluations, not enumerated sectors, measured errors, or full prediction accuracy. The regression suite checks explicit log/phase remainder diagnostics, tensor moments, derivative boundary identities, leading norm scaling, finite interacting comparison, large three-mode arithmetic and invalid/constant quantizer cases. Numerical diagnostics do not prove the analytic envelopes; proof above is separate. Local replay not independently attested. Next: actually evaluate bin-dependent Gaussian derivative corrections and replace generic marginal crossing penalties by threshold-specific mass estimates; alternatively integrate the separate adaptive-transport theorem and pursue the unresolved conservative bilayer dynamics. Strong-interaction interval gap debt remains separate.
