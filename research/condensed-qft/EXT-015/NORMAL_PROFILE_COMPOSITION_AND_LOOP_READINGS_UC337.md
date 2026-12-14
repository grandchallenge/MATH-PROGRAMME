# EXT-015 follow-on / UC337 — the collision data that close a loop

**Candidate theorem in ZFC.** Component endpoints can lose a finite contact on a forced cycle of [UC334](MARKED_TERMINAL_COMPOSITION_AND_CYCLES_UC334.md). On the class below, retain the full shape of the response at distances measured in units of the common width. Its leading profile suffices at critical scaling. At integral deficit $j$ one needs the width expansion through order $j$ for the finite coefficient. These records compose for arbitrary connected finite labelled diagrams in the class, including branching, and are separated by actual closed readings. The class requires one common collision scale at each vertex and tests the actual outgoing responses.

## 1. What is recorded?

Use [UC307](JOINT_SCALAR_EXTENSION_UC307.md) on an open $U$ of the physical line, real liquid modules for fixed $0<p\le1$, ordinary smooth parameters, compact coefficient tests on represented covers, the original mixed rapid relation and common compact physical support stages locally. Extend by zero. All estimates are uniform on chart compacts and coefficient plots and apply after each ordinary parameter derivative. Work before passing to quantum cohomology, term by term in the split weight completion. Use independent labelled entries, distinct slots and the signed pair conventions of [111](RENORMALIZED_QUANTUM_STRUCTURE_111.md).

A vertex has $d\ge1$ slots, partitioned into incoming and outgoing slots. Each outgoing slot has a prescribed kernel $K_i$, either $\kappa_\epsilon$ (Gaussian of variance $\epsilon^2$, even–odd pair) or $P_\epsilon=(|\cdot|/2)*\kappa_\epsilon$ (Wick, even–even pair). Each edge joins one output to one compatible input, using that output kernel exactly once. An unjoined output keeps its prescribed kernel for a later join. Self-pairs and parallel edges are allowed. The assignment of directions is part of the interface here. It need not be forced by marks.

For the actual entry $u_\epsilon$, form the transfer $T_\epsilon$ by convolution with $K_i$ in each outgoing coordinate only, leaving every incoming coordinate alone. This is defined distributionally by compact support and is smooth in the outgoing variables. For the declared domain require a smooth transfer at positive width in **all** variables. Label the transfer coordinates $y_1,\ldots,y_d$, regardless of direction. Use $y_1=z$ and $y_i=z+\epsilon v_i$ for $i>1$, with $v_1=0$. Fix a real scaling index $\alpha$ and a nonnegative integer $N$. Require

$$
 A_\epsilon(z,v)=\epsilon^{d-1-\alpha}
       T_\epsilon(z,z+\epsilon v_2,\ldots,z+\epsilon v_d)
 =\sum_{j=0}^{N}\epsilon^j A_j(z,v)+o(\epsilon^N)
 \tag{UC337.1}
$$

in the Schwartz space of all $d$ variables, including $z$. Use continuous rows in this space for positive width and the normalized remainder extended by zero at width zero, with compatible parameter jets as in [126](COMBINED_PARAMETER_LIQUID_REALIZATION_126.md). The width variable is positive and small. As in [UC328 §4](SCALAR_READOUT_AND_UNIFORM_LIMITS_UC328.md), endpoint continuity does not require convergence of width derivatives. The original moderate graph still includes those derivatives. The record is $(A_0,\ldots,A_N)$ with its fixed slot types, order, reference slot and index. Leading coefficients may vanish. A change of index is not implicit.

This is a domain on the image of such lifts in $E$. It includes the differentiated Wick example in UC334.6. The linear tails of an arbitrary undifferentiated Wick response need not obey (UC337.1). There is no deletion of those tails by convention. Section 5 constructs nontrivial sources in the domain and verifies the original admission test.

**Result.** Consider a connected diagram with $V$ vertices, $e$ joined edges, $d_{\rm out}$ surviving slots of either direction, and $b=e-V+1$ independent graph cycles. Use a common $N$ and set

$$
 \lambda=\sum_i\alpha_i-b .
 \tag{UC337.2}
$$

For $d_{\rm out}>0$ the actual contracted entry has a transfer of type (UC337.1) at index $\lambda$. Its record is computed by §3 from the vertex records alone. If no slots survive, the actual scalar is

$$
 \epsilon^\lambda\left(\sum_{j=0}^N\epsilon^j c_j+o(\epsilon^N)\right).
 \tag{UC337.3}
$$

These operations agree under regrouping and changes of reference, with the prescribed signs. In particular we have the following rules.

* At $\lambda=0$ the terminal reading is $c_0$. At $\lambda>0$ it is zero.
* At $\lambda=-j$ for $0\le j\le N$, subtracting the negative powers gives the terminal reading $c_j$. A nonzero pole precludes the original uncorrected endpoint. The same expansion suffices at nonintegral deficit $-\lambda\le N$ by subtracting the strictly negative powers, leaving zero limit if no exponent is zero.
* For one open interface at fixed $\alpha,N$, equality of its records is equivalent to equality of finite coefficients after every connected closing continuation of total integral deficit $0,\ldots,N$ within this class. Two vertices with all slots paired already suffice for necessity. Arbitrary real indices for the testing partner and extension of the physical open to the line are allowed. For profiles supported over $U$ the partner tests can stay inside $U$.

For disconnected calculations keep the real powers and multiply the expansions before extracting a scalar coefficient. A closed component carries its scalar expansion, not a new open slot. The rule does not assign finite answers to remainders whose precision is insufficient.

## 2. Descent and actual edge operations

**Uniqueness on the original quotient.** Testing (UC337.1) against a compact test in $(z,v)$ costs only a fixed polynomial in inverse width per fixed test seminorm. Indeed the variable change contributes $\epsilon^{-(d-1)}$ to the integral in $y$, and each spatial differentiation of the rescaled test costs at most a further inverse power. For small width its $y$ support stays in a common compact. Transpose the outgoing kernels onto that test and insert a compact cutoff on the source support. A fixed finite number of their derivatives costs at most a polynomial there, including the actual Wick kernel. This gives the required estimate at any prescribed negative order of the input. The same proof applies after ordinary derivatives. Hence two admissible lifts differing by an original rapid change give a rescaled difference rapid against every such test. Taking the limit and successively dividing by $\epsilon$ proves equality of every coefficient as a smooth function, on the whole represented patch. We do not need the rescaling of an arbitrary rapid error to converge in all Schwartz seminorms. The domain requires existence of a controlled lift.

**Exact transfer rule.** Compute the positive-width labelled contraction by identifying the two transfer coordinates of each joined edge and integrating the common variable over the line. Keep the other transfer coordinates external. This gives the transfer of the actual output. In fact the outgoing kernels of the surviving slots commute with the contractions by transposition. For the joined slots first use a smooth approximate identity in each difference of transfer coordinates. In the original compact distribution pairing this convolves the corresponding $K_i$ with the approximate identity and tends to $K_i$ with all needed derivatives at each fixed positive width. On the transfer side the product of vertex transfers is Schwartz at that width, so the same limit is the identified integral. One may insert compact cutoffs on the incoming coordinates throughout, equal to one near their support. Thus the comparison works also for a self-pair of a correlated input. This procedure multiplies independent entries and smooth positive-width kernels only. The sole regulator in the result is the original $\epsilon$.

The signs throughout refer to a fixed labelled order. The formulas display the unsigned kernel part. Carry the Koszul sign for putting the slots and the odd deletions in that order, including when changing a cut. No independence of raw signs under an odd permutation is asserted.

## 3. The composition formula

Give each edge a single coordinate and each surviving slot its own coordinate. Denote the resulting set by $H$. In the open case choose one surviving coordinate as root. In the closed case choose any edge. Use

$$
 y_h=z+\epsilon v_h,\qquad v_{\rm root}=0 .
$$

For vertex $i$ let $a_i$ denote the coordinate of its chosen reference slot and let $L_i v$ list the differences $v_h-v_{a_i}$ in the other slots of that vertex. A loop may give duplicate coordinates or a zero difference. At the integrand level form the product of

$$
 A^{(i)}_\epsilon(z+\epsilon v_{a_i},L_i v)
 \tag{UC337.4}
$$

over the vertices. Integrate in the $v_h$ of internal edges, excluding the root if internal. In the closed case integrate also in $z$. Write $\mathcal I$ for these integrations. In the open case the external differences and $z$ are the new profile variables.

The powers are exact. In the open case the internal change gives $\epsilon^e$ and the vertex product contributes $\epsilon^{\sum\alpha_i-\sum d_i+V}$. Since $\sum d_i=2e+d_{\rm out}$ this is $\epsilon^{\lambda-(d_{\rm out}-1)}$ after integration. In the closed case the Jacobian is $\epsilon^{e-1}$, giving $\epsilon^\lambda$. The same count includes a single edge closing one vertex.

For the coefficient of order $j$ take

$$
 \mathcal I
 \sum_{\sum_i(k_i+l_i)=j}
 \prod_i
 \frac{v_{a_i}^{l_i}}{l_i!}
    (\partial_z^{l_i} A^{(i)}_{k_i})(z,L_i v).
 \tag{UC337.5}
$$

Use nonnegative indices and $0^0=1$. In particular a leading critical reading uses the profiles themselves. At higher orders the derivatives of the base dependence enter. Retaining just separate lists of width coefficients and ignoring the shifts would miss terms.

**Uniform estimates.** The combined difference map $v\mapsto(L_i v)_i$ is injective on root-fixed differences. If all local differences vanish, all coordinates at a vertex agree, and shared edges propagate equality throughout the connected graph. Thus $|v|\le C\sum_i |L_i v|$. For arbitrary $0\le t_i\le1$ and $0<\epsilon\le1$ this implies

$$
 1+|z|+|v|\le C'
     \prod_i(1+|z+t_i\epsilon v_{a_i}|+|L_i v|).
 \tag{UC337.6}
$$

The same argument works when only the base coordinate remains. Derivatives of the affine arguments have bounded coefficients. Consequently each Schwartz seminorm of the product, even with a fixed polynomial in $v$, is bounded by a finite sum of products of vertex seminorms. Integration costs finitely many extra powers of decay. Taylor expansion in the first argument of each factor through the remaining degree uses the integral remainder with these independent $t_i$. The discarded Taylor terms are $O(\epsilon^{N+1})$, and terms containing an input remainder are $o(\epsilon^N)$. This proves (UC337.5) in the claimed topology with all ordinary jets, including joint coefficient plots. The normalized remainders are continuous at zero by the same estimates.

A change of reference is the one-vertex open formula, with relabelled external variables. Equivalently it is an invertible linear change of relative coordinates and a shift of the base point by width times a difference. Group any connected subdiagram with a surviving interface into one entry by this rule. Its index subtracts precisely its own cycle count. The remaining cycle count plus that count is the original one, by subtracting its edge and vertex numbers. Exact positive-width contraction agrees with the ungrouped calculation and the expansions are unique. This proves equality of records in every order through $N$, including closure after cutting at any edge and every legal parenthesization. It also handles a forest of independent open blocks.

## 4. The liquid record and the scalar map

On the moderate graph stages adjoin (UC337.1) as closed linear rows. More explicitly take the coefficient rows in Schwartz space and one continuous Schwartz row on $[0,\epsilon_0]$ vanishing at zero for the remainder divided by $\epsilon^N$. Include the corresponding ordinary jets. Require the displayed equation on every positive compact width interval, tested distributionally. Transposition as in §2 makes these closed compatibility equations. Take compatible rows locally in parameters and common represented covers. The complete spaces of the added rows have their usual real liquid realization, as for the Schwartz rows of [091](LIQUID_PROFILE_RECORD_BRIDGE_091.md) and the endpoint graphs of UC331 §4. Take the image in the original moderate quotient and intersect with $E$. The quotient has exactly the original equality on that image.

Coefficient extraction is a continuous linear map on the added rows. By §2 it kills the kernel of passage to the quotient on common lifts, hence factors through the image in the liquid heart. In (UC337.6) each finite seminorm request costs finitely many rows on the input stages. The same estimates for the Taylor integral remainder control the added continuous remainder rows. The positive-width contractions on the original graph have the UC307 mixed estimates. Consequently the stage operations give the corresponding multilinear liquid maps, descending by right exactness of the tensor on the images and compatibility of the actual operations with $E$. Equivalently compare local lifts over compact projective tests as in UC331. No simultaneous splitting of an arbitrary quotient plot is used. Smooth pullback and ordinary differentiation work by the finite chain and Leibniz rules. Ordinary derivatives differentiate the formula in every input, keeping the width fixed.

In (UC337.3) the scalar belongs to $E_0$ by the actual contractions. A coefficient times any fixed real power is in $E_0$ by the scalar case of [UC304](POLYNOMIAL_BAND_HISTORY_CRITERION_UC304.md). Subtract the terms with $\lambda+j<0$ only when the expansion covers through degree zero. The residual is in the terminal domain $R$ by the uniform ordinary jet estimates. This is a scalar operation **after** the diagram has been computed. It does not divide an intermediate entry by its divergent part. Each deletion lowers arity by two and restores the usual weight when supplied with $\hbar$. No convergence in the formal parameter is needed. We do not assume that an isolated labelled term represents a full graded observable.

## 5. Actual kernels and separating partners

**A source of transfers.** At a vertex use physical coordinates $x_1,\ldots,x_d$, and let $B(z,v)$ be smooth, compact in $z$ inside $U$ and Schwartz in $v$, with the same bounds on every ordinary jet. Take a physical cutoff $c$ compactly supported in $U^d$ and equal to one near the diagonal above that common base support. Start with

$$
 \epsilon^{\alpha-(d-1)} c(x)\,
 B\left(x_1,\frac{(x_i-x_1)_{i>1}}{\epsilon}\right).
 \tag{UC337.7}
$$

Apply $\partial_{x_i}^2$ to the whole expression at each outgoing Wick slot. This includes all cutoff derivatives. Transposition makes its outgoing Wick convolution exactly Gaussian by $P_\epsilon''=\kappa_\epsilon$. An outgoing Gaussian slot already has that kernel. There is no condition on the incoming kernel beyond its slot type.

For source admission, each $D$ derivative of the scaled expression acts by a constant and the normal Euler operator on $B$ at fixed $x$. Its $L^1$ norm before the spatial differentiations is bounded by $C_k\epsilon^\alpha$ for each order $k$. Thus the differentiated expression has one finite negative order by Sobolev embedding and one polynomial loss for all $k$ at each ordinary depth. Continuous stage witnesses follow from positive-width smoothness and one extra inverse power for tail continuity, uniformly on compact coefficient tests. UC304.1 gives actual completed admission. Changing $c$ while preserving the indicated neighbourhood changes (UC337.7) by an original rapid error, by normal Schwartz tails with the same physical test order.

For each outgoing slot introduce an independent unit normal variable $g_i$ with the standard Gaussian law, and put $g_i=0$ in the other slots. The rescaled transfer is the Gaussian average of

$$
 B(z+\epsilon g_1,\ v+(g_i-g_1)_{i>1})
 \tag{UC337.8}
$$

up to an error rapid in all the stated Schwartz rows. Indeed before taking the average the rescaled cutoff is one except where the shifted relative variable has size at least a constant times inverse width on the support of $B$. Any Schwartz weight in $(z,v)$ is bounded by corresponding weights in the shifted variables times a fixed polynomial in $g$. Cutoff derivatives have uniform bounds there. This proves the error estimate after Gaussian integration. Taylor expansion in $\epsilon g_1$ with the same polynomial domination gives (UC337.1) to every fixed order. The leading profile is the convolution of $B(z,\cdot)$ with the possibly degenerate centred Gaussian of the differences $(g_i-g_1)_{i>1}$. This supplies a closed-computation example with arbitrary slowly varying base dependence.

**Separation.** Suppose two records of the same type first differ at degree $j\le N$, with difference $F(z,v)$. A second vertex with $d$ slots can close every slot of the first one, reversing the directions. Choose compatible parities. For each incoming slot of the first vertex choose an outgoing complementary Gaussian on the second. Each outgoing slot of the first already specifies its kernel. The second vertex can also realize prescribed compatible Wick outputs by the preceding construction. Use index

$$
 \beta=d-1-\alpha-j .
$$

The two-vertex closed diagram has $d$ edges and $b=d-1$, so its total exponent is $-j$. Use the same reference edge on the two sides, numbering the partner slots in the matching order. In (UC337.7) on the partner take $B(z,v)=\rho(z)\gamma(v-h)$ for $\rho$ smooth compactly supported and $\gamma$ the unit product Gaussian. For $d=1$ omit the relative variables. The partner's leading profile is $\rho(z)\Gamma(v-h)$ where $\Gamma$ is a centred Gaussian of strictly positive definite covariance, the identity plus the difference covariance in (UC337.8).

The difference of finite coefficients is, up to sign,

$$
 \int F(z,v)\rho(z)\Gamma(v-h)\,dz\,dv .
 \tag{UC337.9}
$$

All lower differences vanish. No unknown derivative of $F$ enters at that first different order. If every such integral were zero, testing in $z$ and translating $h$ would give zero Gaussian convolution in $v$ at each $z$. Its Fourier multiplier is everywhere positive. Fourier uniqueness gives $F=0$, a contradiction. For a family the same reasoning applies to the actual continuous coefficient and ordinary rows on a common represented test. Those rows are determined by their values, and the higher jets are their derivatives. Testing the image in these rows over compact projectives suffices. The use of scalar endpoint evaluations does not assert point detection of general liquid quotients.

For a test localized in any compact part of the line one can first extend the input from $U$ by zero on its compact physical support. The global transfer is unchanged. This allowance matters because an outgoing propagator can sample the complement of the original open. If the record is supported in $z$ inside $U$, take $\rho$ inside $U$. In particular a path with an incoming reference has this support. For $j=0$ the separating test itself is critical, with no subtraction. For $j>0$ two identical lists of lower coefficients give identical poles in this experiment, so their **difference** already has an ordinary finite limit. This proves the separation assertion. It is an operational minimality result for the stated class of tests, without a lower bound on storage or any reconstruction of bare sources.

## 6. Loops and hostile controls

**Paths.** Use incoming reference $z$ and one outgoing slot. For successive records $A,B$ the exact rescaled composition is

$$
 (A\star_\epsilon B)(z,v)
 =\int A_\epsilon(z,s) B_\epsilon(z+\epsilon s,v-s)\,ds .
 \tag{UC337.10}
$$

The leading operation is convolution at fixed $z$. Closing takes the integral at $v=0$ with the power $\epsilon^{\sum\alpha_i-1}$. Thus one can retain the varying shape through a sequence of joins and close at any cut. For the UC334.6 diagonal factors the actual transfers have $A_0(z,v)=\rho(z)\kappa_1(v)$ and no higher terms. This holds also for a twice differentiated outgoing Wick slot. At $\sum\alpha_i=1$ a path of length $q$ gives the integral of the product of its densities divided by $\sqrt{2\pi q}$. This recovers exactly the lost critical contact, including a self-pair.

**An invisible shape.** Choose real even Schwartz $f$ whose Fourier transform is smooth, nonnegative, nonzero, compactly supported away from zero. All polynomial moments vanish by differentiation at zero frequency. Use (UC337.7) for a path with $B(z,v)=\rho(z) f(v)$, exponent $1/2$ and outgoing Gaussian. Its response profile $\rho(z)(f*\kappa_1)(v)$ is nonzero and still has every moment zero. Give the closing partner the same exponent and density, with $f$ replaced by $\kappa_1$. Both individual marked endpoints vanish. Indeed the marked Gaussian response has a factor $\epsilon^{1/2}$ after testing the incoming variable by setting $z=y-\epsilon v$ at fixed outgoing centre $y$. Each further centre derivative falls on the smooth density and test in that expression. Thus a finite weaker order per derivative suffices. The cutoff errors are rapid. Nevertheless the closed reading is, up to sign,

$$
 \int \rho(z)^2\,dz\ \cdot\
      (f*\kappa_1*\kappa_1*\kappa_1)(0)\ne0
$$

for nonzero $\rho$, by Fourier inversion and positivity on the frequency support of $\widehat f$. Replacing the first vertex by zero preserves its endpoint and the entire list of normal moments but changes the answer. In particular even all such moments cannot replace the profile.

**The shift can supply the entire finite term.** Take two paths at index zero from (UC337.7), again with incoming reference and Gaussian output. Choose $B(z,v)$ respectively $\rho(z)\kappa_1(v-a)$ and $\sigma(z)\kappa_1(v-b)$ for fixed offsets $a\ne b$. The leading normal Gaussians have variance two and the positive-order coefficients vanish. In the closed calculation put $H=\kappa_2(a+b)$, with subscript denoting standard deviation. The coefficient of the inverse width is $H\int\rho\sigma$. The constant coefficient is

$$
 \frac{a-b}{2}H\int\rho(z)\sigma'(z)\,dz .
 \tag{UC337.11}
$$

Indeed the product of the two normal Gaussians at $s$ and $-s$ has mass $H$ and mean $(a-b)/2$ by completing the square. The first base shift in (UC337.10) gives (UC337.11). Reversing the cut negates the mean and transfers the derivative by integration by parts. Choosing $\rho=\sigma'$ for a nonconstant compact smooth $\sigma$ eliminates the pole while leaving a nonzero ordinary limit. This is a failure of freezing the base point too early even in a calculation with no surviving divergence.

**Precision and scope.** To see the precision threshold, multiply the first vertex of a nonzero critical example by $\epsilon^{N+1}$ leaving its assigned index fixed. Its record through order $N$ agrees with zero. Decrease the partner index and actual scaling power by $N+1$. At deficit $N+1$ the finite answer distinguishes the two first vertices. Such a test lies outside the order $N$ claim. Likewise the proof does not give a profile expansion for every member of the mixed domain of UC334. It imposes no analytic continuation, no preferred finite scheme across arbitrary regulator changes, and no unrestricted singular product. The result concerns labelled diagrams with the specified directions and actual one-scale transfers. Signed sums can be formed at common precision. General quantum closure of this new class, extension to nonconcentrated Wick channels and the original degree-two comparison remain separate.

## Frozen inputs

Protected parent 88e1841cc97faf6ef5c5c9d73884b17f6dbdb98f. These Git blobs bind the inputs.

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
| UC331 | 122f9c9b0101e392d6225faff210b68d814afe0e |
| UC333 | 3a269b017a312556c887e42b984a32e5d3fb8f8b |
| UC334 | 05410f0fc4e7c0cdebedc9d73cf0288bd22901ec |
| UC336 | d71c9eb9fa5adaf5c2efbe00ec0f5ef0d328a910 |
