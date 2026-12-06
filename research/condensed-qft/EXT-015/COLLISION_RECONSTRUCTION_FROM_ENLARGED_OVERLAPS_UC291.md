# EXT-015 follow-on / UC291 candidate — collision reconstruction from enlarged derived overlaps

**Claim.** The collision-moment algebra of the old smooth-center core, with its scalars extended to the actual enlarged vacuum, is recovered by the complete derived overlap diagram of its map into UC285's enlarged algebra. At each physical open the first derived self-overlap has a split summand carrying the exterior algebra of the old collision relations over the affine moments. The splitting of this summand uses compact representatives on that open. The reconstruction and quotient to the affine overlap diagram are natural. Neither claim requires a computation of the full cohomology of the enlarged algebra.

## 1. Actual arrows and the common scalar

Use the ordinary common parameter witness rule of 126, with its actual liquid parameter module complexes. The same constructions give the ordinary differentiable module-sheaf version in each fixed coefficient test with the comparison and source hypotheses of UC285 and UC288. Use the original joint monoidal category of UC099 and UC105 and treat the enlarged scalar as an internal algebra in it. Use nonnegative total weights, the associated graded derived tensor, and its split weight completion. Relative tensors are derived and completed in these weight rules. One can construct the real liquid products in the stable category and use the ordinary graded module-sheaf bar separately at fixed tests. There is no assertion that arbitrary coefficient evaluation commutes with any derived tensor or limit.

Let $B^\times$ be the polynomial formal quantum vacuum over the actual common scalar $\mathbf C^\times$ of UC285, with weight two on $\hbar$. Write $Y$ for the actual enlarged algebra over this base. Work first in the common classical coordinates given by the finite $W^{-1}$ of 111 in every total weight. That sends the quantum differential and product to the free differential and the independent-slot exterior product. At the end the algebra maps are transported by the same $W$.

Form the classical smooth-center core before taking auxiliary Gaussian observations. Use the sources of UC258.1 with compact smooth joint center coefficients, an actual old zero-vertex scalar coefficient, and the finite normal jets of an old physical partition. Take their actual image in the old rapid quotient. The ordinary exterior product preserves this core, even over overlapping opens, by independent concatenation of smooth joint centers and multiplication of old scalars. The free differential preserves it by the finite center and normal derivative rule. These are the source arguments of UC258 §§1–2 before taking its Gaussian image. At a fixed compact stage the complete coefficients and the genuine parameter rows use exactly the UC258.1 seminorms. All inclusions use extension of the actual compact kernels. In particular the resulting core has an actual algebra map to $Y$ on all opens by UC285. No factorization through a Gaussian image is needed to define this map.

The core has the natural block-affine moment map of UC258 §4. Here it applies directly to each old partition, whose projections already act on the original rapid quotient by UC073. The same compact center homotopy used in UC258 §3 for each block applies before observation. The normal-jet reduction is the finite polynomial reduction of UC073. The remaining center derivatives have moment-dual compact bumps and their actual compact Green corrections. Convolution for a corrected moment input stays in a compact interval hull, and transferring derivatives to the smooth coefficient gives fixed finite smooth seminorm estimates. Consequently the maps and contractions preserve UC258.1 stages and their inherited rapid relation, by the whole-source maps of UC073. They give the exact weightwise polynomial quasi-isomorphism in the unobserved core. The finite component occupancy argument of UC076 applies over each compact support. These are maps and homotopies on actual coefficient witnesses, so the calculation also holds on each fixed-test parameter complex. In the liquid version the same stage maps verify the identities on cover-local representatives.

Match scalars by derived extension along $B\to B^\times$ from the old common vacuum. The old moment model is weightwise free over $B$, so the extension gives the ordinary polynomial moment object $D$ over $B^\times$, with derived completion. The actual core map induces an algebra arrow $f:D\to Y$ in this category, through the canonical moment equivalence of the core. This construction uses no flatness of the scalar homomorphism.

Let $P$ be the polynomial algebra over $B^\times$ on the two singleton affine generators per connected component. On $Y$ take the full ordinary affine moments per component, with actual support cutoffs constant near the compact occupied region and then compact physical forgetting. Every scalar so obtained belongs to $\mathbf C^\times$ by UC285. These maps preserve rapid errors. After taking affine moments, independent exterior products give the products of moments on independent slots, so this is an algebra map $r:Y\to P$. In the classical coordinates free differentiation applies a second derivative in a slot, and an affine test annihilates it. Thus the map is a cochain map. The moment maps on the old smooth-center core agree exactly with the composite of its block moment map and the affine fold $\pi:D\to P$. This is the substitution of the same two affine variables into all blocks of one component. In particular $r f=\pi$ with the indicated coherent factorization. It is natural for open inclusions and component mergers, uses the same actual scalar including the empty open, and is compatible with the independent input maps of the smooth-center core. The three algebras have weight zero equal to the same scalar in cochain degree zero.

## 2. An objectwise affine retraction over the collision algebra

Choose one physical open. In each component choose closed compact smooth representatives of the two singleton moments. Their products in $Y$ define an actual section $s:P\to Y$ of the moment evaluation $r$, since $P$ is polynomial on those generators. Use these same singleton representatives, and closed smooth compact center bump jets dual to the higher block moments, to define a polynomial inverse to the old core's moment equivalence on this open. A dual basis for a block of size $b$ can be obtained from $b+1$ disjoint small translated bump windows with an invertible moment matrix, or from successive derivatives of one compact bump. This gives a strict polynomial representative $f_0$ of $f$ for this open, including after changing scalars. All maps are actual maps on parameter and coefficient rows because the representatives are fixed physical kernels and scalar coefficients act by the common scalar source maps. Each polynomial of fixed weight uses only finitely many chosen generators. Local families with finitely many occupied components therefore use only finitely many choices on each source stage.

For each higher-block generator $y$ the difference $s\pi(y)-f_0(y)$ has an actual compact primitive $h_y$ in $Y$. Use the compact telescopes and Vandermonde linear combinations of UC288 for a point representative of the chosen block moments. The difference between those point representatives and the chosen smooth center representative has the same zero old moments, hence the original compact primitive of UC073. Its inclusion in $Y$ is still a primitive. These choices can be made on constant physical coefficients, then extended as actual compatible constant rows and multiplied by the enlarged scalar. For the singletons take zero homotopy because the representatives were chosen identically. Each primitive is in cochain degree minus one and the weight of the generator. Thus $r(h_y)=0$.

Use the polynomial de Rham interval with parameter $t$ and $dt$ of cochain degree one, both of weight zero. Its inclusion of constants is a homotopy equivalence of real complexes by polynomial integration. Tensoring that explicit contraction in each weight gives a path object for the present calculation, with evaluations at zero and one giving the given endpoints. Send a polynomial generator $y$ to

$$
f_0(y)+t\,d h_y+dt\,h_y .
$$

The last notation puts the polynomial interval factor on the left of the relevant $Y$ factor. The total differential vanishes on the expression because the two terms in $dt\,d h_y$ cancel. Freeness of the polynomial generator algebra gives a multiplicative path between $f_0$ and $s\pi$. Under $r$ it is the constant path at $\pi$, since $P$ is in cochain degree zero and $r(dh_y)=0$. This gives the affine section as a map of algebras under $D$, with its composite under $P$ equal to the identity. Only this local splitting uses these moment and primitive choices. The arrow $Y\to P$ under $D$ is the canonical one from §1.

## 3. The relations in the first derived self-overlap

Use the genuine derived tensor over $D$. Functoriality for the retraction in §2 gives a split quotient

$$
Y\widehat\otimes_D Y
\ \longrightarrow\
P\widehat\otimes_D P
$$

on each physical open, with a section in the derived category. The arrow displayed is natural. Its section here is objectwise. The composite of $s$ and $r$ under $D$ is the identity, so all inherited affine relation classes in this split factor lift without requiring an ambient cohomology calculation.

In triangular coordinates $D=P[z_\alpha]$, where $z_\alpha=y_\alpha-\pi(y_\alpha)$ and each $\alpha$ indexes a higher block moment in an occupied component. Resolve the quotient $P$ by the Koszul complex adjoining a degree-minus-one variable of the same weight for each $z_\alpha$, with differential $z_\alpha$. The divided total-degree contraction of UC108 proves exactness, including arbitrarily many component labels through the finite support of each monomial. The terms are free graded modules before weight completion. They compute the derived tensor by the finite weight comparison of UC108 and its module bar. Repeating the calculation over $B^\times$ uses the same formulas on free graded modules. Tensoring with $P$ kills the Koszul differential and leaves the exterior relation algebra over $P$. Thus the three old pair differences in one connected interval, which are boundaries in $Y$, occur as independent degree-minus-one classes of weight two in this factor of the first derived overlap. Under inclusion of components they have the natural quotient images given by the same affine map and the Koszul construction, including merging two triples of relation classes. The section used to identify their lifts need not commute with such mergers.

## 4. Recovery from the full overlap diagram

For a nonnegatively filtered complete module $M$ over $D$, take the Amitsur cosimplicial diagram with term $M\widehat\otimes_D Y^{\widehat\otimes_D(q+1)}$ in degree $q$. This uses the actual map $f$, inserted units in cofaces, and the actual multiplication in codegeneracies. Put $J=\mathrm{fib}(D\to Y)$ in the category of modules over $D$. The finite partial totalization has fiber from $M$ canonically given by

$$
M\widehat\otimes_D J^{\widehat\otimes_D(q+1)} .
$$

Apply the finite punctured cube argument of UC114 to this arrow. Its hypotheses are exactness of the stable relative tensor and the fact that the cube uses only finite limits before completion. In the complete category the product and associated graded calculation are as in UC105.6 and UC114.2, or the same nonnegative graded bar followed by split completion on the fixed-test axis. In particular the associated graded of the relative tensor is computed by the graded two-sided bar. The argument is the stable monoidal statement of [Mathew, Naumann and Noel, Proposition 2.14](https://arxiv.org/pdf/1507.06869#page=10) applied to the relative unit $D$.

By §1 the fiber $J$ vanishes in weight zero. The bar estimate therefore makes the displayed fiber zero below weight $q+1$. This gives recovery of each fixed weight after finitely many partial totalizations. Associated grade preserves limits in the complete stable category, and its zero detection holds by completeness, as in UC114. Hence the full totalization augments from $M$ by an equivalence. Taking $M=D$ gives the canonical reconstruction of the collision algebra after scalar extension, with the actual independent-input maps of the core. All naturality follows from the based arrow $f$ and the limit cones. This reconstruction keeps the comparison to $D$ as part of the overlap diagram.

There is a concrete obstruction to recovery at one finite stage on a nonempty open. Under the retraction of §2 the unit $D\to\mathrm{Tot}_q(Y^{\widehat\otimes_D(\bullet+1)})$ factors objectwise through the corresponding affine partial totalization. The power of order $q+1$ of any one chosen pair-difference variable in a component maps to zero there by UC114.2. It is nonzero in $D$ in weight $2(q+1)$ by the polynomial model. Therefore no finite partial totalization recovers the whole algebra. The estimates guarantee recovery strictly below $q+1$ and exhibit failure at weight $2(q+1)$; a sharp first failing weight for the enlarged diagram would require more information about $J$. At the empty open $f$ is the scalar identity and every partial totalization already recovers the scalar.

## 5. Scope

This comparison uses the natural map from the old smooth-center collision algebra into the enlarged actual Wick algebra. It retains old collision information in the derived overlap data of that map. The old collision classes still have the forced identifications in single-copy degree-zero cohomology proved in UC288. There is no reconstruction claim from the single algebra $Y$ with the based comparison forgotten. The full enlarged cohomology, its derived relative product over physical intersections, the original mixed-family recovery and the separate unconditional support comparison retain their distinct obligations.

## 6. Frozen dependencies

| Source | Exact blob |
| --- | --- |
| [RENORMALIZED_QUANTUM_STRUCTURE_111.md](RENORMALIZED_QUANTUM_STRUCTURE_111.md) | b7b1e5f970904d6e7de065a4fedd382e212a3022 |
| [COMBINED_PARAMETER_LIQUID_REALIZATION_126.md](COMBINED_PARAMETER_LIQUID_REALIZATION_126.md) | 5b05c6147d237ca1d22e4dcbce9262b0f038c163 |
| [FINITE_PARTITION_TENSOR_UC073.md](FINITE_PARTITION_TENSOR_UC073.md) | 1201a231c6573fd09f71ecb74ceb667398cae58f |
| [ARBITRARY_SEPARATED_OPENS_INTEGRATION_UC076.md](ARBITRARY_SEPARATED_OPENS_INTEGRATION_UC076.md) | 1a876fb9009adcb881fcd0eca9ea672d38ee0a82 |
| [JOINT_LIQUID_FILTERED_COMPLETION_UC099.md](JOINT_LIQUID_FILTERED_COMPLETION_UC099.md) | 8124c1c3d7283c8642536415b8b0064de49781e7 |
| [AMBIENT_COMPLETED_LIQUID_TENSOR_UC105.md](AMBIENT_COMPLETED_LIQUID_TENSOR_UC105.md) | 61968c2deae30f0f9d7a9b382b4cfa3c098bfe1c |
| [AFFINE_READOUT_DERIVED_RELATIONS_UC108.md](AFFINE_READOUT_DERIVED_RELATIONS_UC108.md) | e281fd2413ab0713d4e3c825f7d02ea38b55f322 |
| [AFFINE_COLLISION_RECONSTRUCTION_UC114.md](AFFINE_COLLISION_RECONSTRUCTION_UC114.md) | 2564ed9c29800d3c903393f4f99e5bcb85e0bf21 |
| [OVERLAP_COHOMOLOGY_SMOOTH_CENTER_CORE_UC258.md](OVERLAP_COHOMOLOGY_SMOOTH_CENTER_CORE_UC258.md) | eea12a23753c26b80d097bb1f77dc47b9d46b9b1 |
| [FACTORIZED_WHOLE_HISTORY_QUANTUM_ALGEBRA_UC285.md](FACTORIZED_WHOLE_HISTORY_QUANTUM_ALGEBRA_UC285.md) | d5da4345bae3832f9beb6f17ad002e987e1b5431 |
| [INHERITED_COLLISION_CLASS_IMAGE_UC288.md](INHERITED_COLLISION_CLASS_IMAGE_UC288.md) | 20beaa90d61ff24cd9dff31a4df2749e1aaf73e4 |
| [INHERITED_COLLISION_CLASS_ACCEPTANCE_UC290.md](INHERITED_COLLISION_CLASS_ACCEPTANCE_UC290.md) | 10b1fdc409d6714f37ca8f87b4f80096488aa27a |
