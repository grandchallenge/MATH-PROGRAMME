# CSM-G2-WP30 — typical-history predictive sufficiency and local inverse-energy bounds

Internal candidate; originality UNADJUDICATED, no MATHCERT. Continues WP29 protected merge b6b24320421839702b6fb1bf5e571b13e706ce00, protected base 06efadfe32c7a37085fb71542c7006d274067742. Static upper-layer Ising observations and one-dimensional interacting transport remain distinct models.

## 1. A typical-history certificate for the original weak channel

Use WP28's actual upper-layer limit, the symmetric mixture of zero-field square-lattice Ising pure phases mu_s, s=+ or -. Fix beta above critical in the WP24 regime and erasure probability r in (0,1). At target T finite, no observation is made before predicting. Let V contain T, and let y be naturally generated exterior observations under the known starting phase s. Write P_s(y) for the actual posterior target hidden-spin law given the entire observed exterior, and Q_{V,s}(y) for the finite-volume posterior with observed fields on V minus T and fixed hidden boundary s. Fresh target observations follow by applying the independent channel to these laws.

For s=+, Q_{V,+} stochastically dominates P_+(y) almost surely. Indeed the finite-volume hidden conditional given all exterior hidden spins and all exterior observations has the usual observed-field Gibbs kernel inside V; this follows from the finite-range DLR identity and independent channel likelihoods (first check finite observation sets, then conditional martingale convergence). Averaging over exterior hidden spins and using monotonicity proves the comparison. For s=- reverse order. There is also a simultaneous monotone coupling for every finite target via the finite-volume monotone heat bath, then mixing over hidden boundaries. Thus TV is at most the sum of the one-site probability differences in the indicated order.

Let m_V(i) denote the zero-field finite-volume plus-boundary spin mean and m_star the infinite plus spin mean. Under mu_+, the distribution of the observed window is stochastically dominated by observations from the finite-volume zero-field plus state: couple hidden spins monotonically, use common independent erasure flags and common uniform nonerasure noise, ordered output minus < erased < plus. For each i in T, Q_{V,+}(sigma_i=+|y) increases in y by field monotonicity. Its expectation under the latter finite reference observation law is exactly the reference prior probability, by Bayes and total expectation. The actual full posterior has mean equal to the infinite prior probability. Consequently

$$
\mathbb E_{\nu_s}\,\mathrm{TV}(P_s(Y),Q_{V,s}(Y))
\le \frac12\sum_{i\in T}(m_V(i)-m_\star).
$$

The minus result follows by spin/output reversal. The same bound holds after fresh independent target observations by TV contraction. For the one-site fresh positive probability g_s and the corresponding finite prediction q_{V,s}, the error has a known sign (positive boundary overpredicts, negative underpredicts), and

$$
\mathbb E_{\nu_s}|q_{V,s}(Y)-g_s(Y)|
\le \frac{1-r}{6}(m_V(0)-m_\star).
$$

For any epsilon>0 the probability that the absolute error exceeds epsilon is at most the right side divided by epsilon (cap at one). This is a computable finite-size bound: zero-field m_V is given by WP29 transfer, and the exact square-lattice spontaneous magnetization is the classical Yang formula, m_star=(1-sinh(2 beta)^(-4))^(1/8) in the ordered regime. Source: C. N. Yang, The Spontaneous Magnetization of a Two-Dimensional Ising Model, Phys. Rev. 85 (1952), 808–816, https://doi.org/10.1103/PhysRev.85.808 ; formula cross-check https://integrable.org/statistical-mechanics/onsagers-solution-of-the-square-lattice-ising-model/. For rational aligned-bond factor A=exp(2 beta), the eighth power is 1-(2/(A-1/A))^4, so rational lower enclosures of m_star use integer bisection. No numerical assumption about an exponential correlation length is needed.

Since m_V(i) decreases to m_star for each fixed i, the certificate vanishes. Along nested boxes the plus predictor decreases and the minus increases for every history (finite-volume monotonicity); the above mean gap then proves almost-sure equality of the actual target prediction with the phase-appropriate infinite extremal Gibbs prediction. In particular the true posterior under known plus phase selects the maximal observed-field target law almost surely, and under known minus selects the minimal one (simultaneously for all finite targets by countability). This is NOT uniqueness of the induced Gibbs specification: the opposing extremum may remain different. The WP29 worst-case gap is not bounded by the displayed typical error, and no probability bound for that two-sided gap is claimed.

## 2. Estimating the original phase with finite observations

No oracle phase label is required. Select n distinct centers z_i outside the unobserved target, with pairwise disjoint translated boxes V_i and no interbox nearest-neighbor bonds. Let m_B be the plus-boundary center mean of the common box. Given the outside hidden spins, the hidden laws inside these boxes factor by DLR. Couple them with independent plus-boundary box samples using monotone couplings separately in each box; the reference law remains the independent product for every exterior. The probability of at least one center mismatch is bounded by n(m_B-m_star)/2, by the union bound and exact one-site differences. Use the same channel noise for both sets of centers. Under the minus phase use independent minus references instead.

Score observations plus as 1, erased as 0, minus as -1. Under the independent plus reference the score mean is (1-r)m_B/3, bounded below by (1-r)m_star/3; minus has the opposite mean. Classify by the sign of the sum with arbitrary tie breaking. The elementary Hoeffding bound for n independent variables in [-1,1] gives uniformly for either starting phase

$$
\Pr(\widehat s\ne s)\le
\min\left(1,\frac{n}{2}(m_B-m_\star)
+\exp[-n(1-r)^2m_\star^2/18]\right).
$$

This is an explicit existence and finite-size error budget, not a claim about optimal spacing or natural contiguous-window rates. The bound can be made arbitrarily small: first choose n large, then choose B sufficiently large and space the centers. The actual mixture phase is measurable from the full observed exterior by the spatial ergodic average of WP28, so the mixture full conditional equals the corresponding phase conditional almost surely. Using q_{V,hat s} as predictor (with phase centers distinct from target, possibly outside V) gives expected one-site error at most

$$
\frac{1-r}{6}(m_V(0)-m_\star)
+\frac{1-r}{3}\Pr(\widehat s\ne s).
$$

No independence of the phase classifier and local window predictor is required. This proves typical finite-observation sufficiency under the original single-read channel even with unknown starting phase. It does not identify the posterior phase uniquely for every compatible history. Classical ingredients: DLR, monotone finite-volume comparisons and Hoeffding; the phase-conditioned risk bound follows from prior domination plus Bayes total expectation.


## 3. A computable inverse-energy upper bound without the sector matrix

For the homogeneous nearest-neighbor ring with N>=5, count K and factor lambda>0, put R=max(lambda,1/lambda), M=N(N-1)/2. We obtain a fully explicit, conservative spectral lower bound for the rate-one physical bond heat bath. WP18's auxiliary complete-graph heat bath path coupling applies with L=(R-1)/2, B=R^2, eta=1/(1+R^4), and A_*=1+(N-2)eta-(N-3)(R-1). If A_*>0, its discrete uniform-pair kernel contracts swap distance by 1-A_*/M. Applying this to a nonconstant eigenfunction's Lipschitz norm bounds every nonconstant eigenvalue above by 1-A_*/M (the kernel is reversible); hence the continuous generator with each complete pair at rate one has gap at least A_*.

Compare its Dirichlet form to physical nearest-neighbor swaps. For i<j in the line order, realize their transposition by adjacent swaps forward from i to j, then backward from j-2 to i. Length is at most 2N. Each edge occurs at most twice per pair. At every prefix, the original ordered labels form at most six contiguous increasing segments: during the forward stage one moves the original i label to the right; during the backward stage the original j label moves left while i is at j. Thus at most six original ring adjacencies are lost, and equally many new ones gained. The occupied-pair energy count changes by at most six, and each prefix permutation is a bijection of the sector with density ratio bounded by R^6. The Cauchy-Schwarz path inequality, summing over all pairs and changing variables at each prefix, gives

$$
\mathcal E_{\rm all}(f,f)\le 4 N M R^6(1+R^2)\mathcal E_{\rm ring}(f,f).
$$

Here the factor 1+R^2 is an upper reciprocal for active physical swap rates (in fact 1+R suffices in the homogeneous model); the auxiliary rates are <=1. Explicitly, path length contributes 2N, at most 2M occurrences per physical edge, and conversion of the unweighted squared swap differences to the physical Dirichlet form gives the stated bound with the same 1/2 on both forms. Thus a valid physical gap lower bound is A_* /[4 N M R^6(1+R^2)] whenever A_*>0. At fixed sufficiently weak nonzero interaction this is of order N^(-2), with explicit constant. For arbitrary lambda, comparison to the uniform sector gives the always-positive fallback

$$
g_0=\frac{2}{(1+R^2)R^K}\frac1{8N(N-1)} .
$$

Indeed the uniform case of the preceding comparison gives gap at least 1/[8N(N-1)], the ratio of largest to smallest canonical density relative to uniform is at most R^K, and active rates are at least 1/(1+R^2) versus uniform 1/2. Use the maximum of the applicable two lower bounds. The fallback may be exponentially weak, not a claimed diffusive gap for all interactions.

For mean-zero source W and any trial v, the exact residual identity on the mean-zero subspace gives

$$
\|W\|_{-1}^2
=2\langle W,v\rangle-\mathcal E(v,v)+\|W+Gv\|_{-1}^2
\le 2\langle W,v\rangle-\mathcal E(v,v)+g^{-1}\|W+Gv\|_2^2 .
$$

A trial may be shifted by a constant without changing this identity. This is the upper, not merely the lower, variational certificate; the gap is essential. For WP25's Fourier mode F and source W, GF=-p F-q W with p=2 omega D and q=2 omega c. Let FF,FW,WW be the three equilibrium inner products of F,W, and set e=p FF+q FW, z=p FW+q WW, b=p^2 FF+2pq FW+q^2 WW. The trial v=tF yields

$$
U(t)= WW/g+2t(FW-z/g)+t^2(b/g-e).
$$

The quadratic coefficient is nonnegative by the spectral lower bound. Minimize the quadratic exactly when positive; when zero the linear coefficient must vanish by nonnegativity for all t, and t=0 suffices. The certificate is min U(t), and is no worse than WW/g. This supplies E_j in WP29 without solving a global sector Poisson equation. It does not guarantee useful numerical bounds for arbitrary N or interactions.

All three inner products can be computed without enumerating the sector. Write F=sum_i a_i f_i, W=sum_i a_i w_i, with f_i=x_i-1/2 and w_i the centered local triple function in WP26. Translation invariance reduces each inner product to a sum over displacements d, with coefficient sum_i a_i a_{i+d} times the local two-cylinder expectation. Each union has at most six sites. For rational lambda=p_lambda/q_lambda, exact fixed-count probabilities are obtained by the WP24 transfer recurrence using integer bond weights p_lambda for 11 and q_lambda otherwise (constant normalization cancels). This takes O(N K) arithmetic operations per prescribed-bit marginal, at most 64 patterns per displacement, hence O(N^2 K) operations for the three moments with naive coefficient autocorrelation. This excludes integer bit complexity; no exponential enumeration in N is required. For the bracket second moments in WP29 the same translation method uses up to eight local bits per pair and can likewise compute exact moments for rational coefficients. The reference implementation below calibrates inverse energies, not a complete large-system posterior error budget. Exact rational Fourier examples use the period-six cosine, valid for multiples of six, with index N/6, not a fixed low-frequency scaling experiment.

## 4. Scope

The typical-history theorem gives phase-conditioned L1 and probability-of-error control for the original weak observation channel and a finite phase-inference construction. It does not settle almost-sure two-sided extremal uniqueness for the random induced field, contiguous-window phase classification rates or optimal sample complexity. The transport gap comparison is deliberately conservative; the residual route is scalable in arithmetic count for fixed local support but numerical sharpness is not guaranteed. Next: quantify the actual distribution of two-sided posterior gaps, improve inverse-energy certificates by block/local trial enrichment, and determine joint dynamic observation closure. No G3 promotion or MATHCERT.


## 5. Reference evidence and calibrated examples

At beta=log 4, aligned factor 16 and r=1/2, the rational bisection lower enclosure of Yang magnetization is approximately 0.9999689975276459 (display rounded). Exact zero-field plus-boundary transfer at widths 1,3,5,7 gives upper bounds on one-site expected error respectively 4.045e-8, 1.665e-10, 6.836e-13, 2.846e-15, rounded upward. For n=1000 phase-classification centers with mutually separated width-five boxes, the risk bound is <=1.883e-6, using the rational upper bound (1+x/128)^(-128) for exp(-x). The combined expected error for a width-five target window and this classifier is <=3.139e-7 (rounded upward). These are finite certified bounds for observations from the specified equilibrium law, not estimates of worst-case cylinder ambiguity. The small errors reflect the very strong equilibrium ordering at this illustrative temperature; no comparable magnitude is claimed near criticality. The sample construction requires 1000 distinct, separated center observations, not 1000 independent actual spins.

The inverse-energy reference uses the exact period-six cosine at N=6,24,48, lambda=(17/16)^2. At N=48 the sector has 32,247,603,683,100 states, and the integer transfer computation never constructs the sector or its generator. The explicit gap lower bound is about 1.248388e-5, the zero-trial bound WW/g about 226258.9251, and the optimized one-dimensional trial upper bound about 110275.0973 (rounded up for upper values). This is a real improvement over the zero trial but far too loose to infer small macroscopic prediction error. At N=6 and 24, respective optimized bounds are about 77.76202 and 12498.89704. The growing mode index and crude gap must be kept distinct from low-frequency hydrodynamic asymptotics. Tests check rational transfer moments against full microscopic generators on six-site sectors for four factors, verify inverse upper bounds against exact Poisson solves, check the permutation energy barrier through N=24, exercise an independently enumerated weak-channel Bayes control, verify magnetization enclosures and phase risk, and exercise N=24 without sector enumeration. N=48 is an additional exact diagnostic. The finite Bayes control checks the domination arithmetic, not the infinite-volume theorem. No source priority or independent mathematical certification claimed.
