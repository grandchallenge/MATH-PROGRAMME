# Why the proof works

<p class="page-deck">Four plates explaining the mathematical strategy of the November 2026 Alpöge–Claude Riemann Hypothesis and Dirichlet GRH submission. Grand Challenge Labs · Mathematics Programme.</p>

The submitted proof does not look for zeros one at a time. Instead, it establishes a chain of restrictions on the arithmetic behind the functions, intended to make a zero on the wrong side of the critical line impossible, at any height.

This is an explanation of the submitted argument, not a claim that GCL has independently completed its audit. [Read the full GCL reconstruction and evidence dossier](rh_a26_audit_explained.md).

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

## What GCL has actually checked

The four foundations have passed targeted original-source compilation, axiom checks and selected kernel replay. The direct Lemma K composition is under full local replay on CHAD. The downstream route has been traced to the five actual headline declarations; independent reconstruction of all analytic estimates and full local downstream kernel verification are not yet established. External full-proof verification is a distinct and stronger form of evidence than source tracing alone.

The plates are schematic explanations of the submitted proof, with exact finite illustrations where specified. Their figures are vector graphics, not measured datasets. They make no new proof or certification claim.

[Follow the live audit](https://github.com/grandchallenge/MATHFORGE/issues/577) · [Full GCL evidence and reconstruction](rh_a26_audit_explained.md).
