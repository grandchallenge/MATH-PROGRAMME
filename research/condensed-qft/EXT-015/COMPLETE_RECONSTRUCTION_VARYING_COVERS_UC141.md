# EXT-015 follow-on / UC141 — complete reconstruction with varying physical covers

**Theorem.** In the declared one-dimensional Gaussian/Wick collision model, fix a physical open $U$ and a coefficient lower weight $m\ge0$. At a cofinal increasing sequence of finite cutoffs $N_i>m$, choose a labelled physical cover of order at least $N_i-m-1$ and affine overlap degree $n_i$ with $2(n_i+1)\ge N_i-m$. Require each cover to be nonempty and to cover $U$. These choices can vary independently. For each cutoff give compatible finite affine systems on the patches, with their maps on all ordinal and physical intersections. Compare two stages at the lower cutoff on the intersections of their two covers, using the smaller of their two affine degrees. Every coherent tower of such data gives a unique complete coefficient module up to equivalence with its local identifications. The construction recovers maps between systems, is independent of a cofinal subsequence and of changes of cover by common refinement, and respects restriction and separated products. No single physical Weiss cover is required.

## The local comparison between presentations

Use ZFC, the fixed liquid site, joint parameter category, regulator, scale, and rapid relation of UC138. Work in its complete filtered category $\mathcal K$ with cutoff $\tau_N$. Denote the completed collision algebra by $D(U)$ and its actual affine overlaps by $C^a(U)$. The weight-zero scalar is $K$ and the common vacuum is $B$. Write $\mathcal A_{N,m}(U)$ for collision modules at cutoff $N$ and with zero associated grades below $m$.

A presentation at $N$ consists of an adequate cover $\mathcal U=(U_j)_{j\in J}$ and an adequate affine degree $n$, in the sense of the two bounds of UC138. Write $\mathcal L(N,\mathcal U,n)$ for the limit of the categories of compatible partial affine systems on the full labelled tuple diagram for $\mathcal U$, with the transported physical restrictions of UC138.2. Use all labelled tuples and keep the vacuum at empty intersections. UC138 gives a canonical equivalence

$$
 q_{N,\mathcal U,n}:\mathcal A_{N,m}(U)\ \xrightarrow{\sim}\
       \mathcal L(N,\mathcal U,n).
 \tag{UC141.1}
$$

On a patch it restricts the collision action and extends it to the retained affine degrees. Its inverse uses the partial affine totalization on each patch and then the associative colimit to glue the recovered actions. All weight comparisons below apply the cutoff functor to actions and maps.

For two presentations at the same cutoff, the common refinement has labels $(j,j')$ and opens $U_j\cap U'_{j'}$. Every finite subset covered by each original cover is covered in one such intersection. Thus the refined cover has at least the smaller of their two orders. Use the smaller of their affine degrees, which is also adequate. The two refinement comparisons are induced by the coordinate label projections, the transported restrictions to the smaller patches, and forgetting the surplus affine degrees. The local comparison from either presentation to the refinement is an equivalence: composed with its map (UC141.1), it is the map (UC141.1) for the refinement. This follows from the restriction and degree naturality in UC138, with the specified maps on intersections. The refinement statements apply to any finite list of covers, using their tuple of labels and intersecting all their chosen patches. They also apply after further lowering the affine degrees within the valid range. In particular, refinement comparisons respect composites. Different label choices are coherently equivalent as comparisons with the same map from $\mathcal A_{N,m}(U)$.

If $N_i<N_j$, first cut the higher coefficients to $N_i$. The higher presentation is now adequate at $N_i$, since its two bounds were at least as strong as the lower bounds. Cutting at the patches is compatible with the transported restrictions by UC138, and it lands in the weight band with the same $m$. Use the common refinement of these two presentations at $N_i$. Thus the transition on local data can be defined by cutting and refining the higher data in the intersection presentation, followed by the inverse of the lower refinement equivalence. This recipe agrees with

$$
 q_{N_i,\mathcal U_i,n_i}\ \tau_{N_i}\ q_{N_j,\mathcal U_j,n_j}^{-1}.
 \tag{UC141.2}
$$

Indeed after applying the lower refinement comparison, both sides come from cutting the same collision module and restricting it to the refined patches. This gives composition and higher compatibility: transporting the coherent cutoff diagram along the pointwise equivalences (UC141.1) defines the diagram of local transitions, and the comparisons just proved identify each of its arrows and their coherences with the refinement recipe. The same recipe can compute a composite directly on the common refinement of any finite string of covers at its smallest cutoff and smallest indicated degree. Here a coherent tower means a point of the category limit for those transitions. It includes the equivalences after cutting and refining and the coherences for composites.

## UC141.3 — complete recovery and controls

For the complete category, UC120.2 identifies complete filtered objects with the inverse limit of their cutoff categories. Its proof uses the levelwise limit of the zero-extended cutoffs and the vanishing complete tail. Equation UC120.3 applies to the fixed algebra $D(U)$ and computes its coherent module actions coordinatewise in that limit. A cofinal increasing subsequence of cutoffs gives the same limit. The lower weight condition is detected on the retained grades. Hence

$$
 \mathrm{Mod}_{D(U)}(\mathcal K)_{\ge m}
 \ \simeq\
 \lim_i \mathcal A_{N_i,m}(U)
 \ \simeq\
 \lim_i\mathcal L(N_i,\mathcal U_i,n_i).
 \tag{UC141.3}
$$

The last equivalence is (UC141.1) on the coherent diagram with transitions (UC141.2). In practice, recover each finite collision module as in UC138, use the common-refinement tests to get its cutoff identifications, then take the levelwise limit of the zero-extended underlying modules. The algebra action and all its coherences are those of the compatible cutoff actions in UC120.3. Applying the complete affine comparison UC120 to that module recovers a full system of affine overlaps if required. All comparisons use category limits and the actual finite gluing inverses. There is no assertion that a relative tensor commutes with the infinite underlying limit.

For restriction to a smaller open, intersect every chosen patch with that open and keep all labels. Both the cover order and the bounds on the affine degrees continue to hold. Intersecting commutes with the common-refinement recipe, and scalar restriction preserves underlying cutoff identifications and the module limit. This proves the restriction statement by its finite counterparts. For separated opens cut both factors at the same cofinal sequence, passing to common truncations if the original sequences differed. For example, for a chosen cutoff one can read each input at a higher available cutoff and cut it down, since its output is independent of the higher stage by the transition coherences. Use product covers and the appropriate affine depth as in UC138.5. The external tensor at the complete level has these cutoff values, by the strong monoidal cutoff and preservation of relative bars. Thus the product is computed at the finite stages and reconstructed as in (UC141.3). The empty open contributes the vacuum and its regular module as the external unit.

**A cover sequence with no common Weiss refinement.** Take $m=0$ and an open consisting of countably infinitely many disjoint intervals. At cutoff $N\ge2$, use all unions of at most $N-1$ components. This is an adequate cover of order $N-1$. One point in each of $N$ components witnesses its failure at order $N$. No cover refining the stage with $N=2$ is a Weiss cover of $U$, since each patch of that stage lies in a single component. Use $n=\lceil N/2\rceil-1$ at each stage. The theorem still reconstructs any coherent tower of data with those choices. As a check on the ambient completion, a class such as the compatible sequence of truncations of $\sum_{i\ge1}\hbar^{i-1}x_i$, where $x_i$ is a fixed singleton moment in the interval indexed by $i$, exists in the completed collision algebra. Each retained weight uses finitely many intervals. The sequence does not lie in the image of any fixed finite subunion, because a missed singleton is detected in its own weight. This example is a check on the order of truncation and physical gluing.

The theorem applies to arbitrary coherent local data within the two bounds, not just to the exhibited collision algebra. It does not extend incompatible towers, and assumes the actual weight cutoffs and transported physical maps of the declared model. The original support-stage comparison is the separate UC088 statement.

## Frozen inputs

| Input | Git blob |
| --- | --- |
| [JOINT_LIQUID_FILTERED_COMPLETION_UC099.md](JOINT_LIQUID_FILTERED_COMPLETION_UC099.md) | `8124c1c3d7283c8642536415b8b0064de49781e7` |
| [AMBIENT_COMPLETED_LIQUID_TENSOR_UC105.md](AMBIENT_COMPLETED_LIQUID_TENSOR_UC105.md) | `61968c2deae30f0f9d7a9b382b4cfa3c098bfe1c` |
| [EXPLICIT_AFFINE_OVERLAP_DIAGRAM_UC117.md](EXPLICIT_AFFINE_OVERLAP_DIAGRAM_UC117.md) | `b19dbf62564cd7e37273533ac12984d662621ebb` |
| [AFFINE_COEFFICIENT_DESCENT_UC120.md](AFFINE_COEFFICIENT_DESCENT_UC120.md) | `e3d5109f7f8cfca782a69c7ef23146cc197a3bd0` |
| [SPATIAL_COEFFICIENT_WEISS_DESCENT_UC123.md](SPATIAL_COEFFICIENT_WEISS_DESCENT_UC123.md) | `09281c46e5da29c39214adb89325964e779aa797` |
| [SHARP_FINITE_AFFINE_DESCENT_UC135.md](SHARP_FINITE_AFFINE_DESCENT_UC135.md) | `93853fa61b0efde24b4ac580e788626504e67e33` |
| [BOUNDED_JOINT_COEFFICIENT_RECONSTRUCTION_UC138.md](BOUNDED_JOINT_COEFFICIENT_RECONSTRUCTION_UC138.md) | `e94b3324e559a216260135482e442145a98bba3f` |
