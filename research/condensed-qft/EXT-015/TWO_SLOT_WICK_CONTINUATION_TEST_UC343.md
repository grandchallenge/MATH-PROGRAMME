# EXT-015 follow-on / UC343 — which probes decide whether an unfinished calculation can be reused?

**Candidate theorem in ZFC.** The quotient of [UC340 §4](COMPOSITION_WITH_UNDIFFERENTIATED_WICK_LINKS_UC340.md) uses every allowed way of finishing a calculation. At the **same conservative grade and precision**, it suffices to use partial matchings of the free slots followed by one translated Gaussian test per block of a set partition. No additional hidden network is needed in the tests. At each finite arity this gives finitely many patterns with countably many choices of test parameters. In particular, with two slots one must check the allowed internal closure, separate probes and a joint probe at the collision scale. In §7 two genuine Wick calculations agree under every separate test through order three but differ under a joint test at that order.

## 1. The comparison

Use the heart of real liquid modules for fixed $0<p\le1$, an open $U$ of the physical line, extension by zero, the original mixed rapid quotient and represented ordinary and coefficient families of [UC307](JOINT_SCALAR_EXTENSION_UC307.md). Work locally with common compact supports, all ordinary jets, compact coefficient plots and compatible pullbacks. Use independent labelled inputs before projection or cohomology, fixed slot order, directions, parities and smoothing instructions, the signs of [111](RENORMALIZED_QUANTUM_STRUCTURE_111.md) and one positive width $\epsilon$. Use exactly the admissible transfer lifts of UC340 §1 with their real indices, joint Schwartz expansions through $N\ge0$ and continuous normalized remainders. Take finite expressions and their linear and liquid spans as in UC340 §§4–5, termwise in weight. All grades refer to these declared presentations.

A direct join identifies two transfer coordinates. A retained join uses $H(t)=|t|/2$ between two separate coordinates, with the original single Gaussian already applied on the output. For $V$ original vertices and $D$ direct joins the conservative grade is $g=\sum_i\alpha_i-D$. A closed test reads the coefficients of orders $0,\ldots,N$ **after** dividing by $\epsilon$ to the power of its total grade. Thus a new direct join costs one unit of grade even between different components. Fix the same external interface, $g$ and $N$ on the two sides being compared. Equality always means equality of the whole indicated list as a family. Scalar tests at arity zero include the empty continuation.

**Test procedure.**

1. Make any legal partial matching $M$ among the exposed slots, including the empty matching. Keep the resulting grade. If no slots remain, read the scalar list.
2. For each remaining slot prescribe a compatible opposite end and join type. Keep the existing output instructions. When supplying an output to an input, cover each allowed instruction. Choose any set partition of the remaining labels. Use **one new vertex for each block**, with the opposite ends as its slots and no other edges. Attach it by the prescribed joins.
3. For a block of size $d$, choose one reference label by a fixed rule. In the coordinates of [UC337.7](NORMAL_PROFILE_COMPOSITION_AND_LOOP_READINGS_UC337.md) use index zero and
   $B(z,v)=\rho(z)\gamma_{d-1}(v-h)$, with $\gamma_{d-1}$ the unit covariance Gaussian. Omit $v,h$ at $d=1$. Use rational translations $h$, and unit-integral translates and dilates of one nonnegative smooth compact bump for $\rho$, with rational centres and positive rational radii and support compact in $U$. Use a fixed choice of allowed cutoff for each test. Apply the spatial second derivative to the whole cutoff source at each **direct Wick output only**.

These are actual admitted probes by UC337 §5. A retained output has just Gaussian smoothing in the probe transfer, with the cusp still on its edge. The leading row is $\rho(z)\Gamma(v-h)$, where $\Gamma$ is a centred Gaussian with covariance the identity plus the difference covariance of the applied Gaussian smoothings, including the ones obtained by differentiation. It is strictly positive definite. Relative coordinates in each block are measured from its own reference. No preferred reference order on the line is required.

**Verdict.** Two records have the same image under every UC340 closing test if and only if they agree on this procedure. This includes sums at fixed external type and grade and the corresponding kernel equality of liquid maps. At arity $n$ no test needs more than $n$ auxiliary vertices, of total arity at most $n$. Countability concerns the spatial choices. It does not replace family equality by checking countably many parameter points.

## 2. Cutting any continuation

Subtract the two expressions. Fix $M$ and perform it first. It includes all pairs of the continuation having both ends on the hole. Regrouping here is the exact UC340 operation. Let $l>0$ slots remain, $a$ the resulting hole grade and $b$ the grade of the rest of the continuation before attaching it. All remaining ties cross the cut. Suppose $r$ of them are direct. Write $x=(x_1,\ldots,x_l)$ for transferred coordinates on the **partner** side.

On the hole take the actual transfer, including all its previous paired integrations, normalized by $\epsilon^{-a}$. At each direct tie fix the corresponding coordinate at $x_i$ and multiply by $\epsilon$. At each retained tie integrate the hole coordinate $y$ against $H(y-x_i)$. Call the result $F_\epsilon(x)$. On the partner side simply fix the $l$ exposed coordinates, integrating its internal variables, and normalize by $\epsilon^{-b}$. Call this density $G_\epsilon(x)$. These are functions on controlled lifts at positive width. For an arbitrary continuation the normalized reading, up to the prescribed sign, is exactly

$$
 \epsilon^{-(a+b-r)}S_\epsilon
   =\int_{\mathbb R^l}F_\epsilon(x)G_\epsilon(x)\,dx .
 \tag{UC343.1}

$$

This follows from UC340 §2 by transposition, including for a retained output on the partner. Each crossing cusp is placed on the hole side irrespective of its direction. Put boundary slots in the specified order before pairing. The remaining permutation sign then depends only on the interface and continuation, with internal signs already included in the two expressions. The argument applies linearly. We make no assertion about restricting an uncontrolled distribution to a diagonal.

## 3. Expansions with exposed positions

We prove the following two forms of the same expansion. Fix an ordering of the $l$ labelled positions, write $z$ for the leftmost and $h_1,\ldots,h_{l-1}$ for the nonnegative consecutive gaps. Ties between positions have measure zero in (UC343.1). Work on each closed ordered region with one-sided values. Suppress the ordering label.

On the hole the expansion is

$$
 F_\epsilon(x)=
 \sum_{j=0}^N\epsilon^j
 \sum_{S\subseteq\{1,\ldots,l-1\}}
 f_{j,S}(z,h_{S^c},h_S/\epsilon)+o(\epsilon^N).
 \tag{UC343.2}

$$

Here a subscript denotes the sublist in increasing order. Coefficients are smooth up to the boundary in the slow position and gaps, continuous and rapidly decreasing in the fast gaps, with all slow derivatives. Polynomial growth in the slow variables is allowed. The error is uniform after division by a sufficiently high fixed polynomial weight in $x$. In these formulas the little-oh is taken as the common width tends to zero from above. We will use only the values of $f$ for which the **collapsed positions**, obtained by setting the gaps in $S$ equal to zero, are in $U$.

On the partner group the exposed positions according to their direct components. Let $q$ be $l$ minus the number of groups. Let $T_0$ consist of all gaps between the extreme labels of any one group in this ordering, taking the union over groups. Then

$$
 G_\epsilon(x)=\epsilon^{-q}
 \left(\sum_{j=0}^N\epsilon^j
 \sum_{T\supseteq T_0}
 b_{j,T}(z,h_{T^c},h_T/\epsilon)+R_\epsilon(x)\right).
 \tag{UC343.3}

$$

Here all slow and fast variables have rapid decay, with all slow derivatives. For every fixed $A$ the supremum of
$(1+|x|+|h_{T_0}|/\epsilon)^A|R_\epsilon(x)|$
is $o(\epsilon^N)$. In particular $|T_0|\ge q$. Indeed collapsing those gaps identifies each group, possibly merging several groups. The $L^1$ norm of $G_\epsilon$ with any fixed polynomial weight is bounded, and the weighted integral of its error including the prefactor is $o(\epsilon^N)$. Use the variables $h_i/\epsilon$ for $i\in T_0$ to gain at least $q$ powers. All bounds hold on the stated family tests after any fixed ordinary derivative.

### 3.1 Direct components and fixed coordinates

Use UC340 §2 to perform the direct contractions on either side separately. Each remaining component has a Schwartz profile in one base position and the relative variables of its remaining slots. Scalar components can be multiplied through as scalar series. Before fixing positions the complete measure of a component uses one unscaled base and one variable per other slot in units of width. The Jacobian cancels the arity shift. After normalization by the side's grade, the product has a factor $\epsilon^{V-c}$, where $c$ counts its direct components including isolated vertices and scalar components. This is because the direct cycle count is $D-V+c$. Each internal retained link within such a component also gives one power times a cusp in relative coordinates.

A fixed true coordinate of a component can be its base by UC337 §3. Every further fixed coordinate in it evaluates a relative variable at a signed distance divided by $\epsilon$ and costs $\epsilon^{-1}$. On the hole only the $r$ direct ties fix true coordinates. Their $r$ normalization powers cover every such loss. Each of the other positions $x_i$ occurs only in a crossing cusp. Include it as a position with no row and zero displacement. On the partner all $l$ positions are true coordinates, with exactly $q$ losses. This accounts for the sole negative prefactor in (UC343.3). The count is unchanged if direct contractions were done earlier with the grade retained.

Order the $l$ positions together with the unfixed component bases. Denote the latter by $t$. The regions for their integration cover the space up to null sets. First treat selected gaps divided by width as independent nonnegative arguments in a coefficient. Call such gaps marked in this proof. This use of a gap does not change a slot type. Mark every gap spanned by two true positions fixed in the same component. The evaluated relative differences are then signed sums of marked arguments. Each marked gap so far is bounded by a sum of absolute evaluated differences to reference positions.

For a cusp between distinct bases, or involving an additional position with no row, order its ends from left to right. Write the difference as $d+\epsilon u$, with $d\ge0$ a sum of consecutive gaps and $u$ the signed displacement difference. Exactly

$$
 H(d+\epsilon u)=\tfrac12 d+\tfrac12\epsilon u
              +\epsilon(-d/\epsilon-u)_+ ,
 \qquad t_+=\max(t,0).
 \tag{UC343.4}

$$

In the last term mark all gaps spanned. Where the positive part is nonzero, each new marked argument is bounded by $|u|$. That displacement uses the component relative variables. Expand the finite product. All marked arguments in a term are thus controlled by the integrated and evaluated relative variables. This gives rapid decay in their sum after integrating the unused relative variables, since all rows have joint Schwartz bounds. The positive part is continuous and will never be differentiated in a fast variable.

The resulting coefficients are smooth in the independent slow positions, rapidly decreasing in $t$ and the marked arguments, with polynomial growth in $x$. For the partner they have rapid decay also in $x$ on the actual scaled locus. The following convention ensures this in independent slow coordinates too. For a repeated true position its slow coordinate need not appear in its component row. Insert for each repeated position a smooth factor equal to one when the slow distance to its reference is at most the sum $s$ of the intervening marked arguments, supported where that distance is at most $2(1+s)$. For instance use a cutoff of the signed distance divided by $1+s$. This changes nothing for $0<\epsilon\le1$. Then every partner position is controlled by the row bases and the fast arguments even before imposing the scaled relation. Derivatives of these factors in slow coordinates cost bounded constants. This proves the claimed joint bounds for independent variables.

Use the input polynomials to order $N$ after the prefactor has been removed. Higher powers and terms with an input remainder already satisfy the stated error bounds with arbitrary additional decay in $t$. In particular every forced gap between repeated true positions is small in the sense of rapid weights on its ratio to width. Each forced visible gap is a sum of these finer gaps when hidden bases intervene. Thus the error retains the required weights after integration in $t$.

### 3.2 Eliminating one unfixed base

Consider one of the ordered regions, and a coefficient still to be integrated in a base $t$ between neighbours $a_0,b_0$. These symbols now denote positions. The two adjacent gaps are $t-a_0,b_0-t$. Other marked arguments are held independent of the slow coordinates. The following integration rules can be iterated.

- **Neither adjacent gap marked.** Integrate the slow coefficient between the two limits. Ordinary differentiation in the remaining slow coordinates uses the integral and boundary terms. At a free end use the corresponding half-line. The input decreases rapidly in the integrated base and the other hidden bases, so the bounds persist.
- **Both marked.** Write $v=(b_0-a_0)/\epsilon$, $t=a_0+\epsilon u$ with $0\le u\le v$. The two fast arguments are $u,v-u$. Taylor expand only the slow occurrence of $t$ at $a_0$. A term of degree $k$ gains $\epsilon^{1+k}$, and its coefficient integrates $u^k/k!$ times the slow derivative over this interval. The new gap is marked. Rapid decay in $u+(v-u)=v$ absorbs the length and every fixed power of $u$. The coefficients are continuous in $v$, including at zero.
- **Only the left gap marked.** Use the same substitution with the single fast argument $u$. Integrate each Taylor coefficient first over $0\le u<\infty$ and subtract its integral over $v\le u<\infty$. The first term leaves the new gap unmarked. The tail marks it and decreases faster than every inverse power of $1+v$. If there is no right neighbour, only the first integral occurs. A marked right gap uses $t=b_0-\epsilon u$ and the corresponding Taylor signs.

Taylor expansion precedes extension of the coefficient integral. The remainder is estimated on the original interval by the integral form of Taylor's formula. The independent slow derivative bounds and integrable fast weights, including the Taylor powers, give $O(\epsilon^{N+1})$ on truncation to total degree $N$. Hidden bases other than $t$ retain arbitrary rapid weights. A gap required by a pair of fixed true positions stays marked throughout the interval between them. In particular a disappearing base strictly inside such an interval has two marked neighbours. No tail subtraction can remove a required mark. The same bounds pass errors through further integrations by absolute values. This proves the integration rule without differentiating a cusp or expanding an input remainder.

Finally write the remaining slow positions as $z$ and consecutive gaps. For each marked set $S$ Taylor expand in its **slow** gaps at zero, putting back $\epsilon v_i$ in those slots with $v_i=h_i/\epsilon$. The powers of $v_i$ are absorbed by fast decay. During interpolation the unmarked gaps and $z$ stay fixed, so joint decay in those variables and the fast variables still controls all the actual positions. Equations (UC343.2) and (UC343.3) follow. This construction is finite for each expression and order.

### 3.3 Locality of the cut

For every crossing label at least one side has an untouched input or an auxiliary Gaussian on that position. In a direct join one side is an untouched input. For a retained join the partner position is either an untouched input or the Gaussian-smoothed output. Thus on at least one side that true coordinate has compact base support inside $U$ at the coefficient level.

To see this for a Gaussian output, take it as reference in its direct component. Away from the compact projection of its physical support, testing in the rescaled coordinates of UC337 §2 gives a Gaussian tail against the transposed compact source. Each fixed derivative costs at most a polynomial times a Gaussian tail on compact base tests at positive distance. All other kernels and rescaled tests cost only polynomial losses there. Consequently every profile coefficient vanishes off that projection. For an input this holds by support itself. Changing reference translates the base by width times a relative variable and uses only derivatives of coefficient rows there, preserving the base support at the coefficient level.

One may therefore multiply the transfer at that true coordinate by a fixed smooth cutoff in $U$ equal to one near the projection. This leaves its through-order direct component rows unchanged by Taylor expansion with fast decay. Equivalently the discarded tail has zero coefficients in the joint rescaled Schwartz row. The bounds in §3.1 show that the discarded term contributes only to the allowed error. In the remaining integrals one may localize every $x_i$ in $U$ in this way. When probing the hole alone we require its coefficients only over collapsed positions in $U$. This observation matters on a disconnected open, since a direct Wick response need not itself have compact support there.

## 4. Why all further calculations are controlled by these rows

Consider the following vanishing condition, at every $M$ and every cut instruction, in every ordering. All the functions $f_{j,S}$ vanish over collapsed positions in $U$. At $l=0$ require vanishing of the scalar list. A continuation with only disconnected partners then multiplies that normalized list by series of nonnegative relative order. On finite expressions this suffices by (UC343.1) and the weighted bounds. More explicitly, the following coefficient calculation also gives a continuous factorization needed for liquid relations.

Pair a term $(j,S)$ of (UC343.2) and a term $(k,T)$ of (UC343.3). Put $A=S\cup T$. Use $h_i=\epsilon v_i$ for $i\in A$. The starting power is

$$
 j+k+|A|-q\ \ge\ j+k .
 \tag{UC343.5}

$$

Expand each remaining slow occurrence of those gaps at zero. Integrate the resulting coefficients over $z$, the unscaled gaps and the $v_i$. Every fast variable has rapid decay in at least one of the factors. The partner controls $z$ and all unscaled gaps. Mixed Taylor remainders are dominated by these weights times fixed polynomials in the fast variables. This gives continuous bilinear coefficient formulas through degree $N$, using only the two through-order lists. Products with an error are $o(\epsilon^N)$ by the weighted supremum and integral estimates of §3. The support argument of §3.3 places the collapsed positions of surviving products inside $U$. For clarity, at any fixed cut one may insert a compactly supported cutoff in the product of the $x_i$ spaces, identically one near the relevant projections. Taylor expansion of this cutoff uses the same rule. Coefficients at partial diagonals use one-sided slow derivatives, determined by the rows over the open set. Thus vanishing as stated kills all these products.

## 5. Why the specified probes suffice to detect the rows

The converse uses the actual probes of §1 and does not assume positivity of the unknown functions. Work first in the interior of each ordered region and with scalar coefficient values. Induct on $j$ from zero, and within degree $j$ on increasing $|S|$, simultaneously in all orders. Suppose all earlier rows vanish over $U$. The set $S$ gives a partition into consecutive groups by collapsing its gaps. Attach one probe per group. Choose the base bumps in disjoint ordered intervals compactly inside $U$, one for each group. For a single group only compact containment is required.

In the product of probe rows use the reference position $Z_B$ and normal differences $v_B$ of each block $B$. Each probe Jacobian cancels its arity shift exactly. The probes at leading order have independent densities

$$
 \prod_B \rho_B(Z_B)\Gamma_B(v_B-h_B).
 \tag{UC343.6}

$$

All higher probe terms multiply lower degrees of the hole when contributing at order $j$. By §4 those lower contributions vanish. For the terms of degree $j$ take the limit at these block coordinates. At distinct ordered bases and fixed normal differences, a fast gap crossing between groups tends to infinity in units of width. Its term vanishes. Within groups, a term with fewer marked gaps is already zero. Hence only the set of **all** within-group gaps survives in each resulting ordering. There is no derivative correction to this leading evaluation. The same conclusion follows directly from (UC343.5), since for the probe $q$ is the number of within-group gaps. Noncontiguous interleavings of different groups have no leading contribution on the disjoint base supports.

More explicitly, let $L(Z,v)$ be the remaining piecewise function. Sort the offsets within each group, including reference offset zero. Use the row in that ordering evaluated at the group bases, the consecutive differences between bases, and the nonnegative consecutive offset gaps inside groups. The answer at order $j$ is its integral against (UC343.6), up to the fixed labelled sign. Dominated convergence here uses the polynomial bound on the rows of order $j$, compact base bumps and Gaussian decay in the offsets. Ties of offsets have measure zero. No sorting of the labelled factors in the graded product takes place.

If all the probe lists vanish, shrink the base bumps to arbitrary distinct ordered bases. Rational centres and radii suffice by continuity of the integral in the bases. At each such tuple the convolution of $L$ in the offsets with the product Gaussian vanishes at all rational translations, hence everywhere. For fixed bases $L$ is integrable in those variables. On each ordering the consecutive differences are an invertible linear coordinate system on the offsets with the reference fixed, and the row decays rapidly in all these gaps. For singleton blocks there are no offset variables. The Gaussian Fourier multiplier has no zeros, so Fourier uniqueness gives zero almost everywhere. Continuity on each ordered interior gives vanishing there. Allowing every ordering and every block partition proves the induction. One-sided continuity then covers the faces, including a fast gap equal to zero and further coincidences of slow positions within $U$.

Thus the rows restricted as stated are determined by the tests even though the construction in §3 employed auxiliary choices. In particular two presentations with identical tests give identical restricted rows. Together with §4 this proves the asserted equivalence at the level of families of finite expressions.

## 6. Liquid relations and families

The preceding implication must hold on the kernels of maps on liquid tensors, including relations among differently assembled records. Here are the details of that passage.

**Row targets.** On a fixed finite collection of network types take the row spaces in (UC343.2) with seminorms

$$
 \sup_{\xi,v}(1+|\xi|)^{-P}(1+|v|)^A
       |\partial_\xi^\nu f(\xi,v)| ,

$$

where $\xi$ denotes the slow variables, $v$ the nonnegative fast gaps, and $P$ is sufficiently large for the collection. For (UC343.3) use arbitrary positive weights also on $\xi$. Require continuous derivatives up to the slow faces in the one-sided sense. These are Fréchet spaces. A Cauchy sequence converges locally uniformly with its slow derivatives, which are derivatives of the limit by integration along coordinate segments, and the weighted bounds pass to the limit in each seminorm. Use the same construction for compatible ordinary jets on chart compacts. For restrictions in §3.3 use compact subsets of the slow region with collapsed positions in $U$, retaining every fast weight. The constructions agree under restriction.

The choice of $P$ can be uniform in $\nu,A$ at fixed type. The only positive slow growth needed is from finitely many linear distance factors and bounded-interval integrations. Differentiating in slow coordinates does not increase those degrees. Powers created by the Taylor formulas cost extra fast seminorms, and any powers of hidden bases are absorbed before integration. The cutoff convention of §3.1 preserves these estimates. Thus every fixed output seminorm in §§3–4 costs only finitely many Schwartz seminorms and ordinary jets. In particular coefficient production is continuous multilinear on the added stages of UC337 and UC340. It uses **only** through-order coefficients, including for a self-matching performed first.

**Passage to tensors.** Use the underlined complete spaces as in UC337 §4 and [126](COMBINED_PARAMETER_LIQUID_REALIZATION_126.md). Continuous multilinear maps of these rows act on liquid tensors by the universal property. For each fixed type the hole map into the coefficient rows and the partner map into their coefficient rows thus act on the tensors of lift stages. The maps descend to tensors of admissible input images since each input coefficient map does, by UC337 §2 and UC340 §5. For the partner the row targets may depend on its type. No common choice of $q$ across different partners is needed.

On each such pair of types §4 gives an equality of multilinear maps from the lift stages to the actual through-order scalar rows of UC340. It holds on products of represented tests by the integral proof, uniformly in the parameters. Therefore it is an equality on their liquid tensor by the universal property, and on tensors of images by right exactness. In particular **the actual test factors bilinearly through the two sets of rows**. There is no appeal to density of finite sums of pure tensors. At a finite sum of hole types use the same ordering conventions and add their $f$ rows in a common weight. For a fixed partner the bilinear formula is the same for all these summands. If localization inside $U$ is needed, use one cutoff per label covering the relevant compact projections in this finite comparison. The compact support for each label can be taken from the same side of the cut across the summands by §3.3. Apply the cutoff on the full integral as in §4, so the formula factors through the restricted hole rows. This reasoning also applies if a complementary expression has components entirely disconnected from the hole.

Test a kernel element on compact projective generators of the liquid heart. As in UC340 §5, work with local lifts to the sum of input tensors before quotienting. Sums and filtered systems of stages reduce to finite comparisons on these compact tests, after the local restrictions in ordinary parameters. The coefficient images are actual continuous rows on these tests. The detection argument of §5 applies to their values because the leading pairing at degree $j$ with each fixed probe is the bilinear coefficient formula of §4. This identity holds also for the row image of a tensor section. If the short tests vanish, the restricted hole rows vanish at every such value and hence as continuous rows. Use the argument on the whole ordinary patch, or on each ordinary jet since the test vertices can be constant in those parameters. This use of values concerns the complete row targets only.

It follows that the kernel maps to zero in the restricted rows. Tensoring its map with any partner and applying §4 gives zero as a morphism, before currying the partner. Thus the common kernel of the short tests lies in the kernel of every curried closing test in the ordinary liquid heart. The reverse inclusion holds because the short tests are actual continuations. The comparison passes to the image of the actual partial operations by UC340 §5, which already kills the kernel of that image. It neither requires flatness of an arbitrary quotient nor identifies arbitrary liquid sections by singleton evaluations. All operations commute with ordinary pullback and have the usual finite Leibniz rules. For the narrowed test family the probe rows are constant in the ordinary parameters, so differentiating a zero test on a patch preserves zero. The common quotient consequently carries the same compositions and family operations as in UC340.

## 7. Sharp controls

**A Wick link with one free slot at either end.** Keep two odd incoming slots at $x,y$. At the first vertex add an even outgoing retained Wick slot $s$, and at the second an even incoming slot $t$. Put $k_v$ for a centred Gaussian density of variance $v$ in the scaled coordinate. Use compactly supported smooth base factors $\rho,\sigma$ in a common interval. With the physical cutoffs of UC337.7 understood, take

$$
 \rho(x)\epsilon^{-1} k_a((s-x)/\epsilon),\qquad
 \sigma(y)\epsilon^{-1} k_1((t-y)/\epsilon),
 \qquad a=1\ \text{or}\ 4 .
 \tag{UC343.7}

$$

Both indices are zero. These are UC337 §5 sources with auxiliary Gaussian smoothing on $s$ only. No derivatives occur. The cutoffs change the displayed Gaussian calculations by rapid errors by the estimates there. After the physical Wick join the two free coordinates have density

$$
 \rho(x)\sigma(y)\,P_{\epsilon\sqrt{a+2}}(y-x).
 \tag{UC343.8}

$$

Indeed the two source variances add to the single regulator variance in the absolute-value average. The free odd inputs require direct Gaussian crossing ties, and cannot pair with one another. Thus $F_\epsilon$ includes the additional factor $\epsilon^2$. For either ordering its slow term at degree two is the same cusp. Its degree-three fast term is

$$
 \rho(z)\sigma(z)\big(P_{\sqrt{a+2}}(v)-H(v)\big),\qquad v\ge0.

$$

Here $P_w=H*\kappa_w$ uses standard deviation $w$. The difference from $H$ has rapid tails, by Gaussian integration on the event of crossing the origin. Base variation in this last term costs a further power. For any two separate singleton probes the degree-three difference is invisible, even for overlapping base supports. Integrating the localized difference costs another power of width, so their normalized difference is $O(\epsilon^4)$. The entire tests agree through order two by §4.

A single joint block of two even outputs with base bump $\theta$ and centred unit normal profile, both outputs Gaussian-smoothed, has leading relative variance three. Choose $\rho,\sigma$ equal to one on the support of the unit-integral $\theta$. At degree three the two answers before a common sign are

$$
 \int P_{\sqrt{a+2}}(v)k_3(v)\,dv
 =\frac{\sqrt{a+5}}{\sqrt{2\pi}}
 =
 \begin{cases}
 0.977205\ldots & a=1,\\
 1.196826\ldots & a=4 .
 \end{cases}
 \tag{UC343.9}

$$

The first equality averages half the absolute value of a centred normal of variance $a+5$. There is no lower nonzero term in this joint reading. With the zero-index test the total grade is $-2$, so these numbers are coefficients of **physical power one**. To read them as ordinary limits, multiply the probe by $\epsilon^{-1}$ and assign it index $-1$. This is also admitted by UC337 §5. It shifts the grade and preserves the normalized list. Thus the distinction is operational. Multiplication of the difference by a further nonnegative integer power of width at fixed declared input index delays its first detection by exactly that many orders. Through-order precision cannot in general be reduced.

**Why the other patterns matter.**

- Separated supports can be essential. In (UC343.7) take nonnegative, nonzero $\rho,\sigma$ with disjoint compact supports. All joint single-block tests then vanish to every order by rapid relative decay across the gap. Separate probes on those supports detect the positive cusp at degree two.
- To test internal matching use one vertex $\rho(z)\delta(y-z)$ with an odd input and an even direct Gaussian output, index zero, and $\int\rho=1$. It is admitted as in UC340 §6. Its direct self-pair contributes $1/\sqrt{2\pi}$ at normalized order zero. Every attachment to two outside slots costs two normalization powers against a density of height at most a constant times $\epsilon^{-1}$, so misses that order.
- For one even incoming slot with smooth nonnegative nonzero density, a direct exterior join costs one power. A retained Wick output on a separated positive bump detects it at order zero. Direct tests alone would miss it.
- A bare scalar is already observed by the empty test. Disconnected components multiply as series with grades retained. The proof has no connectedness assumption and includes cancellation in linear combinations at the same grade and type.

## 8. Boundary

The result identifies a testing family for the conservative UC340 quotient, at every fixed arity and order. It does not bound the number of spatial samples needed for a numerical approximation, invert Gaussian smoothing stably, or claim minimality of every partition. The tests involve actual controlled profiles and one common scale. Equality through order $N$ is weaker than the original rapid equality. The sharper precision of a particular diagram, faithful recovery of arbitrary positive-width families, compatibility of a new quotient with the full quantum differential, independent scales and the original degree-two comparison require separate arguments.

## Frozen inputs

Protected parent 8f7b31a5daa184f43f8f05b2675d3a70f05d1793. These Git blobs bind the inputs.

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
| UC337 | b39d18e3e72e574fbc5ea526f3723c2d739468d9 |
| UC339 | f4552ef909746ec2ea95d8f51924651e3af3dff4 |
| UC340 | 7f20be0449e01261cee519ee94df1dc992692d35 |
| UC342 | de77c9e6653bd569565026218496ab54b7131d23 |
