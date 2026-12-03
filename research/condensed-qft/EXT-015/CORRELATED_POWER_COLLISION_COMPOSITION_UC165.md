# EXT-015 follow-on / UC165 — correlated power-law sources in Gaussian/Wick composition

**Theorem.** In the same real liquid one-dimensional Gaussian/Wick model and affine source charts as UC153, allow compact hidden densities with power and logarithmic singularities along a finite fixed affine hyperplane arrangement. At each nonempty intersection, require its codimension plus the sum of the powers of all incident walls to be strictly positive. Include finite distributional derivatives of these densities. On the original uniform rapid quotient the resulting histories have an intrinsic strong joint finite readout and are closed under finite same-open quantum products and successive contractions. A separate compact distribution of arbitrary fixed finite order can enter the same calculation under the UC162 projection condition, with every active primitive wall included. The mixed assertion is for qualifying tuples.

## 1. Domain and sources

On one fixed compact parameter chart use ordinary hidden integration variables, finitely many independent controlled hidden blocks, and optionally a separate block $z$ for an arbitrary compact distribution. In a controlled block with coordinates $v$, take a finite sum of distributional derivatives of primitives of the form

$$
\chi(v)\prod_{i=1}^{m}|\ell_i(v)|^{\alpha_i}
                         (\log|\ell_i(v)|)^{k_i}.
\tag{UC165.1}
$$

Here $\chi$ is smooth on a fixed compact support. The affine forms $\ell_i$ have distinct nonempty zero hyperplanes $H_i$, with $\alpha_i\in\mathbb Q$ and $k_i\in\mathbb N_0$. Use the empty product for an ordinary smooth density. Fix all exponents, forms and derivative orders on each coefficient stage. For a nonempty intersection $D$ of a nonempty list of these hyperplanes require

$$
\delta_D=\mathrm{codim}D+\sum_{i:\,D\subset H_i}\alpha_i>0.
\tag{UC165.2}
$$

Count every incident hyperplane once, including those outside the list used to define $D$. Codimension is in the hidden block. This criterion is sufficient uniformly for all the smooth coefficients on the stage. Several controlled blocks may be tensored on independent hidden variables. Use the actual scalar heat amplitude on $(a,y,v,z)$, finite physical jets of the affine output graph, compact support and completed projective coefficient stages from UC159 and UC162. The optional coefficient in $z$ uses the existing compact negative-Sobolev stages. The real liquid parameter rows are those of 126. Work with actual evaluated families and precisely the fixed-order uniform mixed rapid relation of 126.8.

| Frozen dependency | Exact blob |
| --- | --- |
| [105 scalar heat stages and finite seminorm estimates](GAUSSIAN_WICK_COLLISION_NORMAL_FORM_105.md) | a8ce66ff0edec33e2aff299550fca2089d671033 |
| [111 actual kernel and sign identities](RENORMALIZED_QUANTUM_STRUCTURE_111.md) | b7b1e5f970904d6e7de065a4fedd382e212a3022 |
| [126 actual parameter rows and rapid relation](COMBINED_PARAMETER_LIQUID_REALIZATION_126.md) | 5b05c6147d237ca1d22e4dcbce9262b0f038c163 |
| [UC147 actual exterior product estimate](SCALAR_OVERLAP_QUANTUM_COMPOSITION_UC147.md) | 3146b429b34d3193ca74c725f2874e9d6fb71d6b |
| [UC153 affine operations and power/logarithmic stages](AFFINE_COLLISION_QUANTUM_COMPOSITION_UC153.md) | e3049a317de7fcb8aeacb605c086fbde93fd2e60 |
| [UC159 mixed resolution and fixed-order estimates](STATIONARY_POWER_COLLISION_COMPOSITION_UC159.md) | feb8fc09da87bb2d1a9cfcb4ef329839fea72375 |
| [UC162 projection criterion and mixed tuples](CONTROLLED_AND_ARBITRARY_COLLISION_COMPOSITION_UC162.md) | bcca76a0d9c880b95b05945c9dffd25bad53ed1d |

## 2. The vertical bound on the resolved space

First omit the arbitrary distribution variable $z$. In the product of the regulator interval with the unregulated source chart, take the vertical centers $[0,\epsilon_0)\times H_i$ pulled back from each controlled block. Add the scalar horizontal heat centers at $\epsilon=0$ and take all nonempty intersections. The affine equations in the interior coordinates give clean tangent intersections. The horizontal centers carry the additional independent boundary equation $\epsilon=0$. Thus every center is a p-submanifold, including centers of mixed type. Their inclusion-order real blowups have b-maps to the old scalar heat space and to each individual vertical wall blowup. Those target arrangements are intersection-closed subcollections. Restrictions of these blowups agree on overlapping source charts. [Kottke, Theorem 3.2](https://arxiv.org/pdf/1712.03902#page=5)

On this resolution the regulator is a positive smooth unit times a boundary monomial. Its exponent is zero on the faces over vertical intersections, since the corresponding generic points are at positive regulator. At every point over zero there is a vanishing defining function with positive regulator exponent. Its radial b-vector maps nontrivially to the regulator b-line. At positive regulator the vertical blowups are a product with the regulator interval. The projection is therefore a b-submersion everywhere, and a b-fibration since the target has only one relevant boundary hypersurface. We use it on compact support, away from the upper end of the regulator interval.

Consider the face labelled by a vertical intersection $D$. At a generic point of $D$ the smaller intersections and nonincident walls can be avoided. In normal polar coordinates the full pulled back Lebesgue density, expressed as a b-density, has radial exponent $\mathrm{codim}D$. The lift of $|\ell_i|$ has exponent one precisely if $D\subset H_i$. To see that these face orders control the corners, pull the normal radius back by the b-map to the blowup of the individual wall. It is a monomial times a positive smooth unit. The full density has the same monomial description by the ordinary polar Jacobians of the successive blowups, each applied to the current density. The resulting exponent of each labelled face is its generic exponent calculated above. The log factors expand into finite powers of logs of defining functions and smooth terms. The scalar heat amplitude contributes no negative vertical index, since every scalar target boundary defining function has exponent zero at a face generically of positive regulator. Thus the least vertical b-density exponent is bounded below by (UC165.2). For a vertical intersection across independent blocks, codimensions and incident exponent sums add. Each nontrivial participating block contributes a strictly positive margin. All remaining faces of the resolution are over zero regulator and are allowed negative indices. This argument with only vertical centers proves local integrability of (UC165.1), with a uniform mass estimate in the sup norm of $\chi$. A strict margin absorbs all fixed log degrees.

## 3. Joint readout and the actual operations

In a compact joint test of parameter and physical variables, transfer the physical jets to the test and substitute the affine output graph. Transfer the primitive distributional derivatives to the entire smooth positive-regulator factor before pulling back to the resolution. This differentiates the scalar amplitude, the compact smooth multipliers and the graph-substituted test. The scalar derivatives have the finite horizontal index shifts of UC153. The primitive weights and the vertical margins stay unchanged.

Apply scalar b-density pushforward with the strict margins from Section 2. Divide by the ordinary regulator density to recover the joint pairing, which shifts the regulator index by the corresponding fixed power. Pullback, multiplication by fixed powers and logs, and insertion of the smooth graph-substituted tests are continuous on the fixed-index stages, by the monomial formulas and the seminorms of 105.5. For pushforward, the compact fixed-index spaces and estimate of 105.6 apply with the enlarged resolved chart. Equivalently the graph is closed between those complete metrizable stages. At each positive regulator, integration is continuous because the vertical powers have strict margins. Limits of target expansions agree with those integrals at every positive regulator, which identifies the target of the pushforward and gives the closed graph. Each prescribed remainder bound therefore uses finitely many source and test seminorms. Prescribed ordinary regulator derivatives use the corresponding higher-order conormal remainder bounds. This proves a strong power/logarithmic expansion on bounded joint test sets. The bounds are multilinear in the coefficient data and extend over the completed projective stages. [Grieser–Talebi–Vertman, Propositions 2.6 and 2.8](https://www.numdam.org/item/10.5802/jep.198.pdf#page=11)

At positive regulator use the actual smooth Gaussian/Wick multiplier and the proper slot projection. The finite jet Leibniz rule and scalar refinement of UC153 change only the horizontal arrangement and the finite jet orders. Exterior products concatenate the independent hidden blocks and retain their primitive densities. The positivity condition is preserved by the additive bound in Section 2. The free differential adds only the declared finite physical derivatives and signs. The actual products and contractions have the same fixed-order polynomial regulator-loss estimates as UC153 and UC159. For a compact primitive, its finite mass bounds pairings after a fixed finite number of integration-by-parts derivatives. For whole-family differences use the independent-slot Sobolev exterior estimate of UC147 and the adjoint on tests of the actual multiplier and compact slot projection. Each finite mixed derivative request requires a fixed Sobolev order and a finite regulator loss. Arbitrary rapid powers absorb these losses at the same fixed order. Hence the operations descend through the original rapid relation on actual families, independent of how an equal family was presented.

Uniqueness of joint coefficients makes the finite readout intrinsic. A rapid actual difference has every joint coefficient zero by the uniform fixed-order estimates. The finite readout agrees with UC159 on their common independent-coordinate sources. The actual signed identities of 111, including $P_\epsilon''=\kappa_\epsilon$, apply on the closed domain. Wick conjugation gives the same associative product and quantum derivation, with the same total weight $n+2k$ and formal weight completion. Affine changes of the parameter preserve the fixed controlled walls. The scalar affine pullback and physical jet chain rules are those of UC153. In all these operations the retained record is the input to the next operation.

## 4. Adding the arbitrary compact coefficient

Use the qualifying-subtuple rule of UC162. For each subtuple check its own source support with all its coefficient and potential pair walls, including the primitive walls of every controlled block. Locally write the active equations as $L_B b+L_Zz=0$, with $b$ the remaining variables. Require projection of this affine intersection onto the arbitrary $z$ directions to be onto. Equivalently choose a linear shear $b'=b-Sz$ with $L_BS+L_Z=0$. In a primitive wall row the $z$ coefficient is zero, so that row gives $\ell_i(b'+Sz)=\ell_i(b')$ for each active primitive form. The transformation fixes the active forms also when their normals are linearly dependent. Localize away from inactive walls, where those primitive factors are smooth.

Transfer primitive derivatives before the shear as in UC162. The shear has unit Jacobian for the $b$ integration. The resolved chart in $b'$ now has passive $z$ variables. All the vertical exponents are those computed in Section 2. Every fixed-order $z$ derivative differentiates the resulting smooth coefficient and test tangentially to the resolved faces. Apply the same estimates to that finite list of derivatives, then pair with the arbitrary compact $z$ distribution. This yields the strong joint remainder and coefficient estimates on its fixed negative-Sobolev stage. A finite compact partition of unity joins the charts. A qualifying tuple retains its independent hidden lists and the chosen joint lift after contraction. Removing rows and shrinking supports preserve the projection condition for each intermediate term. All legal parenthesizations then agree by the same actual identities and rapid congruence. A parameter substitution that lowers rank still acts on the retained families. For the mixed finite readout check the projection condition on the new chart.

## 5. Two controls using shared hidden variables

On a compact support choose $\chi=1$ near the origin and take

$$
g(v,w)=\chi(v,w)|v|\,|w|^{1/2}|v-w|^{-1/2}.
\tag{UC165.3}
$$

The three individual line margins are $2,3/2,1/2$, and the common intersection margin is $3$. Use two slope slots each at $0,v,w$ with this coefficient, and the fixed labelled contractions at differences $v,w,v-w$, in that order. Each slope contraction gives minus the normalized Gaussian $\kappa_\epsilon$. The first two Gaussian factors already localize both variables. In joint tests, rescale $v=\epsilon u,w=\epsilon t$. The primitive contributes power one, the two hidden measures power two, and the first two edges lose power two. Thus the intermediate term is $O(\epsilon)$ on every bounded compact test set and its finite coefficient is zero. The next edge consumes the last two slots, and its signed finite scalar is $-C$ where

$$
C=(2\pi)^{-3/2}\int_{\mathbb R^2}
   |u|\,|t|^{1/2}|u-t|^{-1/2}
   \exp\!\bigl(-(u^2+t^2+(u-t)^2)/2\bigr)\,du\,dt
   \;>\;0 .
\tag{UC165.4}
$$

The angular singularity on the diagonal has order $-1/2$ and the quadratic form is positive definite. The cutoff error is rapid because the first two edges already give Gaussian decay off a neighborhood of zero. These three primitive lines are distinct in a two-dimensional hidden block, including the non-coordinate wall $v-w=0$.

Add now a single slope at $a-z$, one extra slope at $v$, and an arbitrary compact distribution $T(z)$ in the separate $z$ block. Insert the slope contraction at $a-z-v$ before the final $v-w$ contraction. All physical pair differences and primitive forms are independent of $z$ after the common shear $a'=a-z$. Choose a motion chart and cutoffs covering the collision above the support of $T$, taking the parameter cutoff to be one there. Pair the last scalar channel with a compact parameter test $\psi(a)$. The extra edge replaces $\psi$ by $(\kappa_\epsilon*\psi)(z+v)$ after the $a$ integration. After the same rescaling this factor tends to $\psi(z)$ in every finite smooth order on the support of $T$. The Gaussian integrability of all moments in (UC165.4) makes this convergence uniform there, by the smooth test derivative bounds, including a bound proportional to $\epsilon(1+|u|)$ for the replacement error. The intermediate three-edge term remains $O(\epsilon)$ in bounded joint tests, with the derivatives in $z$ bounded by the same argument. The final four-edge term has sign plus and finite coefficient $CT$ in the parameter. Thus a nonzero arbitrary compact distribution interacts with a genuinely correlated cusp under the same rapid relation.

Finally set each of the three powers in (UC165.3) to $-3/4$. Each line separately has margin $1/4$, but the common intersection has margin $-1/4$. On an open angular sector away from all three lines the radial integral is bounded below by a positive multiple of the divergent integral of $r^{-5/4}$ near zero. Taking all powers $-2/3$ gives a logarithmic divergence at the zero margin. A smooth positive-regulator Gaussian cannot make either primitive locally integrable, since it is positive near the intersection for each fixed positive regulator. These are failures of ordinary density pairing with these primitives. A separately specified extension or renormalization of such primitives is outside this theorem.
