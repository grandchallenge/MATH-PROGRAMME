# EXT-015 follow-on / UC313 — what scalar extension misses before taking boundaries

**Candidate theorem (ZFC).** The cochain analogue of [UC310.1](JOINT_SCALAR_BASE_CHANGE_AND_GLUING_UC310.md) fails already at weight one. There is an earlier admitted ordinary real family on one interval whose germ is outside the multiplication image of the **underived joint liquid** scalar extension. This survives the full original uniform error relation. The same input is a quantum boundary in the enlarged model. Thus a correct derived gluing rule can coexist with a strict obstruction to expressing intermediate entries by this particular scalar extension.

## 1. Map and test

Keep $0<p\le1$, the free scalar on the physical line, and the objects, actual coefficient sheaves, parameter conventions and maps of UC307 and UC310 §1. Write $C_0$ and $B_C=C_0[\hbar]$ for the completed scalar coefficients and their graded formal vacuum before completion, with $E_0,B_E$ the joint versions. A subscript $1,+$ denotes a single even slot of weight one. We test the actual map

$$
 \mu:E_0\otimes_{C_0} C_{1,+}(U)\longrightarrow E_{1,+}(U).
 \tag{UC313.1}
$$

Use the tensor in the abelian joint category of UC099 and UC105. This is the weight-one cochain map from ordinary scalar change, since the vacuum has only even weights. There is no passage to a derived equivalence or to cohomology in (UC313.1). We exhibit failure at the coefficient singleton near zero on a real parameter line. It also excludes the ordinary finite sums of joint scalars times completed entries on that real axis.

Let $D=\epsilon\partial_\epsilon$. Call a compact moderate representative $v$ **of bounded physical order across regulator derivatives** if for every finite ordinary parameter depth $r$ there is some integer $s_r\ge0$ such that

$$
 \sup_{a,|\alpha|\le r}
 \|\partial_a^\alpha D^k v_{a,\epsilon}\|_{H^{-s_r}}
 \le C_{r,k}\epsilon^{-A_{r,k}}
 \quad(k\ge0).
 \tag{UC313.2}
$$

Use extension by zero in the physical variable, on compact parameter patches and the represented coefficient plots. Each exponent may depend on $k$. Only the physical order at that depth is fixed. Use the usual continuous graph witnesses. Equivalently one can use $\epsilon^k\partial_\epsilon^k$ by the finite triangular identities. This is a condition on a representative. The assertion about the quotient is **existence** of such a representative after local lifting. Uniform rapid changes are still taken in the larger moderate graph, with an order that can depend on each mixed jet.

## 2. Why the entire liquid image has this property

In the actual physical graph before dividing by rapid errors, take the subgraph with stages indexed by the orders and losses of (UC313.2) and a compact physical support. More explicitly, impose the ordinary compatible mixed graph conditions of UC228 and UC307 with the indicated negative Sobolev target repeated across the regulator rows at depth $r$. For simultaneous depths use nondecreasing orders, retaining the stronger norm on every lower row. One may instead specify an order for each parameter multi-index repeated in $k$ and take finite maxima for (UC313.2). These are complete stages: uniform limits in the weighted continuous row norms agree in distributions on regulator compacts away from zero, where the derivative relations and the support condition are closed. Continuity in the stronger order for a prescribed row can also be secured by a finite order slack for that row and the next regulator derivative, and small-regulator tails by one extra loss. Take the usual filtered union of the underlined stages locally and sheafify. Pullback and differentiation in parameters use finite joins at each requested depth. The original regulator scalar action preserves this rule by Leibniz. Let $L$ be the **image** in the unsmoothed ambient quotient $H$ of UC307. This is a subobject defined using the actual quotient, without changing its denominator.

Completed rows factor through $L$. In fact UC301.1–2 apply on each represented coefficient stage. At a fixed finite ordinary depth take the whole-coefficient row of 126 to that depth and apply transposition to its finitely many coefficient jets. Scalar regulator differentiation never increases the order of the physical test there. Sobolev embedding on the compact patch gives (UC313.2), even with one exponent across $k$. The estimates use continuous seminorms of the coefficient rows and hold for their differences, so give continuous graph rows on the same covers. Rows of different depths agree as evaluated families. This proves the factorization by local image descent as in [UC304](POLYNOMIAL_BAND_HISTORY_CRITERION_UC304.md), including on the liquid coefficient axis.

Multiplication by **any** moderate scalar preserves the subgraph. On stages the bound is a finite Leibniz sum at each $(r,k)$ with physical order at most $s_r$, irrespective of the scalar's losses. This is a jointly continuous bilinear map to a fixed target stage for each pair of stages, with the target losses given by finite maxima of sums of losses. It induces the liquid tensor morphism on the underlined stages, hence on their unions. A change by an ambient rapid element in either factor gives a rapid difference in the ambient graph, by the same estimate with the finite order for each individual jet. Thus the composite to the ambient quotient lands in $L$ and descends through the two images by right exactness of the liquid tensor and the actual scalar action on $H$. Equivalently, its composite to $H/L$ vanishes after the two source epimorphisms and hence vanishes on the tensor of their images. Sheafification and balancing over the ground scalars and then $C_0$ preserve the factorization. Restrict the first input to $E_0$ and the second to the completed model. This proves the necessary condition for **all** of (UC313.1). No finite separability of a section of a liquid tensor has been assumed.

At the coefficient singleton, membership in the image sheaf yields a local representative with these bounds. Indeed the stage image and the comparison through the rapid quotient can be lifted on coefficient covers locally on the parameter manifold by 126 §§5–7 and UC099. A nonempty cover of the singleton has a section. Restrict the lifts along it, shrinking the parameter neighborhood and joining finitely many stages as needed. In particular, at parameter depth zero one physical order $s$ must work for every normalized regulator derivative of the lifted representative.

## 3. One earlier admitted family revisiting every spatial power

Use the separated patches, disjoint bumps $\beta_m$ near $a_m=2^{-m}$, $\zeta_m,\eta_m$ in the hidden patch, and regulator bump $b$ of [UC307 §2](JOINT_SCALAR_EXTENSION_UC307.md). Thus $\beta_m(a_m)=1$, $\eta_m$ has integral one on a plateau of $\zeta_m$, $b$ is supported in $(-1/8,1/8)$ and equals the exponential near zero. Fix a real smooth nonzero compact cutoff $\sigma$ in the retained patch. Write $r_m=r_*2^{-m^2}$ with $0<r_*<1/4$. For $m=1,2,\ldots$ set

$$
 h_m=1+\nu_2(m),\quad R_m=r_m^{-h_m},\quad
 \lambda_m=r_m^{m^3},\qquad
 b_m(\epsilon)=b\left(R_m(\epsilon-r_m)/r_m\right).
 \tag{UC313.3}
$$

Here $\nu_2(m)$ is the exponent of two in $m$. Thus $1\le h_m\le m$, and **every** positive integer is visited infinitely often. At fixed $m$ the spatial angular frequency is $R_m$ and the relative regulator width is proportional to $1/R_m$.

Use one fixed scalar heat multiplier $f_\epsilon$ and one earlier coefficient $T_a$ on the identity partition of two vertices. Retain the even slot $x$ and forget $z$. On the contributing supports put

$$
 \begin{aligned}
 f_\epsilon(x,z)&=\sum_m\lambda_m b_m(\epsilon)\zeta_m(z),\\
 T_a(x,z)&=\sigma(x)\sum_m\beta_m(a)\lambda_m^{-1}\eta_m(z)\cos(R_m x),\\
 u_{a,\epsilon}(x)&=\int f_\epsilon(x,z)T_a(x,z)\,dz
   =\sigma(x)\sum_m\beta_m(a)b_m(\epsilon)\cos(R_m x).
 \end{aligned}
 \tag{UC313.4}
$$

Include compact cutoffs equal to one on the working supports. We check the original 108 §8, 117 §7 and 123 §2 rule, with its evaluated-jet convention of 138 §5, UC301 and UC307. This check needs a cone and a varying finite Sobolev order, beyond the smooth estimates in UC307.

**Scalar and bare input.** The regulator supports are disjoint with $\epsilon\asymp r_m$ there. For each fixed derivative request $k,j$ the scalar loss against $\lambda_m$ is bounded by a constant times $(R_m/r_m)^k a_m^{-j}$. Since $h_m\le m$, the sum extends smoothly and flatly at zero. It lies in one fixed heat stage on the separated patch by 105. Each parameter value and each derivative has a smooth bare witness with at most one term. Fix the closed cone $|\xi_z|\le|\xi_x|/2$ away from the zero section. It excludes the partition conormals, and in one retained slot we allow all nonzero cotangent directions. Bare witnesses need not be locally bounded before scalar evaluation.

**Evaluated mixed graph.** After cancellation of $\lambda_m$, an unnormalized regulator derivative of order $k$ costs $(R_m/r_m)^k$. Parameter derivatives of any fixed order $j$ cost $O_j(a_m^{-j})$. For an integer $s\ge0$ one has

$$
 \|\sigma\cos(Rx)\|_{H^{-s}(\mathbb R)}
 \le C_s R^{-s}\qquad (R\ge1).
 \tag{UC313.5}
$$

Split the translated Schwartz transforms at distance $R/2$ from their centers. Inside, the negative weight gives the gain, and outside their tails have arbitrarily high decay. Before projection the same bound costs also $\|\eta_m\|_2=O(a_m^{-1/2})$ by the product Fourier formula. Take $s=k$ to absorb the entire $R_m^k$. The remaining $r_m^{-k}$ and fixed powers of $a_m^{-1}$ are polynomial in $\epsilon^{-1}$.

For clarity the normal seminorms outside the fixed cone have the required bounds as well. After a fixed smooth localization, the two translated transforms at $\xi=(\xi_x,\xi_z)$ have for each $N$ a bound

$$
 C_N a_m^{-d_N}
 (1+|\xi_x\mp R_m|+|\xi_z|)^{-N}
$$

before the fixed mixed losses, by differentiation of the smooth amplitude. Outside the cone the quantity in parentheses is bounded below by a constant times $1+|\xi|+R_m$, by $|\xi_x|\le2|\xi_z|$ and the triangle inequality. Choosing $N$ greater than the requested Fourier weight plus $k$ absorbs $R_m^k$. This costs only a finite power of $a_m^{-1}$ per request. These estimates also control bounded smooth test sets. At positive regulator away from zero all expressions are locally finite. Extra polynomial slack gives continuity of the compatible evaluated graph jets at $a=0$ in each prescribed row.

**Fixed tests.** Even in the presence of a bounded smooth scalar stage on these two separated patches, derivatives in $x$ are tangential with a common lower regulator weight by the argument of UC307 §2. For a fixed mixed request, $N$ integrations by parts in $x$ against a smooth test give a bound $C_N r_m^{-A}R_m^{k-N}$ with $A$ independent of $N$. The additional factors in $a_m$ from the prescribed parameter derivatives are absorbed into $A$, and the hidden density has mass one. Since $R_m\ge r_m^{-1}$, all requested powers follow. The argument works before and after forgetting, and there is no collision face on this support. Thus the earlier admission tests hold and the family belongs to $E$ by UC307. Each individual parameter jet at each fixed setting is eventually zero in the regulator.

## 4. Contradiction modulo every allowed error

Suppose $u=v+e$ locally at parameter zero, with $v$ satisfying (UC313.2) and $e$ an arbitrary joint rapid error. Fix the zeroth-depth physical order $s$ for $v$, then an integer $k>s$. Enlarge $A_{0,k}$ to the maximum through order $k$ so it also bounds the normalized ordinary derivative. Choose a positive integer $h$ so large that $h(k-s)>A_{0,k}$. Work along the infinite subsequence $h_m=h$. With the physical test $p_m=\sigma(x)\cos(R_m x)$ held fixed during differentiation, (UC313.4) gives

$$
 \left\langle r_m^k\partial_\epsilon^k u_{a_m,r_m},p_m\right\rangle
 =R_m^k\left(\tfrac12\int\sigma^2+o(1)\right).
 \tag{UC313.6}
$$

Here $b^{(k)}(0)=1$ and the double-frequency integral tends to zero by integration by parts. The corresponding pairing for $v$ is $O(r_m^{-A_{0,k}} R_m^s)=o(R_m^k)$. For $e$ the order $t$ of this particular jet is fixed for all decay powers. Its pairing costs at most $C_N r_m^N R_m^t$ for every $N$. Because $R_m=r_m^{-h}$ on this subsequence, it too is $o(R_m^k)$. This contradicts (UC313.6) on every neighborhood of parameter zero.

The actual one-slot moments of $u$ are jointly rapid by the fixed-test estimate. Thus $u$ is a boundary in $E$ by the compact homotopy of UC310 §2. There is no contraction within one slot. This explains precisely why the obstruction is absent from (UC310.1).

## 5. Which sequences work in this example?

In (UC313.3) allow any integer sequence $1\le h_m\le m$. Let $F$ consist of the integers occurring infinitely often. Then in this family

* the joint class is zero exactly when $F$ is empty,
* the joint class belongs to the liquid multiplication image exactly when $F$ is finite.

For the zero test, if a fixed $h$ recurs then (UC313.6) at $k=0$ rules out rapidness by the same test estimate. If $h_m\to\infty$, use $s=k+1$ in (UC313.5) for the mixed jet of orders $j,k$. The remaining bound $C_{j,k}a_m^{-j}r_m^{-k}R_m^{-1}$ is smaller than every regulator power, in this one order for that jet. This also applies to a subsum on any set of indices along which $h_m\to\infty$. If $F$ is infinite, choose the large $h$ of §4 in $F$. If it is finite, discard the rapid subsum with $h_m\notin F$. It remains to realize the bounded powers. We give the lift because failure for a finite list of simple tensors would not prove failure for the liquid tensor.

Write $I$ for the remaining indices and $S$ for the one-point compactification of the positive integers, a profinite set. For nonempty $I$, take at $m\in I$ the following two plots, zero off $I$ and at infinity:

$$
 s_m(a,\epsilon)=2^m\beta_m(a)b_m(\epsilon),\qquad
 v_m(x)=\sigma(x)\cos(R_m x).
 \tag{UC313.7}
$$

Since $h_m$ is bounded on $I$, the scalar derivatives of orders $j,k$ cost at most $C_{j,k}2^{m(1+j)}r_m^{-(1+\max F)k}$ there. Choose one larger polynomial loss per jet so that $s_m\to0$ in a single complete moderate scalar graph stage. For each fixed parameter and each fixed jet the entire family over $S$ is eventually zero in the regulator uniformly in $S$, since at most one parameter bump meets the point. It therefore defines a plot into $E_0$ by the actual liquid jet condition. The $v_m$ converge to zero in a stationary one-slot coefficient stage by (UC313.5) with $s=1$, since in this slot the full wavefront cone is allowed. Thus they define a plot into $C_{1,+}$.

Take the pointwise tensor of the two plots over $S$ followed by balancing. Apply its free liquid extension to the atomic measure $\sum_{m\ge1}2^{-m}\delta_m$. Indeed the weights are summable to every positive power, so the compatible measures on the finite clopen quotients are bounded in exponent $q$ for any fixed $0<q<p$. This uses the free-measure adjunction of [091 §2](LIQUID_PROFILE_RECORD_BRIDGE_091.md). No projectivity of $S$ is required. One may take the tensor first over the real liquid unit on this parameter chart and then map to the balanced sheaf tensor. Under (UC313.1) the resulting element evaluates to the retained sum (UC313.4). To check that computation, multiply the actual plotted lifts in the moderate graph before quotienting. These products lie continuously in one complete graph stage by the stage estimate of §2. In that stage the measure action is the convergent weighted sum by [096](FILTERED_NORMAL_ZERO_SCALE_EXTENSION_096.md) and [099](COLLAR_STAGE_LIQUID_REALIZATION_099.md), or by finite clopen approximation with the remaining tail at infinity. Naturality and uniqueness of the liquid extension then give the stated image after quotienting. The case of empty $I$ uses the zero lift.

Every individual $s_m$ is rapid. It would be incorrect to integrate the zero singleton values and conclude that the plotted class vanishes. Its whole coefficient plot is the input to the measure operation. For bounded powers recurring infinitely often the nonzero output just proved detects this distinction.

## 6. Scope

This settles nonsurjectivity even with the full joint liquid tensor in the heart, and characterizes the displayed family. The calculation concerns intermediate cochains under joint rapid equality. It neither invalidates the derived gluing of UC310 nor produces a new degree-zero class. A general image criterion for (UC313.1), a different presentation of all joint cochains, general finite scalar evaluation and unconditional original R3 remain separate.

## Frozen inputs

Protected parent 54454d8220eac14268293ed21098035dbca32b10. The mathematical dependencies are fixed by these Git blobs.

| Source | Blob |
| --- | --- |
| 091 | c517fe1ae46bcaa9f4a3fc0e64381ae8096bfe27 |
| 096 | ee15ed47d90123bdd958dcb4a93cd51b428c1702 |
| 099 | bcdd5328c52361403b54c24c662c336bff4ce7ae |
| 105 | a8ce66ff0edec33e2aff299550fca2089d671033 |
| 108 | 587c15fd6e24f6e6b14de574ff878221cdbd5cb6 |
| 117 | e95b1155ebb2018a80d2dc559560730fd7ea6594 |
| 123 | c5195a38414e3b45dbf75bb89b0db055ce01a5a2 |
| 126 | 5b05c6147d237ca1d22e4dcbce9262b0f038c163 |
| 138 | de621fb8f1ddd384c2ed0fce5f542068517e69cd |
| UC099 | 8124c1c3d7283c8642536415b8b0064de49781e7 |
| UC105 | 61968c2deae30f0f9d7a9b382b4cfa3c098bfe1c |
| UC228 | bc5ea5fdc7fefcf52d72970fa43d50e67e2c2b18 |
| UC234 | d52ff527b010903fa7af2f2ee1f252629f7fd6c5 |
| UC285 | d5da4345bae3832f9beb6f17ad002e987e1b5431 |
| UC294 | 2e38377cbee82e756c39cbfe759c433358f9b6dd |
| UC298 | 49cb74daf5962307a5885eeab53bcd5e1364fedb |
| UC301 | 07d28716bbab4d81e205bbe0ab22d8345f54bbad |
| UC304 | db1d2f71ced7d928ed92b57c197a5152f498769c |
| UC307 | 251691e28df25f728aae17e5216985af94c31af2 |
| UC310 | b7439adce0151c99fe808dd8930afd52e420e9be |
