---
hide:
  - navigation
---

# HC-001 Accessible Research Guide: from Hodge classes to deformable bundles

!!! info "Research surface authority"
    **LIVE:** [HC-001 tracker #65](https://github.com/grandchallenge/MATH-PROGRAMME/issues/65).  
    **AUTHORITY:** [Master plan](https://github.com/grandchallenge/MATH-PROGRAMME/blob/main/DOMAIN_03_HODGE_CONJECTURE_MASTER_PLAN.md); [protected post-WP00 theorem spine](https://github.com/grandchallenge/MATHSOLVE/blob/38b83b5eefc04acd50d5d6b892d13b0f172048f1/campaign_ledgers/HC-001/post_wp00_proof_obligation_dag.json).  
    **EXPOSITION:** this guide explains the admitted internal research and its limitations. It is not a certification or claim of a new Hodge case.

## 1. Status and reader orientation

| Question | Answer as of 4 December 2026 |
| --- | --- |
| General rational Hodge conjecture | Open |
| Restricted research target | HC-R021-A8-CM4-C2: Hodge-generic codimension-two classes in a specified degree-four CM/Weil abelian-eightfold deformation component |
| Strongest current result | An actual indecomposable rank-two bundle on a smooth divisor in the genus-four source; its secant Chern character is correct on a squareclass-preserving auxiliary ray, and six of eight ordinary/mixed obstruction directions vanish |
| Support class | Internal Solve geometric proofs L012–L019, with an exact finite arithmetic companion; not MATHCERT-certified |
| Not claimed | Simplicity, both mixed vanishing relations, rank 20, identification of the fixed marked component, all-orders transport, or a new Hodge case |
| Foundation | Classical complex projective algebraic geometry, characteristic zero, rational cohomology; actual cycles and locally free sheaves |
| First executable step | Compute the two mixed characteristic classes of the oriented Serre extension, decide simplicity, and establish the fixed marked-component bridge |

## Reader entry and prerequisites

**Audience:** educated readers, mathematical collaborators and researchers. **Time to first example:** 10 minutes. **Time to first fixture:** 10 minutes.

A reader need not know deformation theory to follow the main argument. The first sections introduce the original geometric question; the later sections give a precise path into the research.

| Entry level | Prerequisites |
| --- | --- |
| Required | Equations, dimension, intersections, linear algebra |
| Helpful | Cohomology, complex projective varieties, divisors, vector bundles |
| Deferred | Hodge decomposition, Chern classes, Ext, Atiyah classes, first-order deformation, Riemann–Roch |

For the original geometric motivation, read [The Geometry of Hidden Harmony](../documentaries/hodge.md). The present guide is the current research successor; the documentary remains a stable introduction.

## 2. Plain object: the geometry that a class remembers

A complex projective variety is a space cut out by polynomial equations in complex projective space. An algebraic subvariety gives a cohomology class: a global record of how the subvariety sits inside the ambient space. A class generally forgets many details of its representative.

## Core bridge and first examples by hand

**Friendly example:** A point on the projective line is the smallest example. Every point represents the same generator of $H^2(\mathbb P^1,\mathbb Q)$. The class does not record which point we chose. This loss of information is part of the utility of cohomology, not a defect.

Hodge theory identifies a distinguished kind of class, of type $(p,p)$ in degree $2p$. Every algebraic subvariety of codimension $p$ yields such a class. The Hodge conjecture asks for the converse with rational coefficients:

$$
\mathrm{cl}_{\mathbb Q}^{p}\bigl(\mathrm{CH}^p(X)\otimes\mathbb Q\bigr)
=H^{2p}(X,\mathbb Q)\cap H^{p,p}(X).
$$

The question is not whether we can recognize the Hodge type. It is whether we can produce actual algebraic representatives. The rational coefficient field and smooth projective complex category are part of the statement. Integral or unrestricted compact-Kähler variants are different, false conjectures.

Divisors are known through Lefschetz $(1,1)$; together with hard Lefschetz they establish the classical dimension-at-most-three boundary. **Boundary example:** The first residual unrestricted case is dimension four, codimension two; divisor-class surjectivity does not prove surjectivity in this middle degree.

## First computation or fixture

The following indexing fixture makes only that indexing observation, not a proof of a new case. **Support route:** exact finite regression of the index boundary. **Limitation:** it computes no cohomology group:

```python
def internal_codimensions(n):
    return [p for p in range(n+1) if p not in {0,1,n-1,n}]
for n in range(1,5):
    print(n, internal_codimensions(n))
# Expected output:
# 1 []
# 2 []
# 3 []
# 4 [2]
```

## 3. Exact obstruction: how to transport a geometric witness

Our restricted target is not every fourfold or eightfold. We follow Markman's genus-four real-multiplication construction into a polarized abelian-eightfold family of Weil type. On the selected Hodge-generic locus, the degree-four rational Hodge classes are generated by products of divisor classes and the Weil subspace. The divisor products are already algebraic. It would suffice to transport one nonzero algebraic Weil component and generate the remaining Weil classes using the algebraic endomorphism correspondences of the CM field.

A vector bundle is a geometric object assigning a vector space of fixed dimension to each point, varying algebraically. A coherent sheaf generalizes this idea to allow support and singularities. Its Chern character records characteristic classes; it forgets much about the object itself. A derived Fourier–Mukai transform can turn a carefully chosen pair of source sheaves into a class with a nonzero Weil component on the eightfold.

Markman establishes the cohomological persistence and nonzero projection for the construction; the missing implication is that the class stays algebraic when the variety deforms. For this purpose we want an object that moves with the variety. A first-order deformation is modeled by the dual numbers $\mathbb C[\varepsilon]/(\varepsilon^2)$: we keep the infinitesimal displacement and discard its square. Even at this level an object can fail to extend.

The characteristic obstruction map on the source fourfold is

$$
\mathrm{ob}_E:HT^2(X)\longrightarrow\mathrm{Ext}^2(E,E).
$$

Here $HT^2$ comprises infinitesimal complex-structure changes, scalar twisting classes and bivectors. The target records failures to extend the object. There are 28 source directions. The Chern-character contraction map has rank 20 for the chosen ray. Semiregularity compatibility implies that any direction annihilating the object also annihilates its Chern character. Hence the object-specific map must have rank at least 20. Exactly eight characteristic directions remain to be tested. Rank 20 would be success at first order, not a proof of all-orders algebraicity transport.

A useful analogy is that the characteristic class is a shadow and the sheaf is the object casting it. A shadow may remain compatible with a displacement that tears or otherwise obstructs the object. Testing the shadow alone cannot establish that the object moves.

## 4. Working model: three ways to encode a curve correction

The target on the genus-four source $X$ has Chern character

$$
\mathrm{ch}(E)=N(D-qH^3/6),
$$

where $D=g^*\Theta$ and $H=(g^{-1})^*\Theta$ are principal polarization classes related by a nontrivial real-quadratic automorphism $g$. The degree-two part is divisorial; the degree-six part requires a curve-class correction.

| Construction | Geometric meaning | Exact internal disposition |
| --- | --- | --- |
| Attach a separate correction curve to divisor support | Two types of support are glued at finite incidence points | L014 excludes the exposed curve support for the rank-20 route, including nonreduced thickness |
| Modify a rank-one sheaf along a curve inside a smooth divisor | Keep the defect within the divisor | L015: simultaneous mixed vanishing forces local freeness; rank one is incompatible with the required character |
| Encode a curve as the zero locus of a section of a rank-two bundle | The bundle is locally free everywhere on the divisor, including the curve | L018 constructs the object; L019 proves six ordinary vanishing relations. The two mixed relations remain open |

The first obstruction is particularly instructive. An infinitesimal deformation with a nonzero constant Poisson commutator would force two operators on a finite free module over a meromorphic coefficient field with dual numbers to satisfy

$$
[A,B]=\varepsilon cI_m,\qquad c\ne0,\quad m>0.
$$

The trace on the left is zero; on the right it is $\varepsilon cm\ne0$. This is a contradiction independently of the curve multiplicity. It rules out this construction mechanism, not the Hodge conjecture.

For a locally free sheaf on a smooth divisor, the exposed curve argument no longer applies. L016 shows that both mixed annihilators would supply global Hamiltonian partial differential operators. Their linear discriminant constraints leave exactly a two-dimensional kernel (Gysin image spanned by $D^3,H^3$). The required discriminant lies inside that kernel; therefore these linear tests cannot exclude higher rank. L017 excludes a line-bundle direct summand if all eight annihilator relations hold.

This progression is why the next construction uses a nonsplit vector bundle rather than a more intricate gluing.

## First theorem or local proposition

### Restricted constructive result: putting the curve inside the bundle

Let $Y$ be a smooth divisor in $X$ of class $S=kD$. Its canonical line bundle $L=K_Y$ is the restriction of $\mathcal O_X(Y)$ by adjunction. We construct a rank-two vector bundle $F$ on $Y$ by a classical Hartshorne–Serre extension

$$
0\longrightarrow\mathcal O_Y\longrightarrow F
\longrightarrow I_Z\otimes L\longrightarrow0.
$$

The curve $Z$ is now the zero scheme of a section of $F$, not an additional component of the support of $i_*F$. The extension is locally free even at $Z$. Each piece of $Z$ is a complete intersection, cut out by two divisors whose line bundles have product $L$. For disjoint pieces the common normal determinant orientation glues. The vanishings $H^1(Y,L^{-1})=H^2(Y,L^{-1})=0$ permit the extension by the local Koszul construction and its global Ext sequence.

The required numerical condition is

$$
c_1(F)=i^*S,\qquad
i_*c_2(F)=\frac{S^3}{3}+\frac{kq}{3}H^3.
$$

Grothendieck–Riemann–Roch then gives

$$
\mathrm{ch}(i_*F)=2k(D-qH^3/6).
$$

The difficulty is that the required curve class has two independent coefficients. We cannot match only an intersection degree. The real multiplication splits the polarization into two two-dimensional blocks: $D=D_1+D_2$ and $H=aD_1+bD_2$, with $ab=1$ and $D_i^3=0$. Set $T=a+b=\mathrm{Tr}(f^4)$ for the source norm-one unit $f$. Direct expansion gives

$$
D^2H=(TD^3+H^3)/3,\qquad
DH^2=(D^3+TH^3)/3.
$$

Use one complete intersection on $Y$ with defining classes $6H,kD-6H$ and additional balanced pairs $jD,(k-j)D$ for $j=5,6,7$. All are very ample for the chosen $k$. General choices give smooth nonempty pairwise disjoint curves. The asymmetric pair contributes

$$
k\bigl[(2kT-12)D^3+(2k-12T)H^3\bigr],
$$

and each balanced pair contributes $kj(k-j)D^3$. Choose integer multiplicities $n_j$ satisfying

$$
q=6(k-6T),\qquad
\sum_{j=5}^{7}n_j j(k-j)=k^2/3-2kT+12.
$$

The protected proof supplies an explicit positive integer solution for every prescribed positive squareclass parameter $q_0$, with $k=6(T+q_0\ell^2)$ and $q=(6\ell)^2q_0$ for sufficiently large integer $\ell$. This preserves the abstract CM field but **does not by itself identify the marked polarized component of the original source**. That distinction matters when the final theorem is quantified over a fixed deformation component.

### Inspect one arithmetic witness

For $t=\mathrm{Tr}(f)=3$, $T=t^4-4t^2+2=47$, take $q_0=1$ and $\ell=20$.

| Quantity | Value |
| --- | ---: |
| $k$ | 2682 |
| $q$ | 14400 |
| $N=2k$ | 5364 |
| Asymmetric pair | 1 |
| $j=5$ pairs | 4 |
| $j=6$ pairs | 37 |
| $j=7$ pairs | 80 |
| Total complete-intersection pieces | 122 |

The balanced contribution before multiplication by $k$ is exactly $2\,145\,612$. Adding the asymmetric $D^3$ coefficient $2kT-12$ gives $k^2/3=2\,397\,708$. The other coefficient is $2k-12T=4800=q/3$. This is a two-coefficient check, not a numerical period search.

The [Wolfram Language companion](../assets/wolfram/hc_r021_serre_bundle_exhibit.wl) recomputes these identities and includes self-checks. It was evaluated in a Wolfram kernel. The [standalone Python replay](https://github.com/grandchallenge/MATHSOLVE/blob/38b83b5eefc04acd50d5d6b892d13b0f172048f1/work_packages/HC_R021_P4_SERRE_BUNDLE_REPLAY.py) verifies 686 finite arithmetic instances. Neither replay asserts that an illustrative trace value instantiates a specified Jacobian, nor replaces the general geometric argument in [L018/L019](https://github.com/grandchallenge/MATHSOLVE/blob/38b83b5eefc04acd50d5d6b892d13b0f172048f1/work_packages/HC_R021_P4_SERRE_BUNDLE_CONSTRUCTION.md).

## Certification path and continuation graph

### Theorem-spine location: from eight tests to two

The six ordinary directions are block-symmetric first-order complex deformations that preserve both $D$ and $H$. We can do more than verify that their contractions with the characteristic class vanish. Extend the defining line bundles, extend the sections by ample cohomology vanishing, extend the relative regular sequences and their orientations, then extend the original Hartshorne–Serre bundle by the same Ext construction. This proves that the specific object extends in each of those six directions. Hence

$$
20\leq\mathrm{rank}(\mathrm{ob}_{i_*F})\leq22.
$$

The proof also distinguishes a nonsplit extension from an indecomposable bundle. If $F$ were a sum of two line bundles, their classes would be constrained by the six ordinary vanishings to be block scalar. The real-multiplication lattice and the index theorem force any such summands carrying effective nonempty divisors to be ample. Their common zero scheme would be connected by the Koszul sequence and cohomology vanishing. But our section has a disjoint union of nonempty curves as zero scheme. This rules out the decomposition. It does not rule out nonscalar nilpotent endomorphisms.

```text
HC-R021: algebraic Weil component on the chosen deformation family
  -> Markman source and nonzero Weil projection           imported
  -> L006/L007: 8 annihilator directions                 Solve
  -> L014/L015: exposed support / rank-one routes fail    Solve
  -> L016/L017: exact discriminant boundary               Solve
  -> L018/L019: actual rank-two bundle + 6 lifts           Solve
  -> two mixed characteristic classes                     OPEN
  -> simplicity / fixed marked-component correspondence   OPEN
  -> first-order rank 20                                  OPEN
  -> all-orders transport or an adequate alternative      OPEN
  -> algebraic Weil class on the target component         OPEN
```

The rank-two representative changes the search from an existence problem for numerical Chern data into a specific test of an actual sheaf. It is not yet the rank-20 representative.

## Claim boundary

### Support route and debt audit

For $E=i_*F$ with smooth divisor support and locally free $F$, the sheaf Ext groups occur in degrees zero and one. The remaining global Ext degree two can receive contributions from $H^2(Y,\mathrm{End}F)$ and $H^1(Y,\mathrm{End}F\otimes L)$, subject to the local-to-global differential. In particular local splitting does not establish global vanishing. The mixed directions include a bivector component; extending a curve through an ordinary commutative deformation is not a test of this deformation.

| Debt | Completion test |
| --- | --- |
| A3-MIX | Calculate both mixed characteristic classes on the oriented extension, including both global Ext filtration pieces; prove they are zero or exhibit a nonzero class |
| A3-SIMPLE | Determine $\mathrm{End}(E)$ or prove a substitute adequate for the relevant deformation theorem |
| A3-CM-MARK | Construct at the exact prescribed parameter or identify the marked polarized component after square scaling |
| A2 | Establish the all-orders stability needed for algebraicity transport after positive first-order evidence |
| G3/G6 | Retain the distinct weak equivariant semiregularity route and bind explicit family coverage |

## Trust quartet

**Proved:** internally proved under the stated classical and source hypotheses: L012–L019, including the restricted constructive result and six object-level lifts. Checked: exact finite arithmetic and protected review/readback. Open: two mixed obstructions, simplicity, marked-component correspondence, all-orders transport and the restricted and general Hodge conjectures. External verification: imported source and classical geometry theorems; independent evidence required for MATHCERT certification or external theorem promotion. No novelty or priority claim. The November 2026 [Bhattacharjee–Bhattacharya preprint](https://www.preprints.org/manuscript/202611.0672/v1) overlaps earlier local negative results and notes the remaining divisorial-bundle route. It is not certification of our proofs.

## Challenge ladder

| Stage | Exercise or research duty | Completion test |
| --- | --- | --- |
| Exercise | Compare the point class on $\mathbb P^1$ with the middle-degree question on a fourfold | Explain why a divisor theorem is not a codimension-two theorem |
| Exploration | Compute the trace of a commutator of finite matrices | Explain the exact contradiction over dual numbers when $c\ne0$ |
| Fixture | Expand $D^2H,DH^2$ using the two blocks; replay the 122-piece example | Both rational coefficients agree, not merely a single degree |
| Lemma candidate | Verify the normal determinant of an intersection of complementary divisors | Adjunction gives the required subcanonical condition |
| Open direction | Write the relative Koszul/Čech presentation of the oriented Serre extension | Identify the two mixed characteristic classes, and test their actual vanishing rather than their traces |
| Certification path | Package a precise claim and its dependencies for independent MATHCERT evidence when justified | No status promotion from CI or finite computations |

## First executable step

The mathematical input for the next step is the explicit family in L018/L019, not an unspecified vector bundle. The output must be an exact obstruction calculation, with the surviving or vanishing classes exhibited. Both zero classes would close the first-order rank test. A nonzero class would identify which geometric construction needs to change. Neither outcome alone closes the all-orders or fixed-family obligations.

## Bibliography and source audit

- [Current protected construction L018/L019](https://github.com/grandchallenge/MATHSOLVE/blob/38b83b5eefc04acd50d5d6b892d13b0f172048f1/work_packages/HC_R021_P4_SERRE_BUNDLE_CONSTRUCTION.md) and [exact arithmetic replay](https://github.com/grandchallenge/MATHSOLVE/blob/38b83b5eefc04acd50d5d6b892d13b0f172048f1/work_packages/HC_R021_P4_SERRE_BUNDLE_REPLAY.py).
- [Global partial-connection result L016/L017](https://github.com/grandchallenge/MATHSOLVE/blob/38b83b5eefc04acd50d5d6b892d13b0f172048f1/work_packages/HC_R021_P4_GLOBAL_PARTIAL_CONNECTION.md), [internal adjudication and source crosswalk](https://github.com/grandchallenge/MATHSOLVE/blob/38b83b5eefc04acd50d5d6b892d13b0f172048f1/work_packages/HC_R021_INTERNAL_ADJUDICATION_20261203.md).
- [Arbitrary-multiplicity local obstruction L014](https://github.com/grandchallenge/MATHSOLVE/blob/38b83b5eefc04acd50d5d6b892d13b0f172048f1/work_packages/HC_R021_P4_MULTIPLICITY_TRACE_OBSTRUCTION.md), [smooth-divisor defect obstruction L015](https://github.com/grandchallenge/MATHSOLVE/blob/38b83b5eefc04acd50d5d6b892d13b0f172048f1/work_packages/HC_R021_P4_DIVISOR_DEFECT_OBSTRUCTION.md).
- Eyal Markman, [Secant sheaves on abelian n-folds with real multiplication and Weil classes on abelian 2n-folds with complex multiplication, v1](https://arxiv.org/abs/2509.23079v1), historical source lock; [v2](https://arxiv.org/abs/2509.23079v2), concordance for Question 11.2.2 and Example 11.2.7, Lemma 11.2.8.
- E. Arrondo, *A home-made Hartshorne–Serre correspondence*, Rev. Mat. Complut. 20 (2007), 423–443; imported classical construction.
- [Selected theorem statement](https://github.com/grandchallenge/MATHSOLVE/blob/38b83b5eefc04acd50d5d6b892d13b0f172048f1/work_packages/HC_R021_CM4_EIGHTFOLD_CODIM2.md), [active theorem spine](https://github.com/grandchallenge/MATHSOLVE/blob/38b83b5eefc04acd50d5d6b892d13b0f172048f1/campaign_ledgers/HC-001/post_wp00_proof_obligation_dag.json), [current research handoff](https://github.com/grandchallenge/MATHSOLVE/blob/38b83b5eefc04acd50d5d6b892d13b0f172048f1/handoffs/HC-001/README.md), [live tracker](https://github.com/grandchallenge/MATH-PROGRAMME/issues/65#issuecomment-7406482338).

**Reader's next move:** take the exact L018/L019 oriented extension, follow the two mixed generators from L007 into the global Ext filtration, and compute their obstruction classes. The remaining gap is now a property of a specific constructed geometric object, not just of its cohomological shadow.
