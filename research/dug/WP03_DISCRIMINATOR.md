# DUG-WP03 — Matched-access leakage versus global spectral-angle conversion

Status: exploratory candidate theorem and numerical discriminator, not certification or WP03 closure. Execution [#3992](https://github.com/grandchallenge/MATH-PROGRAMME/issues/3992). WP01 candidate [#3991](https://github.com/grandchallenge/MATH-PROGRAMME/pull/3991); WP00 [#3970](https://github.com/grandchallenge/MATH-PROGRAMME/pull/3970). No reliance on their protected admission. The following finite-dimensional arguments are self-contained. Prior WP01 algebra reviewed: ordered triple regrouping, directional leakage, and the conditional reuse horizon have valid stated assumptions; independent adjudication and formal proof remain outstanding.

## 1. Restricted dominance theorem

Let H0 be a real rectangular matrix, P,Q orthogonal projectors from an exact leading rank-r SVD, with r strictly below the smaller dimension, reference tail tau and positive reference gap gamma. Write H=H0+E with ||E||_2 <= epsilon, sigma=||H0||_2. In the following, norm of a matrix means spectral norm. From orthogonal output ranges,

$$
\|E-PEQ\|_2^2\leq
\|(I-P)E\|_2^2+\|PE(I-Q)\|_2^2
\leq 2\epsilon^2.
$$

Hence the global gap-free residual certificate is

$$
B_{\rm dir}=\tau+\sqrt{2}\epsilon.
$$

For a conventional angle conversion, let Ut,Vt be current leading singular bases and let a=||(I-P)Ut|| and b=||(I-Q)Vt||. Assume epsilon strictly below gamma. Weyl's singular-value inequality gives the smallest retained singular value s >= sigma_r(H0)-epsilon > tau. Project the two singular-vector equations onto the omitted reference spaces. The reference SVD maps omitted right directions to omitted left directions with norm tau, and conversely; thus

$$
sa\leq\tau b+\epsilon,\qquad
sb\leq\tau a+\epsilon.
$$

Taking the larger gives max(a,b) <= epsilon/(gamma-epsilon). Equal-rank projector differences have norms a,b respectively (principal angles). Cap the angle bound at one; use the trivial bound one when epsilon >= gamma, or gamma=0. Let that bound be alpha. Using the current optimal projectors and triangle inequality as in WP01 yields a valid, albeit often loose, residual bound

$$
B_{\rm ang}=\tau+\epsilon+2(\sigma+\epsilon)\alpha.
$$

For epsilon=0 both bounds agree. For positive epsilon, alpha >= epsilon/(sigma+epsilon): if capped, obvious; if uncapped, gamma-epsilon <= sigma+epsilon. Hence B_ang >= tau+3 epsilon > B_dir. This is dominance of this specific construction using identical scalar drift information, not all spectral methods. The argument also applies in the zero-gap case with the trivial angle bound (including epsilon=0). A sharper spectral residual bound might differ, and direct current-tail estimates, structured perturbation information, subspace transport, or differing acquisition costs can change the comparison. No external theorem constant is attributed to Davis-Kahan or Tran-Vu; the two singular-vector equations give this elementary Wedin-style comparator. Weyl and principal-angle identities are standard imported linear algebra.

## 2. Shared observation certificate

For a fixed real matrix A, independent standard Gaussian vectors g_j, j=1..k, and leading right singular vector v, ||Ag_j|| >= ||A|| |v^T g_j|. Therefore for c>0,

$$
\Pr\{\max_j\|Ag_j\|_2<c\|A\|_2\}\leq
(2\Phi(c)-1)^k.
$$

For A=0 the norm bound holds trivially. Choose c by the inverse normal CDF so the right side equals a preassigned delta; max probe norm divided by c is a one-sided upper bound with probability at least 1-delta, conditional on A being fixed before its probes. This is a standard Gaussian norm estimation argument, not a new concentration theorem. A union bound across the finite experiment covers all three norms per cell, without requiring independence across those norms. It is not an anytime bound or floating-point interval guarantee.

Supply the dense reference H0 and its leading bases U,V for all methods. Query H V (r=8 columns) and H G (k=32 Gaussian columns); all current methods use exactly 40 matrix-vector observations per cell. Compute the exact-real core U^T H V, global perturbation probe HG-H0G, output leakage (I-P)HG, and input leakage U^T(HG-HV V^T G). For unit action vectors u,v, the directional certificate is

$$
B_{\rm leak}=\widehat e_L\|(I-P)u\|_2+
\widehat e_R\|Pu\|_2\|(I-Q)v\|_2.
$$

Each hat denotes the probabilistic upper bound from the corresponding probe matrix. No current full matrix/SVD needed by the online certifier. The full H is constructed only by the simulated oracle and evaluator. Reference acquisition is supplied and explicitly excluded; dense H0 storage makes the global drift baseline particularly expensive in a real deployment. Query payload, computation, synchronization, reference construction, basis refresh and core delivery are not measured; this experiment compares certificate quality under equal counts of the same observation type, not end-to-end cost. A shared protocol must account for all of them.

## 3. Data and experimental scope

PGLib-OPF commit dc6be4b2f85ca0e776952ec22cbd4c22396ea5a3. Case identities in the executable, obtained via source-pinned raw URLs:
- pglib_opf_case118_ieee.m SHA-256 b1af0833849040c04babc3700631cff0d9afa66b79c5d3e13ae79bdf516cec78
- pglib_opf_case300_ieee.m SHA-256 7ecf056d5942135765200ad7ae8791c28f0d35fb1dc888ba2c32dfc950f3c2f5

Derive DC flow sensitivities L using branch reactance and taps, reduced slack-fixed bus susceptance inverse. Verify the reduced nodal balance. Partition non-slack bus coordinates alternately into blocks A,B. Cross Hessian of the constructed quadratic penalty one-half ||Lx||^2 is L_A^T L_B. Normalize by its reference spectral norm. Branch phase offsets do not affect that Hessian. This is a source-grounded mathematical model, not AC/OPF dispatch, network telemetry or a safety certificate. Construct three perturbations: line-weight changes with bounded seeded weights, pure retained-core changes, and output cross-subspace mixing. Levels .01,.1,.5; seeds 301,302,303. Rank eight fixed in advance, 128 unit action pairs per cell (64 near retained directions, 64 isotropic), constructed margins .01,.05,.2,.5 tiled across pairs. The benchmark score is true interaction minus predicted core interaction plus the selected margin, deliberately testing sufficiency at matched margins; it is not independently measured utility. 54 cells; 6912 action pairs; 6883 actually beneficial under this constructed score, 29 not. Shared Gaussian probes: 162 norm events, total union failure budget .01, delta=.01/162 per event, c=1.123261930234845. Numerical tolerance 1e-12 for oracle comparisons; exact-real bound does not certify IEEE float arithmetic.

## 4. Replay and findings

| Method | Admitted | False admissions | Bound violations |
| --- | ---: | ---: | ---: |
| Directional leakage | 3796 | 0 | 0 |
| Global direct | 1856 | 0 | 0 |
| Global angle conversion | 0 | 0 | 0 |

All 162 oracle norm comparisons passed. Only 2 of 54 cells had estimated drift below the reference gap. The two reference gaps were 0.0068218579 and 0.0018423357, tails 0.0382692168 and 0.0303042576. These narrow-gap cases and constructed margins are not evidence for prevalence of spectral failure across real systems. The global angle bound is algebraically dominated independently of these data. Directional leakage improves coverage here but no claim of universal superiority over every direct bound. Breakdown (directional/global direct/angle): line-weight 1444/1088/0; core-only 1452/384/0; cross-mixing 900/384/0. In core-only regime leakage unaffected except pre-existing tail, while the global perturbation may be large. Still, fresh core information is necessary.

Run with NumPy 1.26.4, SciPy 1.15.3, OPENBLAS_NUM_THREADS=1:

```bash
python3 spectral_discriminator.py /path/to/pinned/cases
```

Download cases from the pinned PGLib revision above with filenames case118_ieee.m and case300_ieee.m. Actual first run failed JSON serialization of NumPy integer; the outer shell masked the failure, leaving an empty report. Detected and corrected by converting count to native int and using fail-fast shell. Corrected CHAD receipt f69b31664e5b4f098475a711defc27d0, exit zero. Code SHA-256 41038f8162d1245d80bd00f06463fb4844ccfbcdda5eb7a9b95cbdce4be14327, full report a53126283b1fbc913c79398e86e3f96a64bd822d9f034bfedb1dd90b83710749. Exact-head replay to be checked. No independent execution attestation.

## 5. Consequence for DUG

Retire the tested global-angle conversion as an economic candidate when the same full perturbation bound is already available. Keep it as a negative comparator, not as the straw baseline for claiming a spectral advantage. Focus WP03 next on structured mixing/transport: can a cheap, model-native directional perturbation observation establish a longer valid lifetime than directly probing leakage? Need comparison against optimized direct leakage and direct scalar queries, with acquisition, refresh and communication costs, not only the same number of expensive matvecs. Consider gap separation only where it changes an actual certificate or basis-maintenance policy. WP01 specialist review, source-specific Tran–Vu assumptions and structured comparison remain open. No blanket WP00 hold.
