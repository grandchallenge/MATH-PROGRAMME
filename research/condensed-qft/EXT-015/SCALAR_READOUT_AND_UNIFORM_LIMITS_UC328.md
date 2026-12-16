# EXT-015 follow-on / UC328 — can the last scalar history be replaced by a number?

**Candidate theorem (ZFC).** For the free scalar on the line, the single Gaussian pairing of two point probes already obstructs a normalized natural real reading on the full scalar object. Smooth parameter dependence and liquid coefficient dependence each suffice separately. This persists when each individual setting has a finite limit. A terminal rule does exist with uniform convergence of the parameter jets. On smooth spatial averages the unnormalized pairing obeys that rule with a quantitative error.

## 1. Domain and the proposed operation

Use real liquid modules for fixed $0<p\le1$, the ordinary smooth parameter charts of [126](COMBINED_PARAMETER_LIQUID_REALIZATION_126.md), and the completed and joint scalar objects $C_0\subset E_0$ of [UC304](POLYNOMIAL_BAND_HISTORY_CRITERION_UC304.md) and [UC307](JOINT_SCALAR_EXTENSION_UC307.md). These are the arity-zero, weight-zero parts, on any physical open, including the empty open. The [UC325](SHARP_GAUSSIAN_SCALAR_OBSERVATION_UC325.md) experiment ends in an actual scalar history. Equality uses the original rapid estimates on every compact parameter patch and represented coefficient test for each mixed jet. In arity zero there is no spatial loss. Write $D=\epsilon\partial_\epsilon$.

Ask for a map fixing zero and one to ordinary real values, natural under smooth parameter pullback with continuous output families, or a morphism on the liquid coefficient axis to $\underline{\mathbb R}$ at the ordinary parameter point. The second request can even be weakened to a map of the underlying condensed sets. Neither request requires the map to recover the history. We will rule out each even without linearity. We then give a smaller domain on which one map meets both requests and commutes with parameter differentiation.

## 2. One experiment inside the model

Take an interval containing zero and vary $a$ in a small interval around zero. Contract the even point at $a$ with the odd point at zero in that order. As in [111](RENORMALIZED_QUANTUM_STRUCTURE_111.md) (111.16), multiply by $\sqrt{2\pi}\epsilon$. The result is

$$
 g(a,\epsilon)=\sqrt{2\pi}\epsilon\,\kappa_\epsilon(a)
              =\exp(-a^2/(2\epsilon^2)).
 \tag{UC328.1}
$$

This uses $\Delta$ with its summed-pair normalization before the formal $\hbar$ factor. There is one complementary pair. The slots are independent before contraction, even at $a=0$. Both inputs occur by UC325 §1, and the multiplier belongs to $C_0$. Here is also a direct check on the **output**. With $z=a/\epsilon$ and $G(z)=\exp(-z^2/2)$,

$$
 \partial_a^i D^k g=\epsilon^{-i}
       \partial_z^i(-z\partial_z)^kG(z).
 \tag{UC328.2}
$$

The last function of $z$ is a polynomial times $G$, hence bounded for every fixed $i,k$. Through ordinary depth $r$ one exponent $r$ works for all $k$. On positive compact width intervals these are smooth graph rows. One further power of loss gives continuity in the weighted sup norms by making the small-width tail uniformly small. At arity zero UC304 (UC304.1) and §§4–5 therefore put the whole family in $C_0$. We may work near zero width throughout, extending with a smooth upper cutoff. Differences supported away from zero width are rapid.

At every fixed $a\ne0$, every mixed jet is rapid by the exponential bound, with constants depending on $a$. At $a=0$ the value is exactly the unit. Thus restriction to a fixed parameter gives **the zero class or the unit class**, a stronger statement than convergence of representatives. In particular the normalized reading would have to jump. This contradicts continuity. The same example works in any proposed domain containing this plot and these restrictions, including the restriction by mere pointwise finite limits with the inherited plots.

### The liquid test alone

Let $S=\mathbb N_{\ge1}\cup\{\infty\}$ have the topology of a convergent sequence, a compact profinite space. Take $a_n=c/n$ inside the interval for a fixed $c>0$, and $a_\infty=0$. We must check the plot at a **single** ordinary parameter point. For $k\ge0$ put $H_k(z)=(-z\partial_z)^k(1-G(z))$. This is bounded and $O_k(z^2)$ at zero. Hence for every finite $n$,

$$
 \sup_{0<\epsilon<1}\epsilon\,|D^k(1-g(a_n,\epsilon))|
 \ \le\ a_n\sup_{z>0}|H_k(z)|/z\ \longrightarrow\ 0.
 \tag{UC328.3}
$$

This is continuity into common weighted graph rows for all $k$, together with smooth convergence on positive compact widths. The scalar case of UC304 again gives an actual section of $C_0(*)$ on $S$, hence also of $E_0(*)$. No projectivity of $S$ has been used. Its finite restrictions are zero and its last restriction is one. An output in $\underline{\mathbb R}(S)$ is continuous. The finite restrictions force zero at the last point. In particular a liquid linear map cannot send one to one.

This does not identify zero and one in the source. Restricting to the last point distinguishes them. The error estimates at finite points cannot be made uniform on the whole test, even after deleting the last point, since for each positive width the supremum over finite points is one.

## 3. Strength of the obstruction

More generally, let $X$ be a module family with the indicated $C_0$ action and pullbacks. On ordinary charts consider a natural transformation to a target whose sections on $M\times I$ are determined by their restrictions to $M\times\{a\}$ for $a\ne0$ in the interval $I$. For $u$ on $M$, compare $g(a,\epsilon)u$ with zero on $M\times I$, pulling $u$ back first. Their images agree off zero by naturality, so they agree everywhere. Restriction at zero gives the same output for $u$ and zero. This argument works for any coefficient test retained by the transformation, with the same target uniqueness property. For the liquid axis alone take any profinite $T$ and compare on $T\times S$ using (UC328.3). The identical conclusion holds for targets determined there by the finite slices, including continuous functions into a Hausdorff space. This last argument tests sections on **all** $T$, without assuming that singleton points detect liquid morphisms.

The scalar objects themselves satisfy these module hypotheses by UC307 §4. Scalar multiplication also acts on the quantum complex and its cohomology since $Q$ is scalar linear. Already in weight zero there is only the scalar term with zero differential, so the obstruction survives passage to quantum classes. No choice of representatives of boundaries can fix it. A target retaining collision histories need not satisfy the uniqueness condition.

Even discarding the family tests would not give a unital real algebra character on the full point scalar algebra. For each real $b$, $\epsilon-b$ has a reciprocal near zero. For $b=0$ take $\epsilon^{-1}$, and otherwise cut off the reciprocal smoothly below any positive pole. Their normalized derivatives meet the scalar bounds of UC304, and their products with $\epsilon-b$ are one modulo rapid errors. A character would kill the unit $\epsilon-b$ for $b$ the image of $\epsilon$. This algebraic argument alone says nothing about nonlinear readings.

## 4. A terminal rule with controlled convergence

On represented scalar graphs impose the following extra condition. For each chart compact $K$, compact coefficient test $T$ and ordinary multi-index $\alpha$, require

$$
 \lim_{\rho\downarrow0}
 \sup_{\substack{a\in K,\ t\in T\\0<\epsilon,\eta\le\rho}}
 \left|\partial_a^\alpha u(a,t,\epsilon)-
        \partial_a^\alpha u(a,t,\eta)\right|=0 .
 \tag{UC328.4}
$$

Use the inherited mixed moderate graph requirements and still impose membership in $E_0$. Allow local lifts on common represented covers as before. This is an extra **family** condition. In particular we do not take all families whose singleton sections admit limits.

For precision, on the prequotient graph stages include the continuous extensions of all ordinary parameter jets to width zero with their compact sup norms. They are unique by density. Indeed (UC328.4) is exactly the uniform Cauchy criterion on each compact patch. Completeness and uniform convergence give continuous limits in $(a,t)$, with joint continuity up to zero width. The fundamental theorem of calculus on smaller coordinate boxes passes to the uniform limit for each derivative and its next derivatives. Thus the extensions at zero are the jets of one smooth parameter function, continuous in $t$ in the compact smooth topology. Conversely continuity up to the endpoint of these rows gives (UC328.4) by compactness. There is no requirement of smoothness in width at zero.

Here is the liquid construction on these axes. Adjoin the rows as the graph of restriction from the spaces of continuous functions on compact boxes times $[0,\epsilon_0]$ to positive compact subintervals, imposing equality on an exhaustion by closed subintervals. These are closed linear compatibility conditions in products with the given moderate stages. Take the same compatible parameter rows, local covers and stage images as for the scalar graph. Restriction to zero is a continuous linear map on the added rows and thus a liquid map there, with values in the compatible ordinary smooth rows by the derivative argument. Take the image in the original scalar quotient and intersect with $E_0$. The kernel of passage to the quotient consists locally of rapid changes. They satisfy (UC328.4) with all endpoints zero by one positive decay power per row. Thus evaluation descends through the image, by exactness at the image in the liquid heart. Equivalently compare local lifts after refining their common covers. The resulting endpoints agree and descend. This uses no section of a quotient map. Denote the resulting subobject by $R$.

Constants belong to $R$. Uniform convergence bounds each ordinary jet on the tail. Leibniz and the chain rule then give the algebra, ordinary differentiation and smooth pullback assertions on compact patches. Products and sums have the corresponding endpoint values. These operations on graph stages are continuous in the added rows by the same finite estimates, with the original mixed bounds from UC307. Constant scale substitution $\epsilon\mapsto s\epsilon$ for $s>0$ preserves the endpoint. This proves that $R$ carries the claimed natural unital reading, coefficientwise also for formal scalars. Its uniqueness as an endpoint rule follows from the Cauchy criterion. No maximality among arbitrary readings is asserted.

### A physical calculation in the domain

Instead of holding one point fixed, use a smooth density $\phi(a,t,x)$ in its place. Assume common compact spatial support locally and smooth dependence on ordinary parameters and space, with all these jets continuous on coefficient plots. Extend by zero inside the line from the common physical patch. Contract against the complementary point at zero, now **without** the normalizing factor in (UC328.1). These inputs satisfy UC304 by smoothness and compact support and the point test above. The scalar is

$$
 v(a,t,\epsilon)=\int_{\mathbb R}\kappa_1(z)\phi(a,t,\epsilon z)\,dz .
$$

Taylor's formula, the vanishing first moment and unit second moment give, uniformly on each parameter compact and coefficient plot,

$$
 \left|\partial_a^\alpha(v-\phi(a,t,0))\right|
 \ \le\ \tfrac12\epsilon^2
             \sup_{a,t,x}|\partial_x^2\partial_a^\alpha\phi(a,t,x)|.
 \tag{UC328.5}
$$

Thus $v\in R$ and the reading returns the density at the probe. A moving probe within the patch is handled by translating the density first, on a smaller compact parameter patch. This gives a terminal operation with a rate on this class. The normalization differs from the two-point test because a unit-area Gaussian already has the correct mass for an average.

## 5. Hostile controls and limits

* At $a=\epsilon$, (UC328.1) is $e^{-1/2}$. The pointwise verdict at each fixed positive separation cannot describe this diagonal. In (UC328.4) compare widths $\epsilon$ and $\epsilon/2$ at that same $a$ to obtain the fixed gap $e^{-1/2}-e^{-2}$.
* In $R$, $\epsilon$ reads as zero. Continue in the original algebra with $\epsilon^{-1}$ and the result reads as one. Even the successful endpoint is a terminal operation. The rapid ideal is unchanged throughout.
* The obstruction of 111 §6 concerns commuting physical finite extraction with the original contraction. [UC189](FILTERED_SPECTRAL_BOUNDARY_UC189.md) §2 treats a spectral topology and averaging. Here the obstruction uses one Gaussian pair and separate pullback tests. It leaves those restricted schemes and corrected comparisons intact.
* UC325 still computes the entire scalar class, so the criterion (UC328.4) and its value are independent of the allowed list presentation. No estimate at a single width for an arbitrary representative follows. The theorem does not settle general subtraction into a different target, arbitrary higher collision averages, or the original degree-two comparison.

## Frozen inputs

Protected parent f72691d9625c808ff3415c43756d9dbe928f51b7. These Git blobs bind the inputs.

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
