# EXT-015 follow-on / UC331 — when do probe averages suffice for another collision?

**Candidate theorem in ZFC.** For the joint Gaussian/Wick free scalar on the line, finite readings for every product of fixed smooth probe profiles characterize distributional endpoints. Arbitrary correlated smooth profiles then work uniformly on bounded sets. This domain alone fails under singular contraction. Within it, an entry can be paired across slots with **every** entry of the domain, allowing moving families, exactly when its moving Gaussian response converges smoothly. The latter entries themselves form a quantum algebra with a composable endpoint map. The tests and the kinds of composition are specified below.

## 1. Domain and statements

Use [UC307 §4](JOINT_SCALAR_EXTENSION_UC307.md) on an open $U\subset\mathbb R$, real liquid exponent $0<p\le1$, ordinary parameter charts $M$ and the compatible rows of [126](COMBINED_PARAMETER_LIQUID_REALIZATION_126.md). Work locally with a common compact physical support $K\Subset U^n$, chart compacts inside larger charts, and continuous coefficient plots on compact profinite tests $T$ on common represented covers. Extend by zero to $\mathbb R^n$. Fix arity $n$ and parities. Apply all conditions weightwise, $w=n+2j$ for $\hbar^j$. All assertions concern the joint object $E$ before taking quantum boundaries.

Write $a$ for ordinary parameters, $t$ for the coefficient point, $D=\epsilon\partial_\epsilon$ and $u_\epsilon=u(a,t,\epsilon)$. The moderate graph has one finite negative Sobolev order and polynomial loss per mixed jet, uniform on the specified compacts. A rapid change uses one finite order per jet for **all** decay powers. Keep this equality. For comparison write $u\sim_G v$ for the possibly weaker equality of [UC325 §1](SHARP_GAUSSIAN_SCALAR_OBSERVATION_UC325.md), namely rapid equality through every mixed jet of

$$
 G_\epsilon u=\kappa_\epsilon^{\otimes n}*u_\epsilon,\qquad
 \kappa_\epsilon(z)=(2\pi)^{-1/2}\epsilon^{-1}
                        \exp(-z^2/(2\epsilon^2)).
 \tag{UC331.1}
$$

The convolution acts on physical coordinates. Its output coordinates are probe centres. In arity zero take the identity. The scalar endpoint domain $R$ is [UC328 §4](SCALAR_READOUT_AND_UNIFORM_LIMITS_UC328.md). Ordinary jets of every finite order must converge uniformly on compact parameters and coefficient plots. No endpoint condition is placed on regulator derivatives.

Define two domains of entries of $E$.

* In $L_n$, for each ordinary jet $\partial_a^\alpha u_\epsilon$ require uniform convergence on the stated compacts in some $H^{-s}(\mathbb R^n)$, allowing $s$ to depend on the jet and patch. Denote the distributional endpoint by $\ell u$.
* In $S_n$, require $G_\epsilon u$ to have a smooth endpoint in its centres, with uniform convergence of **all** ordinary and centre derivatives on each compact patch, including the coefficient supremum. Equivalently $G_\epsilon u$ is in $R$ with the centres as extra ordinary parameters. Indeed UC325 realizes this scalar by complementary probes. Write $\sigma u$ for this smooth endpoint.

Here and below "scalar" at a given formal order means its coefficient. At the empty open only scalars remain. We prove the following assertions.

1. Membership in $L_n$ is equivalent to membership in $R$ of every average of (UC331.1) against a product of fixed smooth compact one-variable profiles on $U$. Even nonnegative unit-mass profiles suffice. The endpoint acts on every smooth compact joint profile by the distribution $\ell u$.
2. $S_n\subset L_n$ and $\ell u=\sigma u$ there as distributions. Locally every member of $S_n$ has a representative **up to $\sim_G$** in $E$ converging in compactly supported smooth kernels with all ordinary jets.
3. For $u\in L_n$, the following property is equivalent to $u\in S_n$. After adding ordinary parameters and pulling back on either axis, form the independent product with any $v\in L_m$ and perform any matching of distinct slots across the two entries by the allowed Gaussian and Wick pairs. The output must belong to $L$ in its remaining slots, including $R$ when none remain. Allow a finite list of independent partners by exterior product. Use labelled pairs on labelled inputs. In the graded symmetric algebra use the corresponding signed cross contractions, including the iterated one-leg tests in UC325 §1. For $u\in S_n$ the endpoint uses only $\sigma u$ and $\ell v$ under the zero-width cross contractions described in §5.
4. The $S_n$ are also closed under internal contractions. On their split weight completion the endpoint intertwines the quantum differential and Wick products, including disjoint composition, with the corresponding operations on ordinary smooth compact kernels.

The cross test in 3 puts no pairs internal to the unrestricted partner. It requires family compatibility. Its necessity uses only moving complementary points. Assertions 3 and 4 do not allow unrestricted further insertions from $E$ after taking endpoints.

## 2. From independent readings to a distribution

For a fixed $\phi\in C_c^\infty(U^n)$ write

$$
 A_\phi(u)=\int (G_\epsilon u)(y)\phi(y)\,dy
          =\langle u_\epsilon,H_\tau\phi\rangle,\qquad
 H_\tau=\exp(\tau\Delta_x),\quad \tau=\epsilon^2/2 .
 \tag{UC331.2}
$$

Here $\Delta_x$ is the spatial Laplacian. For product profiles use the actual independent complementary slots occupied by those densities. As in UC325 §1, alternating deletion removes internal pairs. With $r$ even and $s$ odd input slots the graded version has the fixed factor $\pm r!s!$ in the stated order, which we divide out. Thus all product tests are allowed scalar experiments. A signed real profile is a difference of two nonnegative profiles by using a multiple of a compact cutoff on its support. Normalize each nonzero term. This proves the reduction to probability densities by finite multilinearity. No uniform bound on the coefficients of these decompositions is needed.

For any fixed joint profile (UC331.2) is a class in $E_0$ even before imposing the endpoint condition. Indeed each $D^k$ of the product Gaussian has uniformly bounded $L^1$ norm by dilation of a Schwartz function. Transposition against a profile therefore preserves moderation and rapidness. For each ordinary point jet, use UC307.4 and a local completed representative on a coefficient cover. By [UC304 §2](POLYNOMIAL_BAND_HISTORY_CRITERION_UC304.md) that representative has a single order and polynomial exponent over all normalized regulator derivatives. After transposition one exponent still suffices, with constants depending on $k$. The scalar case of UC304 gives the completed point condition for the output. This reasoning uses a lift for the given point jet only. It applies as well to smoothly varying profiles with joint jet continuity on coefficient plots and locally common compact support.

Suppose first that every product test has its scalar endpoint. Fix $\alpha$ and restrict to one represented patch. Each product average of $f_\epsilon=G_\epsilon(\partial_a^\alpha u)$ is uniformly Cauchy there. For any **one** profile the UC328 lifts may use different parameter patches and coefficient covers. Rapid differences have zero limit on common lifts. Finite covering of a compact chart and surjectivity of the coefficient covers transfer that uniform Cauchy estimate to the chosen representative. This step asserts no common lift of a list of quotient classes.

Choose $\chi\in C_c^\infty(U)$ equal to one near all coordinate projections of $K$, and put $b=\chi^{\otimes n}$. Embed the support of $\chi$ inside a period interval. Consider the continuous multilinear forms

$$
 (\phi_1,\ldots,\phi_n)\longmapsto
 \langle b f_\epsilon,\phi_1\otimes\cdots\otimes\phi_n\rangle
 \tag{UC331.3}
$$

on the product of the smooth real circle spaces, indexed by $a,t,\epsilon$ on this patch, $0<\epsilon\le\epsilon_0$. They are pointwise bounded by the Cauchy property and positive compact continuity. Here are details of the uniformity step. The closed sets where **every** form has absolute value at most $j$, for positive integers $j$, cover the complete metrizable product. The nested closed balls proof of Baire applies (otherwise choose successively inside the previous interior and outside the next set with radii tending to zero, contradicting completeness). Some set contains a product neighbourhood. Taking the alternating sum over the corners of a translated box inside that neighbourhood bounds each form on a product neighbourhood of zero by $2^n j$. Rescaling gives one bound $C\prod_i\|\phi_i\|_{C^q}$ with finite $q$.

Apply this estimate to sines and cosines. Each Fourier coefficient is uniformly Cauchy, and all are bounded by $C'(1+|k|)^{nq}$. For $s>nq+n/2$ the squared majorant is summable with the $H^{-s}$ weight. A finite set of coefficients handles the head and that summable bound handles the tail. Thus $b f_\epsilon$ converges uniformly in a fixed negative Sobolev order. Localizing back to Euclidean space preserves the bound, by multiplying a test by a cutoff inside the period box and using integer Sobolev norms with $s$ rounded up. Outside $b=1$ the distance from $K$ is positive. Transposing each Gaussian jet against a fixed support cutoff gives arbitrary power decay there even in $L^2$, by Gaussian tails against the polynomial loss. Consequently $f_\epsilon$ converges in $H^{-s}(\mathbb R^n)$.

It remains to remove the heat operator from the given history. For $h=\partial_a^\alpha u_\epsilon$ with $\|h\|_{H^{-d}}\le C\epsilon^{-A}$ put $F=H_\tau h$. For an integer $N\ge1$,

$$
 \left\|h-\sum_{j=0}^{N-1}
        \frac{(-\tau\Delta_x)^j}{j!}F\right\|_{H^{-d-2N}}
 \le \frac{\tau^N}{N!}\|h\|_{H^{-d}} .
 \tag{UC331.4}
$$

Indeed $1-e^{-x}\sum_{j<N}x^j/j!$ lies between zero and $x^N/N!$ for $x\ge0$, by integrating its derivative. Apply this with $x=\tau|\xi|^2$. Choose $2N>A$. Since $F$ converges in $H^{-s}$, every positive-degree term tends to zero in $H^{-s-2N}$. Thus $h$ has the same limit in $H^{-\max(d,s)-2N}$. This is the needed uniform statement about the unsmoothed input.

Conversely if $h$ converges in $H^{-s}$, then

$$
 \|H_\tau h-h\|_{H^{-s-2}}\le\tau\|h\|_{H^{-s}} .
 \tag{UC331.5}
$$

This follows from $1-e^{-x}\le x$. It gives the same endpoint for every joint test, uniformly over bounded sets of tests on fixed compact supports. For parameter-dependent tests apply Leibniz at each depth. The quadratic bound concerns smoothing alone. Convergence of $h$ may be much slower. Limits of the jet rows are compatible derivatives by integrating the next row on a smaller box in a common weaker order. The limit is supported in $K$ by testing outside it. Products of independent profiles determine the limit uniquely by the same localized Fourier expansion. This proves 1. In particular $\sim_G$ preserves $L$ and its endpoint. Smooth response convergence implies membership in $L$ with the same endpoint, by the compact convergence and tails just used.

## 3. A smooth replacement for the stronger test

Suppose $u\in S_n$, $n>0$. Then $f_\epsilon=G_\epsilon u$ converges in the Schwartz space, also after each ordinary derivative. Indeed we have convergence on compacts, and on the complement of a fixed compact neighbourhood of $K$ the separated Gaussian tail estimate in §2 absorbs every polynomial weight and every prescribed mixed derivative. The endpoint is smooth and compactly supported. Its Fourier transform and those of the ordinary rows are therefore limits with uniform Schwartz bounds. Here Fourier transformation uses $e^{-ix\cdot\xi}$, with the usual inverse factor $(2\pi)^{-n}$. The bounds follow directly by integration by parts and weighted integrability.

Choose a real radial smooth cutoff $\theta$ equal to one on the unit ball and zero outside the ball of radius two. Let $P_\epsilon^{\rm low}$ have multiplier $\theta(\sqrt\epsilon\,\xi)$. Take a smooth compact cutoff $c$ in $U^n$ equal to one near $K$, and set

$$
 v_\epsilon=c P_\epsilon^{\rm low}u_\epsilon,\qquad
 \widehat{P_\epsilon^{\rm low}u_\epsilon}
 =\theta(\sqrt\epsilon\,\xi)
        e^{\epsilon^2|\xi|^2/2}\widehat f_\epsilon .
 \tag{UC331.6}
$$

Choose invariant support neighbourhoods and cutoffs for the finite slot symmetries when needed. The positive exponential is bounded by $e^{2\epsilon}$ on this support. On fixed frequencies the multiplier tends to one uniformly on compacts. The Schwartz bounds give uniformly integrable tails after multiplication by any fixed power of frequency. Fourier inversion proves convergence of $v_\epsilon$ to $\sigma u$ in all spatial and ordinary jets, on one common compact support.

**Admission.** The cutoff multiplier and each $D$ derivative are uniformly bounded and supported in $|\xi|\le2/\sqrt\epsilon$. Hence this map preserves the moderate graph and the original rapid ideal by the product rule and boundedness of multiplication by $c$ on each fixed Sobolev space. At each ordinary point jet apply UC304.1 to the input on the band $|\xi|\le\epsilon^{-1}$, which contains this support for small width. The common exponent and order over all $D$ derivatives then hold without a frequency restriction on the output, including after the compact cutoff. Thus UC307.4 admits $v$ in $E$. All operations here are local constructions on common represented patches.

**The correct equality.** Without $c$ the observed difference is the Fourier tail $(1-\theta(\sqrt\epsilon\,\xi))\widehat f_\epsilon$. Uniform Schwartz bounds imply decay faster than every power of $\epsilon$ in every fixed spatial sup norm with derivatives, also after ordinary derivatives. The extra term from $1-c$ is rapid. Indeed the kernel of $P_\epsilon^{\rm low}$ is a Schwartz function dilated by $\sqrt\epsilon$ with its mass normalization. Off the support neighbourhood, transposition uses only finitely many derivatives at any given row. Arbitrarily many powers of the separated dilation dominate their losses, including polynomial weights at infinity. Convolution with the unit Gaussian preserves this estimate.

To recover regulator jets of the observed difference, fix one of its ordinary and spatial derivatives $h$. It is rapid in values and all $D$ derivatives are moderate by the graph bounds and (UC331.1). Write $q=\log(1/\epsilon)$. For $0<\delta<1$ the absolute first $q$ derivative is at most

$$
 2\delta^{-1}\sup_{[q,q+\delta]}|h|+
 \delta\sup_{[q,q+\delta]}|\partial_q^2 h| .
$$

For a requested decay power choose $\delta=\epsilon^B$ with $B$ exceeding that power plus the second-derivative loss. The first term is then rapid to the requested order as well. Induction yields all mixed rapid estimates. Thus $v\sim_G u$. In general we have no such conclusion in the original equality. If an entry is $\sim_G$ equivalent to a smooth-converging compact family, Gaussian averaging of the latter converges in all ordinary and spatial jets by (UC331.5) or Taylor's formula. This gives the converse in 2. The argument includes scalars by taking $v=u$.

## 4. Families, subobjects and the test quantifiers

For clarity the two domains are images with endpoint rows in the real liquid heart. For $L$ adjoin to the moderate graph, for each ordinary jet on each compact patch, a continuous row on the patch times $[0,\epsilon_0]$ in a fixed negative Sobolev space. The row equals that jet at positive width, using weaker orders as necessary. For $S$ adjoin the corresponding local continuous scalar rows for every ordinary and centre derivative of (UC331.1), with the centre boxes included in the compact patch. Take the same compatible stages as in 126, with the additional closed linear equations on positive compact width intervals exhausting the punctured interval. The positive-width Gaussian map is continuous there by transposition. These complete graph stages use the stated sup norms. The rows at zero are unique by density. Use the filtered choices of orders and supports, compatible rows at all parameter depths, local covers, and take images in the original moderate quotient intersected with $E$ as in UC328 §4. Endpoint targets use the corresponding compatible ordinary rows of compactly supported distributions or smooth functions. Restricting to width zero is continuous on the added rows. The support and jet arguments in §2 identify its target. Rapid changes have zero endpoint in a common weaker order, and observed rapid changes have zero smooth response. Thus the endpoint maps descend through the liquid images. On any common lift the stated convergence criteria are equivalent to continuity up to the endpoint by compactness, including continuity on the coefficient test in the row norms.

For example the intersection, over all fixed product profiles, of inverse images of $R$ in $E_n$ is precisely $L_n$. To check it, evaluate on compact projective coefficient tests and work locally with represented lifts of the original graph. The argument before (UC331.3) and the uniform proof after it produce the added rows on the given lift. This argument first takes the joint compact supremum for each test and **then** uses Baire. Convergence for singleton settings with no uniformity would not suffice. Conversely the estimates of §2 produce the required $R$ rows directly. Compact projectives detect equality of these subobjects. The identical image argument with all centre variables retained identifies the inverse image of $R$ under the moving experiment with $S_n$. We use neither projectivity of arbitrary profinites nor point detection of liquid maps.

The operations below are restrictions of actual maps on $E$. The linear constructions on represented stages are continuous by the displayed estimates, allowing weaker orders at finite depth. In particular the smooth replacement uses the compact response seminorms and the separated tails controlled by the moderate seminorms. For bilinear operations the estimates apply jointly on pairs of fixed stages, with finite sums of products of the seminorms in each requested row. They therefore give the corresponding liquid maps as in UC307 §4, by passing through the stage tensor maps and the right exact tensor on the images. The calculations with replacements can equivalently be done on the joint observation image of UC325. For the transfer back to $L$, (UC331.4) uses a fixed $N$ once the moderate row of the output stage is given. Neither endpoint map requires a choice of global smooth replacement.

## 5. Which entries can be paired with every partner?

Let $u\in S_n$ and $v\in L_m$. The independent exterior product of any two entries in $L$ belongs to $L$, with the exterior product of the limiting distributions. For fixed negative orders the Fourier product bound follows from

$$
 (1+|\xi|^2+|\eta|^2)^{s+t}
 \ge (1+|\xi|^2)^s(1+|\eta|^2)^t,\qquad s,t\ge0 .
$$

Apply it to the difference of two products and use the ordinary Leibniz rule. Thus we can group the unrestricted partners before making any cross pairs.

Replace $u$ by its smooth-converging family from §3. By UC325 this preserves $\sim_G$ of the output under every allowed matching. By §2 it consequently preserves membership in $L$ and the endpoint. For the replacement, denote paired coordinates on the smooth side by $x$, their partners by $y$ and the respective remaining coordinates by $z,w$. Write $F_\epsilon(x,z)$ for the smooth side and $v_\epsilon(y,w)$ for its partner. Integrating the smooth side first gives

$$
 B_\epsilon(y,z)=\int F_\epsilon(x,z)
             \prod_i K_{i,\epsilon}(x_i-y_i)\,dx .
 \tag{UC331.7}
$$

Each $K$ is $\kappa_\epsilon$ or the actual Wick propagator $P_\epsilon=P_0*\kappa_\epsilon$, where $P_0(x)=|x|/2$. All paired coordinates are distinct. On compact $y$ sets, $B_\epsilon$ converges with all ordinary and spatial derivatives to the formula using $\sigma u$ and respectively $\delta_0,P_0$. In fact write the kernel action as Gaussian smoothing in the paired variables after acting by $\delta_0$ or $P_0$. Move the derivatives onto $F_\epsilon$ by translation. Before smoothing the functions and every such derivative have at most a fixed polynomial growth in $y$, from the linear factors of $P_0$ and common compact supports. On compacts they converge by the same integral estimates. Scaling the Gaussian to unit width and splitting off a large tail proves the assertion uniformly. The surviving $z$ support stays compact.

For a test $\psi(z,w)$ the output pairs $v_\epsilon$ with

$$
 (y,w)\longmapsto \int B_\epsilon(y,z)\psi(z,w)\,dz ,
$$

with an auxiliary cutoff equal to one near the partner support. In $H^s$ on the partner side, the norm is bounded by finitely many compact smooth seminorms of $B_\epsilon$ times $\|\psi\|_{H^b}$ for sufficiently large integer $b$, by the product rule, compact integration and Sobolev embedding. The estimate also holds for differences and all ordinary jets. Take $s$ at least the convergence order of the partner row. This proves convergence in $H^{-b}$ of the result, with precisely the endpoint asserted in 3. If no slots remain use the absolute value. All signs are the original slot signs.

Conversely use as partners the moving unit points in complementary parity, one per slot. These constant-in-width entries are in $L$, with the same distributional endpoints. A centre jet is a translated derivative of a point mass, continuous in sufficiently weak Sobolev order by Fourier domination. Admission follows from UC325 §1. The joint scalar experiment of that section is a matching across the two groups, or the indicated finite signed combination in the graded case. Its value up to the nonzero fixed factor is $G_\epsilon u$ with **all** centre parameters. The hypothesis forces this plot into $R$. This is exactly the defining test of $S_n$. For scalars the two domains are $R$ and the empty matching suffices. This proves 3. The necessity uses the Gaussian channel. No Wick-only converse is needed.

## 6. Quantum composition and controls

For inputs in $S$, use smooth replacements on a common support patch. Replacements respect $\sim_G$ through the operations by UC325. Exterior products of smooth-converging families converge smoothly. A contraction internal to such a family also converges smoothly. For two paired coordinates pass to $h=x_i-x_j$ and $b=x_j$. Integrate against the normalized Gaussian in $h$ or against $P_\epsilon(h)$. In the first case set $h=\epsilon z$ and use the integrable unit Gaussian. In the second case $P_\epsilon\to P_0$ uniformly since $P_0$ is Lipschitz. Integration in $b$ and surviving derivatives are controlled by the compact support and smooth convergence. The limiting Gaussian operation integrates the restriction at $h=0$ in $b$. The limiting Wick operation integrates against $|h|/2$. Ordinary jets pass by the same argument. Spatial derivatives commute with convergence. These outputs are in $S$ by §3, and so are the original outputs by their observed equality. The rule covers each legal matching separately. It never requires a singular diagonal restriction of the general partner in §5.

In particular, on smooth compact endpoints define $d_0$ by the free spatial differential, $\Delta_0$ by the signed even–odd diagonal contractions and $B_0$ by the even–even Wick contractions above. Use [111 §§3–4](RENORMALIZED_QUANTUM_STRUCTURE_111.md) with its signs, $W_0=\exp(\hbar B_0)$, $Q_0=d_0+\hbar\Delta_0$ and $\mu_{Q,0}=W_0\mu_{\rm cl}\bigotimes W_0^{-1}$. We have proved

$$
 \sigma Q=Q_0\sigma,\qquad
 \sigma W^{\pm1}=W_0^{\pm1}\sigma,\qquad
 \sigma\mu_Q=\mu_{Q,0}\bigotimes \sigma .
 \tag{UC331.8}
$$

Every compact smooth endpoint family has a constant-width lift in $S$, with common compact support locally and joint continuity of all jets. This follows from UC304.1 and ordinary Gaussian approximation. Thus the identities $[d_0,\Delta_0]=0$, $\Delta_0^2=0$, $Q_0=W_0 d_0 W_0^{-1}$ and $Q_0^2=0$, the graded product identities and the disjoint diagrams follow by lifting inputs and applying the corresponding identities on $E$. This also proves the identities on coefficient plots. The constant-width lift need not preserve quantum products. The unit reads as one. Each paired deletion lowers arity by two, compensated by the formal factor of weight two. The argument is finite at each weight and passes to the split completion. Extension along open inclusions preserves all conditions by compact support and separated tails. Ordinary parameter pullbacks and differentiation commute with both endpoints by their defining rows.

**Hostile checks.**

* On one interval take the even and odd inputs $\sqrt\epsilon\,\delta_0$ in separate slots. They belong to the completed model by UC304.1 and both have zero endpoint in $L$. Their Gaussian cross contraction equals $\epsilon\kappa_\epsilon(0)=(2\pi)^{-1/2}$. Neither passes the smooth response test. With both slots even and the first point replaced by its second spatial derivative, the Wick contraction gives the same constant since $P_\epsilon''=\kappa_\epsilon$. Thus even two smooth **limits** cannot be substituted on the whole of $L$.
* Take the fixed even pair concentrated along the diagonal with density $\rho(x)\,dx$ for a smooth compactly supported $\rho$. The limiting product reading is $\int\rho(x)\phi_1(x)\phi_2(x)\,dx$. Independent averaging profiles retain this correlation. Multiplying the two marginal readings would lose it, as two disjoint profiles of positive marginal mass show for a probability density.
* The domains differ even at zero endpoint. The even input $\epsilon^2\delta_0$ has a Gaussian response tending uniformly to zero, while its first centre derivative at one width from zero has fixed nonzero magnitude. Pairing it with a moving odd point therefore fails the $R$ test. Requiring only continuous values without their ordinary jets would change the result.
* In arity zero the factor $\epsilon$ belongs to $S_0$ with zero endpoint. An additional factor $\epsilon^{-1}$ lies outside $L_0$ and yields one. Arbitrary continuations from $E$ still require the history criterion of UC325.

**Scope.** This gives a distributional endpoint test, the exact domain for one side of arbitrary cross matchings against distributionally convergent partners, and a quantum endpoint algebra on that domain. It does not classify all pairs of singular partners that can be composed, assert maximality among internally closed algebras, or prove new Weiss descent or a derived equivalence for the endpoint. The operational replacement in §3 concerns the Gaussian equality only. The original degree-two comparison remains separate.

## Frozen inputs

Protected parent 428e4c73e9813364dde5080309b53c37b897cf8f. These Git blobs bind the inputs.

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
| UC328 | e1dbe78ba023c7692fb201e5d68a006cd0221e61 |
| UC330 | d3a71b91bd9f54b74bd6b2fd3ec7a4d49701c391 |
