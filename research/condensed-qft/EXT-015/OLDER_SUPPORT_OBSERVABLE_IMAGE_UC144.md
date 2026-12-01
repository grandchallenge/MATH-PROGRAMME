# EXT-015 follow-on / UC144 — exact observable image of the older support comparison

**Theorem.** In ZFC, take the actual support-natural map of UC079.5 for the declared one-dimensional Gaussian/Wick free scalar. At the coefficient singleton and parameter point, its observable image in cohomology is the real-unit line at weight zero. At every positive finite weight $w$ it is exactly the two-dimensional real subspace of the singleton-block sector consisting of products of one arbitrary affine moment with $w-1$ copies of the affine moment of the fixed test $h$. The map annihilates all higher source cohomology. Its source kernel and observable cokernel in degree zero, and its derived cofiber, are described below. The description is compatible with the nested connected stages and the full line. These stage diagrams cannot be equivalent at any finite weight.

## 1. Exact map and scope

Work in the real $p$-liquid site and the fixed-test differentiable category of UC079, with $0<p\le1$, the admitted Gaussian/Wick domain and original rapid relation, and a fixed Wick scale $s$. Use $H$ supported in $[-1,1]$, $G_b$ supported in $[-b,b]$ for integers $b\ge1$, $G=\varinjlim_b G_b$, $U_b=(-b-1,b+1)$, and $U=\mathbb R$. The point and singleton conditions are separate. Write $X$ for $G_b$ or $G$, and $I_X$ for the corresponding connected region. The scope is the **linear** map of UC079. The source has no supplied monoidal map to the observable model.

| Input at protected cut a2d16283c962d208ae881281efbc2946c4213c78 | Exact Git blob |
| --- | --- |
| [022 completed symmetric sources](POLYNOMIAL_WEIGHT_COMPLETED_BRIDGE_022.md) | 029ec3a15739513a5b1e3a3daa8f72e09a6ff482 |
| [UC073 actual block projectors](FINITE_PARTITION_TENSOR_UC073.md) | 1201a231c6573fd09f71ecb74ceb667398cae58f |
| [UC079 actual older map](SMOOTH_DERIVED_MAPPING_COMPARISON_UC079.md) | f0a05ad29f27883d8dd4d3078d486f572438e067 |
| [UC085 regulator scalar retraction](ORIGINAL_TYPED_INTEGRATION_VERDICT_UC085.md) | e407b53dbb944c95bc1eead6de034e0017ea42b5 |
| [UC088 original verdict](REACH_QUALIFIED_CLOSEOUT_UC088.md) | 83f322423a3b08af2ca4eca41a3066c0bf98ad3f |
| [UC092 pair-jet control](COLLISION_LIQUID_WEIGHT_TWO_UC092.md) | 5cd16144edd52cb46829df41dd2e79e0c0a3df9f |
| [UC093 exact moment coordinates](COLLISION_LIQUID_ALL_WEIGHTS_UC093.md) | 21c4c2f62714f44a307ecca01676ae7900cd8f3e |
| [UC096 extension to arbitrary opens](COLLISION_LIQUID_WEISS_UC096.md) | c4feef41ff9954cff6ccb3f503c3bfc617b3a920 |

Let $K$ be the regulator coefficient space at the singleton and point. Write $u:\mathbb R\to K$ for the real unit and $F_0:K\to\mathbb R$ for the retraction in UC085.1. Let $D_w$ denote the real vector space in weight $w$ of
$$
K[\hbar]\otimes_{\mathbb R}
\operatorname{Sym}_{\mathbb R}\left(\bigoplus_{a\ge1}
   \operatorname{Pol}_{\le a}(\mathbb R)^\vee\right),
$$
where $\hbar$ has weight two and the degree-$a$ block generator has weight $a$. UC093 identifies the target with $D_w[0]$. Restriction of polynomials along a nested inclusion of the connected regions identifies all these finite polynomial spaces by the same physical coordinate $x$. Thus in these coordinates the observable transition on $D_w$ is the identity for every $w$, including the transition to the full line.

## 2. Calculation on actual representatives

Set $T=\operatorname{Pol}_{\le1}(\mathbb R)^\vee$ and denote the affine moment of $g$ by $M(g)=(\int g,\int xg)\in T$. Let $a=M(h)$ for the mass-one test $h$ of UC079.4. In the weight-$w$ singleton-only summand $K\otimes_{\mathbb R}\operatorname{Sym}^w T$ of $D_w$, define
$$
S_0=u(\mathbb R),\qquad
S_w=u(1)\otimes a^{w-1}T \quad(w>0).
\tag{UC144.1}
$$
The composite of the actual comparison with the quantum moment map is represented by derived evaluation at $e_w$ followed by
$$
\begin{aligned}
q_0(g)&=u\left(\int g\right),\\
q_w(g)&=u(1)\otimes M(g)a^{w-1} \quad(w>0).
\end{aligned}
\tag{UC144.2}
$$

To see this, the inverse Wick map in UC093 cancels the Wick map in UC079, at the same scale. This removes the Wick transport before taking block moments. At positive weight the classicalized inserted representative is the UC079.4 average of the compact smooth product $g(x_1)h(x_2)\cdots h(x_w)$, with scalar factor $1$ and $\hbar$ power zero. It is the actual singleton-partition whole source. Each pair of slots has normal-regular coefficients: a compact smooth product has rapidly decaying Fourier transform in the physical variables on the fixed stage, and no same-block jet summand. The intrinsic pair projector of UC073 §2 is the term filter on this representative, so it returns zero for each pair, including on coincident points of its support. Consequently the all-singleton projector is the identity there and every projector containing a nontrivial block is zero. This argument uses the projectors on the evaluated quotient, rather than taking a restriction of the smooth kernel to a diagonal. For the full line and each stage there is only one component rectangle.

Each separately affine test on a singleton slot pairs by ordinary integration at the real unit. The normalized symmetrization has $w!$ terms counted with multiplicity. For each term the product of moments in the symmetric algebra is $M(g)a^{w-1}$, so the normalization leaves it unchanged. This gives (UC144.2) in the canonical invariants-to-coinvariants convention of UC093. At weight zero the formula is the UC079 integral into the actual unit. On genuine smooth parameter rows the same identities hold: apply the UC079 and UC093 stage maps to the entire supported smooth insertion and pair with fixed compact cutoffs for the polynomials. The pair projectors and the moment map already descend through the rapid relation, and multiplication with fixed $h$, fixed-cutoff integration and normalized averaging commute with each mixed parameter derivative. The classification of the image and cofiber below is at the parameter point.

## 3. Exact image, kernel and cofiber

Define $\ell_w:E_w\to R$ for $w>0$ by the completed tensor product of $w$ copies of the continuous mass functional on $H$, restricted to its symmetric summand, then realized as a liquid map. This uses the classical completed projective tensor of 022. The product functional extends continuously by its defining projective-tensor seminorm bound. Use $\ell_0=\mathrm{id}_R$. Then $\ell_we_w=1$, since $h$ has mass one. Put $N_w=\ker\ell_w$. The splitting $E_w=R\oplus N_w$ is in the liquid heart. Thus derived evaluation is the split projection
$$
R\mathrm{Hom}_{\mathrm{Liq}_p}(E_w,X)
   \simeq X(*)[0]\oplus R\mathrm{Hom}_{\mathrm{Liq}_p}(N_w,X)
   \longrightarrow X(*)[0].
\tag{UC144.3}
$$
Here the displayed derived Hom is external, after exact $J$ and exact point sections as in UC079.2. Before evaluation the corresponding statement holds for derived internal Hom by additivity for the finite direct sum. The splitting is natural in $X$ by precomposition and uses no projectivity assertion about $N_w$.

Now choose an even compact smooth bump of mass one and radius less than $1/4$. Its translates to $-1/2$ and $1/2$ are supported strictly within $[-1,1]$. Their moments $(1,-1/2)$ and $(1,1/2)$ give a real-linear section of $M$ with image in $G_1(*)$. This same section works at all stages and for $G$. For $w=0$, any fixed mass-one bump in $G_1(*)$ splits the mass. For $w>0$, multiplication by $a^{w-1}$ is injective on $T$ since $a$ has mass one and $\operatorname{Sym}_{\mathbb R} T$ is a polynomial ring. Since $u$ is split injective, (UC144.2) is onto $S_w$ and its kernel is the zero-mass space for weight zero or the space of functions with both affine moments zero for positive weight. Denote that kernel by $Z_w(X)\subseteq X(*)$.

The source now splits as $S_w[0]\oplus Z_w(X)[0]\oplus R\mathrm{Hom}_{\mathrm{Liq}_p}(N_w,X)$. The real subspace $S_w$ in $D_w$ has a compatible retraction: at weight zero use $F_0$. At positive weight choose the basis $(a,v)$ of $T$ with $v=(0,1)$. Project to the two singleton-only monomials $a^w$ and $a^{w-1}v$ at $\hbar$ power zero, apply $F_0$ to their $K$ coefficients, and include them with the real unit. Thus on the displayed splittings the map is the identity on $S_w[0]$ and zero on the complementary source summands. In degree zero its kernel consists of the continuous liquid operators $L:E_w\to X$ for which $q_w(L(e_w(1)))=0$. Its cokernel is $D_w/S_w$. All positive cohomological degrees in the source map to zero, since evaluation factors through $X(*)[0]$. As a real derived cofiber one gets the split expression
$$
(D_w/S_w)[0]\ \oplus\ Z_w(X)[1]\
   \oplus\ R\mathrm{Hom}_{\mathrm{Liq}_p}(N_w,X)[1].
\tag{UC144.4}
$$
The decompositions are compatible under the actual stage transitions and the maps to $G$ because all the sections used above have fixed support or use the common observable coordinates. This asserts compatibility of the maps at the stages and the endpoint. It gives no interchange of derived Hom with the support colimit.

## 4. Strict stage mismatch and separating controls

For integers $c>b$, choose a nonzero smooth bump $g_{\rm out}$ with compact support in $(b,c)$. The operator $v\mapsto\ell_w(v)g_{\rm out}$ defines a degree-zero class with coefficient target $G_c$. If it came from $G_b$, evaluation at $e_w$ would put $g_{\rm out}$ in $G_b(*)$. Its support rules this out. This works at every $w$ including $0$. So the degree-zero transition on the source is never surjective for a strict stage inclusion, whereas on the target it is an isomorphism. Even a different stage-natural comparison at the same weight could not identify the two maps. In particular replacing only the vacuum cannot remove the obstruction in ZFC.

A second derivative of any nonzero smooth compact bump is nonzero and has zero mass and first moment by integration by parts. Composing its rank-one insertion with $\ell_w$ shows that the visible loss in (UC144.2) occurs even after the split evaluation. There is a separate loss at evaluation for every $w>0$. Write $\mu=\int xh(x)\,dx$ and take the symmetric multilinear functional
$$
(v_1,\ldots,v_w)\longmapsto
\frac{1}{w}\sum_{j=1}^{w}
\left(\int (x-\mu)v_j(x)\,dx\right)
\prod_{i\ne j}\int v_i
$$
is continuous on the completed symmetric source, vanishes on $e_w(1)$, and gives $1$ on the symmetrization of $v\otimes h^{\otimes(w-1)}$ when $M(v)=(0,1)$. Composing it with insertion of any nonzero output detects the $N_w$ summand.

At weight two, the singleton-only real image is the plane spanned by $a^2,av$. The independent $v^2$ coordinate is absent, as are the actual three pair-block coordinates and the $\hbar$ vacuum. For a concrete pair witness, in coordinates $c=(x_1+x_2)/2$ and $z=x_1-x_2$, take the compact classical normal jet $\rho(c)\partial_z^2\delta_0(z)$ of UC092.2 with $\int \rho=1$, then transport by Wick. Its pair moments on $1,c,c^2-z^2/4$ are $(0,0,-1/2)$, so it gives a nonzero class outside the image. For the vacuum witness use $u(1)\hbar$. At each weight $w\ge2$, the pure $v^w$ monomial is outside the image. The coefficient scalar $\epsilon^{-1}$ of UC085.1 also gives a nonzero direction outside the real scalar image, already at weight zero. Multiplying it by $a^w$ gives the corresponding coefficient check at positive weight. The scalar test uses the linear retraction alone.

The theorem concerns the one fixed test choice in UC079, which determines the line through $a$. It applies to the original connected support stages of that map, and to their endpoint on $\mathbb R$. It gives no classification of a new map on disconnected domains or at arbitrary profinite tests. It keeps the separate liquid degree-two support comparison of UC088 in its original scope. Its conditional classes still have the intermediate differentiable behavior documented there, and their images under the final observable map vanish.
