# EXT-015 follow-on / UC310 — joint scalar change and physical gluing with the collision comparison

**Candidate theorem.** In the one-dimensional free scalar, let $C(U)\to E(U)$ be the actual completed-history inclusion into the joint extension of [UC307](JOINT_SCALAR_EXTENSION_UC307.md), on an open $U\subset\mathbb R$. Let $B_C=C(\varnothing)$ and $B_E=E(\varnothing)$ be their quantum scalar algebras, including the formal weight-two parameter $\hbar$. The multiplication map

$$
 B_E\widehat\otimes^{\mathrm L}_{B_C}C(U)\ \longrightarrow\ E(U)
 \tag{UC310.1}
$$

is an equivalence of derived commutative algebras, natural in physical opens. Thus the extra information up to quantum boundaries is exactly a change of the common scalar algebra. This does not express every joint cochain as a sum of completed histories times scalars.

For all physical opens $U,V$ the actual Wick map gives

$$
 E(U)\widehat\otimes^{\mathrm L}_{E(U\cap V)}E(V)
 \ \xrightarrow{\ \simeq\ }\ E(U\cup V).
 \tag{UC310.2}
$$

The full physical algebra diagram satisfies multiplicative Čech gluing for arbitrary ordinary covers. The linear diagram satisfies completed Weiss gluing. Keeping the map from the scalar-matched old collision algebra, all levels of its derived self-overlap diagram also glue multiplicatively. Its totalization recovers that old algebra with the new scalars, with a sharp finite-weight threshold. The map from the old algebra is essential.

## 1. Which comparisons are being made?

Work in ZFC for fixed real liquid exponent $0<p\le1$. Use the ordinary smooth parameter charts, common compact physical support locally in parameters, joint moderate graph $H$ and its **uniform** mixed-jet rapid quotient as in [UC307 §§1,4](JOINT_SCALAR_EXTENSION_UC307.md). The completed subobject uses the compatible rows of 126 and UC285, equivalently UC294 by UC298. It is the image tested by UC304 on its stated covers. The extension $E$ tests membership in $C(*;U)$ after each ordinary parameter jet at each parameter point. This test takes place in the liquid heart. Equality is still equality in $H$. A family with zero point jets can be nonzero.

Use the derived joint category with flat connection of UC099 and UC105, taking the original scalar sheaf $K=\mathbf C$ of 135 as ground ring. It maps through the old zero-vertex inclusion to the arity-zero part of $C$ and then to $E$. The ground ring consists of original regulator scalar families with liquid coefficients. Their products act by the actual independent scalar operation. In particular this gives the liquid action of $\underline{C^\infty(M)}$ by parameter scalars: the constant-regulator input uses the scalar unit with its smooth coefficient row. On compact stages each mixed seminorm of the product is bounded by the finite Leibniz sum, so these are morphisms through the graph stages and their quotients. For $E$ the point jets of the product factor through the completed point operations by Leibniz. Ordinary derivatives are continuous to the shifted graph rows, give the connection by the local coordinate formula of UC099, and obey the scalar, pullback and flatness identities there. All physical maps below commute with that connection. No inference from ordinary points about equality of liquid sections is used.

One can separately take the category of ordinary parameter module sheaves for a **fixed** profinite coefficient test $S$ over $K(-)(S)$ of [UC291 §1](COLLISION_RECONSTRUCTION_FROM_ENLARGED_OVERLAPS_UC291.md). Evaluate the actual maps and homotopies there and form the derived constructions internally on that axis. For support bounds at $S$ one can lift on an extremally disconnected cover as in 126, locally on a parameter patch, and take the finite union of the compact supports. Equalities descend from that cover. For a map into a component coproduct, each such local output factors through a finite subsum. Its coordinates are canonical on the original test, and give descent into that same finite subsum since the coordinate projections together split it. Conversely finite sums of coefficient sections define the inverse maps below. This argument concerns locally finite support, without commuting arbitrary evaluation with a derived tensor, quotient, or colimit.

First compute in nonnegative total weights $w=n+2j$ for arity $n$ and $\hbar^j$. A hat denotes the split weight completion of the graded derived construction as in UC291. Every multiplication and comparison is checked weightwise. We use the completed colimit in these weight rules. There is no assertion about the unfiltered colimit of underlying products. Before completion each vacuum is its full joint scalar coefficient algebra adjoined $\hbar$. It is independent of the physical open: there are no retained coordinates in arity zero, the forgotten supports in UC285 §1 may lie anywhere on the line, and the jet test of UC307.4 therefore has the same scalar condition on every open. Positive arities vanish on the empty open.

## 2. The compact homotopy on the actual intersection of kernels

By 111 and UC307, inverse Wick transport $W^{-1}=\exp(-\hbar B)$ identifies the quantum complexes and their Wick products with the free differential $d$ and independent exterior products at each weight. Here $B$ contracts an even pair with the smoothed Wick propagator. Work in these coordinates for both models.

For each component interval $I$ choose two compact smooth bumps dual to $1,x$ by integration. Two translates of a unit bump with distinct centers have invertible moment matrix, so a linear change gives such a pair. In an even slot $i$ over $I$ let $P_i$ take the two moments leaving all other variables untouched and reinsert those bumps. Take $P_i=0$ on an odd slot. On the even slot use the degree-minus-one operator

$$
 h_i u=(x_+)*_i(1-P_i)u ,
 \qquad x_+=\max(x,0),
 \tag{UC310.3}
$$

with the usual sign from passing the preceding graded slots. It is zero on odd input. Apply it componentwise. Only finitely many components occur in the projections of a compact stage, since the component intervals cover those compact projections. The output support in the selected slot lies in the interval hull of the old compact projection there and the two bump supports. Indeed below the hull the convolution vanishes, and above it the convolution is the affine test killed by the two corrected moments. All statements also hold paired with tests of the remaining variables.

We need two different properties of (UC310.3).

* **Joint estimates.** On a compact stage take a fixed smooth output window equal to one on the hull, and truncate $x_+$ to a compact integrable kernel equal to it on all differences used in that window. This gives exactly the same operator on the corrected inputs. The convolution is bounded at each physical Sobolev order by its kernel's $L^1$ norm, by the bounded Fourier multiplier in that slot. Smooth cutoffs are bounded at each fixed integer order. Moment projection against a compactly cut off affine test and reinsertion cost finitely many test derivatives by transposition or the tensor Sobolev estimate. All choices are independent of the parameters and regulator. Thus each mixed row maps continuously with a fixed finite order loss independent of the requested decay. This works for entire differences, on a common larger compact if necessary. It preserves the unsmoothed joint rapid ideal. The definitions agree on enlarging supports since the true convolution and moments agree. These are genuine maps on $H$.
* **The point condition.** On $C(*;U)$ these same moment, reinsertion and Green operators are maps by [UC294 §2](AFFINE_SOURCE_QUANTUM_ALGEBRA_AND_GLUE_UC294.md) and [UC298](COMPLETED_FACTORIZED_AFFINE_HISTORY_EQUIVALENCE_UC298.md). In particular the truncated Green kernel there is an independent one-slot factor with affine addition in the output. For each ordinary jet map $J_{a,\alpha}$ the equality $J_{a,\alpha}h_i=h_iJ_{a,\alpha}$ holds as liquid maps in the ambient quotient by the first check. Its restriction to $E$ therefore lands after that jet in the completed point subobject. The same argument works for $P_i$, moments, reinsertion and compact physical localization. The universal property of the kernel intersection gives the maps on $E$. Point representatives may need different supports and different histories for different jets. Only equality of the ambient operations on their classes is used.

This second argument also works with a locally finite partition cutoff on a tuple of physical slots supported in a smaller open, with target the smaller open. Use the point localization of UC285 §3. On a compact stage one may insert a further compact cutoff equal to one near the old support. This does not depend on a common lifting of all point witnesses.

On even inputs $d h_i+h_i d=1-P_i$ since $\partial^2 x_+=\delta_0$. On odd inputs the moments of the compact second derivative vanish and $x_+*\partial^2u=u$. The terms from other slots cancel by the graded sign. The sum of $P_1\cdots P_{i-1}h_i$ telescopes to a homotopy from the identity to $\prod_iP_i$. Average over slot permutations to descend to graded symmetric powers. This is a homotopy for each open, linear over its common scalar algebra. It does not require natural bump choices.

## 3. The derived change of scalars

For $F=C,E$ let $P_F(U)$ be the polynomial algebra over $B_F$ on the two degree-zero, weight-one variables $X_{I,0},X_{I,1}$ per component $I$. Use the coproduct over finite monomials per weight, with parameter sheafification. The inclusion maps send the two variables to the corresponding variables of the containing component. Take all componentwise moments after $W^{-1}$, using the same global $1,x$ on every component and the normalized symmetrization of UC294. A component merger adds the corresponding moments. A product of independent inputs pairs with the product affine tests by tensor factorization. This gives natural multiplicative quasi-isomorphisms $F(U)\to P_F(U)$ by §2, including the scalar identity in arity zero. The inverse on complexes for a given open uses the dual bumps. On the common source the two moment maps agree after scalar inclusion.

These polynomial models are free derived commutative algebras over their own bases on coproducts of copies of the base in weight one. Relative tensors of free copies of the base are already derived, and finite symmetric coinvariants split by averaging over the reals. This is the free-algebra calculation of UC261 §1, valid over either vacuum. The comparison (UC310.1) in moment coordinates takes each generator to itself and acts on the coefficients by the given multiplication. Extension of scalars sends the free algebra to the free algebra on the extended generators. This proves (UC310.1), without a flatness claim about $B_E$ over $B_C$ or any assertion that a tensor distributes over the kernel intersection.

In particular at any weight the cofiber of the unextended inclusion on underlying complexes is a coproduct of copies of the scalar cokernel with the corresponding monomial weight shifts. Indeed in these coordinates it is the direct sum of the actual scalar injections. The nonzero joint pulse of UC307.2 survives here already on the scalar summand. Its multiple by $\hbar$ in weight two is unaffected by either component inclusions or the gluing below. Replacing the joint scalar by its individual point values would lose this class even on the empty physical open.

## 4. Combining physical regions

By (UC310.1) the diagram for $E$ is derived scalar extension of the entire completed physical algebra diagram. Extension of scalars on commutative algebras is a left adjoint. It carries the UC294 pushout and ordinary algebra Čech colimit to the corresponding colimits over $B_E$. Concretely the morphism from the pushout uses the two actual inclusions, followed by Wick multiplication in the union. These agree on the intersection, and the scalar extension comparison respects them by §3. This proves (UC310.2).

For clarity, the generator calculation behind this use of gluing is the following. Each nonempty intersection of two component intervals gives an edge identifying their corresponding two variables. The bipartite graph has no simple cycle: in a proposed cycle the interval with least right endpoint would have its two disjoint neighbors meeting just before that endpoint, or sufficiently far to the right for infinite endpoint. Its connected components are the union components. The signed edge-to-vertex incidence map is injective on finite sums by removing leaves. Its cokernel is the free component module, since every path connecting two vertices is finite. This split real calculation extends over the scalar object. The free derived algebra functor takes this generator pushout to the desired relative tensor. Disjoint opens tensor over $B_E$, including the case of an empty input. If two disjoint intervals in $U$ are joined by a bridging interval $V$, the two edges identify three pairs of variables as one pair without imposing an extra relation on any scalar.

For a set-indexed ordinary cover, intersections correspond to nonempty intersections of chosen component intervals. Repetition of an original index forces repetition of the same component choice. For each variable type the ordered generator Čech complex is the interval nerve calculation of [UC261 §3](COLLISION_MOMENT_MULTIPLICATIVE_DESCENT_UC261.md). A finite cycle in one connected union component can be enlarged by finitely many paths to a finite connected interval family. A vertex of least right endpoint in a family of size at least two has simplex link, so successive deletion contracts the finite nerve. Thus the augmented real complex is split exact with finite sums on each basis element. Taking copies of $B_E$ preserves the splitting. The free functor carries the resulting generator colimit to the algebra colimit, with coproducts **over the common vacuum**. This argument handles infinitely many physical components without a global finite occupancy assumption on an entire sheaf.

For the underlying **linear** comparison take a nonempty Weiss cover, so the tuple opens $U_i^n$ cover $U^n$ for every positive arity $n$. Choose a locally finite smooth subordinate partition and insert the index of each cutoff in front of a Čech tuple, multiplying by the cutoff. Use §2 with the intersection target. This is a finite sum per compact support stage. The alternating face differential composed with the insertion in both orders sums to the identity since the cutoffs add to one. For arity zero use insertion of any one cover index in the constant augmented simplex, retaining the scalar at empty intersections. This contracts the horizontal augmented complex in each cochain degree. Physical derivatives need not commute with the cutoffs. The finite cochain band at fixed total weight gives the quasi-isomorphism of total complexes by the finite cochain-degree filtration. Taking the split completion proves linear Weiss gluing. An ordinary disjoint cover, treated only linearly, can miss the monomial supported on both components. The multiplicative assertion above uses a different colimit.

## 5. Gluing the comparison that remembers collisions

Keep the **based** arrow of UC291 §1 from the old smooth-center collision algebra with matched coefficients to $C(U)$. Extend this arrow from $B_C$ to $B_E$ and use (UC310.1) on the target. Write it as $D_E(U)\to E(U)$. By UC288.3 and UC294 §4 its natural polynomial model is

$$
 D_E(U)=B_E[y_{I,b,j}: b\ge1,\ 0\le j\le b]
 \ \longrightarrow\ P_E(U),\qquad
 y_{I,b,j}\longmapsto X_{I,0}^{b-j}X_{I,1}^{j}.
 \tag{UC310.4}
$$

Here $y_{I,b,j}$ has weight $b$, and all algebras use the stated completion. The diagram before observation and the normalization of the old sources are those of UC291. In particular we do not infer the block coordinates from an unlabelled kernel in $E$. The same interval proof of §4 applies to each fixed block type of $D_E$. Both ends of the arrow therefore glue for ordinary physical covers. So does each cosimplicial level

$$
 A^q(U)= E(U)^{\widehat\otimes^{\mathrm L}_{D_E(U)}(q+1)}
 \qquad(q\ge0).
$$

Indeed this level is the colimit of a star of $q+1$ copies of the target under the source in commutative algebras over $B_E$. Physical colimits commute with these colimits, compatibly with inserting units and multiplying copies. This proves gluing of the diagram, including its structure maps.

To see what it retains, write $z_{I,b,j}$ for $y_{I,b,j}$ minus the indicated singleton monomial for $b\ge2$. This triangular substitution identifies (UC310.4) with killing free polynomial coordinates $z$. The first derived self-tensor has polynomial base $P_E$ and one exterior degree-minus-one class of the same weight for each $z$, by the free Koszul resolution of UC291 §3. That resolution applies here because each finite list consists of independent polynomial variables over the actual base, and its finite-support contraction extends to the union. In particular the three pair relations on a single interval survive there.

For precision let $J$ be the fiber of (UC310.4) as a module over $D_E$. It is the positive relation ideal, beginning in weight two. The punctured-cube fiber formula (UC114.2), used in UC291 §4, gives

$$
 \mathrm{fib}\!\left(D_E(U)\to\mathrm{Tot}_{\le q}A^\bullet(U)\right)
 \simeq J^{\widehat\otimes^{\mathrm L}_{D_E(U)}(q+1)}.
$$

The map to $D_E$ multiplies the $q+1$ ideal inclusions. Its source has no weight below $2(q+1)$ by the relative bar and nonnegative weights. For a nonempty physical open the power $z_{I,2,0}^{q+1}$ is the image of the corresponding tensor of cycles and is nonzero in the polynomial source algebra, already with the unit scalar. Thus the first possible weight is the first actual failure on the joint axis and on each nonempty fixed coefficient test. At the empty physical open the arrow is the identity on $B_E$. The empty coefficient test has only zero sections. Each weight stabilizes, so the full totalization recovers $D_E$ naturally. This uses the fiber calculation over the new base. It does not commute scalar extension or physical colimits past an infinite limit by assumption.

## 6. Boundary of the result

Physical gluing holds for the extended ordinary families with their actual joint vacuum. The derived comparison describes quantum classes and the supplied collision arrow. It gives no preferred history, finite scalar readout, or proof that $E$ is generated at cochain level by a specified source presentation. It makes no claim on additional conormal parameter charts, no arbitrary-profinite evaluation exactness assertion and no unconditional verdict on the original degree-two support comparison.

## Frozen inputs

Protected parent 7c0991c5a6fdf52409edcbb5d3a8b21eb6bb4344. The mathematical source blobs fix the diagrams, domains and comparison rules.

| Source | Blob |
| --- | --- |
| 111 | b7b1e5f970904d6e7de065a4fedd382e212a3022 |
| 126 | 5b05c6147d237ca1d22e4dcbce9262b0f038c163 |
| 135 | 62d91e9d5f38fc85cf2793507d887d526eccce7a |
| UC099 | 8124c1c3d7283c8642536415b8b0064de49781e7 |
| UC105 | 61968c2deae30f0f9d7a9b382b4cfa3c098bfe1c |
| UC108 | e281fd2413ab0713d4e3c825f7d02ea38b55f322 |
| UC114 | 2564ed9c29800d3c903393f4f99e5bcb85e0bf21 |
| UC228 | bc5ea5fdc7fefcf52d72970fa43d50e67e2c2b18 |
| UC234 | d52ff527b010903fa7af2f2ee1f252629f7fd6c5 |
| UC240 | 8a720b80a0952371f0f4fd39d93f16f123839dba |
| UC258 | eea12a23753c26b80d097bb1f77dc47b9d46b9b1 |
| UC261 | 649be9fa1a7860d02d0af5cc48db38ee47f97ec3 |
| UC285 | d5da4345bae3832f9beb6f17ad002e987e1b5431 |
| UC288 | 20beaa90d61ff24cd9dff31a4df2749e1aaf73e4 |
| UC291 | f17904dad0f515377f0b4a4600d5f652a0561bcb |
| UC294 | 2e38377cbee82e756c39cbfe759c433358f9b6dd |
| UC298 | 49cb74daf5962307a5885eeab53bcd5e1364fedb |
| UC304 | db1d2f71ced7d928ed92b57c197a5152f498769c |
| UC307 | 251691e28df25f728aae17e5216985af94c31af2 |
