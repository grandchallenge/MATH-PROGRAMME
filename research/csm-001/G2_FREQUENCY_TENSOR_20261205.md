# CSM-G2-WP47 — frequency-aware strip damping and enclosed zero-cut bin corrections

Internal analytical candidate, not independent certification, originality adjudication or G3 promotion. WP46 research #4059 merged 4b65c97aa371219d59105370321de8c5d9485fb8. Its public #4061 originally conflicted with the intervening WP43 exposition; reconciled head 9de0127f28b7e573469926ddd2eb12476bd2a319 preserves both WP43 and WP46, strict preview PASS capture a6d250abfc354b4ab47223f62b83c6a1, protected merge 962dabdabaea5f043033773cec33ec5c481a24bd. Live WP46 was not yet visible at that readback. Research base b9e121be3a646d14c4ad752e73d79ede921137fe. Retain WP44–46 stationary even half-filled canonical ring, half reveal probability, fixed distinct real normalized Fourier modes with 1<=k<N/4, deterministic shared microscopic readout and finite cuts. The strip refinement applies to the WP44 admissible geometry; the enclosed bin correction is specialized to first and second cosine with both cuts zero. No arbitrary hidden-path uniformity.

## 1. Refine the controlled Fourier bandwidth

Write the WP44 normalized direction as f(theta)=sqrt(2) sum_j u_j h_j(ell_j theta), ||u||=1, with M=N/d, d=gcd(N,k_1,...,k_p), ell_j=k_j/d, K=max ell_j and D^2=2 sum_j ell_j^2. Instead of shifting the coefficient contour by 1/K and bounding every harmonic with sinh(1), shift by h=1/(2K). For 0<=z<=1/2, sinh(z)<=(21/20)z. To verify this, divide the positive Taylor series by z; at z=1/2 the sum is bounded by 1+1/24+(1/1920)/(1-1/168)<21/20, since ratios after the quartic term are at most 1/168. The imaginary part on either shifted contour therefore obeys

$$
|\operatorname{Im} f(\theta\pm ih)|
\le\left(2\sum_j\sinh^2(\ell_j h)\right)^{1/2}
\le\frac{21D}{40K}.
$$

For F(theta)=sin^2(A_0 f(theta)), periodicity and contour shift give nonzero Fourier coefficient bound |Fhat(n)|<=exp(21 A_0 D/(20K)-|n|/(2K))/2. Sum the positive and negative alias multiples of M. For 0<beta<10/21 and A_0<=beta M/D,

$$
\epsilon_\beta=
\frac{\exp[-(1/2-21\beta/20)M/K]}{1-\exp[-M/(2K)]}
$$

bounds the difference between discrete and continuous angular averages. This retains the actual quadratic harmonic-frequency sum in the bandwidth rather than charging K to every mode. Use the same WP44 continuous range lower c and small discrete bound s: in its non-3:1 distinct two-mode case c=7/(44D), s=61/1024; generally c=175/(2376pD), s=25/(288p). Require c_*=min(s,c-epsilon_beta)>0. The half-reveal annular damping then holds with

$$
U^2=N/(2p),\qquad
T=2\sqrt N\,\beta M/D,\qquad
E=\min(17Nc_*/18,vN/(4p)),\qquad v=17/36.
$$

Require T>=U. The compact kernel support has per-coordinate cutoff T0=qT/sqrt(p), 0<q<=1 and sqrt(p)T0>=U. The exact T0 squared at q=1 is 4N beta^2 M^2/(pD^2). The WP44 width is retained as beta=0 in the numerical grid, not interpreted as the formula at beta=0. Larger beta gives greater width but weaker alias damping; minimize a valid full certificate over admissible parameters, rather than choosing the largest width blindly. The low-ball envelope, Gaussian signed correction remainder and scalar marginal interval bounds are unchanged. This is not a general growing-bandwidth theorem, and the original admissibility checks and fallback remain in place.

## 2. Contract the signed cubic tensor with the actual spin spectrum

For the first and second cosine pair, write theta_i=2pi i/N, b_i=sqrt(2/N)(cos theta_i,cos 2theta_i), and sigma_i=2x_i-1. The conditional mean of the score vector is mu=sum_i sigma_i b_i/6. For C(r)=E sigma_0 sigma_r the circulant covariance spectrum is

$$
S_k=\sum_{r=0}^{N-1}C(r)\cos(2\pi kr/N).
$$

It is nonnegative, and S_0=0 exactly by half filling. Translation and complement symmetry give E sigma_i=0. For nonzero frequencies less than N/2 the cosine vectors normalized by sqrt(2/N) are orthonormal covariance eigenvectors. Hence E mu_j^2=S_j/36. All spectra below may be replaced by certified upper enclosures. Use WP37 rational cosine intervals and exact pinned probabilities for C; reduce residues before caching cosines. No full sector enumeration.

Define the four independent entries of the symmetric cubic tensor by A_m=sum_i sigma_i b_(i,1)^(3-m)b_(i,2)^m for m=0,1,2,3. For N>12, the product-to-sum identities are

$$
\begin{aligned}
\cos^3\theta&=(3\cos\theta+\cos3\theta)/4,\\
\cos^2\theta\cos2\theta&=(1+2\cos2\theta+\cos4\theta)/4,\\
\cos\theta\cos^22\theta&=(2\cos\theta+\cos3\theta+\cos5\theta)/4,\\
\cos^32\theta&=(3\cos2\theta+\cos6\theta)/4.
\end{aligned}
$$

The constant contribution in A_1 vanishes exactly because sum sigma_i=0. Orthogonality and the circulant covariance give exact variances

$$
\begin{aligned}
V_0&=(9S_1+S_3)/(4N^2),&
V_1&=(4S_2+S_4)/(4N^2),\\
V_2&=(4S_1+S_3+S_5)/(4N^2),&
V_3&=(9S_2+S_6)/(4N^2).
\end{aligned}
$$

Use s_m=sqrt(V_m) and d_j=sqrt(S_j)/6, enclosed upwards. The expected squared Frobenius norm of the cubic tensor is V_0+3V_1+3V_2+V_3. Thus the Gaussian weighted L2 norm of the leading signed correction, averaged over the stationary ensemble, is bounded by

$$
G_*=\frac{|\ell_4|\sqrt{252}}{v^2N}
+\theta_3\sqrt{6(V_0+3V_1+3V_2+V_3)/v^3},
$$

with ell4=-43/5184 and theta3=1/81 as in WP45. The quartic term uses WP46's exact Frobenius norm sqrt(21/2)/N. The cubic term is no longer bounded by the worst covariance eigenvalue times the trace of the whole derivative Gram matrix. The same G_* bounds expected unsmoothed L1 and smoothed L1 by Gaussian Cauchy–Schwarz and probability convolution contraction. This is an upper bound, not equality of signed L1.

## 3. Enclose the actual binary leading masses

Keep both cut locations zero. Conditional on the hidden state, the leading correction is a signed Gaussian derivative density; its total mass is zero. WP45's product boundary identity evaluates the signed mass on every binary word. With jitter J/T0 in each coordinate, by Jensen it suffices to bound the mass of the unsmoothed correction at the shifted cuts -(mu_j+J_j/T0), then average over independent jitters and hidden states.

Write m=(2pi v)^(-1/2), j=14/(5T0) using WP46's bound on E|J|, z_j=d_j+j. For a scalar derivative of order n integrated over the two half-lines at cut x, the sum of the absolute integrals is 1 for n=0 and 2|phi_v^(n-1)(x)| for n>=1. The following envelopes suffice:

$$
2|\varphi_v(x)|\le2m,\quad
2|\varphi_v'(x)|\le2m|x|/v,\quad
2|\varphi_v''(x)|\le2m/v,\quad
2|\varphi_v'''(x)|\le6m|x|/v^2.
$$

For the last two use |y^2-1| exp(-y^2/2)<=1 and |3-y^2| exp(-y^2/2)<=3, with y=x/sqrt(v). These follow by differentiating on the intervals separated by y^2=1 or 3 (the respective other stationary values at y^2=3 or 5 are below the stated bounds). The derivative order 2 and 4 bin integrals therefore vanish at the centered zero cut, and remain small when the hidden shift and proof-device displacement are small.

For quartic entries, Q1111=Q2222=3/(2N), each of the six Q1122 permutations equals 1/N, and the other entries vanish (discrete fourth-moment orthogonality, no 3:1 resonance). Using E|mu_j+J_j/T0|<=z_j and E|mu_1+J_1/T0||mu_2+J_2/T0|<=z_1 z_2 by conditional independence of jitter coordinates and Cauchy–Schwarz for the hidden means, the expected sum of absolute quartic masses is at most

$$
L_4^{\rm bin}=\frac{|\ell_4|}{Nv^2}
[9m(z_1+z_2)+24m^2z_1z_2].
$$

For the cubic term, E|A_m|<=s_m and E|A_m| |mu_j+J_j/T0|<=s_m z_j by Cauchy–Schwarz and independence of jitter from the hidden state. The pure-coordinate entries use derivative order 3, the three permutations of each mixed entry use orders 2 and 1. The expected sum of absolute cubic masses is at most

$$
L_3^{\rm bin}=\frac{\theta_3}{v}
[2m(s_0+s_3)+12m^2(s_1 z_1+s_2 z_2)].
$$

Thus L_bin=L_4^bin+L_3^bin bounds the expected absolute signed mass of the actual four smoothed binary bins. The expression accounts for correlation of shifts with the signed cubic tensor; it does not factor those dependent quantities into separate means. It is not an exact evaluation of the expectation of the absolute bin masses, nor a separate probability law. The sum of absolute bin masses of the combined correction is bounded by the sum of the two absolute mass bounds.

## 4. Account for the outside signed correction

The WP45 residual norm bounds the smoothed actual-minus-Gaussian-minus-leading signed density inside the centered comparison cube. A full-bin estimate cannot simply replace the previous global L1 bound on the leading correction *inside* that cube: outside correction mass could cancel inside correction mass on a bin. Instead, write the signed difference on every full bin as the sum of the full leading correction and the full residual. Bound the latter inside by the existing cube volume times its L2 norm, and outside by the two smoothed probability masses plus the absolute leading correction outside.

WP45's total outside probability upper is

$$
O=4p e^{-(R-r_0)^2/2}+24p/(T_0^2r_0^2),\quad 0<r_0<R.
$$

For the Gaussian reference alone the same marginal Hoeffding and jitter variance argument gives outside probability <=min(1,O/2). In the Gaussian weighted L2 expression for the leading density, convolution can be represented by the independent Gaussian and jitter variables. Apply Cauchy–Schwarz to the leading correction's density ratio and the indicator that their sum lies outside the cube. The expected absolute leading outside mass is bounded by G_* sqrt(min(1,O/2)). The event depends on neither hidden state nor its shifts because the comparison cube is in centered noise coordinates. After conditional translation the bins move but the signed norm bound is unchanged. This step justifies using

$$
L_*=\min\{C_{\rm lead,WP46},G_*,L_{\rm bin}+G_*\sqrt{\min(1,O/2)}\}
$$

as the leading budget. The first two choices use the old inside-density argument and do not need a separate outside leading term. The third uses the full-bin decomposition above. Keep the WP45 residual (recalculate its annular tail for the new width/damping), outside probability O, and WP46 crossing cost at the new T0. Cap the sum at two. For other mode lists or nonzero cuts this implementation uses the earlier global bound, with the new strip geometry where admissible. Zero cuts give zero discrepancy. The fixed-dimensional half-reveal asymptotic rate is still O(N^-1), with crossing O(N^-3/2). The proof encloses actual binary leading masses in equilibrium average, not a uniform per-configuration or adaptive-path certificate. A general bin-specific tensor formula remains open.

## 5. Finite replay

Use outward rational arithmetic, pi>3 for density and radial bounds, exact squared frequency sum, and the WP45 upward precision grid. Choose beta in {0,1/3,2/5,9/20,23/50}, and reuse WP46's R, r0, q grid; prior geometry is included. No optimized-over-continuum assertion. Same weak interaction lambda=(101/100)^2, half reveal, shared first/second cosine zero cuts, exact pinned covariance row.

| N | WP46 sensor upper | WP47 strip only | WP47 strip plus enclosed bins |
|---:|---:|---:|---:|
| 96 | 2 | 2 | 2 |
| 192 | 0.256753 | 0.256753 | 0.252119 |
| 384 | 0.033361 | 0.023043 | 0.020578 |
| 768 | 0.011845 | 0.007766 | 0.006515 |

At N384, beta=2/5, q=1, R=5,r0=1/2. T0 increases from approximately 665.108 to 1346.083 (factor sqrt(4.096)), E≈18.245263. Spectra S_1,...,S_6 are about 1.012689,1.012685,1.012678,1.012668,1.012656,1.012641. The four terms are approximately 0.000610606184 (leading plus signed outside allowance), 0.003227454930 (residual), 0.000495536453 (outside), 0.016243425144 (crossings). The full-bin leading bound before outside allowance is 0.000572408450; global spectral weighted bound 0.002426692775. The new sensor total is approximately 0.020577022710, smaller than the old 0.033360763379. With the unchanged WP44 transport bounds Tf<=0.030344890 and T1<=0.010079768 for the same first-sine cosine target, the complete mean conditional error upper is 0.081579 versus 0.107147 in WP46. Use the unrounded rational sensor upper before rounding the combined result. At N768 the selected beta=23/50 gives T0≈4378.392 and E≈35.339947.

Uniform canonical reference S_k=N/(N-1) for k nonzero, S_0=0, S=2. One zero cut per coordinate, two cosines use the enclosed bin correction, third sine added uses only the improved strip and earlier aggregate leading term. Sensor-only upper values:

| N | p=2 | p=3 |
|---:|---:|---:|
| 10000 | 0.000141285 | 0.000856322 |
| 1000000 | 0.000000332 | 0.000004958 |
| 100000000 | 0.000000002282 | 0.000000046801 |

These are calculated guarantees, not measured errors or simulated systems. The initial combined replay passed seven tests but timed out during the 768-site sweep (capture 38273247c0414ca89ca11473e32911d5); reuse modular cosine intervals to avoid redundant Taylor evaluations. The recovered full sweep with eight tests ran in 16.848 seconds, tests 2.260 seconds, capture 5a939071dc914b09863f6c62b3135405. Tests cover contour envelopes, exact covariance harmonic identities for uniform and interacting fixtures, Gaussian derivative envelopes, smoothed bin norm and finite reference, general/constant quantizers and invalid parameters. Floating diagnostics are not proof. Local execution is not independent certification.

Next: exploit exact threshold mass and joint Fourier geometry beyond the current range/alias constants; the crossing term still dominates at N384. For broader scientific progress, connect the calibrated finite ring sensor to WP43's menu-independent adaptive transport with a valid realized-path sensor estimate, and pursue the still separate low-temperature conservative bilayer dynamics. General reveal, strong-interaction interval comparison and growing-dimensional contracts remain open.
