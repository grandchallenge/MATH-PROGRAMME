# CSM-G2-WP43C: controlled physical evolution through feedback likelihood transport

Internal analytical candidate conditional on the protected WP26–35 canonical inputs and WP43 autonomous grid comparison. WP43 #4039 merged 2afebf4e89671aea5a90c4522c501c61e6614ded; public #4058 merged 512476a319b14819c45cae4e7156983135af692a and its heading verified live. WP43B's local likelihood-tensor supplement is not an admitted dependency. Base 962dabdabaea5f043033773cec33ec5c481a24bd. This is the separate controlled-evolution lane, not the concurrent sensor-geometry WP47. No independent certification, originality or G3 promotion.

## 1. A physical intervention, not just selection of measurements

Use the even half-filled canonical nearest-neighbor ring, fixed interaction lambda>0, fixed positive reveal probability t, fixed integer K>=1, fixed diffusive horizon T>0. Initial law is the unperturbed equilibrium. The retained vector Y comprises both real normalized quadratures of frequencies 1 through K (N>4K). Write A_N for its diagonal finite relaxation rates, A for the continuum rates, and Sigma=2 chi A for the continuum covariance rate of WP28. The stationary reference OU is dX=-AX dt+sqrt(Sigma)dB. The microscopic reference transition rate on diffusive time is c_N(x,x')=N^2 b_i(x) for a permitted adjacent exchange (sum rates for identical transitions if necessary); its mode jump is z=Y(x')-Y(x). All exchanges preserve the particle count.

A common causal controller uses a finite predeclared menu of deterministic times in [0,T], fresh scalar or bounded-dimensional shared-mode quantized sensor occasions, and an independent finite-valued seed. At each encountered time it sees only previously available labels and any current label revealed before the decision. It may stop observing, select a future unused target label and choose a field u in R^(2K) for the following time interval. The total number of scalar readings (including selected future target) is at most S; the number of field changes is at most J; Euclidean field norm <=U. Here K,T,S,J,U are fixed independently of N. Mode lists within a shared occasion are distinct; per-occasion mode count and per-coordinate quantizer cuts have fixed caps. The menu size, its spacings, action values and the number of possible histories need not be fixed or bounded independently of N. The actual controller may depend on N but is the same in both experiments. Controls are held piecewise constant, taken predictable (value before any coincident jump); deterministic observation times almost surely have no physical jump. At one time use a fixed internal order of revelations and decisions. Any field remaining after the last observation is held until T, or the controller sets it to zero. No observation affects the initial state retrospectively.

Define the controlled microscopic rates by

$$
c_N^u(x,x')=c_N(x,x')\exp(\langle u,z\rangle).
$$

This tilts existing physical exchanges in favor of the direction of the field, without adding transitions or changing particle number. Since z=O_{K}(N^{-3/2}), it is a weak microscopic perturbation, not an order-one arbitrary modification of local rates. It is the exponential tilt by the change of the potential u dot Y; for a constant field the reversible equilibrium has density proportional to exp(2 u dot Y) relative to the original canonical law, by detailed balance. The predicted controlled macroscopic equation is

$$
dX=(-AX+\Sigma u)\,ds+\sqrt\Sigma\,dB.
$$

Both models start in the original equilibrium, not in the instantaneous tilted equilibrium. The controller applies its actions using its own actual observations in each model. Gaussian readout covariance is v I with a=2t/3, v=t-t^2/9, r=a/sqrt(v). We compare full histories, selected actions, selected future quantized labels and any bounded test thereof. The target identity is part of the history. If there is no target use a common dummy. No history probability floor.

## 2. Represent the feedback experiment by a path likelihood

Generate an autonomous microscopic reference path, its actual fresh sensors, and the policy's seed and decisions, but do not use the field to change that reference path. Denote this augmented reference law by P0. The autonomous OU reference Q0 uses Gaussian sensors and the same policy rule. The fields thus computed are predictable in their respective augmented filtrations. They may be correlated with all previously seen physical fluctuations. The finite-rate counting-process likelihood for the controlled microscopic experiment relative to P0 is

$$
L_N=\exp\left(
\sum_{s\le T}\langle u(s),\Delta Y(s)\rangle
-\int_0^T\sum_{x'}c_N(x,x')
[\exp(\langle u,z\rangle)-1],ds
\right).
$$

Only actual physical jump times occur in the sum. On the OU reference the Brownian exponential likelihood is

$$
L=\exp\left(
\int_0^T\langle u,dX+AX,ds\rangle
-\frac12\int_0^T u^T\Sigma u\,ds
\right).
$$

These expressions are valid even though u depends on observations. To see the first, under P0 the stochastic exponential of the compensated jump process with jump multipliers exp(u dot z)-1 has precisely the displayed log. Bounded rates and bounded field at each finite N give a true martingale; the moment estimate below is uniform in N. Multiplying the intensity compensator by its jump multiplier under the new measure gives the tilted rates. The second is the ordinary Brownian exponential change of measure, with integrand sqrt(Sigma) u bounded. It makes B-integral(sqrt(Sigma)u) a Brownian motion under the tilted law and hence gives exactly the displayed controlled OU. These change-of-measure facts follow also by applying the product martingale formula to each reference compensated counting martingale or Brownian coordinate.

At a deterministic sensor time the likelihood process has no jump. Its future conditional expectation is its current value. Thus changing measure leaves the conditional sensor law at that time and the initial/seed law unchanged: conditional expectations of functions of the fresh sensor are multiplied by the same pre-sensor likelihood. The causal action rule remains the same deterministic function of labels and seed. This identifies the tilted augmented laws with the physical closed-loop experiments, including future target queries. In particular it does not condition on the future control schedule and incorrectly treat it as external.

For fixed K there are deterministic bounds sum_{x'} c_N ||z||^2<=C_K and max||z||<=C_K N^(-3/2). Put a_N=exp(u dot z)-1. Then sum c_N a_N^2<=C_(K,U) uniformly in N. The jump formula for the square of the likelihood process gives its drift L_N(s-)^2 sum c_N a_N^2; localization and Gronwall imply

$$
\mathbb E_{P0}L_N^2\le e^{C_{K,U}T}.
$$

The same calculation for the Brownian exponential gives E_{Q0} L^2<=exp(U^2 ||Sigma|| T). The finite-time likelihoods have mean one (the stopped martingales are uniformly integrable by these second-moment bounds). These are bounded-energy comparison costs. They can be large, but are independent of the number of possible policies, histories or menu slots. Arbitrarily long horizons or large fields cannot be passed through this result without paying the moment cost.

## 3. Couple reference paths, independently of the controller

WP43 provides two autonomous estimates, both with constants depending only on the fixed physical parameters. For n uniform time cells of width Delta=T/n<=1, let d=2K(n+1) be the number of retained grid coordinates, including time T. Convolve their microscopic and continuum OU joint laws with independent coordinate Gaussians of variance sigma^2. The signed L1 discrepancy of these smoothed laws, by the bounded-test Gaussian derivative argument of WP43 Sections 4–5, is at most

$$
g=C_\lambda\left[
\frac{K\sqrt d}{\sigma\sqrt N}
+\frac{d}{\sigma^2\sqrt N}
+\frac{K d^{3/2}}{\sigma^3 N^{3/2}}
+\frac{dK^2}{\sigma^2 N^2}
\right].
$$

This statement concerns the grid laws themselves: apply the WP43 Gaussian convolution bounds to an arbitrary bounded measurable test of the grid, rather than to a sensor transcript. No controller-dependent function is used. Maximal coupling of the smoothed grids, followed by sampling the original full reference paths and perturbations from their respective conditional laws, gives a common probability space with correct marginal laws. Such conditional laws exist on the finite-state cadlag and continuous path spaces with their Borel sigma fields. Include the full microscopic configuration path, not merely its retained modes. Write G for equality of the smoothed grids; P(G^c)<=min(1,g/2). The independent Gaussian perturbations have their original marginal laws within each model, not necessarily across models or conditional on G.

On G, the maximum grid-coordinate difference is at most sigma times the sum of the two maxima of the absolute perturbation coordinates (standard normal). Its squared expectation restricted to G is bounded by C sigma^2 log(2d), since the normal tail union bound and integration bound each marginal maximum squared mean. For each path the WP43 finite-generator modulus, including its exponential refinement, bounds the mean squared maximum within-cell difference by C_(lambda,K,T) [Delta(1+log(4Kn))+N^(-3)(1+log(4Kn))^2]; omit the jump term for OU. This uses stationary reference paths, not controlled paths. The grid endpoints include T. Consequently for the full continuous-time retained difference, in Euclidean norm with fixed K,

$$
\mathbb E[1_G\sup_{0\le s\le T}\|Y(s)-X(s)\|^2]
\le \delta^2,
$$

where

$$
\delta^2=C_{\lambda,K,T}\left[
\Delta(1+\log(4Kn))+N^{-3}(1+\log(4Kn))^2
+\sigma^2\log(2d)\right].
$$

The equality event need not have a typical conditional distribution. We used unconditional modulus and Gaussian noise moments with the indicator retained or discarded only for nonnegative quantities. This coupling is a proof device; it does not assert that controlled paths have been coupled with the same autonomous dynamics.

## 4. Couple the causal transcripts under the reference laws

On each common latent path pair (including its full configurations and grid perturbations), use the same independent controller seed. Conditional on these autonomous paths, unused sensors are fresh. The uniform WP36 shared-occasion Lindeberg and threshold certificate is O(N^(-1/8)) for a bounded number of distinct orthogonal modes and cuts; the sharper scalar Berry–Esseen certificate is O(N^(-1/2)). These are conditional-on-path estimates, not the stationary-averaged WP40–47 improvements. First-mismatch coupling at still-matched prefixes gives signed discrepancy at most C S N^(-1/8) between actual microscopic sensors and their Gaussian replacements, including arbitrary adaptive slot selection. No product-cell count or potential-menu size enters for fixed per-occasion caps.

For the Gaussian-replaced microscopic policy versus Gaussian OU policy on the fixed path pair, the KL chain rule of WP43 (using vector raw normal KL with covariance v I within a slot, followed by quantization) gives a signed discrepancy at most r sqrt(S) sup_s ||Y(s)-X(s)||. It includes the action labels because these are functions of the previous transcript and common seed. A maximal coupling of the two conditional reference transcript laws (including their complete selected action schedules) now gives an equality event F. Conditional on the pair of paths, its mismatch probability is at most half the sum of these two signed bounds, capped at one. It is unnecessary to couple the experiments nonanticipatively across the two different models; the marginal experiment in each model is the actual causal reference experiment. Integrating on G yields

$$
\Pr((F\cap G)^c)\le
\min(1,g/2)+C_{t,S}N^{-1/8}
+\frac r2\sqrt S\,\delta .
$$

For scalar-only occasions replace the sensor term by C_(t,S) N^(-1/2). Denote the right side capped at one by p_bad. Crucially the controller need not be Lipschitz in its raw observations. The quantized transcripts agree exactly on F; every action and its time agrees there too.

## 5. Compare the intervention likelihoods on the matched event

Let R=R_N be the microscopic nonlinear drift source in the exact WP27 identity dY=(-A_N Y+R)ds+dM. Expand the microscopic jump likelihood in Section 2:

$$
\log L_N=\int_0^T\langle u,dY+A_NY\,ds-R\,ds\rangle
-\frac12\int_0^T u^T\Gamma_N u\,ds+\varepsilon_N .
$$

The physical bracket Gamma_N=sum c_N z z^T. Taylor's remainder for exp(u dot z) gives |epsilon_N|<=C_(K,U,T) N^(-3/2) deterministically: use the bounded maximum jump and bounded rate-weighted squared jump norm. This bound does not depend on the chosen field schedule. The equilibrium arc estimates of WP27 imply ||Gamma_N-Sigma||_(L2,F)<=C_(lambda,K) N^(-1/2), including finite-to-continuum rate bias O(N^(-2)); integrate the L2 bound over T and multiply by U^2. This is evaluated under P0 and may be multiplied by the indicator of F intersect G without worsening its L2 norm.

The nonlinear drift cannot be discarded pointwise. On the two-sided stationary microscopic reference define D_j(s)=integral_{-infty}^s exp(-A_(N,j)(s-v)) R_j(v)dv. By WP33's inverse-energy and WP35's exponential-kernel estimate, ||D_j(s)||_2<=C_lambda k_j/sqrt(N); by WP27, ||R_j(s)||_2<=C_lambda k_j^2. Then D is absolutely continuous, D'=R-A_N D, with ||D'_j||_2<=C_lambda(k_j^2+k_j^3/sqrt(N)). Applying sup |D_j|^2<=|D_j(0)|^2+2 integral |D_j D'_j| and stationarity gives

$$
\mathbb E_{P0}\sup_{0\le s\le T}\|D(s)\|^2
\le C_{\lambda,K,T}N^{-1/2}.
$$

The remote-past auxiliary path can be included in the microscopic marginal by stationary extension conditional on the path on [0,T]. Since u is piecewise constant with at most J changes and norm<=U, integration by parts, pathwise, gives

$$
\left|\int_0^T u\cdot R\,ds\right|
\le U[2(J+1)+T\|A_N\|]\sup_{[0,T]}\|D\|.
$$

Indeed the integral of u dot D' telescopes on each constant interval and the integral of u dot A_N D is bounded by its sup norm. This retains the dependence between the chosen control and the source. Its L2 norm is O(N^(-1/4)) for fixed bounds; no stationarity of the controlled dynamics is assumed.

On F intersect G the control schedules are identical. The difference of the increment integrals of u against Y and X is bounded pathwise by 2U(J+1) sup ||Y-X||, summing increments on the common constant intervals. Their possible times are deterministic members of the finite menu, so the endpoint convention does not affect the stochastic integral almost surely. The linear drift integrals differ by at most U T ||A_N|| sup ||Y-X|| plus U T ||A_N-A|| sup ||X||. The latter rate difference is O_(K)(N^(-2)) and OU has finite squared supremum on a fixed horizon by its martingale representation. Combine these bounds with the integrated bracket, nonlinear source, and Taylor residual estimates:

$$
\mathbb E[1_{F\cap G}|\log L_N-\log L|^2]
\le C_{\lambda,K,T,S,J,U,t}(\delta^2+N^{-1/2}).
$$

There is no comparison between the controlled generator and a stationary law conditioned on an observation history. The likelihood identity takes the feedback into account and all quantitative physical estimates are under the two autonomous references.

## 6. Closed-loop comparison theorem

On the coupled reference probability space, for any signed transcript test |f|<=1 the controlled expectation difference is

$$
|\mathbb E[L_N f(\mathcal T_N)-L f(\mathcal T)]|.
$$

On F intersect G the transcripts are identical. For positive x,y, |x-y| <= (x+y) min(1,|log x-log y|), by the elementary exponential mean-value inequality. Off that event use L_N+L. Cauchy-Schwarz and Section 2 give

$$
\begin{aligned}
\|P_{\rm ctl}^{\mathcal T}-Q_{\rm ctl}^{\mathcal T}\|_1
&\le C\left(\sqrt{p_{\rm bad}}+\delta+N^{-1/4}\right).
\end{aligned}
$$

The constant includes the likelihood second-moment price exp(C_(K,U) T/2) and other fixed parameter costs. The L1 convention is twice total variation; the bound can always be capped at two. It is uniform over all common controllers meeting the stated caps and over all finite menus, regardless of their cardinality, number of histories, or minimum spacing. It permits arbitrary discontinuous decision rules on the encountered quantized labels.

Take n=ceil(N^(1/5)) (increase to ceil(T) if needed), sigma=N^(-1/10). The grid estimate gives g=O(N^(-1/10)); delta=O(N^(-1/10) sqrt(log N)). The shared-occasion sensor error O(N^(-1/8)) is smaller. Thus

$$
\boxed{
\|P_{\rm ctl}^{\mathcal T}-Q_{\rm ctl}^{\mathcal T}\|_1
=O_{\lambda,K,T,S,J,U,t}(N^{-1/20}(\log N)^{1/4}).
}
$$

This is a sufficient rate, not a sharp one. Applying the joint-to-conditional triangle inequality of WP36 to the controlled history H and selected future label Z gives

$$
\mathbb E_{H\sim P_{\rm ctl}}\mathrm{TV}
(P_{\rm ctl}(Z\mid H),Q_{\rm ctl}(Z\mid H))
\le \min(1,\|P_{\rm ctl}^{\mathcal T}-Q_{\rm ctl}^{\mathcal T}\|_1).
$$

At reference-null histories use any conditional law on the specified alphabet. Any bounded utility of encountered observations and actions inherits the signed-test error. In particular for a common class of admissible controllers and utilities bounded by one, the difference of the suprema of expected utilities is bounded by the same uniform error. If a controller is epsilon-optimal in the OU experiment, its microscopic regret is at most epsilon plus twice this bound. This statement requires the identical controller class and utility of observed transcripts in both models; it does not establish existence of an optimal controller or approximation of arbitrary microscopic state rewards.

## 7. Explicit feedback response

For a single Fourier mode at equilibrium, take the first Gaussian raw measurement O_0=aX_0+xi and reveal its sign H. Choose u=u_0 H on the interval [0,T]. Then, conditioning on H=+1,

$$
\mathbb E[X_T\mid H=+1]
=e^{-AT}\mathbb E[X_0\mid O_0>0]
+2\chi u_0(1-e^{-AT}).
$$

The first term is inference from a noisy initial measurement; the second is a real change of the future state caused by the inferred sign. For uniform half filling, chi=1/4, u_0=1 and AT=1, the additional mean is (1-e^(-1))/2, approximately 0.31606. A future raw readout has its mean changed by a times this amount; its threshold probabilities also change. This is a reference-model formula, not a numerical finite-N error estimate. Constant u also shifts the stationary OU mean by 2 chi u, consistent with the exact microscopic tilt exp(2 u dot Y) and the unperturbed Gaussian equilibrium law.

## 8. Verification and debt

The finite reference implementation checks the six-site half-filled ring's exact reversible field tilt, conditional field choice and a common-clock likelihood identity with an explicit finite transition skeleton, mass normalization and moment accounting, a quantitative counterexample to treating feedback as an external schedule, and the rational exponent balance. These checks validate finite algebra, not the inherited interacting limit or independent mathematical certification. The theorem rests on the protected autonomous comparison, not on the local WP43B supplement.

The intervention is deliberately restricted to weak fields conjugate to retained density modes and a bounded number of piecewise-constant changes, starting in equilibrium with fixed physical scales. It is not arbitrary controlled non-equilibrium hydrodynamics, a general nonlinear filtering theorem, or a result for low-temperature bilayer phase transitions. The next mathematical problem is a grid-free feedback transport comparison with energy or variation budgets replacing the fixed switch/horizon caps. It must control the likelihood moment cost rather than silently treating the controlled process as stationary.

### Finite replay detail

For the six-site uniform canonical ring use integer first-cosine weights (2,1,-1,-2,-1,1), with dimensionless conjugate field equal to plus or minus log 2. This is a finite exact algebra oracle, not the large-N field normalization or a deterministic-time simulation. A common uniformization clock of rate 16 (absorbing the common diffusive scale) produces one transition attempt per stage, including virtual self-transitions. The noisy binary sensor gives the positive label probabilities 3/4, 1/2, 1/4 according as the integer coordinate is positive, zero, negative. Feedback chooses the field sign equal to the observed label. Enumerate the complete half-filled sector of 20 configurations. The product of controlled/reference transition ratios in this discrete skeleton is the exact likelihood of the skeleton, distinct from the continuous physical jump likelihood in Section 2.

| Common-clock stages | Joint history/state atoms | Direct versus reweighted law | Reference second likelihood moment |
| ---: | ---: | --- | --- |
| 1 | 40 | Exact equality | 33254239/27955200 |
| 2 | 80 | Exact equality | 443382138311849/312597282816000 |

The conditional one-step second-moment cap is 671/416. The reweighted total mass is exactly one for both stages. After the same positive first observation the conditional expected integer coordinate is 243/256 with feedback, versus 963/1280 with an independently sampled fair field sign. This demonstrates why an exogenous schedule with the same marginal field probabilities is not an adequate feedback model. The seven regression groups also check exact detailed balance for every permitted exchange, particle conservation, formal drift/mobility Taylor coefficients, the finite skeleton likelihood cap, the rational rate exponents and rejected invalid contracts. The numerical replay and source validation were local, not independently attested.
