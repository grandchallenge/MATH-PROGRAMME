# CSM-G2-WP43F: recurrent observer calculus and decision-valued acquisition

Analytical candidate following WP43E #4113 merged 1cec0f4f08df4cf431f649409c01031a05d81cfb and public #4114 merged 1315f817152a92438a81ab3062e751f7d509f772, heading verified live. Separate constructive lane, not a replacement for WP52 phase-resolved transport or outstanding source-semantic review. Classical finite partially observed control, finite-state controller synthesis, and simulation bounds are ingredients, not originality claims.

## 1. Physical and observer state

Take a finite controlled physical state space X, transition kernel P_u, and selectable sensor kernels K_s(z|x). At each of H stages the observer chooses a sensor (including a dummy), receives its finite label, updates a bounded memory cell, chooses a physical action and moves to the next stage. The observer has no other private history. Let c=(m,r) be the accessible cell, including retained memory m and any observable remaining resource record r. Time is public. The budget record can itself carry information and must be included in the cell capacity contract; no unpriced archive, action log, or posterior register is assumed.

The operational posterior is b(x|c)=P(X=x|c). Given a fixed designed controller this is a deterministic table of time and c, not a separately maintained copy of the uncompressed posterior. A sensor can temporarily produce a more detailed posterior before compression. On merging memory branches their conditional distributions must be mixed with their actual masses. In general the posterior before compression cannot survive as the operational posterior after compression.

Use finite nonnegative integer resource counters with fixed pathwise initial budgets if hard budgets are desired. Sensor debits must be affordable at the old cell; action debits at the updated cell. Memory encoding may discard labels but may not alter a resource ledger except by specified debits. Include that ledger in the new cell. If a debit depends on a label, every possible branch must be affordable. One can also specify bounded additive expected prices on sensing, memory updates and interventions. Hard pathwise budgets and expected statistical prices are distinct resource contracts; a Lagrange price is not asserted to solve every hard expected-budget problem without a duality argument.

## 2. Exact recurrent occupancy recursion

Let mu(x,c) denote the joint distribution of physical state and accessible cell just before sensing. A stage prescription consists of a sensor s(c), deterministic encoder e(c,z) into an admissible post-sensor cell d, action u(d), and deterministic post-action cell map h(d,u(d)) including any required debits. These maps may depend on public time. Define the unnormalized post-encoder occupancy and next occupancy by

$$
\nu(x,d)=\sum_{c,z:e(c,z)=d}\mu(x,c)K_{s(c)}(z|x),
$$

$$
\mu'(x',c')=\sum_{x,d:h(d,u(d))=c'}
\nu(x,d)P_{u(d)}(x'|x).
$$

The operational posterior at an occupied d is nu(x,d)/sum_x nu(x,d). The map h is not allowed to reveal discarded labels. The two-stage reference below uses h equal to identity, except the comparator that resets all memory after the first physical action.

For a stage prescription g, let C(mu,g) be its expected additive resource price or stage loss, obtained by summing the relevant state, cell, sensor and action costs against these joint masses. Let F_g(mu)=mu'. For a terminal loss l(x,c), define J_H(mu)=sum mu l. The exact design recursion is

$$
J_t(\mu)=\min_{g\in\mathcal G_t(\mu)}
\{C(\mu,g)+J_{t+1}(F_g(\mu))\}.
$$

Here the finite prescription class enforces memory alphabet and budget feasibility. Proof by backward induction: once a stage prescription is fixed the subsequent joint state distribution is exactly F_g(mu), and future feasible prescriptions and expected loss depend only on that joint state. Minimize over all first prescriptions and apply the induction hypothesis. Conversely concatenate minimizing prescriptions, which exist in this finite class. This is an offline design recursion on occupancy, not a claim that a single realized observer knows the actual hidden state or all other branches. At execution it only uses its cell and precomputed prescription. For hard counters the state includes their distribution; the same recursion applies.

The occupancy is essential when memory is lossy: choosing a different encoder changes the beliefs of all histories merged into the same cell. A Bellman recursion optimizing each precompression posterior separately would allow incompatible continuation actions in the same retained cell. The occupancy recursion enforces their common continuation. It can be expensive (finite enumeration grows combinatorially); this result is about correct compositional semantics, not polynomial runtime. Deterministic controller optimality is relative to the specified deterministic class. No assertion about general stochastic encoders or unrestricted randomized budget optimization.

## 3. Information worth acquiring

At a given time and occupancy, define the value of an offered sensor by comparing the optimized continuation with and without the option to acquire it. For loss minimization its net option value is

$$
\Delta_s(\mu)=J_t^{\rm without\ s}(\mu)-J_t^{\rm with\ s}(\mu)\ge0.
$$

Both optimizations include all future resource prices and memory limits. They differ only in the feasible sensor option at that decision (possibly a specified cell). The inequality follows from nesting feasible prescription classes. If a read is forced rather than optional its net advantage can be negative. One may similarly compare a memory-retention option or a physical intervention option. Under an unchanged feasible class, the difference of optimum losses for two budgets is the finite marginal value of that extra resource. These quantities depend on the goal and physical action kernels, not just conditional sensor entropy.

The ordinary mutual information of a reading from posterior b is H(sum b K_s)-sum b H(K_s). It is a useful acquisition diagnostic but does not determine Delta_s. A highly informative sensor of a degree of freedom with little useful response can have zero net decision value. WP43D's inference deficit bounds decision loss from a specified compression; it does not supply the optimizing recurrent encoder. The present recursion constructs the optimal finite prescription under its actual loss and resource contract.

## 4. Learning option values from calibrated kernels

Suppose a fixed finite model and controller class, with total trajectory loss in [0,B], same initial distribution and resource accounting in true and estimated models. Use common feasible prescriptions (hard affordability on every possible label, not estimated support alone). Let each estimated sensor row differ from the true row in TV by at most eps_s, each action transition row by at most eps_p. Couple the state and memory paths until first mismatch, using the same prescription; each stage has mismatch probability at most eps_s+eps_p conditional on matching so far. A union bound yields uniform policy loss error at most

$$
e=B\min(1,H(\epsilon_s+\epsilon_p)).
$$

This also holds for each restricted sensor-option class. An optimal estimated-model prescription has true regret <=2e by inserting its estimated loss and that of the true optimum. Every estimated option value differs from its true value by <=2e. If an estimated positive gap exceeds 2e, its positivity is robust. Selection among multiple fixed classes whose estimated optima are compared has regret <=2e relative to their union. These claims require common loss functionals and feasible classes; prices that depend on estimated kernels (for example KL) need additional continuity/support bounds.

With independent fully labelled calibration samples per row, Hoeffding and a union bound provide a sufficient guarantee. For M scalar probability entries across the rows and n independent draws per row, all entry errors are at most sqrt(log(2M/delta)/(2n)) with probability at least 1-delta. For rows with at most d_s or d_p outcomes respectively, sum absolute errors and halve to obtain eps_s and eps_p, capped at one. This gives consistency of plug-in controller design and its option values under supervised calibration. No identifiability from partial observations alone, efficient exploration, online learning regret or nonstationary kernel guarantee follows.

## 5. Exact physical reference

Reuse WP43C's six-site half-filled ring (20 configurations), integer cosine coordinate, common uniformization clock and exponential field tilts with field signs -1,0,+1. Each stage is one common-clock attempt, not a deterministic duration. Two stages, two memory cells (one bit of accessible storage), initial cell zero, no resource-counter side channel. All deterministic sensor and binary encoder maps are allowed per incoming cell, and the action map may choose either of the three fields for each outgoing cell. The final loss is squared integer cosine coordinate; add fixed prices per non-dummy reading and nonzero field. These are prices in loss units, not mutual information, path KL or physical energy. The finite test channel is WP43C's noisy sign reading. Add a deterministic magnitude sensor which reads whether the absolute coordinate is at least two. No sensor is a third option. Both labels fit the same two-cell memory alphabet.

A stage is exactly represented by integer sensor rows with denominator 4 and transition rows with denominator 128. Propagate unnormalized joint masses, multiplying their denominator by 512 per stage. For every first prescription enumerate all nine final action maps. Conditional on that final action map, minimize the final expected loss separately over the allowed sensor and encoder at each incoming memory cell. There are ten options per cell (two dummy maps and four for each binary sensor). This enumerates all deterministic two-stage controllers in the contract, using separability only after fixing the common action map. The fixed-schedule comparator requires identical second sensor choices in both cells. The forced-forgetting comparator resets the first output cell after the first physical transition; it may still choose the first physical action using its temporary output cell. All reported optimum costs are exact rational values, not sampled estimates.

### 5.1 More information is not necessarily more valuable

Start from uniform equilibrium and use a price of 0.1 per reading and 0.1 per nonzero field. At the initial prior the magnitude sensor gives log(2) nats exactly, while the sign sensor gives about 0.117730832 nats. The optimum reads sign once, remembers it, and acts twice; the second observation is skipped.

| Allowed controller class | Optimal total loss | Terminal square | Expected reads | Expected nonzero fields |
| --- | ---: | ---: | ---: | ---: |
| Both sensors, retained cell | 145479/40960 | 133191/40960 | 1 | 2 |
| Forced forgetting | 143/40 | 27/8 | 1 | 1 |
| Magnitude only, optional | 18/5 | 18/5 | 0 | 0 |
| No sensing | 18/5 | 18/5 | 0 | 0 |

The magnitude option has zero standalone net value at these prices despite its much larger information content. The sign option reduces total loss by 1977/40960, about 0.0482666, relative to no sensing. Retention reduces total loss by 953/40960, about 0.0232666, relative to forced forgetting. The memory capacity is fixed, not priced per bit; this is the value of permission to retain one cell through the stage boundary.

### 5.2 A genuinely conditional measurement rule

Use a tilted initial equilibrium with weights 2^(coordinate+4) (normalizer 721), corresponding to a constant conjugate field log(2)/2 before the experiment. Reading price 0.02, field price zero. The optimized controller first reads magnitude. If small, it applies no first field and then buys the sign reading; if large, it applies a negative field and does not buy the second reading. At the second stage it applies a negative field on the large-memory branch or a positive sign reading, and zero otherwise. The first memory cells have probabilities 192/721 and 529/721. It is a policy conditional on realized memory, not a fixed schedule.

| Controller | Optimal priced loss |
| --- | ---: |
| Adaptive | 97438181/18457600 |
| Fixed second sensor schedule | 97511277/18457600 |
| Forced forgetting | 97539277/18457600 |
| No sensing | 3901873/738304 |

Adaptive acquisition yields a strict exact gain of 73096/18457600 over fixed sensing. The optimum expected read count is 913/721. The gain is small and specific to this finite system and prices. It does not establish broad superiority of adaptive sensing or magnitude sensing; the initial bias changes the useful decision problem.

### 5.3 Supervised calibration experiment

For the uniform case in 5.1, sample each of 60 physical transition rows and 60 sensor rows independently from its exact categorical distribution with equal row sample sizes (dummy and deterministic magnitude rows are included). For each sample size use Python standard-library Random seeds 0 through 23 with exact integer categorical draws. Synthesize the globally optimal finite deterministic controller under the empirical rows, then evaluate its true expected loss exactly using the original rational kernels, not a noisy rollout. Compare against the known-model optimum. This is a synthetic fully labelled generative calibration experiment, not online partial-observation learning or empirical physics.

| Samples per row | Mean true regret | Seeds attaining known optimum / 24 | Maximum regret |
| ---: | ---: | ---: | ---: |
| 16 | 0.046947797 | 3 | 0.181689453 |
| 64 | 0.020481300 | 8 | 0.048266602 |
| 256 | 0.005451775 | 20 | 0.048266602 |
| 1024 | 0.008044434 | 20 | 0.048266602 |

The larger calibration sizes substantially reduce regret relative to 16 draws in this fixed cohort, but the 1024-draw mean exceeds the 256-draw mean. The portable sampler supersedes a local NumPy cohort after the protected dependency-free test environment exposed the unavailable NumPy dependency. No monotonicity claim is made. No statistical generalization from 24 seeds is asserted; the uniform model-error bound is separate.

## 6. Boundary and next work

The general recursion allows recurrent budget counters but the concrete enumeration uses a finite two-stage, one-bit observer with fixed additive prices, not a hard joint information/energy cap. It operates on a physical conservative ring skeleton with exact finite transition probabilities. This does not establish the same result for the interacting large-volume limit or low-temperature bilayer; the sensor and reward differ from WP43D's transport contract. The memory cell is bounded but the precomputed policy and posterior tables are not charged as hardware or computational memory. The key next task is scalable recurrent synthesis under partial-observation-only calibration, where information that cannot be identified from the observer's own experience must not be treated as known. Develop experimental identifiability and exploration contracts and study how occupancy compression can preserve decision gaps. No thermodynamic expenditure, independent certification, originality adjudication or G3 promotion.
