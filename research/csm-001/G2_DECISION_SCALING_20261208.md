# CSM-G2-WP43L: scaling the acquisition of decision-sufficient knowledge

Analytical candidate extending admitted WP43K #4202 merge f9e2df8174e1c2237491f5533682f2e63ccad90b and public #4203 merge 33b9ce0314946b2a2089c890f19d0d0f3d851cf4 (live readback). Shift from constant-size certificate refinements to an asymptotic acquisition separation. Classical concentration, KL chain rule and Fano are ingredients, not novelty claims. The result concerns a specified conservative physical family, not a general intelligence or thermodynamic theorem.

## 1. A scalable physical family and equal access contract

Take d independently addressable copies of the WP43G half-filled six-site conservative ring. Each has twenty microscopic configurations; the joint configuration space has cardinality 20^d. A fixed unknown vector theta in {-1,+1}^d specifies local preparation laws, not individually exposed microscopic states. Each query selects a cell i and field u in {-1,0,+1}, draws that cell afresh from its fixed preparation law, makes one physical common-clock transition, and reports only the binary success label K (absolute cosine coordinate less than two). All queries count as one scalar observation, even when adaptively scheduled. Independent fresh local preparations are an explicit resource assumption. No free batch observations, latent state labels, parallel query discount, or access to theta is allowed. This scales the earlier exact local physics by a decoupled product, not by taking an interacting thermodynamic limit.

Write p_(theta_i,u) for the exact success probability. The WP43G oracle has p_hi=3653/11536, p_lo=731/2884 and p_0=115/412, with opposite fields favored in the two preparations. Let Delta=p_hi-p_lo=729/11536 and m=(p_hi+p_lo)/2. A global action chooses one common field for the population, with objective the average success

$$
v_\theta(u)=\frac1d\sum_{i=1}^d p_{\theta_i,u}.
$$

This equals the expected reward of applying u to a uniform random cell, or the expected average reward if the same field is applied to all cells. The latter deployment would itself cost d local interventions; that cost is not part of the measured calibration budget. The decision class has only three actions. The contrast v(-1)-v(+1)=Delta sum_i theta_i/d. Flipping any coordinate changes it by 2 Delta/d. For odd d a single coordinate can be pivotal to the unique best field when the other signs balance (m>p_0). Thus the local parameters are not merely unrelated nuisance bits, though their individual effects shrink at fixed tolerance.

Two distinct accuracy contracts use exactly the same scalar observation interface:

* Decision: output a common field with regret <=epsilon with probability >=1-delta for every theta.
* Prediction: output an estimate of every local action success probability to uniform absolute error <=epsilon with probability >=1-delta for every theta.

The second contract is only a small portion of full predictive modeling, so a lower bound here also applies to any more demanding model that can answer those local queries. It is intentionally a stronger task than the first. We do not infer a lower bound for every model-based decision algorithm.

## 2. Dimension-free decision acquisition

For each field acquire n independent binary outcomes using independently uniform random cell indices. Their marginal law is Bernoulli with mean v_theta(u). The learner need not know the model family, cell labels, kernels or theta; it only accumulates success and trial counts for each field. Hoeffding and a union bound over three fields establish simultaneous error at most r=sqrt(log(6/delta)/(2n)) with probability >=1-delta. For the empirical maximizing field a, an explicit regret certificate is

$$
e_a=\max\left(0,\max_{u\ne a}[\widehat v(u)-\widehat v(a)+2r]\right).
$$

Since a maximizes the observed mean, e_a<=2r. Taking n>=2 log(6/delta)/epsilon^2 guarantees the desired decision. The total number of scalar queries is 3n, independent of d. Six integer counters suffice for the retained learned statistics, costing at most 6 ceil(log_2(n+1)) bits under fixed-width encoding. This excludes the code, constants, transient index generation and random seed state; a random cell address itself needs order log d bits. The reference implementation separately retains a tabular comparator, not part of the pooled learner's own statistical summary.

## 3. Information lower bound for uniform local prediction

Fix 0<epsilon<Delta/2. If every local probability is estimated within epsilon, the value for field -1 at each cell distinguishes p_hi from p_lo by a midpoint threshold. Hence a uniformly successful predictor decodes all d signs. Let theta be uniformly random over the 2^d possibilities, and include any independent algorithm random seed in the transcript. A predictor succeeding for every theta with probability >=1-delta has average sign-vector decoding error at most delta. Fano's inequality (condition on the error bit, then count the possible wrong vectors) gives

$$
I(\theta;\mathcal T)\ge [(1-\delta)d-1]\log 2.
$$

For a query at a known history, the chosen index and field are determined by the history and independent algorithm seed; the binary outcome depends only on the chosen sign and field. For nonzero field compare either outcome law to Bernoulli(m). The identity E D(P_theta||Q)=I(theta;X|history)+D(P_mix||Q) for fixed comparison law Q implies the conditional information gain is bounded by the expected divergence to Bernoulli(m). Using log x<=x-1 gives D(Bern(p)||Bern(m))<=(p-m)^2/[m(1-m)]. Thus each query contributes at most

$$
C=\frac{\Delta^2}{4m(1-m)}=\frac{531441}{108487615}
$$

nats; field zero contributes none. The conditional chain rule gives I(theta;T)<=NC for any adaptive algorithm with at most N scalar queries (pad a stopped transcript with deterministic symbols). Therefore

$$
N_{\rm pred}\ge\frac{[(1-\delta)d-1]\log 2}{C}.
$$

This holds even if the predictor knows the two preparation laws and chooses the best adaptive query schedule; the true sign vector remains unknown. The numerical integer lower bounds below use log 2>56/81 by the first two positive terms of the atanh series. The theorem is a worst-case fixed-budget lower bound, not an observed failure rate or a lower bound on average stopping cost without a separate argument.

The same decoding argument bounds the retained predictive representation: if a B-bit summary alone, with common public constants and independent random seed, supports the full predictor, I(theta;summary|seed)<=B log 2. Thus B>=(1-delta)d-1. No free side information or extra access to the world may substitute for the summary during decoding.

At fixed epsilon and delta the ratio of the upper bound on decision acquisition to the lower bound on predictive acquisition is O(1/d). This establishes a vanishing ratio for optimal costs as well (the decision algorithm is feasible and the predictive lower bound applies to every eligible predictor). It also separates statistical summary size. It does not establish a comparable ratio for exact decisions at vanishing gaps, unrestricted policy classes, or all objectives. A model-based algorithm that estimates only the pooled action values can achieve the same dimension-free decision rate.


## 4. Separation with variable accuracy

Let nu_theta be the two WP43G local preparation laws and nu_bar their equal mixture. The admissible family also permits nu_(theta,a)=(1-a)nu_bar+a nu_theta for 0<a<=1, using one common dilution parameter a. Linearity of the physical probability law gives nonzero-field success means m plus or minus a Delta/2, while field zero remains fixed. The same upper bound for decision acquisition needs no knowledge of a.

For 0<epsilon<=Delta/4 choose a=4epsilon/Delta. Then the two local response means differ by 4epsilon, so uniform prediction at error epsilon still decodes all signs. The per-query information bound becomes 4epsilon^2/[m(1-m)]. Consequently, for fixed delta in (0,1/4] and d>=4, the worst-case predictive cost is Omega(d/epsilon^2), whereas the decision cost is O(log(1/delta)/epsilon^2). In particular the ratio is O(1/d) at fixed confidence uniformly in this accuracy range. This is a lower bound across the stated family of diluted preparations; it is not a claim of that accuracy dependence for learning a fixed two-point family with an arbitrarily small tolerance.

## 5. Frozen matched learning experiment

Use undiluted local preparations and d=16,256,4096,65536. For each size fix eight populations with positive-sign fractions 1/8,2/8,3/8,4/8,4/8,5/8,6/8,7/8, randomly permuted using standard-library Random seeds 9001+seed. The observable acquisition uses random uniform indices (12011+seed), exact rational Bernoulli sampling (7117+seed), and 32768 queries per field. The oracle marginalizes the exact hidden configuration and one physical transition; no latent label is supplied. Each query counts once. The learner and comparator receive the same 98304 observations. The table comparator retains cellwise success/sample counts and predicts each cell with its empirical mean, using pooled fallback means on unvisited cells but issuing no uniform guarantee for them. Its action is the maximizer of the average predicted cell reward. This is a natural plug-in baseline, not a minimax-optimal full predictor. The full-prediction lower bound does not rely on this baseline.

Use epsilon=.02, delta=.05, with outward rational radius sqrt(5/(2*32768)), rounded upward at denominator 2^24. Since log(120)<5, this is a valid union-bound radius for all three pooled means. It equals 146543/16777216, about .0087346435. Twice the radius is below .02; thus all runs issue a certificate by design, and all 32 exact-optimum observations are additional evaluator outcomes, not proof of a zero-regret guarantee. For the table simultaneous intervals, use the minimum observed cell/field count and radius with log(120*d) bounded above by bit_length(120*d). The same confidence event supports its conservative regret certificate. This table route is not the only valid way to certify its chosen action: pooled or weighted concentration may be much sharper.

| Cells | Pooled queries | Pooled exact optimal / 8 | Table exact optimal / 8 | Table max-error <=.02 / 8 | Mean table maximum error | Universal predictive query lower bound |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 16 | 98304 | 8 | 8 | 1 | .027495942 | 2005 |
| 256 | 98304 | 8 | 8 | 0 | .133771031 | 34183 |
| 4096 | 98304 | 8 | 8 | 0 | .746532594 | 549036 |
| 65536 | 98304 | 8 | 8 | 0 | .746532594 | 8786678 |

At every size the pooled decision certificate is <=.02. None of the table comparator's uniform intervals or conservative table-derived regret bounds meet .02. That is not evidence that tabular decision making fails: its exact chosen action is optimal in all cases. At d=65536 the worst-case lower bound for uniform local prediction is at least 89.38 times the demonstrated sufficient pooled query budget; the full predictive target also needs at least 62259 retained bits, versus six 16-bit counters (96 bits) for the pooled statistical summary. This is a theoretical fixed-width summary comparison, not measured Python memory usage or total agent state. The calibration cost includes one queried local transition per observation, but preparation overhead, address generation, model computation and physical implementation costs have not been quantified. The cohorts are fixed synthetic diagnostics, not empirical measurements or estimates of worst-case error probability.

## 6. Remaining scientific boundary

The separation is for a three-action mean-reward objective, independent local resets and individually addressable conservative cells. No claim is made of scalable unknown-model learning in an interacting evolving world, arbitrary objectives, thermodynamic resource optimality, novelty or independent certification. The observer's data statistics are dimension-free because the decision is a pooled mean, not because the physical model is universally compressible. The strongest next test is a family of many context-dependent decisions with interactions between cells, and learned shared continuation features rather than a fixed aggregate known in advance. Match regret, confidence, acquisition cost, computation, memory and admissible information against model-free and model-based methods; include pooled baselines that can exploit the same structural knowledge.
