# CSM-G2-WP43M: learning shared continuation relationships

Analytical candidate extending admitted WP43L #4212 merge c7a14624c3c5c5e0652ee3cae49b1ca2b40a9b14 and public #4213 merge a34c3cf0252ea5c0b3b918d2c9c94e4a6e5d9322, live readback. Classical locality, Walsh expansion, concentration and dynamic programming are ingredients. No novelty, independent certification or general intelligence theorem claimed.

## 1. Connected physical family

Take an even ring of d>=4 sites with d/2 particles. Label its even pairs j by sites (2j,2j+1), with indices modulo d. Initially each pair contains one particle, on its left site with probability q_j/16. These preparations are independent across pairs. First apply controlled random transpositions on all even bonds, then on the odd bonds (2j+1,2j+2). Each layer comprises disjoint bonds; layers overlap. Binary control bits a_j and b_j select unknown swap probabilities e_j(a_j)/16 and o_j(b_j)/16. Swapping equal occupations is a null operation. Every realization conserves particle number. The physical graph is connected; this is a finite-depth conservative exclusion circuit, not a Gibbs-interacting thermodynamic limit or autonomous infinite-horizon dynamics.

The learner knows geometry, two-layer depth and local light cones, but not preparation probabilities, bond probabilities, or which terms vanish or matter. A calibration query independently prepares the system, prescribes a full action word (with only the three local bits specified and all other bits padded arbitrarily), and reports one terminal occupation bit at a specified site. All scalar observations are charged. The exact local marginal can be sampled in simulation without generating unobserved occupations, because its backward cone has only three controls. The full physical run and exact local marginal are independently checked. No hidden states or rates enter the acquisition or optimization routines.

There are 2^d action words. A new objective, supplied after calibration, is any real weight vector w with sum_i |w_i|<=1, maximizing V_w(a,b)=sum_i w_i E[X_i terminal]. Equivalently normalize any nonzero weights by their L1 norm. These are signed linear terminal objectives, not arbitrary nonlinear rewards, new sensors or arbitrary longer histories. All objectives and action words use the same preparation and causal contract.

## 2. Shared representation, acquisition and transport

The output sites on odd bond j depend only on three bits (a_j,a_(j+1),b_j). Let f_i(k) be the unknown terminal occupation probability for its eight local patterns k. The response locality follows by tracing the last swap backwards through the two first-layer bonds. It does not require knowing the actual rates. In this model the two pre-odd-layer occupation means are x and y; the output means are (1-p)x+py and px+(1-p)y, where p is the odd swap probability. Thus overlapping interventions can create cross terms; they are not an additive collection of single-bond action effects.

Each local response has the exact eight-term Walsh expansion

$$
f_i(k)=\sum_{S\subseteq C_i} c_{i,S}\prod_{j\in S}(-1)^{k_j}.
$$

Acquire n independent scalar outcomes for each of the 8d site-pattern tests. Empirical means form the shared table. A union bound and Hoeffding give, with probability at least 1-delta in each world,

$$
\max_{i,k}|\widehat f_i(k)-f_i(k)|\le
r=\sqrt{\frac{\log(16d/\delta)}{2n}}.
$$

The event covers all local tests; no additional confidence allocation is needed when choosing new objectives or new action words, even adaptively from the acquired data. The observer computes empirical Walsh coefficients, then tries deleting nonconstant terms in increasing absolute coefficient order. It accepts a deletion only if the exact max deviation from the original empirical table is <=tau on all eight local patterns. This data-dependent approximation is an empirical retirement operation, not a proof of exact underlying support or recovery of hidden rates. A sparse list of retained mask/coefficient pairs is emitted; reconstructing the eight values from this list is checked exactly.

Let tilde f be that sparse representation, with maximum measured empirical residual tau_hat<=tau. Uniformly over every possible word and weight vector with L1 norm <=1,

$$
|\widetilde V_w(a,b)-V_w(a,b)|\le r+\widehat\tau.
$$

Consequently if the new policy maximizes the sparse predicted objective, its true regret satisfies

$$
V_w^*-V_w(\widehat a,\widehat b)\le 2(r+\widehat\tau).
$$

The proof adds and subtracts predicted values at the true and learned maximizing words. This simultaneously certifies an uncountable class of normalized linear objectives and all 2^d words with no calibration per objective. For fixed positive target epsilon, set tau<=epsilon/4 and n>=8 log(16d/delta)/epsilon^2. Then the total scalar observation budget is O(d log(d/delta)/epsilon^2), with at most 8d learned coefficients and O(d) count/table slots. Fixed-precision encoded storage costs must include coefficient precision, support indices, context metadata and audit data. This is an upper bound for a locality-aware learner, not a universal lower bound for algorithms learning actions separately.

## 3. Exact composition of an exponentially large repertoire

The value of a full word is a sum of odd-bond factors F_j(a_j,a_(j+1),b_j), obtained by weighting its two output means. For fixed adjacent first-layer bits, optimize the second-layer bit b_j locally (two choices). The resulting factors form a binary cycle. Fix a_0 in turn to each possible value and use two-state path dynamic programming, adding the final cycle factor and backtracking. The algorithm gives an exact maximizing word in O(d) arithmetic operations and O(d) working slots. No enumerating the 2^d words. Signed weights are allowed. The solver requires the declared topology and no additional coupled actuator constraints; an energy or global action budget would change its feasible set.

All calibration, estimation and optimization therefore use polynomial resources in d despite the combinatorial action repertoire. This is not proof of a computational lower bound for black-box planning or a benefit over every model-based method; a correctly specified local model can exploit the same light cones. Nor does it infer topology or discover the whole candidate dictionary from data.


## 4. Frozen synthetic transfer cohort

Use d=16,64,256, three seeds 0..2 per size, with world generator seed 1409+s. The initial left-site probabilities use integers from {2,4,12,14} over 16. Each bond independently has probability 1/4 of an inactive control (same swap probability 3,8,or13 over 16 for both bits); otherwise choose one value from {1,3,5} and one from {11,13,15}, over 16, in random orientation. Unknown rates and preparations are fixed throughout each world's experiments.

Acquire 2048 independent scalar outcomes per site-pattern test with seed 9011+s. Use the exact rational marginal of the physical circuit as simulator oracle, not as learner input. After training, generate 40 new signed objectives with seed 17041+s: 24 dense random signs, eight single-site signed objectives, eight eight-site signed objectives. Normalize by L1 norm. No target-specific data is collected. Compare the sparse learned representation (empirical residual tolerance .02), the uncompressed local empirical table and its additive Walsh truncation (constant and degree-one terms). All methods use identical observations and the same exact cycle optimizer. The oracle comparator uses exact physical means. Use delta=.05 per world, not a simultaneous .05 failure budget over nine worlds. Since log(320*256)<12, use outward rational radius sqrt(12/(2*2048)) at denominator 2^24. The final regret certificates are all below .15; the largest is .148048163. Observed exact regret can be much smaller than this conservative guarantee.

| Sites | Scalar queries/world | Retained terms / candidate terms (3 worlds) | Retained higher-degree terms | Sparse exact optima / 120 | Sparse mean regret | Sparse max regret |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 16 | 262144 | 185 / 384 | 53 | 120 | 0 | 0 |
| 64 | 1048576 | 849 / 1536 | 248 | 113 | .000055949 | .002929688 |
| 256 | 4194304 | 3229 / 6144 | 922 | 81 | .000217056 | .01171875 |

| Sites | Additive mean regret | Additive max regret | Full local table mean regret | Full local table max regret |
| ---: | ---: | ---: | ---: | ---: |
| 16 | .022812907 | .17578125 | .000008138 | .000976563 |
| 64 | .023614502 | .146484375 | .000149536 | .002929688 |
| 256 | .018089040 | .0703125 | .000283941 | .01171875 |

Across the nine worlds the sparse representation selects exact optima on 314 of 360 objectives, with maximum regret .01171875. It retains 4263 of 8064 candidate coefficients, approximately 52.86 percent, including 1223 terms of degree at least two. The additive model chooses only 95 exact optima and misses important interactions. The full local table chooses 303 exact optima and is broadly comparable; small differences are finite sample effects, not proof that compression improves learning in general. The retained term count is not a measured memory footprint. The sparse representation plus its context and error bound can support the solver; the implementation materializes the local tables for optimization and retains counts for audit and baseline evaluation.

The budget is scalar observations, not total physical or computational work. In the literal circuit each query requires a fresh preparation and two layers across d sites, hence O(d) elementary physical operations per observation if all bonds run. No parallel discount is used for observations; preparation, action addressing, and total physical work are not priced here. The simulator exploits exact causal marginalization, not hardware results. The theorem concerns the same causal contract and objective class; it does not generalize to altered preparation, deeper dynamics or nonlinear observables without new evidence.

## 5. Verification and next gate

Four dependency-free regression groups check exact physical marginals against full enumeration (including particle conservation), exact cycle optimizer against exhaustive words, sparse reconstruction and outward confidence radius, and the frozen 360-objective cohort. The proof is an analytical candidate; no independent certification. The next consequential test is to remove the supplied causal cone: infer a sufficient dictionary from interventions with controlled false exclusions, use deeper interacting histories, and compare with strong locality-aware model-based and model-free baselines under matched observation, computation and memory budgets. Locality may itself be valuable knowledge whose acquisition must be charged.
