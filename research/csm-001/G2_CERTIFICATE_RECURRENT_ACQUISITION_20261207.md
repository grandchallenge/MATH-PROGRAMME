# CSM-G2-WP43J-B: transport of decision certificates and recurrent acquisition without resets

Analytical candidate extending WP43I #4147 merged 6d7a482530d05a6d8995a4b5f423a5a8469e45c6 and #4148 merged 798a981ac5c59fb4f021963afe9814c41a45bc35; public heading verified live. Classical total variation contraction, symmetry and bounded martingale concentration are ingredients. No originality or independent certification claimed.

Companion to admitted WP43J #4189, merge 7f5a20b0b02723e533555ffae98faf0b6dae156b (public #4191). That work establishes the necessity of predictive closure and shows that a full transported basis is too ill-conditioned at its tested acquisition precision. Here direct reward-mass acquisition certifies the fixed prefix policy class, and exact reflection transfers it to another prefix. The experiments use different test sets and tolerances (0.04 here versus 0.03 there); the physical costs are not a matched superiority comparison. The companion deliberately leaves the admitted WP43J files intact.

## 1. Transport comparison laws, not necessarily physical states

A context c specifies the physical preparation or conditional predictive law, available actions and observations, remaining physical horizon, memory and resource constraints, reward and policy class. Let V_c be its policy value. A certificate for policy p has regret at most e relative to the entire declared comparison class. Let T map this class onto the target feasible policy class (not necessarily injectively). If for all policies |V_d(Tp)-V_c(p)|<=eta, then

$$
V_d^*-V_d(Tp)\le e+2\eta.
$$

Indeed choose a target maximizing policy, lift it by surjectivity, insert and subtract source values, and use the source regret. For bounded rewards in [0,1], a common causal path kernel and initial law discrepancy eta in TV suffice, by contraction under the kernel. More generally, only the change of a policy contrast is necessary: if for all q

$$
[V_d(Tq)-V_d(Tp)]-[V_c(q)-V_c(p)]\le\gamma,
$$

then target regret is at most e+gamma. Common additive shifts cancel exactly. This anchored version can be sharper than two uniform value errors. Chaining typed context maps adds their deterministic error budgets; composing statistical claims uses the intersection of their original confidence events, with union bound for different events, not a new confidence expenditure merely for reuse. Maps must preserve the stated resource contract and comparison coverage. An embedding that leaves new target competitors outside its image is insufficient.

For joint reward masses q_(z,u) of WP43I, a common relabeling of histories and actions can give exact transport. Approximate TV transport controls each coordinate, but applying the policy-level result avoids paying the same preparation discrepancy once for every leaf. For a reached history h with nonzero probability, transport to the law conditional on h requires a bound on that conditional law, not just an unconditional average error. These are mathematical certificate contracts; the observer cannot assume an unproved physical context equivalence.

## 2. Recurrent acquisition with bounded conditional bias

Suppose an experiment is carried out in a single evolving controlled world. Before each trial, an allowed preparatory intervention (including waiting) makes the conditional distribution of its observable outcome, given the entire prior history, within beta in TV of a fixed reference experiment's outcome law. This condition can be certified without exact reconstruction of the current physical state. Every trial ends at the actual physical state produced by that trial; no independent reset occurs. The preparation bound must hold uniformly over possible prior histories, and the costs of preparation count toward the budget.

For a coordinate of a probe's bounded reward mass let X_i in [0,1] be the observed variable. Its conditional mean m_i differs from the fixed reference q by at most beta. The increments X_i-m_i are martingale differences, each supported on an interval of length one conditional on the past. Conditional Hoeffding's lemma yields E[exp(t(X_i-m_i))|past]<=exp(t^2/8). Iterating, applying Markov and optimizing t gives

$$
P\left(\left|n^{-1}\sum_i X_i-q\right|>r+\beta\right)
\le 2e^{-2nr^2}.
$$

The same proof applies to an arm selected predictably at the start of each trial with a fixed deterministic count per arm (use the filtration at its successive trial starts/ends). For finite adaptive checkpoints one must ensure every selected subsequence exists or extend the sampling rule to collect them; union bound over coordinates and checkpoints of the extended protocol. The concrete experiment uses fixed deterministic counts and order, so no adaptive checkpoint issue arises. No independence of trials or observable coordinates is needed. The learner receives only outcome categories and the externally justified beta, not latent states or reference reward means.

This supplies an interval of radius r+beta for the reference relationship. Transporting a completed policy certificate from the reference preparation to any actual deployment context satisfying a uniform TV bound beta costs an additional 2 beta in regret, without reacquiring all the relations. Exact symmetries may then transport the whole comparison class with zero additional error. The total statistical failure budget is unchanged by these deterministic transports. This theorem presupposes a valid mixing or context-transport contract; it does not learn that contract from arbitrary partial observations alone.

## 3. Reuse through physical relaxation

Reuse the twenty-state half-filled six-site ring of WP43I. Work at the stationary uniform reference preparation, not the previous tilted mixture. This is a new acquisition context, so previous numerical reward intervals are not silently reused. At each trial let the autonomous field-zero skeleton run w common-clock attempts without observation. Then apply a fixed prefix field -1, read the magnitude bit, and perform one of three constant fields for three attempts. The terminal reward is the magnitude bit being one. Return only category z when terminal success occurs with prefix label z; otherwise category failure. Continue the next trial from the terminal physical configuration of the current trial. A simulator can sample the exact w-step kernel directly; this marginalizes unobserved intermediate attempts, not a reset or a reduction in physical cost.

For the autonomous integer transition numerator matrix M and denominator D=128, the exact reference mixing error is

$$
\beta_w=\max_x\frac12\sum_y
\left|\frac{(M^w)_{xy}}{D^w}-\frac1{20}\right|.
$$

The reference is invariant because the autonomous rates are symmetric. For any starting conditional distribution, convexity bounds TV after waiting by beta_w. This holds even conditional on the complete preceding observed history or actual preceding configuration. The subsequent common probe kernel contracts the discrepancy. Exact integer matrix powering gives beta_64 approximately 0.1079359444, beta_128 approximately 0.0147286354, beta_256 approximately 0.0002606314, and beta_512 approximately 0.00000007747. No simulated convergence estimate substitutes for this uniform bound.

The physical symmetry rotates the ring by three sites, reverses the cosine coordinate, preserves the magnitude sensor and the uniform reference, and intertwines each field with its negative. Consequently the positive-prefix reference tests are exactly the negative-prefix tests with continuation fields reversed. The policy map reverses both continuation fields and is a bijection of the nine-policy class. A certificate learned for one prefix therefore transfers exactly to the other, with no new measurements. It is not a claim of invariance under arbitrary state preparation or intervention.

## 4. Frozen observable acquisition experiment

Use seeds 0 through 7, each a separate persistent trajectory initialized by one uniform draw. For each seed and wait length, acquire n=8192 successive trials per field in the order -1,0,+1, without restarting or exposing hidden state to the learner. The known mixing bound is a designer input; no exact reference reward masses enter the inference rule. With six binary coordinates, failure budget 1/20 and fixed counts, log(240)<6, so use an outward rational radius sqrt(3/n) plus beta_w. The proof of log(240)<6 follows from the partial exponential series through term 6 at 6, which already exceeds 240. As in WP43I, the selected continuation maximizes its lower bound in each branch and the sum of branch competitor gaps bounds unconditional reference regret. Test issuance against target tolerance 0.04, including the additional 2 beta_w required for deployment after waiting from an arbitrary reached context.

| Wait attempts | Uniform mixing bound | Mean reference gap | Target certificates / 8 | Physical attempts per trajectory |
| ---: | ---: | ---: | ---: | ---: |
| 64 | 0.1079359444 | 0.457755921 | 0 | 1671168 |
| 128 | 0.0147286354 | 0.079476714 | 0 | 3244032 |
| 256 | 0.0002606314 | 0.021689902 | 8 | 6389760 |
| 512 | 0.00000007747 | 0.025382036 | 8 | 12681216 |

These are fixed synthetic cohorts, not an optimized waiting schedule or general monotonicity claim. Different wait lengths use different realized physical paths even with the same seed. The trial count is 24576 per case; attempts include all w waiting attempts and four active probe attempts for each trial. The cost of waiting cannot be omitted simply because the implementation samples its exact aggregated kernel. No thermodynamic work is priced.

At w=256 all eight selected policies are (+1,0) for large and small prefix magnitude respectively; exact reference success is about 0.538494050. The maximum reference regret certificate is 0.0320807302; adding 2 beta_256 gives less than 0.032602, below the chosen target tolerance. The exact true regret in the reference is zero for all eight; this is an evaluator diagnostic. Reflection transfers the policies to (-1,0) for the positive prefix and preserves their reference gap exactly. For every actual starting history followed by the certified wait, the transported deployment gap is valid relative to the target nine-policy class, not every unrestricted feedback policy. No new trials are needed for reflection. A simultaneous confidence event supports both the source and target certificates and all eligible subsequent starting contexts. It is a bound on conditional expected regret, not a guarantee of realized success.

At the same wait 256, exploratory sample sizes 2048 and 32768 per arm gave mean reference gaps 0.112937133 and 0.002167543, respectively, in the same eight seed indices. Those diagnostics are not additional confidence tests for the frozen 8192-count contract. The no-reset result establishes feasibility of acquisition under a verified return-to-context mechanism. It is expensive and would not suffice in a system with no usable mixing or transport bound.

## 5. Validity ledger and remaining research boundary

A usable certificate must specify its source preparation, experiment prefix, continuation class, terminal reward and horizon, statistical event and error. Exact symmetry and approximate relaxation are separate typed transformations. A chain of transformations can accumulate error until a decision no longer meets its tolerance, at which point the observer must correct the bound, acquire new evidence, or decline to certify. A changed objective or newly available competitor requires a new comparison contract. A certificate valid only under the previous tilted mixture cannot simply be applied to the stationary law.

This example is observable-only acquisition on one persistent trajectory per seed, without reconstructing the hidden state. It uses a known physical mixing bound and exact symmetry established outside the learner; deriving these from partial observations, acquiring from nonmixing histories, and generalizing to scalable context-indexed nested certificates remain open. The current known finite clock is not deterministic physical duration and no full resource or memory optimum is claimed. The next task is to replace global return-to-equilibrium waiting by decision-specific contrast transport, requiring only sufficient agreement of action differences, and to bound the cost of maintaining the resulting certificate collection. No originality adjudication, independent certification or promotion.
