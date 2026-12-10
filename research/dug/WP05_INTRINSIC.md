# DUG-WP05 — Intrinsic update contracts, first tranche

Author-derived elementary contracts; not independent certification. Execution #4165, Council #129. WP06 #4166 provides the first executable comparison. On the interior probability simplex let p be an agent's categorical policy or mixture, with positive coordinates summing to one. The square-root embedding x_i=sqrt(p_i) lies on the positive unit sphere; its differential maps dp to dx_i=dp_i/(2 sqrt(p_i)). The Fisher–Rao metric sum dp_i^2/p_i equals four times the induced sphere metric.

For fixed finite score q and learning rate eta>=0, the unique entropy-regularized maximizer of <r,q>-KL(r||p)/eta for eta>0 is

$$
p_i^+=\frac{p_i e^{\eta q_i}}{\sum_j p_j e^{\eta q_j}}.
$$

Lagrange multiplier differentiation gives this expression; strict concavity on the support establishes uniqueness. At eta=0 use the identity update. In square-root coordinates this is exactly

$$
x^+=\frac{x\odot e^{\eta q/2}}{\|x\odot e^{\eta q/2}\|_2}.
$$

Hence a sphere implementation of this map is not a distinct optimizer from exponential mirror ascent. The arena checks equivalence numerically at every mirror update. With fixed q the maps compose by adding step sizes; a state-dependent q generally destroys that property. Differentiation at zero yields replicator flow dp_i/dt=p_i(q_i-<p,q>) and dx_i/dt=x_i(q_i-<p,q>)/2. The latter is tangent to the sphere. Zero support stays zero in the multiplicative map; full support or explicit exploration is needed for recovery of neglected actions. The league samples a mixture of .85 p + .15 uniform but updates p, using an importance-weighted one-episode score; this exploration convention is separate from the intrinsic map.

For a smooth common payoff of independent probability policies, a simultaneous product-manifold retraction is not automatically improving. Apply WP01 finite difference certificates in the probability coordinates of the actual retracted endpoints; intrinsic tangent norms alone do not bound finite cross interactions without an explicit chart/retraction and norm conversion. For smooth vector fields X,Y with local flows, the leading order difference between X-then-Y and Y-then-X is h k (DY X-DX Y), with higher-order terms under local smoothness. Noncommutation measures order dependence, not necessarily objective harm. State-dependent evaluation, asynchronous versions, feasible supports and decision margins remain separate contracts. No identification of normalized nGPT/RUNT latent vectors with probability amplitudes is made. MODULUS can consume the explicit flow composition contract, not an asserted integration.

The first arena comparator holds the policy family, feedback, exploration and learning rate fixed, comparing the above map with Euclidean projected ascent onto the simplex. This is an exploratory episode-level mixture-learning test, not learning a complete Hanabi policy, a Fisher–Rao versus all Euclidean optimizers verdict, or the decision-time update-equivalence replication. Test action-level composition and richer baselines only after the engine is functioning. 
