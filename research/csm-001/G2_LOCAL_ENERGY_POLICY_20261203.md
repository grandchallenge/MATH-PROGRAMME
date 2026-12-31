# CSM-G2-WP38 — local inverse-energy hierarchy and policy-sensitive observations

Internal analytical candidate; no independent certification, originality or G3 promotion. WP37 #3980 merged 50a3a918ad74664b538bca642a635288bd221bbd; its public companion #3981 merged 598a80e54787afea5b33c35f15dc3265c4f46877. Base c1b004cc1d631b3bbeadd88cd843e6015304ac7e. Use WP37's stationary even half-filled interacting ring, normalized real modes, mean-matched finite-rate OU and rational positive interaction lambda.

## 1. Local energy at the correct relaxation scale

For the derivative-subtracted source w_i of WP33 and WP37, denote by Q_(i,L) the conditional expectation given the exterior of the centered odd interval of length L. Its fiber is determined by the two adjacent exterior bits and the particle count. Define q_(i,L)=Q_(i,L)w_i. For nested L_1<...<L_m, write u_(i,1)=w_i-q_(i,L_1), u_(i,j)=q_(i,L_(j-1))-q_(i,L_j). By the tower property each u_(i,j) is centered on the larger block. Let e_j be its equilibrium expected conditional Poisson energy on the larger block, with only the physical interior bond rates. Solve the finite conditional Poisson equation exactly on each exterior/count fiber. These energies are nonnegative, and singleton fibers contribute zero.

WP32's overlap argument gives squared inverse norm at most N(L_j-1)e_j for the sum of translated u_(i,j) weighted by any normalized Fourier mode. Indeed the local inverse norm bounds the source pairing by Cauchy–Schwarz in each fiber; summing over translated intervals counts each interior bond L_j-1 times and the sum of squared weights is N. No global spectral gap enters those terms. This is the calibrated version of WP33's asymptotic multiscale estimate.

The remainder is the weighted sum of q_(i,L_m). Its covariance is circulant by translation symmetry; complement symmetry gives mean zero. Write S_L(k) for the real Fourier eigenvalue of its covariance row. Its squared equilibrium norm is exactly N S_L(k), without taking a triangle inequality between the individual conditional means. With the inherited certified global gap g, the triangle inequality in inverse norm gives the finite bound

$$
E_k^{(m)}=
\left(\sum_{j=1}^m\sqrt{N(L_j-1)e_j}
+\sqrt{N S_{L_m}(k)/g}\right)^2.
$$

Keep the minimum over every prefix and the original global bound N S_w(k)/g. A scale with a worse certificate is never forced into the final result. Use outward rational enclosures on each square root and spectrum. Substituting into WP37's d_k=|c|sqrt(2 omega_k E_k/(ND)) preserves its mean-matched finite-rate OU comparison. The global gap is **not** eliminated from the final remainder; the task of bounding that remainder without it is still open. Increasing the block length trades local Poisson work and overlap cost against a smaller remainder. Neither monotone improvement nor a useful accuracy bound at arbitrary interaction follows.

## 2. Grouped integer transfer

The conditional mean and energy are functions on L+2 contiguous bits. For the rational factor p/q, group signed local table entries by the first bit, last bit and count of ones excluding the first bit. Multiply each table value, after clearing its common denominator, by the corresponding integer path weight p for each 11 edge and q otherwise. Each group is a polynomial coefficient of a pinned local arc. The unpinned gap to complete the ring is a WP37 path polynomial. For a single local table, the product coefficient at count N/2 gives its exact mean.

For two disjoint translated windows, multiply their grouped local coefficients first, grouping additionally by the two pairs of endpoint bits and the sum of the two counts. The two remaining gap polynomials are then combined by a coefficient dot product. For overlapping windows the union is a contiguous pinned arc and we enumerate its local bit patterns. The count counts each destination exactly once. Subtract the squared mean to obtain the covariance. At fixed L, the precomputed path polynomials and the O(N) displacements with O(N) coefficient products require O(N^2) arithmetic, with a support-dependent constant. The overlap enumeration and conditional fiber solves grow rapidly with L, and integer bit complexity is not constant. The implementation requires N>=2(L+2). It uses no full microscopic sector enumeration. The combined calibration reuses WP37's covariance calculation once, and hoists grouped coefficients out of the displacement loop.

## 3. Charge actually selected measurements in the sensor step

Retain WP37's finite menu, with independent sensor noise between slots conditional on the entire autonomous hidden path. Each slot is one scalar reading at a preassigned deterministic time with a finite quantizer. A common policy chooses unused slots from past bin readings and a shared finite-valued random seed; it may stop and respects nondecreasing physical time. Let delta_j be a uniform signed-test error bound for replacing the microscopic sensor in slot j by its Gaussian counterpart, conditional on any hidden path (twice the TV bound). For one scalar normalized Fourier readout, WP36's Berry–Esseen threshold certificate supplies delta_j; no claim that simultaneous mode readouts are independent.

Condition on a hidden path and the shared seed. Couple the two sensor experiments sequentially by maximal coupling at each still-matched history, using the same selected slot. Given that history, the unused slot noise has its original independent conditional law, so mismatch probability at the next reading is at most delta_j/2. A first-mismatch union bound, with the matched-history indicator removed, gives

$$
\Pr(\text{transcripts differ}\mid X,\text{seed})
\le \frac12\,\mathbb E_{\rm micro}\!\left[\sum_{j\ {\rm read}}\delta_j\mid X,\text{seed}\right].
$$

This also follows by telescoping the conditional kernels along the actual transcript law. Any signed transcript test bounded by one incurs at most twice this probability in expectation. Multiplication by a fixed hidden-path target bounded by one preserves the bound. Average over the generating hidden path and seed. Thus the sensor term for both numerator and evidence is bounded by the expected actual sum of delta_j, or deterministically by the maximum path sum over the policy tree, capped at two. This charges only readings actually taken, not all the slots on the menu. If actual expected path cost is not computable, the maximum path sum is a usable policy-specific upper certificate. It controls sensor replacement with the same hidden dynamics; it does not yet charge the physical transport approximation only for selected decisions.

## 4. Prune impossible mixed derivatives in transport

For a fixed seed, a finite policy tree partitions the full quantized word into leaf cylinders. Each leaf indicator depends only on the slots read along that leaf. The bounded transcript test h is a finite sum of these indicators multiplied by leaf values. Convolution with the product Gaussian sensor preserves that coordinate support. Thus a mixed partial with respect to a set of measured slots vanishes identically if no leaf reads all those slots. This holds for repeated coordinate derivatives (use the set of their distinct measured indices). Target coordinates are separate and do not change the vanishing condition. Use the union of possible leaves for common finite randomization. WP37's derivative-specific Hermite bounds still apply to the remaining derivatives: no factor equal to the number of leaves is introduced.

Insert zero for these impossible terms in WP37's coordinatewise derivative certificate. For a tree that first reads 0 then either 1 or 2, the full three-slot sensor cost is three times an equal slot bound; the worst actual path cost is two times that bound. Of nine ordered measurement pairs only seven can occur on one path; of 27 ordered triples only 15 can occur. Adding one fixed target coordinate changes the counts from 16 to 14 and from 64 to 46, respectively. The first derivative sum still sees every reachable slot. This exact support reduction is not a full menu-independent transport theorem. In particular branches with many mutually compatible slots can remain expensive. The combined posterior mean-error bound retains WP36's signed mass argument and caps, with this pruned transport budget and actual-path sensor budget, no individual history evidence floor.

## 5. Interacting finite comparison

Use precisely WP37's weakly interacting example: lambda=(101/100)^2, first cosine and sine read on separate deterministic occasions at half reveal probability with one cut each at zero, and bounded cosine target of the second cosine mode. Same mean-matched finite-rate OU, same sensor and bracket enclosures. For L=3,5 calculate all conditional Poisson fibers and the exact covariance rows. The table gives rounded-up upper certificates, not measured errors.

| N | WP37 first-mode energy | Local hierarchy first-mode energy | WP37 weighted numerator transport | WP38 weighted numerator transport | WP38 complete mean conditional error |
|---:|---:|---:|---:|---:|---:|
| 24 | 7547.034 | 1602.039 | 0.239565 | 0.185243 | 2 |
| 48 | 64638.958 | 12791.420 | 0.190729 | 0.134523 | 1.546525 |
| 96 | 534699.423 | 105894.692 | 0.162723 | 0.105630 | 1.108094 |
| 192 | 4349292.911 | 866104.490 | 0.144819 | 0.087388 | 0.800595 |
| 384 | 35084659.577 | 7011030.910 | 0.132773 | 0.075188 | 0.583952 |

At N=384, the three-site-only first-mode bound is 34783357.452. The three-site conditional energy average is approximately 0.2469374905 and five-site incremental average is 0.0700575390. The first-mode remainder spectrum drops from 0.0613546715 after the three-site projection to 0.0121992139 after the five-site projection. It is that smaller slow component, not an improved global gap, that accounts for the large inverse-energy reduction. The first-mode endpoint drift bound decreases from approximately 0.035 to 0.015672266; the second-mode bound is 0.031338776. The mean error is still coarse (the WP37 value is 0.660345); two sensor error terms alone contribute approximately 0.485987712. The 115-digit sector was not enumerated and no trajectories were simulated. The first batch timed out at N=384 after N<=192 completed; recovered by reusing the covariance row rather than calculating it twice. N=384 replay completed in 56.45 seconds under the same numerical formulas. This timing is an observed run, not a promised performance bound.

## 6. Evidence and debt

Scoped regressions exercise exact fiber Poisson residuals and tower identities, complement symmetry, grouped transfer against the original pinned probabilities, small-sector Poisson upper bound, hierarchy and combined calibration, actual path cost and mixed derivative pruning, and invalid inputs. The finite tests are not independent certification of the interacting fluctuation theorem. The local execution captures and protected admission are separate from mathematical review. Next: eliminate or sharply bound the final slow residual using larger or optimized block-flow correctors, and seek transport control that depends on actual reachable histories rather than first derivatives over the whole menu. The independent conservative bilayer phase-dynamics frontier remains open.
