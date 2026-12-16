# EXT-015 follow-on / UC307 — what must change to compose the earlier families?

**Candidate theorem (ZFC).** For the free scalar on a line, independent composition of all earlier ordinary families with stationary point inputs forces a strictly larger **family of scalars** than in the completed UC285 model. It is nevertheless possible to keep its **entire liquid object at a parameter point**. There is a largest differential subfamily of the ordinary moderate graph quotient with that point object. It contains the earlier real families and the completed families faithfully, with the original joint error rule, and carries the quantum operations at every weight.

This is a comparison of actual physical cochains. The necessity statement already uses one ordinary parameter, a single occupied interval and two weight-one inputs. Its scalar discrepancy survives in the ambient quantum cohomology when viewed as a scalar on its own. The full Wick product in this example is exact.

## 1. Categories and meaning of extension

Use real liquid modules at fixed $0<p\le1$. For an open $U$ of the physical line and ordinary finite-dimensional parameter charts $M$, let $H(M;U)$ denote the compact moderate physical graph of [UC228](GAUSSIAN_TESTED_QUANTUM_ALGEBRA_UC228.md) modulo the **unsmoothed** relation of [UC234](BOUNDED_GAUSSIAN_OBSERVATION_TOWER_UC234.md). Use the ordinary smooth rows, separately by arity and label, and sheafify on parameter opens. A representative has a common compact physical support locally in parameters. Each mixed parameter and regulator derivative has a fixed finite negative Sobolev order and polynomial regulator loss on compact patches. Uniform rapidness requires one finite order per mixed derivative working for every decay power. Use the underlined complete graph stages with continuous witnesses on profinite tests, their filtered unions, and the liquid quotient. Work weightwise before taking the split product for $w=n+2j$ at $\hbar^j$.

Write $C(M;U)\subset H(M;U)$ for the completed [UC285](FACTORIZED_WHOLE_HISTORY_QUANTUM_ALGEBRA_UC285.md) image, equivalently UC294 by [UC298](COMPLETED_FACTORIZED_AFFINE_HISTORY_EQUIVALENCE_UC298.md), with the ordinary compatible rows of 126. A point below is a **parameter point** $M=*$, leaving the liquid coefficient axis intact. Physical point sources such as $\delta_0$ are a different notion. An extension here is a subobject of $H$ with its actual equality and operations. On the ordinary charts and common represented covers of [UC304](POLYNOMIAL_BAND_HISTORY_CRITERION_UC304.md), the polynomial band test characterizes $C$. We will need its necessity only at arity zero. Independent exterior product keeps the slots separate even on overlapping physical supports. It does not identify two source coordinates by a singular restriction.

## 2. An earlier one-slot input

Take $0$ in the physical interval, a compactly supported smooth cutoff $0\le\sigma\le1$ equal to one near zero, and a second compact patch at positive distance from its support. Use the disjoint parameter bumps $\beta_m$, hidden bumps $\zeta_m,\eta_m$ in the second patch and scalar bump $b$ of [UC301](REGULATOR_DERIVATIVE_FAMILY_OBSTRUCTION_UC301.md) §2. Specifically, $a_m=2^{-m}$, $r_m=r_*2^{-m^2}$ with $0<r_*<1/4$, $\lambda_m=r_m^m$ and

$$
 b_m(\epsilon)=b((\epsilon-r_m)/r_m^2).
$$

Here $b$ is supported in $(-1/8,1/8)$ and agrees with $\exp$ near zero. $\beta_m(a_m)=1$, its support lies in $|a-a_m|<a_m/8$, and its derivative of order $j$ costs $O_j(a_m^{-j})$. The $\zeta_m$ have disjoint supports of width comparable to $a_m$, the same derivative costs and plateaus containing the supports of smooth nonnegative unit-integral $\eta_m$ with derivative costs $O_j(a_m^{-1-j})$.

Use one retained even coordinate $x$ and one forgotten coordinate $z$. Multiply the following actual R1 coefficient by the following fixed scalar and forget $z$.

$$
 \begin{aligned}
 T_a(x,z)&=\sigma(x)\sum_m\beta_m(a)\lambda_m^{-1}\eta_m(z)\cos(x/r_m),\\
 f_\epsilon(x,z)&=\sum_m\lambda_m b_m(\epsilon)\zeta_m(z),\\
 u_{a,\epsilon}(x)&=\sigma(x)\sum_m\beta_m(a)b_m(\epsilon)\cos(x/r_m).
 \end{aligned}
 \tag{UC307.1}
$$

Insert compact cutoffs equal to one on the indicated supports in the scalar. The third line follows from disjointness and unit integrals.

**Admission to the earlier rule.** Use [108 §8](MIXED_R1_NORMAL_PROFILE_PUSHDOWN_108.md), [117 §7](R1_WICK_DRESSED_QUANTUM_COMPARISON_117.md) and [123 §2](RETAINED_FAMILY_DIFFERENTIABLE_LIQUID_AUDIT_123.md), with the distinction between evaluated jets and raw coefficient bounds in 138 §5, UC055 and UC301. Each parameter and each of its jets has a witness in the same compact, empty-wavefront, identity-partition coefficient stage. At most one term is active at a given parameter. The bare witnesses need not be locally bounded there. The scalar sum is flat at zero with every spatial and regulator derivative by the estimate $\lambda_m r_m^{-2k}a_m^{-j}$ for fixed orders $k,j$, as in UC301. It gives one fixed heat stage.

On the evaluated support $\epsilon\asymp r_m$. Both before and after projection the factors $\lambda_m$ cancel. Each requested parameter, spatial and regulator derivative costs a finite product of powers of $a_m^{-1},r_m^{-1},r_m^{-2}$. This gives the polynomial bounds for each prescribed smooth seminorm and hence every requested fixed-cone and finite Sobolev estimate. One extra regulator loss makes the small-regulator tails uniformly small in the corresponding bounded norms. On regulator compacts away from zero all formulas are locally finite and smooth, including near parameter zero. Thus the evaluated jets are genuine compatible derivatives with the required continuity.

There is a crucial change from the relative oscillations in UC301. On these **separated** two patches, differentiation in $x$ costs no additional regulator powers on any fixed admissible scalar stage. Indeed the only two-vertex collision centre is absent, so [105](GAUSSIAN_WICK_COLLISION_NORMAL_FORM_105.md) restricts to the ordinary regulator face with tangential coordinate $x$. All its tangential derivatives have the same lower index bound, with a fixed slack absorbing logs. The same holds on the projected one-vertex patch. Consequently for any prescribed mixed jet, testing against bounded smooth tests and such scalar multipliers, integration by parts $N$ times in $x$ gains $r_m^N$ against a polynomial loss independent of $N$. The integrals in $z$ cost only the fixed jet losses. This proves rapidness of all fixed-test expansions uniformly, also before forgetting. There is no collision profile on these patches. The two-vertex diagonal is missed with all its jets. This verifies the old scalar controls without assuming a uniform lift of $T_a$. The contact probe below introduces a new independent singular input outside this fixed-test estimate.

At every fixed $a$ all parameter jets of $u$ eventually vanish in $\epsilon$, including at $a=0$. This says nothing yet about the joint quotient.

## 3. The forced scalar and the boundary check

Contract $u$ with the independent stationary odd $\delta_0$ using $\Delta$, with its fixed labelled sign, or with the even $\partial_x^2\delta_0$ using $B$. Both stationary inputs belong to R1 on a single slot. Since $P_\epsilon''=\kappa_\epsilon$ the common unsigned scalar is

$$
 c(a,\epsilon)=\int u_{a,\epsilon}(x)\kappa_\epsilon(x)\,dx .
 \tag{UC307.2}
$$

No product of singular distributions in a shared coordinate is used. At $a=a_m$ the normalized Gaussian transform gives

$$
 c(a_m,\epsilon)=b_m(\epsilon)
 \left(\exp(-\epsilon^2/(2r_m^2))+E_m(\epsilon)\right).
$$

The cutoff error and each fixed number of its regulator derivatives are smaller than every power of $r_m$ on the pulse. Indeed $\sigma-1$ vanishes on a fixed neighborhood of zero and each such Gaussian derivative has a polynomial loss times a Gaussian tail there. In particular, for each fixed integer $k\ge0$,

$$
 r_m^k\partial_\epsilon^k c(a_m,r_m)
 =r_m^{-k}\big(e^{-1/2}+O_k(r_m)\big).
 \tag{UC307.3}
$$

All derivatives on $b_m$ give the leading term, and each derivative on the transform instead costs only $r_m^{-1}$ in place of $r_m^{-2}$. In particular the pulse height tends to $e^{-1/2}$, about $0.607$, although every fixed-parameter germ in the regulator is zero.

For a concrete control let $\sigma=1$ on $[-h,h]$. Once $6r_m\le h$, the error in the height is at most $2e^{-18}/(6\sqrt{2\pi})$ by the Gaussian tail integral. Thus three consecutive sufficiently late widths and matching parameters give a three-by-three matrix with diagonal entries rounding to $0.607$ and off-diagonal entries exactly zero by disjointness.

By UC301.2 at arity zero, a member of $C$ near $a=0$ has a representative bounded after these normalized derivatives by $C_k\epsilon^{-A}$ with a **single** $A$ for all $k$. A joint rapid correction changes the left side of (UC307.3) by less than every power for each fixed $k$. Choosing $k>A$ excludes all such representatives. In particular $c$ is jointly nonzero. Transposition shows that a joint rapid change to $u$ cannot cause this effect: the Gaussian and each of its prescribed jets have only polynomial cost in any fixed compact test norm. Thus any extension admitting the earlier families, the independent stationary inputs and these actual contractions must enlarge the ordinary scalar family. Equivalently the weight-two Wick product minus its exterior term forces $\hbar c$.

There is also a derived check in $H$. By [111](RENORMALIZED_QUANTUM_STRUCTURE_111.md), $W=\exp(\hbar B)$ transports $d$ to $Q=d+\hbar\Delta$. Inverse Wick transport followed by arity-zero projection kills boundaries for $Q$, fixes scalars and takes completed cochains into completed scalars. Therefore $\hbar c$ alone cannot be represented by a completed cochain even after a quantum boundary adjustment. The **whole** Wick product with $\partial_x^2\delta_0$ is exact since that entry is $Q$ of the odd $\delta_0$, $u$ is closed, and $Q$ is a derivation for the Wick product. The scalar and the exterior term must be distinguished.

## 4. A sufficient enlargement with unchanged point object

For every coordinate jet at a parameter point there is a liquid morphism $J_{a,\alpha}:H(M;U)\to H(*;U)$, obtained by taking $\partial_a^\alpha$ and evaluating at $a$. On compact chart stages this is continuous by the mixed sup bounds. On the quotient it is defined because uniform rapid estimates imply the corresponding point estimates. It is local at $a$, so the map extends over parameter sheafification. Put

$$
 E(M;U)=
 \bigcap_{a,\alpha}
 \ker\left(H(M;U)\xrightarrow{J_{a,\alpha}}H(*;U)
                  \longrightarrow H(*;U)/C(*;U)\right).
 \tag{UC307.4}
$$

Take all finite orders including zero, in local coordinates. This intersection is in the liquid heart. It imposes membership of the individual **liquid** jet maps in the completed point object. It does not quotient by their common kernel. No simultaneous choice of point lifts or point detection of liquid morphisms is needed.

In particular the construction never declares two families equal because all their point jets agree. The chain rule makes the condition chart independent, stable under smooth parameter pullback and local on opens. Compatible local sections glue in $H$ and the tests at each point can be checked in a single neighborhood. Multiplication by a smooth parameter function preserves the condition by Leibniz, and differentiation preserves it by shifting the jet. Here the smooth module action is for ordinary smooth functions of the parameter. These are the genuine module sheaf and flat connection induced by the moderate graph stages. At $M=*$ the order-zero map is the identity, so $E(*;U)=C(*;U)$ as liquid objects. Any differential subfamily of $H$ stable under restrictions and pullback to points and with that point object factors through (UC307.4), since each of its jets factors through $C(*;U)$. This proves maximality in the stated category.

Every completed ordinary row belongs by evaluating a row of sufficiently high finite order from [126](COMBINED_PARAMETER_LIQUID_REALIZATION_126.md), with its actual coefficient witnesses. On the real coefficient singleton, every earlier family of 123 maps into $E$: the moderate estimates give the ambient mixed rows, and each ordinary jet at each point has an original point representative by the derivative and point rules of 117 and 123. This is one original mixed factor in UC285. For the real axis, continuity of the evaluated parameter derivatives in each required weaker graph norm follows by integrating the next derivative locally, enlarging the finite order and polynomial loss for that request. On compact regulator subintervals the same argument works without the weights. These are precisely the continuous compatible rows for the ambient graph. The real family map is injective because its kernel is the same locally uniform rapid relation. To check this through a liquid quotient at the singleton, a lift of an error on a nonempty coefficient cover restricts along a point of the cover. The parameter assertion is local and passes to sheafification. This comparison does not assume a liquid realization of all of 123 on arbitrary profinite tests.

Here are the closure checks. In $H$, external tensoring of independent compact distributions is continuous into a common finite weaker order by the product Sobolev estimate. A prescribed derivative uses a finite Leibniz sum. Products of the separate polynomial bounds are polynomial, and one rapid factor absorbs the finite loss of all others with a fixed testing order per row. Multiplication by either smooth regulated edge, distributional differentiation and compact slot projection have the same property by transposition: a fixed test request uses finitely many test derivatives, with polynomial regulator losses from the edge jets. Thus these operations pass to the actual joint quotient, including on represented covers, by right exactness of the liquid tensor and local descent. No Gaussian smoothing enters its equality rule. The same estimates handle compact physical cutoffs and extension from an included open.

Each linear operation commutes with $J_{a,\alpha}$ when independent of the parameter. Each jet of an independent bilinear operation is the finite sum on the two input jets with the Leibniz coefficients. Those point operations land in $C(*;U)$ by UC285, as morphisms in the liquid category. Hence the maps on $H$ restrict through the kernel intersection. The free differential, both contractions, all finite Wick operations and their signed identities now restrict from the actual moderate graph. Indeed the identities of 111 use only independent pair operations, graded signs and distributional integration by parts with $P_\epsilon''=\kappa_\epsilon$, valid on compact distributions for each positive regulator. In particular $Q^2=0$, and Wick transport gives an associative unital product with $Q$ a derivation. The disjoint products are its separated restrictions. At each total weight there are only finitely many contributing arities and pairs, giving compatible split weight completion.

The stationary unit is unchanged. At positive parameter dimension the scalar class (UC307.2) lies in $E$ and every one of its point jets is zero. This checks directly that changing the *admission* test has preserved the *joint* equality rule. An unrestricted scalar such as $\sin(1/\epsilon)$ at a parameter point is still excluded: normalized derivatives of order $k$ have leading size $\epsilon^{-k}$ along suitable sequences, whereas the completed point requires one power for all $k$. Thus the point condition has content.

## 5. Scope

This answers a closure question for ordinary families in an ambient graph with its specified error relation. It gives a largest admissible extension under the stated point and differential constraints, without claiming it is the smallest algebra generated by the inputs. It does not put (UC307.1) back into the completed family class or construct a uniform whole-source lift. The scalar discrepancy is a statement about joint classes, not an additional measurement at one fixed setting. A general finite scalar evaluation, physical derived gluing for $E$, a description by source histories of its own and unconditional original R3 require separate work.

## Frozen inputs

Protected parent 88e88dbf26ab47f44d0207e1998357112f47765d. The mathematical source blobs below fix the comparison.

| Source | Blob |
| --- | --- |
| 105 | a8ce66ff0edec33e2aff299550fca2089d671033 |
| 108 | 587c15fd6e24f6e6b14de574ff878221cdbd5cb6 |
| 111 | b7b1e5f970904d6e7de065a4fedd382e212a3022 |
| 117 | e95b1155ebb2018a80d2dc559560730fd7ea6594 |
| 123 | c5195a38414e3b45dbf75bb89b0db055ce01a5a2 |
| 126 | 5b05c6147d237ca1d22e4dcbce9262b0f038c163 |
| 138 | de621fb8f1ddd384c2ed0fce5f542068517e69cd |
| UC055 | 8f546b89507123d5a4f7f7590046aba76b8e9877 |
| UC228 | bc5ea5fdc7fefcf52d72970fa43d50e67e2c2b18 |
| UC234 | d52ff527b010903fa7af2f2ee1f252629f7fd6c5 |
| UC285 | d5da4345bae3832f9beb6f17ad002e987e1b5431 |
| UC294 | 2e38377cbee82e756c39cbfe759c433358f9b6dd |
| UC298 | 49cb74daf5962307a5885eeab53bcd5e1364fedb |
| UC301 | 07d28716bbab4d81e205bbe0ab22d8345f54bbad |
| UC304 | db1d2f71ced7d928ed92b57c197a5152f498769c |
