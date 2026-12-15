# From the geometry of information to the arithmetic of relations

<p class="page-deck">Why the cost of copying a tensor index may constrain the algebraic relations among numbers: a mathematical reading of the November and December 2026 developments.</p>

**Research exposition · 14 December 2026.** This chapter reconstructs the dependency spine of six source-pinned manuscripts, with elementary worked examples and conditional deductions. It is not an independent proof of the imported theorems. Read it after [The geometry of information](geometry_of_information.md). Several December PDFs are internally dated 9 December and were released on 12 December.

<figure class="f379-plate atg-dependency" id="arithmetic-tensor-dependency-map" aria-labelledby="atg-map-title">
<div class="plate-number">Opening figure · Mathematical dependency map</div>
<div class="atg-map-title" id="atg-map-title">From geometric cost to transcendence</div>
<ol class="atg-map-stages">
<li>
<div class="atg-stage">
<strong>Euclidean tensor geometry</strong>
<p>Price the shared label: normalized mean width times its binary logarithmic size.</p>
<p class="atg-reference">Euclidean geometry · Theorems 1.1 and 5.3</p>
</div>
<div class="atg-transition">
<strong>Two-error stability</strong>
<p>Arithmetic tensor geometry · Theorem 1.1 and Corollary 1.2. Fixed product of shared labels; dyadic denominators small relative to congruence depth; vanishing relative Frobenius error. For the wire-length conclusion, subexponentially many summands.</p>
<p class="atg-evidence">Review: general bound outside published Family 382 Comparator scope; not independently reconstructed here.</p>
</div>
</li>
<li>
<div class="atg-stage">
<strong>Arithmetic tensor geometry</strong>
<p>Preserve the price obstruction under simultaneous Euclidean and divisibility errors. Field traces use uniform polynomial-certificate bounds.</p>
<p class="atg-reference">Arithmetic tensor geometry · Theorems 16.4 and 16.7; additional height, precision and growth hypotheses</p>
</div>
<div class="atg-transition">
<strong>Adelic comparison — a further construction</strong>
<p>Adelic comparison · Theorem A.1. Over a totally imaginary number field, for each positive parameter, construct local functional distributions whose expected nonnegative deficits share a global height budget.</p>
<p class="atg-evidence">Review: imported comparison theorem; not inferred from the two-error inequality alone.</p>
</div>
</li>
<li>
<div class="atg-stage">
<strong>Adelic comparison</strong>
<p>Local discrepancies cannot consume more than the common arithmetic height budget.</p>
<p class="atg-reference">See Section IV for the exact weighted deficit inequality.</p>
</div>
<div class="atg-transition">
<strong>Simultaneous arithmetic transport</strong>
<p>Adelic comparison · Theorem H.1, with H1a–H1c. Polarized integral weight-zero variations, prescribed height bound and admissible tests. A common pair of embeddings and auxiliary choices serves the entire finite list at each scale; equality in the prescribed ultrafilter limit.</p>
<p class="atg-evidence">Review: general Hodge comparison outside published Comparator scope; critical joint-choice quantifier.</p>
</div>
</li>
<li>
<div class="atg-stage">
<strong>Arithmetic transport and monodromy</strong>
<p>Compare filtration measurements on the same objects; control the rational orbit span and dyadic lattice index.</p>
<p class="atg-reference">Monodromy and algebraic relations among periods · Theorems 5.5 and 6.1</p>
</div>
<div class="atg-transition">
<strong>Period-orbit containment</strong>
<p>Monodromy · Corollary 7.2 and Theorem 7.3. Compatibly presented cohomological systems at a number-field point. Polynomial relations on the inverse comparison matrix persist on its orbit under connected dyadic algebraic monodromy, descended to a rational group.</p>
<p class="atg-evidence">Review: the general period-orbit theorem is outside published Comparator scope. The orbit dimension deduction is conditional on containment.</p>
</div>
</li>
<li>
<div class="atg-stage">
<strong>Transcendence</strong>
<p>Orbit dimension gives a lower bound on transcendence degree. Separate arguments are needed for varying exponential endpoints and for motivic period-map injectivity.</p>
<p class="atg-reference">Schanuel · Theorems 1.5 and 1.1; odd zeta values · Theorems 1.1 and 1.2</p>
<p class="atg-evidence">Selected downstream statements externally checked; this does not verify the full manuscript dependency chain.</p>
</div>
</li>
</ol>
<figcaption>Reading map, not a chain of independently established implications. The arrows identify source constructions and proof obligations; in particular A.1 is a further theorem, and Schanuel and the numerical Hoffman basis require their own application arguments. See Sections I–VII for exact statements and hypotheses and Section IX for pinned sources and verification boundaries. GCL's review priorities are two-error stability, the global deficit budget, simultaneous transport and orbit propagation.</figcaption>
</figure>

## I. One relationship, three sites

Suppose three sites form an equilateral triangle of side one. Let $D_I(d)$ denote a tensor whose factors at sites in $I$ share one label from a set of size $d$:

$$
D_I(d)=\sum_{j=1}^{d}\bigotimes_{x\in I}e_j.
$$

Trivial factors at other sites are suppressed. A two-site diagonal is a wire. On the plane let $W(I)$ be half the perimeter of the convex hull, with the length convention for segments and zero for singletons. The November paper [Euclidean geometry in the asymptotic spectrum of tensors](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf) constructs compatible spectral measurements whose value on a shared label is $W(I)\log_2 d$.

For independent diagonals the prices add. For a fixed placement $S$ of positive width the functional has the form $W(S)\log_2\phi_S(T)$, where $\phi_S$ is multiplicative under tensor products, additive on separate-block direct sums, and monotone under local linear restrictions. The price is not an ordinary tensor rank or the Shannon entropy of a random variable.

| Configuration | Price in the unit triangle |
| --- | ---: |
| One binary label on an edge | 1 |
| One binary label shared by all three sites | 3/2 |
| Three independent binary edge labels | 3 |
| A common label with $2^n$ values | $3n/2$ |

A network of wires and local linear contractions cannot have a smaller price than its output. This is a necessary inequality for a specified network model. In November the authors use such comparisons for arithmetic-circuit lower bounds, not unrestricted Boolean computation.

The December question is different. **Does the same structural requirement survive when tensors are only approximately realized, and when the approximations are taken in different arithmetic worlds?**

## II. Two errors, neither of which tells the whole story

An integer divisible by $2^q$ is either zero or has absolute value at least $2^q$. The real absolute value and the dyadic divisibility measure different properties of the same integer. For instance, $2^{20}$ is large in the real norm and small in the 2-adic norm.

The first December paper [Arithmetic tensor geometry](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/paper.pdf), Theorem 1.1 and Corollary 1.2, extends this tension to placed tensors. Write a fixed product of shared labels as $Y$, with price $w(Y)$. Consider

$$
Y^{\otimes n}=Z_n+G_n+L_n.
$$

The approximant $Z_n$ has dyadic entries with at most $b_n$ denominator bits; $G_n$ has integer entries divisible by $2^{q_n}$; the remaining error $L_n$ is small in relative Frobenius norm. Assume

$$
\frac{b_n}{q_n}\longrightarrow 0,\qquad
\frac{\lVert L_n\rVert_F}{\lVert Y\rVert_F^n}\longrightarrow 0.
$$

The paper's finite two-error estimate uses the supremum $P$ over compatible planar spectral systems, the number $D_Y$ of entries of $Y$, and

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

Apply the estimate to tensor powers, using $D_{Y^{\otimes n}}=D_Y^n$, and divide by $n$. If $Z_n$ is a sum of $2^{o(n)}$ restrictions of products of wires, then some wire product must have price at least $nw(Y)-o(n)$. The direct-sum penalty is at most $W(S)\log_2$ of the number of summands; hence it is sublinear.

The congruence error may have enormous real norm, while the small real error need not satisfy the congruence. Both must be controlled together. The denominator hypothesis and summand count are essential; this is not a theorem about arbitrary noisy circuits.

## III. Why a field trace needs a structural bound

For a number field $K$, the trace of an element is the sum of its conjugates. It sends algebraic integers to integers. The source's Section 1.3 and transfer theorems 16.4 and 16.7 apply it entrywise to tensors.

At a distinguished embedding, a tensor $T$ approximates an expensive target $Y$. At some other embeddings it may have a low-price polynomial description, even though its entries are large. Multiplication by a carefully chosen field element enforces divisibility on the trace, retains the target contribution and suppresses unwanted terms. Schematically,

$$
G=\mathrm{Tr}_{K/\mathbb Q}(\xi T)=Y+A+R,
\qquad Y=-A+G-R.
$$

Approximate $-A$ by a dyadic tensor $Z$, absorb the difference into the small real error and apply the preceding comparison. The important condition is a structural bound uniform in the polynomial parameters: a large coefficient at another embedding need not make the tensor expensive. The source imposes additional height, precision, growth and polynomial-certificate hypotheses; the displayed decomposition alone is not a transfer theorem.

For an elementary illustration, the element $3+2\sqrt{2}$ in the quadratic field has conjugate $3-2\sqrt{2}$. Their product is one and their trace is six. Raising to the power of order $n$ makes one conjugate grow and the other shrink; the trace remains an integer. Bounding only one conjugate cannot bound the trace. The tensor argument seeks control over the type of contribution as well as its magnitude.

## IV. An arithmetic budget for structural information

The next paper [Adelic comparison for tensors and Hodge filtrations](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/paper.pdf), Theorem A.1, constructs a global geometric functional $H$ over a totally imaginary number field $K$ and distributions of local functionals $P_v$ at every place $v$.

Let $n_v=[K_v:\mathbb Q_v]/[K:\mathbb Q]$ denote the normalized local-degree weight (with the usual archimedean convention). Let $F_v(T)$ be the Euclidean coefficient norm at infinity and maximum coefficient norm at finite places. In natural-log units, for $\lambda>0$ the source asserts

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

For a matrix $\mathrm{diag}(1,p^m)$ at two sites a unit apart, the source gives $H=\log 2$ and, at a place above $p$,

$$
P_v=\log(1+p^{-m\lambda}),\qquad
g_v=\log\frac{2}{1+p^{-m\lambda}}.
$$

All these matrices have rank two in characteristic zero and rank one modulo $p$. The gap distinguishes congruence depths and approaches $\log 2$, not infinity. The rank is a discrete verdict; the local measurement supplies a continuous scale of loss.

<figure class="f379-plate">
<div class="plate-number">Plate I · Same rank, different arithmetic deficit</div>
<img src="../../assets/oai26/arithmetic-tensor/01-deficit.svg" alt="The deficit for a diagonal matrix with entries one and two to the m, plotted for m from zero to twelve, increases toward log two while the rank mod two is one for every positive m." />
<figcaption>Illustrative values for the source's two-site formula at prime two and parameter one, in natural-log units. The curve is a consequence of the stated formula, not numerical evidence for the general comparison theorem.</figcaption>
</figure>

## V. Transport the relationships together

A Hodge filtration is a nested sequence of subspaces. Changing a basis can preserve the flag or move vectors between its levels. The December paper encodes filtrations in finite dyadic lattice quotients, compares movements by an entropy-related metric, and uses height to select embeddings.

Theorem H.1 is more specific than a statement that all embeddings are alike. Under H1a–H1c, including the stipulated height bound, it selects one embedding and auxiliary choices on each side at each scale. The same choices serve the prescribed finite list of admissible tests. For every test the normalized squared displacement has the same limit along the prescribed nonprincipal ultrafilter. The theorem also bounds that common displacement below by an entropy of transported digits. Neither arbitrary embeddings nor arbitrary flags are asserted to be interchangeable.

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

<figure class="f379-plate">
<div class="plate-number">Plate II · One object, two tests</div>
<img src="../../assets/oai26/arithmetic-tensor/02-joint.svg" alt="Three eight by eight grids show a horizontal axis, a vertical axis, and a diagonal subgroup; choosing different subgroups lets each separate coordinate measurement vanish, while no nonzero subgroup has both zero." />
<figcaption>Exact finite subgroups modulo eight. Coordinate image cardinalities are respectively (8,1), (1,8), and (8,8). The common diagonal has eight elements, despite the product of its marginal image sizes being sixty-four.</figcaption>
</figure>

## VI. From transport to algebraic independence

The third December paper [Monodromy and algebraic relations among periods](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/paper.pdf) links the arithmetic transport mechanism to period matrices.

A period matrix compares rational Betti data, coming from cycles, with algebraic de Rham data, coming from differential forms. For compatibly presented systems in the paper's scope, Theorem 6.1 claims a rational orbit span with a controlled dyadic lattice index. Corollary 7.2 uses a fixed-line test: if the Galois translates of an integral Betti row span the dual after every finite extension, no nonzero algebraic de Rham vector can be killed by that row after comparison.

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

The right side counts rationally independent arguments. The left side counts algebraically independent quantities among the arguments and exponentials together. The two must not be confused.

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

Brown's motivic algebra has a basis indexed by words of twos and threes. The numerical period map sends motivic symbols to actual integrals. A motivic basis alone does not prove that the corresponding numerical values are independent; an additional relation might lie in the kernel of the period map.

At each finite weight cutoff $N$, the source represents motivic values as functions on a comparison torsor $T_N$, with a period point $P_N$ and Betti tensor-automorphism group $H_N$. Its argument invokes the orbit bound on smooth-cohomology presentations of the path objects, and seeks equality of the connected arithmetic monodromy group with $H_N$. For this equality it uses density in the cyclotomic quotient and non-splitting of Tate extensions modulo all dyadic powers. These are separate mathematical obligations. Conditional on them, the orbit is the whole torsor, so every polynomial relation at the period point is a motivic relation. The period map becomes injective at each finite cutoff.

The claimed result includes the numerical Hoffman basis and joint algebraic independence of $\pi,\zeta(3),\zeta(5),\ldots$. For the basis count, append either a two or a three to a shorter word. With $d_0=1$ and negative-index counts zero,

$$
d_w=d_{w-2}+d_{w-3},\qquad
\sum_{w\geq0}d_wt^w=\frac1{1-t^2-t^3}.
$$

There are twelve such words of weight twelve: six twos, four threes, and ten arrangements of three twos and two threes. Counting the words is elementary; identifying them as a numerical basis is the claimed transcendence advance.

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

The six PDFs linked above were matched to the November 24 and December 12 catalogue Git blobs before text extraction. The [publisher's Family 382 formal scope](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/docs/382.md) explicitly excludes general tensor bounds, adelic Hodge comparison, the monodromy theorem for periods and Mumford–Tate from the Comparator statements. It includes named complex and dyadic transcendence statements, including Schanuel and the Hoffman basis.

The dated [complex checks](https://math.mit.edu/~drew/schanuel/) and [p-adic and zeta checks](https://math.mit.edu/~drew/leopoldt/) report external verification of selected targets, with fresh closure replay still marked incomplete on the December 12 reports. These do not independently verify the manuscript dependency chain reconstructed here. The [Family 382 reference page](https://grandchallenge.ai/MATH-PROGRAMME/oai26/families/382/) links all eight December manuscripts. The remaining papers on Leopoldt and Gross–Kuz’min, p-adic Schanuel and Mumford–Tate merit further source reading; this chapter does not reconstruct those proofs.

The elementary plates are reproduced by the [companion renderer](https://github.com/grandchallenge/MATH-PROGRAMME/blob/main/docs/assets/oai26/arithmetic-tensor/render.py). They check local example calculations only. No new Lean replay, novelty determination, unrestricted Boolean bound, or independent GCL certification is asserted.
