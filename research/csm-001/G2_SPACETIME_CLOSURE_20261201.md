# CSM-G2-WP32 — space-time entropy, local observation closure and block inverse energies

Internal candidate; originality UNADJUDICATED, no MATHCERT. Continues WP31 protected merge 7d10145d44510b528d04930b67b409c650657efa. Its three research/test blobs were verified identical on protected base 6a1e157e3622039d8881886ddeba5aa28d9240c9. No claim that static posterior uniqueness alone implies dynamical closure.

## 1. Boundary entropy for genuine conservative dynamics

Take a finite graph region V with physical exchange edges of maximum degree Delta and Ising interaction edges of coupling magnitude at most beta. They need not be the same edges. Exterior spins are fixed and two descriptions P,Q differ only in those boundary spins. There are b interaction edges from V to its exterior; write d_i for their multiplicity at site i. Work in the same fixed occupation-count sector, sigma_i=2x_i-1. Each internal physical bond has its own unit-rate Poisson clock; on a ring or the finite square bilayer of WP24 these are the actual local exchange opportunities. At a clock resample its two occupations from the corresponding conditional Gibbs law, preserving their sum. The transformed lower layer of WP24 does not change the intralayer pair energy when expressed in physical spins, and vertical exchanges preserve the total physical count. The theorem applies to finite square bilayers with opposing fixed exterior layer biases, not to incompatible count sectors or an already constructed infinite dynamic phase mixture.

Initialize each description with its canonical Gibbs law. The log unnormalized weight ratio is bounded in absolute value by 2 beta b, so normalization gives H(P_0|Q_0)<=4 beta b. Use a marked path law retaining the common-law Poisson clock schedule and the placement chosen at each event (including holds). Conditional on a common state just before an event, equal occupations give identical deterministic updates; for an active edge {i,j}, the log placement odds differ by at most 4 beta(d_i+d_j). Indeed changing a boundary spin changes the energy difference of the two placements by at most 4 beta per incident interaction. Two Bernoulli laws whose log odds differ by a have log probability ratios of magnitude at most |a|, by the derivative of log logistic and its complement. Their conditional relative entropy is therefore at most |a|. Conditional chain rule over the marked clock schedule, then expectation over independent clocks, gives

$$
H(P_{[0,T]}|Q_{[0,T]})\le 4\beta b(1+\Delta T).
$$

The same upper bound holds for the unmarked paths by data processing. More explicitly sum d_i+d_j over internal physical edges is at most Delta b. There is no monotonicity assumption on the conservative evolution. Positive rates on the same active moves and positive initial masses on the same sector are essential; different conserved sectors can be singular. A reflecting reference which forbids original crossings cannot be substituted into this entropy proof.

At H sequential observations within [0,T], measure a chosen site's occupation through the WP25 channel: erase with probability 1-t, otherwise positive with probability 1/3+x/3. The times and sites may be predetermined or chosen by a common nonanticipating policy from previous outputs and independent random seed; condition on the shared seed, and require exactly H observations before T. No hidden-state information is given to the policy. Denote the two one-step hidden occupation predictions given the common observed history (including seed) by p_j,q_j. Observed conditional relative entropy is t times the Bernoulli divergence of parameters 1/3+p_j/3 and 1/3+q_j/3. Pinsker with natural logarithms and chain rule, followed by data processing from marked paths plus independent observation noise and seed, yield

$$
\sum_{j=1}^H \mathbb E_P(p_j-q_j)^2
\le \frac{18\beta b(1+\Delta T)}{t},\qquad t>0.
$$

For a uniformly sampled observation index J independent of the experiment, its expected squared error is at most the right side divided by H; the probability of error greater than epsilon is at most that divided by epsilon squared (cap at one). If H grows proportionally to |V|(1+T) with bounded degree and t fixed, this is a surface-to-volume bound even for growing T. It does not ensure a small error at any chosen index, uniform errors on all histories, smoothing of unobserved modes, or an infinite-space-time posterior Gibbs uniqueness theorem. It controls actual prediction from histories under P against the alternative boundary model Q. No assertion about the optimal observation density is made.

## 2. Finite-speed observation closure at fixed physical horizon

A second construction does not require absolute continuity of paths. On a finite ring or finite bilayer, include both interaction and physical edges in a graph metric. Let the maximum physical degree be Delta and maximum interaction degree J. A local update on an edge reads its two endpoints and their interaction neighbors, at most 2+2J sites, each within graph distance two of either updated endpoint. Let V be a retained spatial region. Initialize a reference process with the exact marginal of the true initial law on V; freeze exterior bits to any fixed assignment and suppress physical exchanges crossing V. Internal clocks and heat-bath uniforms are shared with the true process. The retained process conserves its initial local count (a mixture of count sectors in general). We do not assume the actual retained marginal evolves as this reflecting process.

Suppose all queried sites (including prediction targets) have graph distance at least d>=1 from V complement and all query times lie in [0,T]. Put m=ceil(d/2) and a=Delta(2+2J). If a true and reference queried bit differ, trace a backwards dependency chain through a most recent incident bond event to a differing read bit, or to a missing crossing update. Crossing updates can be traced to their outside endpoint; a common update with identical read bits cannot disagree. Initial bits agree in V, so a chain reaches the exterior. Each step travels at most two edges, hence at least m events are needed. For the first m backwards steps there are at most a choices per step. For any specified sequence of bond clocks, the expected number of ordered, distinct Poisson events in [0,T] is T^m/m!, also for repeated clocks by factorial moments. A union bound proves a mismatch probability at any one fixed query at most min(1,(aT)^m/m!). For M fixed queried site-time pairs, coupling and common independent observation noise give joint total variation at most

$$
\delta=\min\{1,M(aT)^m/m!\}.
$$

This is a sufficient finite-horizon spatial certificate, not a diffusive-time propagation speed; the bound uses microscopic T, and does not control arbitrary adaptive queries outside the prescribed list. Arbitrary exterior frozen bits are allowed. The reference is computable for a ring using the exact count-mixed initial marginal by the WP24 pinned transfer recurrence. It is not necessary to assign an artificial fixed local count in the initial marginal. The number of retained sites, not the total microscopic sector, determines the reference state size. Computation may still be exponential in that retained size.

For joint observed history Y and target Z (finite collection of hidden or fresh observed bits), total variation delta bounds the actual-law mean posterior TV by 2 delta: add and subtract Q(Y)P(Z|Y) in the conditional L1 sum, then use marginal TV contraction. Equivalently this proof uses P(Y)Q(Z|Y) and the triangle inequality, with an arbitrary Q conditional on zero-mass histories. For conditioning on a specific event E of positive probability under both laws, the conditional TV is bounded by min(1,2 delta/max(P(E),Q(E))) using the same normalization identity; positivity under Q follows if delta<P(E). Thus rare histories remain costly for uniform accuracy, whereas mean accuracy incurs no evidence denominator. The statement covers filtering and smoothing of the prescribed space-time target list. No arbitrary microscopic observation words at diffusive horizons follow from it.

## 3. Block-local inverse energy, avoiding the global slow mode for centered sources

Write E for the physical Dirichlet form and H=-G on the mean-zero sector. For a local block B use only internal physical bonds, generator G_B, and conditional Gibbs expectation Q_B given the exterior. On each fixed exterior/count fiber the connected interval dynamics is reversible and irreducible (singletons cause no nonzero residual). For any local source f_B let u_B=f_B-Q_B f_B. Compute the conditional Poisson energy e_B=E[<u_B,(-G_B)^(-1)u_B>_fiber], using the mean-zero inverse in each fiber. Conditional Poisson duality gives |<u_B,v>|<=sqrt(e_B E_B(v,v)). For weights a_B and a family of blocks in which each physical bond belongs to at most rho internal edge sets, Cauchy-Schwarz and summation imply

$$
\left\|\sum_B a_B u_B\right\|_{-1}^2\le \rho\sum_B a_B^2 e_B .
$$

No global spectral gap enters this fast part. For a trial v in WP31's variational bound, decompose the residual R=W+Gv as sum_B a_B u_B plus a centered remainder R_0. With certified global gap g>0,

$$
\|W\|_{-1}^2\le 2\langle W,v\rangle-E(v,v)
+\left(\sqrt{\rho\sum_B a_B^2 e_B}+\sqrt{\|R_0\|_2^2/g}\right)^2 .
$$

This is a direct consequence of the exact residual identity and triangle inequality in the inverse-energy norm. Several block families can be bounded separately and combined by the same triangle inequality. For all translated intervals of length ell, rho=ell-1. If the residual is entirely a sum of conditional centered local sources, its inverse energy is bounded without any global slow-mode penalty. Otherwise only the remainder uses the global gap. The minimum with previous valid upper certificates is valid; improvement is not guaranteed.

For an explicit nearest-neighbor homogeneous ring application, use W=sum_i a_i w_i from WP26, w_i=psi_i-1/2-d(x_i-1/2), d=Psi'(1/2), and length-three centered intervals. The conditional mean q_i=Q_i w_i depends only on the triple count and the two adjacent exterior bits. For each of four endpoint assignments and each count 0..3, solve the small conditional Poisson system with at most three states, using internal exchanges and fixed exterior bits. The expected local energy is computed by the five-site canonical marginal. The remainder sum a_i q_i is centered when sum a_i=0; its squared norm is computed from translated cylinder pairs with at most ten bits via WP30 integer transfer and WP31 translation-reduced Gram. Hence for fixed support the arithmetic complexity is O(N^2 K), excluding integer bit complexity. The zero-trial block certificate for W may be compared directly to WP30 and WP31. This is a block-local construction, not a proof that all physical nonlinear residuals have small uncentered remainder. For exact rational evaluation of the combined bound use upward rational square-root enclosures.

## 4. Boundaries

The dynamical entropy budget and the finite-propagation certificate apply to actual finite conservative exchange models with interactions, including finite bilayers, but establish different restricted prediction contracts. They do not constitute a single finite-dimensional transport-plus-phase algebra on diffusive space-time scales. The block construction reduces reliance on the global gap only for explicitly centered sources. No claim of optimality, MATHCERT certification or G3 promotion. Next: exploit scale-dependent block conservation to control the uncentered residual and derive a genuinely diffusive-horizon joint space-time observation theorem.


## 5. Reference evidence

Exact rational finite canonical line filtering (four sites, two particles, aligned weight 4, opposing fixed boundary spins, uniform discrete marked bond opportunities) verifies stationarity, detailed balance, observation-chain relative entropy and the lower bound from Pinsker. Five readings at sites 0,2,1,3,0 with reveal probability 1/2 yield cumulative expected squared hidden prediction difference approximately 0.4269232555 and observation relative entropy 0.04776806168 nats (entropy logs floating); the Pinsker lower bound is 0.04743591727 nats. This is a finite discrete marked-clock check, not a simulation or replay of the continuous-time theorem. For five fixed queries at microscopic horizon 1/4 on a ring (physical and interaction degree two), the causal joint-TV upper bounds at distances 20,28,36 are respectively approximately 0.081362,0.000274322,0.000000302561 (rounded upward). These are theorem evaluations, not empirical coupling errors.

At the exact period-six cosine with lambda=(17/16)^2, integer transfer and local conditional Poisson solves yield:

| N | Centered-block inverse-energy upper | Remainder variance | Combined block upper |
|---:|---:|---:|---:|
| 6 | 1.642054 | 0.247478 | 124.083054 |
| 24 | 5.716585 | 0.638637 | 12459.692173 |
| 48 | 11.187961 | 1.322413 | 108118.065185 |

Displayed values rounded upward. The N=48 calculation uses only five-site local tables, at most ten-site paired marginals and integer transfer, not enumeration of 32,247,603,683,100 states. The N=6 bound is worse than WP30's zero trial, and at N=24,48 the combined bound improves on the zero trial but not on WP31's enriched upper (3749.976021 and 35923.801950). Retain the minimum of all valid certificates. The calculation exposes the remaining slow block-mean contribution; it does not certify small macroscopic transport error. The exact local conditional inverse at N=6 is checked against full-sector Poisson inversion at four factors, including the upper bound on the fast component separately. Four scoped regression groups pass, including finite line entropy/conditional squared risk, causal bound arithmetic and dependency geometry, exact conditional-block energy/variance and larger sector local transfer. No global or infinite-volume empirical replay is implied.

Execution recovery: shared CHAD fetch/worktree operations timed out; the research branch was instead created through the GitHub connector from the observed protected base, with prior dependency blob identity checked. The candidate was replayed in a separate sparse directory using exact-commit contents via authenticated GitHub API, without modifying shared checkout or other running work. Local captures are not independent execution attestations.
