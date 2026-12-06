# EXT-015 / R3 follow-on UC273 — the size of the degree-two support failure when the dominating number is small

**Candidate theorem.** Use the exact original real liquid degree-two support comparison and site convention of UC022. If the dominating number $\mathfrak d$ is $\aleph_1$, the image of the compact-support comparison is zero, each individual output-coordinate degree-two group is zero, and the global target has real vector-space dimension exactly $2^{\aleph_1}$. The hypothesis permits failure of the continuum hypothesis. This strengthens the negative branch of UC022. The positive branch of UC022 retains its stated hypothesis.

| Frozen input | Blob |
| --- | --- |
| [UC022 proof](R3_GLOBAL_SUPPORT_DICHOTOMY_UC022.md) | a04aa1f9d420a96eb0a782f0e3914d0724972710 |
| [UC024 acceptance](R3_GLOBAL_SUPPORT_ACCEPTANCE_UC024.md) | 0f3b36f362d2636fed10c2a5492f546eb0d1f29b |
| [067 projective cover](R3_EVALUATED_RELATION_COVER_067.md) | 7069938ce1e75f946e2f4ff70fcabb2f073065e9 |
| [084 actual weighted system](R3_POSITIVE_SUPPORT_ATTEMPT_084.md) | 932be6cc3445182a8423b23cc4840fe7ad685ced |
| [094 natural derived computation](R3_NEW_INPUT_AUDIT_094.md) | f0732cb96a27f540a2209a54d43ced97abb94503 |

## 1. Actual system and its index size

Use [UC022](R3_GLOBAL_SUPPORT_DICHOTOMY_UC022.md), [067](R3_EVALUATED_RELATION_COVER_067.md), and [094](R3_NEW_INPUT_AUDIT_094.md). In particular $G$ is the original compactly supported target, with its cofinal finite-prefix realization $E=\bigoplus_n B_n$; write $B_n=\underline{s}$ for its copies of the real Schwartz sequence space. The rapid weights $\mathscr R$ are positive real rapid sequences modulo mutual domination with a constant. The one-coordinate systems are

$$
W_n=s^{\mathbb N},\qquad
V_{r,n}=\{a:\ r_iq_j(a_i)\longrightarrow0\text{ for every } j\},\qquad
X_{r,n}=W_n/V_{r,n}.
$$

These are ordinary algebraic groups. The natural derived identifications of UC022 and (94.14) compute the global target as $\lim^1_{\mathscr R}\bigoplus_n X_{r,n}$ and each output-coordinate group as $\lim^1_{\mathscr R}X_{r,n}$. The compact-support image is the finite-prefix image. In particular no different support map or topological quotient is used.

Write $g\leq^* h$ for eventual domination on $\mathbb N^{\mathbb N}$. The dominating number $\mathfrak d$ is the least size of a family cofinal for this order. The monotone cofinal map $g\mapsto\rho_g$ of UC022 §4 gives $\mathrm{cf}(\mathscr R)\leq \mathfrak d$. The same proof works on all functions, since strictly increasing functions are cofinal. For the other direction, for a representative rapid sequence $r$ set

$$
\tau_r(k)=\min\{N\geq1:\ r_i\leq (1+i)^{-k}\ \text{for every }i\geq N\}.
$$

The cutoffs exist, and $\tau_r(k)\to\infty$ by positivity at every fixed index. If $r_i\leq C t_i$ for all $i$, then $\tau_r(k)\leq\max(\tau_t(k+1),\lceil C\rceil)$, and hence $\tau_r(k)\leq \tau_t(k+1)$ for all sufficiently large $k$. For any prescribed $g:\mathbb N\to\mathbb N$, choose strictly increasing $i_k\geq\max(1,g(k))$ with $k\geq1$. Set $r_{i_k}=(1+i_k)^{-(k-1)}$, and at the other indices set $r_i=(1+i)^{-i}$. This is positive and rapid, and $\tau_r(k)>i_k\geq g(k)$. Thus choosing one representative $t$ for each member of any cofinal rapid-weight family makes the functions $k\mapsto\tau_t(k+1)$ an eventually dominating family. This proves $\mathrm{cf}(\mathscr R)=\mathfrak d$. It does not require the threshold functions to give an order map on equivalence classes.

## 2. The old cofinal chain and its coordinate kernels

Suppose $\mathfrak d=\aleph_1$. Start the UC022 §3 recursion on a cofinal family indexed by $\omega_1$ supplied by Section 1. The upper-bound recursion uses only countable direction at each stage, and ensures $r_{\eta,i}/r_{\xi,i}\to0$ whenever $\eta<\xi<\omega_1$. It gives the same strictly increasing cofinal chain. The UC022 countable patching lemma on the actual quotient groups, and its linear splitting of every successor of the preceding inverse limit, identify the one-coordinate system on this chain with

$$
L_\xi=\prod_{\eta\leq\xi}J_\eta
$$

with restriction maps. Here each $J_\eta$ is the genuine kernel of the comparison to preceding stages in the one-coordinate quotient. Each $J_\eta$ contains a nonzero vector, witnessed by the columns $h/r_{\eta,i}$ for any fixed nonzero $h\in s$. Use the same linear choices in each output coordinate. Each one-coordinate derived limit of degree one vanishes by the coordinate primitive of UC022 §3. Cofinal restriction then gives zero in every original output-coordinate degree-two group. Finite prefixes have zero degree-two group, so the old compact-support comparison has zero image. Its proved injectivity in 067 then gives zero source as a colimit; this step does not assert that the Ext group at every individual original compact-support stage vanishes.

## 3. A large explicit space of genuine classes

Choose a coherent finite-to-one family $e_\xi:\xi+1\to\mathbb N$ as in UC022 §3. For arbitrary data $a=(a_\eta)\in\prod_{\eta<\omega_1}J_\eta$ define an array at stage $\xi$ by

$$
y^a_\xi(\eta,n)=
\begin{cases}
a_\eta,& e_\xi(\eta)=n,\\
0,& e_\xi(\eta)\ne n ,
\end{cases}
\qquad \eta\leq\xi .
$$

This array belongs to $\prod_n L_\xi$. Its pair differences $\alpha^a_{\xi,\zeta}=y^a_\zeta|_\xi-y^a_\xi$ belong to the actual **direct sum** $\bigoplus_n L_\xi$, because coherent restrictions change only finitely many ordinal entries. The differences give a linear assignment to 1-cocycles in the ordinary algebraic system. Identify their classes with genuine liquid classes by the actual finite-supported edge lift, Roos coboundary and projective comparison of UC022 §3. The degree-two class is coordinate-invisible, as each individual output coordinate already has zero derived limit in degree one. We compute precisely when this linear family is zero.

If the support of $a$ is countable, it lies below some $\xi_0<\omega_1$. Define a global compatible array $z$ using $a_\eta$ in column $e_{\xi_0}(\eta)$ on its support and zero elsewhere. In each initial segment the difference $y^a_\xi-z|_\xi$ affects only finitely many output coordinates, by coherence and the common bounded support. These differences form a primitive with finite support at each stage and trivialize $\alpha^a$ in the direct-sum system.

Conversely, let a direct-sum primitive $\beta_\xi$ trivialize $\alpha^a$. The difference $y^a_\xi-\beta_\xi$ is compatible in the product system and defines one global array $z$. For each $\xi$ it equals $y^a_\xi$ throughout the initial segment outside the finite column support of $\beta_\xi$. The column of $y^a_\xi$ at any $n$ has finite support in the ordinal variable because $e_\xi$ is finite-to-one. If infinitely many global columns of $z$ had infinite ordinal support, select a countable collection of those columns and countably many nonzero entries in each. All chosen entries occur in one countable initial segment. Each of the selected columns would then have to be in that segment's finite exceptional set. This is impossible. Set the finitely many infinite columns to zero, adding them to the finite exceptional set at every stage. The new array differs from $y^a_\xi$ at only finitely many entries on each segment: there are finitely many exceptional columns and each has finite support there in both arrays. If $a_\eta\ne0$, its row in $y^a_\xi$ has one nonzero entry at every stage containing $\eta$. The rows with $a_\eta\ne0$ missed by the new $z$ thus form a finite set on every initial segment, and hence a finite set globally. Since $z$ is supported on a countable union of finite column supports, $a$ has countable support.

This proves a linear injection of the actual quotient

$$
\frac{\prod_{\eta<\omega_1}J_\eta}
{\{a:\ |\mathrm{supp}(a)|\leq\aleph_0\}}
\qquad\longrightarrow\qquad
\mathrm{Ext}^2_{\mathrm{Liq}_p}(H,G).
\tag{UC273.1}
$$

In particular it excludes all liquid boundary adjustments, by the exact Roos and projective comparison. Bounded-support corrections contribute zero in the stipulated regime and cannot change this conclusion.

## 4. Sharp dimension

Choose a nonzero vector of $J_\eta$ for each $\eta$, giving a copy of the product of real lines modulo countably supported elements in (UC273.1). This quotient has at least $2^{\aleph_1}$ independent vectors. For an explicit construction on an index set of size $\aleph_1$, use all pairs $(F,c)$ of a finite subset $F$ of $\omega_1$ and a function $c:2^F\to\{0,1\}$. There are $\aleph_1$ such pairs, and fix a bijection with $\omega_1$. For each $A\subseteq\omega_1$ take the real-valued function on these pairs given by $c(\mathbf 1_A|_F)$. Given finitely many distinct sets $A_j$, choose a finite $F_0$ on which their indicator restrictions are pairwise distinct. On each of $\aleph_1$ distinct one-element extensions of $F_0$, prescribe $c$ to take value one on one chosen restriction and zero on the others. A nonzero finite real linear combination of the associated functions is therefore nonzero at uncountably many indices, by choosing a nonzero coefficient. These functions are independent modulo countable support.

For the upper bound, $W_n$ and then each $L_\xi$ have cardinal at most $2^{\aleph_0}$, and the countable direct sum has the same bound. A 1-cochain on the cofinal chain has $\aleph_1$ entries of this size at most. Thus its group has cardinal at most $(2^{\aleph_0})^{\aleph_1}=2^{\aleph_1}$. The dimension of the quotient cohomology is at most this cardinal. The lower construction proves equality. It constructs a large subspace and computes the dimension of the entire target; it does not assert a specific canonical basis for every degree-two class.

## 5. Foundations and exact scope

The conclusion can hold with failure of CH. See [Wrocław Forcing Notes, §7, Propositions 7.7–7.9](https://www.math.uni.wroc.pl/~pborod/forcing/Forcing-notes-2023.pdf#page=25). For example, start from a ground model of CH and add a family of $\aleph_2$ mutually independent random reals by the product probability measure algebra. The algebra satisfies the countable chain condition by finite measure, so preserves $\aleph_1,\aleph_2$, and the coordinate random reals are pairwise distinct. It is bounding for functions in $\mathbb N^{\mathbb N}$: for any name for such a function choose in the ground model $g(i)$ so that the Boolean probability of the inequality $\dot f(i)>g(i)$ is at most $2^{-i}$ for $i\geq1$. This is possible by countable additivity as the bounds on each integer exhaust its values. The limsup has probability zero, so the forcing implies eventual domination by $g$. Thus the original dominating family of size $\aleph_1$ remains dominating, while the continuum is at least $\aleph_2$. Use the site reconstruction and relative model assumptions already specified in UC022 §5. These observations are relative consistency controls, not an adoption of any added hypothesis for REACH.

The positive PH1 proof still applies to the full actual $X_{r,n}$. The Cohen-model theorem of [Bannister, Theorem 1.2 and Definition 3.1](https://arxiv.org/abs/2302.07222) treats systems whose output-coordinate groups come from countable towers sampled one integer per coordinate. The cofinal encoding above supplies a function of a whole threshold sequence for each rapid weight, and does not equip the actual quotient groups with that countable-tower structure. This theorem therefore supplies no automatic Cohen-model positive conclusion here. The exact unconditional support question and the sharp consistency strength of its positive direction remain separate from the present conditional size theorem.
