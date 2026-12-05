# EXT-015 follow-on / UC213 — a conormal retained record through a moving merger

**Candidate theorem.** The Gaussian/Wick retained separation admits a liquid parameter domain for singular density products on finitely many walls that meet at a common rate. Values match at the merger. The admissible parameter derivatives follow the collapse and can coexist with the cusp of UC210. With strict integrability margins, products, prescribed Wick multipliers and the terminal slope contraction preserve derivative-rapid equivalence in this domain. The comparison from ordinary smooth moderate families preserves and reflects their original equivalence.

## 1. Domain

Use the fixed compact retained chart of [UC207](MIXED_WICK_WORDS_WITH_RETAINED_PAIR_UC207.md) and [UC210](PRODUCTS_OF_SINGULAR_RETAINED_DENSITIES_UC210.md). The physical slope slots are $(A,A+v)$. The ordinary real parameter $a$ lies in a compact interval about zero, with all estimates local on compact subintervals. Take a prescribed smooth collapse scale $r(a)=a^k q(a)$, where $k$ is a fixed positive integer and $q$ is smooth and strictly positive on the parameter patch. The wall positions are $v=c_i r(a)$ for a fixed finite set of distinct real $c_i$.

The actual spectral density is the evaluation against the smooth compact coefficient $\mu(a,v)$ of the phase and power

$$
S_\tau(a,v)=\prod_i |v-c_i r(a)|^{-\alpha_i+i\tau_i},
\qquad
\sigma=\sum_i\alpha_i<1.
$$

The powers are nonnegative. The compact real frequency stage on the vector $\tau$ uses the fixed support and finite order of UC210. The reality convention is conjugation and simultaneous reflection. Multiply by smooth positive-regulator Wick words with finite polynomial bounds in each ordinary mixed derivative on the fixed compact chart. The chosen words are closed under multiplication and include the specified Gaussian and Wick factors. Use finite sums and source stages with power bounds $\alpha_i$ fixed above the corresponding summands. Products of two such declared stages require $\sum_i(\alpha_i+\beta_i)<1$. Compact profinite plots use the fixed compact coefficient supports and smooth seminorms. The evaluation uses the actual physical mixed slot derivative as in UC210.

Define the parameter derivative on each signed open sector by $D_a=a\partial_a$, and use $D_\epsilon=\epsilon\partial_\epsilon$ for regulator derivatives. Complete mixed graph stages specify one finite physical Sobolev testing order and one integer regulator weight for each row in $(D_a,D_\epsilon)$. The stage seminorms are the weighted uniform row norms on compact parameter intervals and the ordinary smooth row topology on positive-regulator interior compacts. Each row has a continuous distribution value at the endpoint of its sector. Their order-zero-in-parameter rows agree there, and the positive parameter rows vanish there. Use these endpoint conditions on the common physical target. One may define the graphs by weak derivative identities on the interior, with continuous rows in the indicated fixed orders. They are closed subspaces in the product of complete row spaces. Indeed convergence on interior compacts preserves the weak derivative identities, and uniform row convergence at positive regulator preserves the endpoint conditions. Increasing order and regulator weights gives the filtered ambient liquid graph. Quotient by the subobject for which every row has every positive regulator decay power in a fixed finite order for that row. The retained space is the liquid image of the direct sum of source stages in this quotient. This is a graph-domain construction, with its own parameter derivatives.

## 2. Dilation through the collision

For a fixed $a$ and small real $t$, use the change of variable $v=\gamma_t(a)u$ in the physical test at parameter $e^t a$, where

$$
\gamma_t(a)=e^{kt}q(e^ta)/q(a)>0 .
$$

This extends smoothly across zero, and $r(e^t a)=\gamma_t(a)r(a)$. Therefore the entire product of power and spectral phase factors times $dv$ gains precisely the weight $\gamma_t(a)^{1-\sigma+i\sum_i\tau_i}$. The smooth amplitude, including the Banach-valued source coefficient, Wick word and physical test, is evaluated at $(e^t a,\gamma_t(a)u)$. The parameter generator on this amplitude is

$$
X+b(a)(1-\sigma+i\textstyle\sum_i\tau_i),
\qquad
X=a\partial_a+b(a)v\partial_v,\qquad
b(a)=k+a\,q'(a)/q(a).
$$

Taking powers of this generator gives all Euler parameter rows, because the dilation maps compose as their displayed ratios do. The frequency in this formula denotes smooth multiplication on the compact distribution coefficient. Regulator derivatives act on the smooth positive-scale amplitudes. In a fixed row, $v\partial_v$ costs only finitely many additional derivatives of the restricted physical test, and the mixed coefficient derivatives are controlled by the fixed source seminorms. These formulas use no ordinary derivative crossing a moving singular wall.

For a uniform integrability bound, put $d(a,v)=\min_i|v-c_i r(a)|$. On the compact chart the absolute value bound from the powers and the finite number of frequency-test logarithms is $C d^{-\sigma-\eta}$ near their union, for any fixed $\eta>0$ with $\sigma+\eta<1$. Off that union the bound is ordinary smooth boundedness. The region $d<\delta$ has integral bounded by $C\delta^{1-\sigma-\eta}$ at every $a$. Indeed partition it into nearest-wall regions and use the one-dimensional power integral around the nearest wall. This holds without a separation bound on the moving positions. Apply it to each smooth amplitude in the generator formula. It justifies differentiation under the transformed integral and gives all the fixed-order polynomial regulator estimates. Compact profinite source families have uniform versions of the same bounds.

For continuity at zero, use this estimate on the neighborhoods of both configurations of walls. On the complement, ordinary dominated continuity holds in a bounded physical test norm of sufficiently high finite order. The same estimate on the small neighborhoods yields convergence in that weakened physical Sobolev order. Use it for every row at each positive regulator and on compact positive-scale intervals. At $a=0$ the actual tested integral on the parameter side of the exact scale identity is constant in $t$. Differentiation of its transformed integral, justified by the same strict mass bound, proves that the positive Euler rows vanish. This gives the required common endpoint.

## 3. Rapidness from values

For actual moderate graph families, zero-order rapidness at a fixed physical testing order implies rapidness of every Euler derivative row, possibly in larger orders fixed separately for those rows. On an open signed sector set $x=\log |a|$ and $y=\log\epsilon$. The row derivatives become ordinary mixed derivatives in $(x,y)$. Induct by one derivative from a row already known rapid. For any test, approximate its next derivative by a one-sided difference of the preceding row with step $h=\epsilon^M$. Its error is bounded by $C h$ times a polynomial regulator bound for the second derivative of that preceding row along the same direction. Choose a common testing order for the preceding rapid row and the moderate remainder row. It is fixed before choosing $M$. Take the inward direction near the outer end of a compact sector. For differences in $y$, the sampled regulator is uniformly comparable to $\epsilon$. The two bounds for the desired derivative are of the form $C_P\epsilon^{P-M}$ and $C\epsilon^{M-N}$, where $P$ is arbitrary and $N$ is fixed by the moderate row. Choose $M$ and then $P$ to obtain the desired rapid power. This works on both sectors, uniformly for compact plots with the corresponding graph seminorms. Continuity gives the endpoint bounds. Replacing regulator Euler derivatives by ordinary regulator derivatives changes only fixed regulator powers in each row.

Ordinary smooth moderate families enter the Euler graph by expanding its derivatives and evaluating the same physical distributions. Their ordinary rapid relation implies the Euler rapid relation. Conversely their common value row is rapid if the Euler class is zero. The same difference proof in the ordinary variable $a$, using the ordinary smooth moderate rows on compact subintervals, makes all their original parameter rows rapid. This establishes the faithful quotient map from the ordinary moderate graph on its admitted families. On images the comparison simply uses the common source representations in the ambient physical family. It holds on local profinite representatives by the fixed-order bounds, and it does not identify the two ambient topologies or assert an inverse on the cusp.

## 4. Products and Wick operations

Spectral convolution and addition of the powers represent the actual product, as in UC210. This keeps the prescribed coalescing wall functions fixed as part of the domain. To prove representative independence, first work with the value row and a rapid actual summed difference $u$. Let $h$ be another moderate admitted density whose power bounds leave the required strict total margin with $u$. At each fixed $(a,\epsilon)$ suppress the neighborhoods of width $\delta$ of the moving walls with a smooth product cutoff. The truncated multiplier on the physical test is smooth in $v$ with fixed derivative bounds of the form $C\epsilon^{-N}\delta^{-B}$. Calibration by the twice primitive of UC207 transfers this multiplier to an actual test of the rapid difference, with one finite Sobolev testing order chosen for the value row. On the complement the mass estimate of Section 2 for the product gives a bound $C\epsilon^{-N'}\delta^\theta$ for some $\theta>0$. Choose $\delta=\epsilon^M$ to beat the requested mass power and use a higher rapid bound for the truncated test. This is an estimate of the original unsplit value. The cutoff participates in no parameter derivative and introduces no new factor in the actual product. The product has moderate higher rows by Section 2. Section 3 now gives derivative-rapidness of the whole output difference, including at the moving merger.

Bilinearity proves independence in both variables. At fixed compact stages the continuous spectral convolution maps give bilinear maps of their underlined sources. The zero representative tests above hold locally on profinite covers, so right exactness of the liquid tensor in each variable descends the maps to the common chart image quotients. Associativity and commutativity of the scalar density products follow from the exact positive-scale values. The bound permits every intermediate subproduct when the final total exponent is below one. In the all-logarithm sector, where all powers are zero, this gives arbitrary finite products.

Appending an allowed smooth Wick multiplier is the same physical primitive test of the value rapid relation, without a small-region cutoff. Its new family is moderate in all Euler rows by Section 2, hence preserves the full relation of Section 3. The product signs and terminal contraction are those of UC207: append the prescribed signed Gaussian and test against the fixed compact function with mixed slot derivative one on the retained support. At fixed test every graph row is bounded by its row norm. The final contraction therefore descends and agrees with the actual positive-regulator pairing. Independence of the order of appending weights holds before this terminal test.

## 5. Hostile control at the shared scale

Take the moving walls $v=\pm a$ with zero frequency, both powers $\lambda$ for $0<\lambda<1/2$, and compact cutoffs one at the merger. With the terminal test without a Wick weight, the example of UC210 gives a scalar cusp. The present graph admits it by the exact dilation identity and preserves its endpoint value. The original ordinary smooth target remains obstructed by the second-difference bound there.

Now actually contract the retained slopes with their signed Gaussian at separation $v$. On the shared scale $a=\epsilon x$ the exact change $v=\epsilon u$ gives, after removing the slope sign and multiplying the scalar by $\epsilon^{2\lambda}$, the nonzero profile

$$
K(x)=\int_{\mathbb R}|u-x|^{-\lambda}|u+x|^{-\lambda}\kappa_1(u)\,du .
$$

The cutoff discrepancy is rapid on compact $x$ sets: for small regulator it lies in the Gaussian tail $\lvert u\rvert\ge C/\epsilon$, uniformly away from the scaled primitive walls. The same strict power margin gives finiteness and continuity of this limiting profile, including at $x=0$, and its integrand is positive on an open interval. Thus the actual continuation sees the joint motion and regulator scale while the zero-regulator pairing still retains the cusp in the external parameter. This comparison uses no singular counterterm product.

**Limits and dependencies.** The chart retains the full physical separation and uses one common collapse scale for its walls. Different relative orders of approach and arbitrary projections of hidden coordinates need further compatible tangential lifts or new source data. Ordinary smooth de Rham differentiation at the cusp is outside this domain. This is a conormal parameter realization of actual Wick operations, separate from the joint finite readouts in UC165 and UC168. Frozen dependencies are UC207 blob 05079c2234d1624632a63e75d0f9fde46dc70352 and UC210 blob d0c650fccdfe619467edcd921063dbdef7e109e4.
