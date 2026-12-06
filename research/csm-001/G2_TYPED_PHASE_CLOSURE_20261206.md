# CSM-G2-WP50 — typed closure contracts and dynamic collective phase

Steward-authorized consolidation and bounded bilayer extension. Base 10b21252da4ab041d799889d58251d8de4c6c8c5 contains WP48 and the previously admitted WP01–47 research. WP49 #4108 is a separate concurrent calibration candidate, not a dependency of this theorem. Internal analytical candidates, originality unadjudicated; no independent MATHCERT, G2/G3 promotion or universal thermodynamic claim.

## 1. One mathematical interface for physical evolution and observation

Let X,X' be finite microscopic state sets, C:X->Y and C':X'->Y' deterministic reductions, and Z an observation alphabet. A stochastic instrument I_a(x;dx',dz) for action a is a normalized row of nonnegative probabilities on X' times Z. It represents evolution and acquisition of evidence together. A reduced instrument J_a(y;dy',dz) operates on retained states. The type includes its admissible input family, action contract, labels and retained output. Exact Markov quotient closure is the identity

$$
(C'\times\mathrm{id})_*I_a(x)=J_a(C(x)).
$$

It is sufficient for equality of all reduced output laws and necessary for equality of the joint retained-state-and-label law for every microscopic prior, by testing point masses. Serial composition follows by summing the intermediate state and label; for independent factors, tensor product follows by multiplying row probabilities. Adaptive serial composition is exact under a common causal action rule, because on a matched retained/observed prefix the next instrument agrees. An independent common seed can be conditioned upon. This is stronger than the terminal predictive linear-space contract of WP20, which need only reproduce the specified evidence and targets; exact finite sufficient linear spans need not descend to a Markov quotient.

Weighted open networks (WP01) have the analogous linear intertwining in nonnegative matrices before normalization. Column masses must be retained; these matrices are not automatically stochastic. A subprobability instrument can be completed with a reject label and state, thereby preserving evidence as a probability of acceptance; arbitrary unnormalized weights need their own mass bookkeeping. Normalizing independently at an intermediate interface without retaining the normalizer changes the experiment.

Define the row defect

$$
\delta_a(x)=\operatorname{TV}((C'\times\mathrm{id})_*I_a(x),J_a(C(x))).
$$

For changing state spaces and reductions, finite common causal policies, fresh stochastic instruments and initial microscopic/reduced law discrepancy delta_0=TV(C_*P_0,Q_0), we have

$$
\operatorname{TV}(P_{\rm transcript},Q_{\rm transcript})
\le\min\{1,\delta_0+\mathbb E_P\sum_{i\ {\rm actual}}\delta_{a_i}(X_{i-1})\}.
$$

Proof: maximally couple the retained initial states, then on a matched prefix couple the joint projected next state and emitted label maximally. Disintegrate the actual microscopic row given its projected result so that the microscopic marginal is preserved. The conditional mismatch probability is the displayed row defect. After mismatch run both correct marginal instruments. The probability of any mismatch is bounded by initial mismatch plus the sum of actual-law expected defects (drop the nonnegative survival indicators). Padded stopped actions contribute zero. Marginalize unobserved retained states at the end. Tensor products of independent row kernels have TV discrepancy at most the sum of constituent defects by the same coupling. If a row defect is uniformly bounded, this gives uniform finite-step closure. If its sum is controlled only under a specified actual generating law, this gives statistical closure, not uniform closure after arbitrary conditioning.

For a terminal history H and target Z, the conditional triangle identity gives

$$
\mathbb E_{H\sim P}\operatorname{TV}(P(Z|H),Q(Z|H))
\le\min\{1,2\operatorname{TV}(P_{H,Z},Q_{H,Z})\}.
$$

Indeed insert the joint law with P history marginal and Q conditional, taking any Q conditional at reference-null histories. Its difference from Q in TV equals TV(P_H,Q_H), which is bounded by joint TV. This proves the expectation bound without a minimum evidence. Uniform conditioning at a prescribed rare history requires a distinct relative/evidence certificate. WP36 supplies this distinction.

A terminal block certificate can replace a whole experiment and survives common stochastic postprocessing by data processing. It cannot automatically be used as a state-output instrument in a new physical context: the continuation must either factor through its retained output or be included in the verified block contract. The WP37–49 finite transport certificates are statistical terminal/block comparisons under explicit stationary inputs. WP10–16 positive transfer and small-gain certificates concern other typed admissible composition classes. WP29–31 characterize static posterior locality for specified observation-induced Gibbs fields. These are not interchangeable theorem hypotheses.

## 2. Test the calculus on the conservative low-temperature bilayer

Use exactly WP24's even n by n periodic square bilayer (n>=4), m=n^2 cells, nearest-neighbor exchanges within each layer and vertical rung exchanges, one physical unit-rate heat-bath clock per edge. Occupations x_i,y_i are binary, total sum x+y=m. Transformed spins sigma_i=2x_i-1, tau_i=1-2y_i have weight exp(beta times sum of their intralayer nearest-neighbor spin products). Set M=sum sigma_i=sum tau_i. The stationary common magnetization distribution is q_a=p_a^2/sum_b p_b^2 where p_a is the one-layer zero-field torus magnetization law. All transitions preserve total count, and detailed balance yields stationarity. Layer swap preserves each vertical pair count x_i+y_i, conjugates the generator and sends M to -M. Only rung moves change M, by at most two.

Specify an observation instrument distinct from WP29's spatially identified observations: at each queried deterministic time in [0,T], draw a fresh uniformly random upper-layer site with replacement, independently conditional on the full path; hide the sampled site identity. Erase with probability 1-t, otherwise report a positive label with probability 2/3 at a positive spin and 1/3 at a negative spin. The common policy may choose unused fresh slots at nondecreasing times based on past labels and a finite independent seed, including a selected future label; the total actual query cap is q. No feedback on physical rates. Conditional on the physical path, each raw label law at time u is

$$
P(+|X_u)=t(1/2+M_u/(6m)),\quad
P(-|X_u)=t(1/2-M_u/(6m)),\quad P(e|X_u)=1-t.
$$

These are independent fresh label draws conditional on the path and selected slots. Concealing site identity matters; the reduced model is not being asserted sufficient for a spatially resolved local observation.

For reference amplitude a in (0,1], retain only a frozen sign S with fair prior. Given S, every selected fresh label has the same ternary law with M/m replaced by aS. Use the microscopic initial sign for S, breaking the zero-magnetization tie with a fair independent coin; by symmetry S is fair. Reference evidence is updated by an ordinary two-state Bayes filter. If p is the posterior probability of S=+1 then

$$
p_{\rm new}=\frac{p\,q_+(z)}{p\,q_+(z)+(1-p)q_-(z)},\qquad
P_{\rm ref}(+|H)=t\left(\frac12+\frac a6(2p-1)\right),
$$

where q_+,q_- are the respective ternary rows. Erasure with positive probability leaves p unchanged. Zero-evidence words are not assigned a Bayes update; the conditional comparison allows arbitrary reference conditionals there.

## 3. Explicit phase-band path certificate

For 0<epsilon<a and 2/m<=epsilon/2, define b=P_pi(||M|/m-a|>=epsilon/2). By stationarity the probability of the initial bad event is at most b. Starting within the inner good band, a first exit from the outer band ||M|/m-a|<=epsilon must have a predecessor satisfying ||M|/m-a|>=epsilon/2, since a single rung jump changes |M|/m by at most 2/m. Sign cannot cross without leaving that band or a direct jump between its positive and negative intervals. If those intervals are separated by at most one jump, the predecessor still belongs to the bad half-band unless it is in the inner band: more directly, starting at |M|/m>a-epsilon/2>epsilon/2>=2/m, crossing zero requires a rung clock with pre-jump |M|/m<=2/m, hence ||M|/m-a|>epsilon/2 (as a>epsilon). In either case the first sign loss or outer-band exit is charged to a rung clock with bad predecessor. Stationary expected number of such clock opportunities in [0,T] is m T b by the intensity formula, whether or not an exchange occurs. Therefore

$$
\Pr\left(\sup_{0\le u\le T}|M_u/m-aS|>\epsilon\right)
\le\min\{1,(1+mT)b\}.
$$

The event excludes M_0=0 automatically when the inner band holds. A first sign crossing at a time with zero magnetization is also included. For any path within the event's complement, conditional label TV at each possible query is at most t epsilon/6. Couple fresh labels at common prefixes maximally, exactly as in Section 1, or charge the whole bad-path event once and then q times the good-path defect. Independence of the new sampled sites from past labels conditional on the path is essential. Thus

$$
\operatorname{TV}(P,Q)\le
\min\{1,(1+mT)b+q t\epsilon/6\},
\quad
\mathbb E_P\operatorname{TV}(P(Z|H),Q(Z|H))
\le \min\{1,2(1+mT)b+q t\epsilon/3\}.
$$

No potential-menu count, hidden-path stationarity after selection, or assumed mixing within a phase enters. This is a dynamic statistical closure theorem for anonymous collective probes on the actual conservative bilayer. It is not exact pointwise quotient closure of the full configuration process.

## 4. Fixed positive temperature and polynomial physical horizons

Take beta in WP24's specified sufficiently-low fixed-temperature range. Set a=m_star(beta), spontaneous magnetization. The imported periodic surface-order theorem of Bodineau–Ioffe–Velenik (WP24, Theorem 2.1.1, https://www.unige.ch/~velenik/papers/BIV00.pdf) gives exp(-c n) for the one-layer lower-magnitude event at a fixed threshold strictly below m_star and above the theorem's lower threshold. For each fixed epsilon>0 small enough, choose such a threshold above m_star-epsilon/2. This bounds the lower part of b. For completeness the upper-magnitude tail follows from the same equilibrium ferromagnetic inputs used by WP28–31, without assuming a concentration estimate for the conservative dynamics.

Let Z_n^+(h) be the one-layer partition with plus boundary and dimensionless uniform field h. The derivative of m^-1 log Z_n^+(h) is the mean spin per site. At fixed h>0, the finite-volume average converges to m(h), the unique infinite-volume magnetization (WP28's Lee–Yang uniqueness and finite-range DLR compactness; bulk subsequences converge locally to this unique state, boundary fraction vanishes). By ferromagnetic monotonicity m(h) decreases to m_star as h decreases to zero: limits satisfy zero-field DLR, dominate the maximal zero-field state, and cannot exceed it by maximality. Integrating the bounded derivative from zero to h and dominated convergence yields the limit of m^-1 log[Z_n^+(h)/Z_n^+(0)] equal to integral_0^h m(u) du. Periodic and plus-boundary log partition functions differ by O_beta(n) uniformly in h, by the number of changed boundary bonds. Thus the same limit holds periodically. Choose small fixed h so that m(u)<=m_star+epsilon/4 for 0<u<=h. For sufficiently large n the periodic log moment generating function per site is <=h(m_star+epsilon/3). Chernoff gives P(M/m>=m_star+epsilon/2)<=exp(-h epsilon m/6); complement symmetry handles the negative tail. If the threshold exceeds one the event is empty.

WP24's collision conditioning transfers both tails with factor at most m+1. Hence for each fixed sufficiently small epsilon, b<= (m+1)(exp(-c_epsilon n)+2 exp(-c'_epsilon m)) for sufficiently large n, with positive constants not numerically calibrated here. For any polynomial physical horizon T=T_n and fixed actual query cap q, (1+mT)b tends to zero. The finite path certificate then gives limsup mean conditional TV <= q t epsilon/3. Send epsilon down to zero *after* the large n limit. We obtain convergence of the complete adaptive anonymous transcript law and mean conditional prediction to the two-state frozen-phase Bayesian model. This works at diffusive and any fixed polynomial physical horizons, fixed reveal and actual depth. It does not give a uniform shrinking-epsilon rate or arbitrary growing depth, exponential switching-time model, phase-internal local hydrodynamics, spatially identified measurement closure or controlled feedback.

## 5. Phase information is necessary under a count-only contract

The entire vertical-pair count history (at all times) has identical law under stationary initial measures conditioned on M_0>0 versus M_0<0, because layer exchange conjugates the dynamics and leaves every count invariant. The preceding phase concentration and path bound, after conditioning on either sign (cost at most the reciprocal of the sign probability, tending to two), gives distinct future positive-output probabilities tending to t(1/2+a/6) and t(1/2-a/6) on polynomial horizons. Their gap is t a/3. Any one predictor using only the count history and not the choice of sign-conditioned prior has the same input distribution in both experiments. By the triangle inequality and Jensen the sum of its two expected absolute errors is at least the gap of these marginal output probabilities. At least one error has liminf lower bound t a/6 in the sense of the maximum over the two priors. For t>0 this is nonzero. This is an obstruction to all-priors count-only prediction, not a claim that every predictor for the fixed symmetric prior fails. For that prior a posterior belief about S is sufficient in the limiting anonymous contract.

For example after one positive reading at the fair prior the reference belief is p=1/2+a/6, so the next positive probability is t(1/2+a^2/18); after one negative reading it is t(1/2-a^2/18). Their difference is t a^2/9. The phase is a physically necessary hidden variable in the reference, but the observer need retain only its one-dimensional posterior belief for this experiment. This does not contradict WP29's within-phase nonlocality for spatially identified observations: those observations induce spatial fields; anonymous observations depend only on collective magnetization.

## 6. Exact finite bilayer oracle

Use WP24's one-layer exact integer row transfer on the 4 by 4 torus, aligned weight A=exp(2 beta)=16, beta=log 4. Square its normalized count probabilities and renormalize to obtain the canonical bilayer distribution (32 physical sites, half filled). Exact nonsaturated probability is approximately 5.960835832633623e-8. There are precisely two fully ordered states with |M|=m. Conditional on being in one, all intralayer exchanges hold and an accepted rung move breaks four aligned bonds in each transformed layer. The new/old weight ratio is A^-8. Its first-exit intensity is m/(1+A^8)=16/(1+16^8), exactly. Couple the initial sign with the saturated reference a=1; before first exit the actual upper spin is that sign at every site. Thus for any finite number of fresh anonymous scalar queries, joint TV<=P(nonsaturated initially)+T m/(1+A^8) and mean conditional TV <= twice this sum, capped at one. The bound does not depend on the number of queries because labels can be identical until the first physical exit. This special low-temperature small-volume calculation is not the fixed-temperature large-volume theorem with a=m_star.

| Physical time horizon T | Complete mean conditional TV upper |
|---:|---:|
| 16 | 0.000000238427 |
| 64 | 0.000000596054 |
| 256 | 0.000002026566 |
| 1024 | 0.000007748612 |

Exact rational computation, upward-rounded; not a simulation or measured prediction error. At t=1/2,a=1, a positive reading changes belief from 1/2 to 2/3; next positive probability is 5/18, next negative 2/9, erasure 1/2. The general band certificate on this same finite fixture with epsilon=1/4,T=16,q=4 is <=0.166698 (much weaker because it uses rate-one clock opportunities and a uniform amplitude tolerance). The saturated first-exit argument exploits exact local energy; it is not extrapolated to growing n.

Seven scoped regressions pass (capture bcd49a92e0214eedad0ddda1c45d6588): exact row commutation, explicit adaptive composition by finite enumeration, reference-null conditional bound, exact phase filter versus complete word likelihoods, band threshold equality, integer bilayer saturation bound and rejected invalid contracts. These are local finite algebra and arithmetic checks, not independent proof or thermodynamic certification.

## 7. Consolidation and novelty review dossier

- WP01 typed weighted gluing and WP20 all-priors predictive spaces: classical sum-product, probabilistic automata and strong lumpability precedents are explicitly recorded. The useful CSM contract distinction is retained; no priority claim.
- WP10/WP13–16 finite predictive-polytope witnesses and support-aware reusable interacting certificates: candidate G2 preservation results. Compare positive realization/invariant cone theory, hidden Markov Gibbs regularity, Dobrushin and small-gain literature already enumerated in those packets; exact converse/novelty remains open.
- WP29/WP31 exact essential posterior oscillation identity and almost-sure uniqueness for the correlated observation field: candidate G2 obstruction/preservation pair. Source lock the Gibbs/non-Gibbs transformation criteria, hidden-field uniqueness and almost-Gibbs precedents; distinguish the exact scoped envelope identity from prior general bad-configuration mechanisms. Do not certify originality from a negative search.
- WP49 #4108 direct adaptive finite calibration is a separate candidate for mathematical review of the Hermite absolute-sum bound, reversible path supremum, compensated-jump comparison and inherited equilibrium estimates. The typed terminal-block boundary above applies; no claim of a general Markov quotient for the fluctuation vector.
- WP50 phase-band and frozen-phase comparison: coupling, Bayesian mixture, surface-order large deviations, Chernoff and ferromagnetic monotonicity are established ingredients. Exact candidate claim is the polynomial-horizon anonymous adaptive transcript comparison in this connected conservative bilayer and the paired count-only obstruction. Compare metastable reduction, hidden Markov filtering and phase-conditioned coarse-graining before claiming originality. The finite saturated oracle is a special explicit reference.

This is a claim-bounded review agenda, not completed source concordance or certification. The canonical G0 source audit remains partial and entropy/duality calculus remains underdeveloped. Next substantive target: extend the phase-retained model to spatially resolved observation and within-phase conserved-density transport. Seek a contract combining phase belief with local posterior field information and physical transport, or exhibit the obstruction that prevents this. Do not equate the present frozen-phase sufficiency with general dynamic phase closure.
