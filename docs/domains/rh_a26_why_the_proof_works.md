# The Riemann Hypothesis through arithmetic amplification

<p class="page-deck">A mathematical reading of the Alpöge–Claude proof, with the final GCL source and semantic assessment. Grand Challenge Labs · Mathematics Programme.</p>

**Assessment, 11 December 2026.** The original submission and both shortened editions have positive external formal verification records for classical RH and Dirichlet GRH. GCL has matched the headline statements to their intended mathematical meanings, reconstructed the principal mechanisms from stated theorem inputs, and found no consequential contradiction in the reviewed interfaces. This is a qualified source-semantic review, not a new proof or MATHCERT certificate. [Evidence and limitations](rh_a26_audit_explained.md#final-assessment) · [Protected dossier](https://github.com/grandchallenge/MATHFORGE/pull/735).

## What has been established?

The submitted theorem excludes zeros of the continued Dirichlet $L$-functions in $\Re s>1/2$, apart from the principal-character pole convention at $s=1$. The functional equation reflects zeros in the critical strip across the middle, so every zero there must lie on $\Re s=1/2$. This concerns every height and every Dirichlet character, not just primitive characters or a finite sample. It makes no assertion about arbitrary automorphic $L$-functions.

## The strategy: amplify a discrepancy

For the weighted remainder construction, fix a positive modulus $q$ divisible by $18480$ and a prime $d\equiv q/2-1\pmod q$. Write $\lambda(n)=\Lambda(n)(1-(n/d))$ when $n\equiv1\pmod q$, and zero otherwise; $(n/d)$ is the Legendre symbol and $\Lambda$ is the von Mangoldt function. The signed, smoothed remainder is

$$
R_q(x)=\sum_{n\le x}\lambda(n)(1/n-1/x)-\frac{\log x}{\varphi(q)}-c_q.
$$

Here $c_q$ is the fixed limiting constant for the given $d,q$. The proof seeks an upper bound on this remainder, not a direct computation of a zero. A chain of $m$ theta lifts makes the remainder enter a volume estimate with a multiplier $m$. The construction permits a comparison of the same family of forms at ordinary and prime-adic places. This is the sense in which we describe the mechanism as arithmetic amplification; it is an explanatory term, not a new GCL theorem.

## Divisibility becomes smallness

An integral object divisible by a large integer can be divided by it while remaining integral. For instance, $840/120=7$ is still an integer. In the proof the analogue is an arithmetic lattice of forms, with local valuation gains $g_p$ and controlled losses $e_p$. The scalar

$$
c_B=\prod_p p^{-\lfloor g_p-e_p\rfloor}
$$

cancels the usable divisibility gain in the ordinary size estimate. This does not mean every form remains integral at no cost: the index estimate accounts for the required sublattices. The factorial and period terms of the theta derivatives are matched by the choice of auxiliary level. At nonsplit primes, selected derivative couplings exploit the formal group; the actual construction makes $p=2$ split, so the negative-valuation inert argument is only used for $p>2$.

## Denominators constrain volume

A determinant measures the volume of independent directions. Over a discrete valuation ring, the valuation of the determinant of a full-rank integral square relation matrix equals the length of its cokernel, by Smith normal form. Selmer-group estimates bound the relevant arithmetic relations; the proof converts those bounds to denominator control for a projection. Twists are selected so that simultaneous estimates hold without multiplying the costs of every individual eigenvector. The product formula then gives a lower bound on volume after index correction. The actual Selmer, theta and Hecke constructions are substantive supplied formal inputs; the elementary determinant identity alone does not establish them.

## Enough directions survive

A collection of small vectors is useless if they all lie in the same direction. The proof controls mean-square overlap of translated spaces using discriminant-weighted orbital sums. Arithmetic complexity of common lattices suppresses large collections of competing terms. A trace estimate and greedy selection of translates convert that control into coverage: in a target of dimension $D$, at least $(1-4/b^2)D$ independent directions survive, for the source scale $b$. Crucially these are the very directions to which the short-form and index bounds apply.

## The decisive cancellation

Write $A$ for the shared main amount and $R$ for the aggregated remainder. Set $E=fa(\log b)^4$ and $I=10fa(\log b)^3\log(1+2b^2)$, where $f,a$ are positive source parameters. For the selected $n$ independent directions the comparison is

$$
D(A-3E)\le n(A-mR+E)+2DI.
$$

The full determinant lower bound requires the stronger coverage condition above. Since $A+E\ge0$, $n\le D$ and $n\ge D/2>0$, subtract the common main term and divide by $n$:

$$
mR\le8E+4I\le fa(\log b)^5.
$$

The last inequality holds on the admitted parameter range. There is no assumption that $R$ is nonnegative. This algebra exposes why all three mechanisms are necessary: short forms, enough independent directions, and the determinant lower bound.

## From the remainder to exclusion of zeros

The exact prime-sum identity gives

$$
R_q(x)\le \frac{\varphi(q)(\log b)^6}{m}+|R_q(x_1)|+\log b\,|R_1(x_1)|.
$$

The remote cutoff $x_1$ is so large that classical fixed-modulus prime estimates suffice there. For every sufficiently small positive $t$, admissible data for every sufficiently large integer $x$ have $m\ge\sqrt{x}$, $\log b\le2x^t$, and $\log x_1\ge x^{t/12}$. The errors at $x_1$ are at most $x^{-2}$ by unconditional estimates with sufficiently high inverse-log powers. Absorbing constants and the floor correction gives $R_q(x)\le x^{-1/2+\epsilon}$ eventually for every $\epsilon>0$ and each fixed eligible $d,q$.

The Laplace transform of $R_q(e^v)$ has poles determined by zeros of the $L$-functions. A quadratic twist is chosen, for a proposed off-line zero, so that twisted zeros cannot cancel the relevant pole. A one-sided Landau argument excludes the pole using nonnegative real-axis residues and the upper remainder bound. For an arbitrary original modulus, enlarge it to a multiple of $18480$; nonvanishing of the induced function, which is the original function times finitely many Euler factors, implies nonvanishing of the original. The functional equation then excludes the reflected zero. The proof needs no assumption of GRH in its remote prime estimates or twist selection.

## What the verification establishes

[MIT's original verification](https://math.mit.edu/~drew/grh/) and [shortened-edition verification](https://math.mit.edu/~drew/shortgrh/) (27 November 2026) report full comparator acceptance, including statement and axiom checks. All five headlines in each edition use only propositional extensionality, classical choice and quotient soundness. The shorter source preserves the same statement definitions. GCL independently measured archive hashes, reviewed semantic correspondence, performed a scoped original Lemma K replay, and reconstructed the principal mechanisms. Not every underlying geometric and arithmetic lemma was independently re-derived. We have not run a complete GCL headline replay or changed protected RH-001 status. See the [final audit](rh_a26_audit_explained.md#final-assessment).

## The transferable mathematical lesson

When an analytic error resists direct control, embed it in a structure whose transformations amplify the error and whose costs can be bounded independently. Preserve a common family, control interference between its directions, and force an inequality by comparing upper and lower arithmetic constraints. This suggests a research method, not a universal procedure for solving conjectures. The force comes from the exact constructions and estimates, not from amplification as a metaphor.

## Earlier original-source reading

The following plates and chapters preserve our original-route reconstruction. Their historical conditional obligations concern that route; they are not defects discovered in the externally checked shortened proof. They remain useful for understanding the geometry, arithmetic rank and original analytic window argument. The consolidated assessment above is the current GCL conclusion.

## Plate I. BOdd: distinguish the independent information

![Plate I: a replication filter eliminates higher scaling weights, leaving a bounded set of independent readings](../assets/rh-a26-why-1.svg)

Imagine measuring a structure before and after making several copies of it. Some measurements double when we double the structure; others quadruple or increase eightfold. Their different responses let us separate them without knowing every detail of the structure itself.

The argument uses two operations on arithmetic cycles: repeat the structure in blocks, or enlarge it by adding trivial blocks. A cycle records a relation that closes up; a boundary records one that can already be filled in, and therefore does not represent new homological information. By subtracting suitably scaled copies of the second operation from the first, the proof makes the higher-weight measurements disappear. In the degree-three example shown, a measurement with response 4 or 8 is multiplied by zero; the response 2 is multiplied by 12.

But eliminating measurements is not the same as eliminating independent structure. The decisive extra step establishes that the remaining measurements detect the filtered cycles: if all the remaining readings are zero, the cycle represents zero after passing to real homology. Otherwise a separating measurement would contradict the weight calculation.

For a totally complex number field, the surviving weight-one readings are indexed by the pairs of conjugate complex embeddings. Write their number as $r_2$. The number of independent directions in the filtered integral homology family is at most $r_2$ under the degree and stability hypotheses of BOdd. The result does not bound the size of every odd-degree homology group; finite torsion must still be counted.

**Why it matters:** arbitrarily complicated input can yield a family with only a controlled number of independent directions. This provides a numerical factor in the later count.

[Exact proof-spine trace](https://github.com/grandchallenge/MATHFORGE/pull/647) · [Original-source BOdd replay and axiom audit](https://github.com/grandchallenge/MATHFORGE/pull/648).

## Plate II. Lemma K: bound the number of possibilities

![Plate II: independent coordinates and finite factors lead to a uniform arithmetic growth bound](../assets/rh-a26-why-2.svg)

Suppose there are at most three independent readings, each taking one of ten values. There are at most a thousand possible triples. There could still be other information invisible to those readings, so we must also bound the number of objects giving each triple. This is the difference between counting readings and counting the actual objects.

The submitted proof uses BOdd in precisely this way. With $q$ a prime power, the free-rank contribution is at most $q^{r_2}$. Two finite torsion factors account for the additional possibilities in the evaluation and its fibers. Further class counts and descent estimates combine these bounds across the auxiliary number fields.

Three other foundations complete the accounting. Local finiteness limits the possible arithmetic data at each relevant prime. Local duality pairs complementary kinds of data. Global duality identifies how the local information fits together with global classes, including the classes that become invisible at every prescribed local test. It yields an exact length relation rather than a guess based on multiplying independent counts.

The result of the assembly is Lemma K. For its specified totally complex field $L$, prime, root-of-unity and twist conditions, the relevant second Galois cohomology group is finite and its logarithmic size is bounded by

$$
\log |H^2|\le (2D)^{(2En)^C}.
$$

Here $D$ is the magnitude of the field discriminant, $n$ is the field degree, $E$ is the positive twist parameter, and there exists a universal exponent $C$. The ceiling grows with these inputs, but its *form* is controlled uniformly. It is not a claim that the same fixed number bounds all fields.

**Why it matters:** the next part of the proof compares growth rates. Finiteness alone would be useless; a quantitative ceiling makes comparison possible.

[Local duality replay](https://github.com/grandchallenge/MATHFORGE/pull/643) · [Global duality replay](https://github.com/grandchallenge/MATHFORGE/pull/645) · [Conditional numerical assembly](https://github.com/grandchallenge/MATHFORGE/pull/640).

## Plate III. The window: make the estimates hold together

![Plate III: on a logarithmic scale, three exceptional orders each forbid an interval, leaving a common interval from four to eight](../assets/rh-a26-why-3.svg)

A bound that holds on Monday and another that holds on Tuesday need not help us establish a conclusion requiring both bounds on the same day. The mathematical version of this problem is finding an entire range of scales on which several arithmetic estimates hold at once.

The source identifies exceptional integer orders where its usual growth estimate is ineffective. Each such order creates an inconvenient range of scales: the order is too small to lie outside the calculation, but too large for a separate estimate to cover it. Lemma K supplies the quantitative control needed in the smaller-order estimate.

The plate depicts the exact illustrative example from our [interval-selection reconstruction](rh_a26_audit_explained.md#14-finding-one-interval-where-the-arithmetic-estimates-agree). Take scale $x=2^t$ and exceptional order $m=2^a$. Suppose the ordinary cutoff is $x^2$ and the alternative estimate handles orders at most $x$. The troublesome condition is $x<m\le x^2$, or equivalently $a/2\le t<a$.

For the three illustrative exponents 80, 20 and 2, the inconvenient intervals are [40,80), [10,20) and [1,2). The entire interval [4,8] avoids all three. Every exceptional order is either beyond the cutoff or small enough for the second estimate. The submitted argument bounds the combined exceptional sets and constructs a simultaneous interval in the actual arithmetic setting. This is not a search through candidate zeta zeros.

The selected scales support the subsequent counting and height estimates. The actual proof combines multiple counts, an abelian bound, height inequalities and vanishing statements into a joint theorem. It then constructs the required window for each primitive Dirichlet character. This final object, named VWin in the code, is a precise collection of analytic and arithmetic conditions, not simply the shaded interval in our example.

**Why it matters:** all estimates must fit together on the same scale, with sufficient margin for the analytic argument. An isolated bound does not establish nonvanishing.

[Conditional interval-selection reconstruction](https://github.com/grandchallenge/MATHFORGE/pull/613) · [Uniform arithmetic rank and window estimates](https://github.com/grandchallenge/MATHFORGE/pull/619) · [Actual downstream proof trace](https://github.com/grandchallenge/MATHFORGE/pull/647).

## Plate IV. Nonvanishing: exclude one side, then the other

![Plate IV: direct exclusion of zeros to the right of the middle line, and exclusion of their reflected counterparts on the left](../assets/rh-a26-why-4.svg)

A zero of a complex function is a point where its value is exactly zero. The submitted argument must prove that cancellation cannot produce a zero in an entire open half-plane, not just at selected points.

The window provides one of the inputs to this step. It is joined with identities relating theta integrals, comparisons between local and global data, and estimates of geometric volumes. A theta integral combines arithmetic data into an analytic expression; matching identities ensure the expressions used in different descriptions refer to the same mathematical quantity. The source also uses Green-function and definite-side conditions and a connected-family argument. Together these yield the nonvanishing theorem. The detailed mathematical reconstruction of these analytic bridges remains a GCL obligation; the source trace alone does not establish their independent correctness.

The conclusion in the submitted proof is that the continued Dirichlet L-function cannot vanish when the real part of its argument is strictly greater than one-half, apart from excluding the principal character's pole at one from the statement. The proof extends from primitive characters to all characters by controlling the omitted Euler factors.

The last move is symmetry. The functional equation relates values on opposite sides of the middle line (with the appropriate conjugate character). A nontrivial zero on the left would force a zero on the right, possibly for another character. The directly proved nonvanishing excludes that possibility. Only the middle line remains for nontrivial zeros. The zeta function is the modulus-one case.

The claim covers Dirichlet GRH, not every possible generalized Riemann hypothesis.

**Why it matters:** the central line is not found by fitting a pattern of observed zeros. It is what remains after a universal exclusion argument and the functional equation.

[Exact headline proof trace](https://github.com/grandchallenge/MATHFORGE/pull/647) · [Original external verification dossier](https://math.mit.edu/~drew/grh/).

<a id="inside-the-analytic-bridge-why-the-arithmetic-can-control-cancellation"></a>

## 1. The destination: turn arithmetic into linear algebra

### A two-vector problem that explains the strategy

Consider two unit vectors in a real inner-product space, the first $(1,0)$ and the second $(a,\sqrt{1-a^2})$, with $0\le a\le1$. Their Gram matrix records their inner products:

$$
G=\begin{pmatrix}1&a\\a&1\end{pmatrix}.
$$

Its eigenvalues are $1+a$ and $1-a$. When $a=1$ the vectors are identical, despite both having norm one. For $a=1/2$ the smallest eigenvalue is $1/2$; every linear combination has squared norm at least half the squared norm of its coefficient vector. The difference is control of overlap, not normalization alone.

For a linear map $P$ from a finite-dimensional coefficient space into a Hilbert space, its Gram operator is $G=P^*P$. It satisfies

$$
\langle x,Gx\rangle=\|Px\|^2.
$$

If we can write $G=I+E$, with $\|E\|\lt1$ in operator norm, then

$$
\|Px\|^2\ge(1-\|E\|)\|x\|^2.
$$

So no nonzero coefficient vector is sent to zero. This is a sufficient criterion for independence, not the full selected-family theorem. That theorem also needs an aggregate estimate on how much of the target is reached. A single unit vector in a ten-dimensional space has Gram matrix $I$ but reaches only one tenth of the space.

The submitted argument constructs automorphic vectors using arithmetic labels and local representation data. It must construct the vectors, compare their overlaps, and transfer collective control to an arithmetic growth bound. The next chapters supply these mechanisms; the last explains how the growth bound excludes zeros.

<a id="a-build-many-directions-without-losing-control-of-their-overlap"></a>

### Build many directions without losing control of their overlap

![Supporting plate A: deliberately separated labels and uniformly distributed frame energy](../assets/rh-a26-bridge-a.svg)

Suppose several maps send information into the same large space. Merely having many maps does not guarantee that they reach every direction. All of them might repeat the same information. We need both coverage and a bound on redundancy.

The source constructs labels as binary words. Distinct words have at least one differing position. Their parameters at that position are separated by a deliberately large amount $\Delta$. In the relevant local overlap expression, the contribution at that position is exactly

$$
\sqrt{\frac{d+1}{\Delta-d}}
\le \sqrt{\frac{14d}{5\Delta}},
\qquad \frac52\le d\le\frac{\Delta}{2}.
$$

The separation makes this factor small when $d$ is small relative to $\Delta$. The preceding positions introduce a controlled product, bounded by a constant times the square root of their number; later factors are at most one. This is a designed mechanism, not an assumption that random arithmetic objects happen to be orthogonal. Some special interactions vanish by symmetry: an operator intertwining inequivalent irreducible representations must be zero. The other interactions need quantitative counting and integral estimates.

For maps $A_i$ that already incorporate the source's positive normalization, into a space of dimension $D$, the positive operator $Q=\sum_i A_i A_i^*$ records the total energy placed in each direction. The deviation

$$
\eta_Q=\frac{D\mathrm{tr}(Q^2)}{(\mathrm{tr}Q)^2}-1
$$

is zero precisely when nonzero $Q$ is a scalar multiple of the identity. Under the source's diagonal and cross-overlap bounds, it is small. Write $R$ for the sum of the source dimensions $d_i$. Assume $R>0$, positive trace, and the aggregate diagonal-defect bound $\sum_i\|A_i^*A_i-I\|_{\mathrm{HS}}^2\le eR$. Restrict each source to a subspace, with total discarded codimension at most $pR$. Then the fraction of the target left uncovered is at most $\eta+4p+4\sqrt e$ (where $\eta_Q\le\eta$, $0\le e\le 1/4$). This follows from Cauchy–Schwarz applied to the trace on the missing subspace. It controls lost information, not just individual matrix entries.

There is also an exact dimension cost for imposing sum-zero conditions. Each free orbit of a product of $f$ groups of order $T-1$ loses the constant direction in every coordinate. The retained proportion is $((T-2)/(T-1))^f$. This identity holds once the free-action representation has been established. The arithmetic freeness and actual local overlap estimates are separate obligations.

**Why it matters:** the proof needs a precise collective comparison with uniform coverage. A crude bounded-overlap estimate does not suffice.

[Frame compression and missing dimensions](https://github.com/grandchallenge/MATHFORGE/pull/652) · [Rank and overlap normalization](https://github.com/grandchallenge/MATHFORGE/pull/653) · [Separated parameters and error assembly](https://github.com/grandchallenge/MATHFORGE/pull/654).


## 2. Construct a local vector with the right symmetry and decay

### What a coefficient can tell us

If a group acts unitarily by operators $\sigma(g)$, a matrix coefficient is a function $g\mapsto\langle v,\sigma(g)w\rangle$. It translates information about vectors into an ordinary function on a group. A Bessel function is a vector-valued analogue adapted to a smaller subgroup: moving the argument by a subgroup element changes the value by a specified representation and scalar phase. This symmetry will let us glue local functions into an arithmetic object.

Why insist on a coefficient of the actual representation? An explicit decaying function could have the wrong transformation law, and a genuine coefficient could have insufficient decay. Nor does decay imply nonvanishing. We must establish all three properties for the same object. The following stages handle decay and identification, nonvanishing, and uniqueness. The formulas are the source's large-gap construction, not claims about all representations.

### Decay and representation identification

<a id="b-continued-why-a-representation-weight-gap-produces-decay"></a>

#### Why a representation-weight gap produces decay

The next step explains why the weighted integral required by the folding argument can be finite. For a self-adjoint noncompact Lie-algebra matrix $Y=U\mathrm{diag}(y_j)U^*$, Cauchy–Binet expresses each leading minor of its exponential as an average:

$$
\det((e^Y)_{[m]})=\sum_{|I|=m}p_I e^{L_I},
\qquad p_I=|\det U_{[m],I}|^2,\qquad L_I=\sum_{j\in I}y_j .
$$

The weights sum to one. This finite probability distribution has mean zero, and its variance is the squared matrix-entry mass crossing the cut between the first $m$ coordinates and the rest. For $s=\|Y\|_F>0$ and smaller signature dimension $q_0>0$, every $|L_I|\le\sqrt{2q_0}s$. Rescaling to a bounded interval, a quadratic lower estimate for the exponential gives a lower bound for the logarithm of each minor in terms of that variance. The weight differences telescope across the cuts; the cross-sign weight gap $h$ then gives

$$
\Phi_M(e^Y)\le
\exp\left[-\frac h8\min\left(s^2,\frac{s}{\sqrt{2q_0}}\right)\right].
$$

Here $\Phi_M$ is the scalar product of principal minors with negative weight-difference exponents. Positive compact averaging preserves the bound in operator norm, without a dimension loss. A separate Haar-volume estimate bounds the matrix-norm ball by $C R^{2nq_0}$. Thus the matrix coefficient, multiplied by the operator norm to power $N$, is integrable when

$$
h>8\sqrt{2q_0}(N+2nq_0),
$$

conditional on identifying the constructed operator with the actual lowest-K-type coefficient. The source's stipulated gap exceeds this threshold.

The intuition is that a large weight gap suppresses growth faster than the group can supply new volume. Nonnegative unfolding transfers the weighted coefficient integral to a Bessel packet. Its nonzero finite squared norm, however, also requires the genuine nonvanishing and chart inputs. Compact reproduction, multiplicity one and arithmetic sections transfer the estimate to the folding datum. None follows merely from the determinant inequality.

[Weighted decay and folding reconstruction](https://github.com/grandchallenge/MATHFORGE/pull/664) records the conventional derivations and their exact remaining premises. This is conditional analytic progress, not independent closure of all the Bessel hypotheses.


<a id="b-continued-why-the-full-casimir-has-the-required-value"></a>

#### Why the full Casimir has the required value

To identify the explicit decaying function with the actual representation, we need rigidity of its lowest compact type. One input is a particular full Casimir scalar. The source establishes that value independently, rather than assuming it in the rigidity proof.

A lower-root shift of the lowest compact weight would strictly decrease its Vogan norm, contradicting the definition of the lowest type. To exploit this exclusion, the source adds a finite exterior-algebra factor. Its creation and annihilation operators obey the canonical anticommutation relations. A wedge of the negative-weight physical modes minimizes the pairing of the spin weight with the decreasing parameter $\lambda$. Compact highest-weight duality constructs a nonzero tensor highest vector $x$ of weight $\mu=\lambda-\rho_C+\rho_H$, where $\rho_H$ is the half sum of the roots oriented from the positive-sign block to the negative-sign block.

The two Dirac operators $d,d'$ move between exterior degrees and shift the material positive-block central weight by minus or plus one. If either output were nonzero, an extremal exterior coefficient would give a compact highest vector in the first derivative layer. Its weight would have to be the original lowest weight, an upward noncompact root shift, or a downward root shift. The central-weight change rules out the original weight; minimality of the exterior weight rules out the upward shift; Vogan minimality rules out the downward shift. Therefore $dx=d'x=0$.

The anticommutation relations and the matrix-unit brackets give the exact identity

$$
2(d+d')^2=-C+C_K(B)-2\sum_a(\rho_H)_aB_{aa}.
$$

Here $B$ is the diagonal compact action on the tensor, $C$ is the material full Casimir, and $C_K$ is the compact Casimir. Evaluating on $x$ forces

$$
C x=(\|\lambda\|^2-\|\rho\|^2)x,
$$

where $C$ acts on the material factor. A nonzero material coefficient inherits this scalar; centrality and compact irreducibility extend it to the lowest type. Analytic closure and symmetry then extend it to the smooth representation domain.

[The Fock–Dirac reconstruction](https://github.com/grandchallenge/MATHFORGE/pull/668) supplies this previously retained premise on the actual discrete-series side, using standard finite-dimensional compact highest-weight theory and the smooth datum. The constructed function's own differential Casimir identity and the pointwise-to-smooth $L^2$ bridge are the next two steps.


<a id="b-continued-why-the-constructed-function-has-the-same-casimir"></a>

#### Why the constructed function has the same Casimir

The remaining coefficient-identification premise is the differential Casimir of the constructed function itself. The source starts with the leading principal minors $\Delta_r$ and the integral weight $\mu=\lambda+\rho$:

$$
\Phi_\mu(z)=\prod_{r=1}^n\Delta_r(z)^{-(\mu_r-\mu_{r+1})},
\qquad \mu_{n+1}=0.
$$

Lower triangular row operations preserve the off-diagonal minor factors, and diagonal row scaling differentiates with weight $-\mu$. The quadratic Casimir of this holomorphic function therefore has scalar

$$
\sum_a\mu_a^2+\sum_{b<a}(\mu_a-\mu_b)
=\|\lambda\|^2-\|\rho\|^2.
$$

The compact average preserves this identity because conjugation preserves the trace-dual matrix-unit tensor that defines the Casimir. Compactness justifies differentiation under the integral on a neighborhood where every principal minor remains nonzero.

The more delicate step is to extend the compact average from positive Hermitian matrices to the local formula on the indefinite unitary group. The scalar triangular derivative and the derivative of the compact highest-weight projection differ by a compact-root correction. Integration by parts on the compact group cancels that correction because $\mu-\Lambda=2\rho_C$. The resulting left and right compact differential identities extend holomorphically to a complex neighborhood of the positive cone. Integrating a short compact exponential path then gives the actual local formula

$$
\Psi_M(g)=\tau(k_0)S(g^{-1}k_0),
$$

where $S$ is the holomorphic compact average and $k_0$ is fixed in this neighborhood. A right derivative on the group becomes a negative left derivative on the holomorphic argument; two such signs cancel in the quadratic Casimir. Thus

$$
\mathcal C\Psi_M=(\|\lambda\|^2-\|\rho\|^2)\Psi_M.
$$

Normalization at the identity follows from Schur averaging. Bi-compact equivariance follows from polar decomposition. In the actual large-gap regime, decay supplies square integrability. The next steps show that the differentiated vectors belong to the regular representation and that rigidity identifies the normalized coefficient $j^*\sigma(g)j=\Psi_M(g)$. Together these steps complete the conventional coefficient-identification chain under standard compact representation theory and the actual parameter inequalities; it is not a new kernel replay, proof of the sharp general Haar threshold, or proof that the Bessel projection is nonzero. [Differential Casimir reconstruction](https://github.com/grandchallenge/MATHFORGE/pull/672).


<a id="b-continued-why-pointwise-derivatives-are-genuine-hilbert-space-derivatives"></a>

#### Why pointwise derivatives are genuine Hilbert-space derivatives

The regular representation acts on square-integrable functions. It is not sufficient that a scalar function is smooth pointwise; every differentiated function must have the required integrability and the orbit map must be differentiable in the Hilbert norm.

The source uses the logarithmic radius $h(g)=\log\|g\|_F^2$, whose directional derivative along $g\exp(tX)$ has absolute value at most $2\|X\|_F$. Smooth cutoffs in this radius have compact support and controlled derivatives. Integration by parts is therefore justified before global derivative integrability is established.

The crucial second-order operator is the signed Casimir difference $T=2C_K-C$, not the indefinite full Casimir alone. With weight $w=e^{2ah}$ for $a\ge0$, the cutoff energy argument gives

$$
\sum_{ij}\|E_{ij}u\|_w^2\le A\|u\|_w^2+\|Tu\|_w^2
$$

with a finite constant independent of cutoff radius. Monotone convergence proves this inequality on the entire group. The full Casimir commutes with derivative words, while compact derivatives preserve their length filtration. Thus $T$ preserves each finite derivative layer. Induction proves that every derivative word is square-integrable, without assuming the integrability of the next layer.

For the resulting regular representation vector, the scalar fundamental theorem of calculus along a translated curve becomes a Hilbert-valued integral, justified by square integrability and Fubini. Strong continuity then identifies its norm derivative with the class of the corresponding scalar derivative. Repeating the argument in smooth local group coordinates establishes genuine smoothness of the regular representation orbit.

[The smooth L² reconstruction](https://github.com/grandchallenge/MATHFORGE/pull/670) establishes this analytic bridge under the finite compact-type and Casimir eigenfunction hypotheses. For the constructed function $\Psi_M$, the differential Casimir identity above supplies this eigenfunction hypothesis. Integrability alone would not supply it.


<a id="b-continued-why-new-derivative-layers-have-higher-casimir-energy"></a>

#### Why new derivative layers have higher Casimir energy

The rigidity argument in the next section requires more than a qualitative gap. At each noncompact derivative slot, the source introduces a self-adjoint cross-operator $X_i$ coupling the matrix-unit action to the original compact type. On one slot, its eigenvalues have the exact alternative

$$
\theta\ge h-n+1
\quad\text{or}\quad
\theta\le-h-1.
$$

Here $h>npq+1$ is the prescribed cross-sign weight gap and $n=p+q$. The formula comes from expanding the compact Casimir and comparing the highest weight of the original representation with the weight shifted by one noncompact root.

The negative modes have a lower-root highest weight. A signed full-Casimir identity rules out that weight at the stipulated eigenvalue. Their one-slot contraction therefore vanishes. Moving such a slot through a longer derivative word changes the word only by commutators, which belong to an earlier derivative layer. Consequently a tensor representing a genuinely new orthogonal layer has no negative component in any slot.

The compact Casimir of this tensor is the sum of a nonnegative factor term, the original compact Casimir and twice the sum of the cross-operators. Each positive slot contributes at least $h-n+1$ per unit squared norm. This gives

$$
c_K(\mu)-c_K(\Lambda)\ge 2m(h-n+1).
$$

This explains why the original lowest compact type cannot recur at positive derivative degree. The upper Casimir bound from the same filtration also supplies the derivative-growth majorant needed for the analytic-vector Taylor series.

[Bochner reconstruction](https://github.com/grandchallenge/MATHFORGE/pull/667) establishes these conventional implications under the given full-Casimir scalar and smooth datum hypotheses. The preceding steps give these inputs in the stipulated large-gap setting; independent certification is a separate question.


<a id="b-continued-why-the-decaying-function-is-the-actual-coefficient"></a>

#### Why the decaying function is the actual coefficient

The determinant calculation constructs an operator-valued function $\Psi_M$; the arithmetic proof needs a coefficient of a genuine representation. The source bridges them by embedding the compact lowest-K-type space into the right regular representation on $L^2(G)$:

$$
(Jv)(x)=\langle u,\Psi_M(x)v\rangle .
$$

Here $u$ is fixed and nonzero. Compact equivariance makes $J$ intertwine the compact group action. Continuity, Haar positivity and $\Psi_M(1)=I$ show $J$ is nonzero. Schur's lemma gives $J^*J=bI$ with $b>0$.

The crucial rigidity input is a compact Casimir gap. Applying $m$ noncompact derivatives produces finite-dimensional layers; a highest vector in the new orthogonal layer has compact Casimir at least $c_K(\Lambda)+2m(h-n+1)$, with $\Lambda$ the lowest weight and $h-n+1>0$. Therefore the generated space contains no new highest vector of weight $\Lambda$. An analytic-vector estimate permits passage from these finite layers to the closed representation space.

Orthogonally project a translated vector $R(g)Jv$ onto the original compact-type space, writing the projection as $Jq$. The source averages the orthogonal remainder against a compact matrix coefficient. Rigidity forces this average to vanish. It has a continuous representative, so evaluation at the identity and compact Schur orthogonality force $q=\Psi_M(g)v$. Thus $J^*R(g)J=b\Psi_M(g)$.

In a direct sum of two representations with the same lowest compact type and Casimir value, the diagonal and anti-diagonal compact data are orthogonal. The same rigidity propagates that orthogonality to every translate. Their orbit Gram matrices agree, so the orbit-span map extends to a unitary equivalence $U$. Normalizing $j=b^{-1/2}UJ$ gives

$$
j^*\sigma(g)j=\Psi_M(g).
$$

This identifies the exact coefficient whose decay the preceding argument estimates. The preceding derivations give the Bochner layer bound, Casimir/Fock identity and smooth-vector estimates in the stated setting, using standard compact highest-weight theory. This is conventional reconstruction, not a new independent replay. [Coefficient identification audit](https://github.com/grandchallenge/MATHFORGE/pull/665).


### From a coefficient to a nonzero Bessel function

A period is an integral of a coefficient against a subgroup character. Oscillation can erase a nonzero coefficient: the integral of $e^{it}$ over a full circle is zero, whereas multiplying by $e^{-it}$ before integrating yields the circle's positive length. The Gaussian argument matches the character phase to the coefficient before taking a limit; the shift argument carries nonvanishing to the desired parameter. A reference witness is not yet the actual arithmetic function.

<a id="b-continued-why-the-gaussian-seed-cannot-vanish"></a>

#### Why the Gaussian seed cannot vanish

The [Bessel seed reconstruction](https://github.com/grandchallenge/MATHFORGE/pull/677) now connects the normalized coefficient to a nonzero integral. The lowest weights vary as $\Lambda_t=td+\Lambda_0$. A special Cayley frame is built from Lagrange interpolation; its signed moment identities match the phase of the unipotent character to the infinitesimal coefficient phase. This is why the conjugate character cancels the leading oscillation.

The nilpotent exponential chart has a triangular polynomial multiplication law with Jacobian one. The preceding coefficient decay gives a uniform integrable majorant after scaling the Lie coordinates by $t^{-1/2}$. The signed Casimir bounds keep the lowering directions uniformly bounded; the centered infinitesimal action grows at most as $\sqrt t$. An integrating-factor argument for the coefficient ODE then gives the phase-corrected limit $f_t(Y/\sqrt t)\to e^{-B(Y,Y)}$.

$$
t^{\dim E/2}\int_E f_t(Y)\,dY\longrightarrow\int_E e^{-B(Y,Y)}\,dY\ne0.
$$

The real part of the quadratic form $B$ is strictly positive away from zero, forced by the same uniform majorant. Whitening this real part and diagonalizing the imaginary part reduce the limiting integral to a product of nonzero one-dimensional complex Gaussian integrals. Compact Schur orthogonality turns this scalar nonvanishing into the required vector-integral witness for every sufficiently large integer $t$.

The interlacing walk from this seed to the arithmetic parameter preserves the cross-sign gaps and avoids the forbidden half-integer midpoints. However, nonvanishing survives that walk only if the actual Capelli unit-shift implications hold. First establish the algebraic constraint on the shifted lowest type, then explain why the Capelli cofactor produces a nonzero witness in that type.


<a id="b-continued-why-the-shifted-lowest-type-is-forced"></a>

#### Why the shifted lowest type is forced

Before proving the shift mechanism, the [K-type reconstruction](https://github.com/grandchallenge/MATHFORGE/pull/686) discharges the remaining four shift premises. A Casimir eigenvalue by itself is not enough to distinguish representations: different weight vectors can have the same squared length. We need both an algebraic direction constraint and a length constraint.

The holomorphic scalar model starts with a vector annihilated by all lower-triangular generators. Tensoring with the standard representation gives a descending flag, with one distinct Euler eigenvalue at each step. In its selected eigenspace every weight is obtained from the shifted starting weight by adding positive roots; the starting weight space has dimension at most one. A compact-equivariant free-word construction transfers this restriction to the material representation. The key is not that one scalar evaluation is injective, but that vanishing on a compact-stable subspace forces all differentiated matrix coefficients to vanish by the compact averaging formula. Signed reversal of the indices gives the dual shift.

Every nonzero unitary image of the selected tensor contains a compact highest type. A polynomial spectral projection shows that the search can start from the finite tensor of the original lowest type. Among types with bounded weight prefix sums, choose one of minimum nonnegative root height. A negative first-layer component would give another highest type of strictly smaller height, contradicting minimality. Hence the negative first-layer sector vanishes. The earlier Fock-Dirac argument now fixes its Casimir without assuming it is already the desired lowest type.

Let the intended shifted parameter be $\lambda^*=\lambda\pm e_s$. The cone constraint writes the candidate as $\ell=\lambda^*+\beta$, with $\beta$ a nonnegative integral sum of positive roots. Both Casimirs agree, so

$$
0=2\langle\lambda^*,\beta\rangle+\|\beta\|^2.
$$

Strict decreasing order makes the first term nonnegative. Consequently $\beta=0$. The desired shifted type exists in every nonzero intertwining image, and its source highest line is unique. This is what makes the Capelli quotient-survival argument in the next section work. A weight constraint and a scalar constraint together force the desired representation type.


<a id="b-continued-why-capelli-cofactors-preserve-nonvanishing"></a>

#### Why Capelli cofactors preserve nonvanishing

A nonzero Gaussian seed is not enough: a representation with an adjacent parameter could have zero Bessel period. The [Capelli reconstruction](https://github.com/grandchallenge/MATHFORGE/pull/680) supplies the actual unit-shift mechanism.

The quantum determinant has diagonal offsets that correct for the noncommuting Lie generators. On the generated material representation its scalar is

$$
\mathcal C_\lambda(\omega)=\prod_i(\omega+\lambda_i-(n-1)/2).
$$

At the root associated with coordinate s, the quantum cofactors select the standard or dual tensor Euler eigenspace with shifted Casimir. In the Bessel frame, expansion of the complementary minor eliminates the noncompact chain, leaving the compact quantum determinant. Its scalar is, up to nonzero frame factors,

$$
\prod_j(u_j-\lambda_s\mp1/2).
$$

This is exactly what the interlacing walk keeps away from zero. The selected tensor therefore has nonzero period. The period-null space is Lie-invariant, and the source's shifted highest-line and quotient-highest-type lemmas ensure the shifted lowest type survives this null space. A square-integrable reproducing identity then recovers a nonzero period of a translated shifted reference coefficient.

The analytic estimates are essential. The polynomial logarithm bounds nilpotent Haar sublevels, and a compactly supported kernel fixing the lowest compact type transfers differentiation to the kernel without sacrificing decay. These bounds justify differentiation and the final Fubini interchange. Both shift implications are thus reconstructed relative to the source K-type lemmas and the earlier rigidity results. The walk now reaches BesselNZ at the target parameter in this scope. The preceding highest-weight argument supplies the K-type premises. The next step is geometric transport to the actual Bessel data.


<a id="b-continued-why-the-witness-survives-a-change-of-bessel-data"></a>

#### Why the witness survives a change of Bessel data

The [actual-data transport reconstruction](https://github.com/grandchallenge/MATHFORGE/pull/683) removes the restriction to one specially chosen witness. Imagine the original Gaussian construction as a coordinate system in which nonvanishing can be demonstrated. The actual arithmetic problem may use a different frame, a different nonzero character and different Haar normalizations. We must show that these changes cannot erase the witness.

A Hermitian rank-one isometry first takes the negative direction to a positive multiple of the target negative direction. A diagonal scaling of the paired isotropic directions then matches every character coefficient, including its complex phase. The recursion is explicit: if $s=\sqrt{T_z/T_{z'}}$, set

$$
\delta_r=s,\qquad \delta_j=\delta_{j+1}c_j/c'_j.
$$

Opposite isotropic directions are scaled by reciprocal conjugates, preserving the Hermitian form. The stabilizers are conjugate and the unipotent subgroup is preserved. The compact representation is transported by a unitary intertwiner U. Changing variables in the absolutely convergent period gives

$$
A'(U\xi;ax_0,ax)=\kappa U A(\xi;x_0,x),\qquad \kappa>0.
$$

The positive constant is the reciprocal product of the two Haar normalization factors. Changing the Cayley map and the realization of the lowest compact type also preserves the witness. A nonzero vector in an irreducible compact type spans the whole type under compact translates. If all diagonal periods for that vector vanished, bi-compact covariance and sesquilinearity would force every pair of coefficient vectors to give zero. This contradicts the witness.

Finally the previous rigidity and normalized coefficient identity apply to the actual discrete series at the arithmetic parameter. The GapBig inequality supplies all the required gap margins. Evaluation of the actual operator-valued integral on a suitable compact test vector gives the nonzero transported period, so the operator itself is nonzero. This establishes the source BesselNVG conclusion with the K-type premises discharged above. It is not an assertion of gap-free nonvanishing or of certification of RH.


<a id="b-continued-why-the-nonzero-bessel-packet-has-finite-mass"></a>

#### Why the nonzero Bessel packet has finite mass

The [packet reconstruction](https://github.com/grandchallenge/MATHFORGE/pull/688) answers a different question from nonvanishing: does the nonzero local function have finite mass, and can its defining integral be safely interchanged with reproducing kernels?

The nilpotent subgroup has an explicit block chart. In a paired basis the free coordinates are the strictly upper entries of a unitriangular block A, a rectangular block B, and a skew-Hermitian block K. Unitarity forces every other block. The inverse chart recovers K from the skew part of the product of two matrix blocks. Its coordinates therefore grow at most quadratically in the operator norm, not with the degree of a matrix logarithm.

Left multiplication acts as successive translations of these coordinates, with earlier coordinates determining each translation. Its real Jacobian is one, so ordinary coordinate volume gives Haar measure up to a positive constant. If the real dimension is d and the prescribed exponent is $N_H=4n^2\sqrt{2(r+1)}$, the inverse bound is

$$
1+\|\Phi^{-1}(m)\|_\infty\le(r+2)\|m\|^2.
$$

Since $N_H/2>d$, the inverse power of the matrix norm is integrable. The coarser logarithmic coordinates used earlier would not alone suffice at this exponent.

A compact kernel reproducing the lowest-type vector turns its weighted coefficient integral into a pointwise inverse-power bound. The absolute Bessel integral consequently grows at most like $\|x\|^{N_H}$. The same estimate is locally uniform, so dominated convergence gives continuity. A change of variables gives the required unitary equivariance.

Unfolding on the subgroup quotient gives finite weighted first moment and finite squared norm. Nonvanishing gives a neighborhood of positive norm, so the squared norm is also strictly positive:

$$
0<\int_{S\backslash G}\|A(x)\|^2\,d\nu(x)<\infty.
$$

The packet can therefore be normalized. The absolute bound controls the joint integrand before the subgroup and reproducing-kernel integrals are exchanged. Both the compact reproducer and the formal-degree coefficient kernel reproduce the normalized packet. This establishes the local packet construction under the source's quotient-measure and representation hypotheses.

It remains to identify the given local automorphic function with a Bessel map and then transfer the weighted bounds across places. A normalized reference packet is not by itself the required global arithmetic estimate.


### Why existence is not uniqueness

An equation such as $P^2=P$ says that $P$ is a projection, not that its range is one-dimensional. The orthogonal projection of three-dimensional space onto a plane has infinitely many unit vectors in its range. To transfer estimates from a reference Bessel function to the given function, the source must prove that its reproduced equivariant space has dimension one. The kernel argument below establishes that extra restriction.

<a id="b-continued-why-the-given-bessel-function-belongs-to-the-representation"></a>

#### Why the given Bessel function belongs to the representation

The [projector reconstruction](https://github.com/grandchallenge/MATHFORGE/pull/691) identifies the given local function, rather than only constructing a reference packet. It uses a shorter argument than the original infinitesimal-decay route.

Let w be a unit vector of the lowest compact type of the discrete-series representation sigma. Its formal-degree kernel is

$$
P(g)=d_\sigma\overline{\langle w,\sigma(g)w\rangle}.
$$

This kernel is absolutely integrable in the actual large-gap regime. Schur orthogonality implies the convolution identity

$$
P*\delta_t*P=\langle w,\sigma(t)w\rangle P.
$$

Here the point mass at t represents translation by t. The convolution operator is a projection. It selects the lowest-vector line in each copy of the representation, not necessarily a single line in the entire quotient space. That distinction is the multiplicity question.

The given square-integrable function W is already reproduced by P. Its translates therefore have the same Gram matrix as the translates of w, up to the factor $\|W\|_2^2$. Matching these two sets of translates extends to a bounded representation embedding. Local Sobolev estimates make evaluation at a point legitimate on smooth vectors of that embedding, even though evaluation is not continuous on arbitrary square-integrable functions. This gives a Bessel map B with

$$
W(x)=B(\sigma(x)w).
$$

The normalized reference packet has the same kind of Bessel map. If the two maps are proportional by the source multiplicity-one theorem, the given function inherits the reference packet's weighted integrability and compact reproducing kernel. The finite product over real places then inherits the global weighted estimate through the quotient product formula.

This identification does not itself prove multiplicity one. The next sections reconstruct that additional result for the actual reproduced space. The arithmetic counting and section estimates are also separate.


<a id="b-continued-why-multiplicity-one-is-a-rank-one-problem"></a>

#### Why multiplicity one is a rank-one problem

The [kernel and symmetry reconstruction](https://github.com/grandchallenge/MATHFORGE/pull/692) reduces uniqueness for the actual reproduced square-integrable functions to a concrete Gram kernel. Let S be the Bessel subgroup, rho its unitary action on the target space, and d the formal degree for the chosen Haar measure. The period kernel is

$$
K(x,y)=d\int_S\langle\sigma(y)w,\sigma(sx)w\rangle
\rho(s)^*\,ds.
$$

The established decay and quadratic subgroup chart make this integral absolutely convergent, locally uniformly in x and y. For a reproduced function W, unfolding its reproduction identity gives

$$
\langle K(\cdot,x)\eta,W\rangle_{L^2}
=\langle\eta,W(x)\rangle.
$$

Thus the scalar matrix coefficients of K are inner products of actual quotient-space vectors. They form a positive Gram matrix. If all its two-by-two minors vanish, every column is proportional to a single nonzero column by equality in Cauchy-Schwarz. Evaluation against the columns then forces every reproduced function to be a multiple of the reference packet.

The remaining rank identity is approached through the source's regular-cell symmetry. In a frame adapted to the negative vector, complex conjugation followed by inversion reverses the group product and preserves the normalized simple-root character. A regular cell has a representative fixed by this anti-involution. The operator orbital integral need not itself be scalar: a compact conjugator fixing the designated direction permits a trace argument proving invariance of the entire operator. Schur orthogonality then gives the required separability of period coefficients **provided** the regularized and unregularized orbital pairings agree.

That limiting comparison is the remaining obstruction. Positivity and symmetry alone do not imply rank one. The audit now isolates the tail-integral majorants, regularized averaging and normalization identities required to complete this implication.


#### Why the regularized integral has the right value

The [regularization reconstruction (Forge #696)](https://github.com/grandchallenge/MATHFORGE/pull/696) explains how to compare the orbital norm with the group pairing without interchanging divergent integrals.

First introduce a compact dilation average. Two integrations by parts in each dilation variable replace the oscillating phase by an absolutely integrable expression, provided the specified flag-volume majorant is integrable. Averaging over character parameters then gives the same result as the unfolded orbital norm. Fatou's lemma bounds the norm at every positive parameter, not just almost everywhere. Dilation continuity of the coefficient functions removes the remaining exceptional parameter set.

$$
\beta_\tau(F,F')=\beta_{\infty,\tau}(F,F').
$$

This is an equality under the stated majorant and measure-normalization premises. The proof reconstructs the scalar tail bounds and the flag-translation identities needed to assemble the majorant. The remaining task is to connect those scalar bounds to the exact group and unipotent flag minors by the source's one-step geometric recursions. The rank-one Bessel conclusion requires the following geometric and measure-normalization steps.


#### How flag volumes supply the missing integrability

A flag is a nested sequence of subspaces. Its successive volumes record how a group element stretches or contracts increasingly large collections of directions. The inverse volumes are useful because they control translated matrix coefficients, but they can become singular. The problem is to establish that their singularities are integrable, rather than assume it.

[Forge #700](https://github.com/grandchallenge/MATHFORGE/pull/700) supplies the exact connection. In the Heisenberg coordinates of one removed isotropic pair, each squared prefix volume is

$$
\Delta_\ell^2=L_\ell R_\ell+|B_\ell|^2.
$$

The terms on the right involve only scalar sums and a complex coordinate. The coordinate change preserves Lebesgue measure. Thus each step of the matrix-group calculation really does reduce to the scalar integrals proved earlier, with no unaccounted Jacobian. Both the whole-group and unipotent-subgroup integrability inductions close, and the resulting common flag-volume majorant supplies the required XiExists statement.

One further distinction matters: the one-step integration over a null vector and its stabilizer is now reconstructed, but the final two-sided Bessel-cell measure still needs its own proof. That is the remaining normalization obligation before applying the rank-one criterion.


#### Why the Bessel function is now unique in the space we need

[Forge #702](https://github.com/grandchallenge/MATHFORGE/pull/702) closes the remaining measure-normalization premise and applies the rank-one argument to the actual reproduced square-integrable functions.

A useful distinction is between constructing one function and proving that every admissible function is proportional to it. The earlier packet construction established existence. The subsequent integrability and regularization work is what permits us to establish uniqueness.

The measure of the regular cell, for outer coordinates $c_a$ and middle coordinate $\zeta$, has density

$$
b(c,\zeta)=
\prod_{a=0}^{r-1}|c_a|^{2(2(r-a)+k-1)}
 (|\zeta|^2-TT')^{k-1}.
$$

Here the outer coordinates come from successive isotropic pairs, while the last factor comes from the negative hyperboloid in the middle group. The compact parameters describe spheres; they are redundant by a common stabilizer, whose effect is handled by Haar integration. The density is valid with one fixed positive normalization, independent of the functions being integrated.

This lets us compare the regularized orbital pairing with an ordinary coefficient pairing. A symmetry of the regular cell and Schur orthogonality force every two-by-two minor of the period kernel to vanish. A nonzero positive kernel with this property spans one line. Thus every continuous equivariant square-integrable function reproduced by the actual formal-degree kernel lies in that line.

The important practical consequence is that the given local Bessel function inherits the weighted decay of the explicitly constructed packet. We no longer need to assume uniqueness for this transfer. The arithmetic estimates controlling the global sections remain separate obligations; this is not a proof of the Riemann Hypothesis or a general theorem about arbitrary smooth Bessel maps.


<a id="b-continued-why-the-local-integrals-share-the-same-normalization"></a>

#### Why the local integrals share the same normalization

A representation lets a group act on a space of vectors. A Bessel map extracts a particular kind of coefficient from those vectors; its transformation rule records how the coefficient responds to the local symmetry group. Before normalizing such a coefficient, one must know it is genuinely nonzero.

The source selects a smooth vector $v$ with $Bv\ne0$ from a positive quotient integral. It then approximates $v$ by a vector $a$ whose orbit under the maximal compact group spans a finite-dimensional space (a vector of finite K-type). The relevant approximation is in a differential seminorm $P$, not merely in the Hilbert norm. If $\|Bx\|\le C P(x)$ on smooth vectors, choose $P(v-a)<\|Bv\|/(|C|+1)$. Then $\|Bv-Ba\|<\|Bv\|$, so $Ba$ cannot vanish. Normalization now becomes legitimate. This particular argument uses positivity and smooth density hypotheses; the nonvanishing and uniqueness constructions above address the required witness in the stated setting.

A second ingredient is uniqueness. If two maps with the same Bessel transformation rule have a nontrivial linear relation $\alpha B+\beta l=0$ and $l$ is nonzero, then $\alpha\ne0$ and $B=-(\beta/\alpha)l$. The source obtains this multiplicity-one relation from its gapped representation estimates. The resulting scalar relating the two local integrals is nonzero and can be cancelled in their prescribed normalization. This does not say the entire representation is one-dimensional.

The arithmetic pairing between two flag frames $F,G$ is especially rigid. Its cross-Gram matrix $Z=F^*JG$ (where $J$ is the ambient Hermitian form) has one nonzero entry per row and column, reversing the order within each consecutive block. An allowed stabilizer transformation on the second frame is block upper-unitriangular: its diagonal is one, its free entries are above the diagonal within each block, and all other entries vanish. If that matrix is $C$, the compatible transformation on the first frame is $A=(ZC^{-1}Z^{-1})^*$. Thus $A^*ZC=Z$ exactly.

Write $W=[F\ G]$ and $H=W^*JW$. Under the source's positive-point gap, $H$ is invertible. The actual ambient transformation is

$$
Y=I+W(\mathrm{diag}(A,C)-I)H^{-1}W^*J.
$$

It acts as the prescribed pair of matrices on the combined frame and as the identity on its orthogonal complement. The self-pairings, cross-pairing and the source's separate unipotent membership conditions ensure this is the required stabilizer element. Dual-coordinate readback recovers the free entries, and the zero-kernel argument shows that no unseen stabilizer directions remain.

For a fixed left translation by coordinates $a_{ij}$, the free coordinates change according to

$$
c_{ij}\longmapsto c_{ij}+a_{ij}+\sum_{i<m<j}a_{im}c_{mj}.
$$

The extra terms only involve shorter index gaps. In increasing gap order the transformation is triangular, translating each complex coordinate by a function of earlier ones; the real Jacobian determinant is one. This explains why the pinned product measure is Haar-invariant, without choosing an arbitrary extra scalar. In the unscaled arithmetic frames, the alternating signs of adjacent reversed entries also match the real root-coordinate sums of the two words, so their character factors cancel exactly against one another's complex conjugates.

**Why it matters:** these mechanisms explain why local integral normalization can be transported coherently into the global row formula. They do not imply that two different arithmetic objects have small overlap. Absolute convergence, the uniform coefficient estimates, and the arithmetic generic and nongeneric interaction bounds are additional requirements.

[Quotient measures and tensor factorization](https://github.com/grandchallenge/MATHFORGE/pull/659) · [Local Bessel pin and actual stabilizer chart](https://github.com/grandchallenge/MATHFORGE/pull/660).


## 3. Pass from local vectors to an arithmetic test function

### Why the finite places cannot be ignored

For intuition, take rational numbers subject to congruences at finitely many primes and a bound on their ordinary absolute value. Congruences restrict residues; real bounds restrict size. Neither alone gives simultaneous control. An adele packages real and finite-place coordinates, with integrality at almost all finite places. Rational objects enter all coordinates at once. The actual setting uses matrices preserving Hermitian forms rather than numbers.

A stabilizer consists of transformations preserving specified flag data. A fundamental domain chooses one representative per orbit so that integration does not repeatedly count the same orbit. Compare the additive quotient of the real line by the integers: every real number has a representative in [0,1), and a periodic function gives the same value at every representative. Compact reduction and the character product identity are the arithmetic versions of these two requirements. Neither is automatic for a noncompact matrix group.

### Why counting rational translates does not exhaust the available decay

[Forge #704](https://github.com/grandchallenge/MATHFORGE/pull/704) reconstructs the arithmetic counting and section estimates that connect local Bessel decay to global unfolding.

The finite adelic conditions specify which rational matrices may carry one arithmetic lattice into another. The infinite-place conditions restrict their size. To count them by packing balls in a Euclidean space, we must first prove that two distinct allowed matrices cannot be arbitrarily close.

Their difference can be singular. Instead of taking its determinant, we use its nonzero image and the Hermitian annihilator of its kernel. Self-duality of the source lattice links the indices of these two smaller lattices. Taking exterior volumes gives a separation bound at at least one infinite place. This is sufficient for disjoint product balls, yielding the exact source counting estimate.

The lattice-size invariant $\tau_1(x)$ is positive and continuous. Under a real translation it decreases by at most the corresponding product of operator norms to the power $1/f$, where $f=[F:\mathbb Q]$. The rational translate count initially contains the power $4n^2 f$ of the inverse lattice size. The factors of $f$ cancel. Hence, for $c$ in a fixed compact set,

$$
\mathrm{mult}(\Omega,c(g,1))
\le C\,\mathrm{normInf}(g)^{4n^2}.
$$

Our weighted Bessel integrability already accommodates this power, since its exponent $N_1$ is at least $4n^2$ in the indefinite-signature setting.

There is one more issue: an invariant function cannot simply be integrated over all representatives of each stabilizer orbit. We construct a measurable thick section, choosing the first translated neighborhood met by each orbit and retaining the required compact family of representatives. The section has a uniformly bounded Haar mass on every orbit. Integrating the weighted Bessel function over it is therefore finite.

The counting, covering and real section estimates are now reconstructed. Compact adelic reduction of the stabilizer is the next separate arithmetic premise for the unfolding argument. The constants obtained so far concern a fixed setting and its compact sets; the uniform global family bounds still require work.


### Why the rational stabilizer has compact adelic representatives

[Forge #706](https://github.com/grandchallenge/MATHFORGE/pull/706) reconstructs the compact adelic reduction needed by the preceding unfolding estimate.

There are two kinds of freedom inside the stabilizer. One consists of triangular unipotent transformations preserving the isotropic flag and acting trivially on its middle quotient. The other acts on the positive-definite complement of the hyperbolic pairs and the distinguished negative vector. These give the decomposition

$$
S=N\rtimes H.
$$

The decomposition is rational: the same linear algebra works at every place, including split and ramified finite places. At infinity the group $H$ is compact. But this alone does not give finitely many adelic classes.

For $N$, use the finite exponential and logarithm of strictly triangular matrices. At each successive level of the triangular filtration the group law becomes addition. Rational coordinates are dense at the finite places, by the Chinese remainder theorem. At the real places, coordinates in a fixed integral lattice are instead discrete and have a compact parallelepiped of remainders. Clearing denominators in the finite exponential ensures that the rational real corrections respect the prescribed finite level. Thus we can first approximate the finite component, then reduce the resulting real component without losing control of the finite component.

For $H$, associate to each finite adelic point a rational Hermitian lattice. Its underlying trace form is positive definite, integral after fixed rescaling, and has fixed covolume. Minkowski's second theorem gives bounded bases. There are only finitely many possible integral Gram matrices and integral matrices recording multiplication by the ring of integers in those bases. Recording the latter is essential: an isometry of trace forms need not by itself respect the number-field action. Together the two sets of data identify finitely many Hermitian lattice classes.

Choose a compact open principal level $K_*$ inside the required conjugated level. Let $h_j$ represent the finitely many compact-unitary classes, and let $C_N$ be a compact set of real unipotent remainders. Then a suitable compact set is

$$
C_S=(C_N H_\infty)\times
\left(K_*\bigcup_j h_jK_*\right).
$$

To reduce an adelic stabilizer point, first remove its rational compact-unitary representative, then approximate its finite unipotent component by a rational point, and finally reduce its real unipotent component at the same principal level. This order matters because finite approximation can introduce an arbitrarily large real component. The last correction leaves the finite component in the prescribed compact set.

We obtain

$$
S_\infty\times S_f
=S_{\rm rat}\bigl(C_S\cap(S_\infty\times S_f)\bigr).
$$

This closes the compact-reduction premise of the earlier weighted unfolding argument. It also gives a uniform bound on each fixed column by evaluation on finitely many representatives, and a Borel fundamental domain for the rational subgroup is available from its discreteness. The finiteness of the weighted integral still uses the specified Bessel decay and well-definedness of the finite-level test section. Neither the uniform global family bounds nor certification follows merely from compact reduction.


### Why the finite level and the Bessel character agree

[Forge #708](https://github.com/grandchallenge/MATHFORGE/pull/708) establishes the well-definedness and reproduction of the folded test function.

At this stage we want to use the real Bessel function as part of a global test function. A point in its finite support admits a factorization

$$
y_f=nhx_uk,\qquad n\in N_f,\quad h\in H_f,\quad k\in K_2 .
$$

Such a factorization is usually not unique. The formula for the test function must therefore have exactly the same value for every choice of factors. It is not enough that all the factors preserve the same broad geometric objects.

First, the reference vectors defining the level form two filtrations in the completed lattice modulo the level modulus $g$. Subtracting the identity from a level element lowers each filtration, and the next lower step is invisible to the prescribed character. This proves both the subgroup property and character multiplicativity.

Next, the rational hyperbolic frame and the reference frame agree modulo the level at primes dividing $g$. At primes away from $g$ there may still be denominators in the rational frame. The arithmetic lattice assigns successive powers of the extended different ideal to the isotropic directions. Their ratios show that the simple-root coordinates of an integral unipotent element lie in the inverse different. The finite additive character annihilates that ideal, by the rational trace identity. Together these facts give the exact character compatibility

$$
\chi_2(x_u^{-1}nx_u)=\psi_{\rm fin}(n)
$$

for every integral unipotent element. This is a compatibility at all finite places, not just a calculation modulo the level.

The integral projection onto the complement of the hyperbolic pairs also shows that if $nh$ preserves the lattice, then each factor preserves it separately. With character compatibility, this allows all discrepancies between two factorizations to cancel against the column transformation law. The test function

$$
\Phi_T(y)=\psi_{\rm fin}(n)\chi_2(k)
             T(W_u(y_\infty))(1,h)
$$

is now independent of those choices. It is continuous because the finite principal level acts trivially and the real Bessel function is continuous. The rational unipotent phases at infinity and at the finite places cancel, and the rational compact-unitary factor cancels by column covariance. Hence the function is invariant under the rational stabilizer.

Finally, the compact real reproduction identity from the previous Bessel analysis passes through the linear functional supplied by the column $T$. Averaging over the finite level preserves the absolute value of the function. If the compact real kernel is bounded by $a$, the result is the adelic estimate

$$
|\Phi_T(y)|\le
\frac{a}{\mu_f(K_2)}
\int_{\Omega_i\times K_2}
|\Phi_T(y\omega)|\,d\omega .
$$

The coefficient and compact averaging set work for every column. Together with compact stabilizer reduction and the weighted unfolding estimate, this proves the source FoldOK property within the previously established Bessel-decay and quotient-measure hypotheses. We can now proceed to summing the test function over rational translates and placing the resulting Poincare series in the prescribed automorphic Hilbert space.


## 4. Construct global vectors and compute their inner products

### Periodization: a simple model

Let $f$ be the indicator of [0,1) on the real line. The sum of $f(x+j)$ over all integers $j$ equals one for every real $x$. Reindexing proves periodicity, and integrating on [0,1) reproduces the integral of $f$ on the line. This is a model of folding and unfolding. For an integrable seed with infinitely many nonzero translates, integrability alone does not ensure pointwise convergence everywhere. The arithmetic argument needs a compact reproduction estimate and an overlap count. These justify absolute convergence before reindexing complex terms. The actual vectors must also be fixed by the prescribed representation and level projectors.

#### From a folded test function to a global automorphic object

[Forge #709](https://github.com/grandchallenge/MATHFORGE/pull/709) completes the passage to the prescribed automorphic Hilbert space within the established decay and setting hypotheses.

The construction sums translates of the test function over representatives of the rational cosets:

$$
P_T(x)=\sum_{\delta\in S(\mathbb Q)\backslash\Gamma}
\Phi_T(\delta x).
$$

Why should this infinite sum converge? The answer is not cancellation. Consider instead the sum $A_T(x)$ of the absolute values of its terms. The compact averaging inequality for the seed lets us replace each term by an integral over a translated compact region. The number of times those regions overlap is bounded by the arithmetic multiplicity $m(x)$. Consequently

$$
A_T(x)\le a\,m(x)L_T,\qquad
L_T=\int_{F_S}|\Phi_T(y)|\,dy .
$$

Here $F_S$ is a fundamental domain for the rational stabilizer. The multiplicity is finite at every fixed observation point, though it is not bounded uniformly over the entire quotient. The previous weighted unfolding argument supplies the second finite integral

$$
M_T=\int_{F_S}m(y)|\Phi_T(y)|\,dy .
$$

Now the integral of the absolute series over a fundamental domain for the ambient rational group is exactly $L_T$. The integral of that series multiplied by $m$ is exactly $M_T$. The same inequality that gave convergence therefore also gives the square-integrability estimate

$$
\int_{F_\Gamma}|P_T(x)|^2\,dx
\le aL_TM_T\le aM_T^2.
$$

There is one further issue. Belonging to the ambient Hilbert space does not imply belonging to the particular subspace that encodes the chosen representation and level. The infinite sum must still be fixed by the specified real and finite convolution operators. On the finite side this follows from character covariance and the normalized conjugate-character kernel. On the real side the kernel is integrable but need not have compact support. Integrating the absolute series against this kernel on the automorphic quotient gives a finite integral, which justifies exchanging the convolution and the series almost everywhere. Both reproducing identities then pass to the actual Hilbert operators by their weak integral definitions.

Thus, if $v_T$ denotes the square-integrable class of $P_T$, we have

$$
R_{\rm ph}v_T=v_T,\qquad R_e v_T=v_T.
$$

In particular $v_T$ belongs to the range of the composition $R_eR_{\rm ph}$, the prescribed space HHX.

The final useful identity at this stage concerns the inner products of two such constructed vectors. Unfolding one of the two series and grouping by rational double cosets expresses the Gram pairing as a sum of orbital integrals:

$$
\int_{F_\Gamma}P_T(y)\overline{P_{T'}(y)}\,dy
=\sum_r\int_{F_r}
 \Phi_T(y)\overline{\Phi_{T'}(r^{-1}y)}\,dy .
$$

The domain $F_r$ belongs to the intersection of the two stabilizers after conjugation. The sum is absolutely convergent. This brings the global problem into focus: identify the principal diagonal contributions and bound the remaining orbital terms uniformly. Absolute convergence at a fixed setting is not itself a uniform bound over the arithmetic family.


<a id="b-continued-why-the-infinite-overlap-sum-is-legitimate"></a>

#### Why the infinite overlap sum is legitimate

An overlap formula involves infinitely many orbit integrals. Even if each integral exists, exchanging their order requires a summable bound on their absolute sizes.

The source first removes the hyperbolic flag pairs and one negative vector from the Hermitian space. They exhaust its negative signature at every real place. The orthogonal residual space therefore has a positive-definite rational trace form. Its projected arithmetic lattice has only finitely many isometries: an isometry must send each lattice basis vector to one of finitely many vectors of the same length. The full stabilizer need not be finite; its residual action is finite modulo the prescribed unipotent subgroup.

For each fixed arithmetic setting, the source labels the preimages of a Poincaré-series index by a finite set of such residual representatives and lattice labels. Equality of two labels implies equality of the original double-coset term and then of its transversal representative. If the resulting fibre bound is $M$, nonnegative weights satisfy

$$
\sum_i G(\phi(i))\le M\sum_\delta G(\delta).
$$

This is a finite-multiplicity bound for a fixed setting, not a uniform bound as the arithmetic parameters grow.

The analytic step is different. Finite orthonormal coordinate columns majorize a vector norm by the sum of the absolute scalar coordinates, with coefficient one. For a scalar column $P$, a compact reproduction estimate and a quotient integrability condition give the folding bound

$$
\sum_{\delta\in D}|P(\delta x)|
\le a\,m(x)\int_F |P(y)|\,dy.
$$

Here $D$ is a rational coset transversal, $F$ a subgroup fundamental domain, and $m(x)$ counts the maximal local overlap of translates of the compact reproducing set. This function is finite at each point but need not be uniformly bounded. The weighted integral of the second column against $m$ must be finite. Unfolding the resulting nonnegative product and applying the arithmetic fibre bound controls the sum of all the absolute orbit integrals. The argument uses nonnegative integration before it exchanges any conditionally convergent complex terms.

**Why it matters:** this reconstructs the actual absolute-convergence implication, including its arithmetic finite-fibre mechanism. The preceding local and arithmetic chapters supply the required weighted Bessel decay, compact reproduction and multiplicity inputs within the stated setting. It does not establish family-uniform near-orthogonality.

[Finite Levi fibres and slab convergence](https://github.com/grandchallenge/MATHFORGE/pull/662).


### Compare the global vectors by their Gram operator

Now that the vectors exist in the correct Hilbert space, return to the linear algebra of Chapter 1. The inner product of two periodizations is not just an inner product of their seeds; translations create additional interactions. A double coset groups translations differing by changes of representatives in the two stabilizers. An orbital integral is the contribution of one such class. We must establish that all contributions sum to the inner product, then identify the distinguished identity class. Absolute convergence permits regrouping, but does not control the size of the sum.

A compact group average explains the identity class. Average the orthogonal projection onto a unit vector in the Euclidean plane over all rotations. Integrating squared sine and cosine gives half the identity. In a complex irreducible representation the analogous trace argument gives $I/d$ under probability Haar measure, with $d$ the dimension. The arithmetic covolume and level factors are required because the source uses its own Haar measures, not probability measure everywhere.

#### Why the identity cell contributes exactly the identity

In the actual compact representation, Schur averaging gives the scalar identity, and the trace fixes its scalar. With the prescribed Haar measures the normalization is

$$
c_0(u)=\frac{\mu_f(K_2)\mu_N(F_N)\mu_H(H)}
{\dim_{\mathbb C}V_\pi}.
$$

Two arithmetic facts matter. Rational stabilizers at the prescribed level are trivial, since their finite order must be a power of each of two distinct primes. The unipotent fundamental domains for different columns also have equal covolume: comparison of their finite subgroup indices by rational density produces a positive modulus homomorphism with finite image.

Exactly one identity term meets each diagonal column, and its character phases cancel. The normalization makes that block the identity. For distinct words the compact representations are inequivalent, and their mixed Schur average vanishes under the orbital-integrability hypotheses.

This establishes the exact identity-cell part of the operator expansion, not a bound on its other cells. See [MATHFORGE #716](https://github.com/grandchallenge/MATHFORGE/pull/716).


#### How the orbit sum becomes the actual Gram matrix

The identity-cell calculation matters only if the orbital operators really add up to the Gram operator of the constructed vectors. This requires a separate summability and regrouping argument.

The first step partitions the supported adelic quotient into column slabs. A second partition, now by rational unipotent orbits, unfolds each meeting term onto its own real fundamental domain. The arithmetic of the finite level ensures that the character phases agree under changes of representative.

To justify the rearrangement, one also needs control of the terms that do not meet a particular column pair. A finite family of column coordinate functionals dominates the norm of each Bessel vector. The rational transporter map has bounded fibres for the fixed row system, because the induced isometry group of a positive definite lattice is finite. Together with square integrability this gives an absolutely convergent operator sum.

Thus in the supplied Full and TypedRed setting the assembled normalized column Gram operator is genuinely

$$
K=I+E,\qquad E=\sum_{t\ {\rm nonidentity}} A_t.
$$

The identity term is exact, and the remaining sum converges. What has not yet been established is the uniform smallness of the remainder required for positive definiteness. See [the orbital expansion reconstruction](https://github.com/grandchallenge/MATHFORGE/pull/718).


## 5. Count the surviving interactions and control collective coverage

### Exact normalization before error estimates

A finite sum of errors need not be small when the number of terms is large. Absolute summability at a fixed setting gives no bound as the setting varies. We can, however, eliminate some terms by exact character cancellation before estimating the rest.

### Which interactions cancel exactly?

Before estimating a large sum, ask which terms need not be estimated at all. Consider the function $e^{2\pi it}$ on the circle of circumference one. Translating its argument by half a circumference multiplies its value by minus one, but leaves the integral over the circle unchanged. The integral therefore equals its own negative and is zero. This is character cancellation, rather than a smallness estimate.

The orbital problem has a similar structure, with one important complication. Two flags determine a common real unipotent group $R$: the transformations that are triangular with respect to both flags and trivial on their respective orthogonal quotients. The rational transformations preserving both lattices form a discrete subgroup $\Gamma_R$. The two Bessel characters agree on $\Gamma_R$, so their ratio defines a phase on the left cosets of this subgroup in $R$. A character here is a multiplicative map to unit complex numbers.

To see why compactness matters, recall the circle as the quotient of the real line by the integers. Every point has a representative in a bounded interval. In the common unipotent group, logarithms are finite matrix polynomials because the matrices are nilpotent. Their successive triangular layers have rational bases. Clearing denominators simultaneously in both lattices and reducing one layer at a time gives a compact set of representatives for the quotient by $\Gamma_R$. Density of rational matrices alone would not give this conclusion.

Next the source calls a term nonrelevant if the two infinitesimal character functionals disagree on the common rational Lie algebra, in the sense of its representative-based definition. Choose a common infinitesimal transformation $Y$ with nonzero trace difference $\delta$. If $g$ is the level modulus and $N$ the number of infinite places, exponentiating the real scalar multiple

$$
sY,\qquad s=\frac{g}{2N\delta},
$$

produces an element $r$ of $R$ with the exact phase mismatch

$$
\chi(r)=\psi_u(r)\overline{\psi_{u'}(\gamma^{-1}r\gamma)}=-1.
$$

The rational trace difference is what makes the same scaling work at every infinite place. Higher powers of $Y$ in the exponential cannot affect the simple-root coordinates: they move the flag vectors into earlier subspaces annihilated by the corresponding dual coordinate.

Averaging the character over the compact quotient gives zero, just as in the circle example. Because the discrete subgroup need not be normal, we cannot simply translate the left quotient of the entire ambient group by $r$. The precise argument compares two fundamental domains in a product of the common unipotent group and the ambient group. Absolute orbital integrability, established in Chapter 4, justifies this comparison and the exchange of integrals.

The result is exact: the orbital operator of every nonrelevant term vanishes. The reconstructed Gram expansion thus becomes

$$
K=I+\sum_{\substack{t\ {\rm relevant}\\t\ {\rm nonidentity}}}A_t.
$$

Only the surviving terms need quantitative control. The character witness, compact reduction and averaging are proved in the specified source setting in [MATHFORGE #722](https://github.com/grandchallenge/MATHFORGE/pull/722). They do not yet bound the surviving sum uniformly.

The surviving terms require uniform estimates, including the exact arithmetic mass and aggregate overlap scale. The following mass calculation explains why the target coefficient is one rather than an unspecified constant. The collective frame estimate in Chapter 1 is the destination, not a result already proved for the complete source family.

<a id="b-count-locally-glue-globally-and-preserve-the-coefficient-one"></a>

### Count locally, glue globally, and preserve the coefficient one

![Supporting plate B: discriminant gluing and symmetry-weighted counting](../assets/rh-a26-bridge-b.svg)

Why should the correct overlap scale be exactly $d_ud_v/D_*$, rather than ten times that quantity? Here $d_u,d_v$ are column dimensions and $D_*$ is the reference target dimension. The answer is an exact mass normalization.

At a prime of the base field with residue-field size $q$, a prescribed pairing of $m$ columns in ambient dimension $n$ may have $c$ radical directions (directions pairing to zero with all the prescribed vectors). The number of injective realizations divided by $q^{2nm-m^2}$ is

$$
\prod_{j=n-m-c+1}^{n}(1-\eta^j q^{-j}),
\qquad n\ge m+c,
$$

where $\eta=1$ for the split local algebra and $\eta=-1$ for the inert quadratic field. In the split case, count two injective frames over the field of $q$ elements with a prescribed mutual pairing: choose the first frame, then count lifts for the second. In the inert case, count a single injective frame over the field of $q^2$ elements with a prescribed Hermitian pairing: choose orthonormal vectors for the nonsingular part, then independent isotropic vectors in successive orthogonal quotients. Both normalized counts give this product. The GCL audit includes a conventional derivation of the finite-field formula, including characteristic two; it is not a separate non-author attestation.

To combine the prime-by-prime data, fix complementary integral lattices $M,T$. Their discriminant modules $A=M^\#/M$ and $B=T^\#/T$ record the gap between each lattice and its dual. A self-dual lattice extending both, with the specified intersections, corresponds exactly to an identification $\phi:A\to B$ that reverses the pairing: $b_B(\phi x,\phi y)=-b_A(x,y)$. Its graph is its own annihilator in the direct sum. Once one such identification exists, all the others differ by a pairing-preserving automorphism of $B$. Consequently the number of gluings equals the order of that automorphism group. Primary decomposition combines the finitely many nontrivial local gluing choices.

Counting global equivalence classes requires accounting for their symmetries. For an equivariant map $\pi:X\to Y$ with finite fibres, finite stabilizers and finitely many base orbits,

$$
\sum_{[x]\in X/G}\frac1{|G_x|}
=\sum_{[y]\in Y/G}\frac{|\pi^{-1}(y)|}{|G_y|}.
$$

This follows because each orbit in a fibre has size $|G_y|/|G_x|$. It is the reason a mass can multiply by the number of compatible local choices without overcounting. The source uses this identity with the complement genus mass and its Jordan invariants, yielding a row count of the form

$$
\nu(Z)=C_{\rm arith}\,\Delta_Z^{k-1}
\prod_{\mathfrak p}\alpha_{\mathfrak p}(Z).
$$

Here $\Delta_Z$ is the square root of the absolute norm of the scaled Gram determinant. The constant is a specific global mass and Euler-factor expression, not an adjustable fitting parameter. If the prescribed data are nonintegral the gluing set is empty and a local factor is zero.

At the actual level used in the proof, trivial stabilizers also turn the column mass into a class count: each class contributes one independent copy of the representation space. The column dimensions, level indices, local volumes and formal degree then cancel to give exactly $d_ud_v/D_*$. The generic overlap estimate has this leading scale multiplied by corrections approaching one. For example, each rational prime has at most $f$ primes of a field of degree $f$ above it, so

$$
\sum_{\mathfrak p}N(\mathfrak p)^{-t}\le f2^{2-t},\qquad t\ge2.
$$

This follows by grouping integers in dyadic intervals. It controls the aggregate of infinitely many small prime corrections. The precise selected-family proof uses the constant-one mass theorem; our earlier abstract Theorem S route was corrected in the source audit.

**Why it matters:** near-uniform coverage depends on sharp normalization. The mass calculation explains the coefficient one; the density estimate ensures that the arithmetic corrections do not destroy it. The actual complement genus mass, norm and model compatibility identities still require independent reconstruction.

[Mass cancellation and density absorption](https://github.com/grandchallenge/MATHFORGE/pull/655) · [Concrete selected-family route and finite-field counts](https://github.com/grandchallenge/MATHFORGE/pull/656) · [Discriminant gluing, global mass and row convergence](https://github.com/grandchallenge/MATHFORGE/pull/658).


## 6. Convert collective coverage into growth control

The vectors alone do not prove a bound on primes. They must transfer information between arithmetic lattices without excessive loss of dimension or size. The next mechanism controls the distribution of these losses rather than just its worst case. It is conditional on the actual uniform family estimates of Chapter 5.

<a id="c-turn-missing-directions-into-a-bound-on-growth"></a>

### Turn missing directions into a bound on growth

![Supporting plate C: count weak directions at each threshold and integrate](../assets/rh-a26-bridge-c.svg)

For a simple illustration, imagine three logarithmic sizes 0, 2 and 4. Their mean is 2, yet one direction falls below that mean by 2. Their average positive deficit is 2/3. Counting how many directions fall below each threshold, then integrating the count, gives exactly that average. A slope records a logarithmic size per independent direction in a lattice. The proof must bound the average size loss after mapping and restricting lattices, not merely the largest possible loss. If adjusted source slopes have mean at least $s$ and none exceeds $s+u$, the fraction below $s-\tau$ is at most $u/(u+\tau)$. Otherwise the mean would be below $s$. The frame inequality transfers this count to the target, with explicit allowances for diagonal defects and discarded directions.

For a target whose minimum slope is at least $s-H$, the average positive deficit is the integral of the fraction of slopes below $s-\tau$ for $0\le\tau\le H$. The elementary integral

$$
\int_0^H\frac{u}{u+\tau}\,d\tau
=u\log(1+H/u)
$$

explains the logarithm in the geometric penalty. The actual bound also includes the factor $1/(1-\delta)$ for the relative dimension of auxiliary rows, the multiplier four on the integral, and the trace contribution $(\eta+4\sqrt e)H$. The limit at $u=0$ is zero for the integral term.

There is a crucial quantitative safeguard. A small relative matrix defect is not enough if the quantity multiplying it grows faster. The proof requires a **scaled** error bound. Its frame construction uses matrix and relative-rank input defects bounded by $\exp(-x^{\varepsilon/8})$ (in the prescribed normalization) and a fixed polynomial scale $x^{c_H}$. The assembled trace defect also includes a term proportional to $x^{-c_H}$; it is not itself claimed to be exponentially small. The reconstructed transfer gives $(\bar\eta+4\sqrt{\bar e})x^{c_H}\le6$ for sufficiently large $x$, conditional on the actual overlap and rank estimates. The source itself gives a counterexample to the weaker unscaled assumption: a trace term of $10^{50}$ against a permitted total error of approximately $10^{30}$. This is a warning explicitly addressed by the stronger theorem, not a flaw found in that theorem.

The resulting geometric error ledger, combined with finite character orthogonality and the retained-character estimates, gives the signed upper bound

$$
G_m(x)\le x^{1/2+(e_D+e_L+7)\varepsilon}
$$

on sufficiently large simultaneous windows. Here $G_m$ is a positively weighted sum of corrected real prime-power ramp sums for a fixed family of characters. The constants $e_D,e_L$ are fixed before choosing $\varepsilon$. It is essential that this is a one-sided estimate, not an absolute-value estimate.

[Geometric error budget](https://github.com/grandchallenge/MATHFORGE/pull/651) · [Slope integration](https://github.com/grandchallenge/MATHFORGE/pull/652) · [Character projection and exponent accounting](https://github.com/grandchallenge/MATHFORGE/pull/650).


## 7. Turn the growth bound into exclusion of zeros

The arithmetic chapters seek a signed upper bound on a suitable character sum on arbitrarily large common windows. This is exactly the kind of bound the last analytic argument needs. The bridge is a transform: a zero of an L-function creates a pole of its logarithmic derivative, whose influence on high derivatives cannot be reconciled with the window bound. This mechanism can be understood separately from the production of the windows.

<a id="d-why-a-zero-cannot-survive-such-a-window"></a>

### Why a zero cannot survive such a window

![Supporting plate D: a zero forces a pole whose derivative growth contradicts the window bound](../assets/rh-a26-bridge-d.svg)

A simple pole already exhibits the mechanism: for $f(z)=1/(z-b)$, the absolute value of its factorial-normalized derivative of order $j$ at $z$ is $|z-b|^{-(j+1)}$. Two poles at different distances from the evaluation point contribute at different exponential rates in $j$. This is the decisive analytical step in the submitted argument. For a character $\chi$, the prime-power ramp is

$$
S_\chi(y)=\sum_{n\le y}\Lambda(n)\chi(n)(y/n-1).
$$

The weight $\Lambda(n)$ equals $\log p$ at powers of primes $p$ and zero otherwise. Integrating a single ramp against $y^{-z-1}$ gives $n^{-z}/[z(z-1)]$ for $\mathrm{Re}z>1$. Hence the sum's integral contains the logarithmic derivative $-L'(z,\chi)/L(z,\chi)$. The source corrects the ramp by explicit terms at $z=1$, so the relevant transform is regular there. A genuine zero $\rho$ of multiplicity $a$ forces a pole with residue $-a/[\rho(\rho-1)]$. Taking real parts amounts to averaging each character with its inverse in the transform. The positively weighted resulting character family cannot cancel a shared pole; at a real zero strictly between zero and one the residue is positive.

Write $u=\log y$. The factorial-normalized derivatives $A_j(z)=(-1)^j\Phi^{(j)}(z)/j!$ of the transformed sum are integrals against a positive weight $u^j e^{-\sigma u}/j!$. With $j$ chosen relative to the window, this weight concentrates inside the interval where the signed bound holds. The proof controls the two tails explicitly. For a nonreal candidate pole, the crucial quantity is the absolute derivative at a suitably shifted complex center plus the real part of the derivative at the real center. On the window the combination $|G|+G=2\max(G,0)$ makes a signed upper bound sufficient.

If the window exponent is $\theta$, the normalized derivative ceiling has rate $(\sigma-\theta)^{-j}$, multiplied by a fixed constant and an allowance $\exp(\xi U)$, where $U=\log Y$ and $\xi>0$ can be chosen arbitrarily small before taking sufficiently large windows. A pole nearer than that distance forces a contribution proportional to $d^{-j}$, with $d<\sigma-\theta$. Subtracting the pole leaves an analytic remainder whose derivatives are bounded on a larger disk by Cauchy's estimate. The pole's relative exponential rate eventually defeats both that remainder and the window ceiling. Neither absolute rate needs to increase: their ratio grows like $((\sigma-\theta)/d)^j$. A nearest real pole is handled using its positive residue.

For any hypothetical zero with real part $\beta>1/2$, choose $1/2<\theta<\beta$ and then choose $\varepsilon>0$ small enough that $1/2+(e_D+e_L+7)\varepsilon\le\theta$. The source supplies arbitrarily large windows $[Y,Y^{3/2}]$ under its actual family hypotheses. The conditional derivative argument then excludes that zero. It needs neither a global power bound nor a numerical search for zeros.

**Why it matters:** this is how a quantitative restriction on arithmetic structure becomes a statement about the location of complex zeros. The analytic contradiction has been reconstructed conditional on its hypotheses; the full production of the genuine families with those windows remains an audit obligation.

[Final Landau window criterion](https://github.com/grandchallenge/MATHFORGE/pull/649) · [Exact exponent transfer](https://github.com/grandchallenge/MATHFORGE/pull/650).



<a id="where-the-audit-still-has-work-to-do"></a>

<a id="what-gcl-has-actually-checked"></a>

## Where the argument stands

The original-route reading above retains its conditional statements and unresolved original-family reconstruction obligations. The current qualified source-semantic assessment and shorter mathematical route are given at the top of this page and in the [final audit](rh_a26_audit_explained.md#final-assessment). No independent certification or full GCL headline replay is claimed. The figures are explanatory illustrations, not evidence of a universal zero theorem.
