---
hide:
  - navigation
---

# Condensed Mathematics for the Perplexed

<p class="page-deck">Can a group have only the zero element when we look at its points, yet contain a nonzero convergent family? We will construct one.</p>

Put a dot at zero. Put another at each of $1,1/2,1/3,\ldots$. Choose a new position for each dot. Which choices preserve convergence to the new position of zero?

You can move any one isolated dot freely. Move all the isolated dots to one and leave zero fixed, and convergence fails. Much of condensed mathematics grows out of the decision to keep track of what whole families can do.

!!! info "What you can check here"
    Sections 1–5 need only functions, groups and convergence. You can verify the example by hand. Section 6 returns to the same dots and gives them integer weights. Watch what happens to those weights in Section 8.

    **What has been proved?** The opening example follows from the sheaf definition below. For the deeper result, GCL reconstructed in Lean the solidity of the integer measure object on every profinite space in the specified universe.

    **What was checked?** The [CM4 proof and axiom record](CMDG_CM4_MATHEMATICAL_NOTE.md) concern the integer module theorem. Sections 7 and 8 distinguish the later connective results from the analytic estimates.

    **What remains open here?** The unrestricted derived comparison and the full liquid target remain on the [research roadmap](CM_ROADMAP.md). [External review of CM4](https://github.com/grandchallenge/MATH-PROGRAMME/issues/1222) and acceptance into mathlib have separate records.

### What does a family tell us?

For each profinite test space $S$, ask which continuous maps from $S$ into a space $X$ are possible. Keep track of how the answers change when we change the test. Section 4 explains the gluing rule that turns these answers into a condensed set.

### A route through the chapter

| Time | Question | Destination |
| --- | --- | --- |
| 5 minutes | How can the same points have different topologies? | One convergent sequence |
| 10 minutes | What is a profinite test object? | Finite partitions and the Cantor space |
| 15 minutes | What is a condensed set, precisely? | A sheaf condition for compatible probes |
| 20 minutes | Why does algebra improve? | Condensed abelian groups |
| Further reading | What is *solid*, and what did GCL prove? | Measures, Nöbeling freeness, CM4 |
| Further reading | Why is liquid mathematics harder? | Higher extensions, analytic estimates, historical LTE |

## 1. The difficulty: topology and algebra pull in different directions

The ordinary real numbers support several kinds of structure: a set of points, an abelian group under addition, a ring under multiplication, and a topology describing which sequences converge. In analysis all these structures matter.

The category of ordinary abelian groups is *abelian*: kernels, cokernels, and exact sequences work together in the way homological algebra needs. By contrast, the category of topological abelian groups with continuous homomorphisms is **not** an abelian category. Its topology does not automatically cooperate with its algebraic quotients and image constructions.

Here is a small symptom. Equip the same set $\mathbb R$ with two different topologies:

- $\mathbb R_{\mathrm{disc}}$: every subset is open.
- $\mathbb R_{\mathrm{usual}}$: the ordinary topology of analysis.

The identity map

$$
  \mathbb R_{\mathrm{disc}}\longrightarrow \mathbb R_{\mathrm{usual}}
$$

is continuous, additive, and bijective. Its inverse is *not* continuous. Thus a bijective continuous group homomorphism need not be an isomorphism of topological groups. In an abelian category, such a phenomenon cannot occur for a morphism that is both a categorical monomorphism and epimorphism; in the topological setting it exposes a basic mismatch between algebraic and topological images.

**What we need is not a way to forget topology. We need a way to encode it in a category where familiar algebraic constructions behave well.**

## 2. One observation that knows the difference

Consider the compact space

$$
  E=\{0\}\cup\left\{\frac{1}{n}:n=1,2,3,\ldots\right\}
  \ \subseteq\mathbb R .
$$

It is a convergent sequence together with its limit. Its topology remembers that $1/n$ approaches $0$.

Let $X$ be any topological space. Define

$$
  \underline X(E)=\mathrm{Cont}(E,X),
$$

the set of continuous maps from this *test space* into $X$. Equivalently, elements of $\underline X(E)$ describe convergent sequences in $X$, together with their limits.

Now compare the two real lines:

| Target $X$ | What does a continuous map $E\to X$ represent? |
| --- | --- |
| $\mathbb R_{\mathrm{usual}}$ | An ordinary convergent real sequence |
| $\mathbb R_{\mathrm{disc}}$ | A real sequence that is **eventually constant** at its limit |

For example, the assignment $f(1/n)=1/n$ and $f(0)=0$ is continuous into $\mathbb R_{\mathrm{usual}}$, but **not** into $\mathbb R_{\mathrm{disc}}$.

[![The usual interval around zero contains the terms from one fifth onward. The discrete singleton contains none of them.](assets/cm/neighbourhoods.png)](assets/cm/neighbourhoods.png)

**When does the sequence enter and stay?** Both lines show zero and the first forty terms. Above, $1/4$ lies on the excluded boundary, so $1/5$ is the first term inside. Make the interval as small as you please. For any radius $\varepsilon>0$, every $n>1/\varepsilon$ works. Below, the ring marks the single point $0$. No term ever reaches it.

The two real lines have exactly the same points:

$$
  \underline{\mathbb R_{\mathrm{usual}}}(\ast)
  \;=\;
  \underline{\mathbb R_{\mathrm{disc}}}(\ast)
  \;=\;\mathbb R.
$$

Yet they give different answers on $E$. Looking only at points misses the topology; looking at maps **from test spaces** detects it.

!!! note "Check this by hand"
    In a discrete target, the singleton containing a proposed limit is open. Continuity at the limit point of $E$ therefore forces all sufficiently late sequence terms to equal that limit. Conversely, an eventually constant sequence defines a continuous map into the discrete target.

That is the first essential intuition behind condensed mathematics.

## 3. Why these particular tests? Profinite spaces

A *profinite space* is, equivalently, an inverse limit of finite discrete spaces. Familiar characterizations describe it as compact, Hausdorff, and totally disconnected.

The simple examples matter most:

- A finite set with the discrete topology.
- The Cantor space $S=\{0,1\}^{\mathbb N}$, consisting of infinite binary strings.
- The convergent-sequence space $E$ above, which is also profinite.

A finite test distinguishes different points. An infinite profinite test can distinguish **how points approach one another**.

### The Cantor space as a tower of finite observations

An infinite binary sequence

$$
  s=(s_1,s_2,s_3,\ldots)
$$

can be inspected one digit at a time. The first digit gives a two-way partition; the first two digits give a four-way partition; the first three give eight pieces. The compatible projections are

$$
  \cdots\longrightarrow
  \{0,1\}^{3}\longrightarrow
  \{0,1\}^{2}\longrightarrow
  \{0,1\}.
$$

![Three successive binary refinements of Cantor space, represented by an unlabeled branching tree; each split records one additional binary digit.](assets/condensed-profinite-partitions.svg)

*The figure shows increasingly fine finite observations of one profinite space. A branch corresponds to a sequence of consistent choices. The picture is a model of finite information, not a proof about every profinite object.*

**The crucial bridge:** If $S$ is profinite, every continuous map $f:S\to\mathbb Z$, where $\mathbb Z$ has the discrete topology, factors through **some finite quotient** $S\to S_i$. This is a consequence of compactness and local constancy.

Notice the order of quantifiers: each $f$ factors through *a* finite quotient; there need not be one fixed quotient suitable for *all* functions.

## 4. A condensed set: the precise definition

We can now give the definition, without making it mysterious.

Let $\mathrm{ProFin}$ be a suitably size-controlled category of profinite spaces and continuous maps. A condensed set is a *sheaf of sets* on this category, with finite jointly surjective families of maps as covers.

In more concrete language, it is a contravariant rule

$$
  F:\mathrm{ProFin}^{\mathrm{op}}\longrightarrow\mathrm{Set},
  \qquad S\longmapsto F(S),
$$

satisfying compatibility conditions.

**Empty and disjoint tests.** The rule satisfies

$$
  F(\varnothing)=\{\ast\},\qquad
  F(S_1\sqcup S_2)\cong F(S_1)\times F(S_2).
$$

**Descent along a surjection.** Whenever $p:T\twoheadrightarrow S$ is a continuous surjection of profinite spaces, an observation on $T$ comes from $S$ exactly when it agrees with itself on overlaps:

$$
  F(S)\;\cong\;
  \bigl\{
     a\in F(T)\mid
     p_1^\ast a=p_2^\ast a
       \text{ in }F(T\times_S T)
  \bigr\}.
$$

Here $p_1,p_2:T\times_S T\to T$ are the two projections. The expression $T\times_S T$ consists of pairs of points in $T$ that map to the same point of $S$.

This is the **sheaf condition**: compatible local descriptions of one object correspond to exactly one global description.

### A familiar space becomes a condensed set

For a topological space $X$, define

$$
  \underline X(S)=\mathrm{Cont}(S,X).
$$

If $u:T\to S$, restriction sends $f:S\to X$ to $f\circ u:T\to X$. The empty/disjoint-set rules are immediate.

Why does descent work? A continuous surjection between profinite spaces is a quotient map: it is a continuous surjection from compact to Hausdorff. Therefore, a continuous $f:T\to X$ that is constant on each fibre of $p$ descends uniquely to a continuous map $S\to X$.

In particular, familiar well-behaved topological spaces embed into a richer language of compatible observations. **A condensed set need not itself arise from an ordinary topological space.**

!!! info "A necessary technical caveat"
    A rigorous general construction controls the sizes of the profinite test objects (typically using an uncountable strong-limit cardinal or an equivalent universe convention). The informal notation $\mathrm{ProFin}$ hides that bookkeeping. Our finite examples and the descent formula do not depend on pretending these size restrictions disappear.

## 5. Condensed abelian groups: when addition travels with the observations

Suppose the answers $F(S)$ are abelian groups, and every restriction map preserves addition. If the same sheaf condition holds, $F$ is a **condensed abelian group**.

For a topological abelian group $A$,

$$
  \underline A(S)=\mathrm{Cont}(S,A)
$$

is an example; continuous maps can be added pointwise.

Why is this useful? Sheaves of abelian groups form an **abelian category**. In the condensed setting we can study exact sequences, kernels, cokernels, and derived methods without imposing ad hoc constructions separately for every kind of topological group.

This does *not* say that all topological problems instantly disappear. It says that the ambient algebraic category has the correct structural machinery. Properties of the original topology still require proofs and may be encoded in subtler ways.

### Return to the two real lines

The map

$$
 \underline{\mathbb R_{\mathrm{disc}}}
   \longrightarrow
 \underline{\mathbb R_{\mathrm{usual}}}
$$

is the identity at the one-point test $\ast$, yet it is not an isomorphism of condensed abelian groups: already the probe $E$ detects the missing non-eventually-constant convergent sequences.

**Lesson:** condensed mathematics does not repair topology by declaring distinct topologies identical. It remembers the distinction at the correct observational level.

### What becomes of the missing quotient?

The two real lines give a particularly instructive example of why this change of category matters. In condensed abelian groups take the cokernel $Q$ of the map from the discrete real line to the usual real line. At the one-point test it is zero. Indeed, the map there is surjective. But the section on $E$ given by the sequence $1/n$ has a nonzero image in $Q(E)$.

Why? A continuous map from a compact profinite space into a discrete space has finite image. If our section could be lifted after a profinite cover $T\twoheadrightarrow E$, its pullback would have to have finite image. Surjectivity of the cover means the pullback has exactly the same infinite image as the original section. This is impossible. The same argument works for a finite jointly surjective cover by taking the union of its finite images.

The sheaf cokernel kills precisely the sections that become images locally. Thus $Q$ is nonzero even though $Q(\ast)=0$. It records an obstruction to lifting *families* of points that cannot be seen at individual points.

This is a decisive warning: a general condensed object is not determined by its one-point sections. When we later discuss GCL's Point-functional proof, a separate detection argument will be necessary.

## 6. From condensed to solid: a second, more selective construction

Condensed abelian groups are an excellent *ambient* category. But forming tensor products there can still produce unwanted algebraic behavior for analytic purposes. Clausen and Scholze introduce **solid abelian groups** to address this with an appropriate kind of completion-like theory.

Here is the key construction. Write a profinite space as an inverse limit of finite spaces,

$$
  S=\varprojlim_i S_i.
$$

For a finite set $S_i$, let $\mathbb Z[S_i]$ denote the free abelian group on its elements. The condensed object called the **free solid abelian group on $S$** is constructed as

$$
  \mathbb Z[S]^{\square}
    :=\varprojlim_i\mathbb Z[S_i],
$$

with the limit taken in condensed abelian groups. There is a canonical map from the ordinary free condensed abelian group $\mathbb Z[S]$ into this object.

**Definition (informal but faithful to the source).** A condensed abelian group $A$ is *solid* when, for every profinite $S$, every map of condensed sets $S\to A$ extends uniquely to a morphism of condensed abelian groups

$$
  \mathbb Z[S]^{\square}\longrightarrow A.
$$

Equivalently, the natural comparison on morphisms out of the two free constructions has the required bijectivity. It is a **universal extension property**, not a claim that the underlying set is compact or that $A$ contains no holes in the elementary metric sense.

### What does the construction look like for two points?

For a finite discrete space $S=\{a,b\}$, no infinite limit is necessary:

$$
  \mathbb Z[S]^{\square}\cong\mathbb Z[a]\oplus\mathbb Z[b]
  \cong\mathbb Z^2.
$$

An integer-valued measure on $S$ is just two integer weights, say $m_a,m_b$. Acting on a function $f:S\to\mathbb Z$, it gives

$$
  \mu(f)=m_af(a)+m_bf(b).
$$

Nothing unfamiliar happens yet. The construction becomes interesting when $S$ has infinitely many compatible finite quotients.

### What does a measure look like on the Cantor space?

At the first binary partition, choose integer weights $w_0,w_1$. At the next partition, choose $w_{00},w_{01},w_{10},w_{11}$. Compatibility requires

$$
   w_0=w_{00}+w_{01},\qquad
   w_1=w_{10}+w_{11}.
$$

Continuing through all finite levels gives a consistent integer-valued assignment to clopen pieces. That is a concrete way to think about an integer-valued measure here; it does **not** mean one has assumed ordinary countably additive probability measures.

For a general profinite $S$, one obtains the underlying group of such measures as

$$
  M(S,\mathbb Z)
     =\mathrm{Hom}_{\mathbb Z}
        \bigl(C(S,\mathbb Z),\mathbb Z\bigr),
$$

where $C(S,\mathbb Z)$ denotes the **discrete abelian group** of continuous integer-valued functions on $S$.

Nöbeling's theorem says $C(S,\mathbb Z)$ is a free abelian group. Thus, after choosing a basis indexed by some set $I$,

$$
   C(S,\mathbb Z)\cong\bigoplus_{i\in I}\mathbb Z,
   \qquad
   M(S,\mathbb Z)\cong\prod_{i\in I}\mathbb Z.
$$

That basis and product presentation need not be canonical or natural in $S$. Their existence is nevertheless powerful: a complicated measure object becomes accessible through integer coordinates.

### An infinite measure that is not a finite sum of points

Return to the convergent-sequence space $E$ from Section 2. Every locally constant integer-valued function on $E$ is eventually equal to its value at zero. The functional

$$
\mu(f)=\sum_{n\geq1}\bigl(f(1/n)-f(0)\bigr)
$$

is therefore an integer: each individual sum has only finitely many nonzero terms. It is additive, so it defines a genuine element of $M(E,\mathbb Z)$.

Look at the finite quotient $E_N$ with $N$ isolated points and one remaining clopen tail $U_N=\{0\}\cup\{1/n:n>N\}$. The measure assigns weight one to each isolated point and weight $-N$ to the tail:

| Observation | Isolated weights | Tail weight | Total |
| --- | --- | --- | --- |
| $E_1$ | $1$ | $-1$ | $0$ |
| $E_2$ | $1,1$ | $-2$ | $0$ |
| $E_3$ | $1,1,1$ | $-3$ | $0$ |

Each refinement divides the old tail into a new weight-one point and a tail whose weight has decreased by one. Adding those two weights recovers the old tail. These are exactly the compatibility conditions in the inverse limit.

[![From E1 to E4 each tail splits into a point of weight one and a new tail of weight one less.](assets/cm/refinement.png)](assets/cm/refinement.png)

**Read the branches upward.** Cover the third row. Can you recover its tail from the fourth? The two branches meet at $1+(-4)=-3$. Every other weight passes straight through. The boxes show which points belong together. Their widths carry no numerical meaning.

A finite integer linear combination of point masses cannot give this functional: the indicator of each singleton $\{1/n\}$ has value one under $\mu$, so infinitely many isolated points would have to appear in its support.

This example distinguishes two notions that are easily confused. The free group on the underlying set consists of finite formal sums. The inverse-limit measure group permits coherent infinite data. It does not assign a countably additive integer mass to arbitrary subsets or require an infinite sum of ones to converge. It pairs with locally constant functions, and each such pairing is finite.

#### Try it yourself

Start with the weights above. **Split the tail twice.** Each split reveals one more point. Before you rejoin it, predict which weight the tail will recover. The bars measure the negative and positive contributions on the same scale. Their combined length gives the cost, the sum of the absolute cell weights.

<cm-partition>On paper, replace the tail of weight −3 by two cells of weights 1 and −4. Then compare the costs of the pairs (1, 1) and (3, −1) before and after merging them.</cm-partition>
<script defer src="../assets/cm/partitions.js"></script>

**What can a single observation tell us?** Merge the first two points and try all three choices. The selector tells you which weights you put in. Could someone who sees only the cells work it out? Separate the pair and observe just the weight at $1$.

Changing the pair changes the measure. Splitting the tail keeps the chosen measure fixed. In symbols, replacing $(1,1)$ by $(1+t,1-t)$ adds $t(f(1)-f(1/2))$ to $\mu(f)$. A function constant on the merged cell makes this extra term vanish. The indicator of $\{1\}$ recovers $t$ by subtracting the original answer $1$ from the new answer.

The controls stop at six isolated points. The rule continues for every $N$. For the original measure each split raises the cost by two and leaves the total at zero.

### Why the universal extension property matters

Write $F_S=\mathbb Z[S]$ and $G_S=\mathbb Z[S]^\square$, with canonical map $\eta_S:F_S\to G_S$. The free condensed construction means a map from $S$ to the underlying condensed set of $A$ corresponds to a unique homomorphism $F_S\to A$. Solidity says that the comparison

$$
\mathrm{Hom}(G_S,A)\xrightarrow{\eta_S^*}\mathrm{Hom}(F_S,A)
$$

is bijective for the required profinite tests. In other words, a family of elements of a solid target extends uniquely from point generators to the measure object. Existence and uniqueness both matter: having a plausible formula for an extension is not enough to prove it is a morphism of condensed groups.

Notice the distinction between this extension property and a metric limit. We have specified which maps can be extended, not assigned a norm to $A$. The solid theory provides a way to use these completed free objects in algebra; it does not by itself supply the quantitative estimates of functional analysis.

### Why the word “free” still requires a theorem

The construction $\mathbb Z[S]^\square$ is a *candidate* free object in the solid category. Its defining formula and attractive name do not, by themselves, prove it is solid.

One must show it satisfies the solid extension property. This distinction is precisely where GCL's CM4 formalization enters.

## 7. The GCL CM4 result: a clearly marked landing point

GCL has proved in Lean the integer-coefficient, **module-level** statement that the profinite solid construction is solid for every profinite space:

$$
 \boxed{
   \forall S:\mathrm{ProFin},\quad
   \mathrm{IsSolid}\bigl(\mathbb Z[S]^{\square}\bigr).
 }
$$

The literal pinned Lean target uses the universe-lifted integer coefficient ring and the concrete mathlib predicate `CondensedMod.IsSolid`. The exact formal theorem is `CMDG.CondensedCM4.cm4Target_via_pointFunctional`.

The **mathematical theorem is not new**: it is a known result of Clausen–Scholze. GCL's contribution is a protected, machine-checked *formalization* using a different **underived Point-functional** proof architecture. Whether that proof architecture is independently novel and suitable for upstream mathlib inclusion is subject to external assessment.

The proof does not attempt to formalize every lecture or reproduce all the original derived arguments. Its basic progression is:

```text
Finite observations of profinite spaces
            |
Locally constant integer functions (Nöbeling coordinates)
            |
Reconstruction of Point-valued measure data
            |
Functionals that detect coefficient morphisms
            |
The mapping-out criterion for solidity
            |
CM4: the free solid object is solid
```

This is a **proof map**, not a claim that each conceptual arrow is automatic or that every earlier part of condensed mathematics is now fully formalized. The actual Lean proof supplies the nontrivial intermediate bridges.

### What the Point-functional argument actually has to accomplish

There is a subtlety behind the word *detect*. If $d:G\to A$ is a morphism and its precomposition with a comparison map vanishes, it is not enough to check its action on finitely many generators or on ordinary points. The quotient example in Section 5 explains why point detection cannot be taken for granted in the condensed category.

In the selected CM4 argument, the measure model and Nöbeling coordinates make it possible to construct a product functional associated with the relevant coefficient morphism. The weighted finite-Boolean reconstruction establishes access to **arbitrary** Point-measure sections, not merely finite point masses. The vanishing condition on precomposition then forces that product functional to vanish. Separate extensionality and naturality results lift scalar vanishing back to vanishing of the actual coefficient morphism. Together with the existing mapping-out criterion, this yields the solidity theorem.

There are two important mathematical lessons. First, the reconstruction is what makes the infinite data accessible to a scalar test; merely choosing a basis does not accomplish this. Second, the proof exploits a particular structure of the objects and morphisms involved. It does not assert that the one-point test is conservative on all condensed groups.

The precise interfaces and their hypotheses are in the [CM4 mathematical note](CMDG_CM4_MATHEMATICAL_NOTE.md#3-the-proof-spine-and-its-nontrivial-joints). The alternative route establishes the ordinary module-level theorem without proving the original derived auxiliary lemmas. This is a useful distinction between the difficulty of a statement and the difficulty of a chosen proof.

| Claim | Current GCL boundary |
| --- | --- |
| Integer/module-level profinite-solid solidity theorem | Protected, machine-checked |
| Source-derived/complex counterpart | Not established by CM4 |
| Arbitrary-ring generalization | Not established by CM4 |
| All condensed mathematics through Lecture V | **Not** claimed |
| Independent external specialist assessment | Tracked separately; do not infer from repository merge |
| Accepted contribution to current mathlib | Tracked separately; not implied by local proof |

**Continue at the right level:** [CM4 result and precise claim](CMDG_CM4.md) · [mathematical note](CMDG_CM4_MATHEMATICAL_NOTE.md) · [independent replay](CMDG_CM4_REPRODUCIBILITY.md) · [external specialist review](https://github.com/grandchallenge/MATH-PROGRAMME/issues/1222).

### From free solid objects to a universal solidification

The CM4 theorem shows that the measure object of a profinite space is solid. But an arbitrary condensed abelian group need not itself be a free group on a profinite space. Can we nevertheless assign it a solid object in a canonical way?

The answer is an adjunction. Write $A^\square$ for the solidification of a condensed abelian group $A$. There is a natural map $\eta_A:A\to A^\square$ into a solid group, characterized by the bijection

$$
\mathrm{Hom}_{\mathrm{Solid}}(A^\square,B)
  \cong \mathrm{Hom}_{\mathrm{Cond}}(A,B)
  \qquad(B\text{ solid}).
$$

The bijection is given by precomposition with the actual map $\eta_A$. Every map from $A$ into a solid group factors through it, uniquely. Thus solidification is a universal way to impose the solid extension property; it is not defined as a metric completion or merely as a quotient.

There is a constructive idea behind the existence proof. Regard a solid group as one into which every map from a free condensed group on a profinite space extends uniquely across the corresponding measure object. To turn an arbitrary group into a solid group, one can successively adjoin missing extensions and identify competing extensions. The two operations enforce existence and uniqueness. A sufficiently long iteration is justified by a presentability theorem: maps from each relevant source or target into a sufficiently filtered colimit are already represented at some earlier stage, and equalities between such maps are detected at a later stage.

GCL's Lean proof uses a small family of genuine free groups on Stonean spaces, which are particularly well-behaved profinite test spaces. Maps out of such a free group are sections on that test. On the equivalent extensive-sheaf site, colimits of modules are computed pointwise, and the underlying module forgetful functor preserves filtered colimits. These free groups are therefore presentable. They form a strong generator: the coproduct of all such maps into a given object covers it. The ambient category is locally presentable, so mathlib's general orthogonal reflection construction gives the unconditional adjunction.

For the earlier free object $F_S=\mathbb Z[S]$, the new reflector produces precisely the previously constructed $G_S=\mathbb Z[S]^\square$, up to a canonical isomorphism compatible with the original map from $F_S$. The equality of the mapping properties, not merely an abstract resemblance between objects, is the reason.

This gives us a reusable categorical operation. Existing ambient limits of solid objects are solid. Colimits also exist within the solid category, by forming an ambient colimit and then reflecting it. It does **not** follow just from reflection that every ambient colimit of solid objects is already solid, or that solidification is exact. Those are separate mathematical questions.

The integer-coefficient reflector and these mapping and limit statements have been checked in the pinned Lean environment. See the [formal mathematical record](https://github.com/grandchallenge/MATH-PROGRAMME/blob/main/research/cm/CM_SOLIDIFICATION_REFLECTOR_001.md). The result does not establish general-ring, derived or liquid solidification, nor independent external certification.

### Why the solid category must be abelian

Suppose we have an exact sequence of condensed abelian groups

$$
0\longrightarrow A\longrightarrow B\longrightarrow C\longrightarrow0.
$$

An abelian category allows us to do algebra with kernels, quotients and extensions. The question here is stronger than whether solid groups form some abstract abelian category: we want the ambient operations in condensed abelian groups to preserve solidity.

Let $F_T$ denote the free condensed object on a profinite space $T$, and $G_T$ its free-solid counterpart. Solidity of $A$ says that restriction along the comparison $F_T\to G_T$ induces a bijection of morphism groups into $A$. Given a quotient, lifting a map into $C$ back to $B$ can fail. The obstruction is measured by the first extension group. If the relevant extension groups into $A$ vanish, the lift exists, and the unique-extension property can be transported through the exact sequence. Thus the ordinary closure problem has a precise homological obstruction, not merely a missing categorical definition.

GCL has now checked the following contributions in Lean:

- Ambient kernels and arbitrary coproducts, at the specified universe size, of solid objects are solid.
- If the left term of a short exact sequence is a genuine free-solid object, solidity of either the middle or right term implies solidity of the other.
- Every solid object $A$ admits an ambient exact presentation

$$
P_1\longrightarrow P_0\longrightarrow A\longrightarrow0,
$$

where both $P_i$ are sums of free-solid objects.

- For every such sum $P$, all positive extension groups $\mathrm{Ext}^n(F_T,P)$ vanish. The argument uses the actual Stonean cover resolution: a map from a compact free probe into a coproduct factors through a finite subsum. Coordinatewise extension then assembles into extension into the entire coproduct, and dimension shifting supplies higher-degree vanishing.

### Ext vanishing for generator sums

The next calculation has now been checked in Lean. For every profinite $T$ and every generator sum $P$ (at the formalized universe size), we have

$$
\mathrm{Ext}^n(F_T,P)=\mathrm{Ext}^n(G_T,P)=0
\qquad(n>0).
$$

The key is finite **target** support. A higher extension class from a free condensed object on a compact Hausdorff space into a generator sum is represented on finitely many summands. The proof follows the exact profinite-cover Čech resolution and its connecting maps down to an ordinary morphism; finite support there follows from compact free probes. This permits a rigorous transfer of scalar calculations without assuming that arbitrary derived Hom commutes with sums.

Using the actual Breen–Deligne resolution, the circle-product calculation gives vanishing in degrees at least two. Connected real boxes give the real-product calculation in all degrees. The genuine real–circle sequence then transfers the result to the integer products representing $G_T$:

$$
0\longrightarrow \mathbb Z^I\longrightarrow \mathbb R^I
\longrightarrow (\mathbb R/\mathbb Z)^I\longrightarrow 0.
$$

The proof of abelian closure reduced to the following degree-three calculation

$$
\mathrm{Ext}^3(F_T,\ker d)=\mathrm{Ext}^3(G_T,\ker d)=0
$$

for every map $d$ between generator sums. The difficulty lies in keeping the relations imposed by $d$ intact while lifting a family of elements. Lifting each coordinate separately can destroy those relations.

See the [generator-sum calculation](https://github.com/grandchallenge/MATH-PROGRAMME/blob/main/research/cm/CM_GENERATOR_SUM_ACYCLIC_003.md), the [preceding exact-closure record](https://github.com/grandchallenge/MATH-PROGRAMME/blob/main/research/cm/CM_SOLID_EXACT_CLOSURE_002.md), and [Clausen and Scholze, Lectures on Condensed Mathematics, Theorem 5.8, Lemma 5.10 and Lecture VI](https://people.mpim-bonn.mpg.de/scholze/Condensed.pdf).

### What the analytic kernels look like

The kernel obstruction now has a concrete geometric description for a map between integer products. Lean verifies that every such condensed morphism is given by a row-finite integer matrix $A=(a_{ji})$: each output coordinate is a finite integer linear combination of input coordinates. The same matrix acts continuously on real and circle products, and commutes with the inclusion of the integers and the quotient of the reals by the integers.

Let $V=\mathbb R^{(I)}$ be the real vector space of finite-support input vectors, and $W$ the span of the matrix rows. A point of the real kernel is a functional on $V$ annihilating $W$, equivalently a functional on $V/W$. Choosing a basis $L$ of this quotient gives an isomorphism

$$
\ker A_{\mathbb R}\cong\mathbb R^L.
$$

The two directions are continuous: evaluating a linear functional on any single vector uses only finitely many coordinates. In contrast the circle kernel is a closed subgroup of a compact product of circles, and hence compact. Both identifications are verified on the actual condensed objects, through their universal kernel property, not just on the groups of points.

The induced sequence

$$
0\longrightarrow\ker A_{\mathbb Z}
\longrightarrow\ker A_{\mathbb R}
\longrightarrow\ker A_{\mathbb R/\mathbb Z}
$$

is left exact. It is not necessarily short exact: take multiplication by two on a single coordinate. The real and integer kernels are zero, whereas the circle kernel contains the class of $1/2$. The difference is essential for the next homological calculation.

### How the kernel obstruction was resolved

Suppose three coordinates satisfy $x+y=z$. If we choose lifts of the three coordinates independently, their lifts may fail the same equation. An additive lifting map $s$ preserves it automatically, since $s(x)+s(y)=s(z)$. The same argument works for every finite integer linear relation at once.

In the [abelian closure proof](https://github.com/grandchallenge/MATH-PROGRAMME/blob/main/research/cm/CM_SOLID_ABELIAN_CLOSURE_009.md), the relevant scalar cocycles form a subgroup of a free abelian group. They are therefore free. Choosing lifts of a basis gives the additive section needed in the scalar calculation. Together with the finite-rectangle and resolution arguments, this settles the degree-three obstruction. Cokernels and extensions of solid objects remain solid in the ambient category.

The [Ext comparison](https://github.com/grandchallenge/MATH-PROGRAMME/blob/main/research/cm/CM_SOLID_DERIVED_EXT_010.md) goes further. For solid objects, the inclusion into condensed abelian groups induces an isomorphism on Ext in every nonnegative degree.

### What changes for complexes?

A connective complex can have nonzero homology in arbitrarily high homological degrees, but none below zero. [CM-020](https://github.com/grandchallenge/MATH-PROGRAMME/blob/main/research/cm/CM_CONNECTIVE_SOLID_IMAGE_020.md) gives a practical test. Such an ambient derived object comes from the solid category exactly when every homology object is solid.

Now fix a connective solid object $A$. Can one object collect all the ways to map $A$ into another connective solid object $C$? [CM-022](https://github.com/grandchallenge/MATH-PROGRAMME/blob/main/research/cm/CM_CONNECTIVE_DERIVED_CLOSED_022.md) supplies the internal mapping object $[A,C]$. For every connective solid parameter object $B$, there is a natural bijection

$$
\mathrm{Hom}(A\otimes^{\mathbf L} B,C)
\cong \mathrm{Hom}(B,[A,C]).
$$

The tensor here is the derived solid tensor. The left side describes maps with two inputs. The right side treats the second input as a parameter for maps out of the first. CM-021 handled degree-zero projective sources. CM-022 removes that restriction. Extending the comparison to complexes unbounded in both directions remains a separate [research objective](CM_ROADMAP.md).

### When only the target is solid

What if $A$ and $B$ are arbitrary connective condensed objects, while $C$ is solid? Write $L$ for derived solidification and $I$ for the inclusion of solid objects. [CM-023](https://github.com/grandchallenge/MATH-PROGRAMME/blob/main/research/cm/CM_MIXED_DERIVED_MAPPING_023.md) gives the natural bijection

$$
\mathrm{Hom}(A\otimes^{\mathbf L}B,IC)
\cong \mathrm{Hom}(B,I[LA,C]).
$$

Here the tensor on the left is taken in the ambient condensed category. We can solidify $A$ once, form the mapping object in the solid category, and then use it for every choice of $B$. The resulting object has solid homology in every degree. This leaves open the corresponding question for a general ambient target.

## 8. From solid to liquid: why analysis needs estimates

The ordinary extension property does not yet address higher homological obstructions. GCL's subsequent [derived reconstruction](dispatches/derived-mathematics-for-the-perplexed.md) treats a particular family of higher mapping comparisons.

A further protected result concerns duality for genuine free solid integer objects. Writing $G_S$ for the free solid integer object, if $D$ denotes scalar internal duality into the discrete integers, the canonical evaluation-transpose map $G_S\to D(D(G_S))$ is an isomorphism. The proof also establishes acyclicity of the object and its ordinary dual for the relevant scalar derived calculation, and verifies the corresponding evaluation comparison through injective resolutions. This is not an unrestricted derived tensor-Hom theorem. See [the protected reconstruction](https://github.com/grandchallenge/MATH-PROGRAMME/pull/3891).

### Exactness without bounds is not enough

The sequence $a_n=1/n$ tends to zero, but the sum of its absolute values diverges. By contrast, $b_n=2^{-n}$ is absolutely summable. Algebraic exactness alone cannot tell us whether a construction preserves the estimates required for convergence.

For $0<p\leq1$, a **p-Banach space** has a complete homogeneous quasi-norm satisfying the power-triangle inequality

$$
\|x+y\|^p\leq\|x\|^p+\|y\|^p.
$$

The usual Banach case is $p=1$. For $p<1$ this includes non-locally-convex examples such as the sequence space defined by $\sum_n|a_n|^p<\infty$ with its usual norm of exponent $p$.

Put weight $1/N$ on each of $N$ points. The absolute mass is one, whereas the sum of the powers of exponent $p'$ is $N^{1-p'}$. When $p'<1$, this grows without bound. This elementary calculation on finite weighted sets is not a construction of the general liquid measure object. It shows why a bound that ignores the exponent or the number of coordinates may fail.

### What the Liquid Tensor Experiment proved

The historical Lean community project formalized a theorem of Clausen and Scholze. In the original challenge, the hypotheses are $0<p'<p\leq1$, a profinite space $S$, and a p-Banach space $V$. Writing $\mathcal M_{p'}(S)$ for the condensed space of measures of exponent $p'$ on $S$, the theorem establishes

$$
\mathrm{Ext}^{i}_{\mathrm{Cond}(\mathrm{Ab})}
  (\mathcal M_{p'}(S),V)=0
  \qquad (i\geq1).
$$

In degree one, extensions of the measure object by $V$ in the specified condensed category split. Higher degrees express the absence of corresponding higher extension obstructions. It does not mean every short exact sequence of Banach spaces splits, nor that the measure object is projective against every condensed abelian group.

The strict inequality $p'<p$ is part of the theorem. The result requires analytic control of the costs of lifting and manipulating relations, not merely an algebraic proof that a lift exists.

Read the [original Lean challenge and proof](https://github.com/leanprover-community/lean-liquid/blob/ee4795874a99ea5f9d85bd0b364425f07b932377/src/challenge.lean). That historical achievement belongs to the Lean community and the original mathematics to Clausen and Scholze. GCL has not independently completed this theorem or the broader analytic-ring theorem.

### A measure whose total is always zero

Return to the weights from Section 6. After $N$ isolated points have been separated from the tail, the weights are $1,\ldots,1,-N$. Their sum is zero at every stage. How large is this measure?

If we charge for each unit of mass before cancellation, the answer changes. The sum of absolute values is $N+N=2N$. No single bound works for all the finite quotients. Yet every locally constant integer observation still gives a well-defined answer.

[![Equal lengths on opposite sides give total zero. Adding the lengths gives costs two, four, six and eight.](assets/cm/cost.png)](assets/cm/cost.png)

**What grows when the total stays zero?** Here length counts units of mass. Moving down one row adds a unit on each side. The two units cancel in the signed sum and contribute two to the cost. Predict the cost in the tenth row before using the formula.

| Isolated points | Tail weight | Total | Sum of absolute weights |
| --- | --- | --- | --- |
| 1 | −1 | 0 | 2 |
| 2 | −2 | 0 | 4 |
| 4 | −4 | 0 | 8 |
| 100 | −100 | 0 | 200 |

Now try the budget in the next example. Put these weights in coefficient degree zero and set every higher coefficient to zero. For a fixed radius $r>0$, the cost is $2Nr$. Given any budget $c$, taking $N>c/(2r)$ breaks it. This calculation isolates a difficulty in passing from compatible data to bounded data. It says nothing by itself about vanishing of Ext.

### A worked example from GCL's liquid-measure reconstruction

GCL has formally constructed an ingredient of a route toward the analytic theory: bounded positive-power integer coefficient families. For a finite set $S$, write $a_{n,s}$ for integer coefficients with $n\geq0$ and $s\in S$. Given $r>0$ and $c\geq0$, define a ball by

$$
\sum_{n=0}^{N-1}\sum_{s\in S}|a_{n,s}|r^{n+1}\leq c
\qquad\text{for every }N.
$$

Each prefix inequality is closed and depends on finitely many coordinates. Each individual coordinate is bounded by $c/r^{n+1}$. Since the coefficients are integers, each coordinate has finitely many possibilities. The ball is a closed subset of a compact product of finite discrete sets, hence profinite. The full infinite weighted sum is controlled by the same bound.

Push coefficients along a map of finite sets by summing over fibres. For two points, take $r=1/2$, $c=2$, first-degree coefficients $(3,-1)$ and all others zero. The weighted cost is two. Sending both points to one point gives coefficient $2$ with cost one. The triangle inequality ensures that fibre summation cannot increase cost.

The shift dropping the initial coefficient has cost at most $c/r$. For $r=1/2$, the bound can double. This is a quantitative estimate rather than a mere existence assertion. Compatible finite pushforwards permit construction of the bounded object on general profinite spaces by inverse limit.

These constructions, compactness, functorial pushforward and the shift bound are formally checked in [GCL's protected measure-ball contribution](https://github.com/grandchallenge/MATH-PROGRAMME/pull/3897). They do not establish a comparison with the original measure object of exponent $p'$, the controlled homotopy estimates, or the Liquid Tensor vanishing theorem. The historical bounded Breen–Deligne route and the later Mac Lane complex route cannot be identified merely because they have related unfiltered homological behavior.

### Adding bounded measures without losing control

A fixed budget is not closed under addition: two coefficient families of cost two may have a sum of cost four. But their sum lies in the ball whose budget is the sum of the original budgets. Write $C_{r,N}(a)$ for the finite prefix cost defined above. The ordinary triangle inequality gives

$$
C_{r,N}(a+b)\leq C_{r,N}(a)+C_{r,N}(b).
$$

This estimate is uniform in the prefix length. It applies to every prefix, so the sum of families bounded by $c$ and $d$ is bounded by $c+d$. Negation preserves the bound; the zero family costs nothing. Thus the union of all the balls at a fixed positive radius is an additive subgroup of the coefficient product. The bounded pieces are not generally subgroups themselves.

Also, decreasing the radius decreases each positive-power weight. If $0<r\leq q$, any family bounded at $q$ is bounded at $r$ with the same budget. These are exact mathematical reasons to organize the objects as a family of bounded pieces rather than discard their bounds when forming the group.

GCL's [CM formalization lane](https://github.com/grandchallenge/MATH-PROGRAMME/issues/3924) develops these constructions as reusable mathematics, alongside but distinct from CMDG's dependency-graph investigation. The bounded addition and radius comparison are Lean-checked in the pinned measure-ball model; independent assessment is separate. The harder problem is to lift relations with uniform quantitative bounds, rather than only prove that a bounded group exists.

### What is gained at each stage?

| Mathematical layer | New capability | What it does not establish by itself |
| --- | --- | --- |
| Condensed | Compatible continuous families in an abelian category | Appropriate completed tensor operations |
| Solid | Universal extension through coherent integer measures | Every higher Ext comparison |
| Derived solid (selected GCL results) | Higher mapping and scalar evaluation comparisons for specified objects | General derived tensor-Hom or analytic control |
| Liquid (Clausen–Scholze theorem) | Vanishing of higher extension obstructions for the stated measure and Banach objects | GCL's independent reconstruction of the whole analytic theory |

Each layer addresses an obstruction left by the preceding one: topology, completion, higher relations, and finally quantitative control.

## 9. Five misconceptions worth eliminating

**“A condensed set is just a set with a topology.”** No. It is a sheaf on the category of profinite tests. Many familiar spaces give condensed sets, but the construction has more objects than familiar topological spaces.

**“A condensed set forgets convergence.”** The opposite: the maps from the test space $E$ distinguish an ordinary convergent sequence from an eventually constant one.

**“Solid means compact, complete, or rigid in an elementary sense.”** No. Its precise meaning comes from a universal mapping property associated with profinite solid free objects. “Completion” is an analogy with limits.

**“Every condensed abelian group is solid.”** No. Solidity is an additional condition. An excellent ambient abelian category does not make every tensor or functional-analytic construction automatically well behaved.

**“GCL proved condensed mathematics.”** No. GCL has formally proved a significant **restricted theorem within** condensed mathematics, building on pre-existing mathlib infrastructure and further program-local proofs.

## 10. Exercises: from intuition to an honest theorem

| Level | Task | Completion test |
| --- | --- | --- |
| First | Verify continuity of $1/n\to0$ for the two real-line topologies. | Explain exactly why eventual constancy appears for the discrete target. |
| Finite | For $S=\{a,b,c\}$, write every $\mu:C(S,\mathbb Z)\to\mathbb Z$ using three weights. | Show uniqueness from characteristic functions. |
| Cantor | Assign weights to the four length-two binary cylinders and derive the weights for their two parents. | Verify the two additivity equalities. |
| Definition | For $p:T\twoheadrightarrow S$, explain the condition $p_1^\ast a=p_2^\ast a$. | Prove why it means a function is constant on the fibres of $p$. |
| Local theorem | Show that every continuous $f:S\to\mathbb Z$ on a compact profinite $S$ factors through a finite discrete quotient. | Construct a finite clopen partition by its fibres. |
| Specialist | Trace the formal lemma `measurePointIntegralFunctional_zero_reflects` in the CM4 proof. | List exactly which hypotheses make scalar detection faithful. |

For a further exercise, compute the tail weights of the infinite measure in Section 6, and show why the sum of the powers of the equal weights with exponent $p'$ in Section 8 grows for $p'<1$.

The **first reproducible action** for a newcomer is not a large Lean build: prove the finite-quotient factorization proposition directly, write the argument as a short lemma, and compare its hypothesis (compactness, profiniteness, discrete target) with the corresponding constructions in the CM4 research guide.

## 11. Where to read next

**Continue into derived mathematics.** [Derived Mathematics for the Perplexed](dispatches/derived-mathematics-for-the-perplexed.md) explains the now-proved CM5-R0 canonical comparison, from Čech descent to the Breen–Deligne resolution. [Research Dispatch 001](dispatches/001-derived-solidity.md) and its [evidence record](dispatches/001-evidence.md) distinguish the formal result from pending independent reviews.

**An application to quantum fields.** The [REACH reader guide](campaigns/REACH_READER_GUIDE.md) explains how the liquid model retains collision information for a free scalar field on a line.

**Primary mathematical source:** Peter Scholze, [*Lectures on Condensed Mathematics*](https://arxiv.org/abs/2605.03658) (May 2026 stable edition; material joint with Dustin Clausen). Begin with Lecture I (condensed sets), Lecture II (condensed abelian groups), and Lecture V (solid abelian groups). Definition 5.1, Theorem 5.4 (Nöbeling) and Proposition 5.7 supply the bridge to CM4.

**GCL result and evidence:** [CM4 human-facing result](CMDG_CM4.md), [formal mathematical note](CMDG_CM4_MATHEMATICAL_NOTE.md), [reproducibility protocol](CMDG_CM4_REPRODUCIBILITY.md), [external review packet](CMDG-CM4-EXTERNAL-MATHEMATICAL-REVIEW.md). The [CM4 issue](https://github.com/grandchallenge/MATH-PROGRAMME/issues/355) and protected records govern GCL's certified claim; MkDocs provides the explanatory projection.

**Upstream formalization:** [Mathlib readiness assessment](CMDG-CM4-MATHLIB-UPSTREAM-ASSESSMENT.md) and the [upstream planning issue](https://github.com/grandchallenge/MATH-PROGRAMME/issues/1223). Upstream status is separate from formal replay.

### The picture to keep

We used the same sequence three times. Its limit distinguished two topologies. Its isolated points let us build a measure with infinitely many nonzero weights. Its shrinking tail showed how a total of zero can hide an arbitrarily large cost.

**Try one last calculation.** Give the first $N$ isolated points alternating weights $1,-1,1,-1,\ldots$ and choose the tail weight to make the total zero. Does this cure the problem? Work out the cost for even and odd $N$ before reading on.

For even $N$ the tail weighs zero. For odd $N$ it weighs $-1$. The sum of absolute values is therefore $N$ or $N+1$. Even a tail of bounded weight cannot control the cost of the whole family.
