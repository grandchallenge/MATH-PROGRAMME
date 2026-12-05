# CSM-G2-WP39 — finite density closure of the local inverse-energy hierarchy

Internal analytical candidate and exact finite arithmetic; not independent mathematical certification, priority or G3 promotion. WP38 research #3987 merged at 3bdfc2e5cdde464d4678a886898cf7b5147d6901 and public #3990 at 0aa60d53a8344518633046d2df035602292f8036; live WP38 heading and figure verified. Base 499f7707d00034a8e5f9f8c52692c0d1f84bff48. WP39 continues the stationary half-filled ring of WP37–38, positive rational square interaction lambda=s^2, even N>=8, rate-one bond heatbath, normalized real modes with 1<=k<N/4.

## 1. The residual is a density observable at the final scale

Write F_k=sum_i a_i(x_i-1/2), W_k=sum_i a_i w_i, and w_i=psi_i-1/2-d(x_i-1/2), where psi is the triple majority and d=1+2/(1+s)^2. Set c=(1-lambda)/(2(1+lambda)), D=2/((1+s)(1+lambda)), omega=1-cos(2 pi k/N). The exact physical generator identity of WP25 is

$$
GF_k=-2\omega(DF_k+cW_k).
$$

Take the centered interval of length N-1 around site i. The exterior consists of the opposite site i+N/2 alone. Complement symmetry of the half-filled ring gives q_(i,N-1)=alpha(x_(i+N/2)-1/2), with alpha=2 E[w_i | x_(i+N/2)=1]. The conditional mean is a linear function of one binary variable; this is an exact finite identity, not a Taylor expansion. Translation by half the circumference multiplies each normalized sine or cosine by (-1)^k. Hence for a_k=alpha(-1)^k,

$$
W_k=U_k+a_k F_k,
\quad U_k=\sum_i a_i(w_i-q_{i,N-1}).
$$

Here a_i denotes the Fourier weight and a_k the terminal density coefficient; the latter is not a Fourier weight. Substitution into the generator identity yields

$$
(1+a_k c/D)W_k=U_k-\frac{a_k}{2\omega D}GF_k.
$$

For the reversible finite ring on its mean-zero space, ||GF_k||_-1^2=E(F_k,F_k)=mu N omega, where mu is the stationary mean active exchange rate and sum_i (Delta a_i)^2=2N omega. Thus any upper bound M_k on ||U_k||_-1 gives

$$
\|W_k\|_{-1}^2
\le
\left[
\frac{M_k+|a_k|\sqrt{\mu N/\omega}/(2D)}
{|1+a_k c/D|}
\right]^2.
$$

If the denominator vanishes, this closing estimate is unavailable; keep other valid certificates. The implementation also refuses closure if its rational lower omega enclosure is nonpositive. The result eliminates the separate global-ring spectral-gap penalty; it does not claim all scales are microscopic, since the last interval has length N-1. No assertion that the true inverse norm is equal to this upper bound.

## 2. Local energies up to the closing scale

For odd centered lengths 3=L_1<...<L_m=N-1 use WP38's centered increments w-q_3 and q_Lprev-q_L. Let V_L=E q_(i,L)^2; the tower property gives the exact squared norm of an increment as V_Lprev-V_L. The corresponding conditional Poisson equation is on the larger fixed-count interval with its two exterior bits held fixed (at L=N-1 these are the same bit). Its equilibrium averaged inverse energy e_L is at most (V_Lprev-V_L)/g_L for any uniform positive lower gap g_L on the nontrivial fibers. Use exact local Poisson solutions for L=3,5 as in WP38, and the explicit comparison below thereafter. By the translated-block overlap estimate of WP32,

$$
M_k=\sum_j\sqrt{N(L_j-1)e_{L_j}}
$$

is a valid norm upper bound, independently of k for normalized weights. Here an e can be an upper bound instead of exact local inverse energy. The hierarchy never applies the whole-ring gap to any residual; conditional interval comparison bounds all increments including the near-global last block. The final conditional mean is treated by section 1 rather than by a relaxation estimate. For stronger lambda or much larger N the comparison factors may be very pessimistic; take the minimum with WP38 when both bounds are available.

### Explicit interval-gap comparison (elementary)

Uniform canonical simple exclusion on an L-site line, with adjacent active exchange rate 1/2, has gap at least 1-cos(pi/L). To see this without an imported mixing hypothesis, use cumulative heights h_j=sum_{i<=j}x_i, j=0,...,L with fixed endpoints 0,K. At edge clock j, resample h_j uniformly among feasible values given h_(j-1),h_(j+1). The feasible lower and upper heights are max(h_(j-1),h_(j+1)-1) and min(h_(j-1)+1,h_(j+1)), both nondecreasing in the adjacent heights. The common-uniform heatbath coupling preserves pointwise order. The mean drift of h_j is (h_(j-1)+h_(j+1)-2h_j)/2. For ordered upper and lower chains, the weighted height difference with positive weights sin(pi j/L) has expected drift exactly -(1-cos(pi/L)) times itself, by summation by parts and fixed endpoints. Couple the maximal and minimal height profiles and sandwich every profile. At fixed L any distinct ordered pair has weighted difference bounded below by a positive number, so this yields exponential total variation convergence with that exponent and a finite prefactor. Applying the bound to any nonconstant eigenfunction of the finite reversible chain proves the stated gap lower bound. The first sine height mode also supplies equality, though equality is unnecessary here. The classical exclusion gap identity is also a consequence of Caputo, Liggett and Richthammer, Proof of Aldous' spectral gap conjecture, JAMS 23 (2010) 831–851, https://arxiv.org/abs/0906.1238; the elementary line argument suffices here.

On the interacting interval the Gibbs weight is lambda^H, where H is the number of 11 bonds including the two fixed boundaries. With K' interior ones, H=K'-r+b, r the number of interior runs of ones and b the number of occupied boundary bonds. For 0<K'<L, 1<=r<=min(K',L-K'+1), 0<=b<=2; the range of H is at most floor(L/2)+2. Let R=max(lambda,1/lambda). The ratio of minimum to maximum density relative to the uniform fiber is at least R^(-floor(L/2)-2). A nontrivial adjacent active swap changes H by at most one, so its rate is at least 1/(1+R). Compare Dirichlet forms using the minimum density and variances (minimizing over constants) using the maximum density; the uniform rate is 1/2. Hence one valid uniform fiber lower gap is

$$
g_L=\frac{2(1-\cos(\pi/L))}{(1+R)R^{\lfloor L/2\rfloor+2}}.
$$

Use a rational lower enclosure on the trigonometric numerator. Singleton fibers have zero centered source and require no gap. The bound depends on the local interval length and interactions, not on an unknown asymptotic constant or a separately computed global gap.

## 3. Conditional moments without enumerating the large interval

The WP37 integer path polynomials suffice. For lambda=p/q, T_ab(z) has edge weight p if a=b=1 and q otherwise, times z^b. Write L=2h+1. For exterior bits a,b and interior count n, the conditional normalizer is coefficient z^(n+b) of (T^(L+1))_ab. The signed numerator of q_(i,L) is the same coefficient of

$$
\sum_{x,y,z'\in\{0,1\}} w(x,y,z')
(T^h)_{ax}T_{xy}T_{yz'}(T^h)_{z'b}.
$$

The variable z in the polynomial is distinct from the binary spin z'. The two middle edges count the center and right triple spin; the final arc counts the right exterior bit. The complement path of length N-L-1 has coefficient K-(n+b), where K=N/2. Multiply it by the conditional normalizer and divide by the full ring trace coefficient to obtain the exact probability of the fiber. At L=N-1 the complement has length zero and is the identity matrix, enforcing a=b and n+b=K. Sum the squared conditional means against those exact probabilities. This handles all scales with integer count convolutions and rational arithmetic, not 2^L state enumeration. Only the 3/5-site exact Poisson solves enumerate their tiny fibers. The implementation clears the common denominator of w before coefficient convolution. Precomputing the path polynomials and using a geometrically growing length sequence gives O(N^2) arithmetic operations at fixed rational interaction if integer operations are counted as unit cost; bit complexity is not constant, nor memory-linear.

## 4. Numerical reference and comparison

Use the identical WP37–38 weak interaction lambda=(101/100)^2, half reveal, first sine and cosine observed separately at deterministic occasions with one binary cut each, and second cosine bounded cosine target. The same finite-rate mean-matched OU is used. Lengths start 3,5 and grow by L->2L-1 until the last length is N-1. The terminal conditional mean and interval gaps are rationally enclosed. Reuse WP37 bracket and jump bounds; no temporal-overlap refinement or policy sensor savings are taken in this comparison. The following are upper certificates rounded upward.

| N | WP38 first-mode energy | WP39 first-mode energy | WP39 weighted numerator transport | WP39 complete mean conditional error |
|---:|---:|---:|---:|---:|
| 24 | 1602.039 | 209.470 | 0.158083 | 2 |
| 48 | 12791.420 | 684.812 | 0.100248 | 1.500963 |
| 96 | 105894.692 | 2194.025 | 0.066536 | 1.056205 |
| 192 | 866104.490 | 7496.244 | 0.045441 | 0.744940 |
| 384 | 7011030.910 | 34278.212 | 0.031900 | 0.526523 |

For N=384 the lengths are 3,5,9,17,33,65,129,257,383. The conditional second moment decreases from 0.06126935968 at length 3 to 0.006201990005 at length 5, 0.000709874253 at length 9, 0.0000819595031 at length 17, 0.00000899275663 at length 33, 0.00000088053233 at length 65, 0.0000000727134430 at length 129, 0.00000000575792548 at length 257, and 0.0000000000264193419 at length 383. The terminal coefficient alpha is about -0.0000102799498. The local norm budget before closing is about 185.134915. The first-mode drift bound is 0.001095848, the second-mode drift bound 0.002191568; the former decreases across all tested sizes, unlike WP38's global-gap residual. The complete error bound remains coarse: two sensor costs account for about 0.485987712, over 92% of the WP39 total at N=384. No measured error, Monte Carlo, sector enumeration, general high-accuracy guarantee, or asymptotic decay of this explicit comparison at fixed nonzero interaction is claimed. The factor R^floor(L/2) can eventually overwhelm the decreasing conditional moments. The WP33 qualitative asymptotic result is separate.

The initial standalone gap-free calculation of all five sizes completed with the 384-site hierarchy in about 12.1 seconds; the full bracket and sensor comparison completed the 384-site case in about 41.5 seconds. These are observed local execution times, not performance guarantees.

## 5. Evidence and debt

Seven scoped regression groups verify conditional moment convolution against exact small fiber solves, terminal fiber conditioning against a full small sector, the rational gradient-closure algebra, positive gap and exact rational PSD of Dirichlet-minus-gap-variance matrices on small fibers, hierarchy nesting, and rejected invalid input. The line gap proof is analytical, the finite PSD checks are not a proof for large L. All computations are local execution, not independent attestations. No work is claimed on full policy-sensitive transport in this package. Next: tighten the actual sensor comparison using quantizer-specific CDF errors, and sharpen the interval comparison at stronger interactions or larger scales; separate dynamic collective phase closure in the conservative low-temperature bilayer remains open.
