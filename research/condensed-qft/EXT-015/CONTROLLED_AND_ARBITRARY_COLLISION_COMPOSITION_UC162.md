# EXT-015 follow-on / UC162 — mixing controlled power densities with arbitrary hidden distributions

**Theorem.** In an affine Gaussian/Wick history, allow arbitrary fixed-order compact distribution coefficients in one independent list of hidden variables and the controlled power/logarithmic densities of UC159 in another. Include the active primitive density walls with the active scalar heat walls when testing projection onto the arbitrary variables. If the intersection projects onto those variables, the history has a strong joint finite readout on the original uniform rapid quotient. The actual quantum operations compose on qualifying finite tuples. The criterion allows some stationary collisions coupled to an arbitrary distribution, even when projection onto all hidden variables fails.

| Frozen input | Exact Git blob |
| --- | --- |
| [108 actual families and rapid relation](MIXED_R1_NORMAL_PROFILE_PUSHDOWN_108.md) | 587c15fd6e24f6e6b14de574ff878221cdbd5cb6 |
| [111 actual signed kernel identities](RENORMALIZED_QUANTUM_STRUCTURE_111.md) | b7b1e5f970904d6e7de065a4fedd382e212a3022 |
| [126 actual parameter rows](COMBINED_PARAMETER_LIQUID_REALIZATION_126.md) | 5b05c6147d237ca1d22e4dcbce9262b0f038c163 |
| [UC147 independent-variable estimate](SCALAR_OVERLAP_QUANTUM_COMPOSITION_UC147.md) | 3146b429b34d3193ca74c725f2874e9d6fb71d6b |
| [UC153 affine scalar geometry](AFFINE_COLLISION_QUANTUM_COMPOSITION_UC153.md) | e3049a317de7fcb8aeacb605c086fbde93fd2e60 |
| [UC156 arbitrary distribution projection criterion](MIXED_COLLISION_TRANSVERSALITY_UC156.md) | b1669a940c91e44390ba23c37016cb5cdcb3284e |
| [UC159 controlled primitive integrability](STATIONARY_POWER_COLLISION_COMPOSITION_UC159.md) | feb8fc09da87bb2d1a9cfcb4ef329839fea72375 |

## 1. Exact coefficient domain and condition

Use the original real liquid site and affine histories. Use $z$ for the independent hidden variables carrying a compact arbitrary distribution $T$, and $v_i$ for the independent variables carrying the controlled densities $S_i$ of UC159. These lists are independent of the ordinary integrated variables $y$. Take $T$ in a fixed compact negative-Sobolev stage, of arbitrary finite order. Allow completed projective coefficient tensors of this stage with the fixed scalar heat stage and fixed compact smooth coefficients in the primitives of the $S_i$. The coefficients of the primitive powers, their centers, and their finite derivative orders are as in UC159.1. Scalar amplitudes and affine graph maps may depend on $(a,y,z,v)$, where $a$ is the parameter. Pair a fixed finite physical jet of the actual distribution in the slots through the affine graph. At positive regulator this uses smooth multipliers and the independent hidden product of $T$ with the $S_i$. Take image equality and the original rapid subobject, with the actual compact parameter rows of 126.

Set $b=(a,y,v)$ and let $Z$ denote the translation vector space of the arbitrary variables $z$. At a point of the fixed source support, take the scalar heat walls through that point and the primitive walls $v_i=t_i$ through it. Include every edge wall needed for the operation under consideration. Their common intersection, translated about the point, is

$$
L_B b+L_Z z=0 .
\tag{UC162.1}
$$

Ask that its projection onto $Z$ be onto. Equivalently the image of $L_Z$ is contained in that of $L_B$. This is a condition on the whole finite source construction, both its coefficient geometry and the requested edges. Smaller active sublists satisfy the same condition. Require it locally at every source point being tested. No such condition is required on the controlled variables alone.

## 2. Joint readout with passive arbitrary variables

Near a point satisfying (UC162.1), choose a linear map $S:Z\to B$ with $L_BS+L_Z=0$. The shear $b'=b-Sz$ preserves the $b$ density and keeps $z$ fixed. Shrink to a fixed compact patch avoiding all inactive walls. Every active scalar wall is now independent of $z$. Every active primitive equation is among the rows of (UC162.1). Since its $L_Z$ component is zero and its $L_B$ component is the corresponding coordinate of $v$, the shear has zero component in that active $v_i$ direction. Thus the active primitive powers and logarithms are unchanged in those coordinates. Inactive primitive factors are smooth on this patch.

Before any shear, transfer the fixed distributional derivatives of the controlled primitives onto the full smooth positive-regulator amplitude and test in their $v$ variables, each independent of $z$ as a differentiation variable. The scalar derivatives remain horizontal stages, as in UC159. Their support cutoffs and the substituted physical tests are smooth on the unregulated source. Now perform the shear in the joint test pairing, integrating the $b$ variables. The full density has determinant one under the affine coordinate change. The pairing with $T(z)$ can remain outside this integral. This change of variables is made after inserting a smooth test of both the parameter and output variables; it does not specialize a finite coefficient to a parameter point.

On the shrunk patch the mixed resolution is a product of the UC159 resolution in $b'$ and the passive $z$ variables. Integrate in $b'$ using the full density of UC159, Section 3. The vertical primitive weights have the same strictly positive margins on every face over positive regulator, since the active normals were fixed. The result is a scalar power/logarithmic expansion with smooth coefficients in $z$. Each fixed $z$ derivative is tangential to the resolved faces in the sheared coordinates. The same proof therefore bounds any finite list of coefficient and remainder derivatives in $z$ by finite source and test seminorms. Fixed compact localization gives a finite partition of unity, and finite unions of the resulting index sets still have the declared bounds. Pair the coefficients and remainders with $T$ in its fixed finite order. This supplies the strong joint expansion on bounded compact tests. The estimates are multilinear and pass to the completed source tensors. The finite readout is intrinsic by uniqueness, and rapid actual changes have zero coefficients by the fixed-order joint test estimates in UC156.

The local shear leaves the arbitrary variables passive in the resolved calculation. It can mix other integrated or parameter coordinates with them. No distribution is pulled back to its own support, and no integrability condition is imposed on the arbitrary coefficient beyond its fixed compact distribution order.

## 3. Actual products and their legal groupings

Products use independent hidden lists, including the exterior tensor of the arbitrary compact distributions. The fixed Sobolev estimate of UC147.2 supplies a fixed-order stage for an exterior tensor. The controlled primitive lists combine as in UC159. Pull back the scalar amplitudes to the common affine arrangement. Successive contractions are the Gaussian/Wick multipliers of actual positive families followed by proper slot forgetting; after the finite physical-jet distribution rule they multiply scalar coefficients by derivatives of the actual kernel at affine differences. The hidden source lists may be retained after forgetting a physical slot. All these coefficient operations are continuous on fixed stages. Parameter derivatives use the finite chain rule for the affine graph. The whole-family rapid relation is preserved by the actual multiplier, exterior Sobolev and compact projection estimates of UC153 and UC159; this argument works on whole differences rather than separate primitive factors.

For a qualifying finite tuple require a common collection of lifts and check every subtuple on its own support with the original coefficient walls, the active controlled density walls, and the walls of every possible pair difference of its original slots. Keep these lifts through intermediate products and contraction terms. Removing walls or shrinking the support preserves the rank condition. Thus the proofs of Section 2 apply to each intermediate term. The graded quantum identities and associativity of the Wick transport follow from the same positive family identities as UC153 and UC159, with the original weights and uniform rapid quotient. This gives agreement for every parenthesization of a qualifying tuple, not unrestricted multiplication on the union of coefficient images. The test may be made on any fixed finite lift giving the actual family, and eligible equal representatives give equal evaluated operations. Raw affine parameter substitutions preserve the algebraic family formula. For finite readout check the projection again after a rank-lowering substitution.

## 4. An actual coupled test

Take one arbitrary compact distribution $T(z)$ at center $a-z$, one controlled cusp density $\chi(v)|v|$ at center $v$, and a stationary center zero. Use a bounded motion chart with compact tests and choose the cutoffs equal to one near the supports in question. Include the primitive wall $v=0$ and the three possible pair walls $v=0$, $a-z=0$ and $a-z-v=0$. At their common intersection the equations are solved by $a=z$ and $v=0$, so projection onto $z$ is onto. The same is true for every active sublist and each subtuple, since that particular affine shear trivializes all the walls at once. The earlier universal test over both hidden variables $(z,v)$ fails at $v=0$.

Use the slope channels with one cross Gaussian at $a-z-v$ and either one or two at $v$. The signed Wick factors are $(-1)^{1+m}$ for $m=1,2$ respectively, since each slope contraction gives minus the normalized Gaussian. In a fixed matching there is enough arity by taking one slope at the moving center, three at the cusp center and two at the stationary center. For the first two contractions, test the remaining two slope slots by functions of unit slope on their compact supports. Pair the scalar coefficient against $\psi(a)$. Up to the known sign, the exact resulting expression is

$$
\left\langle T(z),\int
   \chi(v)|v|\,\kappa_\epsilon(v)^m
    (\kappa_\epsilon * \psi)(z+v)\,dv\right\rangle .
\tag{UC162.2}
$$

A parameter cutoff is absorbed into the compact joint test. For $m=1$ this is of order $\epsilon$ and has zero finite coefficient. For $m=2$ the limit of the inner test, at every fixed smooth derivative order in $z$, is $\psi(z)/(2\pi)$. Indeed $v=\epsilon u$ gives a Gaussian with finite absolute first moment, and convolution tends to the original test uniformly with each finite derivative. With the slope sign, the joint finite coefficient of the final contraction is therefore $-T/(2\pi)$ for that fixed matching. This is nonzero for any nonzero $T$. The statement includes arbitrary compact $T$, not merely a smooth function or a finite jet at a point. It also depends on the controlled cusp; replacing the cusp by an arbitrary distribution with the motion pinned in that direction would lose the universal guarantee of UC156.

The result combines the two known coefficient mechanisms in one operation domain. A remaining question is how far the vertical bound can be generalized to correlated fixed singular densities on non-coordinate affine arrangements. It is separate from enlarging the class of arbitrary distributions once the mixed projection test fails.
