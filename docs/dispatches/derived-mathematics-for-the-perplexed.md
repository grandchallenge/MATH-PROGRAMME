# Derived mathematics for the perplexed

<p class="page-deck">From solidity to higher relationships: how a property of ordinary maps becomes a statement in every homological degree.</p>

This chapter continues [Condensed Mathematics for the Perplexed](../CONDENSED_MATHEMATICS_FOR_THE_PERPLEXED.md). It explains the architecture of the protected CM5-R0 theorem, not every proof in its 327-module closure. The underlying theory is due to Clausen and Scholze; GCL's contribution is the formal reconstruction.

**The question.** If two objects give the same answers to questions about maps, will they also give the same answers to questions about extensions? The first example explains why this deserves a proof.

**The result.** For the particular map and targets in Section 2, the comparison is bijective in every shift. Lean checked that statement in the pinned integer model, using classical choice. The [evidence record](001-evidence.md) distinguishes the formal proof from the pending independent assessment of its correspondence with the source.

## 1. An extension is more than its endpoints

Consider the exact sequence of abelian groups

$$
0\longrightarrow\mathbb Z\xrightarrow{\times 2}\mathbb Z
\longrightarrow\mathbb Z/2\mathbb Z\longrightarrow0.
$$

The last map between nonzero groups sends each integer to its parity. Can we reverse this map in a way that respects addition?

Call the quotient map $p$ and the inclusion of the kernel $i$. A **section** is a homomorphism $s$ with $p(s(a))=a$ for every quotient element $a$. When a section exists, we say the sequence **splits**.

There are only two choices to make. The first is forced. We must send $\overline{0}$ to zero. For $\overline{1}$ we need a **lift**, an element $x$ of the middle group with $p(x)=\overline{1}$. Now try adding it twice. Since $\overline{1}+\overline{1}=\overline{0}$, we need $x+x=0$. This one test suffices because every other sum involves zero.

### Can you build a section?

Try the integers first. Then change the middle group to $\mathbb Z\oplus\mathbb Z/2\mathbb Z$, with $i(m)=(m,\overline{0})$ and $p$ the projection onto the second factor. The kernel and quotient are still isomorphic to the same two groups. What changes on the second step?

<cm-section-test>On paper, take k equal to −1, 0 and 1. Double each lift, first 2k + 1 in the integers and then (k, 1 mod 2) in the direct sum. Which doubles are zero?</cm-section-test>
<script defer src="../../assets/cm/sections.js"></script>

### Why the experiment works

[![Adding one twice in the integers ends at two. Adding the indicated lift twice in the direct sum returns to the origin.](../assets/cm/parity.png)](../assets/cm/parity.png)

**Where did we land inside the kernel?** Every double $2x$ projects to zero. Thus there is a unique integer $d$ with $i(d)=2x$. A section requires $d=0$.

| Middle group | All lifts of $\overline{1}$ | Double of the lift | Kernel coordinate $d$ |
| --- | --- | --- | --- |
| $\mathbb Z$ | $2k+1$ | $4k+2$ | $2k+1$ |
| $\mathbb Z\oplus\mathbb Z/2\mathbb Z$ | $(k,\overline{1})$ | $(2k,\overline{0})$ | $2k$ |

In the first row, the inclusion doubles an integer. This explains why a final position of $2$ has kernel coordinate $1$. No odd integer is zero, so no lift works. In the second row, $k=0$ gives a section.

**What did changing the lift leave untouched?** Any other lift differs from $x$ by some $i(m)$. Doubling adds $i(2m)$ to the endpoint. Thus $d$ changes by an even integer. Its parity belongs to the extension itself. If $d$ is even, take $m=-d/2$ to close the path. If $d$ is odd, every path misses zero. This proves the criterion for any extension of $\mathbb Z/2\mathbb Z$ by $\mathbb Z$ in abelian groups.

The group $\mathrm{Ext}^1(A,B)$ records extensions of $A$ by $B$; the zero class is a split extension. Higher Ext groups record higher obstructions. In a derived category $D$, with the usual cohomological convention,

$$
\mathrm{Ext}^q(A,B)\cong\mathrm{Hom}_D(A[-q],B)
\quad(q\geq0).
$$

## 2. The actual canonical map

Write $F_T$ for the free condensed group on a profinite space $T$, and $G_T$ for its genuine free solid counterpart. The solidification arrow is $\eta_T:F_T\to G_T$.

Fix a second profinite space $S$. Regard the three groups as complexes concentrated in degree zero. The theorem says that for every integer $n$, precomposition gives a bijection

$$
\mathrm{Hom}_D(G_T[n],G_S)
\longrightarrow
\mathrm{Hom}_D(F_T[n],G_S),
\qquad u\longmapsto u\circ\eta_T[n].
$$

Here $D$ is the ambient derived category of condensed abelian groups in the chosen universe. Read the arrow from left to right. We know how to map *out of measures* and restrict to the original generators. The theorem lets us recover the map uniquely from its restriction.

- At $n=0$, CM4 gives the extension property.
- At $n=-1$, both sides classify extensions. Unlike the parity example, every extension on either side splits. Proving this on just one side would leave the comparison unsettled.
- At $n=-q$ with $q>1$, both positive Ext groups vanish by the arguments below.
- At $n>0$, the usual t-structure gives vanishing because the objects started in degree zero.

The result concerns maps into this target, not an assertion that $F_T$ and $G_T$ are isomorphic.

## 3. Descent: resolve the relations among observations

Choose a Stonean surjection $P\to T$. A point of $T$ may be described by many points of $P$. To reconstruct $T$ we must impose the relation of having the same image. The higher relation spaces are

$$
R_n=\underbrace{P\times_T\cdots\times_TP}_{n+1}.
$$

Their face maps delete one coordinate; alternating sums give the Čech differential. Free condensed modules on these spaces form an augmented chain complex ending in $F_T$. On Stonean tests the presentation splits and the associated simplicial contraction proves exactness. Exact sheafification transports the argument to the condensed category.

Higher fibre products need not be Stonean. Rather than claiming they are projective, the reconstruction uses the actual syzygies (successive kernels) and their short exact sequences. Cocycle extension and long exact Ext sequences enable an induction simultaneously over the free objects and all syzygies.

This proves $\mathrm{Ext}^q(F_T,G_S)=0$ in every positive degree.

## 4. Why integers, reals and circles meet

The free solid object is identified with the condensed product of integer coefficients indexed by a basis of $C(T,\mathbb Z)$. For arbitrary $T$ the product may be infinite; its projectivity cannot be inferred from finite cases.

The key is the exact sequence

$$
0\to\mathbb Z^I\to\mathbb R^I\to(\mathbb R/\mathbb Z)^I\to0.
$$

The real product has vanishing scalar Ext in every degree, including Hom. A compact test has bounded image in each coordinate, so it lies in a product of compact intervals, not necessarily a uniformly bounded box. Those boxes contract compatibly to zero. Finite-power comparisons and the natural finite-type resolution transport this contraction to the real-group calculation.

For circles, compactness supplies another reduction. A locally constant integer-valued observation has finite image and its clopen fibres depend on finitely many coordinates. The proof lifts finite support through the resolution and its kernels. Every higher Ext class comes from a finite stage, where the real-circle boundary computes Ext using finite free integer modules.

Naturality of the connecting maps gives

$$
\mathrm{Ext}^q(\mathbb Z^I,\mathbb Z)
\cong\mathrm{Ext}^{q+1}((\mathbb R/\mathbb Z)^I,\mathbb Z).
$$

For positive $q$ the right-hand group vanishes. In degree zero the comparison recovers finite-support functionals. Ext classes into the genuine solid target product are jointly detected by projections, proved separately without assuming that products commute with derived functors.

## 5. The resolution behind the calculation

A natural Breen–Deligne resolution of the identity has terms

$$
P_n(A)=\bigoplus_{j=1}^{k_n}\mathbb Z[A^{r_{nj}}],
$$

with finitely many summands of finite arity. The evaluation $\mathbb Z[A]\to A$ sends the generator labelled by $a$ to $a$; its kernel contains the addition relation $[a]+[b]-[a+b]$. Higher terms encode dependencies between relations.

A natural finite-type resolution in every degree requires much more. GCL reconstructed reduced Eilenberg–Mac Lane chains, signed Eilenberg–Zilber comparison, stable homology and finite generation on the lattice category.

The coherence step uses Schanuel comparison: for two projective presentations of $X$, with kernels $K,K'$ and projective terms $P,P'$, one has $K\oplus P'\cong K'\oplus P$. Thus the required finiteness properties survive changing the chosen cover. Recursively choosing a cover of each kernel produces a single infinite exact complex. Normalization, universe transport and all-module extension produce the exact universal package. The choices are classical, not a complexity-bounded algorithm.

## 6. Why the comparison is bijective

![Conceptual proof architecture](../assets/dispatches/cm5-spine.svg)

Both free-source and solid-source higher Ext vanish. Ordinary solidity gives the degree-zero map. Together these establish the canonical shifted comparison for the specified free and free solid objects attached to any profinite spaces, without an assumed Breen–Deligne package.

## 7. Try the mathematics

- Explain why the parity sequence cannot split.
- Prove finite-coordinate dependence of a continuous integer-valued function on a product of compact spaces using a finite cover by basic open cylinders.
- Write the contravariant long exact Ext sequence of the integer-real-circle sequence and identify the vanishing statements that give the boundary isomorphism.
- Explain how Schanuel comparison lets the finite-projective covers be chosen recursively.

## 8. Where the result stops

The exact Lean theorem does not establish general derived solidity for arbitrary complexes, internal derived biduality, arbitrary-ring coefficients or Liquid Tensor completion. Concordance with the precise source criterion in Scholze's Proposition 5.7 remains under independent review.

A [later proof of biduality](https://github.com/grandchallenge/MATH-PROGRAMME/blob/054a6fe7a4604f8d468cf9a3c82415505d487228/research/cmdg/CM5_R0_CANONICAL_DERIVED_BIDUALITY_047.md) treats specific objects. The [roadmap](../CM_ROADMAP.md) identifies the separate connective and unbounded questions.

**Check the first shift.** Set $n=-1$ in Section 2. Write the two short exact sequences with kernel $G_S$ and respective quotients $G_T$ and $F_T$. Pull the first back along $\eta_T$. Check that a section of the first induces a section of the pullback. The converse for these objects uses the vanishing theorem.

[Public story](001-derived-solidity.md) · [Exact evidence](001-evidence.md) · [Original CM4 introduction](../CONDENSED_MATHEMATICS_FOR_THE_PERPLEXED.md)
