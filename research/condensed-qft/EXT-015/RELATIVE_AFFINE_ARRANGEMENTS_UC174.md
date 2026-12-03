# EXT-015 follow-on / UC174 — relative resolution of locally constant affine arrangements

**Candidate theorem.** In the UC171 operation domain, suppose the physical slot maps on a source patch are affine in the ordinary coordinates, with fixed analytic coefficients in the arbitrary hidden block. If the combined arrangement of their pair differences and the controlled primitive walls has locally constant affine incidence and rank, it has a relative resolution of the kind required by UC171. This gives composition for qualifying finite tuples with kernel-generated scalar amplitudes in any finite ordinary dimension. A received scalar tower can also be used when the constructed resolution has its prescribed b-map to that tower.

## 1. The condition and the clean arrangement

Use the same real liquid site and actual uniform rapid relation as [UC171](RELATIVE_NONLINEAR_COLLISION_COMPOSITION_UC171.md) at corrected proof blob **87d0ac7ced97a98dcaf36ba5d77afd22984bbc78**. Its analytic scalar dependencies are those of [UC168](ANALYTIC_COLLISION_QUANTUM_COMPOSITION_UC168.md), blob **cfdd38db882d56a205e199f31b4e239c17638873**. The arbitrary compact coefficient is $T(z)$ in its fixed compact negative-Sobolev stage. Ordinary coordinates $b$ include the parameter, ordinary integration variables and the controlled primitive variables of UC165.

Take the full finite list of affine equations in $b$ arising from pair differences and primitive forms. On each fixed relatively compact $z$ patch require that the coefficient matrix in $b$ for every sublist has constant rank, and that the solution set of that sublist in the affine $b$ space is either nonempty for all $z$ or empty for all $z$. The latter condition is automatic for concurrent arrangements. A globally identically vanishing difference gives the principal ideal $(\epsilon)$ and a nowhere-vanishing difference is a unit near each compact source point. A nonconstant active form has a relative hyperplane. Restrict source patches to open chart neighborhoods before applying compact support. Two intersections that agree throughout the patch are combined into one center. In particular the test includes the primitive walls even when they are not edge differences.

For a consistent sublist, solve a fixed nonzero rank minor locally over $z$. The remaining rows give analytic linear combinations of the solved rows since the rank and consistency are fixed. The fibers of the intersection thus give an analytic affine subbundle of the $b$ space over $z$. Its tangent space is the simultaneous kernel of the differentials of the defining equations. Take vertical centers given by intersections of primitive walls independent of $\epsilon$, horizontal centers at $\epsilon=0$ given by edge walls, and the full nonempty intersection closure of these centers. The regulator boundary equation is independent of the ordinary equations. All centers are p-submanifolds, with submersive projection to $z$ at every stratum, and their intersections in the total space are clean. All statements are local over the compact test support.

## 2. Relative coordinates through the iterated blowups

Use the inclusion order of the clean-intersection theorem. Kottke's proof shows that the remaining centers at the stage of a blowup are either disjoint from its center or contain it. In the incomparable case their common intersection has been blown up earlier, separating their lifts. For nested centers the ordinary simultaneous product coordinates apply. [Kottke, Proposition 3.1 and Theorem 3.2](https://arxiv.org/pdf/1712.03902#page=4)

The following additional coordinate induction retains the parameter $z$. Before the first blowup the ambient space and each center project submersively to $z$ on every stratum. Suppose these properties hold at an intermediate stage, and a remaining center $D$ meets the next center $C$. Near any point on $C$ use the nested product chart for $C\subset D$. Submersivity of $C$ on the deepest local ambient stratum permits replacing a subset of the free tangential interior coordinates of $C$ by the actual $z$. The implicit function theorem applies with every boundary coordinate and every defining coordinate of both centers held fixed. Consequently this is still a simultaneous product chart. The radial charts of the blowup of $C$ and of the lift of $D$ in these coordinates keep $z$ unchanged. They give submersivity over $z$ on every stratum of both spaces. This also proves the assertion for the ambient chart when no remaining center meets $C$. A disjoint center is unchanged near its lift. Induction gives the required relative coordinate condition at all corners, including those where vertical and horizontal faces meet.

The maps to the original space and to each individually blown-up center are b-maps, by the subcollection factorization in the same clean-intersection theorem. Thus the regulator is a positive boundary monomial times a smooth unit. The absolute primitive forms have the same monomial description, by pulling back the normal radii of their individual wall blowups. For an edge form $L$, pull back the normal radius of its horizontal single-center blowup. Its local generator gives $\epsilon=qE$ and $L=qF$ with one scaled normal coordinate a unit in each radial chart. The same identity holds on overlapping charts, since radii change by positive units. This is the ideal condition of UC171. Positive regulator retains only the vertical blowups, a product with its regulator coordinate. All centers preserve $z$.

Ordinary Jacobians contribute the radial codimension at the corresponding generic face in b-density coordinates. At a vertical face the geometry is the primitive arrangement at positive regulator and is independent of the horizontal blowups there. The full mass weights are precisely bounded below by the strict UC165 margins, with sums across independent blocks. Scalar stages made from the actual kernel factors follow from the two kernel regimes of UC168. For an input scalar amplitude resolved by an intersection-closed subcollection of these centers, the b-map from the same factorization suffices. Other input towers require the prescribed lift as part of the hypotheses. This verifies the conditions of UC171 on retained histories, including each subtuple. At positive regulator and for the negligible-error quotient all composition maps are the ones in UC171.

## 3. Three ordinary hidden coordinates with a changing line invariant

On a small compact interval of $z$ around zero, take the five analytic positions

$$
0,\qquad u,\qquad v,\qquad w,\qquad (\sqrt{2}+z)u+3v+5w .
\tag{UC174.1}
$$

Use the coordinate primitive walls in $u,v,w$, with the exponent of $w=0$ taken as zero. Every rank-detecting minor of every combined subarrangement is affine in $\sqrt{2}+z$ with rational coefficients, because that variable occurs only in the column for $u$. Such a minor either vanishes identically or is nonzero at zero. Shrinking the compact interval keeps all the finitely many nonzero minors nonzero. Consistency holds because the equations are concurrent. On the plane $w=0$ the fourth projective direction selected by the first, second and last position maps varies relative to the axes and the line $u-v=0$. This is a varying arrangement in three ordinary dimensions.

Take $\chi|uv|$ with compact smooth $\chi$ equal to one near zero, and an arbitrary compact $T(z)$. Keep an additional undifferentiated slot at $1+z$. Localize the ordinary support so all its differences from the other positions are nonzero. Use four slopes at zero, two each at $u$ and $v$, and one each at $w$ and the last position in (UC174.1). Run a fixed matching at differences $u,v,w,u-v,(\sqrt{2}+z)u+3v+5w$. Rescale $(u,v,w)=\epsilon(x,y,t)$ after the first three edges. The primitive contributes two powers and volume three. Four contractions give a strong order $\epsilon$ precursor before pairing with $T$. The fifth contraction gives the signed finite multiplier

$$
-\frac{1}{(2\pi)^{5/2}}
\int_{\mathbb R^3}|xy|
 \exp\!\left(-\frac{x^2+y^2+t^2+(x-y)^2+((\sqrt{2}+z)x+3y+5t)^2}{2}\right)
 \,dx\,dy\,dt .
\tag{UC174.2}
$$

It is smooth and strictly negative, with each compact fixed-order $z$ derivative dominated by a polynomial moment of the Gaussian from the first three edges. Cutoff errors are rapid by the same Gaussian. The retained physical slot pushes the product of this multiplier and $T$ along the embedding $z\mapsto1+z$. It is nonzero for every nonzero $T$.

## 4. Boundary of the claim

The rank condition checks the full combined arrangement, so the edge crossing a primitive axis in UC171.5 is excluded exactly by the rank drop of the two forms. General nonlinear arrangements in the ordinary variables, existence of a relative resolution when ranks drop, and necessity of the relative condition require further arguments.
