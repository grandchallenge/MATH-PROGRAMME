# EXT-015 follow-on / UC210 — products of singular sources on a shared retained chart

**Candidate theorem.** Retained two-slope records allow products of their actual source densities in the common chart. The original derivative-rapid relation is a congruence for these products, including cancellations in finite sums. This holds for arbitrary finite logarithmic spectral products and for finite power singularities whenever their summed exponents leave a strictly positive integrability margin at each fixed wall. Compact profinite families satisfy the same estimates on their represented stages.

## 1. Actual sources and product

Use the retained chart of [UC207](MIXED_WICK_WORDS_WITH_RETAINED_PAIR_UC207.md), proof blob 05079c2234d1624632a63e75d0f9fde46dc70352. The ordinary parameter is $a$, the two slope slots are at $A,A+v$, and $v$ ranges in a fixed compact interval. For this theorem fix a finite set $W$ of positions in the $v$ interval. Start with the spectral phase wall $v=0$ of UC207, and allow further fixed positions. Work in the real liquid heart at the same exponent $p$. A source coefficient is smooth in $(a,v)$ with a fixed compact support and values in a fixed compact real spectral distribution stage $E$, now in $\mathbb R^W$. The norm tests finitely many frequency derivatives on a compact box containing the prescribed spectral support in its interior. Reality uses conjugation and simultaneous reflection. For nonnegative powers $\alpha_w<1$, set, outside the walls,

$$
s_{\alpha,\mu}(a,v)=
 \prod_{w\in W}|v-w|^{-\alpha_w}
 \left\langle\mu(a,v),\prod_{w\in W}|v-w|^{i\tau_w}\right\rangle .
$$

Use the positive-scale densities $u=s_{\alpha,\mu}g_\epsilon$ for the words of UC207, including the empty word and the smooth bulk and remainder multipliers from its exact cutoff splits. More generally each included smooth word must have all its fixed mixed derivatives polynomially bounded at small regulator on the compact chart. Take finite sums with frequencies and orders varying over their indicated stages. Given a declared vector of bounds $\alpha$, allow every summand with powers at most $\alpha_w$ at each wall. Choose compact ordinary supports as in UC207 throughout. The physical evaluation is

$$
T(u)_{a,\epsilon}(\phi)
 =\int u(a,v,\epsilon)(\partial_1\partial_2\phi)(A,A+v)\,dv .
$$

This is the same complete mixed physical graph and derivative-rapid criterion as in UC207. Its existence and all fixed $(a,\epsilon)$ rows follow from the uniform integrable power and logarithm bounds below. The wall positions are independent of $a$ and $\epsilon$, so these derivatives do not differentiate the phase or the power itself. Let $D_\alpha$ denote the liquid image of the direct sum of the admitted source stages in that actual rapid quotient. Use the image structure, including its profinite local representatives. These are subobjects of the same target. The inclusions for larger admissible exponents are induced by the source inclusions.

For two source coefficients use their pointwise convolution in the spectral variable. On each pair of prescribed compact stages this is a continuous bilinear map to a fixed compact support equal to the Minkowski sum, with order at most the sum of the input orders. Indeed pairing the two distributions with the smooth test of the sum variable uses only those finitely many derivatives. Enlarging the compact testing box slightly allows the same fixed-stage estimate near the support. Derivatives of the smooth coefficients follow by Leibniz. Convolution preserves the reality condition. Evaluating the composed phase gives exactly the pointwise product of the two scalar phase factors off the walls. Thus source multiplication before evaluation, adding real powers and concatenating positive-scale words, is continuous on every pair of fixed source stages. This realizes the pointwise product density in the declared source class if $\alpha_w+\beta_w<1$ for every $w$. The order of labels and the physical slope sign of any later terminal operation remain those of the given matching.

## 2. Rapid equality survives product, including summed cancellations

Suppose $T(u)$ is derivative-rapid and $h$ is an admitted moderate density, with bounds $\alpha,\beta$ as above. Both may be genuine sums. For any two chosen rows $U=\partial_a^i\partial_\epsilon^j u$ and $H=\partial_a^{i'}\partial_\epsilon^{j'}h$, all the following constants may be taken uniform over compact families of the prescribed source representatives. Away from the walls, ordinary frequency derivative bounds and physical chain rules give

$$
|\partial_v^\ell U(a,v,\epsilon)|
 \le C\epsilon^{-N}
      \prod_{w\in W}|v-w|^{-\alpha_w-\ell}
      \left(1+\sum_{w\in W}|\log|v-w||\right)^m
$$

at any fixed order $\ell$, with constants depending on the selected rows and compact domain. The bound for $H$ has $\beta$ in place of $\alpha$. It is enough that the displayed bound hold in a neighborhood of each wall and by a smooth polynomial bound on its complement, since the distinct positions have positive mutual distances. This follows because distribution tests differentiate the phase in frequency a finite number of times, giving only log powers, and differentiating the phase in $v$ off the walls gives at most one inverse $v-w$ per derivative. The smooth factors and their mixed derivatives cost at most fixed powers of $\epsilon^{-1}$.

Fix a small positive $\delta$. Cut off a neighborhood of size $\delta$ around each wall with one smooth function $\chi_\delta(v)$ equal to zero at distance at most $\delta$ and one at distance at least $2\delta$ from every wall. For the part $UH(1-\chi_\delta)$ there is a pointwise absolute mass bound, including every fixed $(a,\epsilon)$ row under consideration. Integrating over the disjoint small neighborhoods and using $\gamma=\min_w(1-\alpha_w-\beta_w)>0$ gives

$$
\int |UH(1-\chi_\delta)|\,dv
 \le C\epsilon^{-N}\delta^{\gamma/2}.
$$

In fact $\int_0^{2\delta} x^{-\alpha_w-\beta_w}(1+|\log x|)^m\,dx \le C\delta^{1-\alpha_w-\beta_w}(1+|\log\delta|)^m$. The strictly positive margin absorbs the logarithms. For no walls the small part is empty. The bound controls the physical slope test at a fixed finite Sobolev order controlling the two slot derivatives.

For the other part use the UC207 physical twice primitive with the smooth multiplier $\chi_\delta(v)H(a,v,\epsilon)$. At any fixed testing order its necessary derivatives are bounded by $C\epsilon^{-N'}\delta^{-B}$ for some finite $B$. The smooth cutoff, the separation of the walls and the preceding off-wall bounds give this estimate. A fixed compact extension in the physical variables may be used throughout. Since $T(U)$ is rapid in some finite physical testing order $q$ independent of the requested power, choose a single finite output testing order that bounds the transformed input norm for this $q$. For every $P$ we can bound the physical pairing with the cut product by

$$
\left|\left\langle T(U),\widetilde\phi\right\rangle\right|
 \le C_P \epsilon^{P-N'}\delta^{-B}\|\phi\|_{H^{q'}}.
$$

Now choose $\delta=\epsilon^M$, with $M$ large enough to make the small-region mass beat the desired output power. Choose $P$ larger still to absorb $N'+MB$ and yield the same output power. The chosen testing order does not change with $M$ or $P$. This is a bound for the actual product pairing, using the cutoff only in the proof of the bound. In particular no new regulator cutoff is inserted into the product or into the definition of the equivalence relation.

Apply this estimate after taking the exact Leibniz sum for each output $(a,\epsilon)$ row. The derivative-rapid hypothesis controls the corresponding distribution of $U$ because the physical slots do not depend on $a$ or $\epsilon$. For that row take the maximum of the finitely many fixed output Sobolev orders from its Leibniz terms. The constants come from finitely many seminorms of the partner and the source envelopes, together with one higher rapid bound on the actual summed difference. Uniformity therefore holds on represented compact families. All evidence of rapidness enters through the actual difference, so no argument requires the separate summands to be negligible.

The same reasoning exchanges the factors. If both inputs change representatives, split the product difference by bilinearity and apply the two implications. It follows that $T(uh)$ is well defined modulo derivative-rapid differences.

## 3. Liquid maps and identities

On source stages the ordinary continuous bilinear maps from Section 1 give liquid morphisms from the liquid tensor product. One can use its bilinear universal property, by passing the ordinary joint continuous maps through underlining and then through the liquid tensor localization. Passing through the actual images is legitimate in each variable. Indeed when an input represents zero in the quotient, after a profinite cover it is represented by a rapid finite sum. The uniform estimate of Section 2 gives zero for the product on that cover. This verifies the vanishings as morphisms, beyond pointwise vanishing. Tensor products preserve the relevant cokernels in each variable, so the bilinear maps factor as

$$
D_\alpha\otimes D_\beta\longrightarrow D_{\alpha+\beta},
\qquad
\alpha_w+\beta_w<1\quad\text{for every }w .
$$

The target represents the same retained two-slot test of the multiplied density. This is a multiplication in the common source coordinate, with the slots still available. It is not a distribution product on arbitrary two-slot outputs. It makes no assertion about the external product of observables with additional retained labels unless the ordinary diagonal in their source coordinates is admitted.

Associativity, commutativity for these scalar source factors, and compatibility with the bound inclusions follow from the exact pointwise positive-regulator products. For any finite allowed sequence the total exponents below one ensure each intermediate nonnegative sum is below one. In particular $D_0$ is closed under arbitrary finite products, with compact cutoffs supplying local units on a declared source patch. Appending smooth prescribed Wick weights commutes with taking the actual combined product in the sense that the weight can be applied to either one input or to the resulting single density, with the same total single weight. The terminal slope contraction is the same fixed-test map of UC207 after appending its signed Gaussian factor. It is a linear readout of the product on the retained chart.

## 4. Hostile controls and limitations

1. Take $a$ supported in a compact interval away from zero and choose a small $v$ interval about zero so that $L=a^2-v^2$ stays uniformly positive. With a nonzero smooth compact source $\rho$ there, the difference $\rho[P_\epsilon(L)-L/2]$ is a nonzero positive-scale density and rapid in the original relation, including all its mixed rows. Its two terms have the same generally nonzero ordinary limit. Multiply it by a second compact source that is positive and singular like $|v|^{-\beta}$ near $v=0$ for $0<\beta<1$. The two products are nonzero and may have divergent pointwise wall values, while their difference is negligible as an actual distribution in every row. This control uses the whole summed cancellation.
2. With the same wall choose two positive cutoffs equal to one near zero and zero frequency. Their densities can have exponents $\alpha,\beta<1$ with $\alpha+\beta=1$. Each input is locally integrable. The direct product is $|v|^{-1}$ on a neighborhood of zero and its pairing diverges for a smooth physical test whose mixed derivative is one there. Thus the strict margin is sharp for this unrestricted positive family and this direct product construction. Any extension there needs another operation and extra data.
3. The logarithmic oscillator $\cos(\omega\log|v|)$ uses two atoms on a real symmetric frequency set. Multiplication with the same oscillator generates a zero-frequency component of weight one half as well as the two doubled frequencies. Separate removal of the nonzero frequencies would lose the zero-frequency term. The product uses the retained spectral sources with their phase correlations.

The result uses integrability of the actual positive-scale densities and never multiplies overlapping singular counterterms. It does not license choosing representatives of arbitrary Schwartz distribution classes and multiplying them pointwise. An adapted coordinate change handles moving walls that stay separated. A merger of two moving power singularities has the additional parameter obstruction below. The physical test also requires the retained separation, so multipliers depending on discarded hidden coordinates need a different domain.

## 5. Moving walls and the parameter regularity boundary

The positive construction is local over smooth parameter patches where the wall positions are smooth functions $v=b_w(a)$ and stay distinct, with separation bounded below on compact subpatches. Given a central parameter, choose an increasing coordinate diffeomorphism $v=\Xi(a,u)$ sending the fixed central positions to the moving ones. On a sufficiently small patch one can take the identity plus the sum of disjoint smooth cutoffs times the increments of the wall positions. Its derivative in $u$ is bounded below by shrinking the patch. It is a translation near each marked position and a fixed identity off their neighborhoods. All derivatives of the inverse are bounded on the chosen compact subpatches. Source phases and powers pull back to fixed wall factors times smooth nonzero units. Multiplying a compact spectral coefficient by such an evaluated spectral unit is continuous on the same finite-order stage, since its derivatives in the compact frequency variables stay bounded.

Under change of variable a density is pulled back as $\widetilde u(a,z)=u(a,\Xi(a,z))J(a,z)$ where $J=\partial_z\Xi>0$. Tests are transformed by evaluating their two slot derivatives at $A,A+\Xi(a,z)$ and then taking the twice primitive in the new slot separation. The fixed cutoffs, the chain rule, and the bounded smooth coordinate change give finite Sobolev losses in each mixed row, uniform on the compact subpatches. The inverse has the same bounds, so the actual retained rapid relation is preserved in both directions. The coefficient and phase representations are transported by the ordinary smooth pullback. The product transforms by $\widetilde{uh}=J^{-1}\widetilde u\,\widetilde h$. The smooth Jacobian weight is an allowed multiplier. Thus the fixed-wall construction transports to these noncolliding moving walls and agrees on changes of chart by the positive-scale density identity.

There is an obstruction to dropping the noncollision condition while keeping the same smooth parameter graph. Choose $0<\lambda<1/2$ and a nonnegative smooth compact cutoff equal to one near zero. Let $B(v)$ denote that cutoff times $|v|^{-\lambda}$. On a small ordinary patch the two independently moving inputs are $B(v-a)$ and $B(v+a)$, with a common compact parameter cutoff equal to one near zero. Each is individually a smooth parameter family of distributions, including every derivative with some finite Sobolev loss. This follows by the change of variable for its translation, which moves the derivatives to the physical test. Their direct product is integrable uniformly at the merger by Cauchy–Schwarz. Use the physical test with mixed slot derivative one on the compact support. The resulting scalar near $a=0$ is

$$
I(a)=\int B(v-a)B(v+a)\,dv,\qquad
I(0)-I(a)=\tfrac12\|B(\cdot)-B(\cdot+2a)\|_{L^2}^2.
$$

For small positive $a$, integrate just over $v\in[a/4,a/2]$ in this last squared norm. Both cutoffs are one there and the difference of the powers is at least a positive constant times $a^{-\lambda}$. Consequently $I(0)-I(a)\ge c|a|^{1-2\lambda}$ for small $|a|$ by evenness. The tested output therefore fails to be differentiable at the merger even though the direct product exponent there is strictly below one.

Moreover suppose smooth positive-regulator families with all the original polynomial derivative bounds approximated these product values up to a uniform value-rapid error. After the same fixed test, their scalar second derivatives are bounded by $C\epsilon^{-N}$. Their second difference at $-\eta,0,\eta$ is bounded by $C\eta^2\epsilon^{-N}$. The difference for $I$ has absolute value at least $2c\eta^{1-2\lambda}$. Put $\eta=\epsilon^M$ with $2M-N>M(1-2\lambda)$. Value-rapidness beats the latter power as well. The two bounds then contradict each other. Thus this direct product at a moving merger cannot be made into an admitted smooth parameter family by an error rapid in the original sense. Keeping conormal parameter data or changing the product at the merger are different contracts that need their own proof.

Frozen dependency for the physical operator, source image and rapid law is UC207 at c729aadf4169ed7e09e7fc72e817df5022d6fef6, proof blob 05079c2234d1624632a63e75d0f9fde46dc70352. The theorem uses the same fixed-chart liquid geometry, together with finite-order compact distribution convolution proved in Section 1. No set-theoretic hypothesis beyond the standing foundation is used.
