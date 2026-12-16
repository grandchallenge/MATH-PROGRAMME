# EXT-015 follow-on / UC316 — separate parameter and regulator rates in the scalar image

**Candidate theorem.** The common physical order of [UC313.2](JOINT_COCHAIN_SCALAR_IMAGE_OBSTRUCTION_UC313.md) does **not** suffice for cochain membership in the full underived joint liquid scalar image, even on the earlier 123 domain. There is a second obstruction from ordinary parameter variation. We prove a necessary approximation property for the full image, then give an exact criterion on the following family with independent rates. All of its entries become boundaries in [UC307](JOINT_SCALAR_EXTENSION_UC307.md).

## 1. An approximation forced by the liquid tensor

Use ZFC, the real liquid heart for fixed $0<p\le1$, the physical line, one even slot in a bounded interval $U$ and one ordinary parameter $a$ near zero. Keep the objects $H,C,E$, scalar algebras $C_0,E_0$ and the morphism
$\mu:E_0\otimes_{C_0} C_{1,+}(U)\to E_{1,+}(U)$
of UC313. Work before taking quantum boundaries and with the unsmoothed uniform mixed-jet rapid relation. Write $H_0$ for the ambient moderate scalar quotient and $H_1$ for the even one-slot quotient. All germs below are at parameter zero. The coefficient test is left liquid until taking actual representatives.

For a section of the image of $\mu$ at the coefficient singleton there is **one** nonnegative integer $s$ such that, for every integer $j\ge1$, locally

$$
 u=w_j+a^j v_j+e_j,\qquad
 w_j\in C_{1,+}(U),\qquad
 \|v_j(a,\epsilon)\|_{H^{-s}}\le C_j\epsilon^{-A_j}.
 \tag{UC316.1}
$$

Here $u$ is any actual representative, $w_j$ is written using an actual completed representative, $v_j$ is moderate and $e_j$ is jointly rapid. The displayed norm is required only on the undifferentiated row of $v_j$. The neighborhood, supports, losses and completed representative may depend on $j$.

**Proof.** Use the underlying liquid module stalks of UC105 §2. Filtered stalks commute with the relative tensor by the cofinal neighborhood diagonal and the balancing coequalizer. Sheafification does not change the stalk. Stalks preserve images by exactness of the filtered colimit and of sheafification as in UC099. No differentiation on a germ quotient by powers of $a$ is required.

For every $j$, the scalar inclusion of $E_0$ in $H_0$ has image contained in $C_0+a^jH_0$ on the stalk. In fact for an actual moderate lift $b$ subtract

$$
 \sum_{i=0}^{j-1}\frac{a^i}{i!}\partial_a^i b(0,\epsilon).
$$

Each jet class at zero belongs to the completed scalar point object by the defining jet map of $E$. Constant parameter pullback and multiplication by $a^i$ put the polynomial class in $C_0$. The remainder divided by $a^j$ is the integral of
$(1-t)^{j-1}\partial_a^j b(ta,\epsilon)/(j-1)!$
over $0\le t\le1$. On nested compact intervals about zero each mixed bound uses the corresponding higher derivative of $b$ and an additional bounded power of $t$. This gives continuous maps on the moderate stages, and sends a joint rapid change to another such change after Taylor subtraction and division. The formula therefore proves the inclusion of liquid subobjects, using local lifts or equivalently the descended integral on $H_0$. The scalar point jets need no common source presentation.

To keep the order $s$ uniform through all these subtractions, let $M_s\subset H_1$ be the image of the moderate graph with its zeroth row bounded in $H^{-s}$ for some polynomial loss. Use the graph stages with that row requirement and otherwise arbitrary mixed orders, as in UC313 §2. These are underlying scalar modules, without imposing invariance of $M_s$ under parameter differentiation. The union over $s$ covers $H_1$. The entire ordinary liquid action $H_0\otimes M_s\to H_1$ lands in $M_s$. On representatives it preserves the indicated physical order, and its composite to $H_1/M_s$ vanishes after the two stage epimorphisms by the continuous product estimate and right exactness, just as in UC313 §2.

Put $C_s=C_{1,+}\cap M_s$ on these underlying stalks. These subobjects exhaust $C_{1,+}$ by exact filtered colimits. For each $s$ and $j$ the multiplication of $E_0$ with $C_s$ has image in $C_{1,+}+a^j M_s$. Indeed this follows from the scalar inclusion above, distribution of the ordinary liquid tensor over sums and its preservation of epimorphisms, and the action of $C_0$ on $C_{1,+}$. One can first work over the real liquid unit and then balance. In particular no splitting of the map from a sum to its image is assumed. The images of these restricted multiplications have filtered union equal to the full image, since tensor and balancing preserve that colimit. Evaluating at the compact projective coefficient singleton gives one $s$ for the germ of the input, independent of $j$. For each fixed $j$ projectivity lifts the sum and the graph representatives locally, and equality in the ambient quotient gives the actual joint rapid error by 126 §§5–7. This proves (UC316.1) for the full tensor.

## 2. Two rates

Take any integers $1\le g_m,l_m\le h_m\le m$. Set

$$
 r_m=2^{-4(m+1)!},\quad
 a_m=r_m^{g_m},\quad R_m=r_m^{-h_m},\quad
 d_m=r_m^{1+l_m}.
$$

The notation in the exponent means $-4$ times the factorial of $m+1$. Since $r_{m+1}=r_m^{m+2}$, the parameter windows of radii $a_m/8$ about $a_m$ are disjoint even when $g_m$ drops from $m$ to one. The regulator windows of radii $d_m/8$ about $r_m$ are disjoint as well. Use the compact bump $b$ equal to the exponential near zero from UC313, and a smooth $\beta$ supported in $(-1/8,1/8)$ with $\beta(0)=1$. Fix a real nonzero smooth cutoff $\sigma$ supported in the retained physical patch. The entry is

$$
 u(a,\epsilon,x)=\sigma(x)\sum_m
 \beta((a-a_m)/a_m)\, b((\epsilon-r_m)/d_m)\cos(R_m x).
 \tag{UC316.2}
$$

The three exponents control spatial frequency ($h$), parameter concentration ($g$), and the inverse **relative** regulator width ($l$). Let $F$ be the set of triples $(h,g,l)$ occurring infinitely often. A limit along $F$ as $h\to\infty$ means outside finite subsets of $F$, with the condition vacuous for finite $F$.

**Classification.**

1. The class is zero exactly for empty $F$.
2. There exists a representative satisfying UC313.2 exactly when $l/h\to0$ along $F$.
3. The class lies in the image of $\mu$ exactly when both $l/h\to0$ and $g/h\to0$ along $F$.

All three statements concern the original joint error rule on the germ.

## 3. Admission, rapidness and the regulator test

Use the separated two-vertex source of [UC313 §§3–4](JOINT_COCHAIN_SCALAR_IMAGE_OBSTRUCTION_UC313.md) with the replacements (UC316.2). In the hidden patch use disjoint spatial windows of width comparable to $2^{-m}$, independent of $a_m$. With unit densities $\eta_m$ inside plateaus $\zeta_m$ there, use the single scalar multiplier $\sum_m r_m^{m^3} b((\epsilon-r_m)/d_m)\zeta_m(z)$ and bare coefficient

$$
 \sigma(x)\sum_m r_m^{-m^3}\beta((a-a_m)/a_m)\eta_m(z)\cos(R_m x).
$$

Insert the same compact cutoffs. The scalar is flat at zero since $d_m^{-k}2^{mj}\le r_m^{-(1+m)k}2^{mj}$ for fixed orders $k,j$. The bare coefficient has at most one term at each parameter in the fixed cone $|\xi_z|\le|\xi_x|/2$, disjoint from the partition conormals. The large reciprocal cancels in the entire evaluated input. Forgetting $z$ gives exactly (UC316.2).

A parameter derivative of order $i$ and an ordinary regulator derivative of order $k$ cost at most

$$
 C_{i,k} r_m^{-i g_m-k(1+l_m)}
 \le C_{i,k}r_m^{-k}R_m^{i+k}.
 \tag{UC316.3}
$$

Hence negative physical order $i+k$ suffices by UC313.5, with only the additional polynomially bounded factor $O(2^{m/2})$ before projection. Outside the cone, localization gives decay of every order in $1+|\xi|+R_m$ at a cost $2^{m c_N}$ for each fixed requested order $N$, by UC313 §3. Increasing $N$ absorbs $R_m^{i+k}$. All remaining powers of $2^m$ are bounded by a fixed inverse regulator power. Extra slack and local finiteness away from zero give the continuous compatible evaluated rows. Against bounded smooth tests and the old scalar multipliers on these separated patches, repeated integration by parts in $x$ gains $R_m^{-N}$ with the same lower scalar weight, independently of $N$, by 105 §8 and UC307 §2. This absorbs (UC316.3) to every decay power. Thus the original 123 rule holds under the evaluated-jet interpretation of 138 §5. All individual parameter jets are eventually zero at fixed setting, and the two joint affine moments are rapid. In particular [UC310 §2](JOINT_SCALAR_BASE_CHANGE_AND_GLUING_UC310.md) gives a quantum primitive in $E$.

The subsum on triples outside $F$ has $h_m\to\infty$ along those indices, since there are only finitely many triples under each height bound and each omitted triple occurs finitely often. One extra physical order in (UC316.3) makes this subsum jointly rapid, since $r_m^{-k}R_m^{-1}=r_m^{h_m-k}$. Conversely on a fixed recurrent triple, pairing at $(a_m,r_m)$ with $p_m=\sigma\cos(R_m x)$ gives a limit $c=\tfrac12\int\sigma^2>0$, while a rapid correction costs $O_N(r_m^N R_m^t)$ in some fixed order $t$ for all $N$. This proves item 1.

Suppose $l/h\to0$ along $F$. At ordinary parameter depth $r$ take physical order $s_r=r+1$. On recurrent indices, parameter orders $i\le r$ and normalized regulator derivative order $k$ cost at most $C_{r,k}r_m^{h_m-k l_m}$ in this negative norm, since $g_m\le h_m$. For each $k$ the exponent is nonnegative outside finitely many triples. Increase the polynomial loss to cover those finitely many and allow slack for continuity. Removing the nonrecurrent subsum gives UC313.2.

If the ratio does not tend to zero, choose $\delta>0$ with $l\ge\delta h$ for recurrent triples of arbitrarily large $h$. Given a proposed zeroth-depth order $s$, choose $k$ with $k\delta>s$. Let $A_k$ bound the normalized ordinary derivative at this order in the proposed representative. Fix a recurrent triple with $kl>A_k+hs$. At the centers, the test $p_m$ on the normalized derivative of (UC316.2) yields $r_m^{-kl}(c+o(1))$. The proposed bound gives $O(r_m^{-A_k-hs})$, and the rapid correction is negligible against $p_m$ on that fixed triple by the same reasoning as for item 1. This proves item 2 and the necessity of its condition in item 3 by UC313.

## 4. A parameter obstruction even with bounded regulator order

Suppose $g\ge\delta h$ for some $\delta>0$ along an unbounded set of recurrent triples. If (UC316.1) holds, take $j$ with $j\delta>s$. After $A_j$ is fixed, choose **one** recurrent triple with

$$
 jg>A_j+hs.
$$

Use its infinite subsequence. Keep $a=a_m$ and the test $p_m$ fixed. For a positive integer $N$ form the signed difference on the regulator values $r_m+i d_m$ for $0\le i\le N$, with coefficients $(-1)^i\binom Ni$. Once $N$ is fixed and $m$ sufficiently large these values are comparable to $r_m$. Only the value $i=0$ contributes to (UC316.2) by the support of $b$ and the disjoint parameter windows. Thus the signed difference of the paired input tends to $c$.

The difference on $a_m^j v_j$ costs $O_N(r_m^{jg-A_j-hs})$, which tends to zero without differentiating $v_j$. Every fixed finite difference of the paired rapid error tends to zero because $h$ is fixed. For $w_j$ use UC301.2. There are an exponent $A$ and test order $t$ independent of $N$ controlling all normalized regulator derivatives on a compact patch. The norm of $p_m$ costs $O(R_m^t)$. Iterating the fundamental theorem of calculus, the difference of order $N$ is bounded by the supremum of the ordinary derivative times $d_m^N$, hence by

$$
 C_N d_m^N r_m^{-N-A} R_m^t
 = C_N r_m^{Nl-A-ht}.
$$

Choose $N$ with $Nl>A+ht$, possible since $l\ge1$. The difference on the right side of (UC316.1) tends to zero, a contradiction. This uses the zeroth-row order of the remainder only. In particular the argument is independent of how quickly its regulator derivative losses grow.

For a specific counterexample to sufficiency in item 2 take $h_m=1+\nu_2(m)$, $g_m=h_m$, $l_m=1$, where $\nu_2$ counts factors of two. Every height recurs. The regulator ratio tends to zero and the parameter ratio stays one.

## 5. The liquid lift for two vanishing ratios

Keep only indices with triples in $F$. At the other indices and at infinity give both plots below value zero. On the one-point compactification of the positive integers use

$$
 s_m=2^m R_m^{-1}\beta((a-a_m)/a_m)b((\epsilon-r_m)/d_m),
 \qquad
 v_m=R_m\sigma(x)\cos(R_m x).
$$

Under the two ratio hypotheses the scalar mixed derivative of orders $i,k$ is bounded by

$$
 C_{i,k}2^m r_m^{h_m-i g_m-k l_m-k}.
$$

For fixed $i,k$ only finitely many recurrent triples have $i g+k l>h$. Thus one finite polynomial loss per mixed row with extra slack makes the plot continuous at infinity in a single moderate scalar graph stage. For each fixed parameter jet the entire coefficient plot is eventually zero for small regulator by the disjoint parameter windows. It is therefore an $E_0$ plot by UC307.4. The physical plot tends to zero in the stationary full-cone order-minus-two stage by UC313.5. It is a $C_{1,+}$ plot.

Apply the free liquid extension of the balanced tensor plot to $\sum_{m\ge1}2^{-m}\delta_m$ as in UC313 §5. The clopen masses have bounded sum of powers of exponent $q$ for every $0<q<p$. The products lie in one complete graph stage, so the image is computed by the convergent weighted sum before taking the rapid quotient. The two opposite frequency factors cancel, leaving precisely the recurrent subsum in (UC316.2). This proves sufficiency for item 3, including the zero case. No arbitrary-profinite projectivity or detection by individual coefficient points is used.

For example, with every height recurring, $g=l=1$ gives a nonzero lift, $g=h,l=1$ gives only the common-order bound, and $g=1,l=h$ breaks that bound. The lift in the first case works despite infinitely many recurrent heights. The finite-set criterion of UC313 used its prescribed relative regulator rate and is unchanged on its domain.

The Taylor remainder property is necessary for the general image. This classification proves sufficiency only in the displayed family. It makes no assertion of a unique lift, general finite scalar readout or unconditional solution to the separate support comparison.

## Frozen inputs

Protected parent 28b4bfc92cd85f6e9098c462301a5263021fdce7. The mathematical dependencies are fixed by these Git blobs.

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
| UC313 | cf380ec648fc86a668f20d864fe40c0aa7c4e184 |
