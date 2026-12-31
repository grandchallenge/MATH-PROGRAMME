# EXT-015 follow-on / UC222 — one Gaussian record for future hidden-coordinate Wick operations

**Candidate theorem.** On a fixed compact retained chart, observe each hidden source coordinate by one actual moving Gaussian edge. The resulting image modulo the original derivative-rapid law supports every finite sequence of Wick weights affine in the hidden coordinates, as well as integration of any hidden coordinate that is no longer needed. The weights may depend smoothly on the retained separation and on the external parameters. This record captures exactly the information available to the subsequent projected calculations with those weights and probes. Pure integration can lose more, and the Gaussian record can itself forget part of the unsmoothed regulated source.

## 1. Physical chart and observation

Work with the fixed one-dimensional field and the two retained slopes at $A,A+v$ of [UC207](MIXED_WICK_WORDS_WITH_RETAINED_PAIR_UC207.md). Use finitely many hidden vertex coordinates $z\in\mathbb R^d$, all positions on the same physical line in their respective labelled pairs. External parameters $p$ are on a compact smooth chart or on the resolved parameter graph of [UC219](RESOLVED_RETAINED_PARAMETER_FAMILIES_UC219.md). Fix compact product supports for $v,z$. At each positive regulator $\epsilon$ use an actual distribution $U_\epsilon(p)$ in $(v,z)$, with all chosen mixed parameter and regulator rows polynomially bounded in fixed negative Sobolev orders, separately for each row. For the Hilbert estimates write

$$
B_{m,n}=H^{-m}(\mathbb R_v;H^{-n}(\mathbb R^d_z)),
\qquad m,n\in\mathbb N_0 .
$$

Use the full increasing choice of finite orders and polynomial losses on the complete supported graph stages, with derivatives and endpoint conditions in the given parameter graph. These are ordinary complete graph stages underlined in the real liquid heart and then assembled by their inclusions. Sobolev estimates below can be written in their complexifications and preserve the real form. This graph includes an evaluated compact spectral primitive in $v$ valued in a fixed compact distribution stage in $z$, under the strict cluster margins of UC219. Indeed the identical interval estimates for the primitive act on bounded hidden tests in the fixed finite order, and on fixed derivatives of the smooth coefficient with values in that stage. The strict integrable mass estimate in $v$ then bounds every tested row in a sufficiently negative order in $v$. No joint finite coefficient readout is assumed for an arbitrary $U$.

Let $G_s U$ denote Gaussian convolution in $z$ of variance $s\epsilon^2$ per hidden coordinate, with $s>0$ constant. For $s=1$ this is an actual observation. For each hidden slot pair use separated centres $B_i$ and ordinary physical locations $B_i+z_i,B_i+c_i$. Contract their two labelled slopes. The product of contraction weights is the product of $\kappa_\epsilon(c_i-z_i)$ with fixed signs from [111](RENORMALIZED_QUANTUM_STRUCTURE_111.md). The centres $B_i$ and the retained slots can be put in separated compact intervals. After these contractions the physical observation at free centres $c$ has the two retained slopes and tests $G_1 U(v,c)$ against $(\partial_1\partial_2\phi)(A,A+v)$. Each $c_i$ ranges over a fixed compact box containing the corresponding source support in its interior. This describes the joint family of actual tested contractions in the fixed matching. The hidden graph is the source stage for that family. The claim about further operations is on the specified factors and compatible labelled slots before any terminal forgetting.

The physical observation is rapid exactly when $G_1 U$ is rapid in a fixed $B_{m,n}$ order for its value row, on compact parameter patches. To see the forward implication, the twice primitive of UC207 produces a physical test for an arbitrary test in $v$, losing only a fixed Sobolev order. Thus its rapid bound gives a uniform $H^{-m}_v$ bound on the observation density as a function of $c$ in the probe box. Outside this box, use the compact $z$ support and a fixed support cutoff in the adjoint convolution. Derivatives of the Gaussian in that cutoff are polynomial in $\epsilon^{-1}$ times tails at a fixed separation, and the tails are integrable to any fixed power over $c$ outside the box. The moderate value of $U$ therefore gives rapid tails in $L^2_c(H^{-m}_v)$ after increasing $m$ once. This yields the required weaker joint Sobolev bound. Conversely a rapid $G_1 U$ has rapid $G_{1/2}U$ by Section 2. Spending the remaining heat time gives supremum bounds in $c$ in fixed $H^{-m}_v$ order with polynomial losses. Explicitly the norm of a translated Gaussian test in $H^n$ is a fixed polynomial power of $\epsilon^{-1}$, uniformly in its centre. Restricting the mixed physical slope derivative to $(A,A+v)$ loses another fixed test order. This gives the rapid physical value row. All physical mixed rows are moderate by actual convolution and the compact support stage. The fixed-order finite-difference argument of [UC213](CONORMAL_RETAINED_MOVING_MERGER_UC213.md), in the ordinary centre parameters and any given smooth or conormal external graph, recovers rapidness of all those rows. Thus the value characterization respects the existing derivative rule.

## 2. A single observation width suffices

At any fixed orders giving both moderate $U$ and rapid $G_1 U$, Fourier transformation in $z$ and Hölder's inequality give, for $0<s\le1$,

$$
\|G_s U\|_{B_{m,n}}
 \le \|U\|_{B_{m,n}}^{1-s}\,\|G_1 U\|_{B_{m,n}}^s .
$$

In fact the squared integrand has Gaussian weight $e^{-s\epsilon^2|\xi|^2}$ and is the geometric product of its weights at times zero and one. The Hilbert norm in $v$ commutes with this operation. For $s\ge1$ use the ordinary contractive heat composition. Therefore rapidness at any fixed positive width is equivalent to rapidness at every other fixed positive width, after using one finite order for each estimate. Polynomial moderation of the unsmoothed value absorbs the first factor. This estimates a change of positive heat time. It supplies no inverse to unsmoothed evaluation.

Let $h=\kappa_\epsilon^{(r)}(\lambda(p)\cdot z+B(p,v))$ for any fixed nonnegative integer $r$, where $\lambda$ is smooth on the parameter chart, bounded on compacts and independent of $v,z$, and $B$ is smooth independent of $\epsilon$. Use a fixed compact extension in $v$ for the multiplier estimates. Fourier inversion of the Gaussian gives the multiplication weight in the form, up to the fixed Fourier measure convention,

$$
\int (i\nu)^r e^{-\epsilon^2\nu^2/2}
              e^{i\nu B(p,v)} e^{i\nu\lambda(p)\cdot z}\,d\nu .
$$

For a fixed $\nu$ the third factor shifts hidden Fourier frequency by $\lambda\nu$. The middle factor has multiplier norm on $H^{-m}_v$ bounded by $C(1+|\nu|)^m$, by the finite derivative formula and duality. The Sobolev weight ratio between $\xi$ and $\xi-\lambda\nu$ costs at most $C(1+|\nu|)^n$, uniformly for bounded $\lambda$. Choose a fixed $\theta>0$ small enough that

$$
e^{-\epsilon^2|\xi|^2/2}e^{-\epsilon^2\nu^2/2}
e^{+\theta\epsilon^2|\xi-\lambda\nu|^2/2}
\le e^{-\epsilon^2\nu^2/4}.
$$

For example $\theta\le1/(4\max(1,\sup |\lambda|^2))$ works by the elementary squared triangle inequality. Apply the norm triangle inequality to the Fourier integral after inserting the factor for $G_\theta U$. Integrating the last Gaussian times the fixed polynomial weights gives

$$
\|G_1(hU)\|_{B_{m,n}}\le C\epsilon^{-N}\|G_\theta U\|_{B_{m,n}}
$$

for a finite $N$ depending on the orders and the weight. The proof is valid for distributions, by the bounded modulation and translation estimates under the absolutely convergent parameter integral. This proves rapid preservation of the Gaussian record for these localized weights. It includes $\lambda=0$ and is uniform when $\lambda,B$ are replaced by $s\lambda,sB$ with $0\le s\le1$. In the estimate the original input is the actual summed family, including any cancellations, not a list of individually rapid representatives.

## 3. Ordinary Wick orders and integration

Multiplication by $z_i$ preserves the observation kernel. The heat identity

$$
G_1(z_i U)=(c_i+\epsilon^2\partial_{c_i})G_1 U
$$

follows directly by differentiating the Gaussian. The unbounded linear factor only costs a bounded multiplier on the observation box and rapid Gaussian tails outside, because the actual input is compactly supported. The spatial derivative term is rapid by the positive heat-time argument using $G_{1/2} U$. Applying the same argument repeatedly gives all fixed polynomials in $z$ with smooth compact-chart coefficients in $v,p$. These operations preserve actual moderation. This argument can enlarge the fixed testing order once per requested row, just as in Section 1.

For any real $L=\lambda(p)\cdot z+B(p,v)$, the exact Taylor identities are

$$
P'_\epsilon(L)=L\int_0^1\kappa_\epsilon(sL)\,ds,\qquad
P_\epsilon(L)=P_\epsilon(0)+L^2\int_0^1(1-s)\kappa_\epsilon(sL)\,ds .
$$

The stated Gaussian propagator is even with $P''_\epsilon=\kappa_\epsilon$ and $P_\epsilon(0)=\epsilon/\sqrt{2\pi}$. Formulae in Section 2 are uniform in the integration variable $s$. Polynomial multiplication can be applied first. Thus rapid preservation holds for both ordinary Wick orders and for all higher positive derivatives. The weights are smooth and polynomially moderate on the compact supports, so their full parameter and regulator graphs are moderate. Section 1 upgrades preserved rapid values to the indicated derivative-rapid relation. Repeating this argument gives arbitrary finite sequences of these factors with their actual orientation signs. Multiplication means appending an actual positive-regulator weight to a source family. It is not a product of arbitrary distribution coefficients.

Partial projection over any subset of the hidden variables is the actual compact-support distribution pushforward. The Gaussian of the remaining hidden variables after projection is the integral of the full Gaussian observation over the omitted free centres. The identity follows by unit mass in the omitted coordinates before evaluating tests. A rapid full observation is rapidly integrable in those centres by its uniform bounds on a fixed compact box and the same Gaussian tails outside. The remaining exposed coordinates have the observation graph by the uniform bounds and finite row losses. So partial projections also preserve equivalence. The case of no remaining hidden coordinates gives the ordinary projected physical record. Only the remaining source coordinates can enter later appended factors in this sequence.

All operations descend to the liquid observation image. The source maps and the positive-regulator physical tests are continuous on fixed complete graph stages with the stated losses. Equivalence on a profinite plot can be checked on local representatives of the image quotient. The bounds above are uniform there from the finite moderate and rapid graph seminorms, so the transformed differences vanish on the same local covers. The actual identities on multiplication of prescribed weights and on compatible projections yield the composed operations on the quotient. No test requires removal of a hidden coordinate followed by recovery of that coordinate from its projected distribution.

## 4. What the record distinguishes

Fix the allowable class of future operations to all the stated Wick weights, their partial or final projections, and free-centre probes of each still available hidden coordinate. Two given sources give the same rapid classes under all fully projected future observations precisely when they give the same record of Section 1. One implication is the stability and projection already proved. The converse uses the single admissible family of Gaussian probes in that list, which measures exactly the record. This makes the record sufficient and necessary for those observations, without requiring a separate image for each word. The necessity includes Gaussian centres as free variables of the joint observation. It does not identify a smaller record for a chosen finite list of fixed centres only.

A pure projection can lose this information even on smooth unregulated sources. Take one hidden coordinate, $U=\chi(p,v)\eta(z)$ with $\eta$ smooth compact of integral zero, nonzero on part of the retained $v$ support. Then its projected value is zero, whereas after multiplying by $\kappa_\epsilon(z-v)$ the projection tends to $\chi(p,v)\eta(v)$ and is detected by a fixed physical test. An ordinary Wick weight also distinguishes two smooth equal-mass bumps placed at different distances on the same side of the retained $v$ interval, since its limiting weight is $|z-v|/2$. These examples are actual scalar coefficients and actual Wick edges with the specified hidden dependence.

On the unregulated compact primitive stage, rapid Gaussian observations imply equality of the actual evaluated primitive. Integrating the centre tests replaces each smooth hidden-variable test by its Gaussian convolution. The limit is the original test in every fixed finite smooth order on the compact hidden support. The physically calibrated joint tests in $v,c$ therefore recover the hidden distribution after the observed values, on every fixed parameter point. This comparison concerns evaluated distributions and does not recover different spectral presentations of the same source.

For regulated inputs the Gaussian observation can be strictly weaker. Take one hidden coordinate and, on a compact patch about zero, a fixed bounded primitive $\chi(z)\cos(1/z)$, where $\chi=1$ near zero. Multiply by one actual earlier Gaussian of marked separation $z$, giving $U_\epsilon=\kappa_\epsilon(z)\chi(z)\cos(1/z)$, with a fixed nonzero smooth factor in $v$. This is admitted as a compact moderate distribution family for the present graph. The assertion here does not supply a joint finite readout for arbitrary coefficients pinned at such a collision. On $z=\epsilon u$ with $u$ in a fixed positive compact subinterval, test by $\epsilon^{2q}\theta(z/\epsilon)\cos(1/z)$ with a nonnegative compact bump $\theta$. Its $H^q$ norm is uniformly bounded for every fixed nonnegative integer $q$. The pairing is asymptotic to $\epsilon^{2q}$ times half of $\int\theta(u)\kappa_1(u)\,du>0$ because the doubled phase has nonzero derivative on that interval. Thus $U_\epsilon$ is nonrapid in every fixed negative testing order. In contrast its moving Gaussian observation is uniformly rapid: after $z=\epsilon u$, use integration by parts with $e^{i/(\epsilon u)}=i\epsilon u^2\partial_u e^{i/(\epsilon u)}$ on either half-line. The boundary factors at zero vanish, and the first Gaussian controls all powers of $u$ at infinity. Every integration earns one power of $\epsilon$ uniformly in $c$ because the shifted Gaussian and its normalized derivatives are bounded. Fixed differentiated rows introduce only finite regulator losses, by first differentiating the actual Gaussian weights and then scaling. This produces an example from a fixed compact hidden coefficient and an actual initial Wick weight, not just an artificially time-dependent input.

**Limits and dependencies.** This covers a compact hidden block and weights affine in that block with coefficients independent of the retained separation for the hidden linear part. The proof uses Gaussian decay in hidden Fourier frequency, and does not imply the same quotient stability for general nonlinear hidden dependence. It gives neither unrestricted earlier joint finite readout nor multiplication of arbitrary singular distributions. Frozen dependencies are UC219 blob 75c03406d33ade30989b9ca27286448cf8a72386, UC213 blob 6a25fd2afc927bac058f43548fd074e723a9f1df, UC207 blob 05079c2234d1624632a63e75d0f9fde46dc70352 and 111 blob b7b1e5f970904d6e7de065a4fedd382e212a3022.
