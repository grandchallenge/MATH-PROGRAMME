# EXT-015 follow-on / UC132 — the first restriction obstruction for an individual coefficient system

**Theorem.** In the declared one-dimensional Gaussian/Wick model, let $Y$ be a nonzero full affine coefficient descent system on an open $U$. Write $m$ for the first nonzero associated weight of its affine module $Y_0$ in cosimplicial degree zero. Let $V\subseteq U$ induce a map on components that fails to be bijective. For every nonidentity ordinal map, the canonical termwise spatial restriction transition has zero cofiber in weights below $m+2$ and a nonzero cofiber at weight $m+2$. The cofiber at that weight is the tensor of the weight-two algebra defect of UC129 with the first nonzero grade of $Y_0$. Thus every nonzero full system fails direct termwise restriction for such an inclusion. At a finite cutoff that keeps weights strictly below $N$, direct restriction works for a nonzero cutoff system exactly when $N\le m+2$, or when the component map is bijective. In the cases where direct restriction works, it agrees with the transported restriction through the recovered collision module.

## Domain and the first associated weight

Use ZFC and the fixed real liquid and joint parameter category of UC099, with the declared regulator, scale and rapid relation of UC129. Let $\mathcal K$ be the complete decreasing nonnegatively filtered derived category with completed tensor as in UC105, and let $\mathcal D$ be the underlying joint derived category. Denote its scalar tensor unit by $K$, the regulator scalar. For an open $W$, use $D(W)$ for the collision algebra and $C^a(W)$ for the actual affine overlap, with $C^0(W)=P(W)$; our scalar base in weight zero is the same $K$ in all of these. In fact all singleton and collision generators have positive weights, as does $\hbar$, so every algebra map in these diagrams is the identity on the weight-zero scalar. The cutoff versions use $\tau_N$ and the localized tensors of UC120.

For $Z$ in $\mathcal K$, say that it has weights at least $s$ if $\mathrm{gr}_iZ=0$ for $i<s$. This criterion detects the first weight even for a filtration that does not split. The associated grades together detect zero by completeness, using the triangles for successive filtration levels. The index set is nonnegative, so a nonzero object has a least nonzero grade. At finite cutoff the grades are detected by finite induction from the zero tail. A full descent system with zero $Y_0$ is zero because extension along a vertex of each ordinal identifies $Y_a$ with the extension of $Y_0$. Thus $m$ exists for a nonzero system.

## UC132.2 — leading weight of the relative tensor

Let $A$ be an algebra in $\mathcal K$ with nonnegative weights and with $\mathrm{gr}_0 A=K$ under its unit. Let $L$ be a right module over it with weights at least $s$ and $R$ a left module with weights at least $t$. Then their completed relative tensor has zero grades below $s+t$, and canonically

$$
 \mathrm{gr}_{s+t}(L\widehat\otimes_A R)
   \simeq \mathrm{gr}_s L\otimes_K^L\mathrm{gr}_t R .
 \tag{UC132.1}
$$

Use the genuine two-sided bar in the ambient category of UC105. The associated grade functor preserves colimits and carries the completed tensor to the nonnegative graded tensor. Apply it to the bar before realizing it. Below $s+t$ every term vanishes. At $s+t$ the only possible contribution has weights $s,t$ from the two modules and weight zero from each intervening copy of $A$. The face and degeneracy maps are those of the relative bar over $\mathrm{gr}_0 A=K$, because the product, actions and unit are the graded ones. Its realization gives (UC132.1). This uses the bar construction for the presentable monoidal category with separately colimit-preserving tensor. [Lurie, *Higher Algebra*, §4.4.2 and Theorem 4.4.2.8](https://people.math.harvard.edu/~lurie/papers/HA.pdf#page=574).

The cutoff version holds in each retained grade because $\tau_N$ is strong monoidal and preserves the relative bars and the retained grades. The same proof can be performed directly in the cutoff category using its weight addition modulo discarded grades. Neither module needs to be split or flat. As a consequence, extending any module along an algebra map that is the scalar identity in weight zero preserves its first weight and identifies its first grade with the original one. In particular, extension of $Y_0$ along the vertex $[0]\to[a]$ selecting zero identifies every $\mathrm{gr}_mY_a$ with $\mathrm{gr}_mY_0$ through the given transition.

## UC132.3 — leading defect for the actual termwise transition

Write $\alpha:[a]\to[b]$ for an ordinal map. The canonical comparison of UC129 is

$$
 Q_\alpha=C^b(V)\widehat\otimes_{C^a(V)} C^a(U)
       \longrightarrow C^b(U).
$$

Let $E_\alpha$ be its cofiber as a right module over $C^a(U)$. The forgetful functor computes this cofiber in $\mathcal K$, so it is the actual algebra comparison cofiber of UC129 there. For a cutoff use the same notation for its truncation. The cofiber of the transition on the restricted coefficient family is, on underlying objects,

$$
 E_\alpha\widehat\otimes_{C^a(U)}Y_a .
 \tag{UC132.2}
$$

Indeed, after identifying $Y_b$ by its descent equivalence, the transition is the algebra comparison tensored with $Y_a$, by relative associativity. The tensor with $Y_a$ is exact in the stable category because it preserves colimits.

By UC129, $E_\alpha$ has weights at least two. In that grade let $j_2$ be the fold on the pair moment spaces and $l_\alpha$ the linear map of the sum-zero copy spaces. Write $\mathfrak c=K\odot(-)$ for the real coefficient functor on complexes entering UC105 and UC129. For $N>m+2$, or before cutoff, (UC132.1) applied to (UC132.2) computes the first candidate grade as

$$
 \mathrm{gr}_{m+2}\bigl(E_\alpha\widehat\otimes_{C^a(U)}Y_a\bigr)
 \simeq
 \mathfrak c\!\left(
      \bigl(\mathrm{cofib}(j_2)\otimes_{\mathbb R}
                    \mathrm{cofib}(l_\alpha)\bigr)[1]\right)
         \otimes_K^L\mathrm{gr}_mY_0 .
 \tag{UC132.3}
$$

The grade computation uses the vertex identification of $\mathrm{gr}_mY_a$ explained above. The defect vanishes in all lower weights. If the component map fails bijectivity and $\alpha$ is a nonidentity, UC129 proves that the real complex inside $\mathfrak c$ in (UC132.3) is nonzero in the derived category. Over the reals it admits a split copy of a shift of $\mathbb R$: choose a nonzero cohomology class and split the corresponding cohomology line and complex. Applying the copower gives a split copy of the corresponding shift of the tensor unit $K$. After tensoring, this gives a split copy of a shift of $\mathrm{gr}_mY_0$ in (UC132.3), so the defect is nonzero for every nonzero first grade. This argument uses nonzero objects of the joint category, without asking for a pointwise section of $Y_0$.

When $N\le m+2$ all retained grades of the defect vanish. Completeness or the cutoff criterion then gives the claimed descent equivalence or failure as appropriate. A bijective component map gives all transitions directly by UC129, and identity ordinal maps give identity transitions. The zero system restricts directly in all cases. For the nonzero systems with a nonbijective component map, the finite result applies both to a full system given in the cutoff category and to the cutoff of a full completed system. If the latter vanishes under cutoff, it is the zero case.

## UC132.4 — agreement with transported restriction at the valid cutoffs

Let $M$ be the module over $D(U)$ recovered from $Y$ by UC120, in the complete or cutoff category. The first grade of $M$ and its weight agree with those of $Y_0$ by (UC132.1) for extension from $D(U)$ to $P(U)$. The canonical comparison from the transported family to the termwise restricted family in degree $a$ is the base-change map

$$
 C^a(V)\widehat\otimes_{D(V)}D(U)\longrightarrow C^a(U)
$$

tensored over $D(U)$ with $M$. These maps form the natural comparison of the affine diagrams by the coherent scalar extension and restriction adjunctions. The algebra comparison has zero cofiber below weight two. Indeed the spatial coaugmentation square in these weights is identified with the square of the affine models: each vertical coaugmentation is an equivalence there, since all collision-block and overlap generators start in weight two. The cutoff that keeps weights zero and one preserves the relative bar and sends the comparison to an equivalence. Formula (UC132.1) now gives zero cofiber of the family comparison below $m+2$. For a component bijection every spatial map in the models is an equivalence, so the family comparison is an equivalence in all weights. Whenever direct restriction works by the theorem, this proves its agreement with the always-defined transported restriction of UC123 and UC129.

## Controls and scope

- At $m=0$ the obstruction starts at weight two, recovering the regular-system witness of UC129. If the first coefficient weight is three, direct restriction works through weight four and fails when weight five is retained, for every nonidentity ordinal map when components change.
- One may take the shifted step module over the vacuum, with $\hbar$ acting by zero, to realize any first weight, and use the scalar augmentation from $D(U)$ to give the action. The shift changes the start of the obstruction by exactly that weight.
- The nonsplit filtered complex of UC099 with acyclic level zero and nonzero next level still has a nonzero grade at weight zero. Give it the action through $D(U)\to P(U)\to K$. The result detects the first grade, even though the value of its level-zero complex is zero in the derived category.
- All these statements use the actual common vacuum, the declared affine overlap diagram and the canonical transitions. The conclusion is about individual systems in the complete nonnegative filtration or its specified cutoffs. The original support comparison and physical-cover order address separate maps.

## Frozen inputs

| Input | Git blob |
| --- | --- |
| [JOINT_LIQUID_FILTERED_COMPLETION_UC099.md](JOINT_LIQUID_FILTERED_COMPLETION_UC099.md) | `8124c1c3d7283c8642536415b8b0064de49781e7` |
| [AMBIENT_COMPLETED_LIQUID_TENSOR_UC105.md](AMBIENT_COMPLETED_LIQUID_TENSOR_UC105.md) | `61968c2deae30f0f9d7a9b382b4cfa3c098bfe1c` |
| [AFFINE_COLLISION_RECONSTRUCTION_UC114.md](AFFINE_COLLISION_RECONSTRUCTION_UC114.md) | `2564ed9c29800d3c903393f4f99e5bcb85e0bf21` |
| [EXPLICIT_AFFINE_OVERLAP_DIAGRAM_UC117.md](EXPLICIT_AFFINE_OVERLAP_DIAGRAM_UC117.md) | `b19dbf62564cd7e37273533ac12984d662621ebb` |
| [AFFINE_COEFFICIENT_DESCENT_UC120.md](AFFINE_COEFFICIENT_DESCENT_UC120.md) | `e3d5109f7f8cfca782a69c7ef23146cc197a3bd0` |
| [SPATIAL_COEFFICIENT_WEISS_DESCENT_UC123.md](SPATIAL_COEFFICIENT_WEISS_DESCENT_UC123.md) | `09281c46e5da29c39214adb89325964e779aa797` |
| [AFFINE_SPATIAL_RESTRICTION_CRITERION_UC129.md](AFFINE_SPATIAL_RESTRICTION_CRITERION_UC129.md) | `4bf94e4ecb579df6cc38cbbbabcae0bb938b7330` |
