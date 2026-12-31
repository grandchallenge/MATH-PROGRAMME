# CSM-G2-WP37 — resolved multimode finite calibration and adaptive observation menus

Status: bounded analytical candidate, with exact finite combinatorial checks. WP36 #3946 merged f8e853c04baa048d23af199508d6e61d6cb77d7f and its public companion #3947 merged f25b6abd8ec4d06971160ef8a5185e50f922a95c. The WP36 research text is blob 20ec20ee2f24b5648379ed071ef1d0e099aa66b6 on the base 59e471e506a2a7fb91508bd64ea9ef65ac0a9774. We retain its evidence-weighted contract, not a uniform rare-word guarantee. Finite explicit constants below are for the uniform canonical ring (lambda=1); arbitrary interacting rings and dynamic phase closure remain open. No originality or independent certification claimed.

## 1. Exact signed covariance of microscopic activity

Let even N>=6 and choose the uniform half-filled canonical law. On the cycle let I_i be the indicator of unequal occupations across edge i. Its mean is p=N/[2(N-1)]. The diagonal, adjacent-distinct and disjoint covariances are respectively

$$
c_0=p(1-p),\qquad c_1=-\frac{N}{4(N-1)^2},\qquad
c_2=\frac{N}{2(N-1)^2(N-3)}.
$$

Indeed WP36 counts adjacent joint activation N/[4(N-1)] and disjoint joint activation N(N-2)/[4(N-1)(N-3)]. For arbitrary real signed weights w on the ring, expand the full covariance matrix, including the wrap-around adjacent pair, to get the exact identity

$$
\mathrm{Var}\left(\sum_i w_i I_i\right)
=(c_0-c_2)\sum_i w_i^2+
2(c_1-c_2)\sum_i w_i w_{i+1}
+c_2\left(\sum_i w_i\right)^2.
$$

This is not an independence approximation. In particular the adjacent term has a negative coefficient, but the overlap itself can have either sign. Retaining that sign is essential for cross-mode covariances.

For the real normalized Fourier coordinate a_j of frequency k_j<N/4, define u_{j,i}=Delta a_{j,i}/sqrt(2 N omega_j), omega_j=1-cos(2 pi k_j/N). The edge vectors are discrete orthonormal, with maximum magnitude sqrt(2/N). At lambda=1 the finite-rate OU has A_j=N^2 omega_j and stationary variance chi=1/4. The exact linear drift has no nonlinear remainder. Since the unequal-edge rate is I_i/2, the normalized microscopic bracket is

$$
\frac{\Gamma_{jl}}{2\sqrt{A_j A_l}}=\frac12\sum_i u_{j,i}u_{l,i} I_i.
$$

Put w_i=u_{j,i}u_{l,i}. Its sum is the Kronecker delta. Cauchy–Schwarz gives a valid enclosure b_jl for its mean absolute normalized bracket error from chi delta:

$$
b_{jl}=\frac12\sqrt{\mathrm{Var}(\sum_i w_i I_i)+(p-1/2)^2\delta_{jl}}.
$$

There are exact formulas for the two sums needed in the variance. Gradient normalization shifts cosine and sine to the midpoint edge grid, interchanges quadratures up to sign, and leaves amplitude sqrt(2/N). Products of trigonometric functions decompose into harmonics at sums and differences of their frequencies. The discrete mean of any nonzero harmonic of frequency strictly below N is zero. Since every k<N/4, all fourth-product harmonics are below N; no aliasing exception is hidden.

| Pair | Sum w_i^2 | Sum w_i w_(i+1) |
|---|---:|---:|
| Same mode, frequency k | 3/(2N) | 1/N + cos(4 pi k/N)/(2N) |
| Same frequency, opposite quadratures | 1/(2N) | cos(4 pi k/N)/(2N) |
| Distinct frequencies j,k | 1/N | [cos(2 pi (j-k)/N)+cos(2 pi (j+k)/N)]/(2N) |

For example the square of a normalized midpoint cosine is (1+cos(2 theta))/N; the cross-product of opposite quadratures is plus or minus sin(2 theta)/N; two distinct frequencies give two orthogonal harmonics of amplitude 1/N. Multiplying by the one-edge translate and averaging proves the table. The reference code replaces every cosine by the lower bound 1-x^2/2 using pi<22/7, clamps the resulting overlap below by minus the square sum, and uses c1-c2<0. This produces an upward variance enclosure with no floating trigonometric evaluation. Square roots are enclosed by WP36's rational arithmetic.

## 2. Resolve the temporal kernels too

Each retained endpoint alpha=(s_alpha,j_alpha) has deterministic martingale kernel h_alpha(u)=exp(-A_j(s_alpha-u)) for u<=s_alpha and zero otherwise. Start at time -T and send T to infinity as in WP35. For a tuple of endpoints with earliest time s*, the exact overlap integral is

$$
\int_{-\infty}^{s_*}\prod_\alpha h_\alpha(u)\,du=
\frac{\exp[-\sum_\alpha A_{j_\alpha}(s_\alpha-s_*)]}
{\sum_\alpha A_{j_\alpha}}.
$$

Thus the integrated expected absolute bracket discrepancy for a pair alpha,beta is bounded by b_jl times R_alpha,beta, where

$$
R_{\alpha\beta}=\frac{2\sqrt{A_jA_l}}{A_j+A_l}
\exp[-A_j(s_\alpha-s_*)-A_l(s_\beta-s_*)].
$$

It decays for temporally separated endpoints, and its zero-lag coefficient is at most one. For the cubic Taylor term each single coordinate jump is at most J_j=(66/7) k_j N^(-3/2) (WP36's gradient bound). The stationary rate sum of absolute products of two coordinate jumps is at most p sqrt(A_j A_l), since the normalized edge vectors have unit norm and sum |u_j u_l|<=1. Bound the third coordinate jump by J_r, and integrate the three kernels. Any designation of the third coordinate is valid; hence the integrated expected absolute triple product is bounded by

$$
V_{\alpha\beta\gamma}=
\min_{(j,l,r)}\frac{p\sqrt{A_jA_l}J_r}{A_j+A_l+A_r}
\exp[-\sum_{\nu\in\{\alpha,\beta,\gamma\}} A_{j_\nu}(s_\nu-s_*)].
$$

The minimum ranges over the three designations, with multiplicity for repeated endpoints. For derivative bounds D2,D3 of the test, the backward Gaussian convolution argument of WP35 now gives the finite-rate signed-test transport certificate

$$
\mathcal T=\frac{D_2}{2}\sum_{\alpha,\beta} b_{j_\alpha j_\beta}R_{\alpha\beta}
+\frac{D_3}{6}\sum_{\alpha,\beta,\gamma}V_{\alpha\beta\gamma}.
$$

All sums are ordered. There is no drift term, since lambda=1. The Gaussian interpolation/cancellation is the same as WP35; only the absolute errors inside its integral are replaced. Every term is valid including same-time endpoints, repeated physical coordinates and singular Gaussian covariances.

For rational enclosures, concavity of sine on [0,pi/4] gives sin x >= (2 sqrt(2)/pi)x, while sin x<=x. Thus 16 k^2<=A_k<=20 k^2. Upper-bound the rate ratio in R by min(1,5 j l/[2(j^2+l^2)]) and the ratio in V by (5/4)j l/(j^2+l^2+r^2), multiplied by J_r. Bound the exponential by (1+x/8)^(-8), where x=sum 16 k_j^2(s_j-s*)>=0, since exp(x/8)>=1+x/8. The cubic ratio after substituting J_r is symmetric in the three frequencies. All reference calculations are rational. This yields an explicit scale- and lag-sensitive certificate, not an asymptotic unknown constant. A looser baseline uses R<=1 and V<=p max J/2.

## 3. Adaptive observations as a finite menu contract

Let a finite menu of possible scalar measurements be fixed before the experiment. Each slot consists of a deterministic time, mode and finite threshold partition, with a fresh microscopic readout occasion independent of all other slot noises conditional on the hidden path. Multiple slots at one time are distinct independent readouts, not different coordinates of a shared readout. They do not alter the hidden dynamics. One may pre-sample the whole menu conditional on the trajectory; doing so changes none of the laws of measurements that a causal policy chooses to reveal.

A policy chooses the next slot using only the previously revealed labels and its own independent random seed; times must be nondecreasing, slots may be used only once, and decisions must precede revealing their outcomes. Stopping and the choice of which future quantized reading to predict may depend on the observed history, provided the target slot is unused and is not earlier than the last history time. The policy, target rule and seed law are identical in both models. There is no requirement that every history have appreciable evidence.

Write W for the full menu word, H for the transcript of revealed slot identities and labels (including stopping/target selection), and Z for the selected future quantized label. The pair (H,Z) is a deterministic function of W and the independent policy seed, or equivalently a common stochastic kernel applied to W. For arbitrary finite laws P and Q on menu words, triangle inequality inside each output fiber, or contraction by a stochastic kernel, gives

$$
\sum_{h,z}|P(H=h,Z=z)-Q(H=h,Z=z)|
\le \sum_w|P(W=w)-Q(W=w)|.
$$

WP36 supplies a bound on the right for all signed word tests, with one independent coordinate per occasion. The transport part may now use Section 2 instead of a worst-pair bound. If the menu has M slots and b total cuts, the scalar sensor contribution eta is the WP36 Berry–Esseen bound. At half reveal H_2,H_3<=1, so take D2=D3=1 in Section 2, and define e=min(2,eta+T). WP36's conditional-TV inequality then yields

$$
\mathbb E_{H\sim P}\,\mathrm{TV}(P(Z\mid H),Q(Z\mid H))\le\min(1,e).
$$

To verify the conditional step, insert the joint law P(H)Q(Z|H), use the triangle inequality and contract the original joint discrepancy onto the H marginal. At Q-null histories any probability law on the target alphabet may be used; the same estimate holds. Neither this inequality nor the menu comparison involves the number of possible decision-tree leaves. It applies uniformly to policies using the same declared menu, not uniformly to each history. The cost is the entire potential menu M, not the number of slots revealed on a realized branch. In particular an exponentially large menu may still make the estimate vacuous. Adaptive changes to the underlying physical dynamics, unrestricted continuous choices of measurement times, same-occasion shared sensor noise and policies using unobserved hidden information are outside this contract. A random seed may be marginalized, or included in the transcript if it is finite; its independence is essential.

## 4. A finite calibrated experiment design

Take half reveal probability, four scalar slots, each with two thresholds -1 and 1, and finite discrete OU rates. At time zero measure the first cosine. At time 1/16 choose the first sine if the initial reading is in the center bin, otherwise choose the fourth cosine. At time 1/8 predict the second cosine's quantized observation. The policy uses only two history slots, but the certificate charges all four slots including the unused alternative and future target. There are three possible initial bins and three possible second bins; no sum of nine history-specific evidence reciprocals occurs.

Rational calculations (rounded upward) give:

| N | Sensor signed L1 | Resolved pair term | Resolved cubic term | Mean conditional TV upper |
|---:|---:|---:|---:|---:|
| 10000 | 0.190467507 | 0.008488136 | 0.000005501 | 0.198961142 |
| 1000000 | 0.019046751 | 0.000848837 | 0.000000006 | 0.019895594 |
| 100000000 | 0.001904676 | 0.000084884 | 0.000000001 | 0.001989559 |

The unresolved pair-plus-cubic transport bounds using the same signed covariance but discarding time and scale ratios are about 0.020490646, 0.002039249, 0.000203916. At N=10^6 the resolved transport is less than 42 percent of the unresolved transport. The total certificate remains dominated by the sensor term. These are deterministic analytic upper bounds, not simulations, confidence intervals, a claim of sharpness or calibrated interacting-system error. The finite reference tests check exact enumeration of signed bond variance for small rings, trigonometric product identities, rational upper enclosures, kernel/lag bounds, finite menu pushforward and inherited WP36 contracts.

Next: obtain computable interacting canonical bracket and inverse-energy enclosures with signed mode weights; reduce the menu cost toward realized adaptive path length without assuming conditional sensor/transport errors uniform over arbitrary rare histories. Joint low-temperature conservative bilayer dynamics remains separate. G2 open; no MATHCERT.
