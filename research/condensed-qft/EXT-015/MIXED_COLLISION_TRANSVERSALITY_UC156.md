# EXT-015 follow-on / UC156 — when a collision can carry a hidden distribution

**Theorem.** Consider a fixed finite affine arrangement for the free-scalar histories of UC153, with a compact distribution coefficient in independent hidden variables. For a universal local joint power/logarithmic readout over arbitrary compact distributions in a neighborhood, the local condition is that every active intersection projects onto the distribution variables. This is sufficient for all admitted scalar densities and finite physical jet orders on that arrangement. Failure at an active intersection gives compact one-slot distribution inputs and a product of the active Gaussian kernels whose joint pairing has a nonzero logarithmic oscillation. For a finite tuple whose combined histories pass the projection test with all required pair walls, the actual Wick products and contractions compose under the original rapid relation.

| Frozen input | Exact Git blob |
| --- | --- |
| [105 scalar pushforward and complete stages](GAUSSIAN_WICK_COLLISION_NORMAL_FORM_105.md) | a8ce66ff0edec33e2aff299550fca2089d671033 |
| [108 fixed-order rapid relation](MIXED_R1_NORMAL_PROFILE_PUSHDOWN_108.md) | 587c15fd6e24f6e6b14de574ff878221cdbd5cb6 |
| [111 actual quantum kernel identities](RENORMALIZED_QUANTUM_STRUCTURE_111.md) | b7b1e5f970904d6e7de065a4fedd382e212a3022 |
| [126 whole-family parameter stages](COMBINED_PARAMETER_LIQUID_REALIZATION_126.md) | 5b05c6147d237ca1d22e4dcbce9262b0f038c163 |
| [UC147 exterior Sobolev estimate](SCALAR_OVERLAP_QUANTUM_COMPOSITION_UC147.md) | 3146b429b34d3193ca74c725f2874e9d6fb71d6b |
| [UC153 affine collision geometry](AFFINE_COLLISION_QUANTUM_COMPOSITION_UC153.md) | e3049a317de7fcb8aeacb605c086fbde93fd2e60 |

## 1. The mixed histories

Use the real liquid site, the one-dimensional Gaussian/Wick model, and the actual uniform fixed-order rapid quotient of 108 and 126. Work in affine parameter charts $A$ with local compact support. Separate the hidden variables into ordinary integration variables $y$ and distribution variables $v$ in an affine coordinate space with translation space $V$. Write $b=(a,y)$ with translation space $B$. All outputs are affine functions $c(a,y,v)$ with values in the independent physical slots on a common compact support. Use a fixed finite multi-index $\beta$ for physical jets.

A source with a fixed compact distribution $T$ in $v$ and a scalar amplitude $f$ has evaluated family

$$
\langle u_\epsilon(a),\phi\rangle
=(-1)^{|\beta|}
\left\langle T(v),\int f(\epsilon,a,y,v)
(\partial_x^\beta\phi)(c(a,y,v))\,dy\right\rangle .
\tag{UC156.1}
$$

The scalar amplitudes are the complete fixed-index power/logarithmic stages on the affine arrangement heat space of UC153. The distribution source is a complete fixed-order Sobolev stage of distributions supported on a fixed compact set. Take completed projective tensors of the scalar and distribution stages, and finite sums. This includes a tensor of separate compact one-slot distributions in independent hidden coordinates, after one finite Sobolev order adjustment. It allows arbitrary compact distributions of fixed order on the given hidden set. Parameter variation of distribution inputs is represented through these completed coefficient stages and genuine lifts; no assertion is made that every smooth distribution-valued map admits such a lift.

At a joint point $z_0=(b_0,v_0)$, the active walls are the affine hyperplanes of the stage passing through that point. Their equations, translated to the origin, are

$$
L(b,v)=L_B b+L_V v=0 .
\tag{UC156.2}
$$

Require that the translation space of their intersection project onto $V$. Equivalently $\mathrm{im}(L_V)\subseteq\mathrm{im}(L_B)$. This condition is checked at every point of the fixed coefficient support. The empty list of active walls satisfies it. Conditions on a smaller subset of the active walls follow by dropping equations. The zero equations and repeated wall labels cause no change in the projection condition. The local analysis uses neighborhoods of the support, where an inactive wall can be avoided by shrinking.

## 2. Sufficiency for strong joint finite evaluation

At a point satisfying the condition, choose a linear solution map $S:V\to B$ such that $L_B S+L_V=0$. In physical coordinates the affine shear taking $(b,v)$ to $(b-S(v-v_0),v)$ has determinant one and makes every active wall equation independent of $v$. It also makes every intersection of such walls independent of $v$. Shrink the patch to avoid the inactive walls and use fixed smooth compact cutoffs. Then the resolved scalar heat space over this patch is the product of the heat resolution in the new $b$ variables and the passive $v$ chart. This follows either directly by iterated blowup of product centers or by the affine lift comparison of UC153. Finite compact covers of the test supports suffice.

Take a joint test $\Phi(a,x)$ and substitute $\partial_x^\beta\Phi(a,c(a,y,v))$ into (UC156.1). Include the sign and the actual density $d\epsilon\,db$ before pushing forward, keeping $v$ passive. Smooth tests have finite seminorm estimates under the fixed affine changes of coordinates and cutoffs. By the scalar regulator pushforward on the resolved heat space in $b$, the integral in the $b$ variables has the full scalar power/logarithmic expansion, with coefficients smooth in $v$. Each fixed derivative in $v$ can be pushed through this scalar calculation because in the new coordinates it is tangential to all the heat faces. Apply the scalar continuity and remainder estimates on a slightly larger fixed compact patch with that finite derivative list. This gives the required derivative bounds on the coefficient and remainder functions in $v$. There is no differentiation of $T$ in this step.

Pair the resulting $v$ coefficients and remainders with $T$ at its fixed finite order. This yields strong distribution-valued expansions on joint $(a,x)$ tests, with uniform seminorm bounds on bounded sets of $T$ and scalar coefficients. The finite seminorm estimates are bilinear and extend over the completed projective tensor stages. Uniqueness follows from actual joint test amplitudes at positive regulator. A whole-family rapid difference pairs in each joint test at every power with one fixed Sobolev order and compact parameter bounds, so has all joint coefficients zero. Thus the readout descends to the original rapid quotient, with no requirement that its finite coefficient be an ordinary function of $a$.

This criterion is local in the source variables rather than a disjoint-support condition. An existential finite lift that meets the criterion suffices. Two qualifying representations of the same actual family give the same coefficients by uniqueness. The criterion is not a rule for declaring equality of labelled histories.

## 3. Legality and coherent composition

At positive regulator the actual products in independent slots use separate hidden lists and $T_1\boxtimes T_2$, with the fixed-order Sobolev estimate of UC147.2. Affine pullback of the scalar amplitudes to a common source and multiplication uses the refined arrangement as in UC153. For a contraction, the derivative of the actual smooth Gaussian/Wick multiplier is evaluated on an affine slot difference. The full finite Leibniz sum introduces finitely many scalar factors and physical derivatives. Proper slot forgetting keeps the hidden variables and their support histories. The kinetic differential changes parity and increases fixed physical derivatives; it introduces no new walls. The same finite positive-regulator estimates hold at all mixed derivatives and in the completed sources. Whole-kernel equality and preservation of arbitrary-power errors at fixed order follow from the compact multiplier and projection estimates and the exterior Sobolev estimate, as in UC153. This gives actual maps on the eligible tuples and cover-local lifts.

For a finite product declare a qualifying lift by using the common original scalar walls and the walls of every possible pair difference of the original slots, with independent hidden distribution lists and the stated projection test on the combined compact support. For intermediate steps use the induced sublists and the same underlying hidden histories. Full-image projection for the combined active equations implies it for any subset. For an intermediate group of factors the unused source and distribution variables in its sublist equations are passive. Projection onto the whole combined distribution space implies projection onto those of the group at every point sampled by the combined lift. To use a local intermediate product without the other factors, require likewise that its own subtuple fulfill the test on its own support; this is included in the definition of qualifying finite tuple. Hence every parenthesization uses legal products and each internal Wick exponential and its inverse stay within the common stage refinements. The normalized actions and Wick identities of 111 and UC153 are equalities of the resulting actual kernels. Thus the products and contractions agree for the permitted regroupings, and the quantum derivation identities descend in the original formal weights. This does not imply eligibility of every pair of mixed sources, or automatic closure under every new input.

Affine parameter maps for which the pulled arrangement still passes the same projection test preserve the readout domain. A surjective affine parameter derivative preserves it, because it leaves the image of the parameter part of $L_B$ unchanged. Rank-lowering specialization can lose it. Pullback of the raw positive families and the rapid estimates still make sense; this is a separate operation from a joint finite coefficient readout.

## 4. Necessity for universal stage readout

Assume the projection in Section 1 fails at an active intersection. Let $E=\mathrm{im}(L_B)$ and let $\Pi$ be the Euclidean orthogonal projection onto $E$ in the space of equations. Choose a coordinate direction $e_j$ in $V$ for which $(1-\Pi)L_Ve_j\ne0$. Set all other $v$ coordinates at their base values by tensoring fixed point masses. In the selected coordinate use the bounded density $\chi(v_j)\cos(\tau\log|v_j|)$ with a compact smooth cutoff equal to one near zero. Each hidden coefficient is separately an allowed compact one-slot distribution. Select a sufficiently small nonzero $\tau$ as below. These inputs form an actual completed tensor stage.

Take the scalar amplitude to be the product of the normalized Gaussian for every active equation times smooth compact cutoffs. These factors are admissible scalar stages by the affine pullback theorem of UC153. One can take physical arity zero for the universal readout test, with the joint test equal to one on the compact parameter projection of the source support. Choose a right inverse $R:E\to B$ of $L_B$ on its image. In translated variables, the shear $b'=b+R\Pi L_Vv$ gives the exact Gaussian exponent

$$
|L_B b'|^2+|(1-\Pi)L_Vv|^2 .
\tag{UC156.3}
$$

Let $r=\mathrm{rank}(L_B)$ and $m$ be the number of active equations counted with multiplicity. Use smooth cutoffs supported inside a small local patch that factor in coordinates of $\ker L_B$, its chosen complement, and the selected $v_j$, and which equal one near the origin in the normalized coordinates. A passive kernel-coordinate cutoff has positive integral. The other hidden coordinate cutoffs equal one on the fixed points. Gaussian tails outside the active cutoffs give a rapid error. Rescaling the $r$ active $b'$ coordinates and the selected $v_j$ by $\epsilon$ gives the actual joint pairing

$$
C\epsilon^{r+1-m}
\,\mathrm{Re}\bigl(e^{i\tau\log\epsilon}M(\tau)\bigr)
+\text{rapid},
\qquad
M(\tau)=\int_{\mathbb R} e^{-D u^2/2}|u|^{i\tau}\,du ,
\tag{UC156.4}
$$

where $C>0$ includes fixed Gaussian constants and the passive integral, and $D=|(1-\Pi)L_Ve_j|^2>0$. By dominated convergence $M(\tau)\to \sqrt{2\pi/D}$ as $\tau\to0$. Thus $M(\tau)$ is nonzero for sufficiently small nonzero $\tau$. There are sequences tending to regulator zero that give different limits for (UC156.4) divided by $\epsilon^{r+1-m}$. A bounded function with a discrete bounded-below real power/logarithmic expansion using nonnegative integer log degrees has a limit. Indeed every nonzero term with exponent less than zero or with exponent zero and positive log degree violates boundedness, so the only possible leading nonvanishing term at order zero is constant. Dividing by a fixed regulator power preserves the proposed class. The rescaled pairing therefore cannot have such an expansion, and a rapid correction leaves the contradiction intact.

This counterexample proves sharpness for the universal local assertion over all distributions and scalar Gaussian amplitudes on the arrangement. The test can be made in arbitrarily small compact neighborhoods around the failed active intersection. The negative conclusion is existential in the compact supports and distribution orders. It makes no assertion for a prior support confined to a smaller set. It does not rule out particular coefficients on such an arrangement, such as the smooth scalar sector of UC153.

## 5. A positive transverse case and its failing specialization

For any fixed compact distribution $T$, the coefficient $\langle T(v),\kappa_\epsilon(a-v)\rangle$ has joint finite term $T(a)$ in the motion parameter. Testing against $\psi(a)$ moves the inner factor to the convolution of $\psi$ with the Gaussian. In coordinates $a=v+\epsilon u$, Taylor remainder estimates hold in every fixed derivative order of the compact test before pairing with $T$. This verifies the strong estimate without requiring a value of $T$ at an individual center. More fixed Gaussian factors in the same difference give the expected Laurent shifts and even derivative terms. At fixed $a=0$ use $T(v)=\chi(v)\cos(\tau\log|v|)$ as in Section 4. The original transverse wall becomes the stationary wall $v=0$, and the actual contraction oscillates with no finite real power/logarithmic coefficient. This is the smallest instance of the same rank test and isolates why retaining a genuine motion direction helps.

The rank condition is uniform over the whole hidden distribution class. A coefficient with a controlled expansion transverse to the failed intersection may satisfy a different finite-readout theorem. The universal Gaussian obstruction requires an explicit change of coefficient hypotheses or readout contract before such an enlargement can be proved.
