# EXT-015 follow-on / UC129 — when affine coefficients restrict one overlap at a time

**Theorem.** Let $V\subseteq U$ be physical opens for the declared one-dimensional Gaussian/Wick model. With its canonical transition maps, termwise spatial restriction of scalars carries every full affine coefficient descent system on $U$ to a descent system on $V$ exactly when $\pi_0(V)\to\pi_0(U)$ is a bijection. The same criterion holds at every cutoff retaining weight two. At lower cutoffs every inclusion works. For each nonidentity ordinal map the canonical algebra comparison has a defect already in weight two whenever the component map fails to be bijective. Its exact presentation is given below.

## Domain and actual affine maps

Use the ZFC, regulator, real liquid site, joint parameter category, Wick scale, and negligible-error relation of UC111 and UC123. Work in the complete nonnegatively filtered derived category $\mathcal K$ of UC120 and over the shared completed vacuum $B$. The completed tensor and all colimits in what follows are derived. Write $D(W)$ for the collision algebra, $P(W)$ for the affine readout, and $C^a(W)$ for the actual affine overlap of UC117. Here $W$ denotes either physical open. Set $X(W)$ and $J(W)$ to be the singleton and higher-block spaces of UC111.1. On each component the moment space of block size $b$ is the dual of the real polynomials of degree at most $b$ on the line. Its weight is $b$. Polynomial restriction between any two nonempty intervals identifies these spaces, using the ambient coordinate. Thus the map $j:J(V)\to J(U)$ sends each component summand of each size to its containing component by this fixed identification.

For an ordinal map $\alpha:[a]\to[b]$, let $l:L_a\to L_b$ be its map on the sum-zero spaces in UC117.1. The real model for $C^a(W)$ is the free commutative algebra over $\mathbb R[\hbar]$ on $X(W)$ in cochain degree zero and $J(W)\otimes L_a$ in cochain degree minus one, with weight zero on the copy space $L_a$. The odd generators are an exterior algebra. The free-algebra statement in derived graded real complexes uses ordinary signed coinvariants, since averaging over each finite symmetric group makes their higher derived coinvariants vanish. The formation of this algebra from free generators is natural in linear maps. Apply the coefficient and completion functor of UC108 and the actual natural diagram equivalence of UC117. The regulator and the formal quantum parameter thus remain in the comparison.

## UC129.2 — compute the algebra comparison

For each $\alpha$ form the actual canonical map

$$
  C^b(V)\widehat\otimes_{C^a(V)} C^a(U)
        \longrightarrow C^b(U).
  \tag{UC129.1}
$$

Its target is a commutative algebra, and the source is the commutative algebra pushout with its underlying derived relative tensor. [Lurie, *Higher Algebra*, Proposition 3.2.4.7 and §4.4.2](https://people.math.harvard.edu/~lurie/papers/HA.pdf#page=371).

First compute the pushout in graded real complexes using the diagram of free commutative algebras over $\mathbb R[\hbar]$. The functor taking a complex of generators to that free algebra preserves colimits. The singleton part of the pushout is exactly $X(U)$ since the ordinal arrow is the identity on singletons. Its odd part is the homotopy pushout

$$
 T_\alpha =
 \left(J(V)\otimes L_b
       \mathop{\amalg}_{J(V)\otimes L_a}
       J(U)\otimes L_a\right)[1].
 \tag{UC129.2}
$$

Here cochain shift $[1]$ places a real vector space in degree minus one. The map on odd generators $T_\alpha\to (J(U)\otimes L_b)[1]$ is induced by the two sides of the given square. The shift is outside the homotopy pushout. By exactness of real tensor and iterated cofibers its cofiber is

$$
 \left(\mathrm{cofib}(j)\otimes \mathrm{cofib}(l)\right)[1].
 \tag{UC129.3}
$$

Indeed the cofiber of the comparison from the pushout is the total cofiber of the tensor square. Taking the cofiber first in the $J$ direction and then in the $L$ direction computes that total cofiber and gives the displayed formula. This identifies the map, including its higher terms as a map of free algebras. Equation (UC129.3) is a statement about the generator cofiber.

The exact strong symmetric monoidal coefficient functor preserves this derived relative tensor by the two-sided bar of UC108. Since UC117 identifies the actual spatial maps and all ordinal maps with the free model, it also preserves the canonical comparison map. In weight two the cofiber of the full algebra map is the realized weight-two generator cofiber. To see this, all odd generators have weight at least two. A weight-two term can either be linear in such a generator, or use only the singleton and vacuum factors. The latter are identical under the comparison. The realization preserves this split weight calculation, and the strong monoidal truncation of UC120 gives the same calculation at every cutoff that keeps this weight.

In this grade write $j_2$ for the three-dimensional pair moment map per component, summed over components. Before realization, the three possible cohomology groups of the defect are

$$
\begin{aligned}
 H^{-3}&=\ker j_2\otimes\ker l,\\
 H^{-2}&=(\ker j_2\otimes\mathrm{coker}\,l)
            \oplus(\mathrm{coker}\,j_2\otimes\ker l),\\
 H^{-1}&=\mathrm{coker}\,j_2\otimes\mathrm{coker}\,l .
\end{aligned}
\tag{UC129.4}
$$

They result from the real Künneth decomposition of the two mapping cones and the shift. The higher degrees are zero in this defect grade. Nonzero real summands stay nonzero under realization, because splitting a real vector space into a nonzero line and a complement exhibits a split copy of the nonzero regulator scalar. These statements work for arbitrary component sets. All component sums are direct sums at a fixed generator weight.

The map $j_2$ is an isomorphism exactly when the component map is bijective. Missing components give a nonzero cokernel, and any two source components mapping to the same component give a nonzero kernel by taking their difference with the same pair moment. If the component map is bijective, every $j$ at every size is an isomorphism, and the singleton maps are also isomorphisms. The map $l$ is an isomorphism exactly when $\alpha$ is an identity. Indeed equality of dimensions forces $a=b$, and any failure of injectivity of the underlying ordinal map kills a nonzero difference in $L_a$. An injective order-preserving map from an ordinal to itself is the identity. Therefore for a nonidentity ordinal map a failed component bijection always makes (UC129.4) nonzero. For a component bijection the spatial maps are all isomorphisms in the models and hence (UC129.1) is an equivalence for every ordinal map. At weights zero and one the odd defect is absent and the algebra map is an equivalence for every inclusion.

## UC129.3 — consequence for descent families

Let $Y_a$ be a full affine descent family on $U$. Its transition along $\alpha$ is the stipulated equivalence after extension of scalars from $C^a(U)$ to $C^b(U)$. Restrict each term to $V$ along the corresponding spatial map. The candidate transition is induced by (UC129.1). More precisely, extension after termwise restriction is the module obtained by tensoring the source of (UC129.1) over $C^a(U)$ with $Y_a$. The restricted target is obtained by tensoring $C^b(U)$ with $Y_a$ over that same algebra. Associativity of the relative tensor gives these identifications. The transition and its higher coherences are inherited from the original family, using the canonical comparison maps. In particular it gives a descent family if (UC129.1) is always an equivalence. If a component is missed or merged, take the affine family of the regular collision-algebra module $D(U)$. For this family $Y_a=C^a(U)$, so the transitions after restriction are exactly (UC129.1). For the first coface from $[0]$ to $[1]$ it fails by (UC129.4). This is a genuine full system with a failed canonical restriction, not a claim that every individual system fails.

For arbitrary physical inclusions the transport of UC123 remains available using the inverse of UC120, restriction of the recovered collision module, and scalar extension to $C^a(V)$ for each $a$. At cutoff $N$ it has an explicit bounded formula: take the restricted underlying totalization of $Y_b$ from cosimplicial degrees at most $\lceil N/2\rceil-1$, take its weight cutoff, restrict its collision action to $V$, and extend to the cutoff of $C^a(V)$. UC120 and UC114 identify this partial totalization with the recovered module through the cutoff. Restrictions preserve limits, and the cutoff functor preserves relative tensor and limits as in UC120. This formula does not require arbitrary tensor products to commute with infinite totalizations. It provides the spatial transition on whole affine systems for every inclusion, despite the failure of individual term restriction. Where the component criterion holds, the two transitions agree by the canonical base-change equivalences.

## Controls and scope

- Shrinking each of the components to one nonempty interval gives a component bijection, including on opens with infinitely many components. All comparisons are equivalences. The two empty opens give the same result for the common vacuum.
- At the first coface $l:0\to L_1$, inclusion of one component into a two-component union misses three weight-two classes in degree minus one. Inclusion of two components into an interval containing them gives three kernel classes in degree minus two. The map from the empty open to one interval is the missed-component case of UC123.
- At the first codegeneracy $l:L_1\to0$, the same missed-component and merged-component cases move down to degrees minus two and minus three respectively. The shift tests the derived pushout rather than an underived identification.
- Both descent results use the declared liquid models and the common regulator scalar. The obstruction concerns spatial restriction of affine systems. It is distinct from the sharp physical-cover bound of UC126 and the older support-stage comparison.

## Frozen inputs

| Input | Git blob |
| --- | --- |
| [AFFINE_READOUT_DERIVED_RELATIONS_UC108.md](AFFINE_READOUT_DERIVED_RELATIONS_UC108.md) | `e281fd2413ab0713d4e3c825f7d02ea38b55f322` |
| [AFFINE_RELATIONS_WEISS_DESCENT_UC111.md](AFFINE_RELATIONS_WEISS_DESCENT_UC111.md) | `84565945085336d86ab731355f9029328018aec7` |
| [AFFINE_COLLISION_RECONSTRUCTION_UC114.md](AFFINE_COLLISION_RECONSTRUCTION_UC114.md) | `2564ed9c29800d3c903393f4f99e5bcb85e0bf21` |
| [EXPLICIT_AFFINE_OVERLAP_DIAGRAM_UC117.md](EXPLICIT_AFFINE_OVERLAP_DIAGRAM_UC117.md) | `b19dbf62564cd7e37273533ac12984d662621ebb` |
| [AFFINE_COEFFICIENT_DESCENT_UC120.md](AFFINE_COEFFICIENT_DESCENT_UC120.md) | `e3d5109f7f8cfca782a69c7ef23146cc197a3bd0` |
| [SPATIAL_COEFFICIENT_WEISS_DESCENT_UC123.md](SPATIAL_COEFFICIENT_WEISS_DESCENT_UC123.md) | `09281c46e5da29c39214adb89325964e779aa797` |
| [SHARP_COEFFICIENT_COVER_BOUND_UC126.md](SHARP_COEFFICIENT_COVER_BOUND_UC126.md) | `481fb1f47735e92f8674007c0b889579d84579a3` |
