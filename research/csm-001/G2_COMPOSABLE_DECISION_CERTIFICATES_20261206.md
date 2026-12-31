# CSM-G2-WP43I: composable decision certificates

Analytical candidate extending protected WP43H #4145, merge 977e445cf4f9318837bf06763ba819e3c7e48df3, public #4146, merge fbb65ccdfbdb98a8caa88124638b9f336ab4c642; live heading verified. Classical finite decision theory, confidence bounds and elimination are ingredients; no novelty or independent certification claimed.

## 1. Operational certificate contract

Fix a common physical preparation law, causal experimental prefix, finite observation alphabet Z, terminal reward in [0,1], and finite common continuation set A. For each u in A, a probe executes the prefix, observes label z, and executes continuation u regardless of z. Its observable subprobability or reward mass is q_(z,u)=E[1_(Z=z) R | probe u]. For a binary reward this is a joint event probability. The prefix must not depend on the future probe choice; this follows from the common preparation and causal prefix. The continuation can be an entire fixed causal policy. Each probe uses an independent reset to the same preparation law in the acquisition experiment. Deployment is a single no-reset trajectory.

An elementary certificate consists of a typed experiment/observable identity, a probability interval, a common confidence event and its evidence (counts, checkpoint, confidence allocation). It cannot be transferred to a different preparation, intervention, reward or physical time without a separate comparison theorem. No claim that knowledge of one marginal implies knowledge of its joint distribution.

For the class of contingent policies pi: Z -> A, with each branch independently feasible, causal disintegration gives

$$
V(\pi)=\sum_z q_{z,\pi(z)}.
$$

For a binary reward, extend this to a finite causal policy tree by using mutually exclusive exhaustive terminal histories: each leaf contributes its open-loop action/output word probability times terminal reward (or its joint reward mass). The action word is fixed on that leaf, and causal consistency identifies its probability under the policy with its test probability under those prescribed actions. Shared word tests may be reused with their exact coefficient and context. This is not a product of unrelated marginal predictions. For a finite family of policies, differences of values are linear combinations of common tests, and identical terms cancel before bounding. If all tests have simultaneous intervals, maximize the resulting linear form over their box (or a tighter jointly feasible confidence set) for a sound bound. Reuse never consumes another confidence allocation: one event supports all these algebraic conclusions. Correlations between estimated tests need not vanish.

The branchwise product policy class is important. If memory, budgets, or a shared controller restrict which combinations can be realized, maximize only over the common feasible policy set. Independently choosing locally optimal branches may otherwise construct an infeasible policy. The general linear-form certificate still applies to that set.

## 2. Composition and retirement

For each branch choose u_z and define

$$
g_z=\max\big(0,\max_{v\ne u_z}(U_{z,v}-L_{z,u_z})\big).
$$

An empty competitor maximum is omitted. Then the true regret in the product class is

$$
V^*-V(\pi)=\sum_z[\max_u q_{z,u}-q_{z,u_z}]\le\sum_z g_z .
$$

The bound is in unconditional reward units. It does not claim conditional regret <=g_z on branch z; division by the branch probability would be needed for that claim. Avoiding such division is precisely useful for small-probability branches. These bounds can establish decision sufficiency even when the identity of the exact maximizing action is uncertain.

Retirement rule: whenever U_(z,v)<L_(z,u), remove v from the live candidate set of branch z, recording a proof edge v->u. The eliminated candidate cannot be a true maximizer on the common confidence event. At each step the witness is still active. A later elimination of that witness leads along a finite chain to an active representative with higher true reward; the chain cannot cycle because each removal strictly decreases the active set. Thus the maximum over remaining candidates equals the original maximum. The verifier need not retain a separate live estimate for each eliminated candidate. When a branch gap is within its assigned tolerance, freeze its action and gap; no further acquisition is needed for that branch. The sum of frozen gaps certifies the assembled policy. A probe can be stopped when none of its output coordinates is needed by any unfrozen branch. A retired proof must survive as an auditable derivation or trusted checked summary, not as a silently deleted obligation. This reduces live acquisition and working comparisons; it does not prove a total bit-storage bound including audit records.

The calculus has three operations: acquire a typed test interval on a declared confidence event; compose values and differences by causal disjoint sums and common-feasibility constraints; retire dominated comparisons or freeze completed branch certificates. Retirement is scoped to the fixed objective, preparation and feasible continuation class. Changing any of these can make a previously irrelevant relationship useful again.

## 3. Adaptive acquisition at finite checkpoints

Use independent categorical outcome streams per probe u: category z means terminal success and prefix label z, otherwise failure. The learner sees only these categories (or their counts). Each coordinate is Bernoulli. Predeclare J increasing sample-count checkpoints per probe, with m tested coordinates in total. Hoeffding and a union bound give simultaneous probability at least 1-delta that all intervals, with halfwidth sqrt(log(2mJ/delta)/(2n)), contain their true values. Checkpoints may be selected using earlier results because the event covers every coordinate at every potential checkpoint in the independent streams. No independence across coordinates of the same probe is required. Intersecting this event with the deterministic composition and retirement proof gives a sound adaptive stopping certificate; if the budget expires without a certificate, return an uncertified candidate, not a guarantee. This is independent-reset acquisition, not identification from a single uncontrolled trajectory.

For the reference use m=6, J=9, delta=1/20 and sample counts 512*2^j for j=0,...,8. Since log(2160)<8 (the first sixteen terms of the exponential series at 8 exceed 2160), use radius sqrt(4/n) rounded upwards to the nearest multiple of 2^(-24), and clip intervals to [0,1]. All decisions and verifier arithmetic are rational, including the outward square-root rounding using integer square roots. Each branch freezes at a certified gap of at most its tolerance, 0.012 and 0.018, respectively. The assembled policy has unconditional regret <=0.03 with confidence at least 0.95 whenever certification occurs, in the sense that the probability of issuing an invalid certificate is <=0.05. This is not a statement of conditional confidence given successful certification.

The executable verifier replays the proof edges and freezes using the recorded counts, finite checkpoint contract and exact rational interval rule. It rejects unsupported dominance, missing live competitors, wrong gaps and incomplete branch covers. It assumes genuine counts from the declared experiment; arithmetic replay cannot establish their provenance or independent execution. The proof is a finite DAG of retirements and completed branch comparisons. No hidden physical model is needed for the verification.

### A gap-dependent acquisition bound

Let all still-needed probes be sampled to the next common checkpoint. For a branch z let d_(z,u)=max_v q_(z,v)-q_(z,u) be its true suboptimality gap, and let r(n) be the outward radius at count n. On the simultaneous confidence event all live probes at a checkpoint have that common count. Their upper bounds are no greater than q_(z,u)+2r(n), and the maximum lower bound is at least max_v q_(z,v)-2r(n), since a maximizer survives retirement. Thus a suboptimal candidate must be retired when d_(z,u)>4r(n). Also the best lower-bound witness has gap certificate at most 4r(n), so the entire branch must freeze when 4r(n)<=epsilon_z. Let N_(z,u) be the first checkpoint satisfying either condition, or the last checkpoint if neither is satisfied. Then the number of samples for probe u is at most max_z N_(z,u). Sum these maxima to bound the total reset acquisition count on the confidence event. The maximum, not the sum over branches, is due to reuse of each categorical sample for multiple predictive relationships. Tied or nearly tied actions can still be certified to positive tolerance. This is a sufficient cost bound, not an optimal experiment allocation law; a tight tolerance or tiny useful gap may still make acquisition expensive.

## 4. Physical reference and frozen cohort

Use WP43H's equal mixture of the two mirrored preparations, fixed first field -1 and one magnitude reading at the first common-clock attempt. After this reading choose one constant field for the remaining three attempts. The terminal reward is one when the absolute integer cosine coordinate is less than two. There are three reset probe words (-1,u,u,u) and nine feasible contingent deployment policies (one field choice for each of the two labels). Every probe returns the category of the first label if terminal success occurs, otherwise failure. The full physical kernel and exact test probabilities are used only to generate and evaluate synthetic outcomes, not in the acquisition algorithm or arithmetic verifier. The fixed initial mixture is the preparation contract, not a claim of robust success for each of its components.

The exact observable test probabilities are:

| Prefix label | field -1 | field 0 | field +1 |
| --- | ---: | ---: | ---: |
| 0, large magnitude | 24753988159/193541963776 | 18179715/216006656 | 6228657913/48385490944 |
| 1, small magnitude | 327930767/1512046592 | 45150477/189005824 | 1301982431/6048186368 |

The exact optimal policy in the nine-policy class is (+1,0), with success 17787180025/48385490944, agreeing with the WP43H optimal one-reading policy. The alternative (-1,0) has regret 0.0008300189264687024, far below the requested tolerance. Deciding between these nearly tied actions exactly is unnecessary.

Freeze the nine checkpoints and confidence/branch tolerances from Section 3, and use standard-library Random seeds 0 through 11 (per-probe seeds 1009*seed+31*(u+2)). Each categorical draw uses a uniformly sampled integer with a common denominator for its two success probabilities. Compare retirement with a uniform-acquisition baseline that uses the identical per-probe streams, branch stopping rule and tolerance, but continues sampling all three probes at every checkpoint until both branches freeze. No model information enters either decision rule. These are paired finite synthetic diagnostics, not measured hardware or a statistical efficiency guarantee.

| Method | Issued certificates / 12 | Total reset trials | Mean reset trials |
| --- | ---: | ---: | ---: |
| Uniform acquisition | 12 | 4521984 | 376832 |
| Retirement and branch freezing | 12 | 3211264 | 267605.333333 |

The retirement method uses 28.9855 percent fewer trials in this cohort (saving 1310720); all 12 issued certificates pass exact arithmetic replay. Nine policies are exactly optimal and three select the near-tied alternative; mean true regret is 0.0002075047316171756 and maximum 0.0008300189264687024. All retirements eliminate field 0 from the large-magnitude branch, and all small-magnitude branches freeze at count 16384. Once both events occur, the zero-field probe is no longer needed. The other two probes reach count 131072 in eleven cases and 65536 in one. The comparison isolates the acquisition savings due to removal of obligations, not an advantage of a different confidence criterion.

For seed zero the three proof records are: retire field 0 on large magnitude, comparing 1400/16384 and 2101/16384 successes with the outward confidence bounds; freeze small magnitude with field 0 and regret bound 245/16384; freeze large magnitude with field +1 and regret bound 37573/4194304. The final composed regret bound is 100293/4194304, approximately 0.023912. It does not need any subsequent reconstruction of the microscopic configuration. The verifier checks arithmetic, not the truth of the recorded data.

## 5. Scope and next objective

This is composable, observable, model-independent acquisition of a fixed two-branch continuation certificate using reset probes. The policy deployment is no-reset, but the calibration is not. A full recurrent unknown-model calculus needs additional identifiability and exploration conditions to acquire context-matched tests in one evolving physical world. The finite example does not learn every predictive update, establish uniform conditional-history regret, claim a storage-bit or computation lower bound, charge thermodynamic work, or independently certify the programme. The next step is a certificate algebra for shared nested continuation trees with explicit resource- and context-indexed validity, and a reset-free acquisition contract based on reachable repeated contexts or justified transport; no unproved equivalence of such contexts may be assumed.
