# From the geometry of information to the arithmetic of relations

<p class="page-deck">Why the cost of copying a tensor index may constrain the algebraic relations among numbers: a mathematical reading of the November and December 2026 developments.</p>

**Research exposition · Visual editorial revision 16 December 2026.** A reading of six pinned manuscripts, with worked examples and conditional deductions. It is not an independent proof of the imported theorems. Companion essay: [The geometry of information](geometry_of_information.md).

**The central idea.** In November, the source papers measure the cost of sharing a label across a tensor network. In December, they propose that this cost survives carefully controlled arithmetic approximations. The resulting comparison machinery is used to constrain polynomial relations among periods, the numbers obtained by integrating algebraic differential forms.

For example, Schanuel's conjecture would imply that no nonzero polynomial with rational coefficients vanishes at the pair consisting of the base of the natural logarithm and the circle constant. The November and December papers propose a route from geometric cost to this kind of independence. The distinction between the route and the verified endpoints is essential.

<figure class="f379-plate atg-dependency" id="arithmetic-tensor-dependency-map" aria-labelledby="atg-map-title">
<div class="plate-number">Opening figure · Mathematical dependency map</div>
<div class="atg-map-title" id="atg-map-title">From geometric cost to transcendence</div>
<ol class="atg-map-stages">
<li>
<div class="atg-stage">
<strong>Euclidean tensor geometry</strong>
<p>How much must a network pay to share one label?</p>
<p class="atg-reference"><a href="#i-one-relationship-three-sites">Theorems 1.1 and 5.3 · Shared-label price</a></p>
</div>
<div class="atg-transition">
<strong>Two-error stability</strong>
<p>Theorem 1.1 and Corollary 1.2. Denominator bits negligible relative to congruence depth; vanishing relative norm error. Subexponential summand count for the wire bound.</p>
<p class="atg-evidence">General bound outside published Comparator scope.</p>
</div>
</li>
<li>
<div class="atg-stage">
<strong>Arithmetic tensor geometry</strong>
<p>Retain a structural lower bound despite two simultaneous errors.</p>
<p class="atg-reference"><a href="#ii-two-errors-neither-of-which-tells-the-whole-story">Two-error bound</a> · <a href="#iii-why-a-field-trace-needs-a-structural-bound">Trace transfer</a></p>
</div>
<div class="atg-transition">
<strong>Adelic comparison — a further construction</strong>
<p>Theorem A.1. Totally imaginary number field; positive parameter; distributions of local measurements.</p>
<p class="atg-evidence">Not inferred from the two-error inequality alone; outside published Comparator scope.</p>
</div>
</li>
<li>
<div class="atg-stage">
<strong>Adelic comparison</strong>
<p>A global height budget bounds the weighted expected local deficits.</p>
<p class="atg-reference"><a href="#iv-an-arithmetic-budget-for-structural-information">Exact deficit inequality</a></p>
</div>
<div class="atg-transition">
<strong>Simultaneous arithmetic transport</strong>
<p>Theorem H.1. Admissible weight-zero variations, height bound and finite test list; common choices of embeddings; prescribed ultrafilter limit.</p>
<p class="atg-evidence">General Hodge comparison outside published Comparator scope.</p>
</div>
</li>
<li>
<div class="atg-stage">
<strong>Arithmetic transport and monodromy</strong>
<p>Transport joint measurements; constrain the arithmetic orbit.</p>
<p class="atg-reference"><a href="#v-transport-the-relationships-together">Common embeddings</a> · <a href="#vi-from-transport-to-algebraic-independence">Theorems 5.5 and 6.1</a></p>
</div>
<div class="atg-transition">
<strong>Period-orbit containment</strong>
<p>Corollary 7.2 and Theorem 7.3. Compatibly presented systems at a number-field point; relations persist on the connected monodromy orbit.</p>
<p class="atg-evidence">General orbit theorem outside published Comparator scope.</p>
</div>
</li>
<li>
<div class="atg-stage">
<strong>Transcendence</strong>
<p>From orbit dimension to independence, with separate application arguments.</p>
<p class="atg-reference"><a href="#schanuel-periods-whose-endpoints-can-vary">Schanuel</a> · <a href="#odd-zeta-fixed-paths-many-words">Odd zeta values</a></p>
<p class="atg-evidence">Selected endpoints externally checked; this does not verify the full manuscript dependency chain.</p>
</div>
</li>
</ol>
<figcaption>The arrows show the source papers' proposed mathematical route, not independently established implications. Follow the links for exact statements and hypotheses; <a href="#ix-evidence-and-reading-order">Section IX</a> records the evidence boundary.</figcaption>
</figure>

## I. One relationship, three sites

A tensor is a multidimensional array: a matrix has two indices, while a three-way tensor has three. Its entries specify how the indices are related. A shared label is the simplest possible relation: the same index value occurs at several sites. Suppose three sites form an equilateral triangle of side one. Let $D_I(d)$ denote a tensor whose factors at sites in $I$ share one label from a set of size $d$:

$$
D_I(d)=\sum_{j=1}^{d}\bigotimes_{x\in I}e_j.
$$

<figure class="f379-plate atg-visual" id="atg-indices">
<div class="plate-number">Figure 1 · Two indices, then three</div>
<div class="atg-panels">
<div class="atg-panel"><strong>Matrix Aᵢⱼ</strong><img src="../../assets/oai26/arithmetic-tensor/03-matrix.svg" alt="A square array with row two column two highlighted." /><p>Two addresses locate an entry.</p></div>
<div class="atg-panel"><strong>Tensor Tᵢⱼₖ</strong><img src="../../assets/oai26/arithmetic-tensor/04-slices.svg" alt="Three matrix slices; row two column two in slice two highlighted." /><p>The third address chooses a slice.</p></div>
</div>
<figcaption>Illustration only. A tensor with three indices can be displayed as a stack of matrices. The same idea extends to more indices.</figcaption>
</figure>

Trivial factors at other sites are suppressed. A two-site diagonal is a wire. On the plane let $W(I)$ be half the perimeter of the convex hull, with the length convention for segments and zero for singletons. The November paper [Euclidean geometry in the asymptotic spectrum of tensors](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf) constructs compatible spectral measurements whose value on a shared label is $W(I)\log_2 d$.

The nonzero coefficients of this diagonal tensor occur precisely when all the participating indices agree. There are $d$ such entries. On a triangle, one common binary label costs $3/2$, not three: the invariant accounts for one shared relation rather than three independent pairwise relations. For independent diagonals the prices add. For a fixed placement $S$ of positive width the functional has the form $W(S)\log_2\phi_S(T)$, where $\phi_S$ is multiplicative under tensor products, additive on separate-block direct sums, and monotone under local linear restrictions. The price is not an ordinary tensor rank or the Shannon entropy of a random variable.

<figure class="f379-plate atg-visual" id="atg-triangle">
<div class="plate-number">Figure 2 · Same placement, different relationships</div>
<div class="atg-panels three">
<div class="atg-panel"><strong>One edge label</strong><img src="../../assets/oai26/arithmetic-tensor/05-edge.svg" alt="One shared binary label on the bottom edge of an equilateral triangle." /><p>One bit on one unit edge.</p><p><strong>Price 1</strong></p></div>
<div class="atg-panel"><strong>One common label</strong><img src="../../assets/oai26/arithmetic-tensor/06-common.svg" alt="All three sites connected to one common label a, with dashed placement triangle." /><p>One bit shared at all three sites.</p><p><strong>Price 3/2</strong></p></div>
<div class="atg-panel"><strong>Independent edge labels</strong><img src="../../assets/oai26/arithmetic-tensor/07-independent.svg" alt="Each of three triangle edges has a distinct binary label a, b, or c." /><p>Three independent bits.</p><p><strong>Price 3</strong></p></div>
</div>
<div class="atg-result"><strong>Observe:</strong> three sites sharing one label is not the same tensor as three pairwise labels. Replacing a bit by a label of 2ⁿ values multiplies its price by n.</div>
<figcaption>Source pricing theorem. The hub denotes one common index, not a wire network or an asserted optimal Steiner tree. The dashed triangle is the placement.</figcaption>
</figure>

A product of wires provides a supply of independent shared indices. Applying a linear map at each site cannot increase its price. Thus a network represented by such a restriction must supply at least the output price. This is a resource inequality for a specified algebraic model. In November the authors use geometric price comparisons in their arithmetic-circuit lower-bound arguments; the shared-label formula alone is not a lower bound for arbitrary Boolean gates.

**What ordinary rank misses.** The December paper (page 3) gives a useful test: compare the diagonal on three sites with the tensor

$$
U_d=\sum_{j=2}^{d}(e_1\otimes e_j\otimes e_j+
e_j\otimes e_1\otimes e_j+e_j\otimes e_j\otimes e_1).
$$

For $d\geq2$, each of the three flattenings of either tensor into a matrix has rank $d$: the rows at the singled-out site are nonzero and have disjoint supports. Yet $U_d$ is a sum of three wires, each with a fixed factor at the remaining site. On the unit triangle the spectral sum rule bounds its price by $\log_2(d-1)+(3/2)\log_2 3$, while the three-site diagonal has price $(3/2)\log_2 d$. At $d=256$, these are respectively less than $10.38$ and exactly $12$.

<figure class="f379-plate atg-visual" id="atg-equal-rank">
<div class="plate-number">Figure 3 · Identical cut ranks do not identify the tensor</div>
<div class="atg-panels">
<div class="atg-panel"><strong>Three-site diagonal</strong><img src="../../assets/oai26/arithmetic-tensor/08-diagonal.svg" alt="Four slices of a dimension-four tensor, with one diagonal entry per slice." /><p>All three flattening ranks: d</p><p>At d = 256: <strong>price 12</strong></p><div class="atg-price-track" aria-hidden="true"><div class="atg-price-fill" style="width:100%"></div></div></div>
<div class="atg-panel"><strong>Sum of three wires</strong><img src="../../assets/oai26/arithmetic-tensor/09-wire-sum.svg" alt="Four slices of the dimension-four tensor U; nonzero entries have one index one and the other two equal and greater than one." /><p>All three flattening ranks: d</p><p>At d = 256: <strong>price ≤ 10.372</strong></p><div class="atg-price-track" aria-hidden="true"><div class="atg-bound-fill" style="width:86.433333%"></div></div></div>
</div><div class="atg-result"><strong>Observe:</strong> each cut sees the same rank, yet the joint price separates the tensors at dimension 256.</div>
<figcaption>Exact support diagrams at d = 4; the price bars refer to d = 256 on a common scale. The hatched bar is an upper bound, rounded upward, not a measured price. Rank identities are elementary; prices are conditional on the source spectral rules.</figcaption>
</figure>

The ranks alone cannot distinguish these two tensors. The price bound does so because it measures the joint arrangement of the indices, not merely how much rank crosses each cut. This example uses the source's spectral rules; it is not a new proof of those rules.

The December question is different. **Does the same structural requirement survive when tensors are only approximately realized, and when the approximations are taken in different arithmetic worlds?**

## II. Two errors, neither of which tells the whole story

An integer divisible by $2^q$ is either zero or has absolute value at least $2^q$. The real absolute value and the dyadic divisibility measure different properties of the same integer. For instance, $2^{20}$ is large in the real norm and small in the 2-adic norm.

The first December paper [Arithmetic tensor geometry](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/paper.pdf), Theorem 1.1 and Corollary 1.2, extends this tension to placed tensors. Write a fixed product of shared labels as $Y$, with price $w(Y)$. Consider

$$
Y^{\otimes n}=Z_n+G_n+L_n.
$$

The approximant $Z_n$ has entries in $2^{-b_n}\mathbb Z$, where $b_n\geq0$ is an integer; $G_n$ has entries in $2^{q_n}\mathbb Z$, where $q_n\geq1$ is an integer. The remaining error $L_n$ is small in relative Frobenius norm (the square root of the sum of squared absolute values of its coefficients). Assume

$$
\frac{b_n}{q_n}\longrightarrow 0,\qquad
\frac{\lVert L_n\rVert_F}{\lVert Y\rVert_F^n}\longrightarrow 0.
$$

<figure class="f379-plate atg-visual" id="atg-two-errors">
<div class="plate-number">Figure 4 · Two different notions of error</div>
<div class="atg-node"><strong>Target: n copies of Y</strong></div><div class="atg-arrow" aria-hidden="true">↓</div><div class="atg-panels three">
<div class="atg-panel"><strong>Zₙ · dyadic approximation</strong><p>Denominator divides 2 raised to bₙ.</p></div>
<div class="atg-panel"><strong>Gₙ · congruence term</strong><p>Entries divisible by 2 raised to qₙ. Real size need not be small.</p></div>
<div class="atg-panel"><strong>Lₙ · norm error</strong><p>Small relative Frobenius norm. Need not respect the congruence.</p></div>
</div><div class="atg-node">Zₙ + Gₙ + Lₙ = target</div><div class="atg-arrow" aria-hidden="true">↓</div><div class="atg-node">Denominator bits / congruence depth → 0<br />Relative norm error → 0</div><div class="atg-arrow" aria-hidden="true">↓</div><div class="atg-node"><strong>Lower bound per copy survives</strong></div>
<figcaption>Schematic of Theorem 1.1 and Corollary 1.2. The three terms are added, not independent statistical errors. The hypotheses above and the fixed shared-index target matter. The wire-product conclusion also needs subexponentially many summands.</figcaption>
</figure>

The paper's finite two-error estimate uses the supremum $P$ over compatible planar spectral systems, the number $D_Y$ of entries of $Y$ (including zeros), and

$$
\alpha=\log_2(1+3\lVert L\rVert_F/\lVert Y\rVert_F),
\qquad \beta=\frac b{b+q}.
$$

For $\alpha+\beta<1$ it claims

$$
(1-\alpha-\beta)(P(Y)-P(Z))
\leq (\alpha+\beta)\mathrm{diam}(S)\log_2 D_Y+
W(S)\log_2 3.
$$

Apply the estimate to tensor powers, using $D_{Y^{\otimes n}}=D_Y^n$ and $P(Y^{\otimes n})=nw(Y)$. The two error parameters tend to zero, so division by $n$ gives

$$
\liminf_{n\to\infty}\frac{P(Z_n)}n\geq w(Y).
$$

For a sum of $m_n$ restrictions of wire products, the spectral direct-sum rule bounds the price by the largest wire price plus $W(S)\log_2 m_n$. If $\log_2 m_n=o(n)$, the extra term divided by $n$ tends to zero. Some wire product must therefore cost at least $nw(Y)-o(n)$. For the unit triangle, sharing $n$ common bits still requires at least $3n/2-o(n)$ units of wire capacity in one summand. The notation $o(n)$ denotes a quantity whose ratio to $n$ tends to zero.

The congruence error may have enormous real norm, while the small real error need not satisfy the congruence. Both must be controlled together. The denominator hypothesis and summand count are essential; this is not a theorem about arbitrary noisy circuits.

## III. Why a field trace needs a structural bound

For a number field $K$, the trace of an element is the sum of its conjugates. It sends algebraic integers to integers. The source's Section 1.3 and transfer theorems 16.4 and 16.7 apply it entrywise to tensors.

At a distinguished embedding, a tensor $T$ approximates an expensive target $Y$. At some other embeddings it may have a low-price polynomial description, even though its entries are large. Multiplication by a carefully chosen field element enforces divisibility on the trace, retains the target contribution and suppresses unwanted terms. Schematically,

$$
G=\mathrm{Tr}_{K/\mathbb Q}(\xi T)=Y+A+R,
\qquad Y=-A+G-R.
$$

Approximate $-A$ by a dyadic tensor $Z$, absorb the difference into the small real error and apply the preceding comparison. The important condition is a structural bound uniform in the polynomial parameters: a large coefficient at another embedding need not make the tensor expensive. The source imposes additional height, precision, growth and polynomial-certificate hypotheses; the displayed decomposition alone is not a transfer theorem.

<figure class="f379-plate atg-visual" id="atg-trace">
<div class="plate-number">Figure 5 · Many embeddings, one trace</div>
<div class="atg-node"><strong>Tensor T over the number field K</strong><br />Multiply by a chosen scalar ξ in K</div><div class="atg-arrow" aria-hidden="true">↓</div><div class="atg-panels three">
<div class="atg-panel"><strong>Distinguished embedding</strong><p>Retain the target contribution Y.</p></div>
<div class="atg-panel"><strong>Selected other embeddings</strong><p>Uniformly low-price descriptions contribute A.</p></div>
<div class="atg-panel"><strong>Remaining errors</strong><p>Unwanted terms and approximation errors contribute R.</p></div>
</div><div class="atg-arrow" aria-hidden="true">↓</div><div class="atg-node"><strong>Entrywise trace: G = Y + A + R</strong><br />Enforce divisibility on G</div><div class="atg-arrow" aria-hidden="true">↓</div><div class="atg-node">Y = −A + G − R<br />Approximate −A by Z and absorb the difference into the norm error.</div>
<figcaption>Schematic of the trace-transfer strategy, not a proof. At a complex place both conjugate embeddings contribute to the trace. The scalar choice, polynomial certificates, height and precision conditions in Theorems 16.4 and 16.7 are substantive obligations.</figcaption>
</figure>

For an elementary illustration, the element $3+2\sqrt{2}$ in the quadratic field has conjugate $3-2\sqrt{2}$. Their product is one and their trace is six. As positive integer powers increase, one conjugate grows and the other shrinks; the trace remains an integer. Knowing that one conjugate is small does not bound the trace. The tensor argument seeks control over the type of contribution as well as its magnitude.

## IV. An arithmetic budget for structural information

A place of a number field is a way to measure size: an archimedean absolute value comes from a real or complex embedding, and a finite place measures prime-ideal divisibility. An adelic comparison accounts for these measurements together. The next paper [Adelic comparison for tensors and Hodge filtrations](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/paper.pdf), Theorem A.1, constructs a global geometric functional $H$ over a totally imaginary number field $K$ and distributions of local functionals $P_v$ at every place $v$.

Let $n_v=[K_v:\mathbb Q_v]/[K:\mathbb Q]$ denote the normalized local-degree weight (with the usual archimedean convention). Let $F_v(T)$ be the Euclidean coefficient norm at infinity and maximum coefficient norm at finite places. In natural-log units, for each nonzero tensor and each positive parameter $\lambda$ the source asserts

$$
P_v(T)\leq H(T)+\lambda\log F_v(T),\qquad
\sum_v n_v(\mathbb E P_v(T)-H(T))\geq0.
$$

The first inequality holds throughout the support of the local distribution. Define the nonnegative deficit

$$
g_v(T)=H(T)+\lambda\log F_v(T)-P_v(T).
$$

Subtract the global inequality to obtain

$$
\boxed{\sum_v n_v\mathbb E g_v(T)
\leq \lambda h(T)},\qquad
h(T)=\sum_v n_v\log F_v(T).
$$

This is an elementary deduction from the stated theorem. The product formula for scalars becomes an inequality for structural measurements. For a scalar $c\ne0$, $H(c)=0$ and $P_v(c)=\lambda\log|c|_v$, so the sum is zero. For a tensor the gaps need not vanish; their total expectation is charged to height.

<figure class="f379-plate atg-visual" id="atg-budget">
<div class="plate-number">Figure 6 · Many places, one budget</div>
<div class="atg-panels">
<div class="atg-panel"><strong>Archimedean places</strong><p>Weighted expected local deficits</p><p>Euclidean coefficient norms</p></div>
<div class="atg-panel"><strong>Finite places</strong><p>Weighted expected local deficits</p><p>Maximum coefficient norms</p></div>
</div><div class="atg-arrow" aria-hidden="true">↓</div><div class="atg-node"><strong>Sum of all weighted expected deficits</strong><br />Every summand is nonnegative</div><div class="atg-arrow" aria-hidden="true">↓</div><div class="atg-node"><strong>At most λ × logarithmic height of T</strong></div><div class="atg-ledger" role="img" aria-label="Schematic global budget divided into three nonnegative weighted expected local deficits and an unused remainder. Widths are arbitrary.">
<div class="atg-ledger-used">place 1</div><div class="atg-ledger-used">place 2</div><div class="atg-ledger-used">other places</div><div class="atg-ledger-slack">unused</div>
</div>
<div class="atg-result">The local deficits draw from one budget. The ledger is schematic, with no numerical scale.</div>
<figcaption>Elementary deduction from the stated adelic theorem A.1, with the exact inequality above. The diagram depicts a bound on the sum of expectations, not a pointwise bound on arbitrary local samples. No invented numerical budget is shown.</figcaption>
</figure>

For a matrix $\mathrm{diag}(1,p^m)$ at two sites a unit apart, with prime $p$ and positive integer $m$, the source gives $H=\log 2$ and, at a place above $p$,

$$
P_v=\log(1+p^{-m\lambda}),\qquad
g_v=\log\frac{2}{1+p^{-m\lambda}}.
$$

All these matrices have rank two in characteristic zero and rank one modulo $p$. The gap distinguishes congruence depths and approaches $\log 2$, not infinity. The rank is a discrete verdict; the local measurement supplies a continuous scale of loss.

<figure class="f379-plate" id="atg-deficit">
<div class="plate-number">Figure 7 · Same rank, different arithmetic deficit</div>
<picture><source media="(max-width: 600px)" srcset="../../assets/oai26/arithmetic-tensor/11-deficit-compact.svg" /><img src="../../assets/oai26/arithmetic-tensor/01-deficit.svg" alt="The deficit for a diagonal matrix with entries one and two to the m, plotted for m from zero to twelve, increases toward log two while the rank mod two is one for every positive m." /></picture>
<figcaption>Illustrative values for the source's two-site formula at prime two and parameter one, in natural-log units. The curve is a consequence of the stated formula, not numerical evidence for the general comparison theorem.</figcaption>
</figure>

## V. Transport the relationships together

A Hodge filtration is a nested sequence of subspaces. Changing a basis can preserve the flag or move vectors between its levels. The December paper encodes filtrations in finite dyadic lattice quotients, compares movements by an entropy-related metric, and uses height to select embeddings.

Theorem H.1 concerns polarized integral variations of weight zero on punctured lines. Under H1a–H1c, including the stipulated height bound and admissibility requirements, it selects one embedding from each packet and auxiliary data at each scale. The same choices serve the prescribed finite list of admissible tests. For every test the normalized squared displacement has the same limit along the prescribed nonprincipal ultrafilter. An ultrafilter specifies a consistent limiting comparison along the scales; it does not assert ordinary convergence. The theorem also bounds the common limiting displacement below by a normalized conditional entropy of transported digits. Neither arbitrary embeddings nor arbitrary flags are asserted to be interchangeable.

Why is the simultaneous choice decisive? Here is a finite calculation independent of the source theorem. Put $R=\mathbb Z/8\mathbb Z$ and consider subgroups

$$
A=R(1,0),\quad B=R(0,1),\quad C=R(1,1)\subset R^2.
$$

Let $r_1,r_2$ read the first and second coordinates. Each subgroup has eight elements. The first row vanishes on $B$; the second vanishes on $A$. Choosing a different subgroup for each row makes both measurements separately zero. There is no nonzero subgroup on which both coordinate rows vanish.

For any subgroup $D$, the joint row map has kernel $D\cap\ker r_1\cap\ker r_2$. Counting its fibers gives

$$
|D|\leq |r_1(D)|\,|r_2(D)|\,
|D\cap\ker r_1\cap\ker r_2|.
$$

The inequality requires both rows to act on the *same* subgroup. On $C$ each image has eight elements but the joint image has only eight, not sixty-four. Thus separate image sizes can also overcount joint capacity. This elementary example explains the logical role of simultaneous transport; it is not a proof of H.1.

<figure class="f379-plate atg-visual" id="atg-joint">
<div class="plate-number">Figure 8 · Separate choices versus one common choice</div>
<div class="atg-panels three">
<div class="atg-panel"><strong>A · horizontal</strong><img src="../../assets/oai26/arithmetic-tensor/12-horizontal.svg" alt="Eight points along the horizontal axis; coordinate images have sizes eight and one." /></div>
<div class="atg-panel"><strong>B · vertical</strong><img src="../../assets/oai26/arithmetic-tensor/13-vertical.svg" alt="Eight points along the vertical axis; coordinate images have sizes one and eight." /></div>
<div class="atg-panel"><strong>C · diagonal</strong><img src="../../assets/oai26/arithmetic-tensor/14-diagonal.svg" alt="Eight diagonal points; each coordinate image has size eight." /></div>
</div><div class="atg-panels">
<div class="atg-panel"><strong>Separate choices</strong><p>First coordinate vanishes on B. Second coordinate vanishes on A.</p><p>Both tests can separately return zero.</p></div>
<div class="atg-panel"><strong>One common choice</strong><p>Both coordinates vanish together only at the zero vector. No eight-element subgroup works for both.</p></div>
</div><div class="atg-result"><strong>Observe:</strong> C has eight joint outcomes, not sixty-four. Two marginal image sizes do not determine their simultaneous realization.</div>
<figcaption>Exact finite example modulo eight, not a demonstration of Theorem H.1. The diagram isolates the quantifier: a common object must serve the prescribed tests.</figcaption>
</figure>

## VI. From transport to algebraic independence

The third December paper [Monodromy and algebraic relations among periods](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/paper.pdf) links the arithmetic transport mechanism to period matrices.

A period is an integral of an algebraically specified differential form over an appropriate cycle or path. A period matrix records the comparison between rational Betti data (cycles) and algebraic de Rham data (differential forms). Monodromy describes the transformations of these data under continuation; here the arithmetic action comes from the dyadic Galois representation. For compatibly presented systems in the paper's scope, Theorem 6.1 claims a rational orbit span with a controlled dyadic lattice index. Corollary 7.2 uses a fixed-line test: if the Galois translates of an integral Betti row span the dual after every finite extension, no nonzero algebraic de Rham vector can be killed by that row after comparison.

The idea is to assign arbitrarily high filtration index to a putative kernel line. The row vanishing would force a high mean filtration order, whereas the comparison and joint-kernel estimate bound that mean independently of the assigned index. For polynomial relations the proof works with sums of tensor powers, so monomials become coordinates of a larger linear representation.

Theorem 7.3 claims that the connected dyadic algebraic monodromy group descends to a rational group $G$ in Betti coordinates. Writing $M=c^{-1}$ for the inverse comparison matrix, it asserts

$$
P(M)=0\quad\Longrightarrow\quad
P(gM)=0\quad\text{for all }g\in G(\mathbb C)
$$

for every polynomial with algebraic coefficients. Consequently the algebraic locus of $M$ contains the full orbit $GM$. Right multiplication by invertible $M$ identifies the orbit with $G$, so

$$
\mathrm{trdeg}_{\overline{\mathbb Q}}
\overline{\mathbb Q}(M)\geq\dim G.
$$

<figure class="f379-plate atg-visual" id="atg-orbit">
<div class="plate-number">Figure 9 · A relation must persist on the orbit</div>
<div class="atg-panels">
<div class="atg-panel"><strong>Containment</strong><img src="../../assets/oai26/arithmetic-tensor/10-orbit.svg" alt="Abstract locus enclosing an orbit curve with marked points M and gM." /><p>Relations vanishing at M also vanish at every gM.</p></div>
<div class="atg-panel"><strong>Dimension consequence</strong><div class="atg-node">Orbit is contained in the algebraic locus</div><div class="atg-arrow" aria-hidden="true">↓</div><div class="atg-node">Locus dimension ≥ orbit dimension</div><div class="atg-arrow" aria-hidden="true">↓</div><div class="atg-node"><strong>Transcendence degree ≥ dim G</strong></div></div>
</div>
<figcaption>Conditional illustration of Theorem 7.3 and its elementary dimension consequence. The drawn curve is not a literal group or a dimensional calculation. Orbit containment is the substantive source theorem.</figcaption>
</figure>

The dimension deduction is elementary once the orbit containment is granted. For example, when $G=\mathrm{GL}_2$, the orbit has dimension four. A polynomial in four entries vanishing on that orbit vanishes on the open set of invertible matrices and hence identically. This gives four algebraically independent entries, conditionally on the source's comparison theorem. The paper applies this to periods and quasiperiods of a non-CM elliptic curve using Serre's open image theorem.

The hard step is not counting four dimensions. It is proving that arithmetic symmetry genuinely propagates complex polynomial relations. Ordinary Galois action on algebraic coefficients alone does not provide this assertion for transcendental periods.

## VII. Two routes into transcendence

### Schanuel: periods whose endpoints can vary

The paper [Schanuel's conjecture](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Schanuels-conjecture-December-11-2026/paper.pdf) formulates the target as

$$
\mathrm{trdeg}_{\mathbb Q}
\mathbb Q(z_1,\ldots,z_m,e^{z_1},\ldots,e^{z_m})
\geq\mathrm{rk}_{\mathbb Q}(z_1,\ldots,z_m).
$$

The right side counts rationally independent arguments: no nontrivial rational linear combination vanishes on a basis of their span. The left side counts algebraically independent quantities among the arguments and exponentials together: no nonzero polynomial with rational coefficients vanishes on such a subtuple. The latter is a much stronger condition.

The authors represent $z$ as the period of $du/u$ along the path $u(t)=e^{tz}$ from $1$ to $e^z$. If the endpoints are algebraic, the fixed-line test on tensor powers of the associated path systems is the proposed mechanism excluding additional polynomial relations among logarithms. For transcendental endpoints the argument requires families, not just a fixed motive.

The paper's Theorem 1.5 claims complex-linear independence of the following Kähler differentials whenever the arguments are rationally independent:

$$
\omega(z)=dz-\frac{d(e^z)}{e^z}.
$$

Here $d$ is the universal algebraic derivation, not analytic differentiation. It does not obey the analytic chain rule for an arbitrary transcendental function. Let $K=\mathbb Q(z_1,\ldots,z_m,e^{z_1},\ldots,e^{z_m})$. The complex span of its differentials has dimension $\mathrm{trdeg}_{\mathbb Q}K$: take a transcendence basis and use separability in characteristic zero. Since all the $\omega(z_j)$ belong to that span, the claimed independence implies Schanuel.

To establish differential independence, the source approximates local analytic branches by algebraic points and uses the arithmetic orbit and mean-order bounds of the monodromy paper. The proof outline compares polynomial spaces on an arithmetic group of dimension $h$, with size of order $d^h$ at degree $d$, against jets on a putative proper intersection. Truncating orders at $Ld$ would force mean order at least $Ld-O_L(1)$, while arithmetic comparison gives an upper bound $Cd$ independent of $L$. The contradiction for $L>C$ forces a group germ into the local image. A residue argument then supplies a direction excluded by a minimal differential-rank counterexample. This is the source's Sections 2 and 4–7 mechanism, not a deduction from the two-error estimate alone.

An accessible conditional consequence is the independence of $e$ and $\pi$. Apply Schanuel to $1,i\pi$, which are rationally independent. Their exponentials are $e,-1$; adjoining $i$ does not change transcendence degree. The lower bound two forces $e,\pi$ to be algebraically independent. That is substantially stronger than proving each transcendental separately.

### Odd zeta: fixed paths, many words

The companion [Algebraic independence of odd zeta values](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026/paper.pdf) uses a different route. Products of zeta values reduce to linear combinations of multiple zeta values. For instance

$$
\zeta(3)^2=2\zeta(3,3)+\zeta(6).
$$

Separate the summation pairs into two triangles and the diagonal to verify this identity.

Brown's motivic algebra is an algebraic model for the iterated integrals underlying multiple zeta values. It has a basis indexed by words of twos and threes. The numerical period map sends motivic symbols to actual integrals. A motivic basis alone does not prove that the corresponding numerical values are independent; an additional relation might lie in the kernel of the period map.

At each finite weight cutoff $N$, the source represents motivic values as functions on a comparison torsor $T_N$, with a period point $P_N$ and Betti tensor-automorphism group $H_N$. A torsor is a space of compatible comparison isomorphisms on which the group acts freely and transitively: every comparison is obtained from any fixed one by a unique group element. Its argument invokes the orbit bound on smooth-cohomology presentations of the path objects, and seeks equality of the connected arithmetic monodromy group with $H_N$. For this equality it uses density in the cyclotomic quotient and non-splitting of Tate extensions modulo all dyadic powers. These are separate mathematical obligations. Conditional on them, the orbit is the whole torsor, so every polynomial relation at the period point is a motivic relation. The period map becomes injective at each finite cutoff.

The claimed result includes the numerical Hoffman basis and joint algebraic independence of $\pi,\zeta(3),\zeta(5),\ldots$. For the basis count, append either a two or a three to a shorter word. With $d_0=1$ and negative-index counts zero,

$$
d_w=d_{w-2}+d_{w-3},\qquad
\sum_{w\geq0}d_wt^w=\frac1{1-t^2-t^3}.
$$

There are twelve such words of weight twelve: six twos, four threes, and ten arrangements of three twos and two threes. Counting the words is elementary; identifying them as a numerical basis is the claimed transcendence advance.

<figure class="f379-plate atg-visual" id="atg-two-routes">
<div class="plate-number">Figure 10 · Two applications, distinct proof obligations</div>
<div class="atg-node"><strong>Comparison, transport and arithmetic orbit machinery</strong></div><div class="atg-arrow" aria-hidden="true">↓</div><div class="atg-panels">
<div class="atg-panel"><strong>Schanuel</strong><div class="atg-node">Vary exponential endpoints</div><div class="atg-arrow" aria-hidden="true">↓</div><div class="atg-node">Exclude a differential-rank deficit</div><div class="atg-arrow" aria-hidden="true">↓</div><div class="atg-node">Transcendence-degree bound</div></div>
<div class="atg-panel"><strong>Odd zeta values</strong><div class="atg-node">Motivic iterated integrals</div><div class="atg-arrow" aria-hidden="true">↓</div><div class="atg-node">Identify arithmetic monodromy with tensor automorphisms</div><div class="atg-arrow" aria-hidden="true">↓</div><div class="atg-node">Period-map injectivity; numerical Hoffman basis</div></div>
</div>
<figcaption>Summary of the two source strategies. Shared machinery does not make either application automatic. The endpoint statements have selected external checks; this figure is not evidence for the full dependency chain.</figcaption>
</figure>

## VIII. What GCL should extract

The connection to [Structural Capacity Calculus](../scc.md) is not that arithmetic height is a Boolean gate count. The shared idea is that the object of comparison must preserve the relationships that an eventual test requires jointly.

| Mechanism | Mathematical obligation for transfer |
| --- | --- |
| Geometric price | Specify representations, allowed maps and a monotone charging the actual resource. |
| Two-error stability | Prove the obstruction survives the permitted errors, denominator growth and number of alternatives. |
| Adelic deficit | Find a global budget for nonnegative local defects rather than assume independent local bounds compose. |
| Simultaneous transport | Preserve the same object under all required tests, including the cost of selection or discovery. |
| Period orbit | Prove that the admissible action preserves relations; only then derive necessary independence from orbit dimension. |

A bounded next study is to reconstruct Theorem 1.1 and its dyadic two-error proof in Sections 6–8 before attempting a general adelic theorem. Begin with bipartite matrices, where rank and minors provide exact controls, then compare three-site diagonal targets against sums of wire products. Retain denominator, congruence, relative norm and summand-count parameters. A valuable outcome would be a verified robust capacity bound in a defined model, or a concrete counterexample to a proposed extension.

The next distinct review obligation is transport theorem H.1 and its use in the monodromy paper's Theorems 5.5, 6.1 and 7.3. These are the hinges joining November to December. Testing one local observable at a time cannot replace their common-embedding quantifier.

## IX. Evidence and reading order

The six PDFs linked above were matched to the November 24 and December 12 catalogue Git blobs before text extraction. Several of the December PDFs are dated internally 9 December and were released on 12 December. The editorial pass retains those exact source editions. The [publisher's Family 382 formal scope](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/docs/382.md) explicitly excludes general tensor bounds, adelic Hodge comparison, the monodromy theorem for periods and Mumford–Tate from the Comparator statements. It includes named complex and dyadic transcendence statements, including Schanuel and the Hoffman basis.

The dated [complex checks](https://math.mit.edu/~drew/schanuel/) and [p-adic and zeta checks](https://math.mit.edu/~drew/leopoldt/) report external verification of selected targets, with all named challenge checks now reported passing. The 19 December complex report records a memory-limited supplementary single-process Lean replay, with lean4lean passing; the 14 December p-adic report records all checks passing. These do not independently verify the manuscript dependency chain reconstructed here. The [Family 382 reference page](https://grandchallenge.ai/MATH-PROGRAMME/oai26/families/382/) links all eight December manuscripts. The [14 December extension](https://grandchallenge.ai/MATH-PROGRAMME/oai26/families/385/) introduces simultaneous adelic comparison and absolute spectral height inequalities with applications to perfect powers. See the [development dossier](../MATHEMATICAL_DEVELOPMENTS.md); the new proof mechanisms are not reconstructed here. The remaining papers on Leopoldt and Gross–Kuz’min, p-adic Schanuel and Mumford–Tate merit further source reading; this chapter does not reconstruct those proofs.

The original deficit and subgroup plates are reproduced by the [companion renderer](https://github.com/grandchallenge/MATH-PROGRAMME/blob/main/docs/assets/oai26/arithmetic-tensor/render.py). They check local example calculations only. No new Lean replay, novelty determination, unrestricted Boolean bound, or independent GCL certification is asserted.

The additional geometry plates have a [deterministic vector renderer](https://github.com/grandchallenge/MATH-PROGRAMME/blob/main/docs/assets/oai26/arithmetic-tensor/render_pedagogy.py). The [visual production brief](https://github.com/grandchallenge/MATH-PROGRAMME/blob/main/governance/oai26_documentary/ARITHMETIC_TENSOR_VISUAL_BRIEF.md) records the editorial design and finite Wolfram checks.
