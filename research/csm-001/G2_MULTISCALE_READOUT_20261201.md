# CSM-G2-WP33 — multiscale replacement and noisy diffusive observations

| Field | Result |
|---|---|
| Result status | Derived analytical candidate; five scoped exact/reference regression groups passed |
| Conditional on | WP25–28 ring generator, equilibrium and canonical interval inputs |
| Strongest claim | Inverse norm O(N) for the derivative-subtracted source; fixed-mode diffusive joint laws with actual noisy Fourier readouts |
| Not claimed | General microscopic filtering, path-space convergence, joint low-temperature bilayer dynamics |
| Support route | Analytical derivation with exact finite regression |
| Foundation | Classical finite probability, real/complex analysis, finite reversible Markov chains, weak convergence |
| Certification | Internal, originality unadjudicated, no MATHCERT |
| Next executable step | Control increasing-dimensional observation tests with nonvanishing evidence, and compare scale-resolved bounds at larger N |

## Object and obstruction

Particles on a ring exchange with their neighbors, conserving their total number. Their smooth density waves travel diffusively. Interactions create a correction W to the naive diffusion equation. WP32 separated locally centered fluctuations from their block means, but assigned all remaining block means the relaxation time of the entire ring. This is like charging every small eddy the time needed for a whole ocean current to equilibrate. A block mean is not yet a global slow mode: enlarge the block, and separate again.

The spine is WP25 exact gradient -> WP26 canonical replacement -> WP27/28 fluctuation limit -> WP32 local inverse energy -> WP33 nested replacement and actual observation channel. The static posterior uniqueness theorem WP31 is separate; no unproved bridge between the models is invoked.

## 1. A hierarchy of conditional means

Use the WP26 half-filled homogeneous nearest-neighbor canonical ring, even N, interaction lambda fixed strictly positive. Let w_i=psi_i-1/2-d(x_i-1/2), where psi_i is the majority of the triple and d=Psi'(1/2). Let W=sum_i a_i w_i for real coefficients. Complement symmetry gives E w_i=0. Define Q_{i,l} as conditional expectation given the exterior of the centered odd interval of length l. In the fixed sector, the exterior determines the interval count. For nested intervals Q_{i,L} Q_{i,l}=Q_{i,L} if L>=l, including the full ring projection onto constants. Thus

$$
w_i=(w_i-Q_{i,3}w_i)+
\sum_{j=0}^{m-1}(Q_{i,l_j}w_i-Q_{i,l_{j+1}}w_i)+Q_{i,l_m}w_i.
$$

Take l_0=3 and l_{j+1}=2l_j+1 until the next would exceed N/2. For N sufficiently large the last length is comparable to N. Every difference is centered conditionally on the larger interval. Unlike WP32's single split, each difference is charged its own local inverse energy.

## 2. Size of the conditional means

Reuse WP26's imported canonical inputs (Cancrini, Martinelli, Roberto, Ann. IHP 38 (2002) 385–436, https://numdam.org/item/AIHPB_2002__38_4_385_0.pdf, Theorem 2.3 and Propositions 3.2(1),3.3). Theorem 2.3 and the latter two statements were rechecked from published extracted text; screenshot attempts failed with cache miss. The one-dimensional uniform mixing verification and transfer of interval Poincare to the ring are inherited from WP26; not a new proof of the imported inputs.

Uniformly for 3<=l<=N/2, the WP26 fourth moment argument gives E[(k-l/2)^4]<=C l^2. Cut the ring away from the interval, use the bounded density comparison to an interval with opposite exterior bits, and apply canonical marginal domination followed by grand-canonical message contraction. On each block fiber with density r=k/l in [1/4,3/4], the matched grand-canonical fugacity lies in a fixed compact positive interval. Its infinite-chain density differs from r by O(1/l) from the summable boundary correction. The fixed-support expectation comparison of Proposition 3.2(1) costs O(1/l); the central triple has exponentially small boundary error (center distance proportional to l). The infinite mean of w vanishes to second order at half filling, because d subtracts the first density derivative. Hence uniformly in the exterior and count,

$$
|Q_{i,l}w_i|\le C_\lambda(1/l+(k/l-1/2)^2).
$$

For r outside the compact density interval this follows by boundedness of w and |r-1/2|>=1/4. The fourth moment then gives ||Q_{i,l} w_i||_2<=C/l. Small l can be absorbed into the constant. This is the pointwise-in-center version of the WP26 block-mean estimate; choosing centered intervals avoids an extensive set of boundary triples.

## 3. Scale-resolved inverse-energy estimate

For each scale let u_i=Q_{i,l}w_i-Q_{i,L}w_i with L=2l+1. Conditional Poincare on the larger interval gives its local inverse energy <=C L^2 ||u_i||_2^2<=C. The internal edge overlap over all translated intervals is L-1. WP32's conditional Poisson inequality therefore gives

$$
\left\|\sum_i a_i u_i\right\|_{-1}\le C\sqrt{L}\,\|a\|_2 .
$$

The initial local difference obeys the same bound with length three and bounded w. Sum the geometric series of square roots of lengths. The final remainder has L2 norm <=(C/l_m) sum_i |a_i|<=C sqrt(N)||a||_2/l_m; use the inherited global gap >=c/N^2 only for that final term. Since l_m is comparable to N, the result is

$$
\|W\|_{-1}\le C_\lambda\sqrt N\,\|a\|_2 .
$$

For normalized Fourier coefficients ||a||_2=sqrt N, this is O(N), improving WP26's O(N^(5/4)). No interblock independence is assumed. The bound is not asserted optimal. It also controls the residual in WP27/28: for fixed nonzero frequency k, A=2N^2 omega D, the endpoint L2 error is <=2|c| sqrt(N) omega ||W||_-1/sqrt A = O(k N^(-1/2)), uniformly in deterministic elapsed time. The semigroup relative error is likewise O(k N^(-1/2)) using the matching variance lower bound of WP26 for fixed k. All constants depend on the interaction; this is an asymptotic estimate, not a calibrated numerical guarantee.

## 4. Real microscopic noisy observations on diffusive time slices

At each of finitely many fixed macroscopic times, measure each site independently with the original WP25 erasure-plus-noise channel. Score the output Z_i as +1,0,-1. Write t=1-r in (0,1]. Given the hidden occupation x_i, E Z_i=t(2x_i-1)/3 and Var(Z_i)=t-t^2/9, independent of x_i. Use a fixed finite set of normalized real nonzero Fourier modes a_j, with discrete orthogonality for large N. The observed Fourier statistic is

$$
O^N_j(s)=N^{-1/2}\sum_i a_{j,i} Z_i(N^2s)
=\frac{2t}{3}Y^N_j(s)+\xi^N_j(s).
$$

Here Y is the hidden fluctuation coordinate of WP27. For any fixed real coefficients of the noise vector at all measurement slices, condition on the entire hidden path. The independent centered scores have magnitude <=2, and conditional covariance of each slice is exactly (t-t^2/9)I. For a scalar linear combination of their normalized weighted terms, the sum of absolute third moments is O(N^(-1/2)) for fixed coefficients. The Taylor expansion of each characteristic function, multiplication, and comparison with exp(-variance/2) yield an O(N^(-1/2)) error uniformly in the hidden path: compare factors with the corresponding Gaussian characteristic factors, using their moduli <=1 and summing the third-order and squared-variance errors. Independence across distinct measurement occasions includes independent repeated readings at the same time.

Multiplying by any bounded hidden-path characteristic multiplier preserves this bound. WP28's joint characteristic-function argument with the improved inverse norm now yields, for fixed coefficients, fixed modes and finitely many deterministic measurement/target times, joint convergence to

$$
dY_j=-D(2\pi k_j)^2Y_j\,ds+
\sqrt{2D\chi}(2\pi k_j)dB_j,\qquad
O_j=\frac{2t}{3}Y_j+\xi_j .
$$

D=2/[(1+sqrt(lambda))(1+lambda)], chi=sqrt(lambda)/4, and the centered independent Gaussian readout noises have variance t-t^2/9 and are independent of the entire limiting hidden OU vector. The characteristic-function error is O(N^(-1/2)) for fixed coefficients (WP28's bracket error, improved drift error, finite-rate correction, and the additional readout error). This is actual microscopic observation followed by coarse-graining, not a likelihood artificially attached to an already reduced variable.

For a fixed finite sequence of observation bins with positive limiting probability and boundary of Gaussian probability zero, joint weak convergence gives convergence of the normalized conditional expectation of every bounded continuous finite-time hidden-mode test. This follows by the bounded almost-everywhere-continuous testing criterion for weak convergence, applied to numerator and denominator. The limiting evidence is positive, so microscopic evidence is eventually positive. This is an actual quantized observation-word contract on diffusive horizons. Alternatively fixed bounded continuous likelihoods on readouts give the WP27 normalized reweighting result. Exact values of discrete readouts need not converge as conditioning events; the limit is continuous. No uniform conditional convergence, full trajectory topology, all microscopic outputs, growing mode count or nonequilibrium initial law is established. In the Gaussian limit, the unquantized readouts give the usual linear Gaussian filter; quantized readouts in general do not.

## 5. Debt and continuation

Finite fixtures check conditional projection nesting and telescoping exactly, the overlap Poisson bound against a full sector oracle, and the weak-channel score moments and Gaussian filter parameters. They are not independent proof of the infinite-system estimates. The analytic support route inherits the classical ensemble-comparison and mixing inputs, uses finite probability and reversible spectral calculus, and has no kernel-checked certificate. Originality unadjudicated. The next task is a quantitative joint readout and target error for expanding classes of bins and modes, with an explicit evidence floor. The separate low-temperature bilayer dynamical phase contract remains open.


## 6. Finite evidence and numerical limitations

Five scoped regression groups and the mathematical Markdown gate passed on the initial candidate. The exact six-site, half-filled first cosine reference uses nested intervals of sizes 3,5,6 to exercise multiple conditional steps on a tractable sector (not the asymptotic dyadic schedule). The squared inverse-energy upper bounds for the separate levels and their combined triangle certificate were checked against the full-sector Poisson energy. Values below are rounded for exposition; the inequalities are verified in rational arithmetic with upward-rounded square roots.

| Interaction factor | Combined hierarchy upper (rounded upward) | Exact Poisson energy (approx.) |
|---:|---:|---:|
| 1/4 | 29.788192 | 0.071556351 |
| 1 | 6.307703 | 0.150000000 |
| 289/256 | 5.898128 | 0.155146879 |
| 4 | 2.963724 | 0.165253316 |

For factor 289/256 the three level upper bounds are approximately 1.642054, 0.769686 and 0.072826 (rounded upward). The final level is already much smaller than the first. Nevertheless the complete certificate remains loose; WP31's enriched two-direction trial gives the exact six-site inverse energy and is preferable at this size. The new contribution is the uniform asymptotic multiscale estimate, not numerical optimality of the finite certificate.

The readout checks compare exact single-bit moments at three reveal probabilities and conditional characteristic functions for clustered and alternating deterministic hidden configurations through N=384, using floating evaluations for complex exponentials and an upward rational error envelope. They test the sensor expansion, not the microscopic thermodynamic limit. For half reveal probability the noise variance is exactly 17/36, irrespective of occupation.

The local replay is not independently attested. The public teaching companion is maintained separately to avoid mixing research and editorial admission classes.
