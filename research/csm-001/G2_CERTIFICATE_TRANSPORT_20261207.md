# CSM-G2-WP43J: predictive closure and transport of decision certificates

Analytical candidate extending protected WP43I #4147 merge 6d7a482530d05a6d8995a4b5f423a5a8469e45c6 and public #4148 merge 798a981ac5c59fb4f021963afe9814c41a45bc35, live heading verified. Finite linear predictive spaces, stochastic contraction and martingale concentration are classical ingredients. No originality or independent certification claimed.

## 1. Transport contract and minimal closure

A finite model has row belief b on N hidden configurations and stochastic physical kernels P_u. An observable continuation test is a column f with entries in [0,1] specifying its expected reward or event probability starting at each configuration. Its observable expectation is bf. Fix a finite collection of available tests and include the constant column 1; let S denote their real span. All contexts, preparation laws, reward and resource feasibility must be explicitly matched. A field sequence w changes the belief to bP_w; the new expectation of f is bP_w f. This is the backward action on the test rather than forward reconstruction of a hidden state. The physical operator relations are assumed known or separately established; knowing sample values of the tests alone does not establish them.

For any target column g, its expectation is determined by the source expectations for every probability belief if and only if g belongs to S. Sufficiency is linearity. Necessity: if g is outside S, there exists a real signed row d annihilating S but with dg nonzero. Since 1 belongs to S, d has zero sum; its positive and negative parts have equal positive mass. Normalize these parts to obtain two probability beliefs agreeing on every source test but disagreeing on g. This is an exact information obstruction, not a sample-complexity or computation lower bound.

The smallest linear space containing S that supports every unobserved field word is

$$
S_* = \mathrm{span}\{P_w f:f\in S,\ w\text{ a finite field word}\}.
$$

Starting with S, repeatedly adjoin independent P_u f of basis vectors. At most N independent columns survive; the final space is invariant by construction, and every invariant space containing S contains all these columns. If one requires only value comparisons, start instead with all relevant policy-value difference columns and the constant. That smaller source space need not remain smaller after closure. This is a minimal linear representation theorem for arbitrary beliefs, not a lower bound on nonlinear or restricted-preparation representations.

For observed outcomes use the substochastic operator B_(u,z)=P_u diag(K_z). At a reached history with positive evidence probability p=bB_(u,z)1, the conditional target expectation is bB_(u,z)f/p. Closure under all such operators yields the known predictive update of WP43G. Interval transport for the numerator and denominator is sound if p has a positive certified lower bound, but the ratio can amplify error; zero-probability histories do not need a conditional decision. Unnormalized joint reward masses can instead certify unconditional policy performance without dividing by rare branch probabilities. The numerical work here concerns unobserved field prefixes and unconditional reward differences.

## 2. Quantitative transport, composition and retirement

Let known source test expectations have simultaneously valid intervals [l_j,h_j]. If g=sum c_j f_j, its expectation lies between the extrema of the corresponding linear form on this box: use l_j for positive coefficients in the lower bound and h_j for negative coefficients, reverse for the upper bound. The constant has exact expectation one. For symmetric radii r_j the error of the transported center is at most sum |c_j|r_j. Use common tests in a difference before interval arithmetic to preserve cancellation. Correlation of estimates is harmless because validity is simultaneous, not independent.

If g is only approximated by a linear combination, define residual e=g-sum c_j f_j. For every probability belief its expectation belongs to [min e,max e]. Add this interval to the transported bounds. More generally any independently certified residual range for the reachable belief class is sufficient. With residual midpoint correction the transport error is at most

$$
\sum_j |c_j|r_j+\frac12(\max e-\min e).
$$

This provides a decision-directed acquisition rule: investigate a residual relationship when existing interval and residual bounds are insufficient, instead of automatically acquiring an entire invariant basis. Coefficients may be chosen to minimize this bound; no global acquisition-optimality theorem is asserted. Without a justified residual or operator relation, transport must fail closed.

If a family of policies has reward columns f_pi, and pi is the proposed decision, apply the preceding bound directly to the pulled-back contrasts P_w(f_v-f_pi) for each competitor v. The maximum of their upper bounds and zero bounds regret at the transported context. For WP43I's product continuation class one may sum the nonnegative branchwise maxima. A prior dominance certificate can be reused only if the transported contrast still has the correct sign; otherwise the previously retired competitor must be reopened. A changed feasible policy class or goal may require new contrasts. The same confidence event supports all exact algebraic transports, even if the selected word or decision depends on the acquired intervals, provided the physical update and evidence contract is valid for that word. There is no additional statistical charge for algebraic reuse.

This is not a promise of numerical stability. Large coefficient norms amplify statistical error. On a finite invariant space with a fixed independent basis the coordinate inverse is bounded, so all stochastic-word pullbacks of any fixed bounded test have uniformly bounded coefficients (finite-dimensional norm equivalence and sup-norm contraction). The constant may be very large; rank alone does not quantify acquisition efficiency. Direct pullback of a complete word avoids repeatedly enclosing the intermediate coordinate box. Approximate or learned operators need separately certified residual errors, and conditional normalization can still be unstable.

## 3. Exact finite obstruction and repair

Use WP43I's six joint reward-mass tests from the common first field -1 followed by a magnitude bit and three repetitions of one chosen field. Columns f_(z,u) are computed from the exact twenty-state conservative ring. The six tests plus normalization have rank seven. The four independent branch contrasts plus normalization have rank five. After adjoining all pullbacks by even one fixed field (any of -1,0,+1), the respective ranks are ten and nine. Closing either space under all field words gives rank ten. Thus present-decision compression is not generally closed under evolution.

Construct a signed null vector of the seven source columns for the target contrast P_-1(f_(0,+1)-f_(0,-1)). Normalize positive and negative parts, then mix each with the same point mass using an exactly chosen rational weight to center their contrast values at zero. This produces two valid preparations with exactly identical source values, yet after a common extra negative field their large-magnitude branch values are:

| Preparation | Negative continuation | No field | Positive continuation |
| --- | ---: | ---: | ---: |
| A | 0.177071967 | 0.132658274 | 0.166216662 |
| B | 0.168211852 | 0.136630569 | 0.179067157 |

The opposite unique maximizing choices have the same gap approximately 0.010855305 to the other sign. Zero field is worse than either sign. A deterministic policy selected solely from the identical source test values therefore incurs at least this much unconditional regret in one of these preparations, even if it knows the physical operator relations. The other branch cannot compensate for regret because the policy class is a product. A fair mixture of the opposite choices has branch minimax regret half this gap; no smaller worst-case expected branch regret is possible by averaging the two rows. No analogous claim for arbitrary restricted reachable preparations is made.

Three additional short tests suffice to complete the source basis: action-output words (0,0), (+1,0), and (-1,0),(-1,0), where each pair specifies field and subsequent magnitude label. Exact rational elimination verifies their independence with the source seven and closure under all field operators. The full observable word space of WP43G also has rank ten. For the original equal-mixture preparation, the maximum nonconstant coefficient L1 norm among the twelve directed branch contrasts is 56.057290, 19.378488 and 48.666318 after extra fields -1,0,+1 respectively. Direct source contrasts use norm at most two.

For illustration only, put exact hypothetical simultaneous radii 0.0001 around the true nine nonconstant source coordinates (not acquired data). After each extra field, transport the interval of each competitor contrast directly. The true optimum and resulting certified regret upper bound are:

| Extra field | Candidate (large, small) | Regret bound |
| --- | --- | ---: |
| -1 | (+1,0) | 0 |
| 0 | (+1,0) | 0 |
| +1 | (-1,0) | 0.003676193 |

At radius 0.001 the corresponding bounds become 0.048133485, 0.017350702 and 0.047475879. These are sensitivity diagnostics, not statistical certificates from observations. They demonstrate the distinction between exact predictive closure and practical acquisition precision.

## 4. Acquisition from one evolving trajectory

Here is a separate, sufficient reset-free acquisition contract for a recurrent equilibrium context. Suppose a passive kernel Q has invariant law mu and its m-step Dobrushin coefficient is bounded by rho<1. Then for any initial state or history-dependent belief, after km passive steps the law differs from mu in total variation by at most rho^k. This follows from the contraction of total variation by the maximal pairwise row distance, iterated k times. Appending a fixed observable probe is another stochastic kernel and cannot increase the distance. Each probe reward in [0,1] therefore has conditional mean within eta=rho^k of the equilibrium test expectation, regardless of earlier probe outcomes.

For a fixed schedule of n probe occurrences per test, subtract the conditional mean of each observed reward given all previous occurrences of that test (or the full past before washout). The conditional means lie within eta of the target; bounded martingale differences obey the Hoeffding bound by the conditional exponential-moment inequality for variables in [0,1]. Thus for M test coordinates a simultaneous interval radius is

$$
r_n=\eta+\sqrt{\frac{\log(2M/\delta)}{2n}}.
$$

No independence between successive physical experiments is assumed. The conditional bias guarantee must be uniform over histories at probe entry; observing similar labels does not establish it. The result uses an independently justified invariant context and contraction, not a claim to recover arbitrary earlier preparation laws from a single trajectory. Physical wait time, actuation and probe cost must be charged separately.

For the twenty-state ring the passive kernel is symmetric and uniform is invariant. Exact integer matrix powering gives Dobrushin coefficient of the 64-step passive kernel approximately 0.214053295, strictly below 1/4. Five blocks (320 passive attempts) guarantee eta=1/1024. Use the six probe words for the augmented basis (three four-attempt source protocols, and three short added tests of lengths one, one, two). In one synthetic path, start in configuration index zero, cycle through the six probes 8192 times, wash out before each probe, and never reset. The evaluator samples the exact 320-step transition kernel in one operation; physical cost still counts all 320 attempts. Only category counts are made available for interval construction. The nine nonconstant counts in source-coordinate order are 856,633,976,3079,3442,3113,4108,4046,3749, with standard-library seed zero. The total physical cost is 15,859,712 common-clock attempts, including washout.

For M=9, delta=.05 use log(360)<6, giving an outward-rounded statistical radius sqrt(3/8192) about .019136667 plus bias .0009765625. All nine intervals contain their exact equilibrium means in this one replay. However even the true best candidate policies have transported regret upper bounds 1.511303437, .462275319, and 1.331408022 for extra fields -1,0,+1 respectively, before trivial clipping at one. These are not useful certificates at WP43I tolerance .03. This is an explicit negative efficiency result. A valid acquisition guarantee and exact closure do not yet yield economical transport. This calibration concerns uniform equilibrium, not the original tilted mixture, and uses known-model oracle and justified exact contraction for evaluation.

## 5. Boundary and next objective

Dependency-free tests cover closure, exact coefficients, indistinguishable preparations with opposite transported choices, residual bounds and interval transport, exact passive contraction, and the single-path count replay. The derived transport rules require supplied physical operator relations; the new acquisition theorem concerns test values, not learning the operators. The tests and proof are finite analytical candidates, not independent certification. No general nonlinear representation lower bound, thermodynamic work, or arbitrary-history learning guarantee is asserted.

Next: develop an economical, decision-conditioned transport basis, with a joint confidence region and explicit acquisition cost for the operator relations themselves. Learn or verify just the pullback contrasts that matter, compare against direct reacquisition, and treat transport as preferable only when it has a demonstrable resource advantage. The washout experiment establishes a valid but costly baseline, not the desired final methodology.
