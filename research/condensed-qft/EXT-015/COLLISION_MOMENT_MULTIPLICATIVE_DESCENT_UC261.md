# EXT-015 follow-on / UC261 — multiplicative gluing with all collision moments

**Candidate theorem.** On the real line, the overlap-closed quantum model of UC258 has the derived relative product equivalence over the actual algebra of any two opens' intersection. More generally its augmented Čech diagram for every ordinary open cover is a colimit in weight-graded derived commutative algebras over the actual vacuum. This regime uses all the collision-block moments. The known linear Weiss comparison is a separate statement about a linear homotopy colimit. The assertions pass to the specified split total-weight completion.

## 1. Diagram and comparison type

Keep the fixed common ordinary smooth parameter graph and auxiliary Gaussian width of [UC258](OVERLAP_COHOMOLOGY_SMOOTH_CENTER_CORE_UC258.md). Write $B=C[\hbar]$ for its actual vacuum with $\hbar$ of weight two. Before completion let $F(U)$ be its actual overlap-closed quantum cochain algebra on $U$. In the category of weight-graded derived modules over $B$, write $M(U)$ for the free module on the generators indexed by a component $I$ of $U$, a collision-block size $b\ge1$, and one of its $b+1$ moments. Such a generator has cochain degree zero and weight $b$. Use the coproduct over these labels. Inclusion of opens sends each basis vector to the basis vector of the same moment and size in the containing component. The natural multiplicative moment quasi-isomorphism of UC258 gives the derived identification

$$
F(U)\simeq\mathrm{Sym}_{B}(M(U)).
$$

Its actual map first uses inverse Wick transport. The polynomial algebra in this display is the free derived commutative algebra on $M(U)$: it is a coproduct of free copies of $B$ in the indicated weights, derived tensor products of such free modules are computed by their ordinary tensor products, and finite symmetric coinvariants over the real liquid unit are computed by the averaging idempotent. The normalization and all structure maps are those of UC258, with common scalar $B$. In particular $F(\varnothing)=B$.

For two opens $U,V$, their two inclusions of the intersection agree in the union. Multiplication is balanced over that intersection and induces

$$
F(U)\otimes^L_{F(U\cap V)}F(V)\longrightarrow F(U\cup V).
\tag{UC261.1}
$$

The map uses the actual Wick multiplication in $F$, or the two-sided derived tensor bar with the same multiplication. In the commutative category it is the derived algebra pushout map. For a family of opens, the Čech diagram below takes coproducts over index tuples in the category of derived commutative algebras over $B$. Those coproducts are derived relative products over $B$. They differ from the linear coproducts used for a Weiss augmentation.

## 2. Two opens

Apply the bipartite interval graph of [UC240](MULTIPLICATIVE_EXCISION_GAUSSIAN_WICK_UC240.md) to $U,V$. Its vertices are their two lists of components, its edges are the components of their intersection and its connected components are the components of their union. The graph is a forest. The real span of its edges injects by the signed incidence map into the span of its vertices, with quotient the span of its connected components. Each basis vector in the explicit root-and-path splitting has finite output support. Taking a direct sum of these real split sequences over the block sizes and their moments, then extending by the free weights and the algebra $B$, gives the split sequence

$$
0\longrightarrow M(U\cap V)
 \longrightarrow M(U)\oplus M(V)
 \longrightarrow M(U\cup V)\longrightarrow 0.
\tag{UC261.2}
$$

This is a sequence in the actual liquid module category by its free coproduct universal property. The signed map uses the two actual inclusions. The quotient generator maps agree with those of the multiplicative comparison.

The polynomial diagonal resolution of UC240 applies separately to all listed generators. Before their images are substituted, a finite list of differences of the two copies is a regular sequence of polynomial coordinates over $B$. After substitution the same property follows from the weight-preserving splitting of (UC261.2). Thus the finite Koszul complexes have homology in degree zero and impose just the stated identifications. The resolution on the entire possibly infinite index set is the filtered colimit of these complexes in the full polynomial ring, with exact filtered colimits as in UC240. It computes (UC261.1), giving the polynomial algebra on the quotient in (UC261.2). The actual target map is this quotient by the multiplicative comparison. This proves the two-open equivalence, including the empty or disjoint case as a tensor over the true vacuum.

## 3. Arbitrary ordinary covers in derived algebras

Let $(U_i)$ be any set-indexed ordinary open cover of $U$. Replace every member by its family of connected components to analyze the generator diagram, keeping the original Čech indices. For a finite tuple of cover indices, the components of its intersection correspond exactly to nonempty intersections of one component interval from each member. Indeed the component choices are locally constant on the intersection, and each nonempty intersection of chosen intervals is connected. These are exactly the simplices of the nerve of the component-interval cover. Repeated original indices in an intersecting tuple force the same component choice. The face maps on generators forget the corresponding component choice and leave the block moment fixed. Thus the ordered Čech chain object of generator modules is, separately for every block moment, the augmented simplicial chain object of the interval nerve with values in free copies of $B$. Restricting to strictly ordered vertices gives the usual simplicial chain complex through the repeated-tuple and reordering comparison of 135, Lemma 135.3a. This comparison uses finite extensions of the same intersections. Equivalently one may apply the normalized full-tuple comparison of UC231 to that same family of component intervals.

Here is exactness of the augmented real chain complex on each component of $U$. The graph of intersecting intervals is connected on that component. Indeed each graph-component union is open, distinct graph-component unions are disjoint, and each is connected by finite paths of overlapping intervals. Any real cycle involves finitely many intervals. Enlarge them by finitely many paths in this graph to a finite connected interval family. In a finite connected family choose an interval with smallest right endpoint. If it has any neighbors, all of them and the chosen interval intersect simultaneously just to the left of this endpoint. This follows because each neighbor starts before that endpoint and ends at or after it. If the smallest endpoint is infinite, all right endpoints are infinite and the same assertion holds far enough to the right. Thus the link of the chosen vertex in the full interval nerve is a simplex. Sending the vertex to one fixed neighbor and fixing all other vertices gives a simplicial retraction contiguous to the identity, since the union of a simplex containing the old vertex with its neighbor is again a simplex. The remainder is connected by the same retraction. Iterating contracts the finite nerve to one vertex; the one-vertex case starts or terminates the argument. Consequently any finite reduced cycle bounds in the full component nerve. Degree zero is exactly one copy of the reals per union component, with the stated augmentation.

The real augmented sequence is consequently exact. It admits a linear splitting, with each basis vector mapping to a finite linear combination of basis vectors. Such maps give liquid maps of the corresponding free modules by the coproduct universal property. Extend that calculation over $B$ and take the direct sum over the block-moment types with their weights. It follows that the augmentation of the derived generator-module Čech colimit to $M(U)$ is an equivalence. The normalized finite-tuple chain calculation takes place in free generator modules, and no pointwise detection of general liquid sections is invoked.

Apply the free commutative algebra functor in the weight-graded derived category. This functor is left adjoint to the underlying derived module functor, so it takes this augmented homotopy colimit to a colimit. On every intersection its value is the polynomial moment model identified in Section 1. The free functor also takes the coproduct over index tuples to the required algebra coproduct. The transported Čech augmentation is therefore the actual one for $F$, as a diagram of algebras. Empty intersections contribute the initial algebra $B$. If the physical open and cover are both empty, the generator module is zero and the same conclusion gives the initial algebra. In the presence of infinitely many intervals, chains and simplicial homotopies above remain finite per basis vector; arbitrary coproducts are already part of the prescribed category.

## 4. Completion and controls

First carry out the derived computations in the nonnegative graded category. At a finite total-weight cutoff discard the higher weights in the resulting diagrams and maps, using the same formal $\hbar$ throughout. The weight-preserving equivalences just proved provide equivalences at every finite cutoff. The split completion is the homotopy inverse limit of these finite weight constructions, as in UC231 and UC240. This defines the completed comparisons without interchanging an unrelated infinite coproduct with completion.

For the disconnected two-open test, let one open have two components each meeting the other connected open. The two corresponding intersection generators of a fixed moment type may agree in one vertex algebra. They are independent as signed differences in the combined vertex module, so no extra derived degree occurs. This holds in particular for the three moments of the pair block, as well as for its two single-slot affine moments considered separately. The proof also retains the positive-weight vacuum powers over an empty intersection.

For an ordinary cover a pair of field positions may be spread across members that never contain both. The algebra colimit can form their product from local generators. This is why the proof uses a derived algebra colimit and carries no claim that the same ordinary cover gives the underlying linear Weiss augmentation. The gluing theorem applies to the explicit smooth-center Wick model and computes the full old collision-partition cohomology. It does not define the obstructed raw overlap product on all old source histories or settle the independent degree-two liquid support comparison.

## Frozen dependencies

| Source | Exact blob |
| --- | --- |
| [SOURCE_CONTROLLED_COMPLETED_WEISS_135.md](SOURCE_CONTROLLED_COMPLETED_WEISS_135.md) | 62d91e9d5f38fc85cf2793507d887d526eccce7a |
| [COMPLETED_WEISS_GAUSSIAN_TESTED_UC231.md](COMPLETED_WEISS_GAUSSIAN_TESTED_UC231.md) | 059d1bc6b563a326db857e6cb6b4347176a0c596 |
| [MULTIPLICATIVE_EXCISION_GAUSSIAN_WICK_UC240.md](MULTIPLICATIVE_EXCISION_GAUSSIAN_WICK_UC240.md) | 8a720b80a0952371f0f4fd39d93f16f123839dba |
| [PARTITIONWISE_GAUSSIAN_MOMENT_COMPARISON_UC255.md](PARTITIONWISE_GAUSSIAN_MOMENT_COMPARISON_UC255.md) | 0dffd742d400cde61dd5099ab607e19f0ea2e73a |
| [OVERLAP_COHOMOLOGY_SMOOTH_CENTER_CORE_UC258.md](OVERLAP_COHOMOLOGY_SMOOTH_CENTER_CORE_UC258.md) | eea12a23753c26b80d097bb1f77dc47b9d46b9b1 |
