# How much is left when the zeros cancel?

<p class="page-deck">Synthetic arithmetic cohomology and the Birch–Swinnerton-Dyer formula, told through one elliptic curve, two twists and a number just under 0.76.</p>

**Mathematical developments · 29 December 2026.** We follow the argument proposed in [OpenAI’s December manuscripts](https://grandchallenge.ai/MATH-PROGRAMME/oai26/families/387/). The elementary calculations below can be checked on this page. The comparisons that carry them to a general theorem are claims of the cited papers. [What has been checked?](#what-has-been-checked)

## A counting game

Write down the numbers 0 through 4. Pick two, call them $x$ and $y$, and put them into

$$
y^2+y=x^3+x^2-2x.
$$

You win if the two sides leave the same remainder on division by five. Try $x=1$. The right side is zero, so you need $y(y+1)$ to be a multiple of five. Both 0 and 4 work. Now try $x=2$. The right side leaves remainder 3. The possible remainders on the left are 0, 2, 1, 2, 0. No luck.

![The five by five grid has eight solutions. The seven by seven grid has twelve. Each count gains one point at infinity.](../assets/oai26/bsd/points.svg)

*1 · Count the large dots.* Read $x$ across and $y$ upwards, starting at zero. To complete this elliptic curve we add one point at infinity, the identity for addition on the curve. That makes nine points modulo five and thirteen modulo seven.

Now change the rules. You may use **any two fractions**, and the sides must agree exactly. At once we have $(0,0)$ and $(1,0)$. Are there infinitely many solutions? How many independent starting points do we need to generate them by the addition law on the curve?

For [this curve, 389.a1](https://www.lmfdb.org/EllipticCurve/Q/389/a/1), the answer is two. Its rational points form a group with two independent infinite directions. This number is called the **rank**. In general there can also be a finite group of points called torsion, each of which eventually returns to the identity under repeated addition.

The startling possibility behind Birch and Swinnerton-Dyer is that we can hear those two directions in the counts from the first game. More remarkably, we should be able to hear how far apart the generators are in a geometry built from fractions.

## How a count becomes a zero

At a prime $p$ of good reduction, let $N_p$ be our count including infinity. The difference $a_p=p+1-N_p$ tells us how far the count lies from the reference value $p+1$. The two pictures give $a_5=-3$ and $a_7=-5$. Each supplies one factor of a function of a complex variable $s$,

$$
L_p(E,s)=\frac{1}{1-a_p p^{-s}+p^{1-2s}}.
$$

Substitute 1. The denominator becomes $N_p/p$. Thus a generous supply of solutions makes the factor **smaller**. Our two factors become $5/9$ and $7/13$.

Multiply the factors over primes, with the appropriate replacements at bad primes, initially where the product converges absolutely. This defines the Hasse–Weil function $L(E,s)$ there. For elliptic curves over the rationals, modularity gives an analytic continuation to the centre $s=1$. Substituting 1 into each separate factor was legitimate. Multiplying those substituted values and declaring the answer to be the central value would need an entirely new justification.

Put $t=s-1$. If the function begins with $ct^2$, its value and first derivative at the centre are both zero. Its second derivative is $2c$. The two pieces of information are the exponent 2 and the coefficient $c$.

![Two parabolas touch the horizontal axis at zero. At any fixed nonzero input the teal curve is twice as high.](../assets/oai26/bsd/order.svg)

*2 · The same order leaves room for different coefficients.* These are exact graphs of two model polynomials on common axes. Divide each by the square of the horizontal displacement and the graphs become horizontal lines at 1 and 2.

## What the coefficient measures

The rank prediction says the first surviving power is $r$, the rational rank. The strong formula specifies its multiplier. For an elliptic curve over the rationals, with all finite Euler factors included and no completing factor, write the prediction as

$$
\frac{L^{(r)}(E,1)}{r!}=\mathcal B(E),
$$

$$
\mathcal B(E)=
\frac{\Omega_E R_E\,|S_E|}{|E(\mathbb Q)_{\mathrm{tors}}|^2}
\prod_p c_p.
$$

Read the factors by asking what we would miss if we knew only the rank.

- **A real scale.** The period $\Omega_E$ integrates the absolute value of a minimal invariant differential over every real component. It measures the real curve in its own translation-invariant units.
- **A spacing.** The canonical height records the quadratic growth of the arithmetic size of multiples of a point. Polarization turns that quadratic function into a pairing. The regulator $R_E$ is its determinant on an integral basis modulo torsion. Geometrically it is the **square** of the fundamental volume in the height metric. In rank zero the empty determinant is 1.
- **Finite corrections.** The Tamagawa number $c_p$ counts cosets of the subgroup of local points reducing to nonsingular points on a minimal model. It is 1 at good primes. The torsion order enters twice in the denominator, once for the curve and once for its dual, identified here.
- **A failure of local reasoning.** The Tate–Shafarevich group, usually written Ш and called “Sha” (here denoted by $S_E$), records torsors for the curve that have points over the reals and every field of p-adic numbers. A torsor is like a copy of the group whose origin has been forgotten. A nontrivial class has no rational choice of origin. The formula uses the size of this group and requires its finiteness.

### A number to carry through the argument

For 389.a1 the [LMFDB entry](https://www.lmfdb.org/EllipticCurve/Q/389/a/1) gives trivial torsion and Tamagawa product 1. Its real period and regulator give

$$
4.98042512171\cdot 0.152460177943
\approx 0.75931650029.
$$

The reported analytic coefficient $L''(E,1)/2$ is approximately 0.75931650029. Dividing it by our product gives almost exactly 1. **Which quantity did we just estimate?** The order of Sha predicted by BSD. That is why the database labels this number the *analytic* order. Feeding it back into the formula would reproduce our input. To learn something new, one must reach the arithmetic side independently.

## Why invent a cohomology theory?

Imagine trying to tell whether several local descriptions come from one global object. Start with local choices. Subtract their restrictions on each overlap. If the differences vanish, the choices agree. If we are given differences instead, can they be removed by changing the choices?

For three patches, suppose the prescribed changes around the triangle are 2, 3 and −5. Starting at 0 we visit 2, then 5, then 0 again. Change −5 to −4 and we end at 1. Changing the starting value can never repair that discrepancy. This is a model on a cycle with no filled face. A common initial shift is invisible to the difference map, and a nonzero sum is an obstruction to solving the difference equations. These are examples of a kernel and a cokernel, the two cohomology groups of a two-term complex.

The arithmetic problem needs a much richer collection of local data. The first manuscript starts by asking what one could do on an ordinary product of two curves. A function of two variables can have a prescribed allowance for poles in each variable. We can also demand that it vanish whenever the variables agree. That last demand couples the two axes.

![A five by five array highlights the diagonal. In the table of x minus y, precisely the five entries along it vanish.](../assets/oai26/bsd/diagonal.svg)

*3 · A condition between variables.* In the left square give each input its own range from 0 to 4. On the right evaluate $x-y$ in ordinary integers. The zero on every diagonal entry is one shared rule. The grid illustrates the rule only. A pole bound on a curve controls growth, not the range of an input.

Here is a continuous version you can solve. Take $f(x,y)=a+bx+cy+dxy$ over the rationals. On the diagonal we get $a+(b+c)x+dx^2$. Requiring this polynomial to vanish identically forces $a=d=0$ and $c=-b$. Four degrees of freedom have fallen to one. Every surviving function is a multiple of $x-y$.

**Synthetic** describes the authors’ construction of an arithmetic counterpart to this geometry. They specify charts, ways of restricting sections, bounds on individual axes and multiplicities along translated diagonals. They build a complex from these data without first having to exhibit an ordinary product of arithmetic curves over a field with one element.

In [Part I, §1.2](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/paper.pdf), the twist $D$ collects the bounds and multiplicities. Relaxing a bound gives a map of complexes. Degree zero gives sections, and the higher degrees retain information lost by keeping sections alone. For two axes the Euler characteristic is

$$
\chi(D)=\ell(H^0)-\ell(H^1)+\ell(H^2).
$$

Here $\ell$ is an additive real-valued length in the authors’ category. Their two-axis Riemann–Roch formula expresses this alternating sum as the product of two adjusted widths minus a sum of squares involving Artin zeros. Under their zero-width vanishing hypotheses only the middle group contributes. Its length must then equal that sum of squares. This illustrates the design of the theory. The BSD argument still has to connect its sections to actual rational points.

## How a local test recognizes a point

Suppose we want to divide a rational point $P$ by an integer $n>1$. Over an algebraic closure choose $Q$ with $nQ=P$. A symmetry $\sigma$ fixing the rationals can move $Q$, but

$$
n(\sigma Q-Q)=\sigma P-P=0.
$$

The discrepancy is a torsion point killed by $n$. Choosing a different division point changes the discrepancies by a coboundary, the change produced by shifting the starting choice. Their cohomology class is therefore intrinsic. This is the **Kummer map**. The class vanishes precisely when a rational division point exists.

Repeat this construction over each completion of the rationals. A global cohomology class passes the Selmer test if, everywhere locally, it comes from a point by this map. The usual exact sequence reads

$$
0\longrightarrow E(\mathbb Q)/nE(\mathbb Q)
\longrightarrow \mathrm{Sel}_n(E)
\longrightarrow S_E[n]\longrightarrow 0.
$$

The last term is the part of Sha killed by $n$. This explains exactly how counting candidates that pass every local test can overestimate the supply of rational points modulo multiples.

[Part II, §1, “The two complexes” and “The comparison theorem”](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-II-Comparison-to-Galois-cohomology-December-25-2026/paper.pdf) proposes to recover the global-to-local maps by taking Laurent expansions of synthetic sections. It uses auxiliary coefficients and cyclotomic extensions. For prime powers, the authors enlarge a local coefficient module so that precisely the Kummer image dies under the induced map on first cohomology. Membership in a distinguished subgroup becomes a test for zero. The comparison has to keep the maps themselves, since the sizes of the source and target alone cannot tell us which elements die.

## How a height becomes an area

An ordinary period comes from following a loop and integrating a differential. A rational point supplies a path from the origin, and we may always go around a loop before setting out. How could a measurement made using that path be independent of our choice?

[Part III, §1.1, “Heights as periods”](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-III-Periods-heights-and-regulators-December-25-2026/paper.pdf) works first with one independent point. The authors enlarge the curve by a multiplicative group. This gives a second coordinate in which a logarithmic norm records a height pairing. In their coordinates a loop and a path give columns

$$
U=\begin{pmatrix}\omega^+\\0\end{pmatrix},
\qquad
V=\begin{pmatrix}u\\-2mh\end{pmatrix}.
$$

Here $\omega^+$ is the positive period of the identity component, $h$ is a height pairing, and the path ends at twice a lifted point after an auxiliary multiple $m$ enters the construction. The uncertain horizontal displacement is $u$.

![Two parallelograms have the same base and vertical separation. Adding one base vector to the slanted side translates the upper edge by one base length.](../assets/oai26/bsd/shear.svg)

*4 · Take the longer route.* The red edge slides one base length to the right. Every horizontal slice keeps its length. The drawing uses a positive vertical displacement and independent scales for the coordinates.

$$
\det(U,V+U)=\det(U,V)=-2m\omega^+h.
$$

The determinant has forgotten the path ambiguity. It remembers the auxiliary multiple, though. To turn the area into the real BSD contribution one still needs the component count divided by $2m$ in this example. In higher rank the construction uses one multiplicative direction for each basis point of the dual, so the height entries form a whole matrix.

**Why keep integral information?** Replace one generator of a free rank-two group by twice itself. Over the rationals we span exactly the same space. Over the integers we now miss every odd coefficient in that direction. The height matrix has one row and one column doubled, so its determinant grows by four. A proof using only rational spans could miss precisely such a factor. Part III compares the same rational coordinates with integral structures in a strict Selmer complex at finite primes.

## The trick of the two twists

Return to our curve. A quadratic twist changes the equation in a way that can be undone after adjoining a square root. The rational points can change dramatically. In [the strong elliptic-curve paper, §1.1](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/The-strong-Birch-and-Swinnerton-Dyer-conjecture-for-elliptic-curves-over-Q-December-25-2026/paper.pdf), the twists by $-2$ and $-1$ are $F_0$ and $F_1$, of ranks zero and one respectively. The paper imports rank equality and finiteness of Sha from prior work.

For a moment give each unknown leading coefficient a name. The leading terms for $E,F_0,F_1$ are respectively $at^2,b,ct$. What happens to

$$
U(s)=\frac{L(E,s)L(F_0,s)}{L(F_1,s)^2}
$$

as $s$ approaches 1?

![The numerator gathers two powers of t from E and none from its rank-zero twist. The denominator gathers one from each of two rank-one twists.](../assets/oai26/bsd/balance.svg)

*5 · Two ways to make two.* Each filled box contributes a factor of the displacement. Empty boxes contribute no power. The two products have equal dimension as well as equal rank, and become isomorphic over an algebraic closure.

The removable value is $ab/c^2$. The ranks alone give us no reason why this should equal the following arithmetic ratio,

$$
U(1)=\frac{\mathcal B(E)\mathcal B(F_0)}
{\mathcal B(F_1)^2}.
$$

**This is the critical comparison.** The authors assign each curve a real-valued section potential, a function assembled from logarithmic determinants. They read the same combination of potentials in two ways.

1. **Away from the centre**, their direct comparison identifies the combination $P_E+P_{F_0}-2P_{F_1}$ with the logarithm of the absolute value of the Euler quotient at $1+z$. The coefficients sum to zero. This first comparison is in local integrable functions, so it does not license substituting a single point.
2. **At the centre**, equal ranks cancel the common contributions of the multiplicative directions. Geometric isogeny allows comparison of the period coordinates. With the paper’s compatibility choices, the combination extends harmonically across zero and gives the logarithm of the arithmetic ratio. Positivity along the real axis fixes the sign.

Why should samples at higher integers determine anything near zero? Even the real part of $\sin(\pi z)$ is harmonic and vanishes at every integer. The authors need much more. They obtain exact agreement along a tail of an arithmetic progression using a denominator bound and convergence. Between successive samples the real derivative vanishes somewhere. Reflection supplies the other derivative there. A growth estimate then lets them apply a bounded holomorphic function argument to the derivative. The zeros accumulate too densely at the boundary for a nonzero bounded function. One sample fixes the remaining constant. These are the obligations behind the direct comparison in §§1.2–1.4.

Finally the paper obtains the two twist coefficients separately using comparisons with curves with complex multiplication. Substitute $b=\mathcal B(F_0)$ and $c=\mathcal B(F_1)$ above. Cancellation now gives $a=\mathcal B(E)$. That is the step that brings us back to the number 0.75931650029.

## Why ratios still leave a mystery

Imagine multiplying every leading coefficient in our three-curve experiment by 7. The numerator gains a factor of 49. So does the denominator. Every measurement of this quotient would remain exactly right, even though all three answers were wrong.

[Part IV, §1, “The leading coefficient” and “Comparing the local volumes”](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-IV-L-functions-of-abelian-varieties-December-25-2026/paper.pdf) faces the corresponding problem for abelian varieties over number fields. Its relative comparisons leave a possible additive constant in the logarithm for each Galois orbit of simple geometric isogeny classes. The authors propose to remove these constants by realizing the local Lie coordinates through **one** isomorphism on synthetic sections.

To see why “one” matters, change a rational basis by a matrix of determinant $12$. The real volume is multiplied by 12. The normalized 2-adic volume changes by $1/4$ and the 3-adic volume by $1/3$. Every other finite factor is 1. Together they give

$$
12\cdot\frac14\cdot\frac13=1.
$$

This is the product formula in miniature. If someone chose the real and finite coordinates independently, there would be no reason for the factors to cancel. Establishing that the real period comparison and the finite tangent coordinates are realizations of the same map is the substantive claim of the Lie coordinates theorem. The arithmetic of 12 only explains why such a theorem would help.

### The sign is a separate question

An absolute volume cannot distinguish $a$ from $-a$. The [general BSD manuscript](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/The-Birch-and-Swinnerton-Dyer-conjecture-for-abelian-varieties-over-number-fields-December-25-2026/paper.pdf) uses cancellation estimates for normalized Frobenius traces to obtain a holomorphic Euler logarithm to the right of 1, real on the real interval there. Its exponential is positive. Approach 1 from the right and divide by the positive quantity $(s-1)^r$. Once the limiting magnitude is known to be nonzero, the sign follows.

The elliptic formula above is our worked case. The general paper uses the number-field period conventions and a height pairing with the dual abelian variety. Simply copying the elliptic torsion square into that setting would lose the distinction between a variety and its dual.

## What has been checked?

[Andrew Sutherland’s 29 December report](https://math.mit.edu/~drew/full-bsd/) records 88 successful checks across eleven formal challenges. Two used the published revision. Nine, including the two BSD targets discussed here, used two author-supplied patches after the original exports exceeded available memory. The [formal scope](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/lean/docs/387.md) identifies the statements checked. Verifying that every definition and normalization in those statements matches its intended mathematical counterpart is a separate task.

A useful question to take into that comparison is **where does the factor of two go?** It appears when a second derivative becomes a Taylor coefficient, when a lifted point is doubled, and when a real curve has two components. Those are three independent reasons for a two to appear. A reader who can account for each has a sharper test than numerical agreement alone.

The [arithmetic tensor geometry essay](arithmetic_tensor_geometry.md) asks how a constraint can survive passage between different measures of size. Here the related question is how one choice of coordinates can be recognized at every place. In [GCL’s BSD research](../domains/birch_swinnerton_dyer.md), this makes integral normalization a particularly useful point of comparison. The external results carry no change to the status of that work.

[All eight manuscripts and their source record](https://grandchallenge.ai/MATH-PROGRAMME/oai26/families/387/) · [Mathematical developments](../MATHEMATICAL_DEVELOPMENTS.md)
