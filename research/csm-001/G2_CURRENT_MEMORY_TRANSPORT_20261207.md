# CSM-G2-WP54 — microscopic current, exact memory and two-sided transport certificates

Internal analytical candidate; no independent certification, originality adjudication, or G3 promotion. WP53 #4139 and public #4140 merged f1434b197639c762c01513f3bf29f973862ede85 and d910415d9f8997ad937cc6c308dd3a0ffbd8e38c; live heading/figure verified capture 83c4f1afb86049bc944de1f2a8cb7531. Protected base bebc209d75ade53c5ed228080a92ead7eae6bd4a. This supplies a two-sided finite equilibrium covariance/resolvent transport law with an exact non-gradient memory term. It does not establish a hydrodynamic or fluctuation limit, a Gaussian law, or a closed pathwise stochastic equation.

## 1. Physical currents and the bare transport coefficient

Use the WP53 even n by n bilayer, m=n^2 cells, half-filled physical occupations eta=(x,y), aligned weight A=exp(2 beta), finite fixed beta>=0. The generator G is the actual conservative rate-one bond heat bath. Write H=-G, L=n^2 H (the positive diffusive generator), and q_i=x_i+y_i-1. Choose one nonzero normalized real Fourier weight b in the WP53 band, with cell squared norm one, and define F=sum_i b_i q_i. Its mean vanishes. Let chi_n(k)=E_pi F^2>0 (finite-wavevector static susceptibility), Z=F/sqrt(chi_n(k)). Denote the cell graph Laplacian eigenvalue by lambda_k=4[sin^2(pi k_1/n)+sin^2(pi k_2/n)]. We use this symbol only for the lattice eigenvalue, not an interaction strength.

For an oriented intralayer edge (i,j) let c_ij(eta) be its heat-bath probability of accepting a swap, taken zero on equal occupations, and j_ij=c_ij(eta)(eta_i-eta_j) the oriented physical particle current. The cell continuity identity is exact:

$$
HF=\sum_{\langle i,j\rangle,\ \mathrm{layers}}(b_i-b_j)j_{ij}.
$$

Rung currents cancel from this first density derivative because the two physical occupations have identical cell weights. They do NOT cancel from the dynamics of the current itself.

Translation, rotations, and layer exchange make the equilibrium active-swap mean mu_n=E_pi c_ij the same for all intralayer bonds. The Dirichlet jump identity gives E_pi F HF=mu_n lambda_k. Thus the instantaneous (bare) dimensionless diffusion coefficient D_bare and the standardized diffusive initial decay rate a are

$$
D_{\rm bare}(n,k)=\mu_n/\chi_n(k),\qquad
a=\langle Z,LZ\rangle=n^2\lambda_k D_{\rm bare}(n,k).
$$

The susceptibility is a finite canonical quantity, not an assumed infinite-volume thermodynamic susceptibility. In transformed coordinates the physical cell count fluctuation is the difference of the upper and lower transformed up bits. Given their common up count j, the two transformed layers are independent and identically distributed, and the nonzero Fourier sum has conditional mean zero by translation. If p_j is the one-layer count law and Y_b=sum_i b_i u_i in a transformed layer, then exactly

$$
\chi_n(k)=2\frac{\sum_j p_j^2\,\mathbb E(Y_b^2\mid j)}
{\sum_jp_j^2}.
$$

WP53 supplies its uniform lower bound, not a limit or an upper bound uniform in n. Layer exchange leaves the entire density trajectory invariant and reverses the initial phase sign. Hence all density correlations below are identical conditional on either initial phase (fair tie convention); we never assume a finite-volume phase-conditioned process is stationary. In the sufficiently low temperature regime the initial sign persists on polynomial horizons by WP24. The present law is phase-compatible and phase-even; it is not evidence of different diffusion coefficients in the two symmetric phases.

## 2. Resolve the current orthogonal to the retained mode

Work in the finite equilibrium mean-zero, layer-even Hilbert space. Its generator L is strictly positive since the canonical chain is irreducible. Write P=|Z><Z| and Q=I-P. The resolved rate, residual, and compressed positive generator are

$$
a=\langle Z,LZ\rangle,\qquad R=QLZ=LZ-aZ,\qquad B=QLQ|_{Q}.
$$

The block representation of L on the orthogonal direct sum is [[a,R*],[R,B]]. The vector e^(-tau L) Z has resolved coordinate C(tau)=<Z,e^(-tau L)Z>, and unresolved part u(tau)=Q e^(-tau L) Z. The differential equations are C'=-a C-<R,u>, u'=-R C-Bu, with C(0)=1,u(0)=0. Solving the latter by variation of constants gives

$$
C'(\tau)=-aC(\tau)+\int_0^\tau K(\tau-s)C(s)\,ds,
\quad K(t)=\langle R,e^{-tB}R\rangle.
$$

This is an exact scalar equilibrium covariance identity (a reversible projection or Mori-type memory equation). K is nonnegative and completely monotone, by the spectral theorem for B. The plus sign on the convolution is important: the initially measured decay rate overestimates the relaxation induced after unresolved currents respond. C(t) is itself nonnegative and at most one. The instantaneous Markov exponential exp(-a t) is a lower bound by Jensen. If R is nonzero, the difference is strictly positive for every t>0 by the memory equation's integral representation. A single exact autonomous exponential covariance at all t is possible if and only if R=0. This is a closure obstruction for the retained linear density mode, not a proof that every microscopic current fails every possible spatial gradient representation.

The Laplace transform for z>0 is the exact Schur complement

$$
\widehat C(z)=\langle Z,(z+L)^{-1}Z\rangle
=\frac{1}{z+a-\widehat K(z)},\qquad
\widehat K(z)=\langle R,(z+B)^{-1}R\rangle.
$$

Define the frequency-dependent transport coefficient

$$
D_n(k,z)=\frac{a-\widehat K(z)}{n^2\lambda_k}.
$$

It is positive and at most D_bare, and is strictly increasing in z if R is nonzero. Here z is the real positive Laplace parameter on diffusive time, not a physical oscillation frequency; the coefficient parameterizes the equilibrium resolvent, not an asserted instantaneous stochastic generator. The finite zero-frequency value is the corrector expression

$$
n^2\lambda_k D_n(k,0)
=a-\langle R,B^{-1}R\rangle
=\inf_{h\in Q}\langle Z+h,L(Z+h)\rangle>0.
$$

The minimizer is -B^-1 R. At z>0 add z||h||^2 inside this infimum to obtain the exact frequency-dependent coefficient. This provides a variational route to the non-gradient correction. For any candidate h in Q, the objective gives an upper bound; if B+z has residual r=R+(B+z)h, the error of this candidate is exactly <r,(B+z)^-1 r>, at most ||r||^2/z. This avoids a spectral-gap hypothesis at positive z. A uniform n-dependent residual estimate or a justified corrector limit remains necessary for an effective macroscopic transport theorem.

## 3. Three spectral moments give two-sided resolvent bounds

Let the normalized spectral moments of L at Z be a, b_2=<Z,L^2 Z>, b_3=<Z,L^3 Z>. Put

$$
r_2=b_2-a^2=\|R\|^2,\qquad
q_R=\frac{b_3-2ab_2+a^3}{r_2}
=\frac{\langle R,BR\rangle}{\|R\|^2}
$$

if r_2>0. If r_2=0, Z is an eigenvector, all memory terms vanish, and the transport coefficient is exactly D_bare. Otherwise the positivity of L implies B >= R R*/a by completing the square in its block form. In particular q_R>=r_2/a. Jensen applied to the normalized spectral measure at R, and inversion of the rank-one lower bound on B+z, give

$$
\boxed{\frac{r_2}{z+q_R}\le \widehat K(z)\le
\frac{r_2}{z+r_2/a}.}
$$

For the upper bound, inverse is order reversing on positive operators; the vector R is the eigenvector of zI+RR*/a with eigenvalue z+r_2/a. Both upper and lower bounds can be inserted into the exact Schur complement with the correct monotonicity. Write M_lo,M_hi for the displayed bounds. Then

$$
\frac{1}{z+a-M_{\rm lo}}\le\widehat C(z)\le
\frac{1}{z+a-M_{\rm hi}},
$$

$$
\frac{a-M_{\rm hi}}{n^2\lambda_k}\le D_n(k,z)\le
\frac{a-M_{\rm lo}}{n^2\lambda_k}.
$$

The denominators are positive for z>0, and the coefficient lower bound is positive there. These are computable finite certificates from equilibrium moments, not a fit to trajectories. At z=0 use the limiting upper bound M_hi=a, which gives only the trivial lower coefficient zero; the finite strict positivity does not imply a uniform zero-frequency bound.

## 4. Two-sided time-domain covariance bounds

Jensen also gives K(t)>=r_2 exp(-q_R t). Integrating the exact C equation once yields C(t)=exp(-a t)+(exp(-a dot)*K*C)(t), with convolution in time. Since C>=exp(-a dot), positivity gives

$$
C(t)\ge e^{-at}+r_2e^{-at}\int_0^t(t-s)e^{(a-q_R)s}\,ds.
$$

The normalized triangular density 2(t-s)/t^2 on [0,t] has mean t/3. Another Jensen application yields the convenient explicit lower bound

$$
\boxed{C(t)\ge e^{-at}+\frac{r_2t^2}{2}
e^{-(2a+q_R)t/3}.}
$$

For the upper bound let B_0=b_2/a and p=a/B_0=a^2/b_2. For t>0 the quadratic Hermite interpolant of f(x)=exp(-t x) at nodes 0,B_0,B_0 (value at both, derivative at B_0) majorizes f on [0,infty). Indeed its interpolation remainder has sign f'''(xi) x(x-B_0)^2/6<=0, with equality at the nodes and continuity at repeated nodes. The spectral measure at Z and the two-point law (1-p) delta_0+p delta_B0 have identical moments through degree two. Averaging the majorant gives

$$
\boxed{C(t)\le 1-p+p e^{-B_0t}.}
$$

Both bounds equal the exact exponential when r_2=0 (before rational exponential rounding). At nonzero residual, the lower bound proves a strictly positive deviation from the bare exponential for every positive time. The finite positive spectral measure need not have an atom at zero; the two-point law is a moment envelope, not a physical decomposition into a frozen density component.

For a finite orthonormal density band P the exact projected matrix identity also holds with A=P L P, R=Q L P, B=Q L Q and memory matrix R* exp(-tB) R; its Laplace Schur complement is (zI+A-R*(z+B)^-1 R)^-1. The scalar inequalities above are for a one-dimensional projection. Translation invariance diagonalizes the density-band covariance into Fourier wavevector sectors (real sine/cosine blocks by reflection). No simultaneous multivariate Gaussian law or nonlinear posterior closure follows from these covariance comparisons.

## 5. Exact finite bilayer moment calculation

For n=4 and first cosine weight b_i=cos(2 pi i_1/4)/sqrt(8), the discrete eigenvalue is 2, so n^2 lambda_k=32. Use integer aligned weights A=1,2,4,16. Enumerate exactly the 65536 transformed configurations of one layer, not the full 32-site canonical sector. With integer cosine weight Y=sum_i b_i sqrt(8) u_i and one-layer intralayer positive generator H_1, tabulate g=H_1 Y with a common integer rate denominator. For each count j collect its weight sum, Y^2, Yg, and g^2 moments. In both layers the conditional means of Y,g vanish by translation, so the full first two unnormalized moments of H on F=(Y_1-Y_2)/sqrt(8) follow by collision weighting. The third moment is the full Dirichlet energy of HF=(g_1-g_2)/sqrt(8).

For intralayer terms, compute the exact rate times squared change of g on each active intralayer swap. The two layers cancel the Dirichlet factor 1/2. For rung terms, a physical active swap means equal transformed bits at the rung, and both transformed bits flip. Given the common count j, group one-layer weights by site, bit, and aligned-bond increment d of the single flip. For each group store W=sum weights, U=sum weights times Delta g, V=sum weights times (Delta g)^2. For two such groups in the two layers, equal bit and count, the total weighted squared change of g_1-g_2 is V W'+W V'-2U U'. Its heat-bath rate is A^(d+d')/(1+A^(d+d')), depending only on the groups. Sum the rung contributions with the Dirichlet factor 1/2. Omitting these contributions would calculate the wrong third moment. Multiply the moments of H by n^2,n^4,n^6 and divide by chi_n(k) to form a,b_2,b_3.

Exact rational results, rounded for display (lower endpoints downward and upper endpoints upward):

| A | D_bare (approx.) | r_2 (approx.) | q_R (approx.) | D_n(k,10) lower | D_n(k,10) upper |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 0.500000 | 0 | — | 0.500000 | 0.500000 |
| 2 | 0.199510 | 29.386626 | 42.076159 | 0.136623 | 0.181876 |
| 4 | 0.475422 | 10.545817 | 7.952090 | 0.444602 | 0.457065 |
| 16 | 0.499908 | 0.046638 | 1.408723 | 0.499762 | 0.499781 |

At A=2, the bare coefficient is excluded by the upper bound. At z=1 the interval is [0.035608,0.178192], at z=40 it is [0.178921,0.188322]. The z=1 and z=40 intervals are disjoint, directly certifying frequency dependence in the actual interacting canonical bilayer. This is stronger than simply detecting a nonzero initial residual. At A=4 the z=1 interval [0.280785,0.438609] and z=10 interval [0.444602,0.457065] are also disjoint. Rungs supply approximately 14.09585 percent of the full third moment at A=2 even though they do not change the cell density instantaneously. The moment certificate shows a concrete influence of the discarded dynamics.

For time-domain bounds use rational exponential enclosures (max(0,1-x/256))^256 <= exp(-x) <= (1+x/256)^(-256), x>=0, in the formulas above. The following are lower/upper enclosures for the actual standardized covariance, not measured correlations.

| A | tau=0.05 lower | tau=0.05 upper | tau=0.10 lower | tau=0.10 upper |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 0.448766 | 0.449890 | 0.200885 | 0.202905 |
| 2 | 0.741275 | 0.754591 | 0.551157 | 0.613057 |
| 4 | 0.473769 | 0.475869 | 0.232051 | 0.239449 |
| 16 | 0.448866 | 0.449991 | 0.201021 | 0.203051 |

For A=1 exact diffusion gives C(t)=exp(-16t), so the enclosure width is only rational exponential rounding. For A=2 at tau=0.05 the bare prediction exp(-a tau) is approximately 0.72694, below the certified lower endpoint 0.741275. Strong ordering at A=16 gives a tiny absolute susceptibility (~7.452e-9 as in WP53); standardized correlation is not a claim of practical fixed-noise resolution.

The initial replay 9ec16c18a1cc4f0ca82aa5eae4de29d4 exposed a regression-fixture float-versus-rational comparison; corrected without changing the theorem or numerical moment oracle. Corrected seven-test replay and full moment sweep capture 3a66632a0451462ea85695d723c2d835; strengthened time-domain replay capture 2388d5cda15b45be81d08cd95e5a48fa. The exact uniform oracle, independent WP53 variance/Dirichlet cross-check, two/three-atom spectral fixtures, nonzero rung contribution, resolvent scaling and invalid contracts are scoped arithmetic tests, not independent proof certification.

## 6. What would constitute a macroscopic transport law?

WP53 proves the density band cannot be erased at diffusive times. WP54 supplies the exact finite transport equation, explicit current residual, a variational corrector and two-sided finite covariance certificates. The next decisive task is to establish a scale-uniform susceptibility and a controlled non-gradient corrector for the actual growing bilayer. At fixed nonzero k, a sufficient route to diffusive covariance convergence is to show that chi_n(k) has a nonzero finite limit and D_n(k,z) tends to the same D_eff>0 for all real z>0 (or a prescribed k-dependent coefficient where justified). Since n^2 lambda_k tends to 4 pi^2 |k|^2, the resolvents then converge to (z+4 pi^2 |k|^2 D_eff)^-1. For normalized positive spectral measures on [0,infty), uniqueness of the Stieltjes transform identifies the exponential covariance limit; no loss of spectral mass follows if the limiting transform has probability mass one (equivalently apply weak compactness on [0,infty] and identify the finite part). This is a sufficient criterion, not proof of its hypotheses. A nonconstant limiting coefficient would instead identify a persistent memory kernel. A Gaussian process or conditional predictive law would require additional higher-order estimates.

The classical projection, Schur complement, spectral moment and variational ingredients are explicitly acknowledged. The scope-specific canonical current calculation and two-sided comparison require source-semantic and non-author review. The next WP should concentrate on a scale-uniform corrector/resolvent approximation and susceptibility, not claim a macroscopic coefficient from the 4x4 reference or continue isolated finite temperature sweeps.
