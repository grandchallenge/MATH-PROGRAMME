# EXT-015 follow-on / UC138 — reconstruction from finite affine data on physical covers

**Theorem.** Fix the declared one-dimensional Gaussian/Wick collision model, and keep weights strictly below $N$ for coefficients with no grades below $m$, where $0\le m<N$. Put $\ell=N-m$. On a nonempty open $U$, let the patches of a nonempty labelled cover put every set of up to $k$ points in a common patch. Keep affine overlap degrees zero through $n$, including all ordinal maps and coherences in that range. The simultaneous reconstruction uses the bounds

$$
 k\ge \ell-1,\qquad 2(n+1)\ge\ell.
 \tag{UC138.1}
$$

For a cover of order at least one satisfying (UC138.1), every compatible system of these finite affine data on the patches extends uniquely up to equivalence to a global coefficient module, including the maps between systems. Physical compatibility here uses the transported restriction defined below. The reconstruction respects physical restriction, the weight cutoffs, separated external products and the common vacuum. The affine bound is sharp for the canonical presentation even on a one-patch cover. For $\ell\ge3$ the physical cover bound is sharp even with the full affine diagram. The empty region has the common vacuum at every affine degree.

## Domain and actual transition maps

Use ZFC and the same real liquid site, joint parameter category, regulator, scale and rapid relation as UC135. Use the stable category $\mathcal K$ of complete nonnegative decreasing filtered objects with the completed tensor of UC105. The unit scalar in the underlying joint derived category is $K$. For an open $W$, let $D(W)$ be the collision algebra, $C^a(W)$ its actual affine overlaps, and $B$ the common completed vacuum. These and their two kinds of maps are the admitted ones of UC117. Superscripts $a$ are affine degrees. Write $\tau_j$ for the cutoff retaining weights below $j$, and $A_j=\tau_jA$ for a filtered algebra $A$.

Let $\mathcal A_{N,m}(W)$ consist of modules over $D(W)_N$ in $\mathcal K_{<N}$ whose associated grades below $m$ vanish. For $n$ as in (UC138.1) let $\mathcal Z_{n,N,m}(W)$ be the category of systems in the retained affine degrees with this same weight condition, as in UC135. Write $F_n^W$ for the canonical extension functor and $R_n^W$ for its inverse, the underlying partial totalization of UC135. The comparison for an inclusion $W'\subseteq W$ on the affine systems is

$$
 \mathcal Z_{n,N,m}(W)
   \xrightarrow{\ R_n^W\ }\mathcal A_{N,m}(W)
   \xrightarrow{\ \mathrm{Res}\ }\mathcal A_{N,m}(W')
   \xrightarrow{\ F_n^{W'}\ }\mathcal Z_{n,N,m}(W').
 \tag{UC138.2}
$$

Thus the index of physical regions acts contravariantly, whereas ordinal arrows inside each affine diagram act by scalar extension. Naturality of the coaugmentations and the unit and counit of the equivalences induce the composition coherences of (UC138.2). Equivalently it is transport of the restriction diagram along the pointwise equivalences $F_n^W$, which determines the coherent diagram together with its comparison from the collision modules. Termwise restriction can be substituted only in the cases given by UC132. Physical cover data use the full labelled tuple diagram of UC123, including empty intersections with their vacuum.

## UC138.3 — reindexing the occupied weights

For every filtered algebra $A$ in the ambient category, there is an equivalence

$$
 \mathrm{Mod}_{A_\ell}(\mathcal K_{<\ell})
        \simeq
 \mathrm{Mod}_{A_N}(\mathcal K_{<N})_{\ge m}.
 \tag{UC138.3}
$$

It is natural in algebra maps for restriction and extension. The functor on underlying diagrams is translation up by $m$ in the weight index. To prove it, first let $T_m X$ on complete objects be the diagram assigning $X_{\max(0,i-m)}$ at level $i$. By the step identity UC105.5 and the completed translation rule following it, $T_m X=P_m(K)\widehat\otimes X$. Here $P_m(K)$ is the unit scalar at every level up to $m$, with identity transitions, and zero above. The symmetry and associativity of the completed tensor make $T_m$ a linear functor for the action of $\mathcal K$ by tensor. There are natural equivalences of filtered objects

$$
 \tau_N T_m X \simeq T_m \tau_\ell X .
 \tag{UC138.4}
$$

Indeed, for $i<N$, either expression at level $i$ is the cofiber of $X_\ell\to X_{\max(0,i-m)}$. Both expressions are zero for $i\ge N$. On finite cutoffs translation gives an equivalence from $\mathcal K_{<\ell}$ to the full category of objects of $\mathcal K_{<N}$ of weights at least $m$. Its inverse on objects and maps is to take the tail beginning at level $m$. The transitions below $m$ are equivalences, since their cofibers are those lower grades. The maps from level $m$ supply the natural comparison from the translated tail to the original diagram.

This underlying equivalence intertwines the action of $\mathcal K_{<N}$ on the higher weight category with its action via $\tau_\ell$ on $\mathcal K_{<\ell}$. One way to check the coherences is to take any list of tensor factors from $\mathcal K$ acting on $X$. In the translated comparison move $P_m(K)$ past the acting factors using the symmetry, then apply $\tau_N$. In the comparison on the other side, apply $\tau_\ell$ to the list of factors and $X$, then translate. Formula (UC138.4) and the strong monoidal cutoff identifications identify the two expressions naturally, respecting the unit and all parenthesizations. These comparisons descend to the localized tensors since all factors are represented by cutoff objects and $\tau_\ell\tau_N=\tau_\ell$. Transporting the action of an algebra via these coherent comparisons gives (UC138.3), including the higher module action maps. In terms of the module monads, the comparison identifies $A_\ell\otimes(-)$ with $A_N\otimes(-)$ on the indicated categories, with their unit and multiplication. These monads describe the modules: the free module left adjoint preserves the weight bound, the forgetful functors detect equivalences and preserve the required simplicial realizations, and the weight bounds are closed under those realizations. [Lurie, *Higher Algebra*, Example 4.7.3.9](https://people.math.harvard.edu/~lurie/papers/HA.pdf).

The same coherent comparison of actions commutes with restriction of the action along a map of algebras. It commutes with extension by the relative bar, or by uniqueness of its adjunction to restriction. For a smaller cutoff $N'\le N$ with $m<N'$, the comparison becomes the same formula with $\ell'=N'-m$; if $N'\le m$ the coefficient vanishes. This proves (UC138.3) for arbitrary complete filtered inputs after their cutoffs, without splitting the filtration.

## UC138.4 — simultaneous descent and explicit reconstruction

Write $U_\sigma$ for a labelled intersection of patches. Apply (UC138.3) to the collision algebras on the opens in the cover diagram and to the augmentation. In the shifted range the diagram is the physical module diagram at cutoff $\ell$. Naturality for restriction identifies all of its transitions. The condition $k\ge\ell-1$ is exactly the sufficient physical cover condition at this cutoff by UC123. This produces

$$
 \mathcal A_{N,m}(U)\ \simeq\
       \lim_{\sigma\in\mathcal I_J^{\mathrm{op}}}\mathcal A_{N,m}(U_\sigma).
 \tag{UC138.5}
$$

Then the bound on $n$ and the finite equivalence of UC135 transform both sides into the corresponding categories $\mathcal Z_{n,N,m}$ with physical maps (UC138.2). This takes a category limit of equivalences of coherent diagrams. It does not commute arbitrary scalar extensions with the limit or impose termwise physical restriction of the affine data.

More explicitly, apply (UC135.3) to each patch system and its compatibilities on all intersections. Translate the resulting modules down by $m$. Over the cutoff vacuum their underlying compatible objects descend to a single underlying object: the full labelled tuple index has contractible groupoidification and the restrictions leave the underlying vacuum object unchanged. The derived associative colimit of the cutoff patch algebras is $D(U)_\ell$ by the gluing argument of UC123.3. Hence their compatible actions give a unique global action up to equivalence, via the action and arrow argument of UC123.4. Translate the global module back up. Applying $F_n^U$ gives its global finite affine system if desired, and using all affine degrees gives its full overlap system at the chosen cutoff. This is a construction for arbitrary compatible partial data in range, with the input identification recovered by the counits.

Restriction to smaller opens pulls the cover back to a cover of the same order, since a common patch for a finite subset intersects the smaller open in a patch containing that subset. Retain labels even at empty intersections. The reconstruction on the pullback agrees with restricting the reconstructed module, using the canonical comparisons in (UC138.5) and transport (UC138.2). A lower weight cutoff commutes with this procedure: the cutoff preserves limits and derived bars by UC120 and commutes with restriction of an action. The two routes to a lower cutoff have the same patch restrictions and the lower cutoff theorem determines the result. Dropping surplus affine degrees at a fixed valid cutoff is compatible by the natural comparison for scalar extension and uniqueness under the equivalences of UC135. This describes the maps on arbitrary overlaps and physical subopens without changing their variance.

## UC138.5 — separated products and necessity of both bounds

For disjoint $U,V$ and modules with minimum weights at least $m_1,m_2$, take the completed derived external tensor over $B_N$. Its weights are at least $m_1+m_2$ by the associated grade relative bar. In the case $m_1+m_2\ge N$ it is zero. Otherwise the output uses the new span $N-m_1-m_2$. The actual disjoint algebra identifications for $D$ and for $C^a$ are those of UC117 and survive the monoidal cutoff. At any common retained affine degree these identifications and the associativity of relative bars identify the affine extension of the external tensor with the external tensor of the affine extensions. This identification is natural for the ordinal maps and physical restrictions on the two factors. For product covers use the patches $U_i\sqcup V_j$, where $U_i$ and $V_j$ range over the two covers. Their cover order is at least the smaller of the two given orders, by checking the points in each region. This is enough for the output. Its necessary affine depth is no larger than either input's required depth. Thus one can form the separated product on the available patch data in the required output degrees and then glue, or reconstruct the inputs and form their separated product. The comparison follows from the termwise external products and the uniqueness in (UC138.5). At a fixed cutoff the empty region contributes the common vacuum module category, and its regular module in weight bound zero is the external tensor unit.

For sharpness in affine degree, use the one-patch cover of any nonempty $U$. At a shallower depth satisfying $2(n+1)<\ell$, UC135 gives failure of full faithfulness for the coefficient comparison even with this perfect physical cover. For sharpness in physical cover order when $\ell\ge3$, let $r=\ell-1$ and use the proper maximal subunions of $r$ separated intervals. This cover has order $r-1$. UC126 constructs a genuine nongluing family of modules at cutoff $\ell$, with its obstruction at weight $r$. Under (UC138.3) it gives a genuine nongluing family at cutoff $N$ with weights at least $m$. Its image on affine systems exists with full affine data by UC120 or with any valid finite depth by UC135. A global affine representative would give a global module by the same equivalences, which is impossible. These examples prove that each uniform bound is needed even if the other source of data is unrestricted. For $\ell\le2$ an ordinary nonempty covering suffices. The theorem gives no necessity claim for a particular compatible family on a particular cover of lower order.

## Controls and scope

- Keep weights three through five. Here $m=3$, $N=6$ and $\ell=3$. It suffices to cover pairs of physical points together and use degrees zero and one of the affine diagram. The corresponding two-interval cover by its separate intervals fails after translating the ordinary order-one obstruction up by three.
- If the retained weights are zero through three, $\ell=4$, so one needs the triple cover condition and affine degrees zero through one for the uniform reconstruction. The cover by three pairwise unions illustrates that the two requirements count different data.
- The procedure includes nonsplit coefficients and covers with infinitely many physical components. It uses the contractible full label index and the already proved all-open associative colimit, not a finite-component assumption.
- This is an integrated reconstruction criterion on the declared model at the chosen weights. The physical maps use (UC138.2), and the historical support comparison of UC088 is a separate matter.

## Frozen inputs

| Input | Git blob |
| --- | --- |
| [JOINT_LIQUID_FILTERED_COMPLETION_UC099.md](JOINT_LIQUID_FILTERED_COMPLETION_UC099.md) | `8124c1c3d7283c8642536415b8b0064de49781e7` |
| [AMBIENT_COMPLETED_LIQUID_TENSOR_UC105.md](AMBIENT_COMPLETED_LIQUID_TENSOR_UC105.md) | `61968c2deae30f0f9d7a9b382b4cfa3c098bfe1c` |
| [EXPLICIT_AFFINE_OVERLAP_DIAGRAM_UC117.md](EXPLICIT_AFFINE_OVERLAP_DIAGRAM_UC117.md) | `b19dbf62564cd7e37273533ac12984d662621ebb` |
| [AFFINE_COEFFICIENT_DESCENT_UC120.md](AFFINE_COEFFICIENT_DESCENT_UC120.md) | `e3d5109f7f8cfca782a69c7ef23146cc197a3bd0` |
| [SPATIAL_COEFFICIENT_WEISS_DESCENT_UC123.md](SPATIAL_COEFFICIENT_WEISS_DESCENT_UC123.md) | `09281c46e5da29c39214adb89325964e779aa797` |
| [SHARP_COEFFICIENT_COVER_BOUND_UC126.md](SHARP_COEFFICIENT_COVER_BOUND_UC126.md) | `481fb1f47735e92f8674007c0b889579d84579a3` |
| [INDIVIDUAL_AFFINE_RESTRICTION_OBSTRUCTION_UC132.md](INDIVIDUAL_AFFINE_RESTRICTION_OBSTRUCTION_UC132.md) | `2b75b5b6cb76b4c9b69a6a0e6e09d9ea8e0221fc` |
| [SHARP_FINITE_AFFINE_DESCENT_UC135.md](SHARP_FINITE_AFFINE_DESCENT_UC135.md) | `93853fa61b0efde24b4ac580e788626504e67e33` |
