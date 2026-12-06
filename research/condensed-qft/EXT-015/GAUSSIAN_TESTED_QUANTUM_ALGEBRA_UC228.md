# EXT-015 follow-on / UC228 — a quantum algebra of Gaussian-tested physical observables

**Candidate theorem.** In the one-dimensional free scalar, the records obtained by testing every physical slot with a moving Gaussian at the common regulator form a graded quantum algebra at all formal weights. Independent inputs may have overlapping physical supports. The actual free differential and Wick contractions act on these records and induce the square-zero quantum differential, the associative Wick product and its signed coherence. The original moderate graph maps to this algebra by the physical Gaussian tests. A fixed weak rapid quotient alone cannot also support unrestricted exact sharing of a source coordinate.

## 1. Physical observable records and their equality

Fix the original real liquid exponent, grading and Gaussian normalization of [111](RENORMALIZED_QUANTUM_STRUCTURE_111.md). Let $U$ be an open set of the physical line. At arity $n$ take finite labelled parity components of compactly supported actual distribution families on $U^n$, with the common positive regulator. On each compact support stage require a fixed finite physical negative Sobolev order and a polynomial regulator bound for each mixed row. Parameter graphs may be ordinarily smooth, or a fixed resolved conormal graph on common compact parameter patches as in UC219. Form the complete underlined mixed graphs and their filtered union by increasing Sobolev orders, polynomial losses and compact supports. The allowed arity-zero moderate graph has no physical variable. For all arities use extension by zero from the compact support to the full line before the test.

For an actual distribution $F_\epsilon$ in the physical coordinates $x=(x_1,\ldots,x_n)$ define its Gaussian observation at free centres $c=(c_1,\ldots,c_n)$ by

$$
(\mathcal G_n F)_\epsilon(c)=
 \left\langle F_\epsilon(x),\prod_{i=1}^n\kappa_\epsilon(c_i-x_i)\right\rangle .
$$

In arity zero this is the actual scalar record. These are actual smooth tests at positive regulator. Each physical jet on a field slot therefore acts on the corresponding Gaussian test. Equivalently one can use the labelled pairing against the moving probe of complementary parity, with the fixed sign of that matching. This observation concerns the physical slot distribution, so equal source presentations induce identical observations. It uses no new spacetime coordinates.

Let $\mathscr A_n(U)$ be the liquid image of this observation in its derivative-rapid quotient, including the parameter rows. By [UC222](HIDDEN_GAUSSIAN_WICK_RECORD_UC222.md) with no unprobed coordinate, the kernel of this observation consists exactly of actual families whose Gaussian convolution is rapid in a fixed finite weak Sobolev order for its value row on compact parameter stages. The row argument is the polynomial moderation and finite-difference interpolation of UC213. Tests can be localized to physical centres in a compact neighborhood of the support in $U^n$. Indeed each centre outside that neighborhood contributes only the Gaussian tail in at least one coordinate; a fixed support cutoff gives rapid uniform and integrable tail bounds there. For a disconnected $U$ one uses compact neighborhoods inside $U^n$, covered by finitely many boxes. Thus the record and its equality are natural under open inclusions. The liquid image is an actual source quotient, without identifying an ambient subspace topology on its values.

## 2. Exterior products, derivatives and contractions

Use independent physical variables for different inputs. Gaussian testing the actual exterior product gives exactly

$$
\mathcal G_{n+m}(F\boxtimes H)
  =(\mathcal G_n F)\boxtimes(\mathcal G_m H).
$$

At fixed orders $s,t$ the independent-variable inequality of [UC147](SCALAR_OVERLAP_QUANTUM_COMPOSITION_UC147.md) bounds the right side in $H^{-(s+t)}$ by the product of the two input weak norms. A rapid factor and a moderate one therefore yield a rapid product at a fixed order. The actual exterior product is itself moderate, by the same inequality on its mixed rows and Leibniz. Thus the full relation holds on the output, uniformly on compact represented parameter plots. This uses independent coordinates even when their physical support sets intersect.

Spatial differentiation of any slot commutes with the Gaussian observation. It loses a fixed physical testing order, so the free differential $d$ of 111, applying $\partial_{x_i}^2$ to an odd slot with its Koszul sign, acts on $\mathscr A_n(U)$. Finite labelled permutations commute with componentwise Gaussian testing. For pair operations use the actual smooth factors $P_\epsilon(x_i-x_j)$ for two even slots and $\kappa_\epsilon(x_i-x_j)$ for the even–odd contraction, with the exact signs and normalization of 111. Derivatives from finite decorated slots are already included in the distribution tests. These multipliers preserve the observational kernel by UC222 for linear hidden differences, or by [UC225](NONLINEAR_HIDDEN_WICK_OBSERVATION_UC225.md) more generally when the same graph is written in allowed smooth hidden coordinates. Actual projection deleting the contracted positions agrees with integrating their observation centres, because each Gaussian has mass one. The tail estimate proves rapidness of this integration on the whole observed difference. This is exactly the partial projection map of UC222. The source support after projection stays compact in the remaining positions. The ordinary parameter and regulator moderation bounds follow from the actual smooth multipliers, the fixed compact proper projection and the finite spatial derivative losses.

Exterior products, derivatives and contractions here are continuous on fixed complete stages with the indicated refinements. On profinite covers representatives of the actual image lift locally, and the estimates show their transformed differences vanish in the same rapid quotient. In the bilinear case the liquid tensor preserves the cokernels in both variables. Thus the operations on $\mathscr A_n$ are liquid maps, including on actual sums whose rapidness results from cancellation.

## 3. The graded quantum algebra

Take the graded symmetric kernels and formal completion with total weight $w=n+2k$ for the factor $\hbar^k$. The classical multiplication $\mu_{\mathrm{cl}}$ is the graded symmetrized exterior product. Its exact associativity, unit and permutation signs are those of UC147. Let $B$ be the signed even Wick operator and $\Delta$ the signed even–odd Gaussian operator of 111. Each induces a closed operation on the new observation records. At every positive regulator their graded identities follow from the ordinary distribution tests and $P_\epsilon''=\kappa_\epsilon$. The test identities of 111 apply to the compact distribution graphs since multiplication and projection there involve smooth positive-scale kernels and transpose derivatives only. In particular $[B,d]=\Delta$ with the 111 convention, and $[B,\Delta]=0$ on the graded sums of contractions. Distinct pair operations commute as graded operations, and terms sharing a deleted slot vanish in either order. Consequently the transported operations

$$
W=\exp(\hbar B),\qquad Q=WdW^{-1}=d+\hbar\Delta,\qquad
\mu_Q=W\mu_{\mathrm{cl}}(W^{-1}\otimes W^{-1})
$$

are defined on the actual observation quotient. The exponential is finite per labelled input and weight, since each contraction removes two slots and contributes one power of $\hbar$. They give $Q^2=0$ and the quantum derivation law by transport from the classical algebra. Associativity, graded commutativity and unit follow by the same transport. The labelled form cancels the internal factors and gives exactly the subsequent cross Wick contractions after exterior product, as in UC147. All the identities hold at every formal weight and pass to the weightwise product completion. The unit of the field-side algebra is the scalar constant class. Its scalar algebra can contain nonconstant regulator classes.

Open inclusions commute with the actual operations on the compact distribution graphs. In particular the separated-open maps obtained from these operations agree with the existing separated Wick maps on the earlier admitted sources under Gaussian testing. In mixed even–odd contractions across positively separated supports, every fixed derivative of the Gaussian is rapid. The argument supplies associative maps for the stated open sets and weights. A homotopy descent assertion for the enlarged image is a separate question.

## 4. Comparison and hostile control

Ordinary derivative-rapid differences have rapid Gaussian observation, by fixed-order Gaussian test bounds and positive convolution. Thus Gaussian testing is a natural algebra and cochain map from the original compact moderate quotient to this observation algebra, whenever that source quotient carries the stated Wick operations. On the admitted earlier expanding class, it also preserves the already defined physical finite readout: if two such records have the same Gaussian observation, then testing their difference against any fixed smooth compact physical test gives a rapid scalar family by smooth multiplier stability and terminal integration. Uniqueness of the earlier strong coefficients on each test gives equality of those coefficients. This is a compatibility on the earlier expanding sector. No joint finite readout of a general moderate family is asserted.

The physical observation retains normal-scale data even when a fixed smooth test loses them. For example in a compact physical patch take a nonzero Schwartz profile $f$ with every moment zero and the scaled family $\epsilon^{-1}f(x/\epsilon)$ with a fixed cutoff equal to one near zero. Taylor expansion gives rapidness for each fixed smooth compact test, with the required test order depending on the requested power. But testing with the Gaussian at $c=\epsilon y$ gives $\epsilon^{-1}(\kappa_1*f)(y)$ up to a rapid cutoff error on compact $y$ sets. The convolution is nonzero, by its nowhere-zero Fourier multiplier. The profile is retained by the observation. Conversely the full original weak rapid quotient can distinguish families discarded by this observation, as the actual hidden oscillatory witness of UC222 shows when used as one physical slot. Thus the new equality is chosen for the specified Wick calculation and Gaussian tests. It is strictly coarser on the ambient graph.

An attempted direct product in a shared source coordinate fails even for bounded compact primitives with actual Gaussian weights. Take a compact smooth cutoff $\chi$ equal to one near zero and put, for $z\ne0$,

$$
F_\epsilon(z)=\kappa_\epsilon(z)\chi(z)\cos(e^{1/|z|}).
$$

This is rapid already in the original fixed weak observation order for each regulator row. To see this on each half-line, put $\vartheta(z)=e^{1/|z|}$ and integrate by parts with the factor $(i\vartheta'(z))^{-1}$ against the compact test. This factor and its first derivative extend flatly at zero, so there is no boundary term. In $|z|\le\epsilon^\eta$, $0<\eta<1$, these factors beat every regulator power. On its complement the differentiated Gaussian tails are rapid. The estimate costs only the fixed first test derivative and the uniform bound on the test (a fixed $H^1$ order on a line suffices). Changing the regulator row costs fixed extra powers from the actual derivative of the Gaussian. The same proof works for the doubled phase and the squared Gaussian. The direct shared-coordinate square nevertheless satisfies

$$
\epsilon\int_{\mathbb R}F_\epsilon(z)^2\,dz
 \ \longrightarrow\ \tfrac12\int_{\mathbb R}\kappa_1(u)^2\,du>0 .
$$

Its constant part follows by scaling, and the doubled oscillation is rapid by the same one-derivative estimate. These are pointwise products of actual locally integrable positive-regulator densities, not singular counterterms. They occur on the present compact moderate graph, without a claim that the primitive has an earlier power/logarithmic readout. By contrast the exterior product of the two independent copies, followed by an actual regulated cross Wick edge $\kappa_\epsilon(z-\zeta)$ and integration of both coordinates, is rapid by Sections 2 and 3. The genuine Wick coupling and exact diagonal sharing are distinct operations.

**Limits and frozen sources.** This is a quantum algebra at the common positive regulator modulo rapid Gaussian observations of all physical slots. It does not identify an arbitrary retained source with its numerical finite part or identify the older stage-support diagram with the new one. Completed Weiss descent for the enlarged image, and source-coordinate operations that go beyond the actual physical Wick tests, need separate estimates. Frozen inputs are UC225 blob 6a4b66cca7e9bc5c4e25ae420ad92ac46e1b3c8a, UC222 blob 2f980d97f19560f81b5616f7ca54483b8a44f4d0 and 111 blob b7b1e5f970904d6e7de065a4fedd382e212a3022. The exterior estimate and labelled sign conventions use UC147 blob 3146b429b34d3193ca74c725f2874e9d6fb71d6b.
