# CSM-G2-WP52 — phase-conditioned relaxation and separated spatial observation episodes

Internal analytical candidate. WP51 #4123 and public #4125 verified merged at 35f66d7a6ba3f5a0176c47a2e4937cc5b664928d and 5396969807a12d59584038320e6c11f43f886490; live heading and figure verified capture aede1e98f2944099b54ff875284e1cdc. Protected base c4ed3c8329620c9d22a04cc85bcfe534a6b86b48. Retain WP24/50/51's even square torus bilayer, m=n^2 cells, total physical count m, fixed sufficiently low positive temperature in the inherited surface-order regime, autonomous rate-one conservative bond heat baths. No independent certification, originality claim or gate promotion.

## 1. A genuinely long spatial observation contract

WP51 compares a bounded microscopic observation window after a deterministic polynomial wait. Here there are at most J observation episodes, each of duration at most a fixed T in microscopic time, and each restricted to a fixed finite set A of spatially identified physical sites (either layer). For convenience pad each episode to length T and any unused slots with dummy labels. At most q actual finite-alphabet readings or targets per episode, alphabet size at most a, with a common independent seed and arbitrary finite menus. The next episode's start time may depend on prior labels and the seed; within each episode later site-time slots may depend on earlier labels. All times are nondecreasing; each episode's start is at least g_n after the previous episode's padded end, with g_n tending to infinity. The first start is deterministic conditional on the seed, and every episode ends by U_n, bounded by a fixed polynomial in n. No pre-experiment evidence, hidden-state access or feedback to the rates. Target identity is recoverable from seed and labels and belongs to the history. If fewer episodes are used, pad with common dummy episodes without a physical read; the comparison can instead stop at the corresponding prefix.

This includes finitely many observations at distinct fixed macroscopic diffusive times, i.e. microscopic times n^2 t_j, as well as bounded bursts around those times. It excludes increasing observation density on the diffusive scale and unbounded numbers of episodes. In particular it does not assert independence of readings separated by only a bounded microscopic lag.

Reference: choose a fair frozen phase S. At the start of each episode independently given S, initialize the two transformed Ising layers with independent infinite-volume pure Gibbs states of sign S, and run the actual infinite conservative exchange process within the episode. Use the same policy and independent observation channel. Keep a joint phase/local posterior inside an episode (WP51); between episodes discard the local configuration posterior, retaining the scalar phase belief. The word likelihood for each episode includes the correlations between its readings and the effect of the local physical transport. This is not WP50's independent anonymous-label model inside an episode.

## 2. Pure-phase dynamics is ergodic without assuming a mixing rate

Write nu_s for the independent product of two pure Ising phases of sign s in transformed coordinates, viewed in physical occupation coordinates by the invertible lower-layer sign change. It is an infinite-volume Gibbs law for the physical pair energy, and is tail trivial: each pure DLR phase is extremal and tail trivial, and a joint tail event has almost surely constant sections in each independent layer, hence is constant almost surely. The usual finite-energy single-site conditional probabilities in either physical layer are uniformly bounded below by

$$
c_\beta=(1+e^{8\beta})^{-1}>0.
$$

Changing a single bit has Radon-Nikodym ratio between e^(-8 beta) and e^(8 beta); changing two bits or swapping arbitrary two sites has ratio at most C_beta=e^(16 beta) in either direction. These follow directly by conditioning on the exterior and counting at most four incident interaction bonds per flipped site. No translation or permutation invariance of Gibbs weights is assumed for these changes.

Let P_t^s be the infinite-volume heat-bath exchange semigroup. WP51's finite-propagation graphical construction gives existence, local continuity and invariance of nu_s. It is reversible: keeping only finitely many physical edge clocks gives a finite sum of self-adjoint heat-bath generators in L2(nu_s); the finite-propagation approximation passes the detailed-balance identity to bounded local tests and then to L2 by density and contraction. The same applies after deleting any one clock. Strong continuity follows first for local tests from their finitely many incident clocks, then for all L2 by density.

We prove that every invariant F in L2(nu_s) is constant. Fix an edge e. Its heat-bath kernel K_e is the orthogonal conditional-expectation projection onto the exterior and the occupation sum on e, because the Gibbs conditional resampling has exactly this law. Denote by Q_t the semigroup with this clock deleted. Reintroducing the independent rate-one Poisson clock yields the first-clock expansion

$$
P_t^s=e^{-t}Q_t+
\int_0^t e^{-u}Q_u K_e P_{t-u}^s\,du.
$$

All operators are contractions and strongly continuous. Hence (P_t^s-Q_t)F/t tends in L2 to (K_e-I)F as t decreases to zero. For invariant F, (Q_t F-F)/t therefore has limit -(K_e-I)F. Contractivity of Q_t gives inner product of this limit with F at most zero. But the inner product is ||(I-K_e)F||_2^2, since K_e is an orthogonal projection. It vanishes. Thus K_e F=F for every physical edge, and finite energy implies F is unchanged almost surely by swapping its endpoint bits (both active placements have positive conditional weight). The graph is connected, so every two-site transposition is a finite product of these edge swaps. Finite modifications preserve null sets, allowing composition of their almost-sure invariances. Therefore F is invariant under every finite transposition.

This is not yet tail triviality: a conservative swap cannot directly change a single occupation. Use a distant site as a particle reservoir in the following precise L2 argument. For any fixed site i, choose a bounded cylinder approximation f to F, and choose j outside its support and distinct from i. Let T_ij swap the two bits, R_i flip only bit i, and E be the event that the two bits are opposite. On E, f(T_ij X)=f(R_i X), because f does not read j. Swap invariance of F and the bounded change-of-measure ratio give

$$
\int_E |f-f\circ R_i|^2\,d\nu_s
\le 2(1+C_\beta)\|f-F\|_2^2.
$$

The integrand is measurable without bit j. Conditional on all other bits, E has probability at least c_beta. Consequently

$$
\|f-f\circ R_i\|_2^2
\le 2(1+C_\beta)c_\beta^{-1}\|f-F\|_2^2.
$$

Take cylinder approximations tending to F in L2, choosing j anew for each. The flip operator is bounded in L2 by the one-site ratio, so F=F composed with R_i almost surely. Repeat for every i, a countable set. For every finite region, all its bit patterns have positive conditional Gibbs probabilities, and invariance under all finite flips implies that F is measurable with respect to the exterior of that region (up to completion). Reverse martingale convergence then makes F tail measurable, hence constant. This argument uses the full physical connected exchange graph, positive finite-temperature rates and pure-phase tail triviality. It would fail for additional immobile constraints or zero-temperature forbidden moves. It does not imply a uniform spectral gap or quantitative decay rate.

By the spectral theorem for the self-adjoint contraction semigroup, the L2 limit of P_t^s f as t tends to infinity is the orthogonal projection onto the invariant functions. We have proved

$$
\lim_{t\to\infty}\|P_t^s f-\nu_s(f)\|_{L^2(\nu_s)}=0.
$$

In particular fixed pure-phase local fluctuations eventually lose their time correlation. This is a qualitative dynamical result, not an appeal to phase-internal finite-volume mixing.

## 3. Transfer relaxation to the actual growing canonical systems

Let P_t^n be the finite canonical semigroup, reversible for pi_n. Put s_n(x)=sign(M(x)) with value zero at the tie, and chi_+^n=(1+s_n)/2, chi_-^n=(1-s_n)/2. For any fixed bounded cylinder function f, identified in the torus for sufficiently large n, center by its two pure-phase expectations:

$$
F_n=f-\chi_+^n\nu_+(f)-\chi_-^n\nu_-(f).
$$

This is not the full stationary centering: the slow phase mode must be removed. WP51's phase-tagged fixed local path convergence implies for each fixed R>0

$$
\lim_{n\to\infty}\langle F_n,P_{2R}^nF_n\rangle_{\pi_n}
=\frac12\sum_{s=\pm1}
\langle f-\nu_s(f),P_{2R}^s(f-\nu_s(f))\rangle_{\nu_s}.
$$

Indeed use the phase-tagged path on the support of f at times 0 and 2R; WP24's sign-slip bound controls the additional use of the current sign, including ties, over this fixed interval. All functions are bounded, so TV convergence suffices. The right side tends to zero with R by Section 2.

For any t>=R, reversibility and the spectral theorem give the monotonic bound

$$
\|P_t^nF_n\|_{L^2(\pi_n)}^2
=\langle F_n,P_{2t}^nF_n\rangle_{\pi_n}
\le\langle F_n,P_{2R}^nF_n\rangle_{\pi_n}.
$$

First take n large at fixed R, with g_n>=R, then send R to infinity. Thus

$$
\lim_{n\to\infty}\sup_{t\ge g_n}
\|P_t^nF_n\|_{L^2(\pi_n)}=0
$$

for every g_n tending to infinity, no growth restriction on g_n for this centered estimate. The phase itself is retained only on the polynomial horizon of the contract: by WP24's rare central-band estimate the probability of any sign change or tie on [0,U_n] is at most

$$
b_{\rm slip}=\min(1,(1+mU_n)\pi_n(|M|\le2))\longrightarrow0.
$$

The estimate counts rung clock opportunities with a central predecessor, plus the initial central event. It does not use sign-conditioned stationarity. Centering by phase before relaxation is essential: the uncentered observable can retain order-one correlation over these horizons.

For a fixed finite buffer B containing A, let f_z be the indicator of physical configuration z on B, and F_(n,z) its phase-centered version. Define

$$
D_n(g;B)=\sum_{z\in\{0,1\}^{B}}\|P_g^nF_{n,z}\|_{L^2(\pi_n)}.
$$

It tends to zero at g=g_n by the finite sum above. Any cylinder test on B of absolute value at most one is a linear combination of f_z with coefficients of absolute value at most one; its phase-centered semigroup norm is bounded by D_n uniformly for all t>=g. No growing-B estimate is claimed. The quantity can be upper-bounded using stationary correlations at any R<=g as above; no efficient finite evaluation or quantitative rate is asserted here.

## 4. A conditional episode law is controlled by a physical buffer

Fix B containing A at graph distance d>=1 from B complement. For one bounded signed test of a complete episode word, fix the prior transcript and common seed; the next episode policy is then a deterministic causal rule with finite outcomes and duration T. Its expectation given the microscopic configuration at episode start is f^n(x), with |f^n|<=1. Run the finite reflecting B process with any fixed exterior transformed spins (choose plus for definiteness), starting at x restricted to B, and use the same episode policy. Its test expectation f_B(z) is a cylinder function of absolute value at most one. WP51's all-time dependency-chain bound

$$
p_B=\min(1,|A|(50T)^{\lceil d/2\rceil}/\lceil d/2\rceil!)
$$

applies uniformly over initial configurations. Coupling the full local paths and using the same fresh observation noise gives |f^n(x)-f_B(x_B)|<=2p_B; the same bound holds for the infinite process. It is unnecessary to condition on any particular word or to count potential query times. Let a_s be the signed test expectation in the reference episode started from nu_s. Then |a_s-nu_s(f_B)|<=2p_B.

Consider a particular previous word history H=h and initial phase S_0=s. Conditional on the seed, this event determines the previous episode's padded end time v_h and the next start t_h, with t_h-v_h>=g_n. Let E denote the event of that history and phase, measurable by the padded end time on this branch. More explicitly it is the event that the deterministic branch prescribed by the fixed labels occurs, so all its query times are deterministic on that event. The Markov property and fresh future noise give

$$
\mathbb E_P[1_E\,h_{\rm test}(\text{next word})]
=\mathbb E_P[1_E\,P_{t_h-v_h}^n f^n(X_{v_h})].
$$

No selected-time stationary law is used. Replace f^n by f_B (cost 2p_B P(E)). Compare its phase-centered part using Cauchy-Schwarz and unconditional stationarity at the deterministic v_h:

$$
|\mathbb E_P[1_E P_{t_h-v_h}^n F_n(X_{v_h})]|
\le \sqrt{P(E)} D_n(g_n;B).
$$

The remaining phase weights at the next start differ from certainty of s only on a sign-slip event (including a tie), and both reference expectations have absolute value at most one. Its contribution is bounded by 2 P(E and bad phase path), using the Markov property for the current phase weights. Replacing nu_s(f_B) by a_s costs another 2p_B P(E). Therefore for the two conditional next-word distributions, the actual probability-weighted signed discrepancy is bounded by

$$
2P(E)\,\mathrm{TV}(P(\text{word}|E),Q_s(\text{word}|h))
\le 4p_B P(E)+\sqrt{P(E)}D_n(g_n;B)
+2P(E\cap\mathrm{bad}).
$$

The inequality is uniform over bounded signed tests (the test may be different for each prefix), and the conditional law at actual-null events is irrelevant. The reference conditional includes the fixed phase in this comparison; the observer does not see it.

## 5. Compose episodes without enumerating the potential menu

With padding, each episode word has at most W=(a+1)^q possible values for a fixed seed, where the extra label is a dummy and deterministic action/target metadata is reconstructed from the word. Before episode j+1, there are at most 2 W^j possible phase-tagged prefixes. Summing the preceding conditional comparison over this partition and applying Cauchy-Schwarz yields expected next-word TV at most

$$
\min\left(1,2p_B+b_{\rm slip}
+\tfrac12\sqrt{2W^j}\,D_n(g_n;B)\right).
$$

The first episode has joint phase-tagged discrepancy d_1 bounded by WP51 (use its d_pure and first-start slip); it tends to zero uniformly over deterministic first starts <=U_n and episode policies. Conditional-law telescoping or maximal prefix coupling, as in WP50, yields the explicit bound

$$
D_{\rm ep}=\min\left(1,d_1+
\sum_{j=1}^{J-1}\min\left(1,2p_B+b_{\rm slip}
+\tfrac12\sqrt{2W^j}\,D_n(g_n;B)\right)\right)
$$

on the joint phase-tagged transcript TV. The estimate holds conditional on each seed with uniform constants, then after averaging. A terminal actual-history mean conditional TV is at most min(1,2D_ep) by WP50. This includes chosen target identity and arbitrary reference conditionals at reference-null histories. For fewer episodes one can use the same bound with unused padded episode costs zero, or apply the bound to the stopped transcript.

For fixed J,q,a,A,T choose B large to make p_B arbitrarily small. At fixed B, D_n tends to zero for every g_n tending to infinity, and b_slip tends to zero for polynomial U_n. The first-episode error tends to zero by WP51. Finally let B grow. We conclude convergence to the independent-episode-given-phase reference, uniformly over the permitted finite adaptive policies. There is no factor for the size of a potential menu, but there IS an explicit realized-word prefix factor sqrt(2W^j); fixed depth is essential. We do not claim a bound for growing episode number or shrinking macroscopic gaps with bounded microscopic separation.

In the especially simple case of one site reading per episode, the reference law conditional on S has positive-label probability t(1/2+S m_star/6) for an upper-layer read and t(1/2-S m_star/6) for a lower-layer read, negative complement and erasure 1-t. Thus even spatially identified single reads at distinct positive diffusive-time gaps have a phase-only limiting predictor. This does not contradict WP51's strictly positive short-lag obstruction. The appropriate retained information depends on temporal scale.

## 6. A smaller compositional state and its precise boundary

For an episode word w, denote its reference probabilities under phase +/- by L_+(w), L_-(w), including the chosen within-episode policy. If the entering phase probability is p, the outgoing belief is

$$
p'=\frac{p L_+(w)}{p L_+(w)+(1-p)L_-(w)}.
$$

Inside an episode use the WP51 phase-indexed local physical configuration posterior and conservative dynamics; the likelihood is a whole-episode probability, not a product of unconditional single-site probabilities. Between episodes the posterior of this local configuration is discarded, because Section 5 proves the replacement of the next local law by a fresh pure-phase episode conditional on the retained phase. A finite buffered reference can approximate each infinite episode uniformly by WP51, and its per-episode approximation cost composes additively for fixed J. This is a genuine reduction at the interfaces between well-separated local observation experiments, rather than carrying an entire expanding microscopic posterior throughout a diffusive wait.

For finite N the result has an explicit correlation-dependent budget, not a calibrated nontrivial numerical guarantee. For dense observations throughout a diffusive horizon, for spatial targets growing with n, or for fluctuating conserved density at diffusive spatial scales, local centered relaxation does not justify resetting those macroscopic modes. It may be essential to retain a transported density field in addition to phase, and the present proof gives no quantitative rate for it. Neither does it give a uniform posterior approximation on all rare histories, phase transition dynamics on exponential horizons or controlled feedback.

## 7. Verification scope and scientific next step

The executable reference implements finite-energy constants, phase-centering, exact reversible L2 norm evaluation for small discrete stochastic fixtures, episode error composition and Bayesian belief updates. The fixture has two phases and a within-phase bit: the bit is resampled on each step, while the phase flips with a small prescribed probability. It is a deliberate algebraic regression surrogate, NOT a simulation of the bilayer or evidence for its relaxation rate. A lazy version has exactly decaying centered norm; the phase mode relaxes much more slowly. The adaptive fixture selects different gap lengths from the first observed label and enumerates joint phase/word laws exactly to check the composition inequality. Seven scoped test groups check these identities, normalization, finite-energy bounds, invalid contracts and the explicit prefix cost. The physical theorem is the analytical argument above, not the discrete fixture. No measured bilayer mixing, numerical spectral gap or nontrivial finite diffusive prediction number is claimed.

Next: address the genuinely conserved macroscopic density field, rather than further optimize the elementary phase belief. The proved episode interface separates short local memory from long local relaxation. It cannot discard the density field at diffusive spatial wavelengths. Seek a phase-resolved fluctuation transport theorem for that field, or a sharp lower bound identifying which density modes must survive between episodes; compare its posterior-dependent closure with the WP37–49 ring machinery. The core ingredients in WP52 are classical finite-energy exchange invariance, DLR tail triviality, reversible spectral relaxation, graphical locality and conditional-law composition. The scoped pure-phase ergodicity proof and canonical-to-diffusive episode reduction require source-semantic and non-author specialist review; no priority claim.
