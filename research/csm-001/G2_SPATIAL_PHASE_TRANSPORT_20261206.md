# CSM-G2-WP51 — phase-resolved local conservative dynamics and spatial posterior instruments

Internal analytical candidate. WP49 #4108, WP50 #4110 and combined public #4111 verified merged at 8597298c86dbf02aaa1e30ffb563f08ac1f499c4, 54b60b7f3277a912d953b612c491181245babf57 and c4a0faddbc12423d9887a797798a460fb2736482 respectively; both headings and figures verified live, capture 1711f5411e204b0780c04ca9e7e6aaab. Protected base 47519d259501113125aa5f4a2d7e02c4b156956d. Continues the Steward-directed spatial phase frontier. No independent certification, novelty, G3 promotion, or full diffusive-time hydrodynamic closure claim.

## 1. A precise spatial observation contract

Use WP24 and WP50's periodic square bilayer, even side n, m=n^2 cells, fixed sufficiently low positive temperature in WP50's imported surface-order theorem regime. Physical occupations x,y have total count m; transformed spins sigma=2x-1 and tau=1-2y are two zero-field ferromagnetic Ising layers with equal total magnetization M. Each intralayer nearest-neighbor physical edge and vertical rung has an independent rate-one heat-bath clock. Updates preserve physical particle count. The stationary canonical law is pi_n. Choose a fair tie-break on M=0 and let S_0 be the initial magnetization sign. Write P_n^+ and P_n^- for the two phase-conditioned canonical initial laws, including the fair tie-break. They have equal prior weight and are related by simultaneous transformed spin reversal.

Fix a finite spatial target region A of physical sites in the infinite bilayer. It may include either layer, any finite number of sites and any known site identities. At a deterministic start time u_n>=0, consider a window of length T fixed in microscopic physical units. The start may tend to infinity polynomially in n. All observations, including selected future targets, are restricted to A and times in this window. The experiment may adaptively choose among any finite menu of site-time slots using earlier labels from this window and a common independent seed, including fresh replicate observations, arbitrary finite stopping and target selection. No feedback into the dynamics. There are no observations before the window in this contract. A channel at a chosen site can be the WP50 ternary channel or any common probability kernel from that physical occupation to a finite alphabet. The predictor may also target the hidden occupations themselves. We compare the complete joint transcript with initial phase if desired. A large waiting time before a short local observation window is NOT a large observation horizon.

Reference: choose a fair phase S, draw two independent infinite-volume pure Ising states of sign S in transformed coordinates, then run the same local conservative physical exchange dynamics on the infinite bilayer. The two transformed layers are independent only initially; vertical exchanges subsequently couple them. We will construct finite local references as well. The reference is not a phase-only independent-reading model, and no assumption of dynamic monotonicity is made.

## 2. A logarithmic entropy cost for the global constraint

Let R_n be the product of two independent periodic zero-field Ising laws in transformed coordinates before imposing equal magnetization. Write p_a for the single-layer magnetization probabilities and c_n=sum_a p_a^2 for the probability of equality. By Cauchy-Schwarz, c_n>=1/(m+1). The canonical law is R_n conditioned on equality. The phase-conditioned law P_n^+ has density 2/c_n on equality with M>0, 1/c_n on equality with M=0, and zero elsewhere. The tie convention gives normalization exactly. Thus

$$
D(P_n^+\Vert R_n)\le \log(2/c_n)\le\log(2(m+1)).
$$

The minus case is identical. The entropy is a total-volume bound, not a relative entropy bound between arbitrary conditioned microscopic paths. It is derived directly from the collision structure, without importing a general equivalence-of-ensembles theorem at coexistence.

## 3. Entropy packing converts the global constraint into a local certificate

Take a square W of side w<n, containing both transformed layers. Pack k=floor(n/(w+1))^2 translated copies W_i on the torus with at least one unused cell between neighboring copies, including across the periodic wrap. Write O for their common complement. Under R_n conditional on O, the W_i are independent two-layer Gibbs specifications because the interaction range is one and there are no interaction edges between distinct boxes. For any common exterior o let R_i^o be its two-layer box specification. Relative entropy chain rule and entropy subadditivity against a product law give

$$
\sum_{i=1}^k\mathbb E_{P_n^+(O)}
D(P_n^+(X_{W_i}|O)\Vert R_i^O)
\le D(P_n^+\Vert R_n).
$$

Indeed the conditional divergence to the product equals the sum of marginal divergences plus the nonnegative total correlation, and the exterior marginal divergence is nonnegative. All reference probabilities are positive. Therefore at least one translated box has expected conditional divergence <=log(2/c_n)/k. Average its Gibbs kernel over the actual exterior law. By conditional Pinsker, Jensen and marginalization, the actual marginal on that box is within

$$
e_{n,w}=\sqrt{\frac{\log(2/c_n)}{2k}}
\le\sqrt{\frac{\log(2(m+1))}{2k}}
$$

in TV of that mixture of ordinary box Gibbs laws. Translation invariance of P_n^+ transports this conclusion to a prescribed W. We do NOT assume each box's conditional divergence is equal, because the common complement and packing need not have exact translation symmetry. Nor do we assert an approximation uniformly over exterior histories. Only the actual local marginal is controlled.

Let B be a retained inner square of W, both layers, with s=2|B_cells| physical sites. Identify transformed coordinates in B. The mixture of box Gibbs laws is stochastically dominated by the product plus-boundary box law, by the ferromagnetic monotonicity inherited from WP28–31. Write p^W_i for its positive-spin probabilities on the s sites, and

$$
p_n=\frac12\left(1+\mathbb E_{\pi_n}|M|/m\right).
$$

Under P_n^+, every transformed site in either layer has positive-spin probability p_n by translation symmetry, equality of magnetizations, simultaneous spin reversal and the fair tie. For the mixture's marginal probability q_i we have |q_i-p_n|<=e_{n,w}. The ordered coupling between the mixture and the plus-boundary law differs at site i with probability p^W_i-q_i. A union bound and the initial TV estimate prove

$$
d_{\rm box}(n,W,B)
=\min\left(1,(s+1)e_{n,w}+\sum_{i\in B}(p^W_i-p_n)_+\right)
$$

is an upper bound for the TV between P_n^+ restricted to B and the plus-boundary W marginal restricted to B. The positive part only weakens the estimate, ensuring a nonnegative enclosure even if p_n>p^W_i. The plus-boundary W law is a product over transformed layers, not over individual sites. The minus result follows by spin reversal. All physical-coordinate marginals have the same TV estimates by the invertible lower-layer sign transform.

For comparison with the infinite pure phase, let p_star=(1+m_star(beta))/2. The pure plus state is dominated on W by the plus-boundary specification. The same monotone coupling and union bound give the additional term sum_(i in B)(p^W_i-p_star), nonnegative by domination. Hence

$$
d_{\rm pure}=\min\left(1,(s+1)e_{n,w}
+\sum_{i\in B}(p^W_i-p_n)_+
+\sum_{i\in B}(p^W_i-p_\star)\right).
$$

This is an explicit finite bound if the equilibrium inputs are enclosed. It does not require a global spectral gap, conditioning on an independent pure prior after every observation, or equality of the whole canonical and product laws. At fixed B and W, e tends to zero as n grows. WP50 implies p_n->p_star by bounded convergence of |M|/m in probability. For W exhausting the lattice around fixed B, p^W_i decreases to p_star by the plus-boundary construction. Thus the phase-conditioned local prior converges in TV to the corresponding product pure phase on every fixed B. The order of limits is essential: first n grows at fixed W,B, then W grows. This proves the desired local equilibrium equivalence at coexistence directly for this canonical collision model.

## 4. From local equilibrium to actual conservative paths

Let B contain A at graph distance at least d>=1 from its complement, using the graph of physical and interaction edges (both layers and rungs). Its finite reference suppresses physical exchanges across B and freezes exterior transformed spins to S. Initialize the retained local configurations by the phase-indexed plus/minus W marginal on B, not by a fixed local count. The reference conserves whatever physical particle count the initial retained B configuration has. This is a count mixture and a reflecting proof-device buffer, not a claim that the true B marginal is an autonomous Markov process.

Given S, maximally couple the initial B marginal of the phase-conditioned torus and reference. On matching initial B bits, share internal bond clocks and heat-bath uniforms. A mismatch at any site of A at ANY time in the window must trace a backward dependency chain to B complement (including a suppressed crossing). WP32's local update reads at most 2+2J bits with J=4 interaction degree, and physical degree Delta=5. Each step moves at most two graph edges. Thus the first r=ceil(d/2) ordered distinct bond events have at most a^r candidate sequences per starting site, a=Delta(2+2J)=50. For each sequence the expected number of strictly time-ordered events in the entire length-T window is T^r/r!, by Poisson factorial moments including repeated clocks. Union bound over the finite target sites and these sequences gives

$$
d_{\rm prop}(A,d,T)=\min(1,|A|(50T)^r/r!).
$$

This event covers every time in the window, not merely one prescribed query. The starting site has finitely many possible first edges; the starting time may be arbitrary because we count all ordered events anywhere in the interval. Finite paths have finitely many local clock events. For the infinite reference, the same summable factorial bound proves that the backwards dependency exploration for each finite site-time window has almost surely finite spatial extent. Consistent finite-box graphical constructions therefore define the infinite conservative process, with no need to assume infinite-volume mixing. Its initial pure product Gibbs law is invariant: the individual bond heat bath preserves the full Gibbs law by conditional resampling given exterior and bond count (the transformed coordinate change is invertible); finite collections of internal clocks preserve it, and the finite-speed limit extends invariance to local tests. The finite reflecting comparison does not require that its initial W marginal is invariant under its artificial boundary rates.

To compare directly with the infinite pure-phase path on A, couple torus and infinite configurations on B with probability of mismatch <=d_pure and use identical clocks on internal B edges, arbitrary outside coupling. The same dependency-chain argument for either side gives the propagation term as written: one common sequence of internal clock events leading to the boundary is necessary, possibly ending at a crossing event from either side. For n sufficiently large compared with B, crossing and dependency edges near B have a natural one-to-one local identification with the infinite graph and their clocks may also be shared; outside B spins need not be coupled. For the finite reflecting reference, simply ignore the shared crossing clocks on the reference side. Thus no factor of two is needed for the propagation term in either comparison. Count potential edge sequences, not a separate union over reference trajectories.

## 5. The phase survives the wait, not arbitrary long local observation

Put b_n=P_pi(|M|<=2). If the sign at time u differs from S_0 then either the initial state was in the central band or a rung clock has occurred with pre-jump magnetization in that band. Include ties at the endpoint and use a fresh fair tie there. Since there are m rung clocks and the microscopic process is stationary,

$$
d_{\rm slip}(n,u)=\min(1,(1+mu)b_n)
$$

bounds the sign mismatch probability. WP24 bounds b_n by (m+1)exp(-c n) for sufficiently large n. At deterministic time u the joint law of X_u with its fair current sign is exactly the fair stationary phase mixture. Couple S_0 to that sign by the physical waiting path, then couple its B marginal to the corresponding reference. The future clock process is independent of the past given X_u. A common independent policy seed and fresh observation noise produce identical transcripts whenever the hidden paths on A agree throughout the window. Thus for the finite retained-box reference, even including the initial phase label and a selected terminal target,

$$
\begin{aligned}
\mathrm{TV}(P_{S_0,H,Z},Q_{S,H,Z})&\le D_{\rm loc},\\
D_{\rm loc}&=\min(1,d_{\rm slip}+d_{\rm box}+d_{\rm prop}),\\
\mathbb E_{H\sim P}\mathrm{TV}(P(Z|H),Q(Z|H))&\le\min(1,2D_{\rm loc}).
\end{aligned}
$$

Use d_pure instead for the infinite pure-phase reference. The conditional result is WP50's joint TV triangle identity with arbitrary reference conditional on reference-null histories. The phase label is latent unless explicitly provided by the experiment; marginalize it for the observer's actual history. There is no potential-menu or query-count factor because the coupling event covers the whole permitted site-time window; any finite adaptive transcript is a common stochastic function of this path and independent noise. This is stronger than applying a stationary averaged sensor discrepancy at the selected time.

At fixed A,T and deterministic polynomial waiting u_n, first take B large for the factorial propagation bound, then W large for its pure-phase marginal, then n large for the entropy-packing and sign-slip terms. The infimum of finite reference certificates tends to zero in this iterated approximation sense. Equivalently the true phase-tagged local path converges in TV to the pure-phase mixture on every fixed site-time window; the comparison holds uniformly over the finite policies restricted to that window. No small-evidence floor is required for actual-history mean conditional predictions. We do not control a succession of windows whose union has a polynomial-length observation horizon: intermediate observations can select atypical states and carry time correlations. The result also does not derive a scale-uniform hydrodynamic generator for growing blocks or assert Markovian closure under arbitrary continuation.

## 6. The retained posterior is a typed dynamical state, not just a phase belief

For finite B, denote its physical configurations by z and the reference phase by s. Retain the joint posterior weights w_s(z) over the two finite local chains. Between actual observation times, propagate by the genuine finite reference heat-bath semigroup exp(h G_s). For a new observed label a at identified site i, multiply by its likelihood L_i(a|z) and normalize jointly:

$$
w'_s(z)=
\frac{L_i(a|z)(w_s e^{hG_s})(z)}
{\sum_{s',z'}L_i(a|z')(w_{s'}e^{hG_{s'}})(z')}.
$$

The conserved physical count in each reference trajectory is preserved by G_s. The count mixture is represented in w_s, as are the phase probability sum_z w_+(z) and spatial posterior information. The common evidence is the denominator. This is exactly a composition of normalized state-output stochastic instruments in WP50's typed sense, for the admitted buffered observation window. It is not a finite-dimensional exact quotient of the entire torus. State cost grows exponentially with retained volume; the proof establishes finite-volume locality and a composition contract, not efficient hydrodynamic compression. WP29's static spatial posterior field representation at one observation time is consistent with the likelihood update; the general time-dependent posterior is a local configuration law, not automatically an Ising Gibbs field with only site potentials.

## 7. A sharp reason why phase alone cannot suffice

Even when the positive phase is GIVEN, a single spatially identified reading changes the posterior of the occupation at its site. At any finite temperature in a pure Ising phase the site occupation probability p is strictly between zero and one, by positive single-site Gibbs probabilities. For the same weak channel at reveal t>0, conditional on + and - the hidden probabilities are

$$
p_+=\frac{2p}{1+p},\qquad
p_-=\frac{p}{2-p},\qquad
p_+-p_-=\frac{3p(1-p)}{(1+p)(2-p)}>0.
$$

Predict a fresh reading at this SAME site after lag h>0. Its occupation cannot change unless an incident physical clock fires. Future clocks are independent of the earlier label; their probability of firing is at most Delta h. Therefore the two conditional hidden probabilities at lag h differ by at least p_+-p_--2Delta h. The gap of positive-label predictions is at least

$$
g(h)=\frac{t}{3}(p_+-p_--2\Delta h)_+ .
$$

For h sufficiently small this is positive, although the phase belief is identical (certainty of positive phase) for both histories. A predictor retaining only that belief and the common target metadata must assign the same prediction to both histories; its actual-law expected absolute error of the positive-label probability is at least min(t(1+p)/3,t(2-p)/3) g(h). This also lower-bounds its mean conditional TV error because a singleton output event detects the positive probability discrepancy. It is an obstruction to the *phase-only* state, not to phase-plus-conserved-count-plus-configuration state; it makes no assertion about every smaller possible predictive statistic. It is not an equilibrium phase-coexistence artifact, since the phase is already known. This provides an operational reason to preserve a spatial posterior.

## 8. Finite exact reference and verification

The bounded oracle enumerates only the 65536 configurations of ONE 4 by 4 transformed layer, grouping its exact integer weights by up count and selected two-site pattern. Collision conditioning weights each upper-layer pattern by the other layer's same-count partition, with fair sign weighting (2 for positive count, 1 for ties, 0 for negative). This never enumerates the 32-site half-filled sector. It cross-checks collision and central-band probabilities against WP24's independent count transfer. Use aligned-bond weight A=exp(2 beta)=4, half reveal, known positive canonical initial phase and lag h=1/100000. Exact rational results:

| Quantity | Value (rounded for display) |
| --- | ---: |
| Prior upper occupation p | 0.999745697592 |
| Posterior after positive reading | 0.999872832627 |
| Posterior after negative reading | 0.999491524491 |
| Future positive-label gap lower | 0.000046884689 |
| Phase-only mean conditional TV lower | 0.000007816102 |

Last two entries rounded downward. The finite fixture is at beta=log 2, not an extrapolation to the sufficiently-low-temperature theorem range. At A=16 the same lag gives a vacuous gap lower because the finite system is much closer to saturation; no positive finite gap claim at that lag. The first test used h=1/10000 at A=4, which exceeded the sufficient lag for its conservative clock bound; it failed and was corrected to a strictly certified lag after diagnostic replay capture 4f80cd54a6464fca82d63c9f60c32d19. The analytic inequality was not relaxed.

The exact two-site marginal TV to a 2 by 2 plus-boundary box (one transformed layer, adjacent sites) is approximately 0.008003411212 at A=4, and 0.000030688690 at A=16 (upward-rounded). These are finite equilibrium diagnostic comparisons, not the full dynamic bound. The general packing bound is conservative. For w=7, using only c_n>=1/(m+1), upper-rounded e values are:

| Torus side n | Separated boxes k | e upper |
| ---: | ---: | ---: |
| 128 | 256 | 0.147902 |
| 512 | 4096 | 0.041340 |
| 2048 | 65536 | 0.011322 |
| 8192 | 1048576 | 0.003058 |

These are arithmetic evaluations, not simulation or complete finite dynamic predictions. Multiplying by retained-site counts and adding boundary/propagation terms may be vacuous at practical sizes; no fully calibrated nontrivial finite spatial transport guarantee is asserted from the packing formula. Exact local clock kernel checks normalized rows, detailed balance on the one-cell example and physical count preservation on all two-by-two bilayer local configurations. Its continuous-time generator is number of internal bonds times (kernel-I). Seven scoped regression groups cover packing, entropy fixture, monotone-coupling marginal estimate, path-budget arithmetic, exact canonical marginal/posterior and strict obstruction, physical local kernel and rejected invalid inputs. The finite fixtures are not independent validation of infinite-volume proofs.

## 9. Remaining decisive boundary

We have united global phase, local conserved dynamics and spatial posterior information for fixed local observation windows, including a polynomial wait before the window. This is a bounded positive dynamic phase closure theorem in a genuine finite-range conservative system, plus an obstruction to retaining phase alone. The crucial unresolved problem is closure for observations distributed over the actual diffusive horizon, not only a bounded observation window after a long wait. Need a within-phase, conserved-density transport comparison with explicit posterior-dependent errors or a sharp obstruction, and a smaller predictive representation of the local configuration posterior. WP29/31's spatial Gibbs results do not by themselves prove such a dynamic reduction. The proof ingredients are classical chain rule, Pinsker, finite-range factorization, monotone Gibbs comparison, graphical finite propagation and Bayes; the scoped synthesis via canonical collision entropy packing and phase-conditioned local dynamic comparison requires source-semantic and non-author specialist review. No new originality assertion.
