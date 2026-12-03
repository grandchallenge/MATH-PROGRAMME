# EXT-015 follow-on / UC177 — curved and factored collisions over arbitrary hidden variables

**Theorem.** In the one-dimensional Gaussian/Wick model, suppose a finite source history has fixed analytic slot maps and a clean family of smooth relative hypersurfaces containing all primitive walls and all factors of its edge differences. Each edge difference may contain several factors or repeated factors. For the qualifying tuples defined below, there is a strong joint power/logarithmic readout with arbitrary compact hidden distributions. The original whole-family rapid relation is a congruence and the actual quantum product and successive Wick contractions compose. A curved example has a finite coefficient that detects its quadratic term, and a product edge with repeated vanishing has a nonzero finite coefficient after a second contraction.

## 1. Actual sources and hypotheses

Use the real liquid parameter rows of 126 and the fixed compact source stages of UC165, UC168 and UC171. The ordinary coordinates $b=(a,y,v)$ comprise the parameter, ordinary integration variables and controlled primitive variables. The independent arbitrary block carries a compact distribution $T(z)$ in a fixed negative-Sobolev stage. In the controlled variables take the fixed UC165 primitive powers and integer log degrees with their strict margins, smooth compact cutoffs and fixed finite distributional derivatives. Use finite slot jets and real-analytic slot maps to a common physical open of the line. Scalar amplitudes are generated from smooth compact coefficients up to regulator zero, fixed rational regulator powers and integer log powers, and the actual Gaussian or Wick edge factors and their derivatives. Use finite sums and completed projective coefficient stages. A previously given scalar tower can enter when its pullback to the charts constructed below has the prescribed b-maps of UC171.

On each compact source patch take a finite list of real-analytic functions $\ell_i(b,z)$. Each zero hypersurface $H_i$ has nonvanishing ordinary differential $d_b\ell_i$ on its zeros. The list includes all primitive walls. Each nonempty intersection in the list is a real-analytic submanifold, submersive over $z$, with tangent space equal to the intersection of the individual tangent spaces. Work on patches of fixed intersection dimension, with duplicate centers identified. These are conditions on the combined list. Each edge difference $L_e$ is identically zero, a local unit, or has a factorization

$$
L_e=U_e\prod_i\ell_i^{m_{ei}},
\qquad U_e\text{ a nonvanishing analytic function},\qquad m_{ei}\in\mathbb N_0 .
\tag{UC177.1}
$$

Apply these conditions to every original pair difference on the support of each qualifying subtuple, including the source edge factors. Retain the history, hidden lists and a common qualifying lift through the intermediate terms. For a single history the geometry can be given for the whole finite edge list. An analytic parameter substitution acts on the retained families, and the readout on the new chart uses the same geometric conditions there.

| Frozen dependency | Exact blob |
| --- | --- |
| [105 compact scalar stages and pushforward estimates](GAUSSIAN_WICK_COLLISION_NORMAL_FORM_105.md) | a8ce66ff0edec33e2aff299550fca2089d671033 |
| [111 actual Wick identities and signs](RENORMALIZED_QUANTUM_STRUCTURE_111.md) | b7b1e5f970904d6e7de065a4fedd382e212a3022 |
| [126 actual rows and uniform rapid relation](COMBINED_PARAMETER_LIQUID_REALIZATION_126.md) | 5b05c6147d237ca1d22e4dcbce9262b0f038c163 |
| [UC147 exterior estimates and weight completion](SCALAR_OVERLAP_QUANTUM_COMPOSITION_UC147.md) | 3146b429b34d3193ca74c725f2874e9d6fb71d6b |
| [UC165 controlled primitive weights](CORRELATED_POWER_COLLISION_COMPOSITION_UC165.md) | 6311f368e4b7e41294c07cc43575924f35c074fd |
| [UC168 analytic scalar and edge constructions](ANALYTIC_COLLISION_QUANTUM_COMPOSITION_UC168.md) | cfdd38db882d56a205e199f31b4e239c17638873 |
| [UC171 relative integration and actual operations](RELATIVE_NONLINEAR_COLLISION_COMPOSITION_UC171.md) | 87d0ac7ced97a98dcaf36ba5d77afd22984bbc78 |
| [UC174 analytic relative coordinate induction](RELATIVE_AFFINE_ARRANGEMENTS_UC174.md) | b08b8d1ebb6fc97a32b0e4be5b536220cb005121 |

## 2. Resolve the ordinary family before adding the regulator

First resolve all walls in the unregulated $(b,z)$ space, including walls that occur only as factors of an edge. Blow up the nonempty clean intersections in inclusion order and cut the hypersurface walls into oriented sides. This is the finite clean-intersection construction. The relative coordinate induction of UC174 applies to this arrangement. Each initial center is submersive over $z$ by hypothesis. Before each blowup, a remaining center is disjoint from the center being blown up or contains it. For a nested pair use the simultaneous analytic product coordinates on the smaller center inside the larger one. Submersivity on the deepest center stratum lets the actual $z$ replace free interior coordinates while holding fixed both centers' equations and existing boundary coordinates. Signed analytic projective charts for the blowup keep $z$ as a coordinate. This preserves the analytic relative product property for the ambient space and every remaining center. The argument uses the clean-intersection relation and the analytic nested-coordinate proof, now with the relative intersection hypotheses in place of the affine rank check. [Kottke, Proposition 3.1 and Theorem 3.2](https://arxiv.org/pdf/1712.03902#page=4)

The resulting ordinary space has relative corner charts $(r,s,z)$, with $r_i\ge0$. The b-maps to the single wall blowups express each pulled-back $|\ell_i|$ as a monomial times a positive unit. Signs are determined on the cut sectors. Signed projective charts and the analytic-division argument of UC174 give analytic units, since each $\ell_i$ is an analytic signed defining function before cutting. The pulled-back ordinary density has monomial Jacobian by the projective blowup formulas. At fixed $z$, every vertical face has strictly positive b-exponent for the full absolute primitive power density including this Jacobian. Indeed a nonpositive exponent on a vertical face would yield divergent mass on a small sector where the other defining functions are nonzero. The blowdown away from the divisors preserves that integral including the Jacobian, contradicting the local primitive integrability from UC165. This test uses the powers without logs and takes the cutoff equal to one on the relevant local patch. Thus it tests the full density before any cutoff zeros. The finite list of log degrees is accommodated by decreasing the strict margins slightly.

Pass to the product with the regulator. Take a finite compactly supported smooth partition of unity in the ordinary resolved space covering the support in $(b,z)$, then pull it back along the regulator projection. Later horizontal charts refine these integrals on each partition piece. The partition acts on smooth tested densities after primitive derivative transfer. It leaves the actual tested family equal to the sum of the pieces for every positive regulator. This is enough to assemble the strong expansions below.

## 3. Principalize the regulator and the factored edges

On each relative chart the positive regulator $\epsilon$ is still a product coordinate. Every pulled-back edge factor has a monomial part in $r$ times a nonvanishing analytic unit. Thus each pulled-back edge ideal is

$$
(\epsilon,L_e)=(\epsilon,r^{\nu_e})
\tag{UC177.2}
$$

for the resulting fixed multi-index $\nu_e$, with unit and identically zero edges handled by their principal ideals. Principalize the product of these ideals in the ordinary chart $(\epsilon,r)$ with its coordinate divisor, independently of $s,z$. Work in the doubled analytic chart and keep the oriented sectors after the modification. The relative mark-one construction of UC168 applies. Its centers lie over zero regulator, since the original ideal is the unit ideal at every positive regulator. It is finite over the compact partition piece. Each individual factor becomes monomial and principal, since a factor of an invertible product is invertible in the local ring and its generator divides a boundary monomial. The ordinary charts times the free $s,z$ give relative charts throughout this step. In particular this operation never principalizes an ideal by modifying the arbitrary distribution variables. [Bierstone–Milman, Theorem 1.3](https://arxiv.org/pdf/math/0702375#page=5)

In each final chart write $\epsilon=qE$ and $L_e=qF$ with one of the scaled coordinates a unit. This is the precise two-regime calculation of UC168. If $E$ is a unit, the normalized argument is smooth. If $F$ is a unit, the Gaussian tails and the corrections to the ordinary Wick value and sign are flat in the vanishing scale ratios. The ordinary Wick parts $|L_e|/2$ and $\mathrm{sgn}(L_e)/2$ are monomial or constant on oriented sides. All fixed $z$ derivatives in these charts are tangential and preserve the fixed orders. Differentiating an actual edge before the resolution also leaves the same list of edge differences, with fixed kernel derivatives and smooth analytic chain coefficients.

The map on each final chart to $(\epsilon,z)$ has a positive unit times a monomial for its regulator and retains $z$ on every stratum. It is a b-fibration by the argument of UC171. Over $\epsilon>0$ only the ordinary resolution remains, a product with the regulator. Generic vertical faces there retain their positive density exponents, including faces over walls that occur only as edge factors. All further exceptional faces lie over regulator zero. Smooth compact partitions and proper blowups give the support condition for pushforward.

## 4. Uniform readout and actual compositions

Insert compact joint tests of the parameter and physical slots. Transfer fixed derivatives of the controlled distributions to the entire smooth positive-regulator integrand in the original independent variables. After the transfer, resolve the undifferentiated primitive weights by Sections 2 and 3. Scalar multipliers and differentiated tests become fixed stages there, with the usual finite horizontal shifts of UC168 for any received tower. Push forward the b-density to $(\epsilon,z)$ and divide by the ordinary target density, exactly as in UC171. The fixed-index estimates give smooth coefficients and remainder bounds in every required fixed order of $z$ derivatives. In each compact piece a finite input seminorm controls each such output seminorm. Summing the finitely many pieces uses a common discrete target index set. Pair with the arbitrary compact distribution only after these bounds, so its fixed Sobolev order costs only finitely many tangential test derivatives. This gives strong expansions in the joint tests, with the multilinear bounds extending to the completed projective stages. [Grieser–Talebi–Vertman, Propositions 2.6 and 2.8](https://www.numdam.org/item/10.5802/jep.198.pdf#page=11)

At positive regulator these are the actual multiplier and compact slot projection of 111, using independent hidden lists in the exterior product. Finite transfer of the physical jets appends differences to the same qualifying source and leaves the source variables available for further operations. The joint bound is therefore available for every actual intermediate term. The fixed-order Sobolev product and the adjoints of the actual multiplication and projection lose at most a fixed regulator power in fixed orders. The finite parameter chain and product rules have the same bounds on compact stages. Applying these estimates to whole-family differences, arbitrary rapid powers absorb every loss. Uniqueness of the expansions on actual joint tests makes the readout intrinsic on the original quotient. The positive-regulator Wick identities and signs descend with weight $n+2k$, giving the same legal regroupings in the formal weight completion.

## 5. A finite coefficient that detects curvature

Use the relative directions of UC171 with analytic $s(z)=2+z$, $|z|<1/10$, and a fixed positive analytic $\beta(z)$. Put the four centers at

$$
0,\qquad u,\qquad v,\qquad s(z)u+3v+\beta(z)u^2
\tag{UC177.3}
$$

and keep a separated output slot at $1+z$. On a sufficiently small compact ordinary patch the six nontrivial collision curves through the origin have the distinct tangent directions of UC171.1, including the coordinate axes. Each curve is smooth. The pairwise distinct ordinary normal directions imply by the analytic implicit function theorem, uniformly on the compact $z$ patch, that any two meet only at the origin. Each intersection of two or more is therefore the origin section, whose tangent space is the joint kernel. This checks the clean hypotheses, and the differences to the retained slot are units by compact separation.

Use the smooth signed coefficient $u\chi(u,v)$ with compact cutoff $\chi=1$ near zero, and the arbitrary hidden distribution $T(z)$. The same slope counts as UC171 allow disjoint labelled pairs at $u,v,u-v,su+3v+\beta u^2$. After the first two the ordinary scale is $(u,v)=\epsilon(x,y)$. The volume supplies two powers and the signed coefficient one. With three pairs the scaling power is zero, and the finite coefficient vanishes by joint parity of $(x,y)$ against the first three even Gaussian factors. The remaining physical tests use their leading values after the slot derivatives. After the fourth pair the overall scaling power is minus one and the would-be pole also vanishes by parity. Put $l=sx+3y$. The first Taylor term of the last scaled Gaussian gives the finite multiplier

$$
-\frac{\beta(z)}{(2\pi)^2}
 \int_{\mathbb R^2} x^3l
 \exp\!\left(-\frac{x^2+y^2+(x-y)^2+l^2}{2}\right)\,dx\,dy .
\tag{UC177.4}
$$

These Taylor statements hold in every fixed smooth $z$ order. Derivatives of the one-dimensional final Gaussian are bounded, and the first three factors dominate the polynomial moments from the Taylor and chain rules. Cutoffs off their plateaus contribute rapid errors. There are four minus signs from the slope pairs, giving the positive prefactor before expanding the last Gaussian.

The precision matrix in (UC177.4) has diagonal entries $2+s^2,11$ and off-diagonal entry $3s-1$. Its determinant is $D=21+2s^2+6s$. For the centered Gaussian with that precision, $\mathrm{Var}(X)=11/D$ and $\mathrm{Cov}(X,l)=(2s+3)/D$. The Gaussian moment rule gives $\mathbb E[X^3l]=3\mathrm{Var}(X)\mathrm{Cov}(X,l)$. Thus the multiplier is

$$
-\frac{33\,\beta(z)(2s(z)+3)}{2\pi D(z)^{5/2}} .
\tag{UC177.5}
$$

The retained output is the pushforward of its product with $T$ under $z\mapsto1+z$. For $\beta=0$ the finite multiplier is zero. For $\beta>0$ the multiplier is nowhere zero on the chart, so this output is nonzero for every nonzero $T$. The two configurations have identical tangent directions. The finite readout distinguishes their quadratic terms.

## 6. A product edge with repeated vanishing

Use two slopes at zero and two at $\lambda(z)u^2v$, where $\lambda(z)=1+z^2$. Add the separated retained slot at $1+z$. Take the compact primitive $\chi(u)\eta(v)|u|^3|v|^3$, with nonnegative smooth cutoffs equal to one near zero, and the same kind of arbitrary $T$. The repeated difference has both coordinate branches, with multiplicities two and one. The axes are a clean relative list, which also contains every primitive wall. All differences to the retained slot are local units on the small compact patch.

Apply one and then two fixed slope contractions across the marked difference. At fixed $v\ne0$, put $u=(\epsilon/(\lambda |v|))^{1/2}x$. The measure and the $u$ power supply $(\epsilon/(\lambda |v|))^2$. The residual $v$ weight is $|v|\eta(v)$. The one-edge precursor is $O(\epsilon)$, including in all fixed smooth $z$ orders before pairing with $T$. After two edges the unsigned finite multiplier is

$$
\frac{1}{4\pi\,\lambda(z)^2}\int_{\mathbb R}|v|\eta(v)\,dv .
\tag{UC177.6}
$$

Indeed the integral in $x$ for two Gaussian factors tends to $\int_{\mathbb R}|x|^3e^{-x^4}\,dx=1/2$. The positive sign comes from the two slope edges. The cutoff and each of its finitely many $z$ derivatives are bounded uniformly after the rescaling, since these derivatives are linear combinations of derivatives of $\chi$ multiplied by powers of its argument. The same bound holds when applying the retained slot test and finite graph derivatives on compact supports. For fixed $v\ne0$ the rescaled cutoff tends to one with its positive order $z$ derivatives tending to zero uniformly on $z$ compacts. The Gaussian moment bound times $|v|\eta(v)$ dominates the entire integral. This supplies convergence in every required $z$ seminorm before pairing with $T$. The resulting retained physical distribution is again nonzero for every nonzero $T$. This control exercises several primitive and edge branches in the same history and a nontrivial multiplicity in the edge ideal.

The construction applies under the combined clean and factorization conditions of Section 1. Singular factors without such a relative presentation, or intersections that change type in the arbitrary variables, require a different argument. The oscillatory crossing of UC171 shows why a rule based only on projection of the collision equations would be insufficient.
