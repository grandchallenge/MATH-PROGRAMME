# EXT-015 follow-on / UC340 — keeping both the long-range and contact contributions of a Wick link

**Question.** In [UC337](NORMAL_PROFILE_COMPOSITION_AND_LOOP_READINGS_UC337.md) the transferred response must decay rapidly in units of the common width. The actual Wick kernel grows at large separation. Replacing it by its limiting cusp can also lose the entire finite answer (§6). Can we retain both effects in a computation assembled from separate pieces?

**Candidate theorem in ZFC.** Yes for the following class of finite labelled diagrams on the physical line. Smooth a designated Wick output with the original Gaussian, then keep an explicit factor of half the absolute separation to its partner. This is an exact factorization of the physical operation. Only the smoothed responses must have the controlled profiles. There is a rule for arbitrary partial joins, a uniform scalar expansion for every complete matching and a quotient of the records on which all these joins are well defined. The quotient describes readings to a stated precision. It does not recover the physical entry from a finite record.

## 1. Data and claim

Use the actual entries and mixed rapid relation of [UC307](JOINT_SCALAR_EXTENSION_UC307.md), over an open of the line with extension by zero, locally common compact supports, real liquid modules at fixed $0<p\le1$, smooth ordinary parameters and compact coefficient plots on represented covers. Use one positive width $\epsilon$, fixed independent labelled inputs, distinct slots, prescribed directions and compatible even–odd Gaussian or even–even Wick pairs. Work termwise in the split weight completion with signs from [111](RENORMALIZED_QUANTUM_STRUCTURE_111.md). A self-pair uses two distinct slots at one vertex. A finite number of parallel edges is allowed.

There are two instructions for joining an output to an input.

- **Direct.** Apply the prescribed physical Gaussian or Wick kernel on the output in the vertex transfer. Identify its transferred coordinate with the input coordinate and integrate, as in UC337.
- **Retained Wick link.** For this Wick output apply just $\kappa_\epsilon$ in the vertex transfer. Keep the input and transferred output coordinates separate. At evaluation integrate them both, with the additional factor $H(y-y')=|y-y'|/2$.

Every output has a fixed instruction, including outputs reserved for future joins. The Gaussian used in the second instruction is an auxiliary convolution on an even slot. It never performs an even–odd contraction there. Incoming slots are unchanged. Require the resulting joint transfer at each vertex to have UC337.1 through a common order $N$ with assigned real index $\alpha_i$. Thus in arity $d$ the row

$$
 \epsilon^{d-1-\alpha_i}T_{i,\epsilon}(z,z+\epsilon v_2,\ldots,z+\epsilon v_d)
$$

is a polynomial through degree $N$ plus $o(\epsilon^N)$ in joint Schwartz space, with continuous normalized remainder zero at width zero. Require all the ordinary jets and uniformity on coefficient plots of UC337. Keep the coefficients, types, reference slots, indices and precision. The original moderate graph still controls the regulator derivatives. A choice of smoothing instructions is part of the record.

Consider a closed diagram with $V$ vertices and $D$ direct pairs. In the graph of just the direct pairs count all $c$ components, including isolated vertices. Let $w$ count retained Wick links whose ends belong to the same direct component. Put

$$
 b=D-V+c,\qquad
 \Lambda=\sum_i\alpha_i-b+w .
 \tag{UC340.1}
$$

The actual scalar contraction has the expansion

$$
 S_\epsilon=\epsilon^\Lambda
 \left(\sum_{j=0}^{N} s_j\epsilon^j+o(\epsilon^N)\right).
 \tag{UC340.2}
$$

All coefficients are computed from the recorded data by §§2–3. The estimate holds uniformly after every ordinary parameter derivative, also on compact coefficient plots. These are lower powers, so initial coefficients may vanish. If $\Lambda+N\ge0$ the finite coefficient exists in the terminal scheme of UC337 §4. Remove the terms of negative power only at the scalar end. When no exponent equals zero the resulting limit is zero.

## 2. Exact joins and the intermediate record

For a retained link the identity is $H*\kappa_\epsilon=P_\epsilon$. In the transferred variables use $H$ itself, with no second blur. To verify it on compact distributions, first replace $H$ by $H*\kappa_\delta$ and every direct identification by the approximate identity $\kappa_\delta$ at fixed $\epsilon>0$. Transpose the convolutions back to the sources. On the retained pair this yields $H*\kappa_\delta*\kappa_\epsilon$. On a direct pair the prescribed smooth kernel acquires one extra convolution with $\kappa_\delta$. These converge with every spatial derivative on compact physical sets as $\delta$ tends to zero. Fubini and transposition hold with cutoffs tending to one because the smoothed kernels grow at most linearly and the output convolutions have Gaussian decay or, for direct Wick outputs, the other end is localized at the input by the approximate identity. More explicitly, fix source coordinates in their compact sets before transposition. Each direct bridge integrates one kernel of at most linear growth against a translated Gaussian. Each retained bridge integrates an at most linear cusp against a translated Gaussian. The same bounds with polynomial factors hold for the finitely many source derivatives at fixed positive widths. This justifies removal of the cutoffs against compact distributions even with correlations. On the transfer side the joint vertex rows are Schwartz. Translating the identified variables by independent Gaussian displacements of width $\delta$ costs polynomial weights in those displacements, uniformly for $0<\delta\le1$. The retained factors converge locally uniformly with uniform linear growth. Dominated convergence therefore gives the stated closed formula, also for self-pairs. Unused variables may equally be tested before this calculation.

For partial assembly store the following data.

1. Combine each connected direct component by UC337 §§2–3 using the actual indicated transfer convolutions, including auxiliary Gaussians. All retained-link endpoints are still available as **internal integration variables**. Keep unpaired external slots separately. A component with no remaining variables carries its scalar expansion.
2. Store the matching of retained links on these internal variables. No external slot can be assigned twice. A further retained join moves two slots to this list. A direct join combines the corresponding profile rows or contracts two slots in the same row. Keep any previous links on their surviving variables. Carry all real prefactors and the prescribed permutation signs.
3. A scalar evaluation integrates all the stored variables with their indicated factors. A cut or grouping must preserve the interface and the available precision.

The direct change of variables and bounds in UC337 depend only on the smooth rows, distinct coordinates and kernel identities, not on a parity assigned to auxiliary smoothing. A direct component $a$ with $q_a>0$ remaining variables therefore has a row $B_{a,\epsilon}(z_a,v_a)$ of the same controlled type at index $\beta_a=\sum_{i\in a}\alpha_i-b_a$, where $b_a$ counts its direct cycles. Write each coordinate as $z_a+\epsilon v_{a,k}$ with one $v_{a,k}=0$. In the scalar calculation the Jacobian cancels the factor $\epsilon^{-(q_a-1)}$. Components with $q_a=0$ already contribute the scalar powers and coefficients of UC337. Every retained factor within a component gives exactly $\epsilon H(v_{a,k}-v_{a,l})$. This proves the prefactor (UC340.1). The remaining links between different components have factors

$$
 H(z_a-z_{a'}+\epsilon r),\qquad r=v_{a,k}-v_{a',l}.
 \tag{UC340.3}
$$

Nothing requires the product with the cusp to be smooth in the internal variables. In particular the algorithm never declares a connected cluster of distant base positions to be one concentrated transfer.

## 3. All simultaneous collisions on the line

Omit scalar components from the following integral. If none remain the expansion is already proved. Otherwise order the $m$ remaining base positions, summing over all permutations. Ties have measure zero. Write $x$ for the first base and $h_i\ge0$ for the $m-1$ consecutive gaps. This change has unit Jacobian. For fixed relative variables $v$ put

$$
 L=1+2\sum_{a,k}|v_{a,k}|.
$$

In particular $L>|r|$ for every link. Split each gap independently into two ranges. In a set $J$ of small gaps use $h_i=\epsilon u_i$, $0\le u_i\le L$. For every other gap use $h_i=t_i+\epsilon L$, $t_i\ge0$. Boundary choices are immaterial. The measure acquires $\epsilon^{|J|}$. All new integration domains are independent of $\epsilon$. The substitutions are made in the gaps at fixed $v$, so no derivative of $L$ is needed.

Write a base as $Z_a+\epsilon U_a$ with $Z_a=x$ plus preceding large-gap $t_i$ and $U_a$ the sum of preceding $u_i$ or $L$. Orient each absolute difference from the earlier to the later base, reversing its offset if necessary.

- If a link spans only small gaps it gives exactly $\epsilon H(\sum u_i+r)$ over those gaps.
- If it spans a large gap it has positive argument, since $L>|r|$. Its value is exactly

  $$
  \frac12\left(\sum t_i+\epsilon\left(\sum u_i+\#\{\text{large gaps spanned}\}L+r\right)\right)
  $$

  Each sum is restricted to the relevant gaps.

This includes cycles and parallel links. No independence of edge differences is presumed. To obtain $s_j$, in every cell multiply these factors, the small-gap Jacobian, the internal $H$ factors of §2 after removing their powers, and all scalar rows. For each nonscalar component use the polynomial

$$
 \sum_{k+l\le N}\epsilon^{k+l}
 \frac{U_a^l}{l!}\,(\partial_z^l B_{a,k})(Z_a,v_a).
 \tag{UC340.4}
$$

Take degree $j$ and integrate in $x,t,u,v$, with the labelled sign, then sum the integrals. Terms above degree $N$ can be discarded throughout this normalized calculation.

**Uniform justification.** All $U_a$ are bounded by $mL$. Let $Y_a=Z_a+\theta_a\epsilon U_a$ for arbitrary independent $\theta_a\in[0,1]$. The first $Y$ is exactly $x$, and the last differs from $x+\sum t_i$ by at most $mL$. Thus

$$
 1+|x|+\sum t_i+\sum_a |v_a|
 \ \le\ C_m\prod_a(1+|Y_a|+|v_a|)
 \tag{UC340.5}
$$

with a constant allowed to depend on the fixed slot counts. Every factor outside the rows costs at most a polynomial in the left side. So does the volume $L^{|J|}$ of the $u$ box. A sufficiently high finite Schwartz weight per row therefore gives an integrable majorant in all the other variables, even with arbitrary fixed polynomial weights. Taylor's integral remainder for the polynomial rows at their translated bases is $O(\epsilon^{N+1})$ after integration. Terms with an input remainder are $o(\epsilon^N)$ by the very same estimate with that row at its actual shifted argument. One does not Taylor expand an unknown remainder. The proof applies to every mixed ordinary derivative by the finite Leibniz rule, uniformly on compact coefficient plots. The normalized error is continuous at zero, by these bounds, and at positive widths by dominated convergence. This proves (UC340.2). No logarithmic or fractional correction to the listed relative integer powers is needed.

## 4. Independence, precision and the quotient for reuse

All legal assemblies evaluate at positive width by §2. UC337 gives identical truncated direct rows under regrouping, including changes of reference by translation. Adding retained links commutes with direct joins on the other slots, since their endpoints remain as variables throughout. Formula (UC340.2) is unique by successive division and limits. It follows equally from any ordering of the contractions or any choice of root. This argument also explains independence of the auxiliary gap partition. No actual endpoint is substituted for an intermediate expression.

**Original equality.** At an input, replacing a lift by a rapid change with another admissible lift preserves its coefficients by the compact rescaled test argument of UC337 §2. This argument also works with the auxiliary Gaussian. More generally suppose two partial expressions have equal actual output classes in UC307 on a common represented patch. After any fixed further actual contractions the scalar difference is rapid by UC307, including all ordinary jets. Hence the coefficients agree through the common guaranteed range, whatever the two presentations. For different real lower powers, order the finite union of exponents through that range and successively take the first remaining limit, using zeros for missing powers. This gives independence even if different mathematical factorizations move a leading power. The sharper estimate of a particular presentation is used only up to the precision it proves.

**A uniform interface.** For readers who need a quotient independent of hidden graph information, the following more conservative precision is convenient. Assign a raw partial expression a grade

$$
 g=\sum_i\alpha_i-D
$$

with $D$ the direct joins already made, and retain the grade when compressing rows. Juxtaposition adds grades, a new direct join subtracts one and a retained join leaves the grade unchanged. For closed expressions $\Lambda-g=V-c+w$ is a nonnegative integer. Thus the coefficients at $g,\ldots,g+N$ (in unit steps) always exist, including possible initial zeros.

At fixed $N$, external interface and $g$, form the linear span of admissible partial records. Test each by every compatible closing expression with a single hole of that interface used exactly once. Allow extra independent vertices, all prescribed legal pairings including between free slots of the hole, and the empty continuation for a scalar. Use the full through-order list at the resulting total grade, as a family on common parameter patches, with all pullbacks and coefficient tests. The grades of all extra inputs and the number of new direct joins determine this list's starting exponent independently of what fills the hole. These tests are explicitly computable from §3. Quotient by their common kernel. Equivalently take the image in the product of the testing spaces at the specified family stages.

If one argument changes by a kernel element, any test of its joined output is itself a test of that argument, by adjoining the other fixed inputs and the join. Linearity extends this substitution from actual records to their span. Replacing one argument at a time proves multilinear descent, including disjoint composition, permutations with signs and self-pairs. This proves that the rule does not rely on a chosen hidden graph for well-definedness. By original equality the tests also kill a relation among actual partial expressions with the same grade and interface whose outputs sum to a rapid class. Thus the rule factors through the corresponding actual image at fixed grade. Its kernel can be larger. This is a quotient for scalar reuse through $g+N$, with no assertion that finite data classify the original positive-width output. The sharper bound through $\Lambda+N$ in (UC340.2) remains available on the indicated structured records. No additional precision is inferred on the conservative quotient.

## 5. Parameters, category and terminal readout

On the original graph stages use the same closed added rows as UC337 §4 for the modified transfer. For every compact positive width interval the compatibility equations hold by compact transposition against smooth tests. The retained-output Gaussian has the same seminorm estimates as a direct Gaussian. Hence this is again a domain of admissible lifts in the actual image. Coefficient extraction descends by §4. On fixed represented stages the polynomials, integrations and translations of §§2–3 are continuous multilinear operations in the coefficient rows. For the cell integrals (UC340.5) bounds each output seminorm by finite sums of products of Schwartz seminorms, with the same proof for normalized remainder rows of the lifted calculation. Cutoff changes preserving the original rapid class consequently do not change the readings.

In particular the fixed-diagram coefficient maps are multilinear maps of real liquid modules on the represented images, by the complete Schwartz rows and image descent of UC337 §4. More explicitly the estimates give maps on the added stages, killing the kernel in each variable, so right exactness of tensor gives the maps on their images. For the conservative quotient one may take the sum over the finite expression types at fixed external type, grade and precision, using tensors of the input images, then the common kernel of the test maps curried in all the other variables, using ordinary internal Hom. Use a fixed small system of stages and tests as for the inputs, taking compatible represented restrictions. Substitution of contexts proves descent before and after right exact tensoring in each slot. Equivalently on compact projective tests, lift locally, evaluate every closing test with arbitrary auxiliary inputs on common refinements and use the kernel argument of §4. Equality on scalar points alone is not the criterion. The comparison with actual outputs holds on the image of the **same** sum of tensor inputs under partial contraction, by testing its kernel after all continuations. No splitting of arbitrary quotient plots or derived internal Hom is required.

**Why actual relations still vanish on tensor inputs.** Fix a closed expression and grade $g$. Add to the scalar moderate graph the list of $N+1$ coefficient rows and a continuous remainder row vanishing at zero, with the equality to the actual scalar on every positive compact width interval after multiplication by the indicated powers. Use all ordinary jets as above. This is a closed graph on each stage. Since $\Lambda-g$ is a nonnegative integer, shifting the degree list, truncating and assigning the higher terms to the normalized remainder is continuous at fixed type. The estimates give a multilinear map of the input lift stages **into that graph**, including the actual scalar row by UC307. The compatibility equations hold on products of represented tests by §2, so the map factors through the liquid tensor by its universal property. On the graph the coefficient list kills the kernel of passage to the actual scalar class, by uniqueness on represented rapid lifts. It therefore factors through the graph's image in that class. Right exactness gives the same assertion on tensor products of input images, by lifting along the epimorphism from the tensors of stages. The argument also works on sums at the same $g$ by using the common scalar graph image.

In particular if a relation maps to zero under the actual partial operation, its tensor with any further inputs maps to zero under every complete contracted scalar by UC307. The preceding scalar factorization makes every corresponding coefficient test zero. This proves inclusion of kernels before currying, hence also after currying, without a finite-rank assumption on a liquid tensor. For pullbacks, include the tests on each pulled-back patch composed in the hole with pullback, and sheafify locally. The same proof then holds on every such patch.

Ordinary pullback commutes with the formulas. Differentiation acts by the finite Leibniz rule with width fixed. For example if a family tests to zero identically, differentiating a test shows its derivative in the hole tests to zero as well, since terms differentiating the other arguments are themselves allowed tests. Here an ordinary derivative has the same assigned input index, with zero initial coefficients allowed. All claims concern actual compatible jets. A physical pair still removes two slots, regardless of the number of auxiliary integration variables. The factor $\hbar$ restores the total weight $n+2k$ for a quantum pair.

The closed physical scalar belongs to $E_0$ by actual UC307 operations. Coefficient multiples of fixed powers belong to $E_0$ by [UC304](POLYNOMIAL_BAND_HISTORY_CRITERION_UC304.md). The uniform expansion through degree zero therefore gives a residual in the terminal domain of [UC328](SCALAR_READOUT_AND_UNIFORM_LIMITS_UC328.md) after the stated scalar subtractions. A product of disconnected diagrams must retain the powers of its factors until multiplied. In particular, the algorithm does not multiply independently extracted finite parts.

## 6. Two undifferentiated Wick links

Use two diagonal two-slot entries with one input and one output apiece, all even. For $\rho,\sigma$ smooth and compactly supported take $\rho(z)\delta(y-z)$ and $\sigma(z')\delta(y'-z')$, allowing fixed powers of width. Use each output on the other input by a retained Wick link. These are admitted by UC304.1 since the compact distributions have fixed finite order, regulator Euler derivatives only multiply their powers by constants, and one additional polynomial loss gives continuity at the tail. Their auxiliary rows before powers are exactly $\rho(z)\kappa_1(v)$ and $\sigma(z')\kappa_1(v')$, while their physical Wick responses have linear tails. No derivative is applied to either link.

Strip off the assigned powers and write $F(r)=\int\rho(z)\sigma(z-r)\,dz$. The actual integral and its first two contributions are

$$
 \begin{aligned}
 I_\epsilon&=\int F(r)P_\epsilon(r)^2\,dr,\\
 I_\epsilon&=\frac14\int F(r)r^2\,dr
       +\frac{2\epsilon^3}{3\sqrt{\pi}}F(0)+O(\epsilon^5).
 \end{aligned}
 \tag{UC340.6}
$$

To check the contact independently of the gap rule, put $Q(s)=P_1(s)^2-s^2/4$. For independent standard normals $X,Y$ this is one quarter of the expected difference between $|(s+X)(s+Y)|$ and $(s+X)(s+Y)$. The integrand is zero outside the interval between $-X$ and $-Y$, and inside equals twice the product of distances to the endpoints before the factor $1/4$. Consequently $Q$ is nonnegative and even with all absolute moments finite, by Gaussian moment bounds. Its integral is $\mathbb E|X-Y|^3/12=2/(3\sqrt{\pi})$ since $X-Y$ has variance two. Now the correction to the first integral is exactly $\epsilon^3\int F(\epsilon s)Q(s)\,ds$. Taylor's formula, evenness and the second moment give (UC340.6).

- Two disjoint nonnegative nonzero bumps have a strictly positive first term. Keeping only coincident positions would erase it. The correction is rapid by the moment bounds and the support gap.
- Let $\rho=\sigma$ be the second derivative of a nonzero smooth compact bump, normalized to have $L^2$ norm one. Its zeroth and first moments vanish, so expansion of $(z-z')^2$ gives zero first term, while $F(0)=1$. Multiply just one entry by $\epsilon^{-3}$. Now the ordinary limit is $2/(3\sqrt{\pi})$, whereas using the limiting cusp on both edges would give exactly zero. In (UC340.1) we have $D=0$, $c=V=2$, $w=0$, and $\Lambda=-3$. The order-three coefficient is essential to the calculation.
- For a direct way to realize that cancellation, take three translates of the same nonzero compact bump at equally spaced positions with coefficients $1,-2,1$ in each entry, then normalize each resulting function as above. This has the same two vanishing moments. Equivalently one second difference on a quadratic in $z-z'$ gives a constant, killed by the second difference in the other position. Again $F(0)=1$. The corresponding scalar limit is the same.
- A single retained self-pair on a diagonal input gives $\epsilon\int\rho/\sqrt{2\pi}$ directly, as predicted by $w=1$. With no retained links the rule is precisely the direct calculation. With three or more distinct bases, every subset of shrinking consecutive gaps occurs in §3, including all gaps small. No overlapping singular counterterms are multiplied.

## 7. Limits of the claim

This is a scalar composition theorem with intermediate records and a conservative observational quotient for one controlled class. It neither assigns a finite part to every open entry nor proves that a finite list of coefficients determines its original class. The existence and exact precision of a shorter faithful record for general open Wick networks are separate questions. Control of auxiliary transfers in all variables is essential to this proof. Multiple independent shrinking scales, general quantum closure on the new quotient, and an unconditional verdict for the original degree-two comparison have not been established.

## Frozen inputs

Protected parent e8c8d99e85b17cfaa9514fe6cc4e1f12696bb6da. These Git blobs bind the inputs.

| Source | Blob |
| --- | --- |
| 091 | c517fe1ae46bcaa9f4a3fc0e64381ae8096bfe27 |
| 096 | ee15ed47d90123bdd958dcb4a93cd51b428c1702 |
| 099 | bcdd5328c52361403b54c24c662c336bff4ce7ae |
| 105 | a8ce66ff0edec33e2aff299550fca2089d671033 |
| 108 | 587c15fd6e24f6e6b14de574ff878221cdbd5cb6 |
| 111 | b7b1e5f970904d6e7de065a4fedd382e212a3022 |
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
| UC316 | 2abaa3a9c3c60d4d380412626d5748f3f9a358f7 |
| UC318 | 3eda2e64798db0d388b649185e3b026f9d6db978 |
| UC319 | 472671e639ee499c854a35eb1a782e61f42aa769 |
| 028 | 1d55b85560e0dfb9b112b8b84a4298e58a8866c3 |
| UC147 | 3146b429b34d3193ca74c725f2874e9d6fb71d6b |
| UC213 | 6a25fd2afc927bac058f43548fd074e723a9f1df |
| UC222 | 2f980d97f19560f81b5616f7ca54483b8a44f4d0 |
| UC225 | 6a4b66cca7e9bc5c4e25ae420ad92ac46e1b3c8a |
| UC322 | 3d71674c65e399a838ff4f43f852eef565e86c50 |
| UC324 | 98f4adbf3972bb6d6bc88b927d7145a51d46cd9f |
| UC189 | cf0bc97c466bda4a584a67d7c64960c795d2d014 |
| UC325 | 42e22c89d8fee6d995aea511f7ce4c5282c746fc |
| UC327 | 58e72ac4be582d88718df1967451da80ebf3783e |
| UC328 | e1dbe78ba023c7692fb201e5d68a006cd0221e61 |
| UC330 | d3a71b91bd9f54b74bd6b2fd3ec7a4d49701c391 |
| UC331 | 122f9c9b0101e392d6225faff210b68d814afe0e |
| UC333 | 3a269b017a312556c887e42b984a32e5d3fb8f8b |
| UC334 | 05410f0fc4e7c0cdebedc9d73cf0288bd22901ec |
| UC336 | d71c9eb9fa5adaf5c2efbe00ec0f5ef0d328a910 |
| UC337 | b39d18e3e72e574fbc5ea526f3723c2d739468d9 |
| UC339 | f4552ef909746ec2ea95d8f51924651e3af3dff4 |
