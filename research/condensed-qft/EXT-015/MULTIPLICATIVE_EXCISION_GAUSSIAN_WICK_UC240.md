# EXT-015 follow-on / UC240 — multiplicative excision for compact Gaussian/Wick observables

**Candidate theorem.** Fix one common smooth or resolved conormal parameter graph in the domain of UC234 and UC237, and use its actual arity-zero coefficient algebra. For each of the original compact moderate observable graph and every auxiliary Gaussian observation quotient, the independent-input Wick maps induce a derived relative product equivalence for two arbitrary physical opens in the line. The tensor product is over the actual observable algebra of the intersection. The result is weightwise and gives the split weight-completed comparison. For disjoint opens it is relative to the actual vacuum with the shared formal quantum variable.

## 1. The algebra and the comparison

Let $\mathscr C$ be the common liquid arity-zero scalar graph, concentrated in cochain degree zero, and let $B=\mathscr C[\hbar]$ with $\hbar$ of weight two. For an open $U$, denote by $\mathcal A(U)$ either the unsmoothed compact moderate quotient or one fixed $A_k(U)$. First work in weight-graded cochains before completion, with multiplication the actual Wick product of UC228. This is a commutative algebra in cochains with their cohomological signs. Its maps for inclusions are extension of the actual source by zero. The product from $U$ and $V$ into $U\cup V$ uses independent input positions and the actual regulated cross contractions, including when $U\cap V$ is nonempty.

With $U,V$ arbitrary, set $O=U\cap V$ and $T=U\cup V$. Tensor over $\mathcal A(O)$ via the two extension maps. Multiplication into $\mathcal A(T)$ is balanced, by associativity and the agreement of the two extensions from $O$ to $T$. It gives the canonical derived product

$$
\mathcal A(U)\otimes^L_{\mathcal A(O)}\mathcal A(V)
\longrightarrow \mathcal A(T).
$$

The construction uses the derived module tensor and its canonical map induced by multiplication. Equivalently the two-sided module bar followed by multiplication in the target gives this map. In all formulae the coefficient algebra and the weight of $\hbar$ are shared across the diagram.

## 2. Replace the whole diagram by moment algebras

For each open set $S$ put

$$
M(S)=\bigoplus_{J\in\pi_0(S)} B\{m_{J,0},m_{J,1}\},
\qquad
\mathcal P(S)=\mathrm{Sym}_{B}(M(S)).
$$

The two generators for each component have cochain degree zero and weight one. For an inclusion $S\subset S'$, send each generator to the corresponding affine generator indexed by the containing component, using the same physical affine tests $1,x$. This is fixed in physical coordinates and requires no choice of bump.

The map $\mathcal A(S)\to\mathcal P(S)$ first applies $W^{-1}$ and then takes the joint conditional affine moments. It is a cochain map because affine tests annihilate the second derivative of a compact distribution. It is multiplicative: on classical exterior products the affine test integrals factor on the independent variables, also for distributional inputs. Symmetrized concatenation gives multiplication in the symmetric algebra, and the definition of the quantum product transports this identity through $W^{-1}$. The arity-zero map is the identity. For either source relation, the cochain map descends by UC237: joint moments of a Gaussian-invisible difference are scalar rapid. Naturality follows by summing the finitely many moment entries on a compact support stage when components of $S$ land in one component of $S'$. Although the list of components can be infinite, every represented support stage contributes only finitely many moment entries.

This strict natural map of graded algebras is a weightwise quasi-isomorphism by the compact primitive argument of UC237. The bump choices in that argument serve to compute the fibre. Hence the full derived tensor diagram, including its target and the comparison to it, is identified with the same diagram for $\mathcal P$. The asserted comparison can be checked on that diagram. No chain-level factorization of arbitrary compact physical kernels into finite sums of separable kernels is used.

## 3. The actual two-open incidence sequence

A component of $O$ is uniquely the intersection of one component of $U$ and one component of $V$ with nonempty intersection. This uses the fact that each physical component is an interval. Distinct nonempty intersections are disjoint intervals, and each is relatively closed and open in $O$ because both component membership conditions are relatively closed and open. Thus they give its components. Form the bipartite graph with the components of the two opens as vertices and components of $O$ as edges. Its connected components are the components of $T$. Each finite path has connected union of intervals. Conversely the union of each graph component is open, the graph-component unions are disjoint, and they partition $T$ into connected sets. This proves the identification with no finiteness hypothesis on the opens.

The graph has no cycle. Otherwise take a simple finite cycle and choose its interval with smallest right endpoint among the finitely many cycle vertices. Some right endpoint there is finite, because at least two of the cycle vertices on one side are disjoint intervals. Both neighbors intersect the chosen interval and have right endpoints at least as large. They therefore both contain points immediately to the left of that chosen endpoint. The two neighbors are distinct components of the other open, which are disjoint. This contradiction proves the claim.

For each of the two generator labels, the free module on edges maps to the free module on vertices by sending each edge to the difference of its endpoints. The map is injective. A finite nonzero edge combination has a leaf of its finite support forest, with nonzero coefficient at the corresponding vertex. Its image is the kernel of the map that sums vertex coefficients within each graph component. For a finite zero-sum family within one component, connect its support vertices to one chosen vertex by finite paths. The vertex differences along those paths write the family as a finite sum of edge differences. Over real scalars this gives an exact sequence of ordinary free vector spaces; choosing one vertex in each graph component and using paths splits it. The splitting induces maps of liquid free modules by the coproduct property since each basis vector has finitely many coefficients in its image. Tensoring the split sequence with $B$ gives the actual exact and split sequence

$$
0\longrightarrow M(O)
 \xrightarrow{(i_U,-i_V)}
 M(U)\oplus M(V)
 \longrightarrow M(T)
 \longrightarrow 0.
$$

The signs identify equal restrictions in the algebra pushout. Both affine generator labels are treated separately. The sequence itself is canonical, while the choice of splitting is needed only to verify the acyclicity below.

## 4. Derived tensor and completion

Write $S_0=\mathcal P(O)$. The diagonal $S_0$ is the quotient of $S_0\otimes_B S_0$ by all differences of corresponding polynomial generators. The finite-variable Koszul resolution on those differences gives the derived diagonal. For infinitely many generators take the filtered colimit over finite subsets of the difference generators, retaining the full ambient polynomial ring. A single difference is a polynomial coordinate after a linear change of two coordinates, and multiplication by that coordinate is injective with quotient obtained by setting it to zero, even over $\mathscr C$. Iterating proves the Koszul calculation for every finite subset. All polynomial weight objects in these resolutions are coproducts of free modules over $B$ with explicit internal weight shifts, and they compute the relative derived tensors. Indeed the derived tensor preserves coproducts and each free summand is a shift of its unit. Filtered colimits are exact in the liquid heart, as detected by its compact projective generators. This proves the resolution at infinite component count as well.

By the tensor associativity for the two coefficient maps, the two-sided tensor over $S_0$ is the derived base change of this diagonal along $S_0\otimes_B S_0\to\mathcal P(U)\otimes_B\mathcal P(V)$. Here derived tensor over $B$ and ordinary tensor agree because the polynomial algebras are coproducts of free modules over $B$. The latter ambient ring is the symmetric algebra on $M(U)\oplus M(V)$. The Koszul differential uses the image of each difference generator, namely $(i_U,-i_V)$ in that module. The split incidence sequence makes these images polynomial coordinates after a linear change of generators. For any finite subset of them the same calculation applies. The filtered-colimit Koszul homology therefore lies in degree zero, where the quotient is $\mathrm{Sym}_B(M(T))$ by the incidence sequence. The map to the target is this quotient map. Thus the observed derived product is a quasi-isomorphism at every weight.

Complete by taking the homotopy inverse limit of the finite total-weight cutoffs of the just-constructed graded relative tensor and comparison. This defines the completed relative tensor used here. Each comparison respects weight, and finite-cutoff quasi-isomorphisms pass to the homotopy limit. Equivalently, after the calculation, the split target has the product of its weight pieces as in UC231. There is no appeal to an unfiltered tensor over the ordinary infinite product algebra. For disjoint opens $O=\varnothing$ and $\mathcal P(O)=B$; the sequence has no edge terms and the resulting multiplication is the symmetric algebra decomposition for the direct sum of the two component lists. The same coproduct computation gives the usual finite family of separated inputs, with common vacuum for an empty input family.

## 5. Controls and limitations

If $U$ has two components joined by a connected $V$, the intersection has two components. Its two degree-one weight generator families map to the same family on the $V$ side. The joint incidence map remains injective, and the quotient imposes precisely the agreement of both $U$ families with the $V$ family. The calculation therefore cannot replace the two component maps by individually injective maps. It also applies if $U$ or $V$ is empty, or their union has infinitely many components. At vacuum the product is the identity over $B$. The polynomial shift keeps the single shared $\hbar$ of weight two.

The two-open comparison relates genuine multiplication along physical open inclusions. It does not define multiplication of two distributions forced to share a source coordinate, which fails by the witness in UC228. The tensor statement concerns the ambient compact moderate source class and its tested quotients, not a different source grammar retaining collision partitions as independent records. The original support-stage comparison and its separate degree-two question remain as in UC085 and UC088. This theorem uses degree-zero cohomology of a physical differential in a different diagram.

**Exact sources.** UC237 blob 5c48e75a41edbf290e06db4f5c0e77399b7e4a8e with exact non-author review UC238, UC234 blob d52ff527b010903fa7af2f2ee1f252629f7fd6c5, UC231 blob 059d1bc6b563a326db857e6cb6b4347176a0c596 and UC228 blob bc5ea5fdc7fefcf52d72970fa43d50e67e2c2b18. UC076 concerns the prior controlled-history class and supplies a scope comparison.

An exact finite endpoint control enumerates 89 admissible opens on six integer endpoints and all 7,921 ordered pairs. It checks graph acyclicity and agreement with the geometric union components. The separate noninjective and abutting-endpoint controls also pass. The finite check exercises the incidence construction. The proof above establishes its action on the actual liquid complexes.
