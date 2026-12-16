# EXT-015 follow-on / UC334 — which diagrams can be computed from their endpoints?

**Candidate theorem in ZFC.** For the free scalar on the line, mark the individual slots whose moving Gaussian responses converge smoothly, jointly in the marked variables with distributional control in all other positions. Singularities may remain at the unmarked positions. We characterize exactly the finite labelled diagrams of Gaussian and Wick pairings for which these endpoints always suffice. The criterion allows some loops. A directed cycle of forced pairings can retain a nonzero contact value even when every entry along that cycle has zero endpoint.

## 1. What is given?

Use the joint object $E$ of [UC307](JOINT_SCALAR_EXTENSION_UC307.md), real liquid exponent $0<p\le1$, ordinary smooth parameter charts, compact profinite coefficient plots on represented covers and the original mixed-jet rapid equality. The physical open $U$ lies in the line. Work on locally common compact support stages and compact parameter boxes inside larger charts. Extend by zero. Every estimate below includes the supremum over the coefficient test and parameter box. The ambient moderate bounds give some finite negative Sobolev order and polynomial width loss per mixed jet. Write $D=\epsilon\partial_\epsilon$ for normalized width differentiation. No endpoint convergence of $D$ derivatives is required.

For a partition into marked slots $I$ and unmarked slots $J$ define

$$
 F^I_\epsilon(y,z)
 =\left(\prod_{i\in I}\kappa_\epsilon*_{i}\right)u_\epsilon(y,z),
 \qquad \kappa_\epsilon(x)=(2\pi)^{-1/2}\epsilon^{-1}
                      \exp(-x^2/(2\epsilon^2)).
 \tag{UC334.1}
$$

Here $z$ denotes the positions in $J$. For every ordinary and centre jet require convergence locally uniformly in the ordinary parameters and $y\in U^I$ in a fixed $H^{-s}(\mathbb R^J)$, with $s$ allowed to depend on the jet and the patch. Call this domain $M_{I|J}$, and call the limit its endpoint. For $J$ empty use absolute value. Each $M_{I|J}$ is the inverse image of $L_J$ of [UC331](AVERAGED_PROBES_AND_TERMINAL_DISTRIBUTIONS_UC331.md) under the moving complementary point experiment in the marked slots. This is an actual map on labelled entries by [UC325 §1](SHARP_GAUSSIAN_SCALAR_OBSERVATION_UC325.md). Thus no marks gives $L$ and all marks gives $S$. The endpoint lies in the compatible ordinary rows of smooth families of distributions, in the specific varying-order sense of (UC334.1). Its support lies in the original stage support, by testing on boxes disjoint from it and using the Gaussian tail. The scalar object is $R$ of [UC328](SCALAR_READOUT_AND_UNIFORM_LIMITS_UC328.md).

A diagram has finitely many vertices, one independent entry per vertex. A slot occurs in at most one edge. A Gaussian edge joins an even and an odd slot with kernel $\kappa_\epsilon$. A Wick edge joins two even slots with kernel $P_\epsilon=P_0*\kappa_\epsilon$, $P_0(x)=|x|/2$. Multiply by each pair kernel and delete its two coordinates. Unused slots keep their marks. These are the labelled terms of the independent operations, with a fixed deletion order and the Koszul signs of [111](RENORMALIZED_QUANTUM_STRUCTURE_111.md). Equivalent orders are compared after transporting the signs of the ordered contractions. No raw multiplication of overlapping singular counterterms or repeated use of one slot is allowed.

**Universal criterion.** On any nonempty $U$, the following are equivalent.

* For all allowed entries the output belongs to the indicated mixed domain on surviving slots, with endpoint determined by the input endpoints alone.
* Every edge has at least one marked end. Direct each edge with exactly one marked end **from that end to the unmarked end**. This directed graph on the vertices has no directed cycle, including a self-loop. Edges with both ends marked impose no direction.

In fact failure of the second condition permits two assignments with identical component endpoints and different finite output endpoints. The obstruction concerns the universal guarantee on the labelled diagram. Some specific inputs can still work. A signed sum could cancel particular terms. An empty physical open has only scalars.

**One-side criterion.** For an entry in $L$ the condition $M_{I|J}$ is equivalent to obtaining an $L$ output under every matching from any subset of $I$ to independent distributionally convergent partners, with all remaining slots read in $L$. Allow additional ordinary parameters and pullbacks, as in UC331. The test can even prescribe a legal kind of edge for each slot when all of $I$ are tested at once. The stronger output control in the universal criterion is what makes repeated use possible.

## 2. Forgetting marks and changing the averaging width

All statements are on actual represented graphs. Constants and orders below can be chosen per finite request, including any finite list of lower derivatives. Outside a fixed compact neighbourhood of the marked projection of the support, Gaussian tails give arbitrary powers of decay in width and position, in some fixed weaker order in $J$ per jet. Indeed, test in the remaining variables and insert a compact support cutoff before applying the negative Sobolev bound of the input. Each derivative of the Gaussian factors costs a polynomial in inverse width against a separated Gaussian. This also applies when any Gaussian widths lie between $\epsilon/\sqrt 2$ and $\epsilon$.

**Forgetting marks.** Let $I=A\sqcup B$. For a fixed ordinary and $A$ centre jet put $h_\epsilon$ equal to that jet of $F^A_\epsilon$, a distribution in $B,J$ with a polynomial bound $C\epsilon^{-d}$ in a fixed negative order. The corresponding jet of $F^I_\epsilon$ converges as a distribution in $B,J$ uniformly on compact $A$ centre patches. Indeed local uniform convergence in the $J$ order gives convergence in $L^2$ in bounded $B$ regions in that same weaker order, and the tails just estimated control the exterior. This mixed norm bounds the joint negative norm. But this jet is heat smoothing of $h_\epsilon$ in $B$ alone at time $\epsilon^2/2$. Apply (UC331.4) with multiplier variable $\epsilon^2|\xi_B|^2/2$, using $|\xi_B|\le|\xi_{B,J}|$ and $2N>d$. Thus $h_\epsilon$ has the same distributional limit in a fixed weaker joint order. This proves the forgetful assertion, including compatibility of the endpoints. Extra marks genuinely strengthen the test.

**Halving the variance in selected marked slots.** We will need to pair two marked slots of a single entry. Shrinking the widths in any selected subset to $\epsilon/\sqrt2$ leaves all endpoint conditions and limits unchanged. Here is a proof that allows the weak orders to vary between spatial derivatives.

Take one ordinary jet and Fourier transform in $I$ alone with phase $e^{-ix\cdot\xi}$. For the unsmoothed jet $h_\epsilon$ and fully smoothed jet $f_\epsilon$ we have

$$
 \|\widehat h_\epsilon(\xi)\|_{H^{-b}_J}
      \le C\epsilon^{-d}(1+|\xi|)^b,\qquad
 \|\widehat f_\epsilon(\xi)\|_{H^{-s_N}_J}
      \le C_N(1+|\xi|)^{-N}.
 \tag{UC334.2}
$$

The first bound follows by testing against a cut-off exponential times a spatial test in $J$, enlarging $b$ to an integer. For the second integrate by parts in the marked coordinates using the uniform bounds on their derivatives and separated tails. A single $s_N$ suffices for each finite $N$. Work in the weaker of the two orders. The partially narrowed multiplier is at most the geometric mean of the original Gaussian multiplier and one. Thus the narrowed Fourier norm is bounded by the geometric mean of the right sides. On $|\xi|>\epsilon^{-1/2}$ use $\epsilon^{-d/2}\le|\xi|^d$. For any requested number $r$ of centre derivatives choose $N$ large enough that

$$
 r+d+(b-N)/2<-|I|-1 .
$$

Hence the high-frequency inverse integral with those derivatives tends uniformly to zero. On $|\xi|\le\epsilon^{-1/2}$ the ratio to the original Gaussian multiplier lies between one and $e^{\epsilon/4}$. The second bound, with $N$ enlarged if needed, gives convergence of the difference to zero by integration. Fourier inversion proves the assertion with the same limit. Together with the tail bound this permits integration with polynomial weights. This proof imposes no single order on infinitely many marked derivatives.

## 3. A composition step with unused slots

Independent exterior products preserve the mixed domains with the union of marks. Their marked responses factor, and the negative Sobolev product estimate of UC331 §5 applies to each Leibniz term in the other variables.

Take two independent entries with responses $F_\epsilon(a,x;b)$ and $H_\epsilon(c;y,d)$, where positions before the semicolon are marked. Ordinary and coefficient parameters are suppressed. Pair all slots $x$ to the corresponding slots $y$. The marked coordinates $a,c$ and the unmarked coordinates $b,d$ remain. In the response of this output one first forms

$$
 B_\epsilon(a,y;b)
 =\left(\prod_{i\ {\rm Wick}} P_0*_{x_i}\right)
       F_\epsilon(a,x;b)\big|_{x=y}.
 \tag{UC334.3}
$$

The unused Gaussian factors in $x$ are already present in $F_\epsilon$. This is the exact positive-width computation because $P_\epsilon=P_0*\kappa_\epsilon$ and the kernels are even. Formula (UC334.3) converges locally uniformly with all $a,y$ and ordinary derivatives, in a fixed negative order in $b$ per request. For Wick coordinates move the derivatives onto $F_\epsilon$ by translation. The linear growth of $P_0$ is absorbed by the separated tails of §2. The limiting formula uses only the first endpoint.

For a test $\psi(b,d)$ the response of the joined entry, up to the prescribed sign, is

$$
 \left\langle H_\epsilon(c;y,d),
   \chi(y,d)\left\langle B_\epsilon(a,y;b),\psi(b,d)\right\rangle_b
 \right\rangle_{y,d},
 \tag{UC334.4}
$$

where $\chi$ equals one on a neighbourhood of the partner projection support. To verify the needed two-sided estimate, first fix the ordinary and unused centre derivatives. For one Leibniz term take a nonnegative integer $t$ at least the convergence order of the designated $H_\epsilon$ row. Choose $s$ large enough for the finitely many rows of the designated $B_\epsilon$ derivative through $t$ more $y$ derivatives near $\mathrm{supp}(\chi)$. There the inner test including $\chi$ has $H^t_{y,d}$ norm at most

$$
 C_\chi\max_{|\beta|\le t}\sup_y
       \|\partial_y^\beta B_\epsilon(a,y;\cdot)\|_{H^{-s}_b}
       \|\psi\|_{H^{s+t}_{b,d}} ,
 \tag{UC334.5}
$$

where the supremum uses only that compact $y$ projection and the designated jets are implicit. In fact each $y$ derivative lands on $B_\epsilon$ or the cutoff. Each $d$ derivative lands on the test or cutoff. Apply Sobolev duality in $b$, integrate the square in $d$ and use the compact $y$ volume. This proves (UC334.5) and its difference estimate. Applying the second distribution and taking differences now proves convergence in a fixed negative order in $b,d$. It also proves the endpoint formula and preservation of **all unused marks**, without asking for a bound uniform over derivative depth. The argument includes empty blocks.

This proves sufficiency of the one-side test by forgetting the unused marks. Conversely test all the designated slots against independent moving point partners in $L$. For a Gaussian edge use the complementary point. For a prescribed Wick edge use the even second derivative of the point. Since $P_\epsilon''=\kappa_\epsilon$, both experiments give (UC334.1) up to the fixed sign. These point families belong to $E$ by [UC304](POLYNOMIAL_BAND_HISTORY_CRITERION_UC304.md) and differentiation. They lie in $L$ since each centre jet of a translated point derivative is continuous in sufficiently weak fixed Sobolev order by Fourier domination. The $L$ result on all remaining positions, with the centre parameters, is precisely $M_{I|J}$.

## 4. Composing a diagram

**A pair of marked slots in the same entry.** In its marked response narrow the two corresponding widths as in §2. For a Gaussian edge set the two new centres equal and integrate over that common centre. For a Wick edge integrate over both centres against $P_0$ of their difference. These operations give exactly the output response at the original width in the unused marks. Indeed convolution of two Gaussians of variance $\epsilon^2/2$ has variance $\epsilon^2$, and the Wick case inserts the additional $P_0$. Fubini here follows by transposition at positive width on compact distributions with Gaussian tails. By §2 these integrals converge with all unused jets in fixed weaker orders. For the diagonal one uses uniform convergence in both centre variables on compacts in the same order, followed by separated tails. There is no restriction of an unmarked distribution to a diagonal. This step can be iterated for all doubly marked self-pairs.

**Order of assembly.** Assume the stated graph condition. Perform the doubly marked self-pairs. Choose a topological ordering of the remaining forced arrows by repeatedly removing a vertex without incoming forced arrows. Such a vertex exists since otherwise following predecessors in a finite graph would find a directed cycle. Orient each doubly marked edge between distinct vertices from earlier to later and forget its receiving mark by §2. All edges are now directed from marked to unmarked slots. Build the product in that order. When a vertex is added, perform **all** its incoming pairs at once using (UC334.3–5) with the entire earlier block as first input. Keep its outgoing marks and all other unused marks. If there are no incoming pairs take the exterior product. Induction gives the mixed output and a formula entirely in component endpoints.

All allowed assemblies give the same answer with the prescribed signs. At each positive width all paired slots are distinct. The underlying labelled integrals are contractions of one independent tensor against the product of the smooth edge kernels on compact supports, hence equal by transposition. Taking the proved unique endpoint preserves this equality. This argument covers nested assemblies for which each invoked step meets its hypotheses. Contracting a subgraph into one vertex may create a forced self-pair in the remaining diagram. In that case a mixed endpoint for that block alone need no longer suffice. The theorem guarantees an assembly from the original vertices.

**Liquid and formal interpretation.** The inverse images in §1 use the actual liquid maps of UC307 and UC325, and the closed endpoint graph rows of UC331 §4. The estimates of §§2–4 are continuous stage estimates. In (UC334.2) one may bound the geometric mean by the sum of the two stage seminorms after extracting the displayed frequency and width factors. Each requested order uses finitely many rows and the stated support bounds. The Gaussian tails supply the same continuity outside the compact centre boxes. Equations (UC334.3–5) give continuous bilinear maps before taking the stage images. Endpoints commute with coefficient pullbacks, ordinary pullbacks and differentiation by the compatible mixed rows. Original rapid changes have zero endpoint in some weaker order and all actual positive-width operations respect those changes by UC307. Local lifts therefore give the same outputs on common covers, and the stage tensor maps descend through the images by right exactness as in UC331 §4. No selection of a global representative or projectivity of arbitrary profinite tests is needed.

The empty product has scalar unit one. Extension under open inclusion commutes by compact support and the separated tails. Each prescribed deletion has the usual arity cost two, compensated when accompanied by $\hbar$ in total quantum weight. The calculation applies to each finite term at fixed weight. Hence sums whose terms meet the criterion inherit it with their own coefficients and signs. The labelled test does not remove the need to check which terms occur in a given projected operation.

## 5. Exact witnesses when the test fails

Work inside a compact interval in $U$. All examples below are fixed compact distributions times nonnegative real powers of the width, or independent products thereof. They lie in the completed image by the bound (UC304.1), since the normalized width derivatives of each scalar power have the same growth exponent. In particular they admit the actual positive-width operations. Each claimed nonzero limiting contact is also nonzero modulo the original rapid relation.

**An edge with no mark.** On the two slots take $\sqrt\epsilon\,\delta_p$ at an interior point $p$ on each side, with the prescribed parities. For a Wick edge replace the first point by its second spatial derivative. Their independent product is allowed even on a self-pair, where it is one two-slot input. Each involved vertex has zero endpoint after including its remaining factors as below. The pairing gives $\epsilon\kappa_\epsilon(0)=1/\sqrt{2\pi}$ before the overall sign.

**A forced cycle.** Choose a simple directed cycle of length $q\ge1$, admitting a loop of length one. For each vertex on it write $x_i$ for its outgoing marked coordinate and $z_i$ for its incoming unmarked coordinate. Choose a common nonnegative nonzero $\rho\in C_c^\infty(U)$ in the interval. Use the factor

$$
 u_{i,\epsilon}(x_i,z_i)
 =\epsilon^{1/q}\partial_{x_i}^{m_i}
        \big(\rho(z_i)\delta(x_i-z_i)\big),\qquad
 m_i=
 \begin{cases}
 0&\text{outgoing Gaussian},\\
 2&\text{outgoing Wick}.
 \end{cases}
 \tag{UC334.6}
$$

Each marked response is the scaled derivative of $\rho(z_i)\kappa_\epsilon(y_i-z_i)$. For a centre derivative of further order $j$, the unscaled $H^{-s}$ norm in $z_i$ is uniformly bounded for integer $s>j+m_i+1/2$. This follows from the integral of $(1+|\xi|^2)^{-s}|\xi|^{2(j+m_i)}$ and boundedness of multiplication by $\rho$. The positive power gives **zero endpoint at every vertex** in precisely the required mixed topology.

On pairing, both outgoing kernel types give the same Gaussian by two integrations by parts in the Wick case. Number indices cyclically. The cycle value before its overall sign is

$$
 \epsilon \int_{\mathbb R^q}\prod_{i=1}^{q}
       \rho(z_i)\kappa_\epsilon(z_i-z_{i+1})\,dz
 \ \longrightarrow\
 \frac{1}{\sqrt{2\pi q}}\int_{\mathbb R}\rho(t)^q\,dt>0 .
 \tag{UC334.7}
$$

For $q=1$ the formula is exact. Otherwise set $z_1=t$ and $z_i=t+\epsilon v_i$ for $i>1$. The Jacobian cancels the remaining powers. The dominating function is a constant times $|\rho(t)|$ times the product of the unit Gaussians on the differences with $v_1=v_{q+1}=0$. Its Gaussian integral is the convolution of $q$ unit Gaussians evaluated at zero, equal to $1/\sqrt{2\pi q}$. Dominated convergence proves the limit. Without the powers in (UC334.6) these vertices still have mixed endpoints. Indeed the translated point derivatives converge after Gaussian convolution by Fourier domination in the same negative orders. The cycle then diverges as the inverse width.

**Embedding either witness.** Occupy every other slot independently with a fixed nonnegative smooth nonzero compact bump on the same interval, using one common bump and the designated slot parities. Each extra Gaussian edge tends to the integral of its square. Each extra Wick edge tends to a strictly positive integral against $|x-y|/2$. Unused slots carry the smooth bump to the output. Since these are separate variables the values factor even when the vertices are shared. Compare with the assignment setting one of the zero-endpoint vertices identically to zero. Every component endpoint agrees and the second output is zero, whereas the first has a nonzero endpoint. These witnesses prove necessity on every failing labelled graph.

## 6. Controls and boundary

* A chain of the unscaled Gaussian diagonal entries from (UC334.6) passes the test. Joining two adjacent entries identifies their middle positions in the endpoint integral, giving the diagonal with density $\rho^2$ between the remaining ends. Closing those ends forces the cycle of (UC334.7). One cannot replace an arbitrary such closure by a trace on distributional endpoints.
* A triangle directed from the first vertex to the second and third and from the second to the third has an undirected loop but no forced directed cycle. Join the first two vertices, then take both remaining pairs together. The resulting endpoint is determined. The distinction depends on the marked slots and the forced directions.
* A single forced self-pair already occurs in the graded model. Take one even and one odd slot in (UC334.6) with $q=1,m_1=0$. The single even–odd contraction has the nonzero value in (UC334.7) in the even-then-odd convention. For a Wick self-pair use two even slots and symmetrize the $m_1=2$ input. In the swapped term the two derivatives act on $z_1$ and the density is $\rho(x_1)$. Its marked response still has zero endpoint by differentiating the translated density times a point distribution in the unmarked coordinate, with sufficiently weak order per derivative. Both terms have the same Wick value, since the second derivative of $P_\epsilon$ in either slot is $\kappa_\epsilon$. Thus this obstruction is visible for actual contractions as well as labelled integrals.
* A pair of marked slots in one entry is safe by the narrowed-width argument. If smoothness in those two coordinates were inferred from separate tests with the other coordinate treated as a distribution, the unscaled diagonal would pass each separate test. Its divergent Gaussian self-pair rules out that inference. Joint marking matters.

This proves the criterion for specified independent entries and finite labelled diagrams. It gives no classification of additional cancellations after graded summation, no subtraction prescription for failing cycles and no permission to impose singular identifications during the construction. It leaves endpoint Weiss descent and the original degree-two comparison separate.

## Frozen inputs

Protected parent d881faff83c83af54a61cc88f2003c161fbfbf3e. These Git blobs bind the inputs.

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
