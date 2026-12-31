# CSM-G2-WP43H: decision-sufficient stopping and no-reset exploration

Analytical candidate extending WP43G #4142 merged 0f31af6d90186b4ccb95a525468c302119d1a9d5, public #4143 merged 20e1d21108fda743101a43621769e1d2dba629db and live heading verified. Separate constructive lane, not the physical phase-transport investigation. Classical finite Bayesian control, value of information and likelihood-ratio supermartingales are ingredients; no novelty or independent certification claimed.

## 1. A decision certificate under adaptive experiments

Fix a finite candidate family Theta including the true model, a common initial information contract, and a common causal experiment policy. No reset is required. Each model supplies conditional predictive probabilities of the actually selected experiment's next accessible output given the recorded history, and the physical evolution caused by its intervention. Include all observed resource ledgers and rewards. A random action rule has the same conditional distribution given the history under every model, so its likelihood factors cancel. Denote the probability of the observed transcript through stage t by L_theta(t). For a fixed positive prior weight on each candidate let L_mix(t) be the weighted sum of these likelihoods. All comparisons use the same physical time and causal policy, not hypothetical independent resets.

Under model theta the process M_theta=L_mix/L_theta on its positive-likelihood histories is a nonnegative supermartingale starting at one: summing over next outcomes in the true support can only discard mixture mass. Indeed the mixture and candidate probabilities are consistent path distributions. A zero candidate likelihood at a reached history rules it out. By the maximal inequality for nonnegative supermartingales (stop at the first crossing of 1/delta, take expectations at bounded stopping times, then let the horizon increase), the probability under theta of any crossing is at most delta. Consequently retain candidates whose likelihood is positive and whose ratio has never reached 1/delta. The resulting nested confidence sets C_t contain the true model simultaneously at all times with probability at least 1-delta. This is a coverage statement under a specified finite model family, not a posterior probability claim or a general model-learning guarantee.

For each reached history h, use the remaining physical time, accessible information and resource ledger to define a common finite deployment-policy class Pi(h) and model-conditional expected reward v_theta(pi|h). Let r_theta be its shortfall from the best policy in that class under theta. Define

$$
R(h,C)=\min_{\pi\in\Pi(h)}\max_{\theta\in C}r_\theta(\pi|h).
$$

At the first admissible time with nonempty C and R<=epsilon, stop probing and choose a minimizer. On the simultaneous coverage event the chosen policy's conditional expected regret under the true model is <=epsilon, irrespective of the adaptive stopping time. This does not bound realized reward shortfall on every trajectory. If no certificate is reached within the available budget, no such accuracy guarantee follows; an empty set requires a declared fallback. If the deployment problem changes with physical time or acquired resources, R can increase despite the nested model sets. No monotonicity or finite hitting-time claim is made.

This is a decision certificate, not in general the cost-optimal stopping rule. The true model need not become unique. Model misspecification, support errors, posterior computation and finite-memory implementation require additional contracts. In particular a learner that forgets data cannot retain an uncharged exact likelihood ledger.

## 2. Joint continuation value, not marginal entropy

At a fixed physical state of the design problem, a passive extra reading Z splits the available belief into posterior beliefs b_z with probabilities p_z. Fix a common continuation policy set Pi with the same remaining resources in all branches, before pricing the reading itself. Let v_z(pi) be its conditional expected utility and V_z=max_pi v_z(pi). Then the value of permitting the continuation to depend on Z is

$$
\begin{aligned}
\Delta&=\sum_z p_z V_z-\max_\pi\sum_z p_z v_z(\pi)\\
&=\min_\pi\sum_z p_z[V_z-v_z(\pi)].
\end{aligned}
$$

For a finite policy set, this is zero exactly when there is a common optimal continuation in every positive-probability branch. If a common continuation has conditional regret at most epsilon in every branch, the value is at most epsilon. The identity follows by pulling the policy-independent first term inside the minimization. It prices the relationship between posterior branches and jointly feasible continuations, not the size of a posterior entropy decrease. Under this fixed continuation contract a reading with price c is useful precisely when Delta>c (indifference at equality). If a probe itself changes the physical state or remaining budgets, compare the whole resulting continuation problems instead; the passive formula alone is not a general active experiment rule.

Complementarity prevents a universal greedy marginal-value rule. Take two independent fair bits A,B and terminal action guessing their parity, with reward one for correctness. Each bit alone has zero value over the no-sensor success 1/2, but both jointly give success one. At price 1/5 for each bit, one reading alone has net value 3/10, both have net value 3/5, and abstention has value 1/2. A rule that never buys a reading of nonpositive immediate net gain stops incorrectly. This finite exact example disproves universal submodularity of decision value and motivates lookahead over jointly useful tests. It is not a complexity lower bound.

## 3. No-reset control: solve the combined acquisition/action problem

Reuse the twenty-configuration six-site conservative ring and deterministic magnitude label K of WP43G. The preparation is chosen once, with equal prior weight on the two mirror tilted distributions, then the physical state evolves without resets. The learner/controller is not shown the configuration or preparation. The designer knows the candidate kernels and mixture prior; this is known-model Bayesian synthesis, not unknown-kernel learning.

There are H common-clock attempts, with fixed terminal horizon. At each attempt choose field u in {-1,0,+1}, then optionally acquire the magnitude label of the resulting state, except after the last attempt when the terminal binary reward is recorded for evaluation. Success is |Y_H|<2. The intervening field choices are free in this example; the finite physical action set is the actuation constraint. A nonterminal reading costs c in units of success probability; at most b readings may occur along any history. There is no bound on retained history bits beyond the finite horizon. This is not the WP43D KL-cost contract. Selecting no read does not pause or reset the physical process.

Let q be the current unnormalized joint mass on physical states, D_u the transition, q'=qD_u, and q'_z its restriction to magnitude label z. Set B_0(q,b)=qK, with K the terminal success column. For h>=1 define

$$
B_h(q,b)=\max_u\left\{
B_{h-1}(q',b),\;
\sum_z B_{h-1}(q'_z,b-1)-c\|q'\|_1
\right\}.
$$

The second option is present only for h>1 and b>0. Values are homogeneous in mass. The recursion is exact by conditioning on the acquired observation and using the common field for that attempt, then optimizing each realized branch. The no-read option uses the merged prediction, not hidden state access; it may still measure later. Physical action and potential experiment thus enter the same optimization, rather than a probe in a separate frozen world. The terminal reward is fixed-time, so stopping sensing cannot exploit a shorter physical horizon. The compiled policy is a finite tree of actions and optional reads, executable from observed labels and public time only; the hidden-state weights are used by the designer, not supplied at execution. Equivalently the conditional beliefs may be represented by WP43G's known predictive coordinates. No stable learned predictive update algorithm is asserted.

## 4. Exact finite physical calculation

Use the existing integer kernel representation with denominator 128 per physical attempt and the initial mixture weights with total mass 1442. The dynamic program propagates integer masses and rational prices. Its values are normalized only at the initial root. Tie-breaking first minimizes expected reading count, then uses the fixed enumeration order. At H=4 and zero price the hard pathwise reading-cap frontier is:

| Maximum nonterminal readings | Optimal terminal success | Expected readings |
| ---: | ---: | ---: |
| 0 | 0.344778595 | 0 |
| 1 | 0.367613921 | 1 |
| 2 | 0.368853149 | 2 |
| 3 | 0.369504295 | 2.328067774 |

The first additional reading captures about 92.35 percent of the total success gain available from all three possible nonterminal readings. This is a statement about the optimal policies for this specific instance, not a general diminishing-returns theorem (Section 2 gives a counterexample).

At price c=1/100, the optimal policy applies field -1 in the first attempt and buys its magnitude bit. If the bit is zero (large magnitude), apply field +1 for each of the remaining three attempts; if the bit is one (small magnitude), choose field zero for all three. No further reads are bought. Reflection gives an equally good mirror policy.

| Sensing contract at H=4, c=0.01 | Success | Expected reads | Priced value |
| --- | ---: | ---: | ---: |
| Never read | 0.344778595 | 0 | 0.344778595 |
| Optional reads, optimized | 0.367613921 | 1 | 0.357613921 |
| Compulsory read after each nonterminal attempt | 0.369504295 | 3 | 0.339504295 |

Exact optimal priced value is 432583127889/1209637273600. The optional rule is better than both extremes at this price; compulsory measurement is worse than abstention even though it improves unpriced success. At price 1/1000 the optional rule buys an expected 18113/11536 readings, conditional on earlier outcomes; at price 1/20 it buys none. Fields are still chosen adaptively when observations are available. These are exact rational model calculations, not simulations or estimates of a thermodynamic energy cost.

## 5. Knowledge of the initial preparation has a no-reset limit

The two initial laws overlap. Given the initial microscopic configuration, all subsequent controlled observations are generated by a common causal kernel, independent of which preparation produced that configuration. Thus even adaptive probes, with any common independent random seed, cannot increase the total variation between the two preparation laws beyond their initial total variation. By data processing, equal-prior probability of classification error for the initial preparation is bounded below by

$$
\frac12\sum_x\min(p_+(x),p_-(x))=\frac{65}{721}.
$$

This applies at any observation horizon, including a stopped transcript, without resets. It is not a lower bound for current-state decision regret, since the state evolves and the objective need not require knowing the initial preparation.

Under the one-read optimum of Section 4, the two observed branches have probabilities 16495/23072 and 6577/23072. Their posterior probabilities of positive initial preparation are respectively 7883/16495 and 3653/6577 (about 0.478 and 0.555). The observer has learned very little about which preparation was selected, yet the optimal three remaining fields differ sharply. This is a concrete separation of useful current-state information from historical model identification. The Bayesian success comparison does not certify small worst-case regret across preparations; the confidence certificate of Section 1 is separate.

## 6. Verification and next boundary

The dependency-free finite reference checks integer kernel normalization and mass conservation; horizon-two exhaustive continuation enumeration; independent evaluation of compiled policy trees; exact hard-cap frontier, branch prices and preparation overlap; and complementary information on two fair bits. The likelihood-ratio stopping theorem and value identity are analytical. The model-calibrated controller is not a learned unknown-model policy, no reset-free statistical consistency or computational complexity bound is claimed. The mixture prior and known physical kernel are explicit designer inputs. The cost is per acquired bit, fields have no additive expenditure, and the finite clock is not deterministic physical duration. Next: replace the known-kernel designer by learned observable predictive relations with simultaneous error certificates for continuation values and finite memory, and investigate experiment allocation to separate decision-incompatible model sets under resource limits. Do not claim that greedy regret reduction per price is universally optimal. No independent certification, novelty claim or promotion.
