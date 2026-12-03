# DUG-WP01 — Finite compositional improvement and persistent relational geometry

**Status:** initial author-derived mathematical candidate, not independently adjudicated, formally verified or certified. Execution issue [#3988](https://github.com/grandchallenge/MATH-PROGRAMME/issues/3988); parent [Council #129](https://github.com/grandchallenge/gcl-standards/issues/129). Qualified WP00 research transition: [WP00 #3969](https://github.com/grandchallenge/MATH-PROGRAMME/issues/3969), [candidate dossier](https://github.com/grandchallenge/MATH-PROGRAMME/pull/3970). Its remaining source and novelty obligations are claim-triggered, not a blanket research hold. No protected WP00 closure claimed. These elementary proofs do not depend on any unresolved external theorem. CRI is a sufficiency criterion, not a new programme.

## 1. Exact finite composition with a cubic remainder

Let J be a real-valued C^3 function on a neighbourhood of the compact rectangle formed by disjoint Euclidean block displacements u_i from x. The shift T_i acts on a function by evaluation at the translated argument, and Delta_i = T_i - I. All shifts commute. Let T_<j be the product of shifts with index less than j (empty product identity). Define singleton gains g_i and pair interactions R_ij at the common baseline x by applying Delta_i and Delta_j Delta_i to J. The joint gain admits the exact identity

$$
J(x+\sum_i u_i)-J(x)=
\sum_i g_i+\sum_{j<i}R_{ij}
+\sum_{k<j<i}(T_{<k}\Delta_k\Delta_j\Delta_i J)(x).
$$

Proof: telescope the joint shift product as sum over i of T_<i Delta_i. Telescope T_<i once more to obtain the singleton terms plus sum over j<i of T_<j Delta_j Delta_i. Telescope T_<j to obtain the displayed result. Every shifted rectangle lies within the original update rectangle. This is an ordered regrouping of established anchored finite differences, not a claim of novelty. It is exact even without smoothness. Order of summation may change the individual grouped terms but not the joint gain. Noncommuting state-dependent maps are outside this argument.

Write d_i for the Euclidean norm of u_i. For each distinct triple, suppose its mixed third derivative has multilinear operator norm at most M_ijk on the rectangle. Repeated application of the fundamental theorem of calculus bounds the third finite difference, including its shifted baseline, by M_ijk d_i d_j d_k. Consequently

$$
\left|\Delta J-\sum_i g_i-\sum_{j<i}R_{ij}\right|
\leq B_3:=\sum_{k<j<i}M_{ijk}d_i d_j d_k.
$$

This accounts for all orders above two using only a uniform mixed-third-derivative bound; it does not require bounds on every higher derivative. For pairwise-decomposable objectives the distinct triple mixed derivatives vanish and B_3 is zero. The cubic bound is sharp on a single trilinear monomial. Dense triple bounds can be expensive; use declared sparsity or structure only if justified. Hard feasibility, consent, and authority are separate predicates, not scalar gain terms.

## 2. Direction-specific persistent-basis certificate

For pair i,j, let H(z) be the mixed Hessian, as a matrix with i-block output and j-block input. At current baseline x use fixed orthogonal projectors P=UU^T, Q=VV^T derived at reference time t0. U,V have orthonormal columns. The exact current core is C=U^T H(x)V; suppose a shared estimate C_hat satisfies operator error at most eta. Let e_L and e_R be valid upper bounds on the leakage norms

$$
\|(I-P)H(x)\|_2,\qquad \|PH(x)(I-Q)\|_2.
$$

If H is Lipschitz with constant L on the pair rectangle in Euclidean product norm, then the finite pair interaction R obeys

$$
\begin{aligned}
|R-u^\top U\widehat C V^\top v|
\leq {}&
e_L\|(I-P)u\|_2\|v\|_2\\
&+e_R\|Pu\|_2\|(I-Q)v\|_2\\
&+\eta\|Pu\|_2\|Qv\|_2\\
&+\tfrac{L}{2}\|u\|_2\|v\|_2(\|u\|_2+\|v\|_2).
\end{aligned}
$$

Proof: decompose H-PHQ=(I-P)H+PH(I-Q); apply the two directional norm bounds and the core-error bound. The finite interaction is the double integral of u^T H(x+su+tv)v for s,t in [0,1]. The difference from H(x) is bounded using Lipschitz continuity, triangle inequality and the integrals of s,t, each 1/2. No commutation of adaptive maps is assumed. The pair terms are evaluated at the same original baseline. Quantization of signatures or inputs, if present, needs an additional certified term. A learned or sampled norm estimate is not a valid deterministic upper bound merely by being an estimate.

Combine with Section 1. For certified unilateral lower bounds l_i and pair error bounds b_ij above, a sufficient gain condition is

$$
\sum_i l_i+\sum_{i<j}(\widehat R_{ij}-b_{ij})-B_3\geq m
$$

for required margin m>=0. All terms must be valid for the committed baseline/version and proposed group. This certifies objective change only; independent constraints must also hold. A failed sufficient test is not proof of harm.

## 3. A gap-independent economic lifetime comparator

Take P,Q from an exact rank-r reference SVD of H0, with residual tail tau. Let E_t=H_t-H0. Then the leakage norms satisfy

$$
\begin{aligned}
e_L(t)&\leq\tau+\|(I-P)E_t\|_2,\\
e_R(t)&=\|PE_t(I-Q)\|_2.
\end{aligned}
$$

Indeed the reference cross block PH0(I-Q) is zero, and the reference omitted output norm is tau. If the two directional drift norms have known upper bounds a t and b t for elapsed time t, and the core estimator and nonlinear remainder have uniform error budgets, the pair bound is affine in elapsed time for fixed proposals. Write B0 for its initial bound and

$$
D=a\|(I-P)u\|_2\|v\|_2+
b\|Pu\|_2\|(I-Q)v\|_2.
$$

Given a uniform certified lower bound g on the predicted gain after other pair and unilateral uncertainties, a sufficient reuse horizon is (g-m-B0)/D when the numerator is nonnegative and D>0. If D=0 and the bound already fits the margin, this particular drift constraint imposes no finite expiry; other model assumptions still do. If the numerator is negative, no reuse is certified. For multiple pairs sum their budgets and slopes; for changing proposals use uniform worst-case directional factors over an explicitly bounded admissible set, or recalculate the expiry per proposal. This is a sufficient lifetime, not a lower bound on necessary refresh cost.

The key point: arbitrary drift entirely inside the retained core has zero contribution to either leakage drift. Provided the new core is accurately obtained, it does not require a basis refresh. Conversely a stable subspace with an outdated core can give incorrect gains. In the exact retained-direction case the leakage terms vanish for the specific interaction, even if the global residual is large. Spectral separation is a useful possible source of leakage/transport bounds, not itself an admission condition.

## 4. The spectral discriminator for WP03

Let Pt,Qt be optimal current left/right rank-r projectors and tau_t the current tail. Orthogonal projectors are contractions, so

$$
\|H_t-PH_tQ\|_2\leq
\tau_t+\|H_t\|_2(\|P-P_t\|_2+\|Q-Q_t\|_2).
$$

Subtract and add Pt Ht Qt, telescope the projector differences, then use the SVD residual. With valid angle bounds from Wedin, Davis-Kahan via symmetric dilation or a directional variant, this supplies an alternative residual upper bound. Obtain the exact theorem, separation, constants and required measurement access in WP03 before inserting any such bound. This elementary comparison does not claim that gap-aware refresh beats direct leakage: it may be more pessimistic or more expensive.

The WP03 experiment must compare actual affordable, versioned upper bounds, not offline oracle angle measurements. Hold the same observation access, finite-update model, admissible proposal distribution, coverage and failure risk; vary rank, tail, gap, core drift and cross-block mixing independently. Baselines: direct exact interaction query, fixed projected core and direct leakage, incremental spectral refresh, directional perturbation refresh. Separate offline evaluator from online certifier. Charge source acquisition, error estimation, core refresh, basis refresh and computation. A valid spectral method must win on decision-conditioned reliability and total cost, or be rejected for that regime.

## 5. Immediate boundary

The contracts above are author-derived real-analysis arguments and elementary operator algebra. They are not Lean results or scientific certification. No novel general communication theorem, empirical spectral advantage or operational guarantee is established. The finite fixture checks the ordered regrouping and a rational two-block leakage example, not the full analytical theorem. WP01 continues with explicit theorem profiles, proof checking and certification routing. WP03 may prepare the source-specific theorem/certificate comparison without blocking on unrelated literature. Do not reopen general acquisition complexity as a prerequisite.
