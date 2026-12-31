# EXT-015 follow-on / UC298 candidate — affine histories in the completed factorized model

**Claim.** The faithful comparison from the whole-history source model of UC285 to the affine-source model of UC294 is an isomorphism of their actual cochain algebras. This is equality of evaluated sources before the common rapid quotient as well as after it, on the declared liquid and fixed-test ordinary axes. It identifies their vacua. Consequently the affine moment computation and derived physical gluing of UC294 already hold in UC285. The proof uses the completed projective coefficient spaces specified in UC285.1.

## 1. Completed one-slot coefficients encode a joint distribution

Fix a product of compact intervals in a finite real coordinate list, and a compact set $K$ inside that product. More generally the intervals can sit in larger, possibly disconnected opens, as long as each coordinate projection of $K$ is compactly contained in the required open. Choose fixed smooth coordinate cutoffs $\chi_j$ equal to one near those projections and with compact support in the required opens. Place their supports in the interior of a fixed product torus. Write $K_j$ for the support of $\chi_j$. For each finite $s$ there is a finite $m$ and a continuous real-linear lift

$$
H^{-s}_K
\longrightarrow
\widehat{\bigotimes}_{\pi,j} H^{-m}_{K_j}
\tag{UC298.1}
$$

of the inclusion into joint distributions by exterior evaluation. The case of no coordinates uses the scalar unit.

For the proof, periodize a distribution $S$ supported on $K$. Its Fourier coefficients $c_k(S)$ have a bound $C\|S\|_{-s}\langle k\rangle^q$ for some fixed finite $q\ge0$. This follows by testing with a fixed smooth cutoff times the Fourier character and bounding finitely many test derivatives. Use periodic characters $e_{j,k_j}$ normalized so that the distribution Fourier series is $\sum_k c_k(S)\prod_j e_{j,k_j}$. Each cutoff frequency has a bound

$$
\|\chi_j e_{j,k_j}\|_{H^{-m}(\mathbb R)}
\le C_{j,m}\langle k_j\rangle^{-m}.
\tag{UC298.2}
$$

Indeed its Fourier transform is a translate of the Schwartz function $\widehat{\chi_j}$ by a fixed multiple of $k_j$. Near that translate the Sobolev weight gives the stated decay. Away from it the Schwartz tail gives the same bound after choosing a sufficiently high decay order. Both estimates hold uniformly including bounded frequencies.

Send $S$ to the series with terms $c_k(S)\bigotimes_j(\chi_j e_{j,k_j})$. For $m>q+1$ the projective norm sum is bounded by $C'\|S\|_{-s}\prod_j\sum_{k_j}\langle k_j\rangle^{q-m}$. This proves convergence in the completed tensor and continuity of the lift. The formula may be written over the reals by pairing the conjugate frequencies and expanding each character into cosine and sine; the same projective bound holds up to a constant depending on the fixed number of slots. Exterior distribution testing is continuous on these fixed spaces, by the finite-order product estimate in UC285. Thus the evaluated series is $\prod_j\chi_j$ times the periodic distribution on its coordinate box, which equals $S$. In a one-slot R1 factor there are no nonzero partition conormals. Taking the full cone in 108.1 makes each $H^{-m}_{K_j}$ exactly an admissible fixed Sobolev stage. The construction imposes no partition-conormal exclusion on the joint distribution.

If a distribution order is increased, choose larger $m$ with the same box and cutoffs. On their common domain the Fourier series maps under the natural inclusions to the identical series in the larger tensor. This is a compatibility statement, with no need for injectivity of a completed tensor transition map.

## 2. Encode one entire affine history

Take the exact source data of (UC294.1). Let $M$ be the number of its original block coordinates, $n$ the number of retained coordinates, and $r$ the number of added affine edge factors. On the new coordinate list $(w,v,z)$ with these sizes use the compactly supported joint distribution

$$
S= \bigl(w\longmapsto (w,L(w),g_1(w),\ldots,g_r(w))\bigr)_*
       \left(\boxtimes_j T_j\right).
\tag{UC298.3}
$$

The pushforward is by compact transposition. For each fixed collection of input Sobolev orders, exterior testing and the finite chain rule give a uniform jointly continuous bound into a fixed negative Sobolev order on a fixed compact in the new list. This uses that each source factor has support in its fixed compact. Testing compactly on that support, the finite derivatives of the transposed test depend on only finitely many derivatives on a neighborhood of the image compact. Sobolev embedding on that neighborhood gives the required fixed order. No regulator enters this map.

The enlarged multiplier on the new coordinate list is the original scalar heat stage pulled back under $(w,v,z)\mapsto w$, multiplied by the ordinary Gaussian or Wick derivatives in differences $z_\ell-b_\ell$, where each auxiliary anchor $b_\ell$ has its own independent coefficient $\delta_0(b_\ell)$. The function is made compact by fixed cutoffs equal to one on the relevant joint support. Coordinate forgetting and the ordinary derivative edge multipliers are operations of 105.4 and 105.6, including when some $z_\ell$ or anchor values coincide. They provide one new fixed scalar stage and continuous maps on the input scalar stage. The multiplier is independent of $v$ on a neighborhood of the joint support and is smooth at positive regulator.

For retained physical derivatives one may replace $S$ by $\partial_v^\beta S$. This changes its finite Sobolev order and commutes with multiplication by all the actual edge factors and the original scalar coefficient since they are independent of $v$ there. If only the evaluated output has the required compact retained support in $U^n$, first multiply $\partial_v^\beta S$ by a fixed product cutoff in $v$ equal to one on a neighborhood of that output support and compactly supported in $U^n$. Under evaluation this is the cutoff times the original output, hence gives exactly that output. If the fixed source image already has compact retained projection in $U^n$, the same construction uses a cutoff equal to one on that projection. This ensures that each retained cutoff in (UC298.1) can be chosen compactly supported in $U$, also for disconnected $U$. Forgotten variables carry only the original compact requirement. No retained cutoff is needed in arity zero.

Apply (UC298.1) to this joint distribution and tensor with the anchor sources and the transformed scalar heat coefficient. This is an admitted UC285 source with the identity partition, the coordinate-forgetting map keeping exactly $v$, and zero remaining outer derivative order. On pure original inputs, at each positive regulator its value is exactly (UC294.1). In (UC298.3) the test uses the actual original heat multiplier at $w$ and every actual edge at $z_\ell=g_\ell(w)$; anchor testing sets $b_\ell=0$. Projection gives the actual $L_*$ with its transposed test, without a rank factor. The coefficient estimates for all steps are continuous on fixed stages and multilinear on the original independent factors and scalar stage. They extend to the completed projective coefficients before final evaluation. Equality extends too, by continuity of every actual positive-regulator distribution test on the completed stages. In particular the argument does not decompose a completed kernel as a finite sum of separable kernels.

The same fixed geometry, cutoffs and torus serve at each ordinary witness depth. Increase the Sobolev orders by a finite amount at each depth as needed. Fixed continuous maps preserve the whole-coefficient witnesses, their compact bounds and the cross-row relations, including for mixed parameter and regulator derivatives. Where witnesses are taken in relaxed order stages, the series compatibility in §1 and continuity of the heat-stage maps permit passage to common stages. Transported witnesses evaluate to the same full families and derivatives. Each continuous map on the complete locally convex coefficient stages is a morphism on the represented compact-parameter families. Equivalently, applying the continuous stage maps before the existing liquid images gives the reverse containment of the actual image objects. This argument uses maps on stages and sheaf image functoriality, not exact evaluation at an arbitrary profinite test or equality on real points alone. On the ordinary fixed-test axes use the same witness maps and the indicated parameter sheafification.

## 3. Consequences and hostile controls

The reverse image containment and the faithful inclusion in UC294 identify the evaluated images inside the same ambient moderate graph. Their intersections with the uniform derivative-rapid graph therefore agree. This isomorphism commutes with actual support inclusions, $Q$, Wick transport and the corresponding products, since these operations in both models are already defined by the same ambient formulas. The isomorphism holds at each weight and under the split weight completion. Arity zero identifies $C_A=C^\times$ as actual scalar quotient algebras, including their unit. Consequently UC294 computes the full UC285 cohomology and relative derived Wick products for all physical opens with this common scalar. This also transfers the ordinary algebra Čech and linear Weiss comparisons. The based collision reconstruction continues to use the map from the old collision algebra.

For a graph distribution supported on several intersecting edge diagonals the one-slot factors in the Fourier lift are smooth. The resulting completed tensor can evaluate to a joint distribution conormal to those diagonals. For instance coordinate observation of a one-slot compact density along $w\mapsto(w,w,-2w)$ gives a distribution supported on the joint graph, including through zero. Completion in the large negative orders permits the graph distribution without imposing the single-joint R1 conormal rule. A constant affine map produces the correct compact point jets by the same transposition. A regulator-dependent, nonseparable incident heat coefficient stays in its own scalar stage on the old $w$ variables. No projection of that multiplier into a stationary coefficient and no approximation in the rapid quotient is used. Same-variable products of overlapping singular counterterms are not performed.

This is an equality after the completion in UC285.1 and supplies no finite-separable representation. It does not restore the smaller power/log scalar family refuted by UC285.4, admit arbitrary prior mixed-family histories without the stated witnesses, or decide the original unconditional liquid support problem.

## Frozen inputs

| Source | Git blob |
| --- | --- |
| [UC294](AFFINE_SOURCE_QUANTUM_ALGEBRA_AND_GLUE_UC294.md) | 2e38377cbee82e756c39cbfe759c433358f9b6dd |
| [UC285](FACTORIZED_WHOLE_HISTORY_QUANTUM_ALGEBRA_UC285.md) | d5da4345bae3832f9beb6f17ad002e987e1b5431 |
| [105](GAUSSIAN_WICK_COLLISION_NORMAL_FORM_105.md) | a8ce66ff0edec33e2aff299550fca2089d671033 |
| [108](MIXED_R1_NORMAL_PROFILE_PUSHDOWN_108.md) | 587c15fd6e24f6e6b14de574ff878221cdbd5cb6 |
| [126](COMBINED_PARAMETER_LIQUID_REALIZATION_126.md) | 5b05c6147d237ca1d22e4dcbce9262b0f038c163 |
