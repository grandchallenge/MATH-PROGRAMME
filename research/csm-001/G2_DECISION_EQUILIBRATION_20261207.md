# CSM-G2-WP43K: decision-specific equilibration

Candidate extending admitted WP43J-B #4196 merge 64fea3836bb171ab312b4fdca97066d82dbc22a9 and public #4198 merge 6fdff9108856ead0cc44bb74be8774972e24d7fe (live readback). Known finite conservative model; no novelty or independent certification claim.

## 1. Contrast equilibration instead of global equilibration

Let P be an autonomous stochastic kernel, mu invariant, and f_p the bounded reward column for each member p of a finite common feasible policy class. Each policy starts after the same wait and has the same deployment horizon and reward contract. For any row belief b, its value after w waiting attempts is b P^w f_p. Define the centered contrast g_(q,p)=f_q-f_p-mu(f_q-f_p)1. Put

$$
\Gamma_w=\max_{p,q}\|P^w g_{q,p}\|_\infty,\qquad
\gamma_w(q,p)=\max_x(P^w g_{q,p})(x).
$$

The first is a uniform pairwise contrast drift; the second is a one-sided competitor-specific drift. The stationary law has mean zero against each drift, so gamma is nonnegative. Stochastic averaging proves both are nonincreasing in w. Global TV beta_w=max_x TV(P^w(x,.),mu) bounds Gamma_w by 2 beta_w when all rewards lie in [0,1]. More precisely the bound for a given contrast is its oscillation times beta_w.

Suppose simultaneously U_(q,p) upper bounds stationary V(q)-V(p) for every competitor, including U_(p,p)=0. Then uniformly over all preceding histories, without knowing the initial configuration,

$$
\mathrm{Regret}_w(p)\le
\max_q[U_{q,p}+\gamma_w(q,p)].
$$

This follows by inserting the stationary contrast and taking its worst drift over probability beliefs. The maximum is nonnegative because it includes p. The certificate composes prior statistical evidence with deterministic physical bounds; no new confidence charge or calibration trial is needed for reuse. The proof assumes the same policy class, starting time relative to deployment, reward, and legal autonomous wait. It is not a guarantee for an objective with a fixed absolute deadline that forbids the wait. Replacing U by its maximum e gives the anchored bound e+max_q gamma; replacing the anchor by all policy pairs gives e+Gamma. Both can lose slack that the separate competitor bounds preserve. The full-TV route gives e+2 beta. These bounds are all nonincreasing in w, so a first crossing remains valid for subsequent waits. The exact worst-case regret with known stationary contrasts is the same formula with U replaced by those contrasts; this equality is an oracle diagnostic, not a learner guarantee.

For reversible P on a finite state space with positive invariant weights, write the centered contrast in orthogonal eigenspaces in L2(mu). Let rho_dec be the maximum absolute eigenvalue with nonzero projection of some centered contrast (zero for an empty active spectrum). Then

$$
\Gamma_w\le
\mu_{\min}^{-1/2}\rho_{\rm dec}^w
\max_{q,p}\|g_{q,p}\|_{L^2(\mu)}.
$$

For a positive active spectral radius, a nonzero projection of one contrast onto an eigenspace at rho_dec gives a positive constant times rho_dec^w as a lower bound, using the L2 norm of that projection and sup norm >= L2 norm. Thus a strictly faster exponential rate than full-state relaxation requires all contrasts to exclude the slowest centered absolute-eigenvalue eigenspaces. Smaller contrast amplitudes and known policy margins can still yield much earlier certified decisions without a faster exponent. A small predictive rank alone implies neither spectral exclusion nor a small transport error.

## 2. Matched transport comparison

Use the exact twenty-state six-site ring, uniform reference, negative prefix, magnitude reading and three constant-field continuation attempts of WP43J-B. The class has nine policies. Each reward column is computed by exact backward propagation, including the prefix and the branch indicators. Matrix powers use integer numerators, denominator 128 per physical clock attempt. In this model Gamma_80=.0352222463, anchored drift for (+1,0) is .0319933800, while 2 beta_80=.1309546215. The exact oracle worst-case regret becomes zero first at 98 autonomous attempts: the reference best policy is then optimal from every possible pre-wait configuration, even though the state distribution is not globally mixed. At 97 attempts it is not yet uniformly optimal.

Importantly the autonomous cosine coordinate Y obeys P Y=(31/32)Y. Rational congruence elimination of 124 I minus the integer transition numerator on the centered subspace verifies positive semidefiniteness, so 31/32 is the largest centered eigenvalue. The diagonal entries dominate the off-diagonal row sums, so the spectrum is positive. The unweighted inner product of Y with the reward contrast (-1,0) minus (+1,0) is exactly 110081223/16777216, nonzero. Both full TV and decision contrasts therefore have the same asymptotic exponential rate in this example. The finite-horizon saving is from amplitude and decision margins, not spectral acceleration.

For a matched comparison, reproduce the eight existing WP43J-B source certificates from seeds 0..7, wait 256, 8192 observable trials per field, using the same rational simultaneous 95 percent confidence intervals. Every source chooses (+1,0). Keep the individual competitor upper bounds from those counts; identical branch terms cancel. Freeze target tolerance .04. Compute the first integer wait at which each of the four bounds certifies the same policy for every possible initial state. No new measurements are used in the transport comparison.

| Seed | Source regret upper | Global TV | Pairwise | Anchored | Competitor-specific |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | .024488609 | 149 | 106 | 103 | 103 |
| 1 | .032080730 | 170 | 127 | 124 | 121 |
| 2 | .026441734 | 153 | 110 | 107 | 107 |
| 3 | .013868491 | 132 | 90 | 87 | 85 |
| 4 | .016431968 | 136 | 93 | 90 | 90 |
| 5 | .024878582 | 150 | 107 | 104 | 101 |
| 6 | .017188152 | 137 | 94 | 91 | 91 |
| 7 | .018140952 | 138 | 95 | 92 | 92 |
| Total | | 1165 | 822 | 798 | 790 |

The competitor-specific route saves 375/1165 = 32.19 percent of deployment waiting relative to global TV. Source calibration is identical and costs 6389760 physical attempts per trajectory, so this is a saving in each subsequent certificate reuse, not a 32 percent saving in total original acquisition cost. All numbers refer to the identical physical objective and tolerance.

## 3. Test-specific acquisition bias

The same idea improves acquisition without resetting. For a reward-mass test f, let a_w=min_x(P^w f-mu f)(x), b_w=max_x(P^w f-mu f)(x). Under an arbitrary pre-wait history the conditional mean of its observable outcome is between mu f+a_w and mu f+b_w. The conditional Hoeffding argument of WP43J-B gives a simultaneous reference interval

$$
[\widehat q-r-b_w,\widehat q+r-a_w]\cap[0,1].
$$

This uses known structural bias bounds rather than pretending trials are independent. Using these test-specific intervals, retain competitor upper bounds, cancel shared branch terms and transport with the separate gamma values. In a matched synthetic cohort, for each wait use the same eight persistent trajectories and same observable counts for both methods. Each uses 8192 trials per field, same six-coordinate confidence budget .05 and target .04 including deployment after the same wait. Only the bias and transport calculus differs.

| Wait | Global certificates / 8 | Specific certificates / 8 | Physical attempts per acquisition |
| ---: | ---: | ---: | ---: |
| 64 | 0 | 0 | 1671168 |
| 128 | 0 | 5 | 3244032 |
| 160 | 0 | 7 | 4030464 |
| 192 | 6 | 7 | 4816896 |
| 256 | 8 | 8 | 6389760 |

At 128 the largest specific bound is .047450191, so the shorter wait cannot be presented as universally sufficient. At 256 both certify all eight. The fixed cohort is not a sample-efficiency theorem or proof of a globally optimal waiting schedule. The conditional mean bounds and contrast drift are supplied by known exact operators; the learner does not identify those laws from observations. In fact the known full model could itself compute exact rewards. The experiment isolates what certified structural information would buy if only its bias and contrast bounds were supplied to the observer. Its oracle computation is not priced as free online learning. No claim about the large interacting material, physical energy, total memory, independent certification, novelty or promotion.

The next substantive objective is to learn or independently verify only the comparison-specific contraction bounds, avoiding reliance on the full physical kernel, and to exploit controlled preparation and retained history rather than passive waiting where that is possible. A decision-relevant mode that overlaps a slow physical mode is a genuine obstruction to simply assuming faster asymptotic equilibration.
