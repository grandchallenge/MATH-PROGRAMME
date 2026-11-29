# CSM-G2-WP31 — typical posterior uniqueness by boundary entropy

Internal candidate; originality UNADJUDICATED, no MATHCERT. Continues WP30 merge 312df8d6b72022a345ce32ef8ac5e9bd95ec84a7. The three dependency files are byte-identical on protected base fd4d904b46e8f51e885147214a4bad288da4b221. Static observed Ising and conservative ring transport remain separate.

## 1. Matched observation experiment and surface entropy

Let mu_+ be the actual infinite zero-field plus Ising state in WP28, restricted to an L-by-L square V, and let q_- be the finite zero-field minus-boundary Gibbs law on V. Write P,Q for these priors. More generally the following works on finite regions of any bounded-degree ferromagnetic Ising graph with an infinite Gibbs prior, provided the surface-to-volume ratio vanishes. All fields use dimensionless coupling beta. For any fixed exterior spin configuration, the finite-volume kernel density relative to q_- is at most exp(4 beta b), where b is the number of bonds crossing the boundary: the exponent difference per bond is at most 2 beta in magnitude and the normalization ratio obeys the same bound. Mixture over the true exterior preserves the bound. Thus relative entropy H(P|Q)<=4 beta b.

At each site independently mark it revealed with probability t in [0,1]. If revealed, generate a binary reading Z_i, positive with probability 1/3+1_{sigma_i=+}/3; otherwise erase. This is exactly the original WP25 channel with t=1-r. For a deterministic revealed set S write P_S,Q_S for the binary reading marginal laws. Define D(t)=E_{S~Bernoulli(t)} H(P_S|Q_S). Independent masking is identical in both experiments; data processing implies D(1)<=4 beta b. D(0)=0. All finite conditional probabilities are strictly positive.

Differentiating the finite multilinear polynomial in t and using the entropy chain rule gives

$$
D'(t)=\sum_{i\in V}\mathbb E_{S\subset V\setminus i}
\mathbb E_{P_S}H(P(Z_i|Z_S)|Q(Z_i|Z_S)).
$$

The subsets in each term use independent Bernoulli(t) masks on the remaining sites. This is a finite identity, not an exchange of thermodynamic limits.

## 2. Monotonicity makes the entropy derivative useful at every fixed t

For i not in S and reading z_S, put p_i=P(sigma_i=+|z_S) and q_i=Q(sigma_i=+|z_S). Conditional P is a mixture of finite-volume observed-field Ising kernels with hidden exterior boundary; conditional Q is the same observed-field kernel with minus boundary. Hence p_i>=q_i for every S,z_S. This ordering also applies to the conditional law of a new reading Z_j, j not in S. Write delta_i(S)=E_{P_S}(p_i-q_i)>=0.

For j outside S union {i}, the reference posterior q_i(z_S,Z_j) is increasing in Z_j by ferromagnetic field monotonicity. Its expectation under the actual conditional distribution of Z_j is at least its expectation under the reference conditional distribution, which is q_i(z_S) by the tower property. Meanwhile the actual p_i averages exactly to its previous value. Integrating gives delta_i(S union {j})<=delta_i(S). Consequently delta_i(t)=E_S delta_i(S) is decreasing in t by nested-mask coupling. The use of the true distribution of the new reading is essential.

The binary reading probabilities differ by (p_i-q_i)/3. Pinsker's inequality with natural logarithms and Jensen give D'(t)>=(2/9) sum_i delta_i(t)^2. Integrating from zero to t and using monotonicity gives the all-t bound

$$
\sum_{i\in V}\delta_i(t)^2\le \frac{9D(t)}{2t}\le\frac{18\beta b}{t},\qquad t>0.
$$

This argument is specific to matched observations of an ordered hidden field with the stated monotone channel. It does not assume independent induced random fields. Classical Aizenman-Wehr RFIM results for independent disorder (Aizenman and Wehr, Commun. Math. Phys. 130 (1990), 489–528; https://doi.org/10.1007/BF02096987) are context, not an imported uniqueness theorem for the correlated field here. Only elementary relative entropy chain rule, Pinsker, data processing, Bayes, and WP28-30 Gibbs monotonicity are used.

## 3. Centered-window bound and almost-sure posterior uniqueness

Under the actual plus phase, fix origin unobserved and generate the exterior at reveal density t. Denote the full hidden posterior probability of positive spin by p_infty. In a centered square B_R of radius R, let q_R^- and q_R^+ be the finite-volume minus/plus boundary probabilities given the inside observed pattern. They bracket p_infty by WP30; q_R^- increases and q_R^+ decreases along nested squares. For any i in an L-by-L square V, the centered box of radius L-1 around i contains V. For the same observation realization (with i unobserved), its minus prediction dominates the minus prediction in V by finite-volume monotonicity, even with extra observations of either sign in the enlarged region: condition on the hidden exterior of V. Taking expectations, translation invariance, and the tower property E p_infty=E p_i(S)=mu_+(sigma_i=+) show

$$
\Delta_R:=\mathbb E_{\nu_+}(p_\infty-q_R^-)\le\delta_i(t),\qquad R=L-1 .
$$

As b=4L, Section 2 gives Delta_R<=sqrt(72 beta/[t(R+1)]). Combine with WP30's correct-phase one-sided risk for hidden spin probabilities to obtain

$$
\mathbb E_{\nu_+}(q_R^+-q_R^-)
\le \min\{1,\sqrt{72\beta/[t(R+1)]}+(m_{B_R}(0)-m_\star)/2\}.
$$

Spin reversal gives the same result under the minus phase and the mixture. The fresh positive-output interval width is t/3 times this hidden probability gap. Markov bounds the probability that the interval width exceeds any positive tolerance. Constants are conservative; this is a distribution-tail bound rather than a sharp typical radius estimate.

The decreasing nonnegative window gap tends almost surely to the maximal/minimal posterior spin gap by WP29. Its mean tends to zero by this estimate, so the limiting gap vanishes almost surely for the original weak channel at every fixed t>0. For a fixed induced field, if the extremal Gibbs spin probabilities agree at the origin, they agree at every neighboring site: couple the two extremal states monotonically; the conditional probability of positive spin at the origin is a strictly increasing function of each of the four neighbors for finite positive beta. Zero difference of its two expectations forces zero neighbor disagreement almost surely. Iterate along connected edges. Countability and monotone coupling give equality of the extremal Gibbs laws. Hence the posterior specification with the unobserved origin is almost surely unique. Adding a field at the origin is a finite positive tilt, which preserves uniqueness by WP28's bijection; removing fields on any finite target set likewise preserves it. Thus the actual random induced field has a unique Gibbs state almost surely, and the observed law has a version continuous at almost every exterior history by WP29's criterion (almost Gibbs for finite target specifications). Exceptional histories remain: all erasure has the nonzero gap of WP28 at low temperature, so uniform quasilocality is still false. No statement about a dynamic random field or arbitrary nonmonotone observations follows.

The entropy budget also explains why vanishing reveal density is delicate: the bound is useful if t L tends to infinity; no positive limiting contraction is claimed from it at t=0. For beta=0 the model is independent and uniqueness is immediate.

For completeness the observed specification itself can be defined on all exterior configurations by taking the maximal hidden Gibbs law with observation fields outside each finite target and zero fields on the target, then applying the observation channel on the target. Finite positive observation tilts commute with the plus-boundary infinite-volume limit (both numerator and denominator are bounded local expectations, denominator strictly positive). In finite volume the observation kernels with different finite target sets are consistent by Bayes; taking limits preserves the finite sums expressing consistency. Thus the maximal-branch prescription is a proper specification. At almost every history the posterior is unique, so these kernels agree with the true conditional laws and are continuous there by finite-volume extremal envelopes and the target-set monotone-coupling bound of WP29. For 0<t<1 the all-erasure exterior remains a discontinuity. This establishes almost-Gibbsianness, not Gibbsianness, for the original observed law and either observed pure component.

## 4. Enriched local transport certificate

Independently of the phase theorem, refine WP30's inverse-energy bound on the half-filled interacting ring. Write W=Z-dF, d=Psi'(1/2), and GF=-pF-qW, p=2 omega D, q=2 omega c. Use the two-dimensional trial v=aF+bW rather than v=aF. For any trial basis v_j, let C_ij=<Gv_i,Gv_j>/g+<v_i,Gv_j> and l_i=<W,v_i>+<W,Gv_i>/g for a certified positive gap g. The upper bound of WP30 is the quadratic

$$
U(c)=\langle W,W\rangle/g+2l^Tc+c^TCc.
$$

Spectral calculus implies C is positive semidefinite, and l annihilates its kernel because this quadratic is bounded below by the true inverse energy for all c. Solve Cc=-l on its range; this minimizes the upper bound and cannot worsen any nested trial bound. For two directions the exact rational solver handles singularity by a nonzero diagonal pivot and checks the full equation. No inverse generator is constructed.

For Z=sum_i a_i psi_i, its generator is the sum of two local cylinder families: the only exchanges changing psi_i cross the outer edges (i-2,i-1) and (i+1,i+2). Internal exchanges preserve the count of its triple. Each of the two outer-bond changes times its heat-bath rate depends on at most five consecutive sites. Thus GW=GZ-d GF, and all Gram/stiffness/residual moments for the span F,W can be evaluated with translation-reduced cylinder pairs using at most ten bits per prescribed marginal. For fixed support and a fixed number of trial shapes the arithmetic count remains O(N^2 K) using WP30 integer transfer; integer bit complexity and growth with trial support are not suppressed. The implementation uses exact rational arithmetic throughout the moments and bound. More generally nested local bases give monotone upper bounds, not guaranteed small residuals. At fixed finite N a full mean-zero basis attains the exact inverse energy; no efficient saturation claim is made.

For the period-six cosine and lambda=(17/16)^2, exact results (display rounded; upper bounds rounded upward) are:

| N | sector size | WP30 one-trial upper | WP31 two-trial upper |
|---:|---:|---:|---:|
| 6 | 20 | 77.762018 | 0.155147 |
| 24 | 2704156 | 12498.897039 | 3749.976021 |
| 48 | 32247603683100 | 110275.097206 | 35923.801950 |

At N=6, the exact inverse-energy benchmark is 5474258900480/35284363639833; the enriched bound equals it exactly. Equality also holds in the six-site reference at lambda=1/4,1,4 (exact energies 40/559, 3/20, 760/4599 respectively). The 48-site bound is about 67.4% lower than WP30's one-trial bound but still too large to certify small transport prediction error. The frequency here is N/6, not a fixed low-frequency hydrodynamic limit. No global sector enumeration at N=24 or 48.

## 5. Reference checks and boundary

Five regression groups check the entropy-reveal identity numerically against a finite-difference derivative (logarithms evaluated in floating point), the exact rational monotonicity of conditional gaps for every revealed subset in a three-site finite mixture versus a minus-boundary reference, Pinsker and integrated inequality in that finite model, local Gram and generator identities against full six-site sector enumeration, exact inverse benchmark equality at four interaction factors, N=24 local enrichment and the singular-form control. The N=48 computation is a separate exact diagnostic. Finite controls do not independently prove the thermodynamic theorem. The analytical proof uses elementary entropy inequalities and the previously admitted equilibrium/monotonicity inputs; originality unadjudicated.

The original static phase problem is now resolved in the stated regime: worst-case discontinuity coexists with almost-sure posterior uniqueness. Quantitative rates are conservative and do not describe the full gap distribution or near-critical scaling. The transport problem still requires sharper scale-sensitive gap/residual estimates. No joint dynamic phase/transport theorem, G3 promotion or MATHCERT. Next: finite space-time observation closure for an actual interacting conservative system, and block-local inverse-energy certificates that do not amplify every residual by the global slowest spectral mode.
