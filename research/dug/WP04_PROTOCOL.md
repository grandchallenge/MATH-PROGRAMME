# DUG-WP04 — Frozen cohort 1: nonlinear versioned composition

Frozen before first execution. Steward direction and [execution #4115](https://github.com/grandchallenge/MATH-PROGRAMME/issues/4115). WP01 contracts admitted via PR #3991; WP03 #3994 remains candidate. This is a controlled first multi-agent test, not a field deployment, certified numerical proof or final benchmark acceptance.

## Objective and access

Source-pinned PGLib-OPF IEEE 118/300 data at revision dc6be4b2f85ca0e776952ec22cbd4c22396ea5a3, file hashes in executable. Use reduced linear DC sensitivity L, rescaled to spectral norm two; partition columns cyclically into four disjoint agent blocks. The nonlinear collective objective is to minimize

$$
\phi(f)=\sum_l\log\cosh(f_l),\qquad f=\sum_i L_i x_i.
$$

Independent hard constraints are each local box |x_i|<=1 componentwise and public flow envelope |f_l|<=cap_l, where cap_l=max(.15,1.15|f0_l|+.03). These are constructed normalized constraints, not physical line ratings, AC feasibility or operational grid safety. Initial x coordinates uniform [-.6,.6]. Public model and initial state/snapshots supplied; no privacy or decentralized networking claim.

Each agent independently constructs a local proposal from a committed common flow snapshot, its own coordinate state and local gradient; direction is negative gradient plus seeded relative .15 random unit perturbation, step multiplier sampled from {.6,1,1.6,1.95} times the quadratic upper-curvature directional step, clipped to local box. Backtrack up to ten times for positive local gain. Proposals may be stale on arrival. Issue once per agent per tick for 40 ticks, delivery delay uniformly integer from 0 through maximum delay (0,1,3). Drain all due messages each tick, reject own-block version mismatch, retain newest due proposal per agent, and process groups atomically at current coordinator version. Flush delayed arrivals. This is discrete-event asynchronous proposal delivery with serialized commits, not arbitrary concurrent execution. No externally changing objective or failure/retry model in cohort 1.

## Certificates

Let d_i=L_i u_i, snapshot f_s, stale gain g_i=phi(f_s)-phi(f_s+d_i). Since Hessian of logcosh is bounded between zero and one, current unilateral gain is at least g_i-||f-f_s||_2 ||d_i||_2. Proof: integrate the gradient difference along the segment from f_s to f at the two translated endpoints; the gradient difference under translation by d_i is bounded by ||d_i||_2. The local lower bound for a whole group is the sum of corrected gains minus the sum of pair products ||d_i|| ||d_j||. This follows by sequential telescoping and gradient Lipschitz; it accounts for all finite interactions, without a pairwise truncation assumption.

Fixed geometric certificate uses leading rank-six SVD of H_ij=L_i^T diag(sech^2(f0)) L_j and its exact-real reference tail. Pair correction is minus the projected bilinear term, less the directional reference-tail error and Hessian drift allowance

$$
\min(1,M_3(\|f-f_0\|_\infty+
(\|d_i\|_\infty+\|d_j\|_\infty)/2))
\|d_i\|_2\|d_j\|_2
$$

where M_3=4/(3 sqrt(3)) bounds the third derivative of logcosh. This follows from the pair double integral, Lipschitz Hessian, and range [0,1] of Hessian weights. Include the WP01 ordered third-difference remainder for all higher-order effects, bounded for each distinct triple by M_3 times the minimum of the three products with one infinity norm and two Euclidean norms. This is valid for shifts along the line-flow vectors, even though their images overlap, because shifts in the product action blocks commute. Reference drift is recalculated per committed snapshot, no basis refresh. Each candidate lower bound checked against actual finite gain offline; no actual gain used in choosing a certificate.

Hard feasibility independent of gain: own block version unchanged ensures local box, and sufficient public envelope is max_l |f_l|/cap_l + sum_i max_l |d_i,l|/cap_l <=1. Exact methods check actual envelope. All committed groups independently checked for nonnegative objective gain and both hard constraints. Tolerances 1e-10 (commit) and 1e-8 (lower bound); float64 diagnostic, not verified arithmetic.

## Frozen methods and outcomes

- Local: enumerate nonempty subsets of eligible due proposals, choose highest strictly positive certified lower bound with sufficient envelope, else defer.
- DUG: same local rule, if none certifiable request pair signatures, choose highest positive geometric lower bound satisfying envelope; if still none, acquire raw eligible action vectors and select exact best feasible subset.
- Sequential: exact revalidation of each eligible stale proposal in ascending agent order against the evolving current state, commit if beneficial and feasible.
- Central: exact best feasible subset of eligible due proposals including empty subset. This is the best immediate subset under supplied proposals, not globally optimal or unconstrained centralized optimization. It may generate different subsequent trajectories.

Methods share exogenous initial states, delays, local random directions and multipliers, but have independent state trajectories; no claim of same action values after divergence. All subsets enumerated (at most 15). Diagnostic naive accept-all counterfactual measured on each policy trajectory, never committed. Report final normalized improvement and worst path, accepted proposals/groups, stale drops, naive harm/constraint counterfactuals, exact/local/geometry tests, violation counts and full objective/constraint trajectory. Primary scientific comparison: DUG versus sequential and central in realized objective improvement and cost; local-only establishes value of escalation. No target passed merely by lower traffic while losing benefit. Report all outcomes, no post-result tuning of this cohort.

72 paths = two cases x three seeds (501,502,503) x three delay regimes x four policies. 40 issue ticks plus flush. Source freeze SHA-256 2768f8e5837d18b576265a7545308068af2fe50c1a0b0649a0eee79b340e3ed6. Python 3 NumPy 1.26.4, OPENBLAS_NUM_THREADS=1. Freeze commit before execution; any defect repair separately documented and original preserved. No held-out generalization claim from these constructed cases.

Logical cost: 8 bytes per flow snapshot component per issue per agent, 24 bytes metadata per issue, local five scalar messages 40 bytes per eligible proposal, pair two rank-six projections plus two scalar slots, raw action vector transfer once per proposal if exact path, accepted raw action commit transfer only when not already received, basis and singular values plus tail distribution once per path. Common public model and initial state excluded, model construction/SVD and actual runtime/network not measured; exact test counts and certificate tests as computational proxies. Snapshot delivery shown separately; include it in total. Local scalar messages supplied at delivery, no extra query IDs/results/framing/acknowledgments; no claim of complete wire accounting. Coordinator maintains flow from committed raw actions; no free private scalar oracle. No spectral discovery arm in cohort 1; first establish value of the fixed geometry/composition hierarchy and determine actual bottleneck.
