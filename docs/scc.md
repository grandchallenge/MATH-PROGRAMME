# Structural Capacity Calculus

<p class="page-deck">Why do some immense collections of logical relationships yield to a handful of operations, while others resist every known shortcut?</p>

<div class="scc-status"><strong>Research edition 33 · December 2026.</strong> Author-derived algebraic results and bounded exact regression; protected research records are not mathematical certification. No unrestricted superpolynomial lower bound or resolution of P versus NP is claimed.</div>

<figure class="scc-plate">
  <a href="../assets/scc/01-compression.svg" aria-label="Open full-size mathematical plate"><img src="../assets/scc/01-compression.svg" alt="Two exact eight by eight coefficient matrices: the all-ones matrix has 64 nonzero coefficients and costs one multiplication; the identity matrix has eight nonzero coefficients and costs eight multiplications."></a>
  <figcaption><strong>Plate I.</strong> Exact coefficient matrices over the two-element field. Dark squares denote coefficients equal to one, not simultaneous truth values of the switches.</figcaption>
</figure>

**Current constructive research:** [The geometry of acquisition](#the-geometry-of-acquisition-what-the-outside-must-know) — exact joint responses and local live-state elimination retain only relationships still needed by the future. The earlier lower-bound research remains below as supporting work.

## I. The weight of a relationship

A calculation can express a great many relationships without doing a great deal of work. This is the phenomenon from which Structural Capacity Calculus (SCC) begins.

Take two rows of eight binary switches. Imagine a relation between each switch in the first row and each switch in the second. In the language of Boolean polynomials, the two arrangements in Plate I have very different computational costs.



$$
F=\left(\sum_{i=1}^8 x_i\right)\left(\sum_{j=1}^8 y_j\right),
\qquad
G=\sum_{i=1}^8x_iy_i.
$$

Here addition is XOR and multiplication is AND. We charge for multiplications and allow affine operations freely. The first expression has 64 pairings but costs one multiplication. The second has only eight pairings but requires eight multiplications, even allowing arbitrary reusable nonlinear intermediates.

Why must the second cost eight? Its polar bilinear form is nondegenerate on 16 coordinates. At each multiplication we can restrict one operand to a constant on an affine subspace, losing at most one dimension and making the gate affine there. After all gates, the output is affine on the remaining subspace. Nondegeneracy limits such a subspace to dimension eight. The cost is therefore at least eight, and eight independent products attain it.

The first coefficient matrix has rank one. The second has rank eight. For this quadratic example, algebraic independence rather than the number of terms identifies the resource.

<figure class="scc-plate">
  <a href="../assets/scc/02-factorization.svg" aria-label="Open full-size mathematical plate"><img src="../assets/scc/02-factorization.svg" alt="The sixteen distinct monomials obtained by choosing one variable from each of four pairs, beside a factorized circuit with three multiplication gates."></a>
  <figcaption><strong>Plate II.</strong> Exact expansion and circuit for the product of four binary sums. The placement of nodes is schematic; all terms and multiplication counts are literal.</figcaption>
</figure>

The same mechanism generalizes: the product of $m$ two-term sums on disjoint pairs expands into $2^m$ monomials and can be computed with $m-1$ multiplications. A lower-bound measure that counts the monomials is fooled by compositional reuse.

<div class="scc-thesis"><span>THE RESEARCH QUESTION</span><p>Can we discover a conservation law for logical structure that every classical computation must obey?</p></div>

A successful law would identify an independently measurable structural obligation and impose a bound on how much of it any single computational operation can discharge. It must distinguish genuine irreducibility from a large expression produced by a small circuit.

[The Architecture of Impossibility](research/architecture_of_impossibility.md) develops the broader methodological thesis, including exact finite counterexamples, compositional step bounds and the distinction between discovery and certification.

A complementary methodological case study appears in [Beyond the critical line](domains/rh_beyond_zero_location.md#4-a-common-language-geometry-coverage-and-capacity): the submitted RH-A26 proof compares independently justified arithmetic capacity with the necessary derivative growth of a hypothetical off-line zero. Its frame-rank estimate illustrates both the power and the limits of dimension-based obstruction. This is a proposed source of proof mechanisms, not a computational lower bound or a transfer theorem.

[The geometry of information](oai26/geometry_of_information.md) develops a complementary spectral-price perspective and proves a precise obstruction to using unrestricted two-party response-tensor monotones as Boolean acquisition costs.

## II. Why this is relevant to P versus NP

For a verifier $R(x,y)$, the decision function asks whether at least one candidate witness $y$ succeeds:

$$
F(x)=\bigvee_y R(x,y).
$$

An exponential witness space is not evidence of an exponential computational obligation. Linear parity systems and 2-SAT have exponential candidate spaces and polynomial-time algorithms. General SAT may or may not admit a comparably powerful compression mechanism.

The [PNP-ABOVE programme](pnp_above/index.md) isolates the missing classical resource lower bound. SCC investigates a distinct algebraic route to that boundary: prove that the logical structure necessary for an explicit decision function cannot be reproduced by any small unrestricted circuit.

For ordinary Boolean circuits with bounded fan-in, counting AND gates while making affine operations free gives the established multiplicative-complexity model. Polynomial multiplicative complexity and polynomial circuit size are equivalent up to polynomial overhead. A superpolynomial lower bound for total encoded SAT in this model would imply NP is not contained in P/poly, a stronger conclusion than P versus NP. The transfer to the restricted native PNP-ABOVE promise still has its own obligations.

## III. A calculus of reuse

Let $\mathcal B_n$ be the algebra of Boolean functions on $n$ binary inputs over the field $\mathbb F_2$. A state $V$ is the linear space of currently available functions, including constants and input coordinates. A single charged step computes $g=uv$ with $u,v\in V$ and adjoins it:

$$
V'=V+\langle g\rangle.
$$

Define $F_r(V)$ as the span of products of at most $r$ elements of $V$. The quotient $A_r=F_r/F_{r-1}$ retains the leading symbols in grade $r$; constants have grade zero. Negative filtration indices denote zero. The successive quotients together form the graded algebra $A$.

Boolean idempotence gives an exact one-step law:

$$
F'_r=F_r+gF_{r-1}.
$$

Every positive power of the new primitive equals the primitive itself. Expanding all products proves the identity in both directions. The inclusion $F_r\subseteq F'_r\subseteq F_{r+1}$ follows immediately.

<figure class="scc-plate">
  <a href="../assets/scc/03-promotion.svg" aria-label="Open full-size mathematical plate"><img src="../assets/scc/03-promotion.svg" alt="For four variables before and after computing ab, the graded dimensions change from 1,4,6,4,1 to 1,5,7,3,0. The monomials ab, abc, abd and abcd each move down one grade."></a>
  <figcaption><strong>Plate III.</strong> Exact four-variable calculation. Each square counts one independent graded direction. The promoted monomials are shown explicitly; the histogram is not a drawing of a physical space.</figcaption>
</figure>

Let $q$ be the old grade-two symbol of $g$. The identity on Boolean functions induces the exact sequence

$$
0\to qA_{r-2}\to A_r\to A'_r\to qA_{r-1}\to0.
$$

The kernel consists of old directions promoted out of this grade; the cokernel consists of directions arriving from the next grade. Write $H_r=\dim A_r$ and $R_j=\dim(qA_j)$. Then

$$
H'_r-H_r=R_{r-1}-R_{r-2}.
$$

This is a conservation equation for the redistribution of graded logical structure. For a target of positive relative degree $d$, its degree falls precisely when its old leading symbol lies in $qA_{d-2}$. A single gate cannot reduce that degree by more than one.

There is a further exact constraint. The four products obtained by independently complementing either operand have the same old grade-two symbol, because they differ by affine combinations of available functions.

<figure class="scc-plate">
  <a href="../assets/scc/04-cell-ceiling.svg" aria-label="Open full-size mathematical plate"><img src="../assets/scc/04-cell-ceiling.svg" alt="The sixteen four-bit assignments are partitioned into four cells according to the first two bits. Each of the four cells contains four assignments; the product ab is one on the final cell."></a>
  <figcaption><strong>Plate IV.</strong> Exact partition into the four operand-value cells, for the specific gate computing ab. The general rank argument does not require equally sized cells.</figcaption>
</figure>

Multiplication by a Boolean indicator on the full function algebra has rank equal to its support size. Its induced graded map cannot have larger total rank. Hence the smallest of the four disjoint cells bounds the number of promoted directions:

$$
\sum_{j\geq0} R_j
\leq \min_{\alpha,\beta}|\{x:u(x)=\alpha,\ v(x)=\beta\}|
\leq 2^{n-2}.
$$

For the initial affine space, computing $x_1x_2$ attains the bound. Its rank in grade $j$ is the binomial coefficient $\binom{n-2}{j}$.

This is a sharp capacity law, but not the one we ultimately require: its ceiling is exponential, and relative degree is at most $n$. More sophisticated measures must recognize that millions of promoted directions may have one common source.

## IV. Relations between relationships

A primitive is not merely a new value. It is a new way to express relationships that were already implicit.

Suppose we have three switches $a,b,c$ and have already computed $y=ab$. Now compute $t=ac$. What happens to the relation between these products?

<figure class="scc-plate">
  <a href="../assets/scc/05-syzygy.svg" aria-label="Open full-size mathematical plate"><img src="../assets/scc/05-syzygy.svg" alt="The old product y equals ab; the new product t equals ac. Multiplying y by c or t by b gives the identical Boolean product abc."></a>
  <figcaption><strong>Plate V.</strong> Schematic dependency diagram of a literal identity: both paths compute abc. The cross-relation bt = cy is not an additional charged multiplication in the presentation.</figcaption>
</figure>

Both products $cy$ and $bt$ equal $abc$. In characteristic two, $bt+cy=0$. A syzygy is a relation among generators of a module or ideal; here the coefficients $b$ and $c$ relate the generators $t$ and $y$.

How can we preserve this information when we change our computational representation?

Let $A$ be the graded algebra from the preceding section. The old symbol of $g=uv$ is $q\in A_2$. In the successor, $g$ has degree one, so its old grade-two symbol vanishes. The inherited algebra is

$$
C=A/(q).
$$

The interesting dependencies are those annihilating $q$ that are not already explained by its multiples. They form a residual module:

$$
H=\frac{\mathrm{Ann}_A(q)}{(q)}.
$$

The ideal $(q)$ lies inside the annihilator because $q^2=0$. If $A=\bigwedge E/I$ is presented as an exterior algebra modulo its homogeneous relation ideal, and $Q$ represents $q$, then this module is the colon-ideal quotient

$$
H=\frac{(I:Q)}{I+(Q)}.
$$

The colon ideal collects all elements whose product with $Q$ belongs to the relation ideal $I$. This is a concrete way of describing dependencies around the primitive being introduced. It is not the full free resolution of $I$.

A homogeneous class $a\in H$ of grade $j$ has a representative $f\in F_j$ whose product with $g$ falls into $F_{j+1}$ rather than requiring grade $j+2$. Its lower symbol defines a correction map:

$$
\delta_g(a)=[gf]_{j+1}\pmod{(q)}.
$$

The map is well defined, linear over $C$, and square-zero: applying it a second time produces no higher symbol because $g^2=g$. This gives a cohomology of the residual dependencies. In the three-switch example, the symbol of $b$ maps to the nonzero symbol of $cy$.

The complete successor presentation now takes the form

$$
A'\cong C[t]/(t^2,\ ta+\delta_g(a):a\in H).
$$

<figure class="scc-plate">
  <a href="../assets/scc/06-quotient.svg" aria-label="Open full-size mathematical plate"><img src="../assets/scc/06-quotient.svg" alt="Three mathematical construction steps: inherit the quotient C=A/(q), introduce a square-zero symbol t, and impose the cross-relations ta=delta(a) for every residual relation a."></a>
  <figcaption><strong>Plate VI.</strong> Schematic construction of the exact presentation. These are mathematical operations describing one computational gate, not three charged gates.</figcaption>
</figure>

To see completeness, write any candidate element as $c+tb$ with $c,b\in C$. If it maps to zero, the cokernel of the old-symbol inclusion forces $qb=0$. Hence $b\in H$. The cross-relation reduces the expression to $c+\delta_g(b)$ in the embedded algebra $C$, where it must vanish. These relations therefore account for the whole kernel.

The correction map matters: discarding it would incorrectly replace $bt=cy$ by $bt=0$ in our example. A count of relations cannot capture that distinction.

## V. The spectator obstruction

Even a relation between relationships can appear to have enormous complexity for the wrong reason.

In our three-variable example, the correction differential has rank one. Append four independent unused input bits. Their sixteen square-free monomials tensor with this one direction. No extra computational gate is needed.

<figure class="scc-plate">
  <a href="../assets/scc/07-spectators.svg" aria-label="Open full-size mathematical plate"><img src="../assets/scc/07-spectators.svg" alt="One correction b to cy is tensored with the sixteen distinct square-free monomials in four unused input variables p,q,r,s. The construction still uses exactly two gates."></a>
  <figcaption><strong>Plate VII.</strong> Literal list of the sixteen monomials; the fan of lines schematically indicates tensoring the original correction with each monomial. The lines are not distinct computation paths.</figcaption>
</figure>

For $n\geq3$ inputs, the same two-gate construction has correction rank

$$
\mathrm{rank}(\delta_g)=2^{n-3}.
$$

| Input bits | Correction rank | Charged gates in the construction |
| ---: | ---: | ---: |
| 3 | 1 | 2 |
| 10 | 128 | 2 |
| 20 | 131,072 | 2 |
| 40 | 137,438,953,472 | 2 |

The general identity follows from the tensor-product filtration of the original three-variable state and the affine spectator state. The new correction is the original map tensored with the identity on the spectator exterior algebra.

This exact counterfamily rules out raw correction rank as a polynomial-capacity resource. It reveals the need for spectator invariance: a measure of intrinsic difficulty should not mistake irrelevant input variables for additional computational obligations.

## VI. Complementary regions and persistent relations

The correction differential also has a cohomology

$$
L=H^\bullet(H,\delta_g).
$$

A cycle class can be represented by a function whose product with $g$ falls into its own filtration level. Multiplication by $g$ then induces a projection $P_g$ on this cohomology. Idempotence gives $P_g^2=P_g$. The complementary indicator $1+g$ gives the complementary projection:

$$
L=\mathrm{im}(P_g)\oplus\mathrm{im}(1+P_g).
$$

<figure class="scc-plate">
  <a href="../assets/scc/08-projections.svg" aria-label="Open full-size mathematical plate"><img src="../assets/scc/08-projections.svg" alt="The three-bit assignments partition into the two assignments where ac equals one and the six where ac equals zero. The two cohomology projections admit representatives supported on these complementary sets; their dimensions are not asserted."></a>
  <figcaption><strong>Plate VIII.</strong> Exact assignment partition with schematic arrows to the two projected cohomology components. Input counts are not cohomology dimensions. The projection result has an author proof but has not yet been included in the finite replay.</figcaption>
</figure>

A single projection is elementary. The interaction of projections across successive gates may reveal constraints invisible to a one-step analysis. But these gate-local cohomologies are not yet a common space carrying all such projections; compositional transport must be constructed, not assumed.

## VII. The law we still seek

Imagine measuring the amount of structure that remains to be resolved for a particular target $F$. Denote this nonnegative quantity by $\mathcal E_F(V)$. A viable candidate should vanish when $F\in V$ and have an independently justified bound on its decrease under every legal gate:

$$
\mathcal E_F(V)-\mathcal E_F(V')\leq p(n).
$$

Here $p$ is a fixed polynomial. Telescoping along any computation gives

$$
T\geq \frac{\mathcal E_F(V_0)}{p(n)}.
$$

The mathematical challenge is to find a target-sensitive potential with superpolynomial initial demand for an explicit SAT decision family, without defining the potential in terms of the minimum circuit size itself.

Our current results delimit the search. Degree is too small; graded promotion rank has an exponential one-gate capacity; correction rank can be amplified by spectators. The next investigation must account for syzygies modulo shared factors and their transport across consecutive gates.

<div class="scc-thesis"><span>THE FRONTIER</span><p>Which logical dependencies cannot be cheaply reorganized away?</p></div>

## VII-A. A common space for successive gates

**Research continuation, 27 November 2026.** The earlier correction cohomology describes a single gate. To compare successive gates, mark the *same target* throughout the computation.

Let $f$ be the Boolean decision function we want to compute. It partitions the input space into the regions where the answer is zero and where it is one. The functions in $F_r$ can be restricted to each region separately. But independently realizable restrictions need not come from one jointly realizable function in $F_r$.

Define the target-relative gluing space

$$
G_r=\frac{F_r+fF_r}{F_r}.
$$

Multiplication by $f$ retains the part of a function supported on the answer-one region; multiplication by $1+f$ retains the complementary part. Their images are disjoint, and together they span $F_r+fF_r$. Thus the dimension of the gluing quotient is exactly

$$
\dim G_r=\dim(fF_r)+\dim((1+f)F_r)-\dim F_r.
$$

<figure class="scc-plate">
  <a href="../assets/scc/09-target-gluing.svg" aria-label="Open full-size mathematical plate"><img src="../assets/scc/09-target-gluing.svg" alt="Exact dimensions for target a on three bits. Before computing bc, the two separate restrictions have dimensions three and three, the joint space four and gluing quotient two. Afterwards these dimensions are four, four, five and three. The target remains an input bit."></a>
  <figcaption><strong>Plate IX.</strong> The quotient grows even though the target is already available. Every number is an exact dimension; the basis classes are literal.</figcaption>
</figure>

For example, take three input bits $a,b,c$ and target $f=a$. Before any multiplication, the gluing quotient in grade one has basis the classes of $ab$ and $ac$. Compute $bc$, and a third independent class, $abc$, appears. The gap has grown from two to three, even though computing the target still costs nothing.

The marked class $f+F_r$, rather than the entire quotient, vanishes exactly when the target is available at grade $r$.

### The exact transport law

Introduce a formal variable $z$ recording the filtration degree and form the Rees algebra

$$
R=\bigoplus_{r\geq0} F_r z^r.
$$

The graded gluing module is cyclic:

$$
G=(R+fR)/R\cong R/J_f,\qquad
J_f=\{a\in R:fa\in R\}.
$$

For a new product $g=uv$, set $t=gz$. The successor algebra is $R'=R+tR$, with $t^2=zt$. This supplies canonical maps from the old gluing module to the new one, and these maps compose across arbitrary gate histories. The base-change kernel $J'_f/(J_f R')$ isolates new target-relative relations beyond those inherited from the old state.

At each grade the kernel $K_r$ records disappearing classes and the cokernel $C_r$ records new classes. There is an exact sequence

$$
0\to K_r\to G_r\to G'_r\to C_r\to0.
$$

Multiplication by $g$ maps the preceding grade's gluing space onto $C_r$. Hence

$$
\dim G'_r=\dim G_r-\dim K_r+\dim C_r,
\qquad \dim C_r\leq\dim G_{r-1}.
$$

This is a genuine conservation account of the redistribution of target-relative relationships. It is not yet an irreducibility measure.

### Why normalization does not rescue the count

With $k$ independent spectator coordinates appended, the gluing module becomes a direct sum of degree-shifted copies of the original module, one for each square-free spectator monomial. Total dimension is multiplied by $2^k$. Dividing by $2^n$ removes this spectator amplification, but leaves a normalized mass bounded by $n/2$. A two-bit target $ab$, padded with arbitrary spectators, can lose $1/4$ of normalized mass in one gate. Thus the ratio of total normalized mass to a universal one-gate ceiling cannot exceed $2n$. Moreover, as Plate IX shows, the raw quotient need not vanish at target completion.

The next candidate is not the dimension of this module but the minimal relations of its target annihilator ideal, particularly those in $J'_f/(J_f R')$ that cannot be generated by inherited relations.

The [technical research candidate](https://github.com/grandchallenge/MATHSOLVE/blob/6656245641bb1f58273ed5cf9e95a18c8305047f/research/SCC-001/TARGET_GLUE.md) derives these identities. Its [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/c4991198ee27d2130ad26ffc07b4d1d5108bbfc5/research/SCC-001/target_gluing_replay.js) passed 68,160 target-and-gate cases, 341,184 grade checks, 7,680 compositional image checks and 80 spectator checks. It detected 1,650 increases in grade dimension. The proof and finite evidence are exploratory, not certified, and do not establish an unrestricted lower bound.


## VII-B. When even minimal relations are cheap

**Research continuation, 27 November 2026.** The preceding chapter isolates relations in $M=J'_f/(J_fR')$ not explained by inherited relations. We now test their minimal homogeneous generator count, after also removing multiplication by positive-degree elements of $R'$. The result is an exact counterfamily to a polynomial one-gate bound.

Take $n=2m+2$ binary coordinates, with $m\geq1$, and fix the target

$$
f=ab\prod_{i=1}^m(1+x_i y_i).
$$

The answer is one if both initial switches are on and no pair has both its switches on. All variables matter. The complete function costs exactly $2m+1$ multiplications: the displayed product gives that upper bound and its degree $2m+2$ gives the matching lower bound.

Start in the affine state and compute only $g=ab$. Let $t=gz$, where $z$ records grade. Then the number of minimal generators of the new-relation module is exactly

$$
\dim_{\mathbb F_2}(M/R'_+ M)=2^m+1.
$$

One occurs in grade one and $2^m$ occur in grade $m+1$. All other grades contribute zero.

<figure class="scc-plate">
  <a href="../assets/scc/10-generator-birth.svg" aria-label="Open full-size mathematical plate"><img src="../assets/scc/10-generator-birth.svg" alt="Three essential pairs each offer two complement choices. Their eight tensor products, each multiplied by z, give the eight grade-four generators. One further generator t+z occurs in grade one. The target costs seven gates."></a>
  <figcaption><strong>Plate X.</strong> Exact generator indexing for three pairs. The eight products are literal classes, with $U_i=z+X_i$ and $V_i=z+Y_i$ in the restriction algebra. The layout describes factorization of the generator family, not eight separate computations.</figcaption>
</figure>

### Why the exponential family is genuinely minimal

Restrict to the inputs on which $f=1$. Each pair then has three allowed values: 00, 01 and 10. Its restriction functions have basis $1,1+x_i,1+y_i$. Their degrees before zero extension are zero, one and one. Extending by zero onto the forbidden fourth value gives functions of degrees two, one and one respectively.

A tensor with $k$ nonconstant pair choices therefore has restricted degree $k$ and zero-extended degree $2m-k$. Equal-degree leading monomials are independent. Before computing $ab$, the additional degree of the two shared switches is two; afterwards it is one. The images of the two colon ideals consequently have bases with the respective conditions

$$
2m-k+2\leq r,\qquad 2m-k+1\leq r,
$$

with $k\leq r$ in each case. Since $k\leq m$, the new restricted ideal first becomes nonzero at grade $m+1$, where all $2^m$ choices are independent. No lower-grade generator can produce them.

The pair identity $U_i V_i+zU_i+zV_i=z^2$ generates all later restricted degrees from these first choices. The restriction kernel contributes precisely the additional degree-one generator $t+z$ after inherited relations are factored out. The [full proof](https://github.com/grandchallenge/MATHSOLVE/blob/58af93732087c6c14c2ac9f152d18e5cd49163a3/research/SCC-001/MINIMAL_GENERATOR_BARRIER.md) establishes both bounds.

| Pairs | Input bits | Gates needed for target | Minimal new generators |
| ---: | ---: | ---: | ---: |
| 1 | 4 | 3 | 3 |
| 3 | 8 | 7 | 9 |
| 10 | 22 | 21 | 1,025 |
| 20 | 42 | 41 | 1,048,577 |

The [full truth-table replay](https://github.com/grandchallenge/MATHSOLVE/blob/645145af4b97f963309b5719b27a31691be4d23b/research/SCC-001/minimal_generator_replay.py) computes actual generator quotient dimensions for one, two and three pairs, rather than merely counting the restricted witnesses. It confirms the entire predicted grade distribution.

### The consequence

Unlike earlier spectator examples, this construction uses only essential inputs. Even minimal module generators need not correspond to irreducible computational obligations. Their shared tensor factorization means one gate can give birth to exponentially many independent generators in the module-theoretic sense.

A logarithmic count does not solve the lower-bound problem either: the total number of possible minimal generators is bounded by $(n+1)2^n$ because the graded components have dimension at most $2^n$ and the filtration reaches the full Boolean algebra by grade $n$. Its logarithm has only polynomial range.

The next candidate must therefore measure the cost of realizing a *family* of relations under factored representations and arbitrary reuse, rather than the cardinality of a minimal generating set. We have proved a barrier to the proposed count, not a barrier to all SCC invariants. The unrestricted lower bound and mathematical certification remain open.


## VII-C. Joint spectral coherence

**Research continuation, 28 November 2026.** The [common Fourier fibre calculus](https://github.com/grandchallenge/MATHSOLVE/blob/2fdc062bcc88837887b833675a04621ef6a39c5a/research/SCC-001/FOURIER_FIBRE_CAPACITY.md) gives a different representation of arbitrary Boolean circuits. Instead of counting individual algebraic relations, we ask whether all spectral coefficients of a decision function can arise from one shared computational structure.

The normalized Walsh spectrum is

$$
W_f(\xi)=2^{-n}\sum_x(-1)^{f(x)+\xi\cdot x}.
$$

Its granularity $\gamma$ is the smallest nonnegative integer for which every $2^\gamma W_f(\xi)$ is integral. A circuit with $t$ multiplications must have $t\geq\gamma$. The difference $s=t-\gamma$ is its spectral slack.

Keep only the parity of the numerator at the finest denominator:

$$
P_f(\xi)=2^\gamma W_f(\xi)\pmod2.
$$

This is a Boolean pattern on frequency space. The new theorem constrains the entire pattern, not just the magnitude of one coefficient.

**Zero slack:** the marked frequencies must form a nonempty affine subspace. **One unit of slack:** the pattern is an XOR of at most $t+1$ affine-subspace indicators.

### Why the constraint holds

Lift the two affine input forms of each gate to independent formal coordinates. The earlier gates still affect the later gates through one common triangular system. The actual input occupies a linear subspace of the lifted space.

In the reverse Walsh recursion, fix the pattern of active gates. Its frequency constraints are affine equations, and its phase is quadratic. Summing this branch over the parallel affine fibres of the original input gives either zero or a signed power of two on an affine support. The sign itself is quadratic on that support. Each inactive gate supplies a factor of two in the integer numerator $2^tW_f$.

Thus only the all-active branch can contribute an odd numerator at zero slack. With one unit of slack, the all-active branch must itself have even numerators, and only the patterns missing at most one gate can contribute after division by two. There are at most $t+1$ such patterns. The full [technical proof and arbitrary-slack bound](https://github.com/grandchallenge/MATHSOLVE/blob/f43cbed3ac6be1882151c4dffa948507b9ce8b2e/research/SCC-001/SPECTRAL_PARITY_GEOMETRY.md) also accounts for binary carries between branches.

### A target that passes scalar tests but fails joint geometry

For $m\geq3$, choose a map $\pi$ on vectors of $m$ bits whose four singleton fibres have labels $0,e_1,e_2,e_3$. Partition the remaining vectors into affine fibres indexed by the first nonzero coordinate outside the first two, assigning labels $e_1+e_2,e_4,\ldots,e_m$. The target is $f(x,y)=x\cdot\pi(y)$.

Every nonzero Walsh coefficient is a signed power of two. The granularity is $m$, the nonlinear dimension is $2m$, and the degree is at most $m+1$. The previous scalar spectral, degree and dimension bounds give at most $m$ gates.

But its odd numerator support is exactly

$$
\{0,e_1,e_2,e_3\}\times\mathbb F_2^m.
$$

<figure class="scc-plate">
  <a href="../assets/scc/11-spectral-parity.svg" aria-label="Open full-size mathematical plate"><img src="../assets/scc/11-spectral-parity.svg" alt="An affine reference marks 000,001,010,011; the actual target marks 000,001,010,100. The actual pattern fails closure under the affine combination of the first three points."></a>
  <figcaption><strong>Plate XI.</strong> Literal three-coordinate slice of the constructed target and an affine reference of equal size. The remaining coordinates of u are zero, and v is fixed. These are frequency labels, not spatial distances.</figcaption>
</figure>

The actual support contains zero, the first and second basis vectors, but not their sum. It is not affine. The new joint constraint therefore proves that at least $m+1$ multiplications are necessary, despite every individual coefficient passing the earlier signed-digit test.

The [exact finite replay](https://github.com/grandchallenge/MATHSOLVE/blob/deb5e89630f9ccaea71a2e2eef6fa941052ff8b6/research/SCC-001/spectral_parity_replay.py) passed 100 circuits, 309 branches and 5,070 frequency checks, including 23 zero-slack and 24 one-slack cases, plus six explicit target fixtures. This is exploratory author evidence, not proof certification.

The general bound grows rapidly with slack and cannot yet address arbitrary polynomial circuit budgets. The next challenge is to retain the common dependency coefficients and the simultaneous geometry of all numerator bit planes. No unrestricted superpolynomial lower bound follows.


## VII-D. A common isotropic demand

The [new bounded side experiment](research/three_tests_of_necessity.md#iii-structural-capacity-calculus-what-shared-gates-must-accommodate) studies several quadratic outputs of a shared circuit. Each charged multiplication can split a common affine input cell by at most one codimension; all outputs must be affine on the same cells. Their polar forms must vanish on the same direction. The exact six-input, three-output fixture proves a four-gate lower bound where both scalar polar rank and output-span bounds give three, and every circuit using at most three gates has joint error at least one quarter. A six-gate implementation exists; optimum unknown. All 1,395 three-dimensional subspaces and 267,840 correlation checks pass the [exact replay](https://github.com/grandchallenge/MATHSOLVE/pull/1465). This is explicitly multi-output: deriving truly necessary joint constraints for a single target is still open.

## VII-E. Simultaneous spectral transport

**Research continuation, 6 December 2026 UTC.** [Common spectral incidence](https://github.com/grandchallenge/MATHSOLVE/blob/main/research/SCC-001/COMMON_PACKET_INCIDENCE.md) showed that every Boolean target admits a relaxed linear-budget packet representation if the common triangular flag equations are dropped. Exact signed coefficients, Boolean inverse spectra and common quadratic phases alone are insufficient. We now retain one gate transport, one phase and a nested family of quotient spaces.

### The arithmetic of a single gate

Let $Z_f=2^t W_f$ be the integer spectrum after $t$ products. For a new product $g=uv$, the sign identity gives

$$
Z'_{f+g}=Z_f+Z_{f+u}+Z_{f+v}-Z_{f+u+v},
\qquad Z'_f=2Z_f.
$$

All primed numerators use scale $2^{t+1}$. For independent operands, group related masks into quartets. At every frequency, the same signed matrix $H$ transforms the old quartet to the new one. It satisfies $H^2=4I$ and has Smith invariant factors $(1,2,2,4)$. An integer quartet $y$ is in its image exactly when $Hy$ is divisible by four. Modulo $2^p$, for $p\geq2$, exactly one sixteenth of arbitrary quartets belongs to the image.

<figure class="scc-plate">
  <a href="../assets/scc/12-gate-carry.svg" aria-label="Open full-size mathematical plate"><img src="../assets/scc/12-gate-carry.svg" alt="The signed integer gate matrix maps the old quartet 1,0,0,0 to 1,1,1,-1 or 1,1,1,3 modulo four. The grid counts 16 admissible quartets of 256."></a>
  <figcaption><strong>Plate XII.</strong> Literal matrix and exact specimen for the first gate on two inputs. The count grid illustrates cardinality, not the identities of the admissible tuples.</figcaption>
</figure>

This law preserves every carry and negative term. It is not yet a lower bound: one decision target does not prescribe the other masks, and quartets across a state are correlated.

### One phase, one nested family of period spaces

Let $M$ be the common surjective frequency projection to the reduced domain of dimension $r$. Let $D$ be the shared triangular flag matrix with rank $\kappa$. Put $K=\ker M$, $k=\dim K=2t-r$, and $e=\dim(\mathrm{im}\,D/D(K))$. Only inactive labels of weight at most $j$ influence the lowest $j+1$ numerator bits. An affine basis chosen from these labels shows that their combined support $I_j$ has size at most $j(\kappa+1)$.

There is a single quadratic phase $Q_0$ and nested linear spaces $T_0\supseteq T_1\supseteq\cdots$ with

$$
\mathrm{codim}\,T_j\leq k+e+2\min(t,j(\kappa+1))
$$

such that for every frequency $a$ and every $h\in T_j$,

$$
(-1)^{Q_0(a+h)}Z_f(a+h)
\equiv(-1)^{Q_0(a)}Z_f(a)\pmod{2^{j+1}}.
$$

Choose a common linear section of $M$ whose flag image has rank $e$. Pair the preimages of $a$ with translated preimages of $a+h$. Preserving flags, inactive coordinates and polar pairings with the kernel preserves each retained signed contribution after the same quadratic gauge. Summing preserves every cancellation and carry. This factors a whole residue, not separately fitted binary planes.

<figure class="scc-plate">
  <a href="../assets/scc/13-common-gauge.svg" aria-label="Open full-size mathematical plate"><img src="../assets/scc/13-common-gauge.svg" alt="For the six-input cubic bent example, a five-gate budget and removal of the quadratic phase leave residues four except twelve at a=111, modulo sixteen. Every b gives the same table of four bits."></a>
  <figcaption><strong>Plate XIII.</strong> Exact specimen. The displayed gauge is the known quadratic part of the dual phase. Each column gives all four bits of one residue; every value of b yields the same columns.</figcaption>
</figure>

### A necessary demand from one decision target

For a bent function on $2m$ inputs, $W_f(a)=2^{-m}(-1)^{F^\star(a)}$, defining its dual sign function. Let $s=t-m$ denote slack and define

$$
d_3(F^\star)=2m-\dim\{h:\Delta_hF^\star\text{ is affine}\}.
$$

The shared flag count and full spectral support give $2^\kappa\leq4^s\sum_{i=0}^s\binom{\kappa}{i}$. Let $K(s)$ be the largest integer satisfying this inequality. At cutoff $s+1$ the residue distinguishes both signs. The joint theorem gives $d_3=0$ at zero slack and, for positive slack,

$$
d_3(F^\star)\leq(2s+3)K(s)+4s+2\leq16s^2+28s+2.
$$

Add to $x\cdot y$ the sum of disjoint cubic products on triples of the $y$ coordinates. The dual is the same cubic sum on frequency coordinates $a$, plus $a\cdot b$. Its nonquadratic dimension is exactly $3\lfloor m/3\rfloor$. Thus at least $m+\Omega(\sqrt m)$ multiplications are necessary, despite degree three and uniform Walsh magnitudes. The explicit upper bound is $m+2\lfloor m/3\rfloor$.

| Half the input dimension | Elementary scalar bound | New joint bound |
| ---: | ---: | ---: |
| 30 | 30 | 32 |
| 300 | 300 | 305 |
| 3,000 | 3,000 | 3,016 |
| 30,000 | 30,000 | 30,051 |

The entries invert the exact binomial-rank inequality. This is an additive improvement over scalar tests, not a claim of the strongest known bound.

### Acquisition versus revelation

A prefix computes a quadratic inner product and two nondegenerate quadratic forms on disjoint input blocks. Every available function is at most quadratic, and every available bent function has quadratic dual. One additional product of the forms produces a quartic correction whose bent dual nonquadratic dimension jumps from zero to half the input dimension. The factors were acquired earlier. No constant one-gate bound on this raw state maximum holds.

The positive result is budget-relative capacity for shared residue geometry. Neither a dimension bounded by input length nor an exponential list of local congruences provides superpolynomial demand.

The [technical proof](https://github.com/grandchallenge/MATHSOLVE/blob/57dc4031b435f6e504900832efafafd66ca0229f/research/SCC-001/COMMON_GAUGE_RESIDUE.md) and [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/57dc4031b435f6e504900832efafafd66ca0229f/research/SCC-001/common_gauge_residue_replay.py) are protected exploratory source. Replay: 96 circuits, 432 cutoffs, 84,226 simultaneous residue comparisons, 192 gate transitions, 5,760 signed quartet entries, four cubic and three reuse fixtures, and exhaustive local residue-ring images modulo 2, 4, 8 and 16. No independent certification or novelty claim.

**Next research move:** retain the induced residue functions on the nested quotient spaces, not just their dimensions. Identify obligations that every actual history must acquire to represent these functions jointly. Do not charge again for stored factors or demand arbitrary auxiliary outputs.


## VII-F. From local corrections to a conserved acquisition charge

!!! info "Result status and theorem spine"
    **Support:** author-derived exact propositions and finite regression, using the same finite Boolean-ring and binary linear-algebra foundations as the preceding sections. The universal interpolation rank law is self-contained; the explicit MOD3 constant-error example additionally uses a stated external approximation theorem.

    **Boundary:** a conservation law for a specified family of response obligations, not yet for one decision target. Independent adjudication, novelty assessment and Lean certification remain outstanding.

    **Spine:** common continuation compatibility → independent joint demand → bounded acquisition per gate → missing single-target necessity bridge. The next executable test is to identify target-conditioned obligations whose necessity is proved for every successful history, then test their transport against the one-gate counterexample below.

### The object and its obstruction

Imagine a researcher who builds a common mathematical toolkit before learning which small set of observations will be requested. The toolkit must reproduce any prescribed pattern on that set. The same toolkit is reused for every request; only the final linear combination changes.

This is a richer task than computing one particular function. Its distinction from ordinary decision complexity must be preserved.

Consider three binary variables $a,b,c$. Acquire $ab,ac,bc$. The resulting available space is precisely the seven-dimensional space of polynomials of degree at most two, including the constant. Every such polynomial takes the value one an even number of times over the eight input assignments. Conversely the space has $2^7$ members, exactly the number of even-parity truth tables, so every even-parity table is available.

Now ask for $f=abc$. All seven-point tests can be satisfied, even jointly: choose the answer at the omitted point to restore even parity. But the full eight-point request has odd parity, and cannot be satisfied. One multiplication of the already available $ab$ by $c$ completes the target.

<figure class="scc-plate">
  <a href="../assets/scc/14-joint-interpolation.svg" aria-label="Open full-size mathematical plate"><img src="../assets/scc/14-joint-interpolation.svg" alt="Eight input assignments with the cubic truth table, whose sole one is at 111. Each seven-point restriction admits a quadratic completion by choosing the omitted value to restore even parity. The full table is unavailable until the gate ab times c is added."></a>
  <figcaption><strong>Plate XIV.</strong> Exact three-variable specimen. All seven-point projections of the seven-dimensional quadratic space are surjective. The full eight-point table of the cubic is excluded by parity; a single new product completes it.</figcaption>
</figure>

The eight observations are not eight independently necessary computations. They share one missing structural direction. This example is small enough to check in full, and exposes the local-to-global obstruction before we scale the mathematics.

### An independent demand estimate

Let $V_j$ be the linear space of available functions after $j$ charged products. Affine combinations are free. A new product adjoins at most one independent function:

$$
0\leq\dim V_{j+1}-\dim V_j\leq1.
$$

This bound is exact regardless of how extensively the earlier functions are reused. We now need a demand that does not define itself in terms of the number of gates.

Require that every assignment of answers on any collection of at most $k$ points of the binary cube of dimension $n$ be obtainable from the same $V_j$. Regard each point as a linear evaluation functional on $V_j$. If a set of at most $k$ of these functionals has a nonzero binary dependence, every answer supplied by the toolkit must satisfy that relation, and some requested assignment is impossible. Conversely, independent evaluations can realize all assignments on their set.

Set $a=\lfloor k/2\rfloor$. Two different subsets of size at most $a$ cannot give the same sum of evaluation functionals: otherwise their symmetric difference would give a forbidden dependence of size at most $k$. The number of distinct sums forces the independent dimension bound

$$
L(n,k)=\left\lceil\log_2
\sum_{i=0}^{\lfloor k/2\rfloor}\binom{2^n}{i}
\right\rceil,\qquad \dim V_j\geq L(n,k).
$$

There are only $2^{\dim V_j}$ binary linear functionals on the acquired space. This is the familiar sphere-packing argument from coding theory, applied to the joint response obligation rather than to a particular circuit.

Together with the one-unit acquisition bound and the initial dimension $n+1$, it gives

$$
j\geq\max(0,L(n,k)-n-1).
$$

The quantity $\Phi_k(V)=\max(0,L(n,k)-\dim V)$ is a nonnegative residual demand. It decreases by at most one per gate and is zero whenever the universal response obligation is fulfilled. This is the restricted conservation law. It is necessary, not sufficient.

| Input bits | Joint response size | Necessary independent dimension | Necessary charged gates |
| ---: | ---: | ---: | ---: |
| 3 | 7 | 7 | 3 |
| 3 | 8 | 8 | 4 |
| 20 | 16 | 145 | 124 |
| 20 | 256 | 1,844 | 1,823 |
| 20 | 1,024 | 6,365 | 6,344 |

The first two rows are attained by the exact three-variable construction. The remaining rows are integer lower bounds, not measured minimum gate counts. For sufficiently large exponential $k$, the universal task requires superpolynomial acquisition. **This is not yet a lower bound for computing a single decision function.**

### How a common prefix can meet the local tests

Interpret the input as a field element $X$ in the binary field of order $2^n$. A fixed binary basis represents field elements by $n$ bits. Squaring is linear over the two-element field; a general field multiplication uses at most $n^2$ binary ANDs.

Acquire the coordinates of $1,X,\ldots,X^{k-1}$, using free squaring for even powers and one field multiplication for each odd power above one. The gate cost is at most $n^2\max(0,\lfloor(k-2)/2\rfloor)$. At any $s\leq k$ distinct points the evaluation matrix of powers $0,\ldots,s-1$ has a nonzero Vandermonde determinant. Hence its binary coordinate evaluations can realize every binary assignment. A single prefix suffices for all local requests.

The intermediate gates matter. At an odd exponent $i$, the coordinate products are between a coordinate of $X^{i-1}$ and an input bit. The algebraic degree of each is at most the number of ones in the binary expansion of $i$. Thus every acquired feature, including intermediate products, has degree at most $D=\max(1,\lfloor\log_2 k\rfloor)$. Every formal continuation of degree $q$ in these features has actual degree at most $qD$.

Consequently when $qD<n$, the monomial in $qD+1$ distinct variables is unavailable to every such continuation, even though all tests on $k$ points pass. Its disagreement with any global continuation of degree $q$ is at least $2^{-(qD+1)}$, by the minimum weight of a nonzero binary polynomial. The gap can also be constant: a counting argument gives a target at distance greater than one quarter from every continuation when $k$ is polynomially bounded and $qD=o(n)$. This target is nonconstructive. With the external uniform MOD3 approximation theorem, an explicit MOD3 target gives a constant gap when $qD=o(\sqrt n)$; MOD3 itself is easy to compute with linear gate cost.

The mathematical lesson is that **agreement on arbitrarily many individually selected small coalitions does not imply a single globally compatible continuation**. Even a sizeable global error can escape this form of local testing.

### Certificate size versus computational expenditure

Generalize the eight-point example. Suppose every monomial of degree at most $d$ is already acquired. Continuations of degree $q$ span all polynomials of ordinary degree at most $qd$. If $qd<n$, take the product of $qd+1$ input variables. Its smallest parity witness against this space contains exactly $2^{qd+1}$ points, by the dual distance of the binary polynomial code.

Yet one gate acquiring the product of the first $d+1$ variables suffices: multiply that new feature by $q-1$ already acquired monomials of degree $d$ in the formal continuation. This is a legal one-gate change in the continuation space, not a claim that the remaining formal polynomial costs no gates to implement. At $q=1$ it is literal target completion.

Thus the raw minimum certificate size can fall exponentially in a single gate. Counting the smallest collection that detects incompatibility is not the same as counting the independent structure needed to remove it.

### The remaining necessity bridge

The [joint support theorem](https://github.com/grandchallenge/MATHSOLVE/blob/a476a2857a00ae99811e8748b841347bf9668579/research/SCC-001/JOINT_SUPPORT_CAPACITY.md) already constrains low-degree continuations across actual common quadratic partitions after input-control saturation. The [spectral lattice theorem](https://github.com/grandchallenge/MATHSOLVE/blob/3dafc8a3ab6a6ba681e990be307a8edf9179f660/research/SCC-001/SPECTRAL_LATTICE_CAPACITY.md) removes artificial exponential error amplification and proves a growing linear additive lower bound on explicit bent cubic targets at uniform error up to one eighth. These are supporting machinery; neither proves superpolynomial single-target demand.

We now have a conserved rank charge and an independent demand for universal response acquisition, alongside a rigorous counterexample to a local or certificate-count surrogate for that demand. The next theorem must show why computing a particular target entails a sufficiently rich family of **jointly necessary** response directions. It must remain valid under every legal reuse of earlier features. A universal interpolation requirement cannot be imposed merely because it would yield a large lower bound.

The [technical manuscript](https://github.com/grandchallenge/MATHSOLVE/blob/6916c7ed3edf7dbfddfe8ca3e815896df7dab08c/research/SCC-001/JOINT_INTERPOLATION_CAPACITY.md) and [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/6916c7ed3edf7dbfddfe8ca3e815896df7dab08c/research/SCC-001/joint_interpolation_replay.py) record the proof and its limits. The replay verifies 32 finite-field prefixes, 1,444 actual AND operations, 13,218 coalitions, 66,992 response assignments, 20,527 distinct syndromes, 70 global obstructions and 27 one-gate collapses. Bounded CPU regression supports the proof; it does not certify it independently.

**Reader's reconstruction:** write the eight values of $abc$ in binary input order. Delete any one value. Restore even parity by changing only the deleted value. Explain why the resulting table is quadratic, and why the original table is not. Then identify the exact additional premise needed to turn the universal rank bound into a lower bound for the original target. This is a test of the mathematical bridge, not a question of terminology.


## VII-G. Acquiring the common residue functions

**Research continuation, 6 December 2026 UTC.** The preceding universal response theorem conserves acquired rank. We now study the functions induced by the spectral quotients themselves, without asserting that one decision target forces universal interpolation.

### A bank of functions, acquired once

Use the common operand lift and the section from VII-E. Its feedback syndrome has dimension $e$, the projection kernel has dimension $k$, and the shared flag matrix has rank $\kappa$. Each syndrome/kernel pair determines an inactive label of weight $i$.

Let $A$ indicate admissibility at the current frequency, and $B$ indicate admissibility with negative sign. The signed integer contribution is $2^i(A-2B)$. Bit $i$ equals $A$; all higher bits equal $B$, and lower bits are zero. These functions need only be acquired once.

<figure class="scc-plate">
  <a href="../assets/scc/15-residue-acquisition.svg" aria-label="Open full-size mathematical plate"><img src="../assets/scc/15-residue-acquisition.svg" alt="The admissible validity and sign combinations at weight one yield integers zero, two and negative two, with four-bit words 0000, 0010 and 1110."></a>
  <figcaption><strong>Plate XV.</strong> Exact signed contributions at weight one. The higher bits reuse the negative-sign function.</figcaption>
</figure>

Let $N_j$ count pairs with inactive weight at most $j$, including never-admissible pairs. The common rank gives

$$
N_j\leq 2^{e+k-\kappa}\sum_{i=0}^{\min(j,\kappa)}\binom{\kappa}{i}.
$$

The syndrome selectors cost at most $S_e=\max(0,2^e-2)$ products: split each prefix indicator into its children with one multiplication. A pair of weight $i$ requires at most $2i+1$ products for its validity and sign, multiplying the selector by its inactive-coordinate literals and affine sign bit. Store those functions.

Add the signed words in one fixed order, column by column, retaining earlier carries. A binary full adder has carry $ab+(a+b)c$, costing at most two products. Pairs born at plane $i$ have zero earlier bits and carries. One evaluator thus realizes all planes through $j$ with upper budget

$$
A_j=S_e+(2j+3)N_j,
$$

whose exact increment is

$$
A_j-A_{j-1}=(2j+1)(N_j-N_{j-1})+2N_j.
$$

The first term pays for newly introduced validity/sign functions; the second extends the carry network. Earlier functions pull back along nested quotient maps instead of being fitted independently. This is a constructive bound across residue levels, not yet a bound on adding an original circuit gate.

### A common filtered integer algebra

On any common feedback-syndrome slice use affine coordinates $w$. Write the gauged numerator as the square-free integer polynomial

$$
G(w)=\sum_S c_S w_S.
$$

An affine literal has coefficient valuation at least degree minus one (and at least zero). An affine sign character has coefficient valuation at least degree, since it is a signed product of factors $1-2w_i$. A contribution of weight $i$ is $2^i$ times $2i$ affine literals times such a sign. Its coefficient of degree $d$ has valuation at least $\max(i,d-i)$. Reducing repeated variables cannot increase degree. Adding contributions therefore preserves

$$
2^{\lceil |S|/2\rceil}\mid c_S.
$$

<figure class="scc-plate">
  <a href="../assets/scc/16-coefficient-lattice.svg" aria-label="Open full-size mathematical plate"><img src="../assets/scc/16-coefficient-lattice.svg" alt="A grid of degrees zero to eight and valuations zero to four marks precisely the admissible pairs valuation at least the ceiling of half the degree."></a>
  <figcaption><strong>Plate XVI.</strong> Literal coefficient-capacity region. The excluded region follows from the shared circuit representation, not a statistical trend.</figcaption>
</figure>

This lattice is a subring and stable under affine substitution. If the entire numerator is divisible by $2^s$, its coefficients are also divisible by integral Möbius inversion. Write $Y=G/2^s$. Whenever its lower $p$ bits are constant on the slice, subtract their common residue and divide by $2^p$. Reducing modulo two gives the next bit, of binary degree at most $2(s+p)$. The lower-plane arithmetic is retained rather than replaced by independent fits.

### Necessary demand from the dual, not the forward degree

For a bent decision on $2m$ inputs, write $s=t-m$. The normalized gauged spectrum is the sign of the dual plus a common quadratic phase. Its lowest bit is one, so the next bit has degree at most $2s+2$ on every syndrome slice.

Extending the slice polynomials by their selectors gives $\deg F^\star\leq e+2s+2$. The earlier ordered spectral capacity at full support gives $\kappa<5s$ for positive slack. Every syndrome requires some label of weight at most $s$, so

$$
2^e\leq\sum_{i=0}^{\min(\kappa,s)}\binom{\kappa}{i}
\leq2^s(3/2)^\kappa.
$$

Thus $e<4s$ and

$$
\deg F^\star\leq6s+1\quad(s\geq1).
$$

At zero slack the dual is quadratic. This is an observable property of the single target's spectrum; the original circuit need not compute a dual output.

Choose $m=2\ell+1$. The quadratic permutation $\pi$ fixes $z_0,w_1,\ldots,w_\ell$ and sends $z_i$ to $z_i+w_i z_{i-1}$. Its inverse substitutes $z_i=a_i+w_i z_{i-1}$ repeatedly. The decision $f(x,y)=x\cdot\pi(y)$ is cubic and bent; its dual $b\cdot\pi^{-1}(a)$ has degree $\ell+2$.

<figure class="scc-plate">
  <a href="../assets/scc/17-inverse-chain.svg" aria-label="Open full-size mathematical plate"><img src="../assets/scc/17-inverse-chain.svg" alt="Four inverse-coordinate expansions for three triangular updates show the degree-four term w3 w2 w1 a0 in the last coordinate. Multiplication by b3 gives dual degree five."></a>
  <figcaption><strong>Plate XVII.</strong> Exact inverse-chain specimen. The fourteen-input cubic decision requires at least eight products and has an explicit ten-product construction.</figcaption>
</figure>

The dual-degree inequality yields

$$
m+\left\lceil\frac{\ell+1}{6}\right\rceil
\leq C_\times(f)\leq m+\ell.
$$

This grows linearly beyond the elementary scalar floor $m$. The six-input specimen has exact complexity four. It is not a superlinear lower bound or a claim of general optimality.

The [technical manuscript](https://github.com/grandchallenge/MATHSOLVE/blob/4df44aa0e1d4225eaa90d80b65262126afc7587a/research/SCC-001/RESIDUE_ACQUISITION_LATTICE.md) and [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/4df44aa0e1d4225eaa90d80b65262126afc7587a/research/SCC-001/residue_acquisition_replay.py) record the proof and limits. Exact CPU regression: 100 circuits, 35,306 carry-plane checks, 5,372 signed sums and integer coefficient checks each, 178 syndrome slices, 389 constant-lower-plane degree checks, 500 incremental budget checks and three full inverse-chain fixtures. No independent certification or novelty claim.

**The frontier:** an original gate can change the bank of syndrome/kernel pairs and reveal many consequences of acquired factors. The evaluator does not justify charging those as independent original-gate acquisitions. We still require target-conditioned joint obligations that cannot all be discharged by a cheap change of bank.


## VII-H. When spectral evaluation itself becomes counting

**Research continuation, 6 December 2026 UTC.** The preceding residue evaluator has a shared constructive budget, but it can grow exponentially. Can every such evaluator be compressed to polynomial size in the original forward circuit? A counting reduction gives a precise boundary. It also shows why numerical evaluation and symbolic acquisition must be distinguished.

### A cheap cubic function with a counting spectrum

Let $R(u,w)$ be a verifier with instance bits $u$, witness bits $w$ and intermediate gate nodes. Supply a separate input coordinate $r_j$ for each node. Each consistency expression $q_j=r_j+\mathrm{op}_j$ is affine or quadratic. For a fixed instance and witness, the equations $q_j=0$ have exactly one solution, obtained by forward substitution. The final coordinate is the acceptance bit.

Collect the instance coordinates, consistency expressions and final acceptance coordinate into a quadratic map $H(y)$, where $y=(u,w,r)$ has dimension $d$. Introduce one multiplier coordinate per component of $H$ and set

$$
F(x,y)=x\cdot H(y).
$$

This is a cubic decision function with an explicit small circuit. It evaluates local constraints on supplied variables, rather than searching for witnesses. Summation over the multiplier coordinates in the normalized Walsh transform gives

$$
W_F(a,b)=2^{-d}\sum_{y:H(y)=a}(-1)^{b\cdot y}.
$$

At the frequency $a(u)=(u,0,\ldots,0,1)$ with $b=0$, this is exactly $2^{-d}N(u)$, where $N(u)$ counts accepting witnesses. The unique extension of each witness prevents multiplicity from the gate variables.

An explicit programmable family uses one enable bit for each possible three-literal clause on $k$ witness bits, allowing repeated literals. There are $\binom{2k+2}{3}$ such clauses. The fixed verifier tests all enabled clauses with polynomially many gates. Every 3-CNF instance on those variables maps to an enable mask by removing duplicates and padding shorter clauses with repetitions. The number of satisfying assignments is preserved. Thus evaluating this slice includes exact model counting. The family has known granularity $d$: all coefficients have denominator dividing $2^d$, and enabling only negative unit clauses gives one witness.

### The count is already present before the last gate

Remove only the acceptance multiplier to obtain $F_0$. Let $\alpha$ be that multiplier and $\beta$ the final acceptance coordinate. All earlier nonlinear features ignore $\alpha$; the new product $\alpha\beta$ is genuinely independent modulo the earlier affine span. At the designated frequency the four old mask spectra, in units of $2^{-d}$, are

$$
(0,\ 2^k,\ 0,\ 2^k-2N(u)).
$$

The first and third vanish by summation over the unused multiplier. The second counts every witness, and the fourth signs the witnesses according to acceptance. The shared four-mask law therefore gives

$$
2^d W_{F_0+\alpha\beta}(a(u),0)
=\tfrac12(0+2^k+0-(2^k-2N(u)))=N(u).
$$

<figure class="scc-plate">
  <a href="../assets/scc/18-counting-revelation.svg" aria-label="Open full-size mathematical plate"><img src="../assets/scc/18-counting-revelation.svg" alt="Eight labelled witnesses with three accepting. The four scaled old mask spectra are zero, eight, zero and two. The new product reveals count three via the signed sum divided by two."></a>
  <figcaption><strong>Plate XVIII.</strong> Exact illustrative instance with eight witnesses and three accepting. The fourth mask already contains the count. The gate changes which consequence is visible, rather than independently solving a counting problem.</figcaption>
</figure>

This is not a claim that the entire earlier spectral bank is easy to evaluate. In fact the fourth mask already encodes counting. It is a precise failure of accounting based on the selected output alone.

### The polynomial evaluator barrier

At budget $t$ write $s=t-d$. On the chosen slice the scaled numerator is $2^sN(u)$. Any quadratic sign gauge changes at most its sign. The entire residue modulo $2^{s+k+2}$ recovers the count by taking its centered signed representative, absolute value, then dividing by $2^s$. The bit at position $s$ is also the parity of the count, regardless of sign. Affine frequency coordinates and quotient maps have polynomial descriptions for any fixed polynomial-size history and can be supplied as nonuniform advice.

Consequently a polynomial-size exact evaluator for all residue planes through sufficient polynomial precision, for every polynomial-size forward Boolean circuit family, implies that every function in the counting class #P has polynomial-size binary-output circuits. In particular NP would be contained in P/poly. Conversely, polynomial-size circuits for counting functions suffice to evaluate exact Walsh coefficients: count inputs for which the decision plus the frequency character equals one, subtract twice this count from the total number of inputs, and apply the normalization and gauge. The uniform version is analogous, with polynomial-time counting algorithms instead of nonuniform circuits.

This is an equivalence for the unrestricted polynomial endpoint-evaluator assertion, not a proof that counting lacks polynomial-size circuits. Nor does it prove an all-mask complexity jump. It shows why we cannot simply bound the minimum literal evaluator cost by a polynomial original-gate charge without confronting counting complexity. The special small-slack theorems remain valid.

The [technical manuscript](https://github.com/grandchallenge/MATHSOLVE/blob/b58d904a8b639d56e0be2674ce181d9ae7f1b326/research/SCC-001/SPECTRAL_COUNTING_BARRIER.md) and [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/b58d904a8b639d56e0be2674ce181d9ae7f1b326/research/SCC-001/spectral_counting_replay.py) give the reduction and its boundaries. Finite replay passes 14,912 full fibre-frequency checks, 14,912 four-mask checks, 84 signed residue checks, and 281 programmable clause masks with 1,610 witness extensions. The catalog checks verify graph consistency, not a full transform of the large circuits. No independent certification or novelty claim.

**The next distinction:** a symbolic factor presentation can be acquired one local gate equation at a time, while contracting that presentation numerically can encode counting. SCC needs a target-conditioned obstruction to common symbolic presentations or continuation contracts, not a charge for solving every numerical consequence. No superpolynomial lower bound follows here.


## VII-I. The cost of combining contexts

!!! info "Result status and theorem spine"
    **Support:** exact author-derived propositions, elementary binary linear algebra and finite counting, with bounded exact regression. No independent mathematical adjudication, Lean certification or novelty assessment.

    **Boundary:** a single decision table can force exponentially many mixed products, even when local computations are free. The robust existence theorem is nonconstructive; it does not identify a succinct explicit hard family or establish a SAT lower bound.

    **Spine:** universal interpolation → synchronized selector revelation → common pure-bank capacity → counting mixed histories → missing explicit target obstruction. The first executable successor is to identify a target-conditioned constraint on synchronized factorizations and test it against the equality and saturation counterfamilies.

### One answer versus a library of answers

An equality test on two binary strings illustrates the distinction. The product

$$
E_n(x,y)=\prod_{i=1}^n(1+x_i+y_i)
$$

uses exactly $n-1$ ANDs. Its degree is $n$, which proves the matching lower bound. Yet when the selector $y$ changes, the functions of $x$ are all $2^n$ point indicators. They form a basis of the entire Boolean truth space.

To acquire all those functions simultaneously in an ordinary circuit on $x$ alone, so that each is a free affine readout, requires exactly $2^n-n-1$ ANDs. The lower bound is dimension counting, and acquiring all nonlinear monomials in increasing degree attains it.

<figure class="scc-plate">
  <a href="../assets/scc/19-contextual-acquisition.svg" aria-label="Open full-size mathematical plate"><img src="../assets/scc/19-contextual-acquisition.svg" alt="Eight by eight identity table for equality on two three-bit strings, with eight independent residuals. A selected equality decision uses two ANDs, whereas acquiring a basis for all eight residuals on three input bits uses four ANDs. The exact counts diverge exponentially with bit length."></a>
  <figcaption><strong>Plate XIX.</strong> Exact equality truth table and two distinct computational tasks. The identity matrix counts independent residuals, not the number of independent products required by one indexed decision circuit.</figcaption>
</figure>

| Bits per string | Selected equality | Simultaneous materialization |
| ---: | ---: | ---: |
| 3 | 2 | 4 |
| 8 | 7 | 247 |
| 16 | 15 | 65,519 |
| 20 | 19 | 1,048,555 |

All entries are exact AND counts in the respective models. The previous [selector acquisition theorem](https://github.com/grandchallenge/MATHSOLVE/blob/b1cb378d6464e7d54d7a2fd2094d2049e6710a4c/research/SCC-001/SELECTOR_ACQUISITION_TRANSPORT.md) identifies the actual one-gate wedge quotient behind such revelation. There is no general polynomial-overhead conversion from selected decisions to a materialized bank of all residuals.

### A necessary demand in the original history

Split the input into $n$ bits of $x$ and $m$ bits of $y$. Classify each actual product semantically: $j_x$ products depend only on $x$, $j_y$ only on $y$, and $s$ depend on both. Constant products are assigned to the first class. This works even when the three types interleave. The total charged count is $j_x+j_y+s$.

Let $V_x$ be the span of the constant, raw $x$ coordinates and all the first-class gate outputs. Its dimension minus one is at most $n+j_x$. Fixing $y$, we can grant this entire local bank and then evaluate the mixed gates in their original order; the other local gates become constants. Granting the bank is a necessary-condition relaxation, not a proof that it can be independently computed in $j_x$ gates.

A suffix of $s$ ANDs has relative degree at most $s+1$ in its granted features: reverse the gate extensions, replacing a new feature by its two operands, while Boolean idempotence removes repetitions. If $R(F)$ is the binary rank of the indexed truth table, every residual belongs to the same relative-product space, so

$$
B(D,k)=\sum_{i=0}^{\min(D,k)}\binom Di,\qquad
R(F)\leq\min\{B(n+j_x,s+1),B(m+j_y,s+1)\}.
$$

For fixed allowance $s$, let $L$ be the least integer $D$ with $B(D,s+1)\geq R(F)$. The residual dimension demand on the first bank is $\max(0,L-(\dim V_x-1))$. Every new local product reduces it by at most one unit. The analogous demand on the second bank counts disjoint gates. This is an original-model acquisition law for that fixed allowance.

But there is a second restriction. Each mixed operand is a sum of one local function on each side and a fixed linear combination of previously acquired mixed features. Collecting the two local functions per side at every mixed gate yields two signatures, each of at most $2s$ bits. All mixed work factors through these signatures; the final output has the form

$$
F(x,y)=A(x)+B(y)+H(\sigma_x(x),\sigma_y(y)).
$$

The same $s$ ANDs compute a formal extension of $H$. Thus the number of residual directions is at most $2^{2s}+1$, including the final purely local term. Since $B(2s+1,s+1)\geq2^{2s}+1$, the least dimension $L$ cannot exceed $2s+1$. The rank demand cannot force superpolynomial total work. This is a ceiling on the statistic, not on actual circuit complexity.

The tradeoff is exponential in a different task: if selector-dependent affine coefficients are granted freely after the selector is fixed, a common bank supporting equality with $k-1$ further products needs dimension at least $(k/e)2^{n/k}$. Partitioning into $k$ nearly equal blocks, acquiring all within-block monomials, and multiplying the chosen block indicators attains that scale. In the actual synchronized model those coefficients are not free; with no selector-local gate outputs, equality needs at least $n-1$ suffix gates by its degree in the selector. An infeasible cut is not a lower-bound proof.

### An independent demand on mixed computational work

Now grant all purely local functions of either input group for free, even if they have very large local computational costs. We charge only the ANDs that combine the two groups. This strictly relaxes the original model, and therefore a lower bound here is also necessary in that model.

There are $N=2^n$ possible first inputs and $M=2^m$ possible second inputs. A local function is specified by $N$ or $M$ bits respectively. Each operand of mixed gate number $i$ is the sum of two local functions and a binary mask selecting previously available mixed features. It therefore has at most $2^{N+M+i-1}$ descriptions. The output selects two local functions and a mask of the mixed features. Counting these descriptions, padding shorter histories with zero gates, bounds the number of decision tables realizable with at most $s$ mixed gates by

$$
2^{A},\qquad A=(2s+1)(N+M)+s^2.
$$

There are $2^{NM}$ distinct decision tables. This time we count synchronized descriptions of computations, not the independent residuals visible after changing a selector. The count applies even to interleaved local and mixed gates because the unrestricted local bank contains every possible local function.

The conclusion is stable under uniform approximation. Put $Q=NM$. A Hamming ball containing all tables that disagree with a given table on at most one quarter of its entries has size less than $2^{13Q/16}$. This follows from the binomial generating function at $1/3$ and the exact inequality $2^{19}<3^{12}$. If $N\leq M$, $N\geq64$ and $s=\lfloor N/64\rfloor$, then

$$
A\leq Q/16+Q/32+Q/4096<Q/8.
$$

Multiplying the number of descriptions by the size of the error ball proves that the fraction of all decision tables admitting such an approximation is at most $2^{-NM/16}$. Except for that fraction, more than $\lfloor2^{\min(n,m)}/64\rfloor$ mixed gates are necessary even at uniform output error one quarter. The target still has just one output.

The bound has the correct worst-case exponential scale in the model with free local functions. Fix a reference input $x_0$. Every decision table has the representation

$$
F(x,y)=F(x_0,y)+\sum_{a\neq x_0}1_{x=a}(F(a,y)+F(x_0,y)).
$$

At most $N-1$ mixed gates suffice, or $M-1$ if we exchange the roles. The local functions in this construction may themselves be very costly. Thus the relaxed model isolates an unavoidable cross-context expense from the expense of acquiring local features.

### What is still missing

The counting argument shows that the desired phenomenon exists abundantly, even allowing arbitrary local reuse and approximation. It does not provide an explicit succinct family. Large residual rank is insufficient: equality already has maximal rank. Nor may we take the complexity of evaluating all residuals as the cost of the original circuit.

We must instead find a necessary property of the indexed function itself that obstructs every cheap synchronized factorization through local signatures and a common mixed history. The property must be independently established for the target, and its transport must be bounded in the actual circuit model. Counting proves existence of expensive histories; an explicit structural obstruction must replace counting to advance the original lower-bound problem.

The [technical manuscript](https://github.com/grandchallenge/MATHSOLVE/blob/0963a831ce97acb24e0ec23d23d089460ffa0d54/research/SCC-001/CONTEXTUAL_ACQUISITION_TRADEOFF.md) and [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/0963a831ce97acb24e0ec23d23d089460ffa0d54/research/SCC-001/contextual_acquisition_replay.py) include the semantic classification, common-bank tradeoff, signature ceiling, constructive materialization conversion, class-sensitive error bounds and robust counting theorem. Replay passed 384 histories, 1,554 gates, 2,880 indexed reconstructions, 65,852 small approximate equality tables, 190 exact counting comparisons, 300 local-bank upper reconstructions and predecessor regression. The robust asymptotic statement is proved by counting, not finite enumeration.

**Reader's reconstruction:** on two three-bit strings, write the eight equality residuals as rows of a matrix. Construct the equality test from three affine equality bits using two products. Then construct a three-bit bank containing all nonlinear monomials using four products. Explain why each cost is optimal in its own task, and why neither the rank nor the number of residuals identifies the mixed computational difficulty of an arbitrary decision table.


## VII-J. The depth of acquiring relationships

!!! info "Result status and theorem spine"
    **Support:** exact author-derived propositions and bounded finite regression; elementary polynomial expansion and matrix elimination.

    **Boundary:** exponential mixed-gate lower bounds for explicit equality at fixed mixed depth, and exact characterization at depth one. No unrestricted superpolynomial lower bound or independent certification.

    **Spine:** synchronized mixed history → bounded formal bidegree → independent centered-rank demand → matching block construction → remaining unrestricted-depth obstruction.

### Removing purely local work

The distinction between evaluating equality and materializing all its residuals was essential in VII-I. How much synchronized work is necessary if only a few successive layers of mixed products are permitted?

Grant all functions of either input group separately for free. Classify the actual gate outputs by semantic dependence, not syntactic appearance. The number of mixed gates is $s$. Their mixed depth $d$ counts direct dependencies between mixed outputs, treating local functions as freely available inputs. This need not equal ordinary circuit depth.

Each mixed operand is the sum of one local function from each side and an affine combination of earlier mixed outputs. Across the history, the spans of these local operand functions modulo constants have dimensions $a,b\leq2s$. Choose bases, regarded as formal Boolean inputs. A gate at mixed depth $h$ has formal polynomial degree at most $2^h$. The local functions may themselves have very high degree in their raw input variables.

Center the decision table at reference inputs $x_0,y_0$:

$$
C_F(x,y)=F(x,y)+F(x,y_0)+F(x_0,y)+F(x_0,y_0).
$$

All sums are binary. This removes any contribution depending on just one group, isolating the joint response.

### Capacity from balanced bidegree

The formal mixed output is a polynomial in local basis coordinates $u,v$ of total degree at most $2^d$. A monomial $u_Iv_J$ contributes the centered outer product

$$
(u_I(x)+u_I(x_0))(v_J(y)+v_J(y_0)).
$$

Terms with an empty index set vanish. Put $k=2^{d-1}$ for positive mixed depth. Every remaining monomial has total degree at most $2k$. Group the monomials with $|I|\leq k$ by their first index set; every other monomial has $|J|\leq k-1$, so group those by their second index set. Each group contributes one outer product, regardless of how many terms were generated by reuse.

With the binomial sum $B(D,k)$ defined in VII-I, this yields

$$
\mathrm{rank}_{\mathbb F_2} C_F
\leq B(a,k)+B(b,k-1)-2
\leq B(2s,k)+B(2s,k-1)-2.
$$

The roles of the two sides can be exchanged. The subtraction removes the constant monomial from each count. At depth zero the centered table is zero.

For equality on strings of length $n$, the centered table, after deleting its zero reference row and column, is the identity plus the all-ones matrix of size $2^n-1$. Its kernel is exactly the constant direction, so its rank is $2^n-2$. Consequently

$$
2^n\leq B(2s,k)+B(2s,k-1).
$$

If $1\leq k<n$, the binomial generating-function estimate gives

$$
s\geq\frac{k}{2e}2^{(n-1)/k}.
$$

For fixed depth this grows exponentially in the number of bits per string. It is an independently derived necessity on actual mixed gates. At a fixed depth allowance the least slot dimension required by the binomial inequality defines a residual demand decreasing by at most two units per mixed gate. Changing the depth allowance changes that demand.

### Depth one is exactly characterized

A single mixed product at depth one has, after centering, at most two rank-one terms. Conversely any two centered rank-one terms can be obtained by one product:

$$
(p(x)+w(y))(r(x)+q(y))
=p(x)q(y)+r(x)w(y)+p(x)r(x)+w(y)q(y).
$$

The last two terms are local and may be canceled freely. A binary rank decomposition of the centered table gives a matching construction by pairing its terms two at a time. A leftover term costs one product. Restoring the reference row and column also requires only local functions. For an arbitrary rectangular table the exact optimal mixed-gate count at depth at most one is

$$
\left\lceil\frac{\mathrm{rank}_{\mathbb F_2} C_F}{2}\right\rceil.
$$

This is an equality, not merely a necessary rank statistic. It applies when all local functions are free, not to ordinary total multiplicative complexity.

### Matching scale at greater depth

Partition the positions into $k$ nearly equal blocks. Within each block of size $b_i$, the depth-one characterization computes block equality with $2^{b_i-1}-1$ mixed gates. Combine the block equalities by a balanced product tree of $k-1$ gates. With $k=2^{d-1}\leq n$, the total is at most

$$
s\leq\sum_{i=1}^k2^{b_i-1}-1.
$$

This has the same exponential scale as the lower bound for fixed depth. Local functions may be expensive to acquire in an ordinary circuit; that cost is not included here.

<figure class="scc-plate">
  <a href="../assets/scc/20-mixed-depth-capacity.svg" aria-label="Open full-size mathematical plate"><img src="../assets/scc/20-mixed-depth-capacity.svg" alt="Integer lower and constructive upper mixed-gate bounds for equality of two sixteen-bit strings: at depth one both counts are 32767; at depths two, three and four the intervals are 181 to 255, 18 to 31, and 8 to 15 respectively."></a>
  <figcaption><strong>Plate XX.</strong> Bounds for the same equality target under different depth allowances. Only the depth-one count is asserted optimal. The other intervals bound the minimum; local preprocessing is free.</figcaption>
</figure>

Polynomial mixed-gate budgets require depth at least $\log_2 n-\log_2\log_2 n-O(1)$, with the constant depending on the polynomial exponent. The block construction reaches this depth scale. Equality has an ordinary construction with $n-1$ products, so an unrestricted exponential lower bound is impossible for this calibration target.

### Approximation and the next obstruction

For allowed uniform error $E$, minimize the centered binary rank over all tables differing from the target on at most an $E$ fraction of entries. Call this minimum $R_E(F)$. The exact depth-one characterization makes its optimal approximate cost $\lceil R_E(F)/2\rceil$. At greater depth the same minimum rank can be used in the balanced-bidegree inequality.

This is a matrix rigidity problem. It supplies a precise target-side demand to investigate rather than an assumed complexity lower bound. Equality does not provide constant-uniform-error rigidity: the zero output already has error $2^{-n}$. The earlier diagonal-retention and false-positive controls preserve exponential fixed-depth demand, but they are a different error model.

The next task is to account for the actual mixed dependency profile rather than a globally imposed depth allowance. Can an explicit target force expensive interaction even when a long chain of reused mixed features is permitted? Counting rank without controlling that chain is insufficient.

The technical proof and replay are recorded in [MIXED_DEPTH_CAPACITY.md](https://github.com/grandchallenge/MATHSOLVE/blob/59da63489b8ef88dca5f1c1f2ab36bb9bc861b9b/research/SCC-001/MIXED_DEPTH_CAPACITY.md) and [mixed_depth_capacity_replay.py](https://github.com/grandchallenge/MATHSOLVE/blob/59da63489b8ef88dca5f1c1f2ab36bb9bc861b9b/research/SCC-001/mixed_depth_capacity_replay.py). Finite regression covers 512 actual histories, 2,371 gate transitions, 1,360 arbitrary table reconstructions, 21 equality depth cases, and 1,793 integer capacity comparisons. The asymptotic results follow from the proofs, not finite enumeration.

**Reader's reconstruction:** for two three-bit strings, form the centered equality matrix and compute its rank. Pair the terms of a rank decomposition using the one-product identity above. Explain why three mixed products are unavoidable at depth one, while the ordinary equality test uses just two. Identify the hypothesis that prevents this from being an unrestricted lower bound.


## Compatible extension in a single-output cubic

The [continuation of Three tests of necessity](research/three_tests_of_necessity.md#v-from-simultaneous-constraints-to-an-obstruction-to-extension) establishes a quadratic obstruction map on the quotient of candidate directions by an already compatible subspace. Its common zero locus, exact signed dual count and dependency-sensitive capacity bound distinguish separate feasibility from joint extension. For the actual nine-input selector-encoded target, exhaustive five-space exclusion and an independent local extension check prove that at least five AND gates are necessary, while nine suffice; every circuit with at most four AND gates errs on at least one input in 64 under uniform sampling. See [MATHSOLVE #1487](https://github.com/grandchallenge/MATHSOLVE/pull/1487). This is a finite single-output advance, not a superlinear or SAT bound.

## VII-K. Compositional certificates of acquisition

**Research continuation, 6 December 2026 UTC.** We now separate a certificate of computational structure from an evaluation of its consequences. The certificate specifies a semantic interface and a resource contract. The aim is to prove entire families of executions without listing every gate. The method is related to compositional resource analysis, but here the resource is the number of charged Boolean products.

### Exact interfaces and the frame rule

A computational state $V$ is a linear space of available Boolean functions, containing one. An exact certificate $V\to W$ asserts that legal products extend it to exactly $W$, retaining every intermediate feature. Remove redundant products and its charge is exactly $\dim W-\dim V$. This is independently optimal for attaining $W$, since every product introduces at most one independent direction.

If $S$ already contains $V$, replay the certified history in $S$, skipping products already available. Inductively each replay state is the sum of $S$ and the corresponding original state; therefore all operands are available and the endpoint is $S+W$. The exact contextual charge is

$$
c_S(W)=\dim W-\dim(S\cap W).
$$

This is optimal even among continuations that use extra intermediates. Two certificates from the same initial state can therefore be composed with exact cost $\dim(W_1+W_2)-\dim V$. Shared acquired structure is paid for once. For many certificates, frame each one by the entire accumulated sum, not by independent pairwise overlap estimates.

If banks $A,C$ are already available in $S$, their product bank $AC$ is the span of all products of their members. Bilinearity permits choosing bases and acquiring only independent basis products. The exact charge is $\dim(S+AC)-\dim S$.

The certificate rules are atomic legal product, sequential composition, framing, product-bank acquisition, parameterized induction, and hiding. Hiding means a weaker advertised output contract; it does not erase the resource needed for its private realization.

### Which interfaces can be attained exactly?

Given $V\subseteq W$, repeatedly adjoin only products lying in $W$:

$$
W_0=V,\qquad
W_{i+1}=W_i+\mathrm{span}\{uv:u,v\in W_i,\ uv\in W\}.
$$

Every round is legal because a basis can be selected from its safe products. At the fixed point every safe product is already available. Any other history staying inside $W$ is contained in that fixed point by induction. The fixed point is therefore the greatest exactly attainable interface inside $W$, and $W$ itself is exactly attainable precisely when the iteration reaches it. This is a mathematical characterization, not an efficient test on arbitrary succinct inputs.

Exact attainable interfaces from a common state are closed under sums, but their ordinary intersections need not be attainable.

<figure class="scc-plate">
  <a href="../assets/scc/21-certificate-hiding.svg" aria-label="Open full-size mathematical plate"><img src="../assets/scc/21-certificate-hiding.svg" alt="Two legal histories compute ab then abc, or ac then abc. Each costs two products. Their intersection retains only abc beyond the affine space and cannot be attained by a legal first nonredundant gate. The union costs three products."></a>
  <figcaption><strong>Plate XXI.</strong> Exact three-bit interface example. The converging arrows indicate taking the intersection, not executing another gate.</figcaption>
</figure>

The target $abc$ is available through either private intermediate $ab$ or $ac$. But the intersection of their two attained spaces adds only $abc$ to the original affine space. No product of affine functions has degree three, so no nonredundant first gate can remain in this intersection.

For the conjunction of all $n$ inputs, the advertised endpoint adds one dimension, but the degree lower bound and explicit product chain give exact cost $n-1$. At least $n-2$ additional dimensions must be acquired privately. Hiding does not conserve the advertised rank charge. A sound certificate must retain its private realization witness, or a sound description of it.

For an advertised interface $U$, the least cost is its rank gap over $V$, plus the minimum extra dimension of an exactly attainable interface containing $U$. This completion defect is exact, but minimizing it simply restates the acquisition problem. It is not an independently established lower bound.

### A family theorem with an exponential execution

Split the inputs into independent blocks with local unital banks $A_i$ of dimension $d_i$, containing their respective coordinate functions. Their sum has dimension $1+\sum_i(d_i-1)$. The joint tensor bank has dimension $\prod_i d_i$: products of independent local bases are independent on the Cartesian product.

Two disjoint banks of dimensions $a,b$ can be merged in exactly $(a-1)(b-1)$ additional products. Multiply each nonconstant basis function of one by each nonconstant basis function of the other. These give the new independent tensor directions, with both operands already available. The semantic and resource step holds for all block sizes. By recursive merging in any binary tree, the total exact relative cost is

$$
\prod_i d_i-1-\sum_i(d_i-1).
$$

Acquiring the local banks initially may have its own cost. A larger ambient state may already contain mixed products; use the frame rule to account for that overlap.

<figure class="scc-plate">
  <a href="../assets/scc/22-tensor-certificate.svg" aria-label="Open full-size mathematical plate"><img src="../assets/scc/22-tensor-certificate.svg" alt="Four two-dimensional local banks merge into two four-dimensional banks at cost one each; the final sixteen-dimensional bank costs nine further products. Total eleven."></a>
  <figcaption><strong>Plate XXII.</strong> Exact four-bit instance of the uniform tensor-fold certificate. The tree describes certified bank merges, not four individual gate operands.</figcaption>
</figure>

For one coordinate per block, $d_i=2$. The certificate proves that acquiring the full truth-function space needs exactly $2^n-n-1$ products. The induction proof requires no expansion of the exponentially many monomials or gate steps. The numerical cost has only a linear number of binary digits.

This is a genuinely compressed mathematical proof of a large execution's semantics and exact resource requirement. It does not assert a compact certificate for every computation or polynomial-time discovery of these proofs.

The distinction from single-output complexity is essential: equality on two blocks of $n$ bits needs only $n-1$ products, while a common local bank materializing every fixed-selector response needs $2^n-n-1$ products. The certificate is for the specified materialized family, not the cheap indexed decision.

The [technical manuscript](https://github.com/grandchallenge/MATHSOLVE/blob/2e3e51d1d6b2a9c201c4aad1099f13fc33a57589/research/SCC-001/COMPOSITIONAL_CERTIFICATES.md) and [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/2e3e51d1d6b2a9c201c4aad1099f13fc33a57589/research/SCC-001/compositional_certificate_replay.py) provide the proof and boundaries. The replay independently enumerates all 67 interfaces above the affine space on three bits (59 exactly attainable), 3,953 frame executions, 3,481 join and internal-meet checks, 84 tensor families and 156 merges. It tests full banks through seven bits and hidden-interface conjunctions through eight bits. Author-derived proof and regression, not independent certification or a novelty assertion.

**Next research objective:** derive necessary continuation interfaces from the single target itself. Exact contracts and parameterized resource proofs now compose, but a target must independently force the interfaces being certified. We cannot impose a large materialized bank simply because its consequences are definable.



## VII-L. Necessary continuation certificates

**Research continuation, 6 December 2026 (Vancouver).** The exact acquisition contracts above need not be chosen by a circuit designer. We now derive a necessary contract from the single indexed target itself, including an independent private-resource charge at a tight continuation budget.

Split inputs into data $x$ and context $y$. In any actual history let $j$ count gates whose output depends only on context, including constants, and let $s$ count all data-bearing gates. They may interleave, and a context-only gate may use data-bearing predecessors. Retain the latter outputs as a symbolic bank, without claiming they can be computed in isolation.

The actual ordered data-bearing gates have one common formal representation

$$
f(x,y)=A(x)+B(y)+H(Lx+R(y)).
$$

Here $A$ is affine, $L$ is linear into the $2s$ formal operand coordinates, and every coordinate of $R$ is an affine combination of context inputs and actual context-only gate outputs. The feedback and output masks in $H$ are shared across all contexts.

Let $P(y)$ be the translation class of $f(\cdot,y)$ modulo affine functions of the data. If the restrictions are quadratic, this is exactly their polar matrix. Let $M$ count the classes, and $d$ be the codimension of the space of data directions whose derivative is constant for every restriction. The kernel of $L$ lies in that space.

Take the quotient signature $C(y)=R(y)+\mathrm{im}\,L$. Equal signatures imply equivalent restrictions: their raw operand vectors differ by a common data translation. Thus the target class map factors through one common signature, not independent local readouts.

Let $1+l$ be the dimension of the span of one and the signature coordinates, and $1+a$ the dimension of its intersection with the affine context space. Since at most $j$ new context directions were acquired, the actual history obeys

$$
\lceil\log_2 M\rceil\leq l\leq2s-d,\qquad j\geq l-a.
$$

Define $\rho_a(P)$ as the minimum, over all linear maps of rank $a$ on context, of the maximum number of distinct classes on any fibre. The affine forms in the actual signature can be used as its first $a$ coordinates. On each fibre only $l-a$ other bits remain, so

$$
\rho_a(P)\leq2^{l-a}.
$$

These obligations use the same $l,a,s,j$. When $M=2^q$ and $2s=d+q$, the signature fibres must coincide exactly with the target class fibres. If only constants are affine functions constant on these fibres, then all $q$ nonconstant signature directions must be acquired nonlinearly, and $j\geq q$.

### An explicit tight private-acquisition family

For each of $q$ blocks let data coordinates be $a_i,b_i,c_i$ and context coordinates $u_i,v_i$. Define

$$
h_i=u_iv_i,\qquad f=\sum_{i=1}^q a_i(b_i+c_i h_i).
$$

The polar class is exactly the vector of context products, and the common data radical is zero. Thus $M=2^q$ and $d=3q$. The zero-label fibre contains zero and every context unit vector, so it admits no nonconstant affine function constant throughout. It follows that $s\geq2q$ and, at equality, $j\geq q$. Computing the context products, then the two data products in each block, attains both minima jointly.

The all-budget tradeoff follows from a separate incidence argument. For a context map of rank $a$ choose independent columns, with $p_i$ columns in context pair $i$. The zero fibre of each product permits the zero vector and selected unit vectors, while the one fibre is fixed. Summing over label fibres gives at least $\prod_i(p_i+2)$ distinct label/image incidences. Dividing by $2^a$ shows

$$
\rho_a(P)\geq2^{q-a/2}.
$$

Combining with the common signature bounds yields $l+j\geq2q$ and hence

$$
s\geq2q,\qquad 2s+j\geq5q.
$$

<figure class="scc-plate">
  <a href="../assets/scc/23-necessary-continuation.svg" aria-label="Open full-size mathematical plate"><img src="../assets/scc/23-necessary-continuation.svg" alt="For two blocks, four context classes require at least four data-bearing gates. At four data gates, at least two private context gates are required, and a six-gate construction attains this point. With zero private context gates, at least five data gates are required."></a>
  <figcaption><strong>Plate XXIII.</strong> Necessary budget region for two blocks, with the tight conditional point marked. Other points passing the inequalities are not certified attainable.</figcaption>
</figure>

This is an exact conditional private-resource lower bound, not a bound for arbitrarily chosen auxiliary outputs. With zero context-only gates the data budget must be at least $\lceil5q/2\rceil$. The unconditional total lower bound is linear, and here matches the elementary nonlinear-dimension floor. The new achievement is the disjoint acquisition tradeoff, not a superlinear bound.

The [technical proof](https://github.com/grandchallenge/MATHSOLVE/blob/a433dae3f8f32d2eb3dc04d2c71aebcbbff50344/research/SCC-001/NECESSARY_CONTINUATION_COSETS.md) and [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/a433dae3f8f32d2eb3dc04d2c71aebcbbff50344/research/SCC-001/necessary_continuation_replay.py) record 216 actual histories, 687 gates including 49 interleaved context-only gates, 4,704 common-history reconstructions, 755 equal-coset comparisons, 72 saturation cases, 2,897 affine direction spaces and 33,824 witness points. Author-derived only; no independent certification or novelty assertion.

**Next:** develop a hierarchy of constraints on the induced functions of the same quotient signature and same formal computation. Counting the classes alone has an input-length ceiling. Overlapping context partitions must share the actual gate charges; summing overlapping bounds without justification is invalid.


## VII-M. The geometry of a shared factorization

The next step retains actual maps, rather than only dimensions. Grant any function of just one context for free, and charge only products whose output depends on both. An actual history of $s$ mixed gates, after granting its pure outputs, has the form

$$
F(x,y)=A(x)+B(y)+H(L(x)+R(y)).
$$

The signature maps take values in the same Boolean cube of dimension $2s$. The nonlinear kernel $H$ retains the ordered feedback of the mixed gates. This is a necessary representation of every actual history, not a separate fit for each row or column.

Let $S_F$ be the real matrix with entries $(-1)^{F(x,y)}$, and $B_F$ the centered binary matrix with entries $F(x,y)+F(x,y_0)+F(x_0,y)+F(x_0,y_0)$. The first measures real sign relationships; the second removes purely local additions. For the rank $\kappa$ of the actual shared feedback matrix, two simultaneous necessary conditions are

$$
\mathrm{rank}_{\mathbb R}S_F\leq4^s(5/8)^{\kappa/2},
\qquad
\mathrm{rank}_{\mathbb F_2}B_F\leq2\sum_{j=1}^{\lfloor(\kappa+2)/2\rfloor}\binom{2s}{j}.
$$

The same history must satisfy both. Feedback allows higher binary interaction degree but reduces the capacity of its signed spectral lift. The [cross-field theorem](https://github.com/grandchallenge/MATHSOLVE/blob/3bf634e98e65ce2eb2e6fd061641fc3f9f4f5325/research/SCC-001/CROSS_FIELD_FACTORIZATION_CAPACITY.md) uses this tradeoff for a growing linear mixed-gate demand, without restricting depth. Aggregate ranks still cannot distinguish all factorization costs.

### The first exact rigidity sector

Suppose the table has $N=4^s$ rows and columns, distinct even up to a sign change, with real sign rank at least $5N/8$ and centered binary rank greater than $2s$. At budget $s$ the signature maps must be bijective: equal signatures give rows equal up to sign, and similarly for columns. The feedback rank and ordered spectral count force exactly one source gate for all feedback. After an invertible affine change of raw coordinates, with affine terms absorbed locally, the only possible kernel is

$$
K_s=(uv+p)q+\sum_{i=1}^{s-2}z_{2i-1}z_{2i}.
$$

Conversely that kernel has a realization with $s$ gates. This is an exact classification at this budget, not at arbitrary slack. It identifies the permissible indexed maps and shared composition, up to row and column permutations and local sign changes.

Take two explicit sixteen-by-sixteen tables $T_0,T_1$. The first is the translation table of $K_2$. The second is a dot-product table on two prescribed sixteen-point subsets of the six-bit cube; the sets and exact edge-incidence construction are in the [indexed rigidity proof](https://github.com/grandchallenge/MATHSOLVE/blob/bcd5f64c17a62880c1ada1ed1a21a0921c52fcf3/research/SCC-001/INDEXED_FACTORIZATION_RIGIDITY.md). Both tables have real sign rank ten and centered binary rank six. Yet their nonzero row inner products have different patterns. Every row of $T_0$ has six correlated distinct rows; in $T_1$ twelve rows have four and four have three. Independent row and column permutations or local sign changes cannot change those counts.

<figure class="scc-plate">
  <a href="../assets/scc/24-indexed-rigidity.svg" aria-label="Open full-size mathematical plate"><img src="../assets/scc/24-indexed-rigidity.svg" alt="Two literal sixteen by sixteen row correlation matrices. The canonical table has 48 correlated unordered row pairs and exact cost two mixed gates. The obstructed table has 30 such pairs and exact cost three, despite equal real and binary ranks."></a>
  <figcaption><strong>Plate XXIV.</strong> Literal incidence of nonzero absolute inner products between distinct sign rows. Both targets have the same dimensions and both ranks. Only one admits the canonical two-gate factorization. The other needs three mixed gates.</figcaption>
</figure>

Appending identical independent quadratic interaction blocks yields two families on $4s$ total input bits, both with real rank $5\cdot4^s/8$ and binary rank $2s+2$, but exact mixed costs $s$ and $s+1$. The arrangement of relationships, not only their number, can decide acquisition cost. This does not yet amplify the one-unit gap across many independently obstructed components.

The [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/bcd5f64c17a62880c1ada1ed1a21a0921c52fcf3/research/SCC-001/indexed_factorization_replay.py) checks 886 histories, 120 affine normal forms and 130,944 raw factor-map evaluations. These support the exploratory proof, not independent certification.

## VII-N. What composes, and what can be packed?

**Research continuation, 6 December 2026 (Vancouver).** An acquisition law must account for the fact that a mixed multiplication can create two independent cross-context relationships at once. If $a,c$ are local to the first context and $b,d$ to the second, then

$$
ab+cd=(a+d)(c+b)+ac+bd.
$$

Only the first product on the right is mixed. The two local corrections are free in this model. Independence of targets therefore does not imply additivity of their mixed-gate optima.

This failure persists even for targets with a real extra-gate obstruction. Let $x,y$ each have $2k$ bits and set

$$
G_k(x,y)=x\cdot y+(x_1x_2)(y_1y_2).
$$

Its sign matrix has full rank $4^k$: the first two coordinates give a four-by-four Walsh matrix with one sign flipped, which remains invertible, tensor an invertible Walsh matrix for the remaining bits. Its centered binary rank is $2k+1$. At budget $k$ the full sign rank forces zero feedback, which permits only $2k$ binary directions. Hence the exact individual cost is $k+1$, attained by pairing the linear interactions and acquiring the additional product.

For $b$ independent copies, not necessarily the same size, put $T=\sum_i k_i$. Real ranks multiply and binary centered ranks add. The same argument excludes budget $T$, but the extra products may be packed in pairs:

$$
T+1\leq C_{\mathrm{mixed}}\left(\bigoplus_{i=1}^bG_{k_i}\right)\leq T+\left\lceil\frac b2\right\rceil.
$$

The two-component case is exact. In general at least $\lfloor b/2\rfloor$ gates are saved relative to the sum of individual optima. This is a genuine saving on actual gates and refutes universal direct-sum additivity, not merely a loss of resolution in a rank test. It does not determine the joint optimum for every $b$.

<figure class="scc-plate">
  <a href="../assets/scc/25-direct-sum-packing.svg" aria-label="Open full-size mathematical plate"><img src="../assets/scc/25-direct-sum-packing.svg" alt="Two independent targets G one each have exact mixed cost two. Jointly the extra products share one mixed gate with purely local corrections. The joint exact cost is three, not four. A separate rank-tight selector condition forces independent nonlinear features to one block."></a>
  <figcaption><strong>Plate XXV.</strong> Exact nonadditivity for two copies with $k=1$, plus the distinct rank-tight localization principle. The saving concerns mixed gates; local computations are not free in the ordinary circuit model.</figcaption>
</figure>

### A positive direct-sum theorem under a factorization contract

Return to the earlier $T_0,T_1$ examples. For a sum of $b_0$ canonical and $b_1$ obstructed components put $b=b_0+b_1$. At budget $2b$ the signature maps would be bijections and the table a full translation kernel. Such a kernel has the same absolute row inner-product histogram at every row. Tensoring preserves the variation of the obstructed table: the number of nonzero row inner products, including self, is $7^{b_0}5^j4^{b_1-j}$, where $j$ depends on the row's obstructed coordinates. All values $j=0,\ldots,b_1$ occur. Thus if $b_1>0$, unrestricted mixed cost is at least $2b+1$ and at most $2b+b_1$. This does not prove a separate extra gate for each obstructed copy.

A stronger result uses the actual factor functions. Suppose a separated representation has exactly as many independent factor slots as its centered binary rank; call it rank-tight. Each evaluated factor then belongs to the target's row or column feature space. For a direct sum, that space is a direct sum of independent local block banks. If two independent features $u,q$ and their pointwise product $uq$ all lie in that space, their nonconstant parts must lie in one and the same block. Indeed the cross terms between blocks $i,j$ are $u_i\otimes q_j+q_i\otimes u_j$. Vanishing of all of them either makes $u,q$ proportional modulo constants, or localizes them to one block.

A cubic selector kernel contains the five independent centered functions $u,v,q,uq,vq$. They must therefore localize to a single block. An exhaustive 63-selector finite certificate on the six-dimensional $T_1$ row bank proves that no such independent five-function group exists there. The canonical bank admits it. Two such groups cannot occupy one six-dimensional block without losing independence.

More generally, a selector can receive a sum of $r_j$ independent source products. In a kernel built from disjoint groups $(p_j+\sum_i u_{ji}v_{ji})q_j$, with separate quadratic corrections and independent pair products, that selector requires $4r_j+1$ independent localized features when the factorization is rank-tight. Thus $r_j=1$ for these six-dimensional banks, and at most one selector can occupy each canonical block. The formal centered rank is $2s+2\sum_jr_j$. For the rank-tight realization of rank $6b$ this proves the exact minimum

$$
s=2b_0+3b_1
$$

within the specified kernel class, even allowing arbitrary local signature maps. This is an additive law for the retained multiplication relations, not a count of separate response tables. It does not yet cover interacting feedback groups or rank-loss embeddings, where a larger formal factor bank may cancel down to the target rank.

The [direct-sum manuscript](https://github.com/grandchallenge/MATHSOLVE/blob/81914d83ab7bd7a30fbaeac2eedd8d48c6ce81ae/research/SCC-001/DIRECT_SUM_ACQUISITION.md) and [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/81914d83ab7bd7a30fbaeac2eedd8d48c6ce81ae/research/SCC-001/direct_sum_acquisition_replay.py) give the proofs, the finite selector certificate, 75,904 exhaustive product checks, 12,000 actual-bank tests and 2,400 packing evaluations. Author-derived exploratory mathematics, not independent certification. For two obstructed $T_1$ blocks, unrestricted cost remains between five and six. The next question is whether rank loss or interacting feedback actually permits five, or whether a further target-intrinsic defect law forbids it. Universal additivity is already false; the objective is to identify the precise conditions that prevent shared acquisition.

## Projective gate-plane compatibility

[The next necessary-compatibility result](research/three_tests_of_necessity.md#vi-transporting-necessary-compatibility) retains all three nonzero slopes of an actual Boolean product's operand plane. Exact zero-error game depth changes by at most one per acquired gate; a fixed-reference induction gives a robust lower bound under arbitrary reuse. The six-input fixture has exactly two viable query slopes but their sum is obstructed: all 651 planes exclude a three-gate realization, forcing at least four gates, with a uniform error floor of one input in 16 for three gates. A five-gate upper witness exists. The same research derives the exact contraction law for the cubic extension quotient. See [MATHSOLVE #1496](https://github.com/grandchallenge/MATHSOLVE/pull/1496). Scalar game depth still has the input-dimension ceiling; actual descendant gate synchronization is the remaining obligation.

## VII-O. The cost of composing acquired relationships

!!! info "Result status and theorem spine"
    **Support:** author-derived algebraic identities, exact integer combinatorics and bounded finite regression.

    **Boundary:** exact common-bank transport and an actual dependency-graph capacity law with no global depth allowance. The explicit unrestricted gate demand remains linear; no independent certification.

    **Spine:** common derivatives → joint-kernel products → exact merger counterexample → spectral forest recursion → junction charge → missing target-forced dependency obstruction.

### A shared bank, not separate accounts for every use

Write each formal mixed gate as

$$
g=(a+u)(b+v),
$$

where the fresh operand coordinates $a,b$ eventually evaluate as sums of local functions, and $u,v$ are affine combinations of earlier mixed outputs. This is the common lift of the actual history. Let $\Delta_z h(x)=h(x+z)+h(x)$ on the formal raw cube. Include the constant function and all translations of differences of previously acquired gates in one space $U$. Translation here is on the formal cube, not a new operation granted for free to the original decision circuit.

Let $I$ be the augmentation-zero part of the binary translation algebra: its elements are binary combinations of shifts whose coefficients sum to zero. Each $T\in I$ operates linearly on a truth function. The differences $\Delta_z$ for nonzero $z$ form a basis of $I$.

The new bank has an exact dimension increment. Define the joint map and its residual on the kernel by

$$
J(T)=(Tv\bmod 1,Tu\bmod 1),
$$

$$
K(T)=T(uv)+uTv+vTu\bmod U,\qquad T\in\ker J.
$$

Then the increase in dimension is exactly

$$
\dim U'-\dim U=2+\mathrm{rank}\,J+\mathrm{rank}\,K.
$$

The two fresh directions are the derivatives in the two new coordinates, namely $a+u$ and $b+v$. To verify the formula, change the formal truth-space coordinates to $a'=a+u$ and $b'=b+v$. An old difference operator applied to the new gate gives a linear term in each fresh coordinate, with coefficients $Tv,Tu$, and a remaining term $T(uv)+uTv+vTu$. Quotient by the old bank and the two fresh directions. First count the joint coefficient image, then the residual on its kernel. Rank-nullity gives the displayed identity. This change of truth-space coordinates is not an assertion of an independent local change of either signature map.

For a difference in a single direction, the remaining term is the product $(\Delta_z u)(\Delta_z v)$. In a binary relation among paired derivative directions, the sum of these products can remain nonzero even when their linear coefficients cancel. This is the precise new innovation. Its dimension must not be estimated by independently counting every derivative of every operand.

### A single composition can expose a tensor product

Take two independent serial chains of length $p$, using disjoint formal coordinates. In each chain the new gate uses just its preceding output in at least one operand. The last output of either chain has full binary translation rank $R=2^{p+1}$. This follows from the exact transport law: its old derivative directions are nested, so each new serial gate doubles the full translation rank.

The shared bank just before a merger has dimension $2R-3$: each last derivative bank has dimension $R-1$, and their intersection is the constants. Adjoin just one mixed gate with the two last outputs in its separate operands. Its translation bank is a tensor product because the two factors depend on disjoint coordinate groups. The new shared derivative bank has dimension $R^2-1$.

The exact joint-kernel innovation has dimension $(R-2)^2$. Indeed differences taken independently in the two old coordinate groups annihilate the individual operands when composed, while their application to the product gives the product of the separate differences. Modulo the old bank these products span the tensor product of the two old derivative spaces modulo constants. This is one acquired multiplication relation, exposing many independent consequences at once.

Thus even the logarithm of the common bank dimension can jump by an unbounded amount at a single gate. Removing duplicated accounts for shared ancestors was necessary, but not sufficient to obtain a constant per-gate charge.

### Count the actual dependencies, not a depth allowance

The second law concerns the real sign table of the decision function. In the formal lift, each gate has a fresh pair of frequency bits. Reading the gates backwards, an inactive gate permits only the zero pair; an active gate permits all four pairs. Its flag is its output coefficient plus the contributions from later gates that use it. This is an exact count of the nonzero Walsh coefficients, not an assumption that different expansion terms are independent.

First suppose the actual mixed graph is an outward forest: each gate has at most one predecessor, but may have arbitrarily many successors. At a gate with a predecessor, its frequency pair contributes one nonzero linear bit to that predecessor's flag. Let $a_i,b_i$ count the surviving assignments in the descendant subtree with that bit zero and one, respectively.

The children's signals combine by parity. If their even and odd counts are $E_i,O_i$, an output coefficient of one gives the pair $(O_i+2E_i,2E_i)$, while zero gives $(E_i+2O_i,2O_i)$. Each pair has first entry at least its second, so $E_i\geq O_i$. Induction shows that the all-ones output mask maximizes both counts simultaneously. The maximum is therefore obtained from the same actual dependency tree, without separate choices for different outputs.

For this maximizing mask put $T_i=a_i+b_i$, $D_i=a_i-b_i$ and

$$
P_i=\prod_{j\,\text{child of }i}T_j,\qquad Q_i=\prod_{j\,\text{child of }i}D_j.
$$

The exact recursion is

$$
T_i=(5P_i+3Q_i)/2,\qquad D_i=(P_i-Q_i)/2.
$$

At a leaf the pair is $(T_i,D_i)=(4,0)$. Multiply the $T_i$ of the roots to obtain the maximum support of the forest. Every shared predecessor is counted once; arbitrarily deep chains and branching are permitted.

For a general dependency DAG, choose a set $Z$ of junction gates whose removal leaves a forest. Fix their frequency pairs and ignore their own survival constraints. There are at most $4^{|Z|}$ choices. Each retained flag has only a fixed offset from the deleted frequencies, so the exact forest maximum bounds each choice. Consequently the real rank of the actual sign table satisfies

$$
\mathrm{rank}_{\mathbb R}((-1)^F)
\leq 4^{|Z|}\prod_{i\,\text{retained root}}T_i.
$$

This holds for every valid deletion set. It is a bound on an arbitrary actual history, not a restriction requiring that the computation itself be a forest.

### Why wiring matters

<figure class="scc-plate">
  <a href="../assets/scc/26-dependency-forest.svg" aria-label="Open full-size mathematical plate"><img src="../assets/scc/26-dependency-forest.svg" alt="Two seven-gate dependency trees have identical layer sizes one, two, three, one and four internal gates. The deepest gate attaches to different branches. Their exact maximum formal Walsh support is respectively 2560 and 2848."></a>
  <figcaption><strong>Plate XXVI.</strong> Same gate count, depth distribution and feedback rank, different exact spectral capacity. Each arrow denotes use of the predecessor's output; the numbers are maxima over output masks of the formal lift, not actual gate complexity of a prescribed target.</figcaption>
</figure>

At a retained internal vertex, $D_j/T_j\leq1/5$ for each child. Its factor in the telescoping capacity product is at most $14/5$, rather than four. If $s$ is the total mixed gate count and $h$ counts internal vertices of the retained forest, the logarithmic capacity bound becomes

$$
\log_2\mathrm{rank}_{\mathbb R}((-1)^F)
\leq 2s-\bigl(2-\log_2(14/5)\bigr)h.
$$

This is an actual dependency-profile charge, with at most two bits of capacity per gate. The graph's maximum depth is not used. Choosing a different admissible deletion set can strengthen the estimate; the formula is not a claim that the optimized profile is invariant under circuit rewrites.

For inner product on two strings of length $n$, the sign table has orthogonal rows, hence real rank $2^n$. An approximating sign table with uniform error $E<1/4$ has rank at least $(1-4E)2^n$: projection onto the orthogonal complement of its column space cannot have squared norm larger than the squared sign-table error. Thus

$$
2s\geq n+\log_2(1-4E)+\bigl(2-\log_2(14/5)\bigr)h.
$$

The target imposes a robust additional charge on the retained feedback profile, even for deeply reused histories. The unrestricted optimum for even $n$ at zero error is still $n/2$, attained by independent paired products. The profile cannot be assumed to contain many internal gates merely because a target has high rank.

### What is conserved, and what remains open?

The exact joint derivative transport explains what is newly composed at a gate. The spectral profile counts capacity along the common graph without charging a reused ancestor again. The merger example shows why a raw dimension, even after taking its logarithm, cannot become a universal bounded acquisition potential. Nor does a high rank alone force a particular expensive dependency pattern.

The next theorem must connect a target's simultaneous multiplication relations to a necessary dependency or composition cost in every realization, controlling hidden directions and interacting feedback. Counting the consequences of a composition is not that theorem.

The [technical proof](https://github.com/grandchallenge/MATHSOLVE/blob/0be1111bcf584260dec0fa85ea5d1e4328133188/research/SCC-001/TRANSLATION_BANK_TRANSPORT.md) and [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/0be1111bcf584260dec0fa85ea5d1e4328133188/research/SCC-001/translation_bank_replay.py) establish the joint-quotient identities, serial rank law, tensor merger, exact forest maximum and arbitrary-DAG deletion bound. Regression checks 240 arbitrary old-function triples, 720 actual mask transports, 192 bank updates, 78 serial masks, two tensor mergers, 45 forests, 80 arbitrary DAGs, 1,818 output masks and 749 valid deletion sets. These finite checks support but do not replace the symbolic proofs.

**Reader's reconstruction:** calculate the capacity pair for a leaf and then a node with one leaf child. Compute both trees in Plate XXVI from the leaves back to the root. Identify exactly where the two recursions differ, despite matching layer counts. Then explain why one merger of two independently acquired derivative banks does not constitute the acquisition of all the individual tensor directions separately.


## VII-P. When a composition hides its own factors

!!! info "Result status and theorem spine"
    **Support:** exact author-derived linear-algebra arguments, complete finite certificates on the specified base banks, and bounded replay of actual selector kernels.

    **Boundary:** rank-loss acquisition law for independent selector kernels, with an exact lower bound for feedback rank at most one. Interacting higher-rank feedback remains open; no independent certification or unrestricted superlinear lower bound.

    **Spine:** disjoint supports → local split capacity → common quotient loss → shared hidden directions → cross-side rigidity.

### Localization without seeing the selector

In VII-N the rank-tightness hypothesis ensured that every factor in a common selector kernel belonged to the target's feature bank. But a cheap realization may contain hidden factors. We cannot presume that a selector $q$ is itself visible in that bank.

There is a stronger elementary obstruction. Suppose $V$ is a direct sum of local function spaces on independent blocks, each anchored at zero. If nonzero functions $a,b\in V$ have disjoint supports, then both belong to a single common block.

Indeed, restrict to one block at a time. Writing $a=\sum_i a_i$ and $b=\sum_i b_i$ gives $a_i b_i=0$. Restricting to two blocks then gives $a_i b_j+b_i a_j=0$. Choose a point where a nonzero $a_i$ is one. There $b_i$ is zero, forcing all other $b_j$ to vanish. Since $b$ is nonzero, the same argument applied to it forces all other $a_j$ to vanish.

In particular, if both $u$ and $qu$ belong to $V$ and are independent, the two nonzero functions $(1+q)u$ and $qu$ have disjoint support. The selector need not belong to $V$. The localization conclusion still holds.

For a local bank $V_i$, define its split capacity

$$
\beta(V_i)=\max_q\min\left\{
\dim\{v\in V_i:vq=0\},
\dim\{v\in V_i:v(1+q)=0\}
\right\}.
$$

The maximum ranges over all binary masks on that block, not just over available functions. It measures how large two subspaces with disjoint support can be simultaneously. If both halves of such a split are nonzero in the direct sum, the proof above places them in one common block.

### Exact small certificates, with a scalable consequence

Recall the canonical and obstructed tables $T_0,T_1$ from VII-M. Each centered row and column bank has dimension six, represented by 64 truth functions on 16 points. All 32,768 masks vanishing at the reference point can be checked exactly for each bank. The anchor value has no effect on supports.

For both tables the split capacity is two. For the obstructed row bank, the only split profile with both dimensions at least two is $(2,2)$, occurring for eight masks. In its column bank the only such profiles are $(2,2),(2,3),(3,2)$, with respective counts 48, 2, 2. More generally, whenever both column halves are nonzero their total dimension is at most five.

This is a complete finite certificate on the specified local functions. The consequences for arbitrarily many independent copies follow by the localization proof, not by extrapolating a finite experiment.

### The accounting law for hidden factors

Use the independent selector kernels of VII-N. There are $h$ selectors, $r_j$ source pairs feeding selector $j$, and $r=\sum_j r_j$. With $s$ mixed gates, the formal centered expansion has $R=2s+2r$ factor slots. Actual local maps may collapse any of these slots.

Let $C$ be the span of the column coefficient vectors in the formal coefficient space $\mathbb F_2^R$, and let $M$ evaluate a coefficient vector as a row function. The actual target row bank is precisely $M(C)$, of dimension $v$. Define $e=\mathrm{codim}\,C$ and $\delta=R-v$. Rank-nullity gives

$$
\delta=e+\dim(\ker M\cap C).
$$

For each selector group change the source-product slots to the two branches $(1+q_j)u$ and $q_j u$. Each branch has a formal coefficient subspace of dimension $2r_j$. The branch's visible part is its intersection with $C$, evaluated by $M$. Its lost dimension is exactly the sum of its projection into the hidden quotient and its evaluation kernel.

Choose the branch $S_j$ with smaller visible dimension. Since the two evaluated branches are disjoint in support, that dimension is at most two. Put $\pi:\mathbb F_2^R\to\mathbb F_2^R/C$ and define the overlap

$$
\Omega=\sum_j\dim\pi(S_j)-\dim\pi\left(\sum_jS_j\right).
$$

The source coefficient spaces are independent before evaluation, so their evaluation kernels can be charged without duplication. Their quotient projections need not be independent. The overlap measures exactly this reuse of hidden directions.

<figure class="scc-plate">
  <a href="../assets/scc/27-hidden-selector.svg" aria-label="Open full-size mathematical plate"><img src="../assets/scc/27-hidden-selector.svg" alt="Three formally independent branch directions project onto the same one-dimensional hidden quotient. Their separate ranks sum to three, their joint rank is one, and the overlap is two. A separate exact profile table gives obstructed row split dimensions two and two, and column dimensions two and two, two and three, three and two."></a>
  <figcaption><strong>Plate XXVII.</strong> A schematic of the exact quotient accounting identity, together with literal split profiles of the obstructed base. The repeated hidden direction cannot be charged as three independent acquisitions.</figcaption>
</figure>

Counting the losses of the selected branches gives

$$
2r-2h\leq\delta+\Omega,
\qquad v\leq2s+2h+\Omega.
$$

For a sum of $b$ independent base tables, $v=6b$, so

$$
s\geq3b-h-\Omega/2.
$$

This holds under arbitrary rank loss within the specified selector-kernel contract. The overlap is a property of the actual factorization, not an independently established target demand. It cannot be set to zero without proof.

### Cross-side rigidity at feedback rank one

A minimal history with just one independent feedback direction reduces to a single selector kernel. Its unique feedback vector is a sum of source products; chronology makes each of those products feedback-free. The remaining products use only that common sum. Expanding them and choosing a symplectic pair for their nonzero linear multiplier gives the single-selector form of VII-N, up to local output corrections.

With one selector, the hidden overlap is necessarily zero, so every realization of a sum of $b$ base tables in this sector needs at least $3b-1$ mixed gates. This is attained if at least one component is canonical: compute that component with two gates and every other component using three depth-one gates.

For obstructed components alone, even that saving is impossible. Suppose a realization used $3b-1$ gates. Then the total rank loss would be $\delta=2r-2$. If $r=1$, there is no rank loss and the five-feature certificate of VII-N excludes the kernel.

If $r\geq2$, each visible row branch has dimension at least two, since a branch cannot lose more than the total deficit. The obstructed row split certificate forces both dimensions to be exactly two. Each branch therefore exhausts the whole rank deficit, including the evaluation kernel inside $C$. The two formal branch spaces are disjoint, so this kernel must be zero.

It follows that the entire evaluated column-slot bank has the actual target rank. Every column feature is now visible, even though the original row-side factors could be hidden. The two full column branch spaces together retain at least $4r-\delta=2r+2$ dimensions, each having dimension at least two. They must localize to one common column block. But its disjoint-support dimension sum is at most five, whereas $2r+2\geq6$. This is a contradiction.

Thus for any number of obstructed components,

$$
C_{\mathrm{mixed},\,\mathrm{feedback\ rank}\leq1}
\left(\bigoplus_{i=1}^{b}T_1\right)=3b.
$$

The upper bound uses independent depth-one rank pairings; the lower bound permits arbitrary local maps and rank loss. The result is not an unrestricted direct-sum theorem. For two obstructed blocks the unrestricted optimum remains between five and six gates. A five-gate history, if it exists, necessarily has at least two independent feedback directions.

### What remains to be acquired?

The split profiles give an independently checkable target obstruction. The quotient law identifies a precise way in which several selectors could share hidden directions. The next task is to determine whether interacting feedback can use that overlap to bypass the cross-side obstruction, or whether its own acquisition requires additional gates.

The [technical manuscript](https://github.com/grandchallenge/MATHSOLVE/blob/2852bdff244468c00fd5dc29dee9e4c0780d2b78/research/SCC-001/HIDDEN_SELECTOR_ACQUISITION.md) and [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/2852bdff244468c00fd5dc29dee9e4c0780d2b78/research/SCC-001/hidden_selector_replay.py) establish the theorem and its scope. Checks include 131,072 selector masks, 12,132 localization pairs, 1,200 abstract factorizations and 320 actual selector kernels with rank loss. The 22,639 point identities are exact. The proof for arbitrary numbers of blocks is algebraic, not an extrapolation from those fixtures.

**Reader's reconstruction:** take the two branch subspaces of one selector and suppose each loses the entire deficit. Show that their evaluation kernels must coincide with the global evaluation kernel inside $C$. Use disjointness of the formal slots to force that kernel to vanish. Explain why this forces visibility on the opposite side rather than visibility of every row-side feature.


## VII-Q. The five-gate obstruction: corrections and common spectra

!!! info "Result status and theorem spine"
    **Support:** author-derived propositions, complete finite certificates on the specified base and five-gate formal histories, and exact regression.

    **Boundary:** the separate-block two-gate-plus-correction strategy is excluded. All four rank-two interaction sectors retain candidates after spectral screening; the unrestricted five-versus-six question remains open.

    **Spine:** residual correction rank → visible-side certificate → rank-two common kernel → indexed singular spectrum → exact candidate census.

### Two gates cannot leave just one separable correction

For the obstructed base table $T_1$, define the least remaining centered binary rank after a two-mixed-gate computation:

$$
\rho_2(T_1)=\min_{C_{\mathrm{mixed}}(G)\leq2}
\mathrm{rank}_{\mathbb F_2} C_{T_1+G}.
$$

This definition allows arbitrary local functions and any two-gate feedback. Pairing four of the six separated directions of $T_1$ gives a two-gate computation with residual rank two. The question is whether a more ingenious kernel can leave a residual of rank one.

With no feedback the two-gate centered rank is at most four, so adding one separated product cannot reach the required rank six. With feedback, the canonical two-gate kernel is, up to free affine terms,

$$
H=(p+uv)q+cuv,\qquad c\in\mathbb F_2.
$$

The offset includes the choice of output mask and the translation needed to center the raw maps. Adding one rank-one correction gives seven formal factor slots. If their two evaluated banks have dimensions $d_x,d_y$, the centered rank is at least $d_x+d_y-7$. Both dimensions must be at least six because the target has rank six. Consequently at least one bank has dimension exactly six. All its factors belong to the target bank. The opposite bank need not be fully visible.

This is the central reduction. On the visible side the features are

$$
u,v,q,t,uq,vq,a,\qquad t=p+uv,
$$

where $a$ supplies the correction. Each belongs to a specified six-dimensional bank on 16 points. The first five features must have rank at least four because the remaining two add at most two dimensions. Enumerate those five features by choosing $q,u,v$ and testing their products in the bank. Then enumerate $t,a$ subject to total rank six, and both offsets.

The opposite local map is allowed to choose any raw signature $(U,V,Q,T)$ with $T=P+UV$, and any correction bit $d$, independently at every point. Its possible coefficient vectors are

$$
uV(Q+c)+vU(Q+c)+qT+tQ+(uq)V+(vq)U+ad.
$$

The opposite target coefficient set must be contained in this set. This is an exact finite membership test, not a fit of separate factors to separate observations. Both choices of visible bank must be checked. The complete counts are 110,592 row-visible configurations and 1,105,920 column-visible configurations; none fits. The canonical base passes the same test as a positive control.

Hence

$$
\rho_2(T_1)=2.
$$

For a sum of $b$ independent blocks, compute any two-gate kernel separately on each block. The remaining centered rank is the sum of the component ranks, at least $2b$. Even if the final depth-one correction uses arbitrary local functions across all blocks, it needs at least $b$ mixed products. This strategy cannot save a gate. In particular, two obstructed blocks cannot be computed by two separate two-gate kernels followed by one shared depth-one correction. The conclusion does not cover a correction that consumes previous mixed outputs, or initial kernels whose signatures already mix the blocks.

### Exact common form at feedback rank two

Choose the largest-pivot echelon basis of the two-dimensional feedback space, and write its acquired combinations as $h_1,h_2$. Formal expansion and Boolean idempotence give

$$
h_1=Q_1,\qquad h_2=Q_2+Lh_1,
$$

$$
H=Q_0+Ah_1+Bh_2+\epsilon h_1h_2.
$$

The quadratics $Q_i$, affine functions $A,B,L$, and bit $\epsilon$ come from the same actual triangular feedback matrix and output mask. They are not free parameters for independent fits. Eliminating the two features gives

$$
H=Q_0+Q_2B+Q_1(A+LB+\epsilon Q_2+\epsilon L).
$$

This exact identity retains lower-degree contributions from repeated variables. It separates two kinds of interaction: a nonconstant $L$, which carries an earlier feedback direction into a later one, and a nonzero $\epsilon$, which retains the product of the two directions in the output. The four combinations exhaust the rank-two histories in the specified echelon convention; they are not asserted to classify all affine-equivalence orbits.

### The spectrum must fit the same indexed embedding

The target $F=T_1\oplus T_1$ has 256 distinct sign rows and columns modulo sign. A five-gate common lift has 1,024 raw signatures on each side. Distinctness forces the actual local maps to be injective, though not surjective. Thus the target sign matrix is a signed submatrix of a single translation kernel.

Write $\lambda_i$ for the decreasing singular values of the target sign matrix divided by the square root of its number of entries, and $w_i$ for the decreasing absolute normalized Walsh coefficients of the formal kernel. Selection of rows and columns is a contraction before normalization, so

$$
\lambda_i\leq4w_i.
$$

A second necessary law does not need injectivity. Each formal frequency gives one separated sign outer product with normalized nuclear norm $w_i$. Remove the first $k$ terms. The remaining matrix has nuclear norm at most their remaining weight. The optimal nuclear-norm approximation error of the target at rank $k$ is its singular-value tail. Therefore

$$
\sum_{i>k}\lambda_i\leq\sum_{i>k}w_i.
$$

The nuclear norm is the sum of singular values. The first inequality tests their individual sizes; the second tests all remaining weight after a shared rank budget is used. Neither is a sufficient condition for an indexed embedding.

The exact base sign Gram characteristic polynomial is

$$
z^6(z-48)(z-32)(z-24)^4(z-16)
(z^3-64z^2+1024z-3072).
$$

This gives rational lower bounds for the ten nonzero base singular values. Taking their pair products gives 100 lower bounds for the two-block target, without a floating eigensolver. In particular its normalized nuclear norm exceeds $299/32$.

### The complete five-gate spectral census

The common Walsh magnitude histogram can be updated without expanding all truth tables. Each last-gate output has four disjoint frequency fibres, with the corresponding preceding masks and magnitudes halved. A mask not using the last gate keeps its preceding histogram. This is the exact transport of VII-O, now retaining magnitudes as well as support.

There are 1,048,576 strictly triangular feedback matrices on five gates. Across their output masks, 14,082,649 descriptions have no syntactically dead gate. These are descriptions, not inequivalent kernels or actual target realizations. Apply the real-rank threshold 100, the integer nuclear threshold 300 after multiplication by 32, the individual singular-value inequalities and the tail inequalities, using rational lower bounds for the target.

| Feedback rank | Live descriptions | Support at least 100 | All spectral tests |
| ---: | ---: | ---: | ---: |
| 0 | 1 | 1 | 0 |
| 1 | 1,320 | 1,302 | 1,224 |
| 2 | 187,056 | 184,176 | 169,164 |
| 3 | 3,894,912 | 3,711,744 | 3,215,376 |
| 4 | 9,999,360 | 9,998,064 | 6,038,208 |

The earlier algebraic results exclude ranks zero and one even though the spectral tests alone leave some rank-one descriptions. The new rank-two reduction splits the remaining candidates into four sectors.

<figure class="scc-plate">
  <a href="../assets/scc/28-five-gate-sectors.svg" aria-label="Open full-size mathematical plate"><img src="../assets/scc/28-five-gate-sectors.svg" alt="Exact rank-two census in four interaction sectors: neither interaction, 13752 of 13752; output interaction only, 16560 of 17352; earlier-to-later feedback only, 69876 of 77976; both interactions, 68976 of 77976. All four retain descriptions after spectral tests."></a>
  <figcaption><strong>Plate XXVIII.</strong> Literal counts of five-gate rank-two descriptions in the chosen echelon convention. The surviving counts pass necessary spectral conditions only; they do not establish any actual indexed realization.</figcaption>
</figure>

The two-gate correction certificate eliminates an entire packing strategy, while the spectral census narrows the remaining common histories. Every rank-two interaction sector retains candidates. Ranks three and four also remain possible on present evidence. The unrestricted optimum is still five or six.

The [technical manuscript](https://github.com/grandchallenge/MATHSOLVE/blob/84063108edca299c5010c83cc3efa02e1f9c09da/research/SCC-001/FIVE_GATE_INDEXED_RIGIDITY.md), [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/84063108edca299c5010c83cc3efa02e1f9c09da/research/SCC-001/five_gate_rigidity_replay.py) and [integer census](https://github.com/grandchallenge/MATHSOLVE/blob/84063108edca299c5010c83cc3efa02e1f9c09da/research/SCC-001/five_gate_spectral_census.cpp) record the complete certificate and its limits. The replay verifies 1,216,512 correction configurations, 136,448 rank-two point identities and 1,490 independent Walsh magnitude histograms. The census compiles with a standard C++17 compiler.

**Reader's reconstruction:** prove that seven formal slots realizing a centered rank-six table force visibility on at least one side. Then derive the nuclear-tail inequality by deleting the first $k$ separated frequency terms. Explain why the surviving counts in Plate XXVIII are not a count of realizations.


## VII-R. When the opposite fibre must agree

A rank-tight factorization makes every evaluated factor visible in the intrinsic target bank. The weaker condition of **row visibility** requires only that every evaluated row factor belong to that bank; formal slots may be redundant and the column factors may contain hidden directions. This is not a restriction on the local signature maps themselves.

For a sum of $b$ copies of the obstructed table, the target row bank has dimension $6b$. In an independent-selector kernel of the type in VII-P, let $s$ be the mixed gate count and $k$ the number of selectors receiving just one source product. A selector receiving $m$ source pairs has row core spanned by $q,u_i,v_i,u_iq,v_iq$. Split it into the two disjoint-support branches. If both branches are nonzero, the support localization theorem forces them into one original block. The exact base selector profiles give core dimension at most $\max(4,2m+1)$; if a branch vanishes the bound also holds. Including the remaining slots yields

$$
6b\leq 2s+k.
$$

At equality, the core spaces form a direct sum and the remaining slots form a quotient basis. A singleton core has dimension four. Fixing an opposite coefficient vector modulo the sum of the cores fixes the opposite selector value. If two opposite coefficient vectors differ only within that singleton core $W$, their difference must lie in one of two subspaces,

$$
D_z=\mathrm{span}(q,uq+zu,vq+zv),\qquad z\in\mathbb F_2.
$$

The **same** choice of $z$ must accommodate every pair of vectors in an opposite fibre $C$ modulo $W$: $C+C\subseteq D_z$. Testing individual pairs with separate choices would discard the shared computational relationship.

The complete fixed-base certificate checks the 36 rank-four selector triples on the obstructed row bank. Each gives four opposite fibres, and every one of those 144 fibres fails both choices. The reverse-side test finds a bad fibre for each of its 216 rank-four triples. The canonical positive control has 216 triples, all passing every fibre. Thus, in the row-visible independent-selector class,

$$
6b<2s+k\qquad(k>0).
$$

For two independent selectors this requires $s\geq3b$, even if the formal rank exceeds the target rank. In particular two singleton groups and an extra pair cannot realize the two-block target with five mixed gates unless some row factor is hidden. Their formal rank is fourteen; the target rank is twelve. The possible evaluated row/column ranks remaining are $(13,12),(13,13),(14,12)$. These are necessary possibilities, not constructions.

### A common-period obstruction without a kernel restriction

The row sign Gram graph connects two rows when their inner product is nonzero. The obstructed base has connected components of sizes nine and seven. Tensoring two copies gives four components of sizes 81, 63, 63 and 49. More generally the unique largest component has size $9^b$, always odd. In the common translation representation, a nonzero period shared by both signature images would permute rows and columns by simultaneous translation. It preserves absolute Gram entries even with local sign corrections and acts without fixed points. The unique odd component forbids such an involution. Hence the two signature period spaces intersect trivially.

<figure class="scc-plate">
  <a href="../assets/scc/29-indexed-fibres.svg" aria-label="Open full-size mathematical plate"><img src="../assets/scc/29-indexed-fibres.svg" alt="Exact base fibre tests: all 36 obstructed row triples fail, all 216 reverse triples fail, and all 216 canonical control triples pass. The two-block Gram graph has components 81,63,63,49; a shared translation cannot act freely on its unique odd largest component."></a>
  <figcaption><strong>Plate XXIX.</strong> Complete finite fibre counts and the odd-component obstruction. The latter applies to arbitrary common kernels, not just independent selectors.</figcaption>
</figure>

If the images have period dimensions $p_X,p_Y$, then $p_X+p_Y\leq2s$. For two blocks and five gates, each image has 256 points, so the combined period deficiency $(8-p_X)+(8-p_Y)$ is at least six. Both images cannot be affine eight-flats. Partial translation matches still impose a rectangle constraint: if a row pair and a column pair have the same raw displacement, their four-corner Boolean difference is zero. The corresponding spans of differences of target coefficients must be orthogonal. This is a necessary indexed constraint even when neither image has a nonzero period.

The [technical proof](https://github.com/grandchallenge/MATHSOLVE/blob/9ec4b5a0b224d9f29d5cee327e546aba1ee392ba/research/SCC-001/INDEXED_FIBRE_OBSTRUCTION.md) and [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/9ec4b5a0b224d9f29d5cee327e546aba1ee392ba/research/SCC-001/indexed_fibre_replay.py) include the complete base certificates, 600 selector expansions, 600 fixed-quotient identities, 180 common-period histories and 6,320 rectangle checks. The unrestricted five-versus-six question remains open. The next task is to handle hidden row directions without treating their quotient projection as a multiplication-preserving map, and to exploit common partial displacements in interacting kernels.

**Reader's reconstruction:** explain why equality in the dimension sum makes all the extra-slot coefficients unique modulo the cores. Then show why a fixed-point-free involution on the 81-vertex component is impossible. Neither argument is merely a scalar rank bound.

## VII-S. Hidden products have a block incidence budget

A hidden quotient is not a function algebra. Multiplying two projected functions need not give the projection of their actual product. Instead, let $V=\bigoplus_i V_i$ be the visible, anchored target feature bank on independent blocks, and let $W$ be its actual evaluated extension. Put $H=W/V$ and $d=\dim H$. The anchored truth-function space splits into tensor components indexed by subsets of blocks. For visible $q,u\in V$ the pair component of their actual product on distinct blocks $i,j$ is

$$
\mathcal C_q(u)_{ij}=q_i\otimes u_j+u_i\otimes q_j.
$$

If $q$ occupies multiple blocks, the kernel of this cross-component map is just $\mathrm{span}(q)$: the vanishing rank-one tensor identities force the same proportionality on every occupied block and zero elsewhere. Thus for a visible source subspace $U$ with $qU\subseteq W$,

$$
\dim(U+\mathrm{span}(q))-1\leq d
$$

when $q$ is nonlocal. In particular one hidden direction cannot accommodate the two products of a visible independent triple $q,u,v$ with a nonlocal selector.

For each block $i$, collect the hidden product classes $qu+V$ for visible sources $u$ and visible selectors $q$ supported on that block. Denote their joint span by $H_i$. The quotient components they occupy are only the singleton block $i$ and the pairs incident to $i$. Choose $d$ coordinate entries whose restrictions give an isomorphism on the hidden space $H$. Each coordinate can support at most two of the subspaces $H_i$, giving the sharp bound

$$
\sum_i\dim H_i\leq 2d.
$$

This is a joint charge rather than a separate charge for every use. A product $q_iq_j$ can be used at both endpoints, and independent products on distinct edges attain equality. If the hidden quotient is one-dimensional and is shared between selectors in distinct blocks, the shared class is forced to be that very selector product: its quotient support is only the pair, and equality of the rank-one tensors identifies each outside factor with the other selector.

<figure class="scc-plate">
  <a href="../assets/scc/30-hidden-incidence.svg" aria-label="Open full-size mathematical plate"><img src="../assets/scc/30-hidden-incidence.svg" alt="Two independent hidden products q1 q2 and q1 q3 are incident to four block demands in total. Each quotient direction can serve both endpoints. The rank-13 two-selector kernel is excluded if its raw source and selector functions are visible."></a>
  <figcaption><strong>Plate XXX.</strong> Sharp schematic hidden incidence charge: two independent edge products, four block incidences. This counts dimensions of actual product classes, not original gates or individual uses.</figcaption>
</figure>

### One hidden direction is not enough if the raw operands remain visible

For the two-singleton-plus-pair five-gate kernel, the target bank has rank twelve and there are fourteen formal row slots: two five-slot cores and four extra slots. Suppose the actual row bank has rank thirteen, and all six raw source and selector functions are visible. The two cores together must span at least nine dimensions. The three raw functions in each core must be independent, so each selector is local by the preceding bound.

If neither core hides a product, both have dimension at most four. If only one hides a product, the other has dimension four and its opposite-fibre obstruction survives: the cores are independent and the four extra slots form a quotient basis. If both hide products on the same block, their combined span has dimension at most eight. If both hide products on distinct blocks, the common direction is $q_1q_2$. Removing the external selector terms leaves two local four-dimensional cores. The remaining extra slots again fix the opposite selector values on each fibre; the other core contributes only a multiple of the local selector. This is already in the permitted fibre subspace $D_z$. The complete base certificate in VII-R excludes the fibre again.

Thus every realization in this rank-thirteen independent-selector class must hide a raw source or selector itself. The unrestricted five-versus-six question remains open: hidden raw operands, rank fourteen and general interacting feedback are not excluded. In particular this terminal incidence budget does not by itself prove an amortized charge on original mixed gates.

The [technical proof](https://github.com/grandchallenge/MATHSOLVE/blob/021e606708b2978aa4f04fb6d7e898de4c0093de/research/SCC-001/HIDDEN_PRODUCT_INCIDENCE.md) and [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/021e606708b2978aa4f04fb6d7e898de4c0093de/research/SCC-001/hidden_product_incidence_replay.py) verify 176 cross-product kernels, 800 seeded incidence spaces, the 36 base cores and 144 incompatible fibres, and 46,656 shared-coefficient variations.

**Reader's reconstruction:** use an information set for $H$ to prove the incidence bound, and construct the equality case using independent edge products. Then expand $(q_0+\epsilon h)(u_0+\eta h)$ using $h^2=h$. Which terms prevent applying the visible-source theorem once a raw operand is hidden?

## VII-T. One displacement, one globally consistent assignment

!!! info "Result status and theorem spine"
    **Support:** author-derived exact compatibility theorem and complete finite certificates for the specified restrictions and near-full matching sets.

    **Boundary:** fixed injective maps admit an exact common-kernel feasibility test; high-overlap matches are excluded independently of feedback. The unrestricted five-versus-six interval remains open.

    **Spine:** equal-sum collisions → diagonal separability → common cycle equations → paired affine rigidity → partial-matching exclusion.

### Local agreement is not global agreement

Write the indexed table as

$$
F_{ij}=P_i+Q_j+H(x_i+y_j),
$$

where the two signature maps are injective, local additions are free, and the common kernel is temporarily allowed to be arbitrary. Arithmetic is binary. Failure in this relaxed model excludes the proposed embedding regardless of the kernel's gate cost.

For each nonzero displacement $h$ shared by both signature sets, collect the row and column pairs having that displacement. Each collection is a matching. Orient the pairs as $e=(i,i')$ and $f=(j,j')$. Their four-corner sum must vanish because each kernel argument occurs twice. Once this holds, the diagonal value

$$
D_h(e,f)=F_{ij}+F_{i'j'}
$$

does not depend on either orientation. Equal signature sums force

$$
P_i+P_{i'}+Q_j+Q_{j'}=D_h(e,f).
$$

Consequently the entire diagonal matrix must be additive across its pair indices: there must be functions $u_h,v_h$ with $D_h(e,f)=u_h(e)+v_h(f)$. This requires the same local correction difference for every occurrence of a matched pair.

Fix one such decomposition per displacement. All compatible local differences have the form

$$
P_i+P_{i'}=u_h(e)+t_h,\qquad
Q_j+Q_{j'}=v_h(f)+t_h.
$$

The same bit $t_h$ is used across both sides. Draw the graph of matched pairs on each index set, retaining the displacement as its edge label. An edge assignment comes from vertex values precisely when every cycle has zero sum. If $\ell(c)$ records the parity of the displacement labels around a cycle and $w(c)$ is the sum of its local offsets, the global system is

$$
\ell(c)\cdot t=w(c).
$$

A spanning forest on each side supplies a complete fundamental cycle basis. If this one joint binary linear system is consistent, integrate the vertex corrections along the forest paths. The corrected table is constant on every occupied signature sum, defining a common kernel. Conversely any common kernel requires every equation. The three levels together are necessary and sufficient for fixed maps and an arbitrary kernel. For a particular gate kernel its values on occupied sums must additionally agree with the corrected table, using the same corrections.

### Two strict obstructions inside the existing target

The first five-row/five-column restriction of the obstructed base passes all ordinary common-displacement rectangles. Yet its diagonal matrix at displacement 13 is

$$
\begin{pmatrix}0&1\\0&0\end{pmatrix}.
$$

Its four entries have odd sum, so no local correction differences can fit it.

The second restriction passes every rectangle and every diagonal test. Its row and column cycles demand different values of the same three hidden bits.

<figure class="scc-plate">
  <a href="../assets/scc/31-common-cycles.svg" aria-label="Open full-size mathematical plate"><img src="../assets/scc/31-common-cycles.svg" alt="Literal row cycle 0,3,1,2,4,0 labelled 3,6,10,6,9 and column cycle 0,2,3,0 labelled 3,10,9. The first requires t3 plus t9 plus t10 equal one; the second requires zero."></a>
  <figcaption><strong>Plate XXXI.</strong> Exact incompatible cycles in a restriction of the obstructed table. Label 6 occurs twice and cancels. All individual displacement tests pass, yet a common assignment is impossible.</figcaption>
</figure>

There is also a linear obstruction space. Let $D$ span differences of cell coordinate vectors with equal signature sums. Send each cell vector to its row and column coordinate vectors by a boundary map $\partial$. A corrected table is constant on every sum fibre precisely when the original table annihilates $D\cap\ker\partial$. Its dimension is

$$
|I||J|-|x(I)+y(J)|-\dim\partial(D).
$$

The boundary image has even coordinate sum on each side, so in a five-gate lift with 256 rows and 256 columns there are at least 64,002 independent linear conditions on tables for fixed signature maps. This is a constraint count, not a lower bound on acquisition expenditure: the unknown maps may vary.

### Paired affine geometry of partial matches

Use the exact centered feature presentation of the target, with feature vectors $a_i,b_j$ paired in a binary space of dimension $r$. For a shared displacement, let $\tau,\sigma$ exchange partners on matched row and column endpoints. The additive diagonal condition says that the affine direction spaces generated by

$$
(a_i,a_{\tau(i)}),\qquad(b_j,b_{\sigma(j)})
$$

are orthogonal in the direct-sum pairing. Their dimensions sum to at most $2r$.

If both endpoint feature sets affinely span the whole space, each paired direction space projects surjectively onto each coordinate. Both must have dimension exactly $r$; hence the matched permutations extend to affine maps with invertible linear parts $M,N$ satisfying

$$
M^TN=I.
$$

Both maps are involutions and have no fixed points on their respective matched sets. This constraint holds even when the actual signature maps are highly nonlinear. We have transferred the unknown embedding problem to an intrinsic geometry of the target's paired feature sets.

### Exact quantitative restriction on the two-block target

For a finite binary point set $A$, define its additive score at a point as the number of ordered triples in $A$ summing to that point. Every affine automorphism preserves this score. The obstructed row base has twelve points of score 136, three of score 94, and one of score 46. The score multiplies under Cartesian products. Thus the full row feature set of any number of blocks has a unique minimum and cannot admit a fixed-point-free affine involution.

The column base has maximum absolute nontrivial character sum eight out of sixteen. Its product sets have at most three quarters of their points on any proper affine hyperplane. If a displacement matches all rows, affine rigidity therefore limits the matched column endpoints to three quarters of the total.

For two blocks, every 254-point row subset still affinely spans the twelve-dimensional feature space. An exhaustive score census over all 32,640 omitted pairs excludes 32,631 by an odd invariant score class. The remaining nine require a separate finite search of affine involutions: choose images of independent augmented points, extending linearly while preserving membership, difference profiles and the involution identity. Every compatible image is tried. None survives. Hence, for any injective common-kernel embedding of the two-block target,

$$
\boxed{|I_h|\geq254\quad\Longrightarrow\quad |J_h|\leq192.}
$$

These are numbers of matched vertices, not pairs. This exclusion requires neither a depth allowance nor a feedback-rank restriction. It does not imply that a five-gate embedding must have such a large overlap. The remaining obligation is to constrain all smaller partial matchings simultaneously, not to infer an unrestricted six-gate bound.

The [technical manuscript](https://github.com/grandchallenge/MATHSOLVE/blob/de8ab70622cc018b0a4dd6f3ba757d5acde7565d/research/SCC-001/COMMON_DISPLACEMENT_COMPATIBILITY.md) gives the complete arguments and explicit coefficient lists of both witnesses. The [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/de8ab70622cc018b0a4dd6f3ba757d5acde7565d/research/SCC-001/common_displacement_replay.py) checks 8,192 exhaustive tables, 1,200 seeded comparisons, the two strict witnesses, all omitted pairs and all nine residual affine searches.

**Reader's reconstruction:** derive the cycle condition by adding local vertex differences along a closed path. Then explain why matching every row and more than three quarters of the columns forces an affine automorphism of the full row feature set, even when the signature maps are not affine.


## VII-U. Determinant: distinctions are not yet computation

**Research continuation, 8 December 2026 (Vancouver).** The [canonical proof spine](https://github.com/grandchallenge/MATHSOLVE/blob/main/research/SCC-001/CANONICAL_PROOF_SPINE.md) fixes binary determinant as the benchmark. The new result tests simultaneous necessary continuation certificates on this target, rather than assuming that many exposed minors entail many acquisitions.

### The target's continuation classes

Split the matrix into $k$ data rows $X$ and $r$ context rows $Y$, where $m=k+r$ and $k,r\geq2$. The restriction $f_Y(X)=\det([X;Y])$ vanishes for rank-deficient $Y$. Otherwise it is a homogeneous polynomial of degree $k$, determined exactly by the row space $U$ of $Y$. Two distinct row spaces give different leading coefficients: the set of vectors that make the continuation identically zero when inserted as the first data row is precisely $U$. Translation and affine correction cannot change those leading coefficients.

Thus there are $M=G+1$ continuation classes, where $G={m\brack r}_2$ counts the row spaces. The common data-direction demand is $d=km$: for any nonzero data shift choose a context row space avoiding one of its nonzero rows. The resulting quotient determinant has a nonconstant derivative along that shift.

Count actual data-bearing gates by $s$, actual context-only gates by $j$, including interleaving. The common quotient signature of VII-L has dimension $l$ modulo constants and affine part of dimension $a$. Therefore

$$
\lceil\log_2 M\rceil\leq l\leq2s-km,\quad
j\geq l-a,\quad \rho_a(P)\leq2^{l-a}.
$$

### Joint incidence and private acquisition

A context class $U$ occupies the invertible-frame fraction

$$
p_r=\prod_{i=1}^r(1-2^{-i})>1/4
$$

of the space $U^r$. For any linear context map of rank $a$, let $d_U$ be its restricted rank on that space. Each image point has at most $2^{r^2-d_U}$ preimages, so the class meets at least $p_r2^{d_U}$ cells.

The average of $d_U$ is at least $ra/m$. To see this, choose a random basis of the ambient row space and select $r$ basis directions. Each selected image subspace contributes at least its incremental rank in the full ordered basis. Averaging the selected increments proves the inequality. Convexity of the exponential then gives

$$
\rho_a(P)\geq p_r G\,2^{-ka/m}.
$$

Writing $b=\log_2(p_r G)$ and using the same signature parameters yields

$$
2s\geq km+\lceil\log_2 M\rceil,\qquad
k(2s-km)+rj\geq mb.
$$

For balanced even order and $N=m^2$, histories near the minimum permitted data-bearing budget $3N/8+O(1)$ require at least $N/4-O(1)$ context-only gates. This is conditional, not an assumption about an optimal determinant circuit.

### Why imposing every cut does not solve the problem

For even $m\geq4$, a single actual bank of $N/2$ quadratic products can preserve every continuation distinction across every nontrivial row cut. Choose a basis of the input dual and pair its forms. A random ordered basis has probability less than $2^{-2m}$ of a fixed pair vanishing on a fixed row. The union bound over all pairs and rows is less than one. Thus some basis has every product depending on every row.

The common raw operand map is invertible. For every row cut, the data and context images are complementary; the quotient signature retains all context inputs as affine functions. In every cut $s=N/2$, $j=0$, and the target classes factor through the injective signature. All class and affine-refinement tests pass, in one real gate bank.

<figure class="scc-plate">
  <a href="../assets/scc/32-determinant-continuation.svg" aria-label="Open full-size mathematical plate"><img src="../assets/scc/32-determinant-continuation.svg" alt="Order four: 256 context matrices divide into 35 row-space classes of six full-rank frames each and one deficient class of 46 matrices. Eight quadratic gates can have an invertible common raw map retaining all data and context coordinates, yet do not compute the quartic determinant."></a>
  <figcaption><strong>Plate XXXII.</strong> Exact order-four counts and schematic signature factorization. The bank satisfies the necessary signature constraints, not the determinant's Boolean output contract.</figcaption>
</figure>

The bank cannot compute determinant by affine readout: its outputs have degree at most two. Allowing an arbitrary common kernel would let it represent determinant, but would erase the cost of realizing that kernel. This is a precise falsifier of the all-cut signature-only relaxation, even when the cuts share actual operand maps and gate classifications.

The [proof](https://github.com/grandchallenge/MATHSOLVE/blob/06f4358d95d216de56d14668964c7dd7cf3df5cf/research/SCC-001/DETERMINANT_CONTINUATION_INCIDENCE.md) and [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/06f4358d95d216de56d14668964c7dd7cf3df5cf/research/SCC-001/determinant_continuation_incidence_replay.py) record 65,536 complete continuation evaluations, 255 data directions, 36,000 full-rank class-image checks, 288 affine maps and 330 simultaneous row cuts. The uniform theorems follow from the symbolic proofs, not sampled evidence. No improvement to the unrestricted determinant lower bound, novelty or independent certification is claimed.

**Next acceptance test:** the same actual nonlinear kernel must realize the target's matching coefficients of degree $m$ and rank-one affinity together. Count neither all the context labels nor the cost of materializing their minors as independent gate expenditure. The signature-only route is retired as a superlinear mechanism; the kernel realization problem remains open.


## VII-V. A common kernel cannot freely compose its derivatives

!!! info "Result status and theorem spine"
    **Support:** exact operand normalization, a complete finite five-gate certificate, and an elementary degree and minimum-weight argument.

    **Boundary:** every five-gate kernel has second-order derivative-product degree at most six. Affine and specified near-affine row signature images are excluded. Nonaffine embeddings and the unrestricted five-versus-six interval remain open.

    **Spine:** normalize actual feedback → construct one common derivative bank → multiply its basis pairs → isolate a target row → obstruct simultaneous affine displacements.

### The common algebra, rather than separate derivatives

Return to the two independent copies of the obstructed decision table. The previous cycle test was exact for fixed maps but relaxed the common kernel to an arbitrary function. We now use the actual multiplication budget again.

For a formal five-gate history on ten independent raw operand coordinates, let $U$ be the span of the constant one and all translated differences of all five gate outputs. The output mask may be arbitrary. Define the actual product space

$$
U^{(2)}=\mathrm{span}\{uv:u,v\in U\}.
$$

Products are pointwise Boolean products on the same raw cube. In particular we do not fit a separate derivative bank to each target feature. The complete budget-specific result is

$$
\boxed{U^{(2)}\subseteq\mathrm{RM}(6,10).}
$$

Here $\mathrm{RM}(d,n)$ denotes the Boolean polynomial space of degree at most $d$ on $n$ variables. Although individual members of $U$ can have degree five, products of two members have degree at most six. This is sharp: a chain of five products computing a six-variable monomial has two first differences whose product is the original monomial.

### Why the finite certificate covers every history

Write the two operands of one gate as $p,q$. An invertible binary two-by-two change of the operand pair gives

$$
(Ap+Bq)(Cp+Dq)=pq+ACp+BDq.
$$

This uses Boolean idempotence and $AD+BC=1$. The replacement gate differs from the old gate by an affine combination of earlier gates and the current raw coordinates. Substitute this combination in every later operand and in the output. The new raw coordinates arise from invertible changes of each pair and lower triangular shears. The span of all gate outputs modulo affine functions is preserved. Translation differences of affine functions are constants, so the common bank including one is carried to the new bank by an invertible raw-coordinate change. Degree is invariant under such changes.

The two feedback masks at a gate span a zero-, one- or two-dimensional subspace of the preceding gate coefficient space. Choose one ordered pair per such subspace. At the five successive gates there are respectively 1, 2, 5, 15 and 51 choices. This reduces the complete family to 7,650 canonical histories; the choices are representatives, not necessarily distinct affine-equivalence classes.

For each representative compute the five Boolean polynomials exactly. Start with their coordinate differences and one; close their span under all ten coordinate differences. These generate all translation differences, since every shift is a product of one plus the corresponding coordinate-difference operators. A basis then suffices to test the product space by bilinearity. Every pair with degree sum exceeding six is multiplied exactly and its high-degree coefficients checked. All 2,768,950 such tests pass. All remaining pairs are covered by the degree-sum bound. There is no assumption that the same degree law holds at arbitrary budgets.

### Two rare relationships must coexist

In the row feature set of the obstructed base there is a linear bit which is one at just one of its sixteen points. In the two-block target this gives two independently specified linear features, one per block, each supported on sixteen of the 256 row indices. Their product isolates exactly one distinguished row.

These two features must both extend to functions in the same formal bank. Indeed subtract a reference column in the actual common-kernel representation. The row-local addition cancels, leaving a translated kernel difference and a constant. The opposite feature coefficients span the whole target pairing space, so every target linear row feature is a linear combination of these differences and constants. This uses arbitrary actual local signature maps and does not assume rank tightness. The analogous conclusion holds for column features.

Let $X$ be the set of actual row signatures and $x_*$ the distinguished signature. The product $e$ of the two extended rare indicators has degree at most six and restricts on $X$ to the singleton indicator of $x_*$. On any affine flat $L$ of dimension $d$ through this point, the restriction is nonzero. A nonzero degree-at-most-six polynomial on $d\geq7$ bits has weight at least $2^{d-6}$ by the elementary minimum-weight induction. Only one of its support points lies in $X$. Thus

$$
\boxed{|L\setminus X|\geq 2^{d-6}-1.}
$$

<figure class="scc-plate">
  <a href="../assets/scc/33-derivative-products.svg" aria-label="Open full-size mathematical plate"><img src="../assets/scc/33-derivative-products.svg" alt="Two target indicator supports of sixteen points intersect in one distinguished row. Their common degree-six extension requires at least two support points on a seven-flat and four on an eight-flat through that row. The remaining support points must be absent from the actual signature set."></a>
  <figcaption><strong>Plate XXXIII.</strong> Schematic rare-feature supports and exact minimum-weight requirements. One degree-six polynomial cannot isolate a single point on a full affine seven- or eight-dimensional flat.</figcaption>
</figure>

All affine eight-flat row signature images are excluded for every feedback rank. A seven-flat through the distinguished row is excluded as well. Even an eight-flat containing that row and 254 or 255 actual row signatures is impossible: at least three points of the flat must be missing. The seven-flat statement constrains a whole subgroup of 127 nonzero displacements that would simultaneously carry the distinguished signature into the row set. It does not require an individual displacement to match nearly every row.

For any full flat of dimension at least seven contained in either signature set, every pairwise product of actual target features has even parity on the corresponding endpoints. More generally any binary relation annihilating all degree-at-most-six polynomials on the raw cube must annihilate the whole second-order target feature space. This is a joint moment constraint on the actual maps, rather than a constraint on the number of independently revealed features.

The [technical manuscript](https://github.com/grandchallenge/MATHSOLVE/blob/eaf7bf731a92f550a3fcf185f44703453981fd2d/research/SCC-001/DERIVATIVE_PRODUCT_DEGREE.md) and [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/eaf7bf731a92f550a3fcf185f44703453981fd2d/research/SCC-001/derivative_product_degree_replay.py) include the proof of normalization, the complete census, 122,880 point identities and 48 independent common-bank span checks. The symbolic argument transfers the finite certificate to every history in the stated budget.

**Reader's reconstruction:** check the two-by-two operand identity and explain why the raw coordinate change is invertible. Then use the two rare features to derive the missing-point bound. Explain why arbitrary nonaffine row signature sets remain possible on present evidence, and why a finite five-gate theorem is not a universal acquisition law.


## VII-W. One shared gate, one weighted degree increase

!!! info "Result status and theorem spine"
    **Support:** author-derived analytic proof at arbitrary budgets, exact finite regression, and explicit nonaffine calibration.

    **Boundary:** the conjecture of VII-V is proved for every gate budget. The degree-only relaxation remains insufficient for unrestricted indexed embedding exclusion.

    **Spine:** paired elimination → translation rebasing → sharp product degree → exact transcript fibres → nonaffine calibration.

### Eliminate the actual pair, not two independent histories

Consider a triangular Boolean AND history on $n$ inputs, with $t$ charged gates and free affine operations. For a fixed translation $h$ write $d_j=g_j(x+h)+g_j(x)$, and let $A_j,B_j$ be the differences of the operands $p_j,q_j$. These differences are affine functions of earlier difference bits alone: translating an affine input contributes only a constant.

The three Boolean identities are

$$
g_j=p_jq_j,\qquad
d_j=p_jB_j+q_jA_j+A_jB_j,
$$

$$
g_jd_j=p_jq_j(A_j+B_j+A_jB_j).
$$

The last identity uses idempotence. Temporarily treat the original gates and difference bits as independent formal Boolean variables. Give inputs and original gate values weight one, and difference bits weight zero. In a multilinear polynomial, the occurrences of the last gate pair are just $1,g_j,d_j,g_jd_j$. Their weights are $0,1,0,1$; the substitutions have weighted degrees at most $0,2,1,2$ respectively. One paired elimination increases weighted degree by at most one, regardless of reuse or complexity in difference bits.

Repeat backwards. For any product of $k$ affine combinations of original inputs and gate values, multiplied by any Boolean test $\phi$ of the complete difference transcript, the final ordinary degree is at most $t+k$. Every test of the transcript alone has degree at most $t$.

<figure class="scc-plate">
  <a href="../assets/scc/34-paired-elimination.svg" aria-label="Open full-size mathematical plate"><img src="../assets/scc/34-paired-elimination.svg" alt="The original gate and its product with the difference bit have weight one before substitution and at most two afterwards. The difference bit has weight zero before substitution and at most one afterwards."></a>
  <figcaption><strong>Plate XXXIV.</strong> Exact weighted substitution bounds. Shared gate definitions, rather than independent translated copies, are the unit of elimination.</figcaption>
</figure>

### Different translations obey the same budget

Let $V_t$ be the affine span of inputs and gates. Write $\tau_b$ for translation and $\Delta_a=1+\tau_a$. For any $f,g\in V_t$, the preceding result bounds the degree of $f\Delta_a g$ by $t+1$. The rebasing identity is

$$
(\tau_b f)\Delta_a g
=\tau_b(f\Delta_{a+b}g)+\tau_b(f\Delta_b g).
$$

Translation preserves degree. Adding $f\Delta_a g$ bounds the degree of $(\Delta_b f)(\Delta_a g)$ by $t+1$. Bilinearity therefore gives the common derivative-bank theorem

$$
\boxed{U_t^{(2)}\subseteq\mathrm{RM}(t+1,n).}
$$

For the mixed lift take $n=2t$. The bound is sharp: a chain of $t$ multiplications computes a monomial of degree $t+1$, and the product of its differences in two distinct coordinates is the monomial itself. This proves the earlier conjecture without enumeration. No analogous bound for arbitrary triple products is asserted.

### Exact fibres of one difference transcript

Return to independent raw operand pairs. Fix a displacement and prescribe the difference bits $d$. At gate $j$ the pair $(A_j,B_j)$ is determined by the displacement and earlier prescribed bits. If both vanish, $d_j$ must be zero. Otherwise the gate imposes one nonconstant affine equation on its fresh raw pair. Each active gate halves the number of possibilities. A possible label with $k$ active gates has exact fibre size

$$
2^{2t-k}.
$$

On an active gate the constraint makes its original output affine. For instance if $A_j=B_j=1$, then $q_j=p_j+d_j+1$, so $g_j=d_jp_j$. The other two nonzero operand-difference pairs give $d_jp_j$ or $d_jq_j$. Replace these active gates by their affine expressions. The modified history has $t-k$ ANDs, and the fibre is exactly the product of its $k$ affine constraint tests, by induction through the same gate definitions.

Expanding the indicator in real signs expresses it as $2^{-k}$ times a sum of phases of the modified history. Each phase has normalized coefficients in $2^{-(t-k)}\mathbb Z$ by the common Fourier lift. Each fibre indicator therefore has normalized real Fourier coefficients in $2^{-t}\mathbb Z$. Disjointness permits summation of any selected fibres. Every Boolean test $\phi$ of the transcript has sign Walsh coefficients in

$$
2^{-(t-1)}\mathbb Z\qquad(t\geq1).
$$

This is sharp, holds after affine input projection, and gives sign support at most $4^{t-1}$ by Parseval. Exact fibre sizes require independent raw pairs. For a nonzero displacement the transcript is periodic in that direction. Both matched-row and matched-column derivative tables must use the same derivative translation kernel and spectrum.

### Why degree alone is not enough

For the obstructed target, choose five-bit projections of its base feature sets. In the six-bit coefficient encoding, project along vector 6 on the row side: add vector 6 whenever coordinate 2 is one, then delete that coordinate. On the column side project along vector 16, deleting coordinate 4. Both projections are injective on their sixteen points. If $i_p$ inserts a zero at coordinate $p$, their inverse extensions on five-bit coordinates $z$ are

$$
a(z)=i_2(z)+6z_1z_2,\qquad
b(z)=i_4(z)+16z_0z_2.
$$

The integers 6 and 16 denote binary vectors. Each image has affine dimension five. Taking the two-block products gives two nonaffine signature sets in the same ten-bit raw space. All target features have simultaneous quadratic extensions; every pairwise product, including across sides, has degree at most four. These maps satisfy the stronger degree-only relaxation.

Yet neither a gate kernel nor any arbitrary common kernel can realize the target with these maps. Both feature sets contain coefficients zero and one, and the proposed maps preserve them. Their two-by-two rectangle has odd target parity, whereas repeated signature sums force even parity. This separates degree capacity from indexed compatibility, not a five-gate realization.

The [technical manuscript](https://github.com/grandchallenge/MATHSOLVE/blob/ecf3448b4ad69acd8f27e786f16cafe8157de08f/research/SCC-001/DERIVATIVE_TRANSCRIPT_CONSERVATION.md) and [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/ecf3448b4ad69acd8f27e786f16cafe8157de08f/research/SCC-001/derivative_transcript_replay.py) give the proofs, 120 actual histories, 1,160 nonempty fibre checks and 955,772 Fourier-entry checks. The exhaustive five-gate predecessor also passes.

**Reader's reconstruction:** expand the original gate times its difference using idempotence. Explain why the difference bits do not require another degree increase per gate. Derive the rebasing identity and locate the inconsistent rectangle for the quadratic inverse maps.

The next obligation is to enforce the common translation family and its transcript fibres on nonaffine maps, rather than add degree-only constraints that the explicit calibration already satisfies. The unrestricted five-versus-six interval remains open.


## VII-X. Determinant: compatible cancellation coalitions

**Research continuation, 9 December 2026.** The [collective cancellation theorem](https://github.com/grandchallenge/MATHSOLVE/blob/main/research/SCC-001/DETERMINANT_COLLECTIVE_CANCELLATION.md) bounds shared multipliers. We now allow different multipliers, while retaining the same hidden quotient and actual chronological gate dependencies.

### One quotient for every control

Let $\mathcal M$ be the span of all square minors, including the constant. Let $P$ be the polynomials of degree less than $k$, for $2\leq k\leq m$. For an actual available space $V$ define

$$
E=V/(V\cap P),\quad
T=(V\cap(\mathcal M+P))/(V\cap P),\quad H=E/T.
$$

Write $D_k=\dim E$ and $h_k=\dim H$. The quotient $H$ records independent high-degree directions not explained by minor geometry. At the top cutoff $k=m$, a completed determinant circuit satisfies $D_m=h_m+1$, since the only minor of order $m$ is determinant.

For a nonempty fibre $F$ let $K_F$ be the subspace of classes in $E$ whose representatives agree on $F$ with a polynomial of degree less than $k$. These are the directions that collapse at this degree threshold. If the indicator $1_F$ has degree less than $k$, then $K_F\cap T=0$.

Indeed a nonzero member of that intersection would have a leading minor combination of degree $d\geq k$. By the preceding leading-symbol injectivity theorem, multiplying it by the nonzero indicator of degree $e<k$ produces degree $d+e$. Its supposed low-degree representative would instead produce degree at most $k-1+e$. The two products agree pointwise everywhere, a contradiction.

Now take any family of fibres with nonempty common intersection $F$ and $\deg(1_F)<k$. Each individual collapse space maps into $K_F$. Thus

$$
\boxed{\dim\left(\sum_i K_{F_i}\right)\leq h_k.}
$$

More precisely, projection to the same $H$ is injective on the sum. Independent collapsed directions from distinct controls cannot share hidden directions unless the actual available classes already overlap. This is a collective charge, not a sum of independently fitted selector bounds.

### Charge actual chronological acquisitions

Call the gate $g_i=u_i v_i$ a filtered innovation if its class is new modulo $P$ and all earlier available functions. These gates number exactly $D_k$ in the completed history. Choose any collection of them with controlling operands $q_i$ in a common bank; write the other operands as $w_i$. Choose one common input $z$. The available functions

$$
c_i=g_i+q_i(z)w_i
$$

vanish on their respective control fibres. Their classes remain independent, because replacing a gate by itself plus an earlier function is triangular. If the common fibre has indicator degree less than $k$, their number is at most $h_k$.

The indicator degree is at most the sum of degrees of a basis of the common controls modulo constants. Reusing a control incurs no additional weight. If $A_b$ filtered innovations have an operand of degree at most $b$, with $1\leq b<k$, then

$$
h_k\geq\min\left(A_b,\left\lfloor\frac{k-1}{b}\right\rfloor\right).
$$

For a completed determinant history, $T$ is nonzero. Thus not all filtered innovations can be covered by controls with joint fibre indicator degree less than $k$. At $k=m$, if every top-degree innovation has an affine operand, necessarily $h_m\geq m-1$ and $D_m\geq m$. The operand hypothesis is essential.

### The exact boundary: determinant itself cancels the last direction

Compute first-row cofactors $C_j$ by any direct monomial construction using only the other rows, so all intermediate degrees are at most $m-1$. Then introduce the $m$ products $g_j=a_{1j}C_j$. They are independent at degree $m$, with disjoint matching supports; their sum is determinant. It follows that $D_m=m$ but $h_m=m-1$. Every proper subset of the products remains independent in the hidden quotient; the full set has one relation. The full row-zero fibre has indicator degree exactly $m$. This is where the strict degree condition ceases to apply.

<figure class="scc-plate">
  <a href="../assets/scc/35-control-coalitions.svg" aria-label="Open full-size mathematical plate"><img src="../assets/scc/35-control-coalitions.svg" alt="Exact three-by-three determinant row expansion: three independent cubic product classes have hidden images p, q, p plus q. Every pair has hidden rank two; all three sum to zero in the hidden quotient, leaving determinant as the visible cubic direction. The cofactor computations are not counted in the displayed top-layer rank."></a>
  <figcaption><strong>Plate XXXV.</strong> Exact quotient relations for order three, with a schematic drawing of the three nonzero vectors in a two-dimensional binary space. The pairwise controls have joint indicator degree two; the full row-zero control has degree three. The lower-degree cofactor acquisition remains outside this charge.</figcaption>
</figure>

The example attains the conditional top-degree bound and falsifies the unrestricted addition of separate selector charges. It does not bound the total cost of acquiring cofactors. Nor does it force every determinant history to use the row-expansion realization. The [technical proof](https://github.com/grandchallenge/MATHSOLVE/blob/main/research/SCC-001/DETERMINANT_CONTROL_COALITIONS.md) and [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/main/research/SCC-001/determinant_control_coalitions_replay.py) establish the common quotient law and test 84 histories, 840 compatible coalitions (141 with multiple controls), 1,677 collapse basis directions, 534 controlled innovations, and every nonempty row subset at orders two and three.

**Next obligation:** couple the work of acquiring the lower-degree operands to the final cancellation, in the same actual history, without insisting on materialized cofactors. The new overlap law is exact but does not improve the unconditional determinant lower bound. Independent adjudication, formal certification and novelty assessment remain open.


## VII-Y. A target forces hidden interactions

!!! info "Result status and theorem spine"
    **Support:** author-derived all-budget proof, explicit switched bent targets, exact finite regression.

    **Boundary:** a necessary gate-budget versus interaction tradeoff in every output-response class. The stronger gate-only bound requires affine intermediate shift profiles. No stronger unrestricted gate-only or superlinear lower bound is claimed.

    **Spine:** simultaneous transcript ranks → exact fibre conservation → response-pattern Fourier demand → forced hidden interaction.

### Several translations of one gate

Retain the differences of the same gate under a fixed list of translations. Write its original operands as $p_j,q_j$, their vectors of differences as $A_j,B_j$, and the gate-output difference vector as $d_j$. Boolean arithmetic gives

$$
d_j=p_jB_j+q_jA_j+A_jB_j.
$$

The vector product on the right is componentwise. Prescribe the entire common transcript $D$ of all gates and translations. At each gate, the two operand-difference vectors are now determined by the earlier prescribed differences and the affine inputs. The local equations on $(p_j,q_j)$ have rank

$$
r_j=\dim\mathrm{span}\{A_j,B_j\}\in\{0,1,2\}.
$$

An inconsistent equation rejects the label. Otherwise the two operands have four, two or one possible assignments respectively. In the independent formal raw lift, each fresh pair of raw bits is in bijection with the current operands, conditional on the preceding raw prefix. Hence a consistent fibre has exactly

$$
2^{2t-\sum_jr_j}
$$

points. With general affine input maps this cardinality need not persist, but the exact equations still characterize the actual fibre.

Let $a$ count the nonzero ranks and let $r_2(D)$ count the rank-two gates. On rank-one fibres the product is affine on the permitted operand line, and on rank-two fibres it is constant. Replace the corresponding gates by those expressions in the same history, retaining only $t-a$ ANDs. The fibre is the conjunction of $\sum_jr_j=a+r_2(D)$ affine tests in this modified history. This characterization is exact by induction through the gates.

The real normalized Fourier coefficients of the fibre indicator belong to

$$
2^{-(t+r_2(D))}\mathbb Z.
$$

Indeed expanding the indicator of the affine tests in signs contributes a denominator of $2^{a+r_2(D)}$, and the remaining common phase circuit has at most $t-a$ products. Reverse elimination also bounds the Boolean degree of the indicator by $t+r_2(D)$.

A Boolean test $\Phi$ of the complete transcript is the sum of its selected, disjoint fibre indicators. Write $\gamma$ for the least nonnegative dyadic denominator exponent of normalized sign Walsh coefficients. For $t\geq1$,

$$
\boxed{\gamma(\Phi)\leq t+R_2-1,}
$$

where $R_2$ is the maximum rank-two count on the selected nonempty fibres (or all actual fibres for an unconditional bound). The single-translation law is the case $R_2=0$. The full-transcript bound is sharp: with independent products and two shifts flipping opposite operand bits of every pair, the joint transcript identifies every raw input bit.

### A necessary demand from one decision function

For two vectors of $m$ bits, with $m\geq4$, define the following switched bent function:

$$
\begin{aligned}
U(y)&=\prod_{i=2}^m(1+y_i),\\
V(x)&=\prod_{i=2}^m(1+x_i),\\
f_m(x,y)&=x\cdot y+(1+y_1)U(y)+y_1V(x).
\end{aligned}
$$

A switch is a change of value on an affine flat. Summing over the first coordinate of $x$ in its sign Walsh transform fixes the first coordinate of $y$. Each remaining sum is an inner product phase plus a function of only one operand vector. Thus the absolute normalized coefficients are all $2^{-m}$, as for an ordinary inner product. The gate construction uses at most $3m-3$ ANDs.

For the shift $h$ flipping the first coordinate of $y$,

$$
\Delta_h f_m=x_1+U(y)+V(x).
$$

The two singleton indicators on disjoint variables have exact sign granularity $m-2$ each. Consequently this derivative has granularity $2m-4$, and no other single shift has greater granularity (the detailed case split is in the research proof). The individual derivative bound already requires at least $2m-3$ gates.

Now take $b$ independent copies and the **one** Boolean output $f=\sum_{i=1}^b f_m^{(i)}$. Fix one such shift $h_i$ per block. Their span $L$ has dimension $b$. On every coset of $L$, the final output is affine: each block contributes a function of just one shift coordinate.

The target nonetheless specifies $b$ independent balanced derivative bits $d_i=\Delta_{h_i}f$. For every response pattern $c\in\mathbb F_2^b$, the test

$$
\Phi_c=\prod_{i=1}^b(1+d_i+c_i)
$$

selects that pattern. It is a mathematical test of one output's responses, not an additional required circuit output. Each indicator factor has real Fourier denominator exactly $2^{2m-3}$, attained at a nonzero frequency. Tensor multiplication on disjoint blocks therefore gives

$$
\gamma(\Phi_c)=b(2m-3)-1.
$$

The same-history conservation law now has an independently fixed demand. In **each** of the $2^b$ response classes, some actual internal transcript must have at least

$$
\boxed{r_2(D)\geq b(2m-3)-t.}
$$

This is not an arbitrary choice of a derivative factorization. Every exact realization must satisfy it. The best single-shift granularity bound is $t\geq b(2m-4)+1$; a history attaining that bound must exhibit at least $b-1$ rank-two events on a transcript in each response class.

<figure class="scc-plate">
  <a href="../assets/scc/36-multishift-demand.svg" aria-label="Open full-size mathematical plate"><img src="../assets/scc/36-multishift-demand.svg" alt="For four blocks with m equal to five, the single-shift lower bound is 25 gates. At hypothetical budgets 25, 26, 27 and 28, each of sixteen response classes needs a transcript with respectively at least three, two, one and zero rank-two gate events. These are necessary conditions, not constructions."></a>
  <figcaption><strong>Plate XXXVI.</strong> Literal values of the necessary interaction tradeoff for four five-pair blocks. Each row is a hypothetical budget, not a verified circuit. The final output is affine on every shift coset.</figcaption>
</figure>

### What the interaction requirement does, and does not, prove

On a fixed shift coset, if both operand profiles are affine and their differences across the basis shifts are independent, their product is nonaffine. If either operand profile is already nonaffine, the same gate is consuming hidden nonlinearity. Thus each rank-two event has a nonaffine operand or output profile on the same coset, despite the affine final output.

In the class of histories whose intermediate gate outputs are affine on all these cosets, rank two is impossible. Every such history therefore needs at least $b(2m-3)$ gates, with no depth allowance. Unrestricted histories can reuse nonaffine profiles. The same gates can satisfy demands in different response classes, so the class counts cannot be summed into a gate count. Charging hidden creation, reuse and cancellation is the unresolved step.

There is also a useful ceiling on the earlier pair-product method. For one output let $G=\max_h\gamma(\Delta_h f)$. The XOR of two derivatives is a translate of another derivative, so the integer identity for the product of two bits implies that the sign granularity of their product is at most $G+1$. A Boolean function with sign granularity $k$ has degree at most $k+1$: summing its sign over any coordinate flat of dimension at least $k+2$ gives a multiple of four, hence its parity on that flat is zero. Thus the degree of any product of two output derivatives is at most $G+2$. The resulting gate lower bound cannot beat the single-shift spectral law. This retires a scalar degree-only route without invalidating the common-history product theorem.

The [technical manuscript](https://github.com/grandchallenge/MATHSOLVE/blob/6f87325cc9500d60c4c3fcaa4020a3c3a4f49277/research/SCC-001/MULTISHIFT_INTERACTION_DEMAND.md) and [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/6f87325cc9500d60c4c3fcaa4020a3c3a4f49277/research/SCC-001/multishift_interaction_replay.py) check the fibre theorem on 8,640 actual nonempty fibres, all 16,384 ordered derivative pairs of three-input truth functions, and all four response indicators on a genuine sixteen-input two-block table. The symbolic proof applies at arbitrary budgets and block counts. The remaining objective is a cancellation-sensitive conserved charge, not an inference from the number of response classes alone.

**Reader's reconstruction:** write the local equations for each of the three possible ranks and derive the Fourier denominator of the fibre indicator. Then explain why each response class requires its own nonempty high-rank transcript, but those transcripts need not use disjoint gates.

## VII-Z. Full translation orbits and free cancellation

!!! info "Result status and theorem spine"
    **Support:** author-derived all-budget proof, exact finite regression, optimal-circuit counterexample.

    **Boundary:** stronger interaction necessity, not a universal additional gate charge. Cancellation can be free.

Use the whole translation subspace $L$, not just a list of its basis shifts. The transcript $D(x)$ contains every gate difference along every shift. Moving the basepoint by $s\in L$ acts by

$$
(T_sD)_j(h)=D_j(s+h)+D_j(s).
$$

The actual fibres are permuted by this action. Its stabilizer $K$ consists of shifts along which every gate profile has a constant difference on the whole coset. Put $k=\dim L-\dim K$. There are exactly $2^k$ distinct transcript labels in the orbit. Each local interaction rank is invariant under rebasing, since the two operand profiles transform by the same invertible linear map.

The fibre Fourier grid from VII-Y is $2^{-(t+r_2)}\mathbb Z$. Sum the $2^k$ translated indicators. At frequencies annihilating $L$, all coefficients agree; the other frequencies vanish by invariance. Hence the orbit indicator has the sharper grid

$$
2^{-(t+r_2-k)}\mathbb Z.
$$

Every invariant response test selects entire orbits, so its sign granularity is at most $t+\max(r_2-k)-1$ for a nonconstant test.

### Which interactions acquire new constraints?

At each gate retain the common linear structures of all previously acquired profiles. If the interaction rank is zero or one, the product on the coset is an affine combination of one operand, so no structure is lost. If it is two, the operands are independent modulo constants. Along any previous common structure, let their constant differences be $\alpha,\beta$. The product difference is $\alpha q+\beta p+\alpha\beta$, constant exactly when both coefficients vanish. Thus the new structure space is the old space intersected with the two slope kernels.

Let $e_j$ count the dimension lost at that gate, and let $N_i$ count rank-two gates losing $i$ dimensions. Since the losses telescope,

$$
r_2-k=N_0-N_2.
$$

The first rank-two gate loses two dimensions. If the target demands positive corrected allowance, at least one such gate has occurred. In each switched-bent response class, some actual orbit must therefore satisfy

$$
t+N_0-N_2\geq b(2m-3).
$$

At the scalar threshold $t=b(2m-4)+1$ for $b\geq2$, this forces at least $b+1$ rank-two events, including at least $b$ zero-loss events, and an orbit of at least four distinct labels. They need not use separate gates in different response classes.

### An optimal circuit can cancel for free

For any positive even budget $t$, take independent input bits $s,r,u_j,v_j$ and the one output

$$
F_t=\sum_{j=1}^t(s+u_j)(r+v_j)
=\sum_j u_jv_j+s\sum_jv_j+r\sum_ju_j.
$$

The input change to the operand pairs, retaining $s,r$, is invertible. The target is an ordinary inner product on $2t$ active bits, so its Fourier granularity is exactly $t$. The exhibited circuit is optimal. Its distinct gate outputs are independent modulo affine functions; none is a redundant duplicate.

Yet on every coset of the two shift directions $s,r$, every gate has the same nonlinear term $sr$. These terms cancel under free XOR. Every gate is rank two, the first loses two common directions, and all later gates lose none. Hence $r_2-k=t-2$ is unbounded even at optimal budget, despite the affine final profile. A universal cancellation tax proportional to this surplus is false.

<figure class="scc-plate">
  <a href="../assets/scc/37-orbit-cancellation.svg" aria-label="Open full-size mathematical plate"><img src="../assets/scc/37-orbit-cancellation.svg" alt="Four independent necessary products each contain the same sr shift term. Free XOR cancels all four terms. The final profile is affine and the Fourier lower bound is four gates. The first product loses two linear structures, the other three lose none."></a>
  <figcaption><strong>Plate XXXVII.</strong> Literal optimal four-gate example; no extra cancellation gates. The full orbit corrects the spectral allowance but does not charge every repeated interaction as a new multiplication.</figcaption>
</figure>

The [technical manuscript](https://github.com/grandchallenge/MATHSOLVE/blob/a0c9aa318ed76f9504132360108d8c0160be00c1/research/SCC-001/SHIFT_ORBIT_CANCELLATION.md) and [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/a0c9aa318ed76f9504132360108d8c0160be00c1/research/SCC-001/shift_orbit_cancellation_replay.py) cover the full orbit law, 2,245 actual orbits and the optimal examples. The unresolved issue is the capacity that actually survives the output projection.

**Reader's reconstruction:** prove the rank-two intersection identity, then derive the factor $2^k$ from the translated fibres. Explain why the optimal counterexample defeats a universal extra cancellation charge but not a target-specific demand.

## VII-AA. Observe the capacity that survives projection

!!! info "Result status and theorem spine"
    **Support:** author-derived signed-orbit proof, exact dyadic residues and distributed demand; exact finite regression.

    **Boundary:** the demand holds in every response class on every affine phase graph. No stronger unrestricted gate-only or superlinear lower bound is claimed.

For an actual full transcript orbit $O$, set $q(O)=t+r_2-k$. Let $J_O$ be its indicator. When the final output is affine on shift cosets, its slope $c$ is fixed on that orbit. Remove the corresponding linear shift phase $\ell_c$ and form

$$
Z_O=J_O(-1)^{f+\ell_c}.
$$

Both $J_O$ and $Z_O$ are invariant under the shift group. They have the SAME Fourier grid, with denominator $2^{q(O)}$. Indeed a single fibre is specified by the affine tests in the modified history of VII-Y, which has the active products replaced by their valid affine or constant expressions. Adding the output phase merely changes the affine phase in each sign expansion term; it uses no additional AND. The orbit sum then gives the same factor $2^k$ as before. The grid remains valid after any affine restriction.

### Separate coarse and fine contributions

For response class $c$, let $\Phi_c$ be its indicator. Choose a threshold $B$. Write $\Phi_c=C_c+H_c$ as the sum of its disjoint orbit unions with $q<B$ and $q\geq B$. The coarse union has Fourier denominator at most $2^{B-1}$. Thus

$$
\widehat H_c\equiv\widehat\Phi_c\pmod{2^{-(B-1)}\mathbb Z}.
$$

The same congruence holds for the demodulated signed unions. If the unsigned target has grid $2^{-B}\mathbb Z$, so does the fine union, even if its constituent orbits have much finer denominators. If $M$ nonzero frequencies have odd target numerator at this grid and $p$ is the relative mass of the fine union, Parseval gives

$$
p\geq p^2+M2^{-2B}.
$$

This is a necessary measure of contributing orbits, not a count of distinct gates. The proof retains their signed coefficients after grouping rather than merely bounding a maximum over hidden profiles.

### Every affine phase graph has a fine-residue demand

For the switched-bent block sum write $s_i=y_{i,1}$, $w_i=x_{i,1}$ and $z$ for the remaining $D=2b(m-1)$ bits. With the singleton indicators of VII-Y, the target is

$$
f=a(z)+\sum_i s_i d_i,\qquad
d_i=w_i+U_i+V_i,\qquad
a(z)=\sum_i(x'_i\cdot y'_i+U_i).
$$

Here primes omit the first coordinates. Fix ANY affine map $w=W(z)$, retaining the whole shift coset, and evaluate invariant functions at $s=0$. The actual orbit ranks and sizes do not change. Set $B=b(2m-3)$ and $G=B-b$. Expand the response indicator into signs of all sums of selected derivative bits:

$$
\Phi_c=2^{-b}\sum_{S\subseteq[b]}(-1)^{\sum_{i\in S}(c_i+d_i)}.
$$

The sign of a singleton indicator on $m-1$ bits has an odd numerator at denominator $2^{m-2}$ at every frequency, including zero. The full-subset term has odd coefficients at denominator $2^G$ on the whole $z$ cube, and the affine phase only permutes frequencies. Every proper subset has a coarser grid. Consequently at ALL frequencies of this graph the target numerator at denominator $2^B$ is odd. The coarse orbit contributions cannot alter any of these odd residues.

For $p=\zeta 2^{-B}$, the numerator $\zeta$ is odd and positive. Parseval, with $D=B+b$, gives

$$
\zeta 2^B\geq \zeta^2+2^D-1.
$$

This requires $\zeta\geq2^b+1$. In every response class on every affine graph,

$$
\boxed{|\mathrm{supp}\ H_c|\geq2^b(2^b+1).}
$$

These are distinct $z$ points, or shift cosets. At the scalar gate threshold and $b\geq2$, each counted coset requires at least $b+1$ rank-two events, including $b$ zero-loss events. The same gates may serve many cosets. The relative mass lower bound decays exponentially in the block count; it is not constant-error hardness.

### Two signs, one required cancellation

The signed response is $Z_c=\Phi_c(-1)^a$ on the graph. In the sign expansion, multiplication by $(-1)^a$ replaces the singleton $U_i$ by $V_i$ on the chosen blocks. Each block is an inner product plus a function of only one side, with flat sign spectrum of denominator $2^{m-1}$. Thus the signed target has grid $2^{-bm}\mathbb Z$, coarser than the unsigned grid. Its fine-orbit contribution is also on the coarser grid of denominator $2^{B-1}$.

Split the actual fine union into its two output signs:

$$
H_c=H_c^++H_c^-,\qquad Z_c^{\mathrm{fine}}=H_c^+-H_c^-.
$$

Each of the two sign subsets has odd Fourier numerators at denominator $2^{B+1}$, at every frequency. Their signed difference loses that fine residue while their unsigned sum retains an odd numerator at denominator $2^B$. At zero frequency each sign subset has positive cardinality congruent to $2^{b-1}$ modulo $2^b$. The sign subsets need not themselves be transcript functions; the finer denominator does not imply a finer individual orbit.

<figure class="scc-plate">
  <a href="../assets/scc/38-observable-residues.svg" aria-label="Open full-size mathematical plate"><img src="../assets/scc/38-observable-residues.svg" alt="For four blocks of five pairs, every affine graph has sixteen response classes, each with at least 272 fine-supported cosets. Both demodulated sign subsets have odd numerators at denominator 2 to the 29, with unsigned sum odd at denominator 2 to the 28 and signed difference on a coarser grid."></a>
  <figcaption><strong>Plate XXXVIII.</strong> Literal necessary counts and signed residue constraints at four five-pair blocks. The sign subsets belong to the same actual fine orbit union, not two separately selected computations.</figcaption>
</figure>

The [technical manuscript](https://github.com/grandchallenge/MATHSOLVE/blob/58a6a5ac58d1374e844f7bcc9b84ece452ae225b/research/SCC-001/OBSERVABLE_ORBIT_RESIDUES.md) and [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/58a6a5ac58d1374e844f7bcc9b84ece452ae225b/research/SCC-001/observable_orbit_residues_replay.py) record the signed orbit proof, 1,413 actual affine-response orbits, 3,344 threshold comparisons and 112 target response-class checks on affine graphs. The remaining obligation is to constrain joint attainability of these observable signed Fourier patterns in one economical triangular history, not to count each witness coset as a separate acquisition.

**Reader's reconstruction:** derive the fine-orbit residue by subtracting the coarse grid. Then use Parseval and oddness of the mean to derive the support bound. Explain why both sign subsets must contribute, and why this is not yet a gate count.

## VII-AB. One common geometry for the spectral contributions

!!! info "Result status and theorem spine"
    **Support:** exact triangular Fourier recursion, common affine support equations, signed incidence and a conditional target-specific diversity bound.

    **Boundary:** the diversity bound requires capacity saturation and locally constrained fine orbits. It is not an unrestricted additional gate lower bound.

### Retain the permitted operand geometry

Prescribe a complete difference transcript. Its constraints specify a nonempty affine set $C_j\subseteq\mathbb F_2^2$ of permitted operand pairs at each gate. This is the whole plane, one of its six affine lines, or one point. Record a structural type $\tau$ consisting of the plane, the exact line or the symbol POINT at each gate. Ignore the actual point values in this type, but retain them in the signed spectrum. There are at most $8^t$ such words. Rebasing around the shift coset preserves the type: on a rank-one line every operand displacement belongs to its direction.

Use the independent formal raw operand pairs and the original feedback coefficients. For a gate-output mask $c$ and raw frequency $(\xi_j,\eta_j)$, descending through the history gives the effective bit

$$
a_j=c_j+\sum_{l>j}(\xi_l\alpha_{lj}+\eta_l\beta_{lj}).
$$

The normalized local Fourier factor of the fibre times the output phase is exactly

$$
W_j=\frac14\sum_{(p,q)\in C_j}(-1)^{a_jpq+\xi_jp+\eta_jq}.
$$

At a plane this is the earlier quadratic Walsh recursion. At a line with basepoint $v$ and direction $u$, write $\lambda=v_1v_2+(v_1+u_1)(v_2+u_2)$. Its support equation is

$$
(\xi_j,\eta_j)\cdot u=a_j\lambda.
$$

The factor is a signed half on this support and zero elsewhere. At a point the factor is a signed quarter, with no support equation. Changing the mask changes the affine right-hand sides, not the homogeneous equations. Changing point values changes signs, not support equations.

Choose the set $A$ of plane gates at which $a_j=1$. Require zero frequencies at inactive plane gates, along with their specified effective bits and the line equations. These are affine support equations in the SAME raw frequency vector. If $R=\sum_j\mathrm{codim}(C_j)$, the associated packet has a signed coefficient of magnitude $2^{-R-|A|}$. Its phase is quadratic, with common polar form from the active plane gates. The exact common raw-to-input frequency projection sums these packets over its fibres, including their signs. This is an actual-history representation, not an independent fit to each spectrum.

### The top masks must be parallel

In a full translation orbit with $2^k$ labels, restrict frequencies to the shift annihilator and multiply the representative spectrum by $2^k$. For the signed orbit first remove the affine output slope. At the allowed denominator $2^q$, where $q=t+r_2-k$, only the all-plane-active packet can contribute an odd numerator. Every other packet has an extra factor of two.

Modulo two, signs disappear and projection of an affine support either gives an affine support of the same direction dimension or cancels because every projection fibre is even. Thus the unsigned and demodulated signed odd masks are each zero or an affine indicator. Whenever both are nonempty, their directions coincide. The unsigned mask is identical for every orbit of the same type at its own allowed scale. The signed mask comes from the common projected packet by a slope-dependent frequency shift and slice. Further affine restrictions preserve this common origin; they are not separate freely chosen masks.

### The target imposes coupled incidence equations

For the switched-bent block target, use the shift quotient coordinates $(z,w)$ of dimension $D+b$, where $D=2b(m-1)$ and $B=b(2m-3)$. The response graph is $w=c+u(z)$, with $u_i=U_i+V_i$. Its Fourier numerator at denominator $2^B$ is odd exactly on

$$
P=\{(\omega,\nu):\nu=\mathbf1_b\}.
$$

This follows by summing over the graph: the coefficient is $2^{-b}(-1)^{\nu\cdot c}$ times the Fourier coefficient of $(-1)^{\nu\cdot u(z)}$. Only the full subset has the required denominator, and it has odd numerators everywhere in the $z$ frequencies. The demodulated signed response has the coarser grid of denominator $2^{bm}$; its mask at scale $B$ is zero.

Suppose every actual orbit in a response class has $q\leq B$. Then the fine orbits have $q=B$. If $v_c(\tau)$ is the parity of the number of those orbits of type $\tau$, the same coefficients must solve

$$
\bigoplus_\tau v_c(\tau)A_\tau=1_P,\qquad
\bigoplus_\tau v_c(\tau)S_{\tau,c}=0.
$$

Here the two dictionaries of masks arise from the same feedback matrix and projection. This is a simultaneous incidence problem; independently satisfying one equation does not suffice.

### Conditional diversity of acquired directions

Suppose in addition every fine orbit in this class has no unconstrained plane gates. The local constraints then turn all gate outputs on the representative fibre into affine functions of the inputs. The fibre is an affine space with direction determined by the type. Its union with all translated fibres is the affine sum with the shift subspace. In the quotient this is an affine space with direction $V$. Its demodulated output sign is affine on that space. If its codimension is less than $B$, both masks vanish at scale $B$; otherwise its unsigned top support is the linear space $V^\perp$ of dimension $B$, and the signed support is a parallel translate.

Because the orbit lies in the response graph, projection of $V$ to $z$ is injective. Hence projection of $V^\perp$ to $\nu$ is surjective: any linear functional in the $w$ variables can be canceled on $V$ by a linear functional in $z$. Each contributing support therefore covers exactly $2^{B-b}$ points of $P$. But $P$ has $2^{B+b}$ points. Even allowing cancellation, the incidence equation requires at least

$$
4^b
$$

distinct unsigned direction spaces with odd aggregate multiplicity in each such response class. Repeating a type with different point values does not provide new directions. Each counted orbit has mass $2^{-B}$ in the full quotient, so the conditional fine mass is at least $2^{2b-B}$.

<figure class="scc-plate">
  <a href="../assets/scc/39-common-orbit-packets.svg" aria-label="Open full-size mathematical plate"><img src="../assets/scc/39-common-orbit-packets.svg" alt="Common signed and unsigned top masks have the same directions. At four five-pair blocks, the target plane has 2 to the 32 frequencies and each constrained saturated orbit support intersects it in 2 to the 24 points. At least 256 distinct directions are necessary in each response class."></a>
  <figcaption><strong>Plate XXXIX.</strong> Exact conditional incidence count. Four blocks of five pairs require at least 256 distinct direction spaces per response class under the two stated hypotheses. The illustration does not assert that these hypotheses hold for every economical circuit.</figcaption>
</figure>

The [technical manuscript](https://github.com/grandchallenge/MATHSOLVE/blob/fc6cf915119ec51300cbbdc55ba7ae7695ae644f/research/SCC-001/COMMON_ORBIT_PACKET_GEOMETRY.md) and [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/fc6cf915119ec51300cbbdc55ba7ae7695ae644f/research/SCC-001/common_orbit_packet_replay.py) give the exact recursion, 885 actual orbits, 298,560 raw and 239,504 projected coefficient comparisons, and 351 nonzero parallel top-mask pairs. The next obligation is to account for all attainable types and the exact carries of higher-capacity packets. Counting distinct types is not yet counting independent gates.

**Reader's reconstruction:** derive the line support equation by summing its two operand values, then explain why changing the output mask cannot alter its homogeneous direction equations. Derive the conditional $4^b$ bound from the projection of the graph direction and the size of the target frequency plane.


## VII-AC. Conserve the latent geometry, not the visible direction count

!!! info "Result status and theorem spine"
    **Support:** exact shared extension theorem, simultaneous Gauss support interval, weighted orbit branching and signed integer transport, with an optimal-circuit counterexample.

    **Boundary:** a local law for the family of retained constraint systems, and target-forced prefix deadlines. The unrestricted stronger gate lower bound remains open.

### Two new coordinates in a common system

Keep the raw homogeneous packet space $U$, its actual frequency projection $M$, and the alternating polar form $\beta$ of the packet phase. Put $K=U\cap\ker M$ and let $R$ be the radical of $\beta$ on $K$. The latent direction of the projected packet is

$$
T=M(U\cap R^\perp).
$$

The actual packet may vanish, but the homogeneous constraint system is still useful. Distinct systems can have the same $T$.

Appending one gate introduces one raw frequency pair $y$. The old effective-bit equations now have the form $a=D\xi+E_{\mathrm{new}}y$; the projection has the form $M'(\xi,y)=M\xi+M_{\mathrm{new}}y$. These two columns of feedback and projection are common to every old pattern. For a fixed prefix pattern let $U_{\max}$ solve the old local equations in the enlarged space before imposing any new local equations. The old slice is exactly $U$. Every child pattern space $U'$ lies between $U$ and $U_{\max}$, with $\delta=\dim U_{\max}-\dim U\leq2$.

The new polar form is the old-active-pair form, possibly plus the alternating form of the last pair. Its pairing with old vectors is unchanged. Write $K_{\max}=U_{\max}\cap\ker M'$ and $\kappa=\dim K_{\max}-\dim K\leq\delta$. Define

$$
J=K_{\max}\cap K^\perp,\qquad R_0=R\cap K_{\max}^\perp.
$$

The radical of every child kernel lies between $R_0$ and $J$. Thus all children share the lower and upper direction spaces

$$
C=M(U\cap J^\perp),\qquad
E_+=M'(U_{\max}\cap R_0^\perp).
$$

Every child latent direction $T'$ and the prefix $T$ satisfy

$$
C\subseteq T,T'\subseteq E_+,\qquad
\dim T-\dim C\leq\kappa,\qquad
\dim E_+-\dim T\leq\delta.
$$

Indeed $J\cap K=R$, so the extra lower-space constraints have rank at most $\kappa$. Removing the old radical constraints outside $R_0$ adds at most $\kappa$ dimensions within $M(U)$; the extension beyond $M(U)$ adds at most $\delta-\kappa$. This proves the shared interval of width at most four, even after quadratic Gauss cancellation. Intersecting with the shift annihilator preserves these bounds. Empty projected packets have latent directions but contribute no coefficients.

### Preserve the weighted orbit tree and every carry

At a prefix transcript orbit let $r$ be the rank of the next operand-difference pair, and $e$ the stabilizer dimension lost at that gate. Both are fixed by the parent profiles. A representative has at most $2^r$ extended labels, and a child orbit contains $2^e$ of them. Thus there are at most $2^{r-e}$ child orbits, with equality on independent formal raw pairs.

Write $q=j+r_2-k$ for the prefix capacity and $z_0$ for its number of rank-zero gates. Their increments are $\max(1,r)-e$ and $1_{r=0}$, respectively. The orbit weight $2^{-(q-z_0)}$ cannot increase in total at a split. Every antichain of actual prefix orbits satisfies

$$
\sum_O 2^{-(q(O)-z_0(O))}\leq1.
$$

Unconstrained planes consume a possible denominator bit without splitting the orbit. To retain signs, for each representative label $D$ store integer arrays $P_D^\psi=2^{j+r_2}\widehat{I_D(-1)^\psi}$ for the affine span of prior gate masks. If the new operands are $u,v$ and the permitted set is $C_j$, the exact child array is

$$
P_{D'}^{\psi+\epsilon uv}
=\sum_{a,b\in\mathbb F_2} H_{C_j}^\epsilon(a,b)P_D^{\psi+au+bv},
$$

$$
H_{C_j}^\epsilon(a,b)=\frac{2^{\max(1,r)}}4
\sum_{(p,q)\in C_j}(-1)^{\epsilon pq+ap+bq}.
$$

All coefficients are integers and all children use the SAME four old arrays. Modulo two their span for a fixed parent mask has dimension at most one for rank zero or two, and at most two for rank one. For actual signed orbit spectra use the demodulated representative and restrict to the shift annihilator; its integer numerator already has the corrected orbit scale. To sum unequal scales, move to one integer scale by multiplying by powers of two before adding. This preserves the exact carries of higher-capacity orbits, unlike XOR of independently fitted top masks.

### An optimal circuit exposes exponentially many directions

Take independent bits $s,x_i,z_i$, for $1\leq i\leq m$. Compute $m$ prefix products and one final product:

$$
g_i=(s+x_i)z_i,\qquad
f=s\sum_i g_i=s\sum_i(1+x_i)z_i.
$$

Use the shift flipping $s$. At the prefix the differences are exactly $z_i$. Every transcript fibre fixes $z=c$; every gate mask is affine on each fibre. Thus every nonzero unsigned or signed spectrum has the same direction $Z$, the span of the $z$ coordinate functionals.

The final difference fixes $c\cdot x+\sum_i c_i$ on that fibre. When $c\ne0$, this adds the direction $\sum_i c_i x_i^*$ to $Z$. The $2^m-1$ nonzero choices give pairwise distinct new spaces. The final difference is a nondegenerate inner product up to an affine term, with sign granularity $m$. The single-shift bound requires at least $m+1$ gates, so this circuit is optimal. The exponential increase is not an inefficiency of a redundant history.

<figure class="scc-plate">
  <a href="../assets/scc/40-family-geometry.svg" aria-label="Open full-size mathematical plate"><img src="../assets/scc/40-family-geometry.svg" alt="One common prefix direction Z but seven distinct new directions for three prefix products and one final multiplication. Each nonzero three-bit label c adds the x frequency functional c. All seven come from previously acquired latent types."></a>
  <figcaption><strong>Plate XL.</strong> Exact direction birth at three prefix gates. One further optimal multiplication exposes seven new directions. The cost of acquiring the antecedent constraints is not erased, but they are reused in the final multiplication.</figcaption>
</figure>

### A deadline imposed by the target

The corrected orbit capacity can increase by at most two at a gate. With $s$ gates remaining, any final fine orbit at threshold $B$ must descend from a prefix orbit with

$$
q_j\geq B-2s.
$$

Every descendant of a prefix below this deadline contributes only a coarse residue. Consequently the necessary fine-supported cosets of VII-AA must already be in high-capacity prefix orbits on every affine phase graph and in every final response class. This is unconditional, including all signed carries and unconstrained planes.

Under the two extra hypotheses of VII-AB, the target needs at least $4^b$ distinct final latent types per response class. A constrained gate has seven possible local types (six lines, one point symbol). With $s$ gates left, at least $\lceil 4^b/7^s\rceil$ distinct prefix types must occur among those witnesses. The research manuscript refines this count by the number of point gates already present. This is conditional latent ancestry demand, not a new unrestricted gate lower bound.

The [technical manuscript](https://github.com/grandchallenge/MATHSOLVE/blob/562f9cbfa3a6a14b4ee5d2a0bf9a6f2094e3790f/research/SCC-001/FAMILY_GEOMETRY_TRANSPORT.md) and [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/562f9cbfa3a6a14b4ee5d2a0bf9a6f2094e3790f/research/SCC-001/family_geometry_transport_replay.py) include 5,400 child intervals, 3,600 direct quadratic Gauss checks, 536,000 exact integer coefficient comparisons, and five optimal exponential-reuse examples. The next obligation is to force an expensive family of latent antecedents, rather than measure the number of directions exposed after those antecedents have already been acquired.

**Reader's reconstruction:** derive the radical inclusions and the common interval. Explain why the four-array integer recurrence is exact even when the final denominator is smaller than that of an individual orbit. Finally, verify that the optimal example has one observable prefix direction and exponentially many child directions without violating the extension law.


## VII-AD. A concrete budget fails: nine gates cannot suffice

!!! info "Result status and theorem spine"
    **Support:** author-derived unrestricted one-slack feedback-rank theorem, saturated exterior obstruction, exact replay and verified upper construction.

    **Boundary:** the two-block switched-bent target requires at least ten ANDs; eighteen suffice. The result is not a superlinear lower bound or an optimality proof for the upper construction.

### Why flat spectra constrain the actual feedback

Let a bent function on $2m$ input bits have an AND history of length $t=m+1$. The normalized Walsh coefficients all have magnitude $2^{-m}$, so in the common integer spectral lift at scale $2^t$ every coefficient is $+2$ or $-2$.

Recall the shared triangular flag matrix $D$, the raw frequency projection $M$, and the inactive flag $I=\mathbf1+c+D\xi$ from the common spectral strata. A raw point contributes a signed power $2^{|I|}$, provided all coordinates of its inactive pairs vanish. Only zero or one inactive gate can affect the target residue modulo four. The actual projected supports of those strata must cover all $2^{2t-2}$ target frequencies.

Put $\kappa=\mathrm{rank}(D)$ and $U=\ker D$. Full support makes $M$ surjective. There are two possibilities.

If the all-active raw stratum exists, it is a coset of $U$. Its odd contribution must vanish on projection because all other strata are even and the target is even. Therefore $k=\dim(U\cap\ker M)\geq1$. At most $\kappa$ one-inactive flags occur, because their unit vectors must belong to the image of $D$. Each projected support has size at most $2^{2t-\kappa-k}$. Full coverage requires

$$
2^{2t-2}\leq(\kappa+1)2^{2t-\kappa-1}.
$$

This excludes $\kappa\geq4$. If $\kappa=3$, equality would require all three unit flags and every projected support to attain the bound. The image of $D$ would be spanned by these three unit flags; all other rows would vanish. Strict triangularity makes both columns of the earliest candidate pair zero. The two zero-coordinate constraints at that inactive pair are independent on $U$, reducing its support below the equality requirement. Thus rank three is also impossible.

If the all-active raw stratum does not exist, let $J$ be the set of candidate one-inactive flags. There are at most $\kappa+1$, by affine independence. For pair $j$, define $d_j$ as the dimension of the intersection of the row space of $D$ with its two-dimensional coordinate-row space. Imposing its zero pair coordinates costs $2-d_j$ dimensions. Full coverage requires

$$
\sum_{j\in J}2^{d_j}\geq2^\kappa.
$$

An empty set cannot cover; a single term is at most four. With at least two candidates, the largest candidate has a nonzero row supported strictly after that pair. It lies outside the direct sum of the pure-pair row intersections. Hence $\sum_{j\in J}d_j\leq\kappa-1$. Since $0\leq d_j\leq2$, the sum of powers is at most $(5\kappa-1)/2$, strictly less than $2^\kappa$ for $\kappa\geq3$. Both cases prove the all-budget one-slack theorem

$$
\boxed{\mathrm{rank}(D)\leq2.}
$$

### The common ancestors cannot supply the quartic target

A basis of the feedback space gives $\kappa$ triangular quadratic feedback functions. Reverse substitution increases degree by at most one per function, so the final degree is at most $\kappa+2$. If rank is two and degree four is attained, the leading quartic in the exterior algebra must have the common quadratic divisor furnished by the first feedback function. This is the saturated seed argument of the protected research record.

Now split the coordinates into two independent blocks. A homogeneous form $H=H_A+H_B$ of degree at least three with both pure-block components nonzero has no quadratic divisor. If $H=Q\wedge R$, then $Q\wedge H=0$ by the square-zero property. Decomposing $Q$ into its two pure-block and mixed parts, the bidegrees $(2,d)$ and $(d,2)$ force both pure parts to vanish. A purely mixed quadratic times any form cannot produce a nonzero pure-block component. Contradiction.

For two switched-bent blocks with four variable pairs each, the target is bent on sixteen bits, with leading quartic

$$
H=\sum_{i=1}^2 s_i\wedge
(x_{i2}\wedge x_{i3}\wedge x_{i4}+y_{i2}\wedge y_{i3}\wedge y_{i4}).
$$

A nine-gate history would have rank at most two by the spectrum and rank at least two by degree. Equality would force the impossible divisor. The exact unrestricted interval therefore improves from $9\leq C_\times(F)\leq18$ to

$$
\boxed{10\leq C_\times(F)\leq18.}
$$

<figure class="scc-plate">
  <a href="../assets/scc/41-nine-gate-exclusion.svg" aria-label="Open full-size mathematical plate"><img src="../assets/scc/41-nine-gate-exclusion.svg" alt="At nine gates the flat bent spectrum forces feedback rank at most two. The two pure quartic blocks force feedback rank greater than two. Thus no nine-gate circuit exists; ten is a lower bound and eighteen a verified upper bound."></a>
  <figcaption><strong>Plate XLI.</strong> Incompatible necessary relationships in one actual history, not an assumption that separate spectral capacities must be added.</figcaption>
</figure>

The preliminary exact sampled-CNF search reduced 5,334 first-gate planes to 34 symmetry representatives. It reached no decisive solver result; its candidate matched the 92 initial samples but failed 32,636 of the full truth-table entries. The proof above, not the solver, excludes the budget. The [technical manuscript](https://github.com/grandchallenge/MATHSOLVE/blob/34ba2496142b8f2b982b6fc7f1aae287e8ac4bd1/research/SCC-001/SWITCHED_BENT_NINE_GATE_EXCLUSION.md) and [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/34ba2496142b8f2b982b6fc7f1aae287e8ac4bd1/research/SCC-001/switched_bent_nine_gate_replay.py) verify the raw strata, target spectrum, quartic annihilator and actual eighteen-gate upper construction.

**Reader's reconstruction:** explain why the all-active packet cannot project injectively at this scale. Then derive the bidegree obstruction for the quartic target. Neither statement concerns a restricted depth or architecture; their incompatibility excludes every nine-gate history. Ten-gate feasibility remains open.


## VII-AE. Weighted flag incidence: two gates of slack

!!! info "Result status and theorem spine"
    **Support:** author-derived weighted incidence bound, circular residue mass theorem, exact finite quotient relaxation and improved constructive witness.

    **Boundary:** feedback rank at most six at two slack; the sixteen-input switched-bent target has bounds ten to sixteen. Ten-gate feasibility remains open.

### Charge the coordinate constraints against the same acquired space

For a bent function on $2m$ inputs with $t=m+s$ gates, the common scaled spectrum is everywhere $\pm2^s$. Let $D$ be the triangular feedback matrix, $M$ the common raw frequency projection, $U=\ker D$, and $\kappa=\mathrm{rank}(D)$. Every inactive flag $I$ is determined by its restriction to an information set $J$ of $\kappa$ independent rows. Choose a column information set as well: restriction of the row space to those $\kappa$ raw coordinates is injective.

Let $p_j$ count the chosen column coordinates in pair $j$, and let $w_j=2^{p_j-2}$. The two zero-coordinate constraints at each inactive pair in $I$ reduce the raw stratum size by a factor at least $2^{2|I|-d_I}$, where $d_I$ is the dimension of the row-space intersection with those pair coordinates. Injectivity gives $d_I\leq\sum_{j\in I}p_j$. Consequently the raw stratum has at most $2^{2t-\kappa}\prod_{j\in I}w_j$ points. All weights are at most one. Moreover $\sum_{j\in J}p_j\leq\kappa-1$ when $\kappa>0$: the last chosen row is supported strictly after its pair and requires a column outside the selected row pairs.

Only flags with at most $s$ inactive gates affect the required residue modulo $2^{s+1}$. Their projected supports must cover the entire frequency space. Since restriction to $J$ is injective on the flag labels, we obtain

$$
2^{\kappa-2s}\leq
\sum_{S\subseteq J,\,|S|\leq s}\prod_{j\in S}w_j.
$$

Using the positive generating polynomial at argument $1/2$, the right side is at most $2^s\prod_{j\in J}(1+w_j/2)$. The factors at $p_j=0,1,2$ are $9/8,5/4,3/2$, with the middle bounded by the geometric mean of the extremes. The common column budget therefore bounds the product by $(27/16)^{\kappa/2}$. Rearrangement proves

$$
\boxed{(64/27)^\kappa\leq64^s,\qquad\kappa<5s.}
$$

This is a uniform improvement in the large-slack rank bound. The stronger zero- and one-slack results still apply at those budgets.

### Two slack: the arithmetic of residues constrains the whole family

At $s=2$ each target coefficient has circular norm four modulo eight. Define $|a|_8=\min_{z\in\mathbb Z}|a-8z|$. It satisfies the triangle inequality. Let $k=\dim(U\cap\ker M)$; each raw stratum projects into a coset of $M(U)$. Its normalized mass bound is the smaller of its projected support bound $2^{-k}$ and its raw signed magnitude bound. Hence

$$
2^{\kappa-4}\leq\sum_{|I|\leq2}
\min\left(2^{-k},2^{|I|-2}\prod_{j\in I}w_j\right).
$$

If the zero flag exists, its odd contribution must cancel under projection, so $k\geq1$. Its own normalized mass is at most $1/4$. Otherwise, an outside flag coordinate has the affine equation $I_{j_0}=1+\sum_{i\in J}\alpha_i I_i$. All projected two-inactive labels must cross the SAME bipartition defined by $\alpha$. This limits the pair contributions jointly.

Enumerate the possible weight multisets using counts $a,b$ of pairs with two or one selected column coordinates inside $J$, where $2a+b\leq\kappa-1$. The general bound already gives $\kappa\leq9$. Exact rational maximization of the two mass envelopes gives:

| Feedback rank | Zero flag present | Zero flag absent | Required mass |
| --- | --- | --- | --- |
| 7 | 117/16 | 113/16 | 8 |
| 8 | 151/16 | 37/4 | 16 |
| 9 | 95/8 | 87/8 | 32 |

Every row is impossible. Thus every two-slack bent realization has $\mathrm{rank}(D)\leq6$. In particular its degree is at most eight. A bent function of degree eight with two nonzero disjoint pure-block leading forms is excluded as well by the saturated common quadratic divisor obstruction.

### Retain the common frequency quotient

The flag-to-frequency-coset map has kernel $D(\ker M)$ of dimension $4-k$. In the row information coordinates it determines a single subspace $L$; the target requires normalized mass at least $2^{-k}$ in EVERY coset of $L$. The global inequality alone does not enforce that placement.

At rank six, exact enumeration of relaxed profiles and common quotients yields:

| Zero flag | Kernel intersection dimension | Quotient tests | Pass |
| --- | --- | ---: | ---: |
| absent | 0 | 239568 | 15620 |
| absent | 1 | 315270 | 1068 |
| present | 1 | 11160 | 381 |
| present | 2 | 3906 | 18 |

Other kernel-intersection sizes at this rank are already excluded. The surviving profiles are upper envelopes, not realizable signed circuits. In the last row the relaxed test leaves only three possible weight-count triples.

### A cheaper actual computation

In a switched-bent block put $w=x_1$, $s_1=y_1$, $U_1=\prod_{i=2}^4(1+y_i)$ and $V_1=\prod_{i=2}^4(1+x_i)$. Then

$$
f_4=\sum_{i=2}^4 x_i y_i+U_1+s_1(w+U_1+V_1).
$$

There are three inner-product multiplications, four to construct the singleton indicators, and one switch multiplication. Absorbing the first inner-product term into the switch saves a gate in each block. Two blocks use sixteen gates, verified on every one of the 65536 inputs. The new interval is $10\leq C_\times(F)\leq16$.

<figure class="scc-plate">
  <a href="../assets/scc/42-two-slack-rigidity.svg" aria-label="Open full-size mathematical plate"><img src="../assets/scc/42-two-slack-rigidity.svg" alt="At two slack the shared circular mass test excludes ranks seven, eight and nine. Rank three through six remain possible under the necessary constraints. A new sixteen-gate construction reduces the upper bound."></a>
  <figcaption><strong>Plate XLII.</strong> Weighted joint incidence excludes three feedback ranks that the prior scalar bound admitted. This does not exclude all ten-gate histories.</figcaption>
</figure>

The [technical manuscript](https://github.com/grandchallenge/MATHSOLVE/blob/950825ca7bdb12e1b8c3541de8050ce9ab1967d4/research/SCC-001/TWO_SLACK_FEEDBACK_RIGIDITY.md) and [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/950825ca7bdb12e1b8c3541de8050ce9ab1967d4/research/SCC-001/two_slack_feedback_replay.py) give the full integer envelopes, shared quotient enumeration and explicit witness. The next obligation is to impose the common signed phase and actual triangular realizability on the surviving rank-three through rank-six configurations.

**Reader's reconstruction:** derive the two-slack circular norm inequality from the triangle inequality. Explain why the absence of the zero flag forces one bipartition for all two-inactive labels, and why the separate coset masses constrain more than their sum.

## VII-AF. The shared kernel and incompatible row demands

The relaxed envelopes in the preceding section overestimate what a single triangular computation can achieve. For two gates of slack, feedback rank six now forces

$$
\dim K_0\leq 1,\qquad K_0=\ker D\cap\ker M.
$$

Here $M$ is the raw-frequency projection. The result holds for every bent output in this sector, not just the switched-bent example.

### A packet cannot choose its own kernel

For each raw operand pair $i$, let $A_i$ be the span in $K_0^*$ of its two coordinate restrictions. For an inactive set $I$, its projection kernel is

$$
K_I=K_0\cap\{b:b_i=0\text{ for }i\in I\}.
$$

The common quadratic phase gives every nonzero projected coefficient magnitude $2^{|I|+\dim K_I-h_I}$, where $2h_I$ is the rank of the restricted polar form. For a two-inactive packet to contribute modulo eight when $\dim K_0=2$, the two $A_i$ must together span the whole dual. If the all-active phase is symplectic, its residue modulo four is two throughout its frequency coset; one-inactive packets with full pair restriction likewise contribute parity one. These parities must cancel in the same coset.

There is also one common outside-flag signature for each selected singleton. A two-selected-bit flag can have weight two only when its singleton signatures coincide. Hence the eligible edges are a union of cliques from a single partition, not independently selectable.

### The same row cannot occupy two incompatible supports

Let $C$ be the common column information set, $p_i$ its number of coordinates in pair $i$, and $W_I$ the coordinate row space on pairs $I$. Write $R=\mathrm{row}(D)$ and $d_I=\dim(R\cap W_I)$. An edge with injective projection has normalized mass at most $2^{p_i+p_j}/16$. If it exceeds half that bound, then $d_I=p_i+p_j$.

Restriction to $C$ is an isomorphism on $R$. For a selected coordinate $c$ let $R_c$ be the unique row with restriction equal to the corresponding unit vector. Full mass on an edge requires every such row selected on the edge to be supported there. If edges $\{i,j\}$ and $\{i,\ell\}$ both exceed half their bounds with $p_i\geq1$, the shared selected row must belong to

$$
W_{\{i,j\}}\cap W_{\{i,\ell\}}=W_{\{i\}}.
$$

That nonzero local relation reduces the restriction rank of pair $i$ on $K_0$ to at most one. It contradicts $\dim A_i=2$.

<figure class="scc-plate">
  <a href="../assets/scc/43-common-row-conflict.svg" aria-label="Open full-size mathematical plate"><img src="../assets/scc/43-common-row-conflict.svg" alt="Two edges demand the same information row. Their supports intersect only in the shared operand pair, forcing a local linear relation incompatible with its full kernel rank."></a>
  <figcaption><strong>Plate XLIII.</strong> Joint support saturation, rather than another count of individually available relations, excludes a whole sector.</figcaption>
</figure>

Exact enumeration of necessary envelopes starts from 18 mass profiles, checks 562500 common kernel and phase configurations, and leaves 1437 after parity, 540 after signature partition, and 930 after 2700 outside-kernel extensions. Every one of the 930 requires two incompatible full rows at a shared pair. None survive. These counts are not counts of circuits: the envelopes deliberately relax many conditions, so excluding all of them excludes actual realizations.

The [protected research record](https://github.com/grandchallenge/MATHSOLVE/blob/1283c0ed4edd62ea8da9755ae18135f848b210f7/research/SCC-001/SIGNED_KERNEL_ROW_RIGIDITY.md) and [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/1283c0ed4edd62ea8da9755ae18135f848b210f7/research/SCC-001/signed_kernel_rigidity_replay.py) give the complete author-derived argument and finite checks. The other rank-six sectors and ranks three through five remain open; the numerical interval is still $10\leq C_\times(F)\leq16$. No independent certification is asserted.

**Reader's reconstruction:** why does two-edge saturation force the support of a unique selected row into the intersection? Explain why independently optimizing each edge would miss this obstruction.

## VII-AG. All rank-six ten-gate bent histories are excluded

The preceding rank-six restriction has now become a full exclusion for sixteen-input bent functions with ten charged multiplications:

$$
\mathrm{rank}(D)\leq 5.
$$

The switched-bent target needs feedback rank at least three at ten gates, so only ranks three through five remain. Its numerical complexity interval is still $10\leq C_\times(F)\leq16$.

### The exact flag graph and chronology

Write the inactive-flag family as $\mathcal I=\{I:HI=v\}$, with $H$ the common quotient map on the ten flag positions and $h_i=He_i$. A singleton flag occurs if $h_i=v$; a two-position flag occurs if $h_i+h_j=v$. For nonzero $v$, the eligible edges form disjoint complete bipartite components, not freely chosen edges.

Six independent feedback rows leave four outside flag positions. One selected operand coordinate must lie beyond the latest nonzero row, so one outside flag is constant. Keeping this exact graph and reserved coordinate gives 15,288,120 integer upper-envelope tests when the zero flag is absent. Only eleven profiles reach the required mass; all are saturated. Six demand too many independent local rows in one group. Five require the entire dual of an even-parity flag space to be realized by rows supported on its own operand pairs. The chronologically latest row in that group cannot depend on any of those pairs. Its flag coordinate would therefore be zero, contradicting the required dimension. See the [protected graph proof](https://github.com/grandchallenge/MATHSOLVE/blob/d4fbd66063604ced3d7ad3d3ebddda053d7bb9ee/research/SCC-001/RANK_SIX_AFFINE_FLAG_GRAPH.md) and [replay](https://github.com/grandchallenge/MATHSOLVE/blob/d4fbd66063604ced3d7ad3d3ebddda053d7bb9ee/research/SCC-001/rank_six_flag_graph_replay.cpp).

### The remaining kernel direction forces a common phase deficit

The only remaining case has zero flag present and one-dimensional common kernel $K_0=\langle z\rangle$. Let $B$ denote the polar form of the shared quadratic phase, and define

$$
\ell_i(b)=B_i(z_i,b_i),\qquad \ell=\sum_i\ell_i.
$$

On a touched singleton pair the two raw preimages differ by $z$; exactly one can have that pair zero if its two coordinates belong to the span of $z_i$. This condition is a single affine equation with linear part $\ell_i$. The all-active packet has magnitude two where its common phase agrees on the two preimages, with linear part $\ell$. Because every target coefficient is divisible by four, the indicators of magnitude-two packets must XOR to zero in every frequency coset.

The shared linear parts force sums of the local polar rows to belong to the same feedback row space $R$. In each nonzero cell, sum over its touched singleton flags. Summing all cell equations also forces the polar sum on outside pairs into $R$. A nonzero required row cannot vanish on the column information set $C$. A required row supported outside a packet but selected only inside it also reduces that packet's available row dimension. These deficits apply jointly because the required row groups have disjoint supports.

The integer replay checks 509,604 flag profiles, 61,380 common quotient extensions and 1,248,060 common kernel support tests. After parity, mandatory-row defects and forced row-support consistency, just nine profiles remain. Each has two unweighted touched singleton flags in the all-active cell. Their polar sum is nonzero but invisible on the common information set, so it cannot belong to $R$. All other polar contributions to $\ell$ sum to a row in $R$. Consequently $\ell$ is not in $R$.

The all-active packet must now occupy only half its cell. Its maximum mass falls from four units to two. The two remaining singletons contribute at most two units each and their edge at most one:

$$
2+2+2+1=7<8.
$$

<figure class="scc-plate">
  <a href="../assets/scc/44-rank-six-parity-deficit.svg" aria-label="Open full-size mathematical plate"><img src="../assets/scc/44-rank-six-parity-deficit.svg" alt="Nine final profiles force a half-cell all-active packet. Together with two singleton contributions and one edge, the mass is at most seven units against the required eight. All rank-six ten-gate bent histories are excluded."></a>
  <figcaption><strong>Plate XLIV.</strong> Exact common phase compatibility creates the final one-unit mass deficit. The aggregate spectral envelope alone does not see this obstruction.</figcaption>
</figure>

This closes rank six, not the entire ten-gate question. The [protected parity proof](https://github.com/grandchallenge/MATHSOLVE/blob/e67220172c792cf1b63b11425378b764216ac776/research/SCC-001/RANK_SIX_ONE_KERNEL_PARITY.md) and [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/e67220172c792cf1b63b11425378b764216ac776/research/SCC-001/rank_six_one_kernel_replay.cpp) give the complete finite exclusion and its symbolic justification. The general degree bound by feedback rank plus two now implies that every degree-eight bent function on sixteen inputs needs at least eleven ANDs. That is a distinct corollary, not an improved bound for our quartic switched-bent target.

**Reader's reconstruction:** why does a nonzero row invisible on the selected information coordinates contradict membership in $R$? Why does the resulting nonconstant phase equation halve the all-active packet? No independent mathematical certification or novelty claim is made.

## VII-AH. The quartic target constrains its own spectral feedback

The preceding rank ceiling used bentness alone. We now retain the actual target's quartic exterior symbol after eliminating a multiplication by affine specialization.

### A hereditary quartic obstruction

Write $H=s_1(X_1+Y_1)+s_2(X_2+Y_2)$, with cubic rest-coordinate volumes $X_i,Y_i$. Every nonzero linear slope gives an exterior quotient; the quartic symbol is the same on both parallel affine hyperplanes.

In the fifteen-variable exterior algebra let $H_\lambda$ denote the quotient and $A_\lambda$ its quadratic annihilator. If $H_\lambda=QR$, both quadratic factors belong to $A_\lambda$, since their exterior squares vanish. Thus the quartic must lie in the span of products of annihilator basis pairs. Exact binary elimination tests this necessary condition.

Independent invertible changes of rest triples, their interchange, block interchange, and shears by the switch coordinate preserve $H$. The two unused leading-symbol coordinates can also be changed freely, including adding the other coordinates to them. These symmetries reduce all 65,535 nonzero slopes to ten cases. In every case the quartic is nonzero and lies outside the annihilator product span.

### A primal restriction forces a spectral loss constraint

At feedback rank three, fixing an affine control to make a gate zero cannot lower the rank: a rank-two circuit would have a quadratic divisor of the restricted quartic. If the two feedback masks coincide, their affine sum can be fixed to one, making the product zero by Boolean idempotence. This permits literal gate deletion.

Let $V=\mathrm{im}D$ and $V_i$ be the two-column span of pair $i$. If deleting the pair columns reduces rank, or if the unit flag $e_i$ belongs to $V$, then $\dim V_i=2$ is necessary. At rank three there is at most one unit flag: the earliest needs two independent earlier directions. If it occurs at pair $j$, then $V$ is the direct sum of those two earlier directions $V_0$ and the line spanned by $e_j$.

When zero is eligible, all two-inactive flags belong to $V_0$ and lie strictly before $j$. There are at most three. Deleting both pairs in any such flag loses no rank, because the columns of pair $j$ already span $V_0$. Thus each such packet has at most one unit of circular residue mass. This bound comes from the target's primal quartic rigidity.

<figure class="scc-plate">
  <a href="../assets/scc/45-hereditary-quartic.svg" aria-label="Open full-size mathematical plate"><img src="../assets/scc/45-hereditary-quartic.svg" alt="All hyperplanes retain a nondivisible quartic. Affine-controlled multiplication can be removed but cannot lower rank three. A unit flag requires both earlier feedback directions, leaving no additional rank loss at earlier edges."></a>
  <figcaption><strong>Plate XLV.</strong> A necessary primal restriction constrains the same feedback directions that supply spectral residue mass.</figcaption>
</figure>

### The rank-three one-unit sector

Write $k=\dim K_0$, where $K_0=\ker D\cap\ker M$. If the zero flag is present and there is one unit flag, the common quotient has $2^{k-1}$ cells. Total required mass is eight units.

- At $k=4$, eight cells require more than the five possible low flags.
- At $k=3$, the all-active and singleton packets supply at most two units each, plus three earlier-edge units. Seven cannot supply eight.
- At $k=2$, the singleton must occupy the other cell. A common polar phase reversal prevents the required mass in both cells.
- At $k=1$, a kernel direction vanishing at pair $j$ requires a two-dimensional pair loss. The resulting single post-pair feedback feature would force a quadratic restriction or a quadratic divisor. The remaining case has a touched pair and deletion loss one. Parity forces both packet supports to fill their common cell. Their relative phase is affine, and without pointwise sign alignment the mass is insufficient.

Only the touched, loss-one, pointwise aligned one-kernel case remains in this sector. Zero-absent and zero-present no-unit rank-three histories are open, as are ranks four and five. The interval remains $10\leq C_\times(F)\leq16$.

The [protected research proof](https://github.com/grandchallenge/MATHSOLVE/blob/30aa2357a9fd9d7a27f4d20522a57adecacface9/research/SCC-001/PRIMAL_HYPERPLANE_FEEDBACK.md) and [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/30aa2357a9fd9d7a27f4d20522a57adecacface9/research/SCC-001/primal_hyperplane_feedback_replay.py) record the ten exterior certificates and regression of 1,032 projected signed spectra from 43 triangular matrices. The regression is not exhaustive circuit enumeration. Author-derived, without independent certification or novelty assessment.

**Reader's reconstruction:** why does zeroing a product preserve the gate-mask coordinates? Why do the two independent earlier feedback directions prevent earlier-edge row amplification?

## VII-AI. A spectral pair loss forces a forbidden primal factor

The preceding section left one possible rank-three sector with the zero flag and one coordinate unit flag. Its spectral conditions required deletion loss one at a distinguished pair. We now exclude that case by transporting the deletion loss back to the actual computation.

### The normal form of the same history

Let $V=V_0\oplus\langle e_j\rangle$ be the common feedback image, where $V_0$ is the plane of operand feedback masks at gate $j$ and is supported strictly before it. Let $W$ be the span of all operand feedback masks outside pair $j$. Deletion loss one means $\dim W=2$. Its intersection with $V_0$ is a line; call its corresponding gate combination $q$. Choose the other combination $h$ in $W$ with coefficient one at gate $j$.

All gates before $j$ use at most $q$ as feedback, and $q$ itself is quadratic because gates through its latest supported index cannot yet use it. The two independent masks of pair $j$ can be expressed in a basis consisting of this line and one complementary earlier direction. Using Boolean idempotence to account for the actual operand basis change, the distinguished feature and output have the exact forms

$$
\begin{aligned}
h&=(q+a)(r+b+Lq)+R+Cq,\\
F&=P+Aq+(B+\epsilon q)h.
\end{aligned}
$$

Here $q,r,R,P$ have degree at most two; $a,b,L,C,A,B$ are affine and $\epsilon$ is a bit. The formula is derived from the shared feedback masks of the actual history, with arbitrary reuse. It is not a candidate representation selected independently of its spectrum.

### An affine control makes the quartic factor

If $\epsilon=0$, specialize $B$ to a constant (or keep the original space if it is already constant). The output is then a polynomial of degree at most three plus $q$ times a polynomial of degree at most two. For $\epsilon=1$, specialize the affine form $B+a$ to a bit $c$. Boolean idempotence gives

$$
(B+q)(q+a)=(1+c)(q+a).
$$

The same degree decomposition follows. On the chosen affine hyperplane, or globally if the form was constant, the degree-four symbol is thus zero or a product of two exterior quadratics. The hereditary quartic theorem from the preceding section prohibits either possibility.

Deletion loss two is also impossible: all gates before the pair would be affine-input, and the single later feedback combination would be a product of two quadratic polynomials plus a quadratic. Fixing its affine output coefficient, or retaining a constant coefficient, again forces a vanishing or factorizable quartic.

<figure class="scc-plate">
  <a href="../assets/scc/46-spectral-primal-factor.svg" aria-label="Open full-size mathematical plate"><img src="../assets/scc/46-spectral-primal-factor.svg" alt="Spectral mass forces deletion loss one at the distinguished unit flag. The remaining masks span a plane with a shared earlier line. Its chronological Boolean normal form forces a quadratic divisor of the quartic on an affine hyperplane, which the target forbids."></a>
  <figcaption><strong>Plate XLVI.</strong> The spectral requirement and the primal target impose incompatible conditions on the same operand masks.</figcaption>
</figure>

Thus a rank-three unit flag requires deletion loss zero by primal rigidity, but the zero-present spectral sector requires deletion loss one. This excludes the entire zero-present unit sector, including the previously surviving aligned-phase case. No separate assumption on the alignment of signs is needed for the new contradiction.

The [protected normal-form proof](https://github.com/grandchallenge/MATHSOLVE/blob/d9bcb7b0dc1041396f4e2c0742532849b58d893c/research/SCC-001/SPECTRAL_PRIMAL_NORMAL_FORM.md) and [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/d9bcb7b0dc1041396f4e2c0742532849b58d893c/research/SCC-001/spectral_primal_normal_form_replay.py) verify the chronological algebra with 360 actual triangular histories, 1,440 outputs and 2,348 restriction/global comparisons, including 1,135 nonzero quartic cases. The universal implication is symbolic, not inferred from sample failures. This is author-derived research, not independent mathematical certification.

Rank three with zero absent or with zero present but no unit flag remains open, as do ranks four and five. The numerical gate interval remains $10\leq C_\times(F)\leq16$.

**Reader's reconstruction:** why do the two remaining feedback masks restrict the entire post-pair history, despite arbitrary reuse? Why is specializing an affine coefficient different from conditioning on the nonlinear feature $q$?

## VII-AJ. The remaining zero-present rank-three flag space is a four-vertex clique

The previous section excluded unit flags when zero is present at rank three. Regard each weight-two flag as an edge between its two gate positions. Linearity closes every triangle: adding the flags on two adjacent edges yields the flag joining their other endpoints. The resulting graph is a disjoint union of cliques. Their edge span has dimension equal to the sum of their sizes minus the number of cliques.

At rank three there are only six nonempty possibilities. The proof now excludes all but a single four-vertex clique, and requires a common kernel of dimension two or three. This is a restriction on the actual feedback image, not merely the number of packets.

### The common operand spans must make their flags attainable

Let $P_i$ be the span of the operand feedback columns at vertex $i$, and $W$ the aggregate span of all other columns. In chronological order, the edge directions available to each pair must lie in the span of edges on earlier vertices, with any directions outside the edge span relaxed to be freely available. Every pair contributes at most two dimensions. Deletion of a pair of rank at most one cannot reduce feedback rank, by hereditary quartic nondivisibility.

For each edge $I$, remove its two operand pairs and compute the span of the remaining columns. The flag itself must belong to this span, since the four inactive raw coordinates must be zero. A packet with pair deletion loss $d_I$ has raw mass at most $2^{d_I}$ in the common integer normalization. Its contribution vanishes modulo eight unless the common kernel projects injectively onto those two pairs.

The common polar equations further constrain these same spans. Let $A$ be the selected dual subspace corresponding to common kernel directions in the symplectic annihilator of the feedback kernel. Every such direction is obtained by applying the pair symplectic form to a feedback row. Thus $A$ must annihilate one shared alternating Gram map, the sum of the exterior wedges of the two columns at each pair. For a contributing edge, no nonzero member of $A$ may vanish on both its operand spans. At common kernel dimension one, the all-active packet must disappear by parity and its kernel direction belongs to this dual subspace. At dimensions two and three, the common quadratic phase gives upper bounds on all-active mass. The proof sums these bounds in every cell of one common quotient, not separately chosen cells.

### Two gates consuming one earlier plane

Suppose removing the operand pairs of an edge leaves exactly the feedback line generated by that edge. All other gates can then depend only on the sum of the two endpoint outputs, which is unavailable until both are computed. If the endpoint masks span the same earlier plane, or if the edge spans an isolated component of the full edge space, its two plane features are quadratic or lower. Both endpoint products have quartic symbols equal to a bit times the same exterior quadratic product. All later gates depend only on the single sum of these products. The output is quadratic plus an affine coefficient times that sum plus a bit times one endpoint product. Fixing the affine coefficient forces a vanishing or factorizable quartic, contradicting the target.

<figure class="scc-plate">
  <a href="../assets/scc/47-rank-three-cliques.svg" aria-label="Open full-size mathematical plate"><img src="../assets/scc/47-rank-three-cliques.svg" alt="Six clique patterns at rank three. Five patterns are excluded by shared spectral and primal constraints. A single K4 remains with common kernel dimension two or three."></a>
  <figcaption><strong>Plate XLVII.</strong> The remaining feedback image is the even-parity space on four gate positions.</figcaption>
</figure>

The exact census checks 17,411 span profiles. Of 533 extensions surviving the common spectral bounds, 365 violate the paired-plane primal obstruction. All 168 remaining extensions belong to the four-vertex clique: 122 with kernel dimension two and 46 with dimension three. These are necessary envelopes, not circuits, and are not a realization claim. No one-dimensional kernel extension survives even before the paired-plane test.

The [protected proof](https://github.com/grandchallenge/MATHSOLVE/blob/102b5186c827cda2172cfc43a8605d48a0d8cb5e/research/SCC-001/RANK_THREE_CLIQUE_GEOMETRY.md) and [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/102b5186c827cda2172cfc43a8605d48a0d8cb5e/research/SCC-001/rank_three_clique_replay.py) record the coverage of the finite relaxation and the symbolic obstruction. The remaining zero-absent rank-three case and ranks four and five are open. The interval remains $10\leq C_\times(F)\leq16$. Author-derived research, without independent certification or novelty assessment.

**Reader's reconstruction:** why must the flag of an inactive edge be generated by columns outside that edge? Why does the remaining feedback line become available only after both endpoint gates?

## VII-AK. Shared feedback support limits essential dimension

The remaining four-vertex clique can be excluded without a further spectral census. Its obstruction is the dimension of the common input space.

Let $J$ be the set of gate positions supporting the feedback image $V$, let $r=|J|$, and let $\kappa=\dim V$. Every operand feedback mask is supported on $J$. By chronology, the gates in $J$ depend only on their own $2r$ raw affine controls. All feedback features $h_j$ for a basis of $V$ therefore depend on the common span $S$ of the slopes of those controls, with $\dim S\leq 2r$.

Every gate is quadratic or lower in the formal independent variables consisting of the original inputs and those shared features. Summing the actual readout and using Boolean idempotence gives

$$
f=P(x)+\sum_j A_j(x)h_j(x)+\sum_{j<l}c_{jl}h_j(x)h_l(x).
$$

Here $P$ is quadratic or lower, each $A_j$ is affine, and the $c_{jl}$ are bits. Arbitrary reuse does not increase the number of independent affine coefficients beyond $\kappa$. All terms other than $P$ depend only on the common input space $T$ spanned by $S$ and the slopes of the $A_j$. Thus $\dim T\leq 2r+\kappa$.

For an output of degree $d\geq3$, its leading exterior symbol belongs to the exterior power of $T$. Equivalently,

$$
\mathrm{essdim}([f]_d)\leq 2r+\kappa.
$$

The essential dimension is the rank of the contraction map of the symbol. For the switched-bent target, contracting each block's quartic $s_i(X_i+Y_i)$ with the seven relevant coordinate duals gives seven independent cubic forms. The two blocks have disjoint support. Thus its essential dimension is fourteen, also verified by the exact transform of all 65,536 literal target values.

<figure class="scc-plate">
  <a href="../assets/scc/48-feedback-support-dimension.svg" aria-label="Open full-size mathematical plate"><img src="../assets/scc/48-feedback-support-dimension.svg" alt="Four feedback gates supply at most eight raw affine controls; three shared features introduce at most three more. The common high-degree input space has dimension at most eleven, below the target's fourteen."></a>
  <figcaption><strong>Plate XLVIII.</strong> The entire four-gate clique has insufficient common input dimension, regardless of repeated reuse.</figcaption>
</figure>

For the remaining clique, $r=4$ and $\kappa=3$. Eleven cannot supply fourteen. This excludes all 168 necessary envelopes from the previous section and closes the entire rank-three zero-present sector. More generally any rank-three realization of this target requires at least six feedback-support positions. At ranks four and five at least five positions are necessary.

The [protected proof](https://github.com/grandchallenge/MATHSOLVE/blob/078eea75898e5509e0148bedc9178572e214ac58/research/SCC-001/FEEDBACK_SUPPORT_DIMENSION.md) and [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/078eea75898e5509e0148bedc9178572e214ac58/research/SCC-001/feedback_support_dimension_replay.py) record 288 histories, 576 output reconstructions and 517 leading-symbol checks, including 48 four-vertex feedback histories. The argument is symbolic; the regression is not a circuit census. The rank-three zero-absent sector and ranks four and five remain open. The gate interval remains $10\leq C_\times(F)\leq16$. Author-derived research, not independent certification.

**Reader's reconstruction:** why can repeated use of the same feedback feature not add a separate affine coefficient to the final readout? Why does the quadratic remainder not affect the quartic essential dimension?

## VII-AL. Extensive support limits low-weight spectral flags

At rank three, the switched-bent target requires at least six feedback-support positions. Its eight affine flag labels are distinct, and each varying coordinate is one on exactly four labels. If six labels had weight at most two, the sum of their weights would be at most twelve. Each varying coordinate contributes at least two ones to those six, so the sum is at least twelve. Equality would force both omitted labels to be one on every varying position, making them identical. This is impossible.

Thus at most five flags contribute modulo eight. The common frequency quotient has $2^{k-1}$ cells when the feedback rank is three and the common kernel dimension is $k$. At $k=4$, five packets cannot cover eight cells.

### The three-dimensional common kernel

At $k=3$ each of four cells needs two units of residue mass. The exact census first keeps affine flag families with at least six varying positions, using three independent row coordinates and a common column information set. The latest nonzero feedback row forces at least one selected column coordinate to lie outside the feedback support. These constraints leave 7,916 cell-mass extensions, reducing to 85 retained incidence patterns.

For each pattern enumerate a common column span at every low-flag endpoint and an aggregate span outside those endpoints. The actual endpoint dependency graph must be acyclic. A rank-one pair cannot lose feedback rank when deleted, by the hereditary quartic obstruction. Each flag must be attainable from the column span outside its inactive pairs; this condition uses one common affine offset.

For a singleton the deletion loss may be zero or one. A two-dimensional fibre can have a nondegenerate polar phase and contribute modulo eight, so it must not be omitted. For a contributing edge, the common kernel must project injectively onto its four raw coordinates. Its deletion loss is at most one.

Of 135,894 common span tuples, 1,056 extensions survive. All require two singleton and two edge packets, one saturated packet per cell.

### Two incompatible demands on the same history

In 864 extensions the four flags are two singletons and the edges joining their respective positions to a common third position. Their difference gives a unit flag at that third position. The predecessor primal theorem requires rank two there and deletion loss zero. Every extension violates at least one of those requirements.

In the remaining 192 extensions, the two singleton positions have zero feedback-column spans and their packets must fill their cells. Each singleton then has a one-dimensional projection fibre, and phase agreement implies that its kernel generator is symplectically dual to a row of the same feedback matrix. Both generators vanish on both singleton positions; they must coincide. Subtracting the two agreement equations shows that the common row annihilates the difference of the singleton flags.

But one required edge has both operand-column spans contained in that very line. The shared kernel generator vanishes on both of its pairs, so the edge sums an even number of signs per fibre and disappears modulo eight. Its cell cannot receive its required mass.

<figure class="scc-plate">
  <a href="../assets/scc/49-affine-support-polar-conflict.svg" aria-label="Open full-size mathematical plate"><img src="../assets/scc/49-affine-support-polar-conflict.svg" alt="At least six varying coordinates permit at most five low flags. Four kernel dimensions need eight cells, so fail. At three kernel dimensions, two saturated singleton packets force a common polar direction which makes a required edge vanish."></a>
  <figcaption><strong>Plate XLIX.</strong> Saturation of two spectral cells destroys the required contribution in another.</figcaption>
</figure>

Together with the preceding zero-present exclusion, rank three at ten gates now requires zero absent, six to nine feedback-support positions, and common kernel dimension one or two. Ranks four and five remain open. The numerical interval remains $10\leq C_\times(F)\leq16$.

The [protected proof](https://github.com/grandchallenge/MATHSOLVE/blob/9b36fac2103276f4df64503efe53492e69b556f7/research/SCC-001/RANK_THREE_AFFINE_SUPPORT.md) and [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/9b36fac2103276f4df64503efe53492e69b556f7/research/SCC-001/rank_three_affine_support_replay.cpp) record the full census and its symbolic exclusions. These are necessary envelopes, not circuit counts, and the result is author-derived rather than independently certified.

**Reader's reconstruction:** why does the six-label equality case identify the two omitted labels? Why do the two singleton phase equations refer to one common kernel direction rather than two freely chosen directions?

## The geometry of acquisition: what the outside must know

**Current constructive advance.** The exact joint quadratic-response algorithm has passed protected admission and author-side replay. It provides a deterministic count and witness for a specified class of computational regions. It is not a general fixed-c linear-AND SAT speedup, a new determinant lower bound, or independent certification. [Proof, executable method and replay](https://github.com/grandchallenge/MATHSOLVE/blob/c4e0f75802bdfef9920f2d5eb4fa3b0b7e5358d8/research/SCC-001/QUADRATIC_REGION_SAT.md).

Imagine two machines which each report two bits. Both report a one in each position on four of their sixteen possible inputs. Would knowing those two frequencies suffice to predict what a third machine, which ANDs the reports, will see?

No. For the outputs $(xy,xz)$ the reports are simultaneously one twice. For $(xy,zw)$ they are simultaneously one only once. The individual frequencies are identical. Their joint distributions are different.

<figure class="f379-plate">
<div class="plate-number">Acquisition plate I · The missing relationship</div>
<img src="../assets/oai26/acquisition/01-joint-counts.svg" alt="Two exact joint response histograms on sixteen inputs. Shared operand counts 10,2,2,2; independent operands 9,3,3,1. Both output marginals are four ones." />
<figcaption>Exact exhaustive counts, reproduced in Wolfram. Labels on the horizontal axis are the two output bits; the heights count assignments. Marginal information alone cannot determine the response to a new joint constraint.</figcaption>
</figure>

The lesson is not that we must retain every internal configuration. It is that we must retain precisely the joint relationship required by the continuation. We can do so without enumerating all of the inputs in a quadratic region.

### A calculation with shadows

Let a region contain actual AND gates none of which directly uses another gate in the region. Outside constraints remain intact. Each gate is a product of two affine forms on the external coordinates. The independent linear operand forms span a space of dimension $u$; the region's gate outputs are uniquely determined by their values.

The outside interacts with the region through a common linear boundary of dimension $b$: the intersection of the spans of the actual inside and outside constraint forms. Substitute the internal products into its basis forms. We obtain a vector $Q(x)$ of $b$ quadratic Boolean polynomials on $u$ independent bits. Our task is to find every joint count

$$
T(\beta)=|\{x\in\mathbb F_2^u:Q(x)=\beta\}|.
$$

Instead of listing the $2^u$ inputs, take the signed shadows of the distribution:

$$
S(\lambda)=\sum_x(-1)^{\lambda\cdot Q(x)}.
$$

Every exponent is quadratic, however large the region. In the two-report example the four shadows are $(16,8,8,8)$ and $(16,8,8,4)$. Only the final shadow differs; it is the missing joint relationship. Orthogonality reconstructs the full histogram:

$$
T(\beta)=2^{-b}\sum_{\lambda\in\mathbb F_2^b}
(-1)^{\lambda\cdot\beta}S(\lambda).
$$

There is a short exact elimination law behind each signed sum. If the quadratic exponent contains a product $xy$, write it as $xy+xa+yb+r$, where $a,b$ are affine in the remaining variables and $r$ is quadratic. Summing over the two bits gives

$$
\sum_{x,y\in\mathbb F_2}(-1)^{xy+xa+yb+r}
=2(-1)^{r+ab}.
$$

Summing over $y$ annihilates the term unless $x=b$. The surviving expression is again quadratic. Each step removes two variables. An affine residual either cancels completely or contributes a signed power of two. This is the reason that the shadow is cheap to calculate; it is not an approximation or a claim that a general Boolean circuit is easy.

The exact distribution therefore costs polynomial work per character, plus one fast inverse Walsh transform: time and space $O^*(2^b)$, with polynomial factors in the circuit size suppressed. To recover a witness for a selected positive entry, fix one input bit at a time and use the same conditional count to choose a positive branch. We reconstruct only the witness actually required.

<figure class="f379-plate">
<div class="plate-number">Acquisition plate II · Replace the region, retain the relationship</div>
<img src="../assets/oai26/acquisition/02-region-reduction.svg" alt="Four eight-by-eight quadratic grid regions, each reduced to one parity response, feeding a three-gate outer tree. 256 inputs,451 gates, reduced width three." />
<figcaption>Literal benchmark construction in its independent coordinate basis; the tested circuit uses a dense invertible input-basis change. Each grid has 64 inputs and 112 actual AND gates. The ochre nodes are the three outer gates. The response counts are glued on actual common boundary forms. Discovery and Gaussian arithmetic also incur polynomial work; the displayed operation counts are not elapsed time.</figcaption>
</figure>

### What has been established

The new algorithm preserves exact counts and one original-circuit witness under the predecessor's relational gluing rule. For a supplied valid partition and reduced factor tree, maximum boundary dimension $k$ and maximum join dimension $j$ give time $O^*(2^{\max(k,j)})$ and space $O^*(2^k)$. Automatic grouping uses intersection of raw-affine operand subspaces, not a guessed coordinate ordering. It is sound but need not find the cheapest grouping.

On independent connected quadratic graph banks followed by a read-once AND/OR tree, the reduced width is bounded by three using a suitable tree. Fixed-width discovery uses the previously imported subspace branch-decomposition theorem. The implemented greedy method attained width three in all eight tested dense-basis grid-bank cases, including the 256-input, 451-AND circuit. At that size it used 32 count Gauss sums, 38 joins, and 560 further Gauss sums for one witness. The independent bipartite matrix counting formula agreed exactly. The original large contraction was not run.

For a constant-degree expander bank, the original factor tree necessarily has a linear-size separator in the bank size. Thus this is a proved separation from unchanged explicit relational contraction on that class, not an inference from finite grid tests. Direct algebraic methods may also exploit the special structure; no lower bound against all algorithms follows.

### Try the mathematical mechanism

[Wolfram companion](assets/wolfram/scc_joint_boundary.wl) checks the two sixteen-input joint histograms and their signed shadows and inverse transforms. Expected results are $(10,2,2,2)$ and $(9,3,3,1)$, and PASS: exact joint response exhibits. The [plate renderer](assets/oai26/acquisition/render.py) recomputes the finite counts independently. The [full Python replay](https://github.com/grandchallenge/MATHSOLVE/blob/c4e0f75802bdfef9920f2d5eb4fa3b0b7e5358d8/research/SCC-001/quadratic_region_sat_replay.py) checks 280 quadratic fixtures, 1,639 boundary witnesses, 280 whole circuits against raw enumeration and the predecessor, and eight scaled cases.

### When may a computation forget?

**Further constructive result, 14 December 2026.** The [conditional layer method](https://github.com/grandchallenge/MATHSOLVE/blob/c20fc1e4c1ccd8a5c577e636b55d1ee85fc9392d/research/SCC-001/CONDITIONAL_LAYER_SAT.md) permits quadratic banks to depend on earlier nonlinear summaries. The [local live-boundary theorem](https://github.com/grandchallenge/MATHSOLVE/blob/955a07972f36435a7a497ee63aa3b474ce3fb346/research/SCC-001/LOCAL_LIVE_BOUNDARY_SAT.md) removes global shared-direction enumeration and permits dependencies that skip layers. Both are protected author-derived research, not independent certification or a general SAT speedup.

Imagine a chain of computational regions. Each passes a little information onwards, perhaps retaining an older result too. We need not enumerate every bit that might ever be shared. We can retain the relationships that cross the current boundary, and acquire fresh independent directions when they become relevant.

<figure class="f379-plate">
<div class="plate-number">Acquisition plate III · Exact forgetting</div>
<img src="../assets/oai26/acquisition/03-local-live-boundary.svg" alt="Six consecutive regions retain one shared raw bit and two earlier gate summaries at a cut. In the 32-layer adjacent-only example, global shared rank is 31 but local combined rank is two." />
<figcaption>The upper diagram is schematic; the lower comparison uses exact ranks of the adjacent-only control. Global conditions and maximum simultaneous local state keys are different work units. Character compilation, transitions and witness reconstruction are charged separately.</figcaption>
</figure>

Two past assignments with identical joint live states give identical remaining computations for each assignment to the as-yet unacquired independent directions. Add their multiplicities. Keep one positive predecessor pointer if a witness must later be reconstructed.

#### Why forgetting is exact

Partition an actual AND/XOR history into depth layers, including the affine output as a final stage. Let $P_i$ be the span of the raw linear forms at stage $i$. Define

$$
A_i=\sum_{k\leq i}P_k,\qquad C_i=\sum_{k>i}P_k,
\qquad B_i=A_i\cap C_i.
$$

The shared raw directions are exactly $B_i$. Pairwise disjointness alone cannot establish joint independence. Select new independent forms $H_i$ from $P_i$ to complement $B_{i-1}$ in $B_{i-1}+P_i$. The identity

$$
P_i\cap A_{i-1}=P_i\cap B_{i-1}
$$

proves that these fresh directions are independent of all prior raw acquisitions. Also $B_i$ is contained in $B_{i-1}+P_i$: write a shared vector $z=a+p$; then $a=z+p$ is shared at the previous cut.

For nonlinear gates, project each future operand's gate mask onto the set of already computed gates. Let $U_i$ be the span of those projections. Its basis retains the syntactically required combinations, including older gate references. The past part of every next summary lies in the preceding $U_{i-1}$.

Conditioned on the previous joint state, the new products are quadratic in the fresh bits. The signed-character method gives the exact next-state histogram; multiply counts only over these independent fresh assignments. No independence of gate outputs is assumed. Positive pointers and conditional witness reconstruction give an original satisfying assignment.

With combined boundary ranks $w_i$, including the one-bit final output, set $w=\max_i w_i$ and $j=\max_i(w_{i-1}+w_i)$. Time is $O^*(2^j)$ and space $O^*(2^w)$, including polynomial preprocessing, exact arithmetic and witness recovery. This is a bound on the actual depth decomposition, not a universal small-width guarantee.

#### Executed consequences

| Actual circuit | Inputs | ANDs | Local width | Counting characters | Transitions |
| --- | ---: | ---: | ---: | ---: | ---: |
| Adjacent-only chain, 32 layers | 321 | 416 | 2 | 128 | 496 |
| Skip-reference chain, 32 layers | 323 | 416 | 3 | 248 | 1912 |
| Skip-reference chain, 24 larger banks | 411 | 600 | 3 | 184 | 1400 |

Dense invertible raw-basis changes conceal the construction coordinates. All counts agree with an independent recurrence in the original basis and witnesses satisfy the original circuits. The largest case also needed 3098 witness-character compilations. No large predecessor runtime comparison was performed.

The adjacent-only example has global shared rank 31 but only one raw direction and one gate summary live at a time. The prior global method enumerates every shared assignment. An expander-bank construction also proves a separation from unchanged explicit dependent factor contraction. These families have other efficient semantic solutions; no claim against all SAT algorithms follows.

The [Wolfram rank exhibit](assets/wolfram/scc_local_boundary.wl) checks all 31 raw cuts and the global shared rank in the abstract path model; the [diagram source](assets/oai26/acquisition/render_local_boundary.py) renders the quantities. The [protected Python replay](https://github.com/grandchallenge/MATHSOLVE/blob/955a07972f36435a7a497ee63aa3b474ce3fb346/research/SCC-001/local_live_boundary_sat_replay.py) checks 168 small histories, 146 witnesses, 30 hybrid comparisons and eight scaled chains. The first broader random test exceeded its time cap; the bounded suite and exact-head replay passed.

The next decisive question is whether we can discover a costed decomposition beyond depth scheduling that preserves actual live obligations while avoiding unnecessarily wide cuts. Discovery, conditioning and reconstruction costs must all be included. Require a class-wide saving or a precise scalable falsifier, not merely another representation.

This is the constructive side of our necessity question: when we can prove that an external continuation needs only a particular relation, the information that we do not acquire may be as consequential as the information that we do.


## Research ledger

| Result | Support | Boundary |
| --- | --- | --- |
| Relative-degree promotion and exact graded sequence | Author proof; finite replay | General unrestricted model, not a superpolynomial lower bound |
| Sharp four-cell ceiling | Author proof; finite replay | Allows exponentially many promotions |
| Colon quotient and square-zero correction | Author proof; finite replay | Exact one-step presentation |
| Spectator amplification | Author proof; small exact fixtures | Rejects raw correction rank |
| Complementary cohomology projections | Author proof | Separate replay and formalization outstanding |
| Target-relative Rees module and transport | Author proof; bounded exact replay | Raw dimension and normalized mass fail as strong capacity measures |
| Minimal-generator birth | Author proof; full truth-table regression | Exact exponential one-gate counterfamily on essential variables |
| Joint spectral parity geometry | Author proof; exact regression | Strict scalar separator, large slack open |
| Common-gauge simultaneous residues | Author proof; exact regression | Exact carry law, square-root slack; reuse jump rules out constant per-gate dimension |
| Universal joint interpolation rank law | Author proof; exact regression | Conserved rank for universal responses; no transfer to single target |
| Local/global continuation and one-gate certificate collapse | Author proof; exact regression | Rejects bounded-coalition and raw certificate-size demand |
| Shared residue evaluator and integer coefficient lattice | Author proof; exact regression | Shared carry budget and dual-degree slack bound; original-gate amortized law open |
| Cubic counting-spectrum revelation | Author proof; exact regression | Polynomial unrestricted endpoint evaluation equivalent to counting-circuit containment |
| Actual mixed-context acquisition and robust counting | Author proof; exact regression | Exponential existential mixed-gate demand, not an explicit hard target |
| Synchronized mixed-depth capacity | Author proof; exact regression | Explicit exponential demand at fixed depth; exact depth-one rigidity |
| Cubic compatibility extension and selector demand | Author proof; exact exhaustive replay | Intrinsic quadratic obstruction; five-gate single-output lower bound, input-dimension ceiling |
| Indexed factorization rigidity | Author proof; exact regression | Same ranks, distinct exact mixed costs at saturation |
| Direct-sum packing and localization | Author proof; complete finite base certificate and exact regression | Universal additivity false; conditional additivity; rank-loss embeddings open |
| Cubic quotient transport and three-slope gate planes | Author proof; exact replay | Four-gate single-output lower bound, robust error floor; descendant synchronization and superlinear demand open |
| Exact derivative-bank transport and graph capacity | Author proof; exact regression | Tensor merger excludes bounded log-rank charge; actual forest-deletion profile, explicit linear demand |
| Hidden selector rank loss | Author proof; complete finite base certificates | Exact overlap charge; obstructed direct sums cannot save gates at feedback rank at most one |
| Separable correction rigidity and five-gate spectral census | Author proof; complete finite certificates | Block-local correction packing excluded; common indexed embeddings still open |
| Visible-bank indexed fibre and period obstruction | Author proof; complete finite base certificates | Two independent selectors need hidden row directions at five gates; arbitrary common periods excluded |
| Hidden product incidence | Author proof; exact finite base certificates and regression | Sharp two-block quotient charge; rank-thirteen raw-visible sector excluded |
| Common-displacement cycle and affine rigidity | Author proof; complete finite certificates | Exact fixed-map feasibility; near-full matching obstruction; smaller-overlap embeddings open |
| Determinant joint continuation incidence | Author proof; exact regression | Conditional private charge; one linear bank passes all row-cut signature tests |
| Common derivative-product degree | Author proof; complete finite five-gate census | All feedback ranks: affine row images and near-affine distinguished-row flats excluded |
| All-budget derivative transcript conservation | Author proof; exact regression | Sharp paired elimination and dyadic fibre law; nonaffine degree relaxation insufficient |
| Compatible control coalitions | Author proof; exact regression | Joint filtered collapse capacity; sharp top-degree cancellation; lower-degree acquisition open |
| Multi-shift interaction demand | Author proof; exact regression | Every response class requires a gate-budget interaction tradeoff |
| Full shift orbit cancellation | Author proof; exact regression | New-constraint versus reuse charge; optimal free-cancellation counterexample |
| Signed observable orbit residues | Author proof; exact regression | Distributed fine support and sign cancellation on all affine phase graphs; joint attainability open |
| Common transcript-type spectral packets | Author proof; exact regression | Shared top-mask directions, coupled signed incidence, conditional direction diversity; higher-capacity carries open |
| Family geometry transport | Author proof; exact regression | Common two-coordinate extension, exact signed carries, prefix deadlines; optimal exponential observable reuse |
| One-slack bent feedback rigidity | Author proof; exact regression | Unrestricted nine-gate budget excluded for two switched-bent blocks; then interval 10 to 18 |
| Weighted flag incidence and two-slack feedback rigidity | Author proof; exact regression and quotient census | General rank bound; two-slack rank at most six; switched-bent interval 10 to 16 |
| Signed kernel and common-row saturation | Author proof; exact envelope exclusion | Two slack, feedback rank six forces common kernel dimension at most one |
| Exact flag graph and common polar parity | Author proof; exact envelope exclusion | Sixteen inputs, ten gates, bent output: feedback rank at most five |
| Hereditary quartic and spectral feedback rigidity | Author proof; exact exterior certificates | All hyperplanes preserve quartic nondivisibility; rank-three one-unit case forces aligned touched kernel |
| Spectral pair loss and primal normal form | Author proof; exact regression | Rank-three zero-present unit sector excluded by hereditary quartic factor |
| Rank-three shared flag cliques | Author proof; exact envelope census | Zero present requires a four-vertex even-parity space and kernel dimension two or three |
| Shared feedback support dimension | Author proof; exact regression | Rank-three zero-present sector excluded; leading essential dimension at most twice support plus rank |
| Affine support and common singleton polar conflict | Author proof; exact envelope census | Rank three at ten gates requires zero absent, support at least six, kernel dimension one or two |
| Exact joint quadratic boundary response | Author proof; protected executable replay | Class-wide hybrid saving for specified quadratic banks; general linear-AND SAT remains open |
| Local live-boundary elimination | Author proof; protected executable replay | Exact count and witness under local depth cuts; general SAT remains open |
| Explicit unrestricted single-target acquisition law | Open | Requires target-forced constraints on interacting feedback |

The first [exact regression](https://github.com/grandchallenge/MATHSOLVE/blob/e8096b79099f410aed7d2096c9e5367208b21823/research/SCC-001/replay.js) passed 720 transitions, 3,168 grade checks, 71,640 target checks and 720 capacity checks. The successor [syzygy replay](https://github.com/grandchallenge/MATHSOLVE/blob/ba8f4e6b587ab1ca4f01f0b63037d77ef09476f9/research/SCC-001/syzygy_replay.js) passed 722 transitions, 3,899 grade checks, 6,332 cross-relations, 70,836 module-linearity checks and 6,332 square-zero checks.

These are bounded exact truth-table regressions, not formal proofs of the universal propositions. The proofs are recorded separately. Specialist adjudication, Lean formalization, novelty audit and the unrestricted classical lower bound remain open.

### Read the mathematics, or contribute

Start with Plates I and II; reconstruct the four-variable histogram in Plate III by listing the sixteen square-free monomials. Then verify the identity in Plate V and test what changes if the extra variables in Plate VII cease to be independent. A contributor can replay the exact finite fixtures with Node.js, without installing third-party packages.

The canonical determinant benchmark now requires coupling lower-degree operand acquisition to the terminal cancellation within one actual history, rather than counting independently revealed continuations or controls. The raw minimal-generator count and constant one-gate bound on nonquadratic dimension are ruled out. A successful test must yield a proved bound covering every reachable state, or a precise counterexample to that bound. No empirical trend is a substitute.

!!! info "Research surface authority"
    **LIVE:** [SCC-001 tracker](https://github.com/grandchallenge/MATHSOLVE/issues/1309).

    **SOURCE:** [Graded promotion and capacity](https://github.com/grandchallenge/MATHSOLVE/blob/e8096b79099f410aed7d2096c9e5367208b21823/research/SCC-001/RESULT.md); [colon quotients and syzygy transport](https://github.com/grandchallenge/MATHSOLVE/blob/ba8f4e6b587ab1ca4f01f0b63037d77ef09476f9/research/SCC-001/SYZYGY_TRANSPORT.md). These are protected exploratory records, not MATHCERT certification.

    **VISUALS:** [Plate construction source](https://github.com/grandchallenge/MATH-PROGRAMME/blob/main/tools/render_scc_plates.py). Select a plate to open its full-size SVG. Every plate states its literal and schematic semantics in the adjacent caption and alternative text. The SVGs are deterministic illustrations, not evidence of a theorem.

    **CONTEXT:** [P versus NP from Above](pnp_above/index.md) and [A Mathematical Atlas of Computational Difficulty](https://github.com/grandchallenge/COMPUTATIONAL-DIFFICULTY-ATLAS).
