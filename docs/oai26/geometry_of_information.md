---
hide:
  - navigation
---
# The geometry of information

<p class="page-deck">How mathematical relationships acquire a price — and why that price is not yet a law of computational necessity.</p>

**Research exposition.** Source-audited presentation of OpenAI's Euclidean tensor-pricing theorem, exact finite Wolfram exhibits, and an author-derived elementary obstruction to transferring two-party tensor prices to Boolean gate complexity. The general pricing theorem is imported, not newly replayed or certified here. The distinct arithmetic hierarchy endpoint has passed GCL's formal replay. No unrestricted computational lower bound is claimed. [Technical foundations](#vi-the-mathematical-contract) · [Research continuation](#viii-what-must-be-acquired).

## I. The distance between a secret and its copies

Three friends stand at the corners of a triangle. Each knows a binary number. How much information do they share?

There are two different arrangements. They might all know the *same* number. Or each pair might share a different number that the remaining friend need not know.

The geometry of the triangle is identical. The architecture of knowledge is not.

<figure class="f379-plate">
<div class="plate-number">Plate I · One relationship, or three?</div>
<img src="../../assets/oai26/information/01-triangle.svg" alt="Two right triangles with sides 3,4,5. One common bit costs six; three independent edge bits cost twelve." />
<figcaption>Exact planar geometry and conditional prices from the source theorem. The letters are algebraic labels; the left triangle is not three independent wires.</figcaption>
</figure>

In OpenAI's mathematical framework, the first arrangement has price six and the second twelve. The numbers are not measurements of energy, entropy of a probability distribution, or the number of spoken words. They belong to an invariant of placed tensors.

Why should half a perimeter arise in algebra?

## II. Shadows of a relationship

Take a finite group of sites in the plane. Cast their shadows onto a line. Rotate the line. The distance between the extreme shadows changes with its direction.

<figure class="f379-plate" id="info-projection">
<div class="plate-number">Plate II · Turn the light</div>
<div data-picture><img src="../../assets/oai26/information/02-projection.svg" alt="Orthogonal projections of a right triangle onto a line at 25 degrees; ochre marks the projection interval." /></div>
<form hidden aria-label="Rotate the projection direction">
<label>Direction in degrees<input type="range" name="angle" min="0" max="180" value="25" step="1" /></label>
<output aria-live="polite"></output>
</form>
<figcaption>Exact coordinate construction with numerical lengths. Rotate the direction to see the span of the projected sites. The planar normalization multiplies the average projection length by pi over two.</figcaption>
</figure>

A shared bit is a relationship among *all* the sites. Its price, under the Euclidean pricing theorem, is the average projected length with a normalization that makes the width of a segment equal to its ordinary length.

For a planar polygon this normalized mean width is half its perimeter. Every direction sees the two boundary chains between the extreme points; their projected lengths sum to twice the projection length. Averaging an edge of length $d$ gives $2d/\pi$. The half-perimeter follows.

There is a beautiful economy here. Interior points do not change the extreme shadows. They need not increase the price of an already shared label.

## III. When another copy costs nothing

Begin with two copies of one bit, four units apart. Introduce another site. Move that site along the segment, then away from it.

<figure class="f379-plate" id="info-copy">
<div class="plate-number">Plate III · The boundary of free copying</div>
<div data-picture><img src="../../assets/oai26/information/03-copy.svg" alt="Endpoints at minus two and plus two on a line, new site at zero comma one. The price increment is the extra half-perimeter." /></div>
<form hidden aria-label="Move a new copy">
<label>Horizontal position<input type="range" name="x" min="-3" max="3" value="0" step="0.1" /></label>
<label>Height<input type="range" name="y" min="0" max="3" value="1" step="0.1" /></label>
<output aria-live="polite"></output>
</form>
<figcaption>Exact Euclidean placement, numerical price increment. The two original sites retain their labels. Zero increment refers to a spectral price, not a free physical communication protocol.</figcaption>
</figure>

For the original sites at $(-2,0)$ and $(2,0)$ and a new site $(x,y)$, the price increment for the shared bit is

$$
\frac{\sqrt{(x+2)^2+y^2}+\sqrt{(x-2)^2+y^2}-4}{2}.
$$

It is zero on the original segment, positive outside it. On the perpendicular bisector the increment is $\sqrt{4+y^2}-2$, quadratic to first nonzero order near the segment.

The point is not that creating information is free. The point is that the new copy may establish no new extreme relationship in this mathematical geometry.

## IV. The failed shortcut that reveals the theorem

Could one construct the price simply by averaging matrix ranks over cuts? Each cut is legitimate. It sees a wire as rank two if the ends lie on opposite sides, otherwise rank one. Averaging the logarithms over hyperplane cuts reproduces normalized Euclidean lengths for wires and mean widths for shared labels.

But the measure must also compose with alternative tensor constructions.

Place a horizontal wire and a vertical wire at the corners of a square, and use the two midline cuts. Their ranks are respectively $(2,1)$ and $(1,2)$. Their direct sum has ranks $(3,3)$.

<figure class="f379-plate">
<div class="plate-number">Plate IV · The failure of a plausible invariant</div>
<img src="../../assets/oai26/information/04-cut-average.svg" alt="Rank pairs of two wires and their direct sum; geometric means square root of two, square root of two, and three, violating additivity." />
<figcaption>Exact ranks of separate blocks across the two indicated cuts. The geometric mean is multiplicative for tensor products but is not additive under direct sums. This counterexample is from the pricing manuscript's introduction, not a new discovery.</figcaption>
</figure>

The geometric mean gives each wire value $\sqrt 2$. Additivity would require their direct sum to have value $2\sqrt2$. Instead it has value three.

Thus obtaining the right answer for each simple relationship is not enough. We need one spectral assignment that can evaluate *every* placed tensor and preserve the algebraic operations.

This is the leap from a collection of measurements to a common invariant.

## V. A different kind of necessity

Suppose a computation is assembled from placed local tensors, wires, and alternatives. Tensor products combine independent resources; local contractions cannot increase the price. If the target tensor has a larger price than the proposed construction can supply, no such construction exists.

[The Geometry of the Impossible](https://grandchallenge.ai/MATH-PROGRAMME/oai26/families/379/) follows this idea through graph state sums and the arithmetic hierarchy. Its exact formal endpoint was accepted in the December 9 split replay. The price theorem itself has a wider and distinct proof burden.

Yet a deeper question awaits us. Can the price of information become a price of the operations needed to acquire it? We will see why an immediate answer fails — and what that failure tells us about the next research step.

[Replay the Wolfram exhibits](../assets/wolfram/geometry_of_information.wl) · [Exact finite data](../assets/oai26/information/exhibits.json).

## VI. The mathematical contract

### Spectral points and placements

Let $k$ be any field, and fix a finite set of parties. Each party has a finite-dimensional vector space over $k$. Tensors are identified up to mutual local linear restriction. Their product groups tensor factors at each party, and their direct sum places alternatives in separate blocks at every party.

A spectral point $F$ is a normalized, restriction-monotone semiring homomorphism into the nonnegative reals:

$$
F(X\otimes Y)=F(X)F(Y),\qquad
F(X\oplus Y)=F(X)+F(Y).
$$

It sends zero to zero and the unit to one. A price at a fixed set $S$ of sites of positive diameter is a positive multiple of $\log_2 F_S$. On a Euclidean flat the multiplier is the mean width $W(S)$. At coincident sites a nonzero tensor has price zero. Zero tensors have price minus infinity. Compatibility means that adding unused sites or grouping coincident indices does not change a tensor's price.

The source's Euclidean prices theorem asserts that over every field, compatible prices exist on every real Hilbert space, with binary wire price equal to Euclidean distance. For a finite nonempty set $S$, the shared-label tensor and its price are

$$
\Delta_S(q)=\sum_{j=1}^q\bigotimes_{s\in S}e_j,
\qquad
H(\Delta_S(q))=W(S)\log_2 q.
$$

Here $q$ is a positive integer. In finite dimensions, for a standard Gaussian $g$,

$$
W(S)=\sqrt{2\pi}\,\mathbb E\max_{s\in S}\langle g,s\rangle.
$$

Translation adds a centered linear Gaussian term, so does not change the expectation. Embedding the sites in a higher-dimensional Euclidean space leaves the same formula. The normalization follows from $\mathbb E\max(0,g_1)=1/\sqrt{2\pi}$. For planar sites it is equivalently half the convex hull's perimeter, with the perimeter of a segment counted as twice its length.

### Why the joint invariant matters

For tensors in the same output spaces, ordinary addition is a local restriction of the block direct sum. Tensor products add prices, and therefore, on $S$ with $W(S)>0$,

$$
H\left(\sum_i T_i\right)
\le W(S)\log_2\sum_i2^{H(T_i)/W(S)}
\le \max_i H(T_i)+W(S)\log_2 L.
$$

Here $L$ is the number of terms. The first inequality is monotonicity and direct-sum additivity; the second follows by bounding each exponential by the largest one. The argument permits cancellation. The sum premium, not an ordinary additive sum of logarithmic prices, is essential.

For a contraction network of local tensors and wires of dimension $q_e$ with fixed terminals, the price of the resulting tensor is at most the sum of the wire lengths weighted by their base-two logarithmic dimensions. The local tensors have zero price. This bounds an entire network construction, not necessarily a gate count or the work required to discover it.

### A restricted theorem: the marginal geometry of a shared label

Conditional on the source mean-width formula, the marginal cost of copying a shared bit from $S$ to $z$ is

$$
D_S(z)=W(S\cup\{z\})-W(S)
=\sqrt{2\pi}\,\mathbb E\max(0,\langle g,z\rangle-h_S(g)),
$$

where $h_S(g)=\max_{s\in S}\langle g,s\rangle$. This quantity is nonnegative. It is zero exactly when $z$ belongs to the convex hull of $S$. Indeed, membership implies every linear functional at $z$ is bounded by its maximum on $S$. Outside the hull, strict separation produces a direction with positive excess. Continuity gives an open neighborhood of directions with positive excess, and the Gaussian has positive mass there.

If $S\subseteq A$, the pointwise maximum defining $h_A$ is at least that defining $h_S$, so $D_A(z)\le D_S(z)$. Marginal price decreases as the existing shared-label footprint grows. For $q$ possible labels the increments are multiplied by $\log_2 q$. Along any sequence of appending sites the increments telescope to the same final width difference; order changes individual increments, not their sum.

This is a precise conditional conservation statement for *copies of one common label*. It does not assert that arbitrary computational acquisitions have this property. The source copying proposition more generally gives an upper bound on the increase for a tensor already carrying the common label, and monotonicity gives the zero-increase conclusion inside the hull.

### The theorem spine and the unresolved foundation

The pinned manuscript is [Euclidean geometry in the asymptotic spectrum of tensors](https://github.com/openai/math/tree/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026). Its [introduction](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex), [price calculus](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/prices.tex) and [flat mean-width argument](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/ew.tex) separate two major obligations.

1. Establish Euclidean spectral flats of unbounded finite dimension. The source develops geodesic extensions, convexity and nonpositive curvature, then argues by contradiction from exclusion of a larger cube. Network compression, tagged permutation simulation, and a distributed trace contradiction are the substantive existence route. This route is not reconstructed here.
2. Identify the shared-label price on a flat. Convexity makes interior copying free, submodularity and rescaling give segment additivity, and a triangle-wire construction bounds triangle price. The manuscript derives triangle additivity and uses density of triangle support functions to reach arbitrary polytopes. Higher-dimensional limits produce the claimed compatible Hilbert-space system.

The publisher's [formalization scope](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/docs/379.md) reports finite-dimensional price construction over every field and a mean-width theorem on a convex Euclidean chart in a CAT(0) space with jointly convex diagonal prices. It explicitly excludes the infinite-dimensional Hilbert extension from that formalization. The formal hierarchy endpoint replayed by GCL is a different statement; it is not a standalone audit of this theorem.

The geometric derivations here use finite sets in ordinary real Euclidean space, finite-dimensional tensors over fields, Gaussian integration, convex separation, and the imported spectral assignment. No constructivity of the assignment or algorithm to evaluate it on arbitrary tensors is asserted. The census below is finite integer arithmetic, independent of the existence theorem. The source's general existence, closure and compactness arguments require separate foundation and semantic review before certification.

## VII. Why the price does not yet measure Boolean computation

This is where the connection with [Structural Capacity Calculus](../scc.md) becomes exact rather than metaphorical.

SCC studies Boolean histories in which affine combinations of available functions are free and a charged step adjoins the product of two available functions. The goal is a target-relative acquisition law for every admissible history. A tensor representing an endpoint is not automatically such a law.

Take a map $f:\mathbb F_2^n\to\mathbb F_2^m$. Put its input and output at two fixed distinct sites. Represent its response table by a matrix $T_f$ with a row for each input, a column for each output, and a one in the column selected by the function.

Each row is a standard basis vector. The matrix rank over any field is the number of distinct outputs:

$$
\mathrm{rank}(T_f)=|\mathrm{im}(f)|\le 2^{\min(n,m)}.
$$

An affine Boolean map of full possible rank attains the upper bound. Its charged multiplication cost is zero. For example, projection onto the first input bit and the product of two input bits both have response-matrix rank two, but the latter is nonaffine and requires a charged multiplication.

<figure class="f379-plate">
<div class="plate-number">Plate V · A cost measure that cannot see the cost</div>
<img src="../../assets/oai26/information/05-response-ranks.svg" alt="All 256 two-input two-output Boolean maps, grouped by response rank. Affine counts 4,36,0,24 and nonaffine counts 0,48,144,0." />
<figcaption>Exact Wolfram enumeration, not a sample. Blue and ochre distinguish affine and nonaffine maps. Rank is the number of nonempty output fibres. All maximal-rank maps in this small domain happen to be affine; no such claim is made in larger dimensions.</figcaption>
</figure>

The census makes the problem visible: all 24 maps of rank four in this domain are affine. Nonaffine maps may have lower rank. Nor can the defect be repaired by an ingenious rescaling.

**Two-party transfer obstruction (author-derived elementary proof).** Fix input and output dimensions, and let $M$ be any nonnegative invariant of response tensors that is monotone under arbitrary local linear restriction, with value zero on all affine response tables. Then $M(T_f)=0$ for every Boolean map $f$ of those dimensions.

**Proof.** Choose an affine map of maximal possible image dimension, such as the coordinate projection if $n\ge m$, or zero-padded coordinate embedding otherwise. Its response matrix has rank $2^{\min(n,m)}$. Every matrix of the same shape with rank at most that rank is obtainable from it by left and right linear maps. This follows by bringing the two matrices to their rank normal forms by invertible row and column operations, deleting the surplus diagonal entries by a projection, then undoing the target normal form. In tensor language these are local restrictions at the two sites. Consequently $0\le M(T_f)\le M(T_{\rm affine})=0$.

This is a proof for every finite input and output dimension, not an inference from the 256-map census. It does not depend on the existence of a Euclidean spectral flat. On two sites the normalized spectral point is matrix rank, so the conclusion also rules out any nonnegative, nondecreasing recalibration of the corresponding price that vanishes on all free affine endpoints.

The obstruction is structural. A local linear map on the exponentially large basis of input assignments may itself encode the entire nonlinear truth table. Such maps are free in the placed-tensor restriction model but not in the Boolean gate model. If all terminal indices are instead placed together, every nonzero tensor has price zero, which is equally uninformative.

The lesson is not that geometric pricing is weak. It is that a powerful invariant for one transformation category may become trivial when that category grants operations which another model charges for.

## VIII. What must be acquired

SCC must retain a distinction between a relationship already implicit in the initial coordinates, one accessible through freely reusable affine operations, and one made available by a charged multiplication. It must also respect simultaneous continuations: a state able to produce several relationships separately may not have acquired a common reusable structure that produces them jointly.

The preceding negative theorem rules out the naive endpoint response-matrix route. It does not rule out finer tensor placements, restricted local maps, or state-dependent relative prices. These are research alternatives, not established transfers.

A useful next experiment is to replace arbitrary local input-basis maps by a class whose actions represent exactly the free affine transformations on available functions, rather than arbitrary linear transformations of their truth tables. The mathematical challenge is to retain enough of the product and alternative-composition calculus to control a genuinely charged step.

### First executable research test

Use the SCC initial state and all single-product extensions on two to four input bits, with a fixed family of continuation obligations. Record the same target-relative object before and after each allowed affine change and charged gate. Attempt to construct a nonnegative candidate potential with zero initial value, invariance under free changes, and a proven uniform per-gate ceiling. The output is either an exact candidate inequality on the defined finite test domain or a minimal counterexample. Completion requires explicit state/action identities and a reproducible census; a finite pass is not an unrestricted theorem.

Before any scale claim, prove a one-step bound for every reachable state, show the target forces the measured obligation, and prove spectator invariance. A single successful finite example cannot discharge those three debts.

### Read, reproduce, continue

The reader needs only distributivity, matrix rank and elementary geometry for the first five plates. The technical route adds Gaussian expectations, convex hulls, tensors and monotone semiring maps. The Boolean counterexample needs only rank normal form and affine functions.

First rotate the projection, then reproduce the zero-increment segment and positive off-segment cost. Run the [Wolfram Language companion](../assets/wolfram/geometry_of_information.wl) with wolframscript -file geometry_of_information.wl. It exhausts 256 response maps and checks the exact census, segment normalization, triangle price and rank-average obstruction; the expected terminal marker is PASS: geometry of information exhibits. No GPU or large proof export is needed. Rebuild the five SVG plates with the adjacent [Node renderer](../assets/oai26/information/render.cjs) and [plate source](../assets/oai26/information/plates.js).

The local conditional geometric statements and the unconditional two-party obstruction are given by the proofs above. The pricing theorem itself remains imported and source-audited within the named sections; the full spectral-flat existence proof, Hilbert-space extension, and the proposed SCC transfer are distinct remaining obligations. Certification would require the appropriate independent review and exact formal endpoints, not another replay of the hierarchy theorem.

**Further reading.** [The geometry of the impossible](https://grandchallenge.ai/MATH-PROGRAMME/oai26/families/379/) · [Structural Capacity Calculus](https://grandchallenge.ai/MATH-PROGRAMME/scc/) · [The Architecture of Impossibility](../research/architecture_of_impossibility.md). Research evidence and live questions remain in the [OAI-26 tracker](https://github.com/grandchallenge/MATH-PROGRAMME/issues/2850) and [SCC tracker](https://github.com/grandchallenge/MATHSOLVE/issues/1309). NO_CERTIFICATION.

## December continuation

[From the geometry of information to the arithmetic of relations](arithmetic_tensor_geometry.md) follows the proposed extension to simultaneous arithmetic approximation, adelic comparison and transcendence, with its evidence boundaries.
