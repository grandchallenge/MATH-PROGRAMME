# CSM-G2-WP43G: decision identification through observable interventions

Analytical candidate extending protected WP43F #4131 (714e68c55f5f19fb31be8259c9c0860667230f7f), public #4133 (a357eb9fcde9239e671814c6da6b6e480ea04785), heading verified live. Separate constructive lane; no replacement for WP53 phase transport or non-author review. Classical controlled predictive representations and finite statistical decision theory are ingredients, not novelty claims. See Littman, Sutton and Singh, Predictive Representations of State, NeurIPS 2001, https://papers.nips.cc/paper_files/paper/2001/hash/1e4d36177d71bbb3558e43af9577d70e-Abstract.html; Singh et al., Learning and Discovery of Predictive State Representations in Dynamical Systems with Reset, ICML 2004, https://doi.org/10.1145/1015330.1015359.

## 1. Decision equivalence, not hidden-state reconstruction

Fix a finite common policy class Pi, horizon H and observable terminal reward in [0,1]. All resource limits, accessible memory and policy feasibility are common; the experiment class E specifies probes that may actually be performed, possibly different from deployment policies. Each model theta assigns an observable transcript distribution Q_theta^e to probe e, and a deployment value v_theta(pi) to each policy. An observational equivalence class consists of models having identical Q for every permitted probe. Independent resets, where used, return to the same unknown preparation. This is not a claim of reset availability inside every physical system.

For epsilon>=0 define regret r_theta(pi)=max_pi' v_theta(pi')-v_theta(pi), and the near-optimal set A_theta={pi:r_theta(pi)<=epsilon}. A decision is identifiable at tolerance epsilon on an exact observational equivalence class C precisely when

$$
\bigcap_{\theta\in C} A_\theta\ne\varnothing.
$$

This is necessary and sufficient for a common deterministic policy chosen from the exact observable experiment signature. Necessity: the signature is identical in C, so the output cannot depend on its hidden member. Sufficiency: choose any element of the intersection. Randomized deployment policies can be included explicitly in Pi, with their expected rewards; randomized selection of deterministic policies under a high-probability regret criterion is a different contract. Pairwise intersections are not sufficient for the joint condition: three models with optimal sets {a,b}, {b,c}, {a,c} are pairwise compatible but have no common optimal policy.

For a finite version space C obtained from noisy probes, its minimax deterministic regret is min_pi max_theta r_theta(pi). Its value is the smallest tolerance admitting a common decision. It is a joint compatibility requirement, not a sum of pairwise model distances. A probe is valuable if conditioning on its outcomes can reduce this remaining ambiguity. It need not resolve distinctions between models sharing acceptable decisions.

## 2. Why reward-observable intervention tests are sufficient

For a common finite horizon controlled experiment, let the primitive action be any allowed sensing/intervention operation, and the output include all accessible labels and reward readout (or reward be a common bounded function of the transcript). For each fixed action word, the complete output word probability is a predictive test. If two models agree on every feasible open-loop action/output word, then every common causal policy induces identical transcript laws: for each output word the policy selects an action word, and its probability is the corresponding predictive test times the policy's own conditional action probabilities. Sum over words, including seed or stopping and dummy padding. The same argument works for finite memory controllers, since their actions are functions of their own transcript and seed.

Consequently two models indistinguishable under all deployment tests, including observable reward, cannot disagree on optimal deployment value or policy set. A purported counterexample must omit some decision-relevant intervention, observation or reward from the probe contract. In particular passive equivalence does not imply intervention equivalence.

For finite hidden-state models write B_(u,z)=P_u diag(K_z) for post-transition sensing. For a row distribution b, test w=(u_1,z_1),...,(u_k,z_k) has probability b B_w 1. Define the linear space V=span{B_w 1: all finite w}, including the empty word. Start with 1 and close the span under all B_(u,z); each successful extension increases dimension, so this terminates after at most the state-space dimension many independent vectors. The dimension r bounds the number of test coordinates required for exact prediction in the known model. Select actual test columns f_1,...,f_r as a basis. The representation b f_j determines every word probability. Each update to a positive-probability new history is computed by expressing B_(u,z) f_j and B_(u,z)1 in this same basis and dividing the predicted numerator by the predicted output probability. Null histories need no update. No hidden state reconstruction is needed once the test relations are supplied.

Moreover for any deterministic finite policy with observable terminal payoff, its expected reward is b times a vector in V: sum its transcript test columns weighted by their payoff. The same holds for mixtures. For two beliefs with basis-coordinate differences at most eta, any such policy with payoff-column coefficient vector c has value discrepancy <=eta ||c||_1. This shows why a rank bound alone is not a useful approximation theorem: coefficients and conditional denominators can be ill-conditioned. For finite policy families one may directly estimate observable value differences without estimating a predictive update model. This paper proves the exact basis result and demonstrates direct value learning, not a learned recurrent predictive model or a stable high-dimensional PSR algorithm.

## 3. Exact conservative physical obstruction

Reuse the six-site half-filled ring of WP43C with twenty configurations and integer cosine coordinate Y. Let theta in {-1,+1} be an unknown initial preparation with probability proportional to 2^(theta Y+4). Both normalizers are 721. The action u in {-1,0,+1} tilts adjacent exchange rates as in WP43C; each stage is a common-clock attempt, not a deterministic duration. The only observed physical label is Z=1 if |Y|<2, zero otherwise; success is the same label after the terminal intervention. The learner cannot see Y, theta or configurations. The two preparations are mapped into one another by a rotation of three sites, which reverses Y, preserves |Y|, and intertwines the field u with -u. The autonomous transition commutes with this rotation. Hence arbitrarily long passive magnitude words have exactly identical laws, even under repeated resets. Active words are mirrored by sign reversal of their actions.

Exact rational one-attempt success probabilities are

| Preparation | u=-1 | u=0 | u=+1 |
| --- | --- | --- | --- |
| Positive | 3653/11536 | 115/412 | 731/2884 |
| Negative | 731/2884 | 115/412 | 3653/11536 |

Opposite fields uniquely maximize success. Write p_hi=3653/11536, p_lo=731/2884, p_0=115/412 and Delta=p_hi-p_lo=729/11536. The regret for doing nothing is p_hi-p_0=433/11536. No amount of passive calibration distinguishes the preparations. The best deterministic passive-only one-shot choice is u=0 (worst regret 433/11536). Even if arbitrary randomized fields are allowed, worst expected regret is at least Delta/2=729/23072, attained by a fair mixture of opposite fields: average the two model regrets, and note that no-op regret exceeds Delta/2. This is a lower bound for that reset calibration/deployment contract; it is not a statement about arbitrary longer feedback deployment with new active readouts.

One permitted active probe, u=+1 followed by the observable success label, separates the pair. Under independent resets its Bernoulli means differ by Delta. A midpoint threshold on n probe outcomes identifies the preparation with probability of error at most exp(-n Delta^2/2) in either model by Hoeffding. This procedure uses the known two candidate means; it does not require latent labels, but does assume the two-model family and reset contract. Conversely any n-sample test with equally likely models has average probability of error at least (1-TV(Q_+^n,Q_-^n))/2, since the optimal test sums the smaller of the two masses. Pinsker and the additive Bernoulli KL bound TV <= sqrt(n D(Q_+||Q_-)/2), capped at one. Active data carries a genuine statistical price.

Exact rational span closure of the twenty-dimensional observable test columns gives rank ten, with one empty word, three length-one tests and six length-two tests. All action-output operators preserve their span. The rank result does not assert that ten stored bits suffice, or that ten coordinates can be learned stably from finite experience. For the one-stage objective only three action-conditional success expectations are needed; any common positive affine transformation preserves their ordering. This illustrates the distinction between reconstructing the predictive process and identifying a decision.

## 4. Observable-only learning without the two-model family

Use direct independent reset calibration of each of the three intervention choices, recording only its binary outcome. The learner receives action/outcome counts and selects the largest empirical success mean, with a deterministic tie rule. It does not receive candidate preparations, physical kernels, hidden states or the exact success probabilities. The oracle computes the exact observable Bernoulli probabilities by summing over all physical configurations and transitions, then samples them using integer categorical draws. This is synthetic calibration of the actual finite model, not measurement on experimental hardware or a no-reset embedded learning algorithm.

If n independent draws are available per action, Hoeffding gives a simultaneous bound |p_hat(u)-p(u)|<=sqrt(log(6/delta)/(2n)) with probability at least 1-delta. The selected action has regret at most twice that error. If the unique optimum gap is g>0, a union bound gives probability of selecting a suboptimal action <=6 exp(-n g^2/2), capped at one. This holds without assuming the two mirrored models. For general finite common policy sets one can use the same argument on independent policy rollout reward samples, at potentially prohibitive exploration cost. It does not establish sample-efficient discovery of the predictive basis.

Use standard-library Random seeds 0 through 47 in each of both preparations (96 cases per size). Report exact true expected regret using the oracle only after selecting the field.

| Samples per action | Optimal choices / 96 | Mean true regret | Maximum regret |
| ---: | ---: | ---: | ---: |
| 32 | 46 | 0.025162173 | 0.063193481 |
| 128 | 57 | 0.017386695 | 0.063193481 |
| 512 | 86 | 0.003909862 | 0.037534674 |
| 2048 | 95 | 0.000390986 | 0.037534674 |

The last sample size uses 6144 reset trials per case. The observed cohort is not a confidence guarantee or monotonicity theorem. The independent concentration theorem supplies a conservative guarantee. At 2048 probes of +1 only, the known-family midpoint error upper bound is about .016752. The two methods have different prior information and trial costs.

## 5. Scope and remaining work

The representation needed for an objective is the joint collection of predictive comparisons that certifies a common acceptable intervention across remaining compatible models. Mere independent capability to reveal individual relationships does not ensure their simultaneous consistency with a common decision. This is not a computational lower bound on acquiring such comparisons. No claim of online learning from one non-resetting trajectory, stable learned recurrent basis, general identifiability with unknown rewards, hard joint KL budgets, or microscopic limit transport. Next develop sequential experiment allocation that eliminates only decision-incompatible version spaces, with reset-free identifiability and memory cost treated as distinct obligations. No independent certification, originality adjudication or G3 promotion.
