# EXT-015 follow-on / UC135 — sharp finite affine descent for coefficient systems

**Theorem.** In the declared one-dimensional Gaussian/Wick collision model on any nonempty physical open, fix a cutoff that keeps weights strictly below $N$, and allow coefficient modules with no grades below $m$, where $0\le m<N$. Use affine overlaps only in degrees zero through $n$, with all ordinal maps and their coherences. Canonical extension of scalars gives an equivalence from collision-algebra modules with these weight bounds to the category of compatible partial systems exactly when

$$
 m+2(n+1)\ \ge\ N .
 \tag{UC135.1}
$$

In that range every compatible partial system extends to a full affine system, uniquely up to equivalence with its given partial identification, and all coefficient maps are recovered. Below the threshold the canonical comparison fails full faithfulness. There is no finite $n$ that suffices on a nonempty open without an upper weight cutoff. The empty open admits every degree bound.

## Domain, categories and finite comparison

Use ZFC and the liquid site, joint parameter category, declared regulator, scale and rapid relation of UC120 and UC132. Let $\mathcal K$ be the complete decreasing nonnegatively filtered derived category, with tensor as in UC105 and weight-zero scalar $K$. Put $D=D(U)$ for the collision algebra, $P=C^0(U)$ for the affine readout and $C^a=C^a(U)$ for the actual overlap algebras. Use the natural cosimplicial diagram of UC117. Its coaugmentation is the actual map from $D$. Every algebra map is the common scalar identity in associated weight zero. All tensors are completed and derived. Work either in $\mathcal K$, or in the cutoff category $\mathcal K_{<N}$ of UC120 with the actual cutoffs of these algebras. In cutoff formulas the symbols $D,P,C^a$ denote those cutoffs. A module has weights at least $m$ when all its associated grades below $m$ vanish.

Define $\mathcal A_m$ to be the full category of modules over $D$ of weights at least $m$ in the chosen ambient category. Let

$$
 \mathcal Z_{n,m}=\lim_{[a]\in\Delta_{\le n}}
     \mathrm{Mod}_{C^a}(\mathcal K)_{\ge m},
 \tag{UC135.2}
$$

using $\mathcal K_{<N}$ in the cutoff case. The index is the **full** subcategory of the simplex category in the indicated degrees. Its arrows act by extension of scalars. The limit specifies modules $Z_a$ together with equivalences of their scalar extensions and all coherence data over the indicated index. By the leading-weight bar lemma UC132.1, scalar extension preserves weights at least $m$. The categories in (UC135.2) are stable and the arrows are exact. The weight conditions are preserved by limits because associated grade preserves limits, as in UC114 and UC120. In particular the limit category is stable and its zero object and fibers are computed componentwise.

Extension from $D$ gives the canonical comparison $F_n:\mathcal A_m\to\mathcal Z_{n,m}$. For a partial system $Z$, the given structure equivalences define a coherent underlying cosimplicial diagram by applying the units of extension and restriction and then restricting to $D$. Define

$$
 R_n Z=\lim_{[a]\in\Delta_{\le n}}\mathrm{Res}_{D}^{C^a} Z_a
 \tag{UC135.3}
$$

on that underlying diagram. It has weights at least $m$. The formula is right adjoint to $F_n$. Indeed maps from $F_n M$ to $Z$ are the limit of the termwise mapping spaces, with transitions encoded by the given coherences, and each term identifies by adjunction with maps from $M$ to the restricted module. The resulting limit is the mapping space from $M$ to (UC135.3). The functor $R_n$ is exact by stability and exactness of the restriction functors. All module limits are formed on the underlying objects with their induced actions.

## UC135.3 — partial data survive their totalization

Suppose a partial system $Z$ is nonzero. Then $Z_0$ is nonzero, since a vertex from $[0]$ to each $[a]$ expresses every $Z_a$ as an extension of $Z_0$. By completeness or the finite cutoff, the associated grades detect zero. Denote the first nonzero grade of $Z_0$ by its weight $t$, so $t\ge m$. The leading-weight lemma of UC132 shows that each $Z_a$ has the same leading weight and that every transition on the restricted diagram induces an equivalence on that grade. More explicitly, the map on restricted objects is the adjunction unit followed by the descent equivalence. At their first grade the extension bar has only weight-zero algebra factors and the unit map is the identity over $K$. This supplies the equivalence at weight $t$ for every ordinal map. All weights below $t$ vanish.

The index $\Delta_{\le n}$ has terminal object $[0]$. Its groupoidification is therefore contractible. The diagram of grades at weight $t$ sends every arrow to an equivalence, so factors through that groupoidification and has limit equivalent to the grade of $Z_0$ at weight $t$. One can also identify it with a constant diagram using the natural arrows to $[0]$. Since associated grade preserves limits, this is the weight $t$ grade of $R_n Z$. It is nonzero. Thus $R_n$ detects zero objects. Its exactness implies conservativity by applying it to the fiber of any proposed equivalence. This argument handles arbitrary partial systems in the limit, with no assumption of prior extension to higher overlap degrees.

## UC135.4 — the unit and the sharp threshold

Let $I=\mathrm{fib}(D\to P)$ in modules over $D$. In the complete category it starts at weight two, where it is the scalar copower of the three-dimensional real pair moment space for each component of $U$. At a cutoff the corresponding fiber is its cutoff by exactness. Set $k=n+1$. Applied to $F_n M$, the right adjoint is the genuine partial totalization $T_n(M)$ from UC114. The adjunction unit is its coaugmentation. The natural fiber sequence of UC114 is

$$
 I^{\widehat\otimes_D k}\widehat\otimes_D M
    \longrightarrow M\longrightarrow R_n F_n M .
 \tag{UC135.4}
$$

This sequence uses the punctured cube on $k$ positions and its finite limit. The cutoff preserves both the sequence and its derived products. [Mathew, Naumann and Noel, Proposition 2.14](https://arxiv.org/pdf/1507.06869#page=10).

If $M$ has weights at least $m$, (UC132.1) implies the fiber has weights at least $m+2k$. For cutoff $N$ satisfying (UC135.1), every retained grade is zero. Thus the unit is an equivalence for all $M$ and $F_n$ is fully faithful. For any partial system $Z$, the triangle identity says that $R_n$ of the counit at $Z$ is inverse to the unit at $R_n Z$. Conservativity then gives the counit equivalence. This proves essential surjectivity and identifies the explicit inverse (UC135.3). Applying the full extension diagram to $R_n Z$ supplies its full affine system, and its restriction to the finite diagram is the counit equivalence. The full descent equivalence UC120 and (UC135.1) give uniqueness with its partial identification and recovery of mapping spaces.

For sharpness, suppose $U$ is nonempty and $M$ has first nonzero weight $t$. If the grade at weight $t+2k$ is kept, repeated application of (UC132.1) identifies the first grade of the fiber in (UC135.4) with

$$
 \bigl(\mathrm{gr}_2 I\bigr)^{\otimes_K^L k}
       \otimes_K^L\mathrm{gr}_t M .
 \tag{UC135.5}
$$

The pair moment in any one component gives a split scalar copy in $\mathrm{gr}_2 I$. The displayed grade thus contains a split copy of $\mathrm{gr}_t M$ and is nonzero. For any specified $m<N$ use the pure step at weight $m$ on $K$, with a module action through $D\to P\to K$. It has first weight $m$. Consequently $F_n$ fails full faithfulness if $m+2k<N$, since the adjunction unit fails for this module. In the complete category any finite $n$ likewise has a nonzero defect for every nonzero module on a nonempty open. If $U=\varnothing$ then $I=0$ and the same adjunction proves equivalence for every $n$, with the constant overlap algebra equal to the vacuum. If all retained weights are below $m$, both restricted categories are zero.

## UC135.5 — finite physical restriction and controls

At a valid cutoff, arbitrary compatible partial input can be transported to a smaller open by (UC135.3), restriction of the resulting collision module, and extension to its overlap algebras on the smaller open. This uses the transport of UC123 and UC132; restriction of scalars preserves the underlying grades. If one instead transports the partial totalization of an actual full system with first weight $t$ below the threshold, the exact difference from transporting its true module still starts at $t+2(n+1)$. The fiber (UC135.4) keeps its first grade upon physical restriction and upon extension to each smaller overlap by (UC132.1). This includes the empty target and distinguishes the truncation error from the direct-restriction obstruction of UC132.

- For coefficients starting in weight zero and keeping weights through three, degrees zero and one of the affine diagram suffice, with all the maps and coherences in those degrees. At weight four degree two is needed for the same uniform guarantee.
- For a system starting in weight three and keeping weights through five, degrees zero and one suffice. The affine readout alone leaves a defect at weight five.
- The proof applies to nonsplit filtrations. In particular it uses the first associated grade and does not substitute the underlying level-zero object of a filtration.
- The sharpness statement concerns the canonical comparison to this particular finite overlap diagram. The result concerns the declared model and does not change the separate historical support comparison.

## Frozen inputs

| Input | Git blob |
| --- | --- |
| [JOINT_LIQUID_FILTERED_COMPLETION_UC099.md](JOINT_LIQUID_FILTERED_COMPLETION_UC099.md) | `8124c1c3d7283c8642536415b8b0064de49781e7` |
| [AMBIENT_COMPLETED_LIQUID_TENSOR_UC105.md](AMBIENT_COMPLETED_LIQUID_TENSOR_UC105.md) | `61968c2deae30f0f9d7a9b382b4cfa3c098bfe1c` |
| [AFFINE_COLLISION_RECONSTRUCTION_UC114.md](AFFINE_COLLISION_RECONSTRUCTION_UC114.md) | `2564ed9c29800d3c903393f4f99e5bcb85e0bf21` |
| [EXPLICIT_AFFINE_OVERLAP_DIAGRAM_UC117.md](EXPLICIT_AFFINE_OVERLAP_DIAGRAM_UC117.md) | `b19dbf62564cd7e37273533ac12984d662621ebb` |
| [AFFINE_COEFFICIENT_DESCENT_UC120.md](AFFINE_COEFFICIENT_DESCENT_UC120.md) | `e3d5109f7f8cfca782a69c7ef23146cc197a3bd0` |
| [SPATIAL_COEFFICIENT_WEISS_DESCENT_UC123.md](SPATIAL_COEFFICIENT_WEISS_DESCENT_UC123.md) | `09281c46e5da29c39214adb89325964e779aa797` |
| [INDIVIDUAL_AFFINE_RESTRICTION_OBSTRUCTION_UC132.md](INDIVIDUAL_AFFINE_RESTRICTION_OBSTRUCTION_UC132.md) | `2b75b5b6cb76b4c9b69a6a0e6e09d9ea8e0221fc` |
