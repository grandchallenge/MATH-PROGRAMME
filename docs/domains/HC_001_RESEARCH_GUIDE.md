---
hide:
  - navigation
---

# HC-001 Accessible Research Guide: from Hodge classes to deformable bundles

!!! info "Research surface authority"
    **LIVE:** [HC-001 tracker #65](https://github.com/grandchallenge/MATH-PROGRAMME/issues/65).  
    **AUTHORITY:** [Master plan](https://github.com/grandchallenge/MATH-PROGRAMME/blob/main/DOMAIN_03_HODGE_CONJECTURE_MASTER_PLAN.md); [protected post-WP00 theorem spine](https://github.com/grandchallenge/MATHSOLVE/blob/70259d9f58a60ef6f500e4298be7b392ba43f9a3/campaign_ledgers/HC-001/post_wp00_proof_obligation_dag.json).  
    **EXPOSITION:** this guide explains the admitted internal research and its limitations. It is not a certification or claim of a new Hodge case.

## 1. Status and reader orientation

| Question | Answer as of 11 December 2026 |
| --- | --- |
| General rational Hodge conjecture | Open |
| Restricted research target | HC-R021-A8-CM4-C2: Hodge-generic codimension-two classes in a specified degree-four CM/Weil abelian-eightfold deformation component |
| Strongest current result | An actual indecomposable rank-two bundle on a smooth divisor in the genus-four source; its secant Chern character is correct on a squareclass-preserving auxiliary ray, and six of eight ordinary/mixed obstruction directions vanish. L020 identifies nonsimplicity, L021 provides a rational isogeny bridge, and L022 isolates an object-specific mixed test and L023 evaluates it: rank 22 for the general-position Serre family. L024 constructs a different intrinsic monad; L025 proves the incident-residue obstruction for the stated split monad family. L026/L027 identify the coupled residue criterion. L028 realizes it on a split geometric control; L029 excludes a stable ambient-restriction mechanism under stated hypotheses. L030–L032 give a relational extension calculus, an actual intrinsic single-direction control on genuine RM with nonzero conormal boundary, and the two-level line-family obstruction. L033 forces the reverse morphisms into a trace radical, and L034 realizes the exact target character at the prescribed parameter using nonsplit simple graded constituents, but excludes every nonzero contracted Hamiltonian direction in that family. L035/L036 realize actual compatible nonzero radical maps, including at the exact target character, but prove that their common two-step factorization prevents simultaneous partial operators. L037/L038 reduce arbitrary ordered normal-line towers to an exact finite operator algebra and exclude two independent Hamiltonian directions at every depth. L039/L040 test genuinely non-scalar cotangent and tangent graded bundles; invariant generators and the exterior cup relation exclude the specified extensions, including arbitrary multiplicities in the cotangent–tangent orientation. L041 establishes a constant-rank paired Hamiltonian category; L042 excludes a concrete nonambient quotient-data modification; L043 realizes an actual simple nonsplit two-operator object with zero positive-degree Chern character. L044/L045 realize an actual simple paired object with nonzero second Chern character and the exact secant character on an irrational RM product comparison, not the fixed Jacobian; ordinary line-summand obstructions remain. L046–L048 conditionally exclude all two-level split-line extensions with the positive target discriminant, and derive an exact first-jet criterion for non-horizontal divisor elementary transforms. L049 realizes actual higher-rank quotient data with the full joint cup image on genuine RM; L050 proves the independent quotient-residue trace obstruction for that ambient syzygy family. L051 derives the joint residue annihilator law and stronger ambient syzygy exclusion; L052 realizes both necessary matrix cup equations for one direction on actual rank-four quotient data; L053 proves a generic geometric generator threshold for fixed extended quotient geometry. L054 constructs nonsplit common-annihilator geometry but excludes its joint generator pairing; L055 realizes both actual projective operators and the exact polar first jets on an intrinsic rank-two determinantal pencil with zero discriminant; L056 gives the full target fiber class, necessary Hodge index bound and an exact-character auxiliary-ray pencil. The two controls are distinct. L057–L059 identify the intrinsic relative-cohomology obstruction, exact global-lifting dual obstruction and determinant-preserving final jet map on a fixed pencil. L060 removes the remaining jet obstruction for sufficiently positive determinant presentations and evaluates the known exact-character family negatively at the global lifting stage. L061/L062 construct and evaluate a moving nonzero-Chern Bott pencil family with exactly one successful direction, and exclude simultaneous operators on the stated trivial-middle symplectic normal monads. L063/L064 construct and evaluate actual nonsplit flat symplectic middle families: independent RM extensions still couple endpoint cancellations, and an indecomposable three-coefficient middle kills the scalar endpoint pairing. L065 realizes both scalar endpoint classes on one nonflat middle; L066/L067 account for its curvature by exact nested reduction and uniformly exclude simultaneous operators throughout the specified self-adjoint parameter family. L068/L069 exclude all normalized Gauss pullbacks and all regular-boundary normal monads via full Atiyah line detection and jumping divisors. L070 realizes both complete endpoint matrices on actual nonflat cotangent-tangent geometry, and L071 excludes its full middle equation before derivative residuals. L072/L073 construct an actual nonzero-Chern normalized rank-two bundle with both operators on a new smooth quadratic support on the prescribed RM fourfold, outside Gauss descent. L074 proves exact full rank 12 for its own normal-cube character and six ordinary lifts. L075 supplies a negative normal-cube rank-three paired control. L076/L077 realize an actual exact auxiliary secant ray by weighted Clifford matrices; L078 gives rank 22 and L079 gives rank 18 for the rank-three control. L080–L083 construct nonsplit cross-Ext controls and the exact trace-free source defect, and exclude symmetric-shift RM-line-filtered ambient terms. The prescribed target and joint full compatibility remain open. |
| Support class | Internal Solve geometric proofs L012–L087, with exact finite arithmetic companions; not MATHCERT-certified |
| Not claimed | Both mixed vanishing relations, rank 20, integral marked-moduli identification, all-orders transport, or a new Hodge case |
| Foundation | Classical complex projective algebraic geometry, characteristic zero, rational cohomology; actual cycles and locally free sheaves |
| First executable step | Construct a different supported exact-character object with both trace-free source defects zero; use the fixed-rank simple ambient presentation as a diagnostic |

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

The protected proof supplies an explicit positive integer solution for every prescribed positive squareclass parameter $q_0$, with $k=6(T+q_0\ell^2)$ and $q=(6\ell)^2q_0$ for sufficiently large integer $\ell$. This preserves the abstract CM field. L021 below supplies the additional rational-isogeny comparison needed for the pointwise rational Hodge target, not an identification of integral marked moduli.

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

### A hidden line inside the rank-two bundle (L020)

A bundle can be indecomposable without having only scalar endomorphisms. Here the product of the small defining sections of the correction curves reveals exactly why. Write $s=5n_5+6n_6+7n_7$, and let $A=6H+sD$ denote the corresponding sum of small divisor classes, with actual line bundle $A_Y$ on $Y$. The product section $P$ vanishes on all of $Z$. It lifts through the Serre extension to an injective line-sheaf map

$$
\tau:M=L\otimes A_Y^{-1}\longrightarrow F.
$$

The class $S-2A$ is ample: its two real-multiplication weights are $k-2s-12a$ and $k-2s-12b$, both greater than $6T-30$. Thus $M$ has larger slope than $F$. This is not a direct-summand decomposition.

Wedge with $\tau$ defines a map $F\to A_Y$ that annihilates $\tau$. For every section $u$ of $L\otimes A_Y^{-2}$ the composition $F\to A_Y\xrightarrow{u}M\xrightarrow{\tau}F$ is a square-zero endomorphism. The composition of any two such maps is zero. In a generic fiber they have the form of the matrix with sole possibly nonzero entry in position $(1,2)$. This familiar nilpotent matrix clarifies why nonsimplicity does not imply decomposability.

Riemann–Roch on the ambient abelian fourfold gives the dimension of this subspace exactly:

$$
h^0(Y,L\otimes A_Y^{-2})
=\big[(k-2s)^2-12T(k-2s)+144\big]^2.
$$

In the preceding arithmetic witness $s=802$, $k-2s=1078$, and the bracket is $554236$. Its square is $307177543696$; adding the identity gives $\dim\mathrm{End}(F)\ge307177543697$. The number is a theoretical lower bound, not an enumerated matrix calculation or a measurement on a specified Jacobian. It warns against attempting a dense global Ext matrix. The bundle is not simple, but Markman's Question 11.2.2 does not require simplicity. A later deformation theorem that does require it would need a different object or a justified extension.

### Why square scaling is allowed for the rational target (L021)

For $q=m^2q_0$, $m>0$ integral, identify the two CM fields by $\sqrt{-q}=m\sqrt{-q_0}$. In the source description the two eigenspaces are graphs over $H^1(\hat X,\mathbb Q)$ after extension to $K$, with first coordinates $\pm\sqrt{-q}\,\theta(y)$, where $\theta$ is contraction with the original polarization. Multiplying the first summand of $H^1(X,\mathbb Q)\oplus H^1(\hat X,\mathbb Q)$ by $m$ maps both graphs at $q_0$ to their counterparts at $q$.

The rational linear map $R_m=\mathrm{diag}(mI,I)$ intertwines the two CM actions and rescales the split source bilinear form by $m$. Conjugating complex structures by $R_m$ preserves the eigenspace dimensions and positivity conditions defining the source period domain; it fixes the product base complex structure. Thus the corresponding components are related by pointwise isogenies. Rational cycle classes transfer under pullback and normalized pushforward, and the Weil and divisor-product subspaces are preserved. This removes the fixed-parameter mismatch for a future pointwise rational algebraicity theorem. It neither proves such a theorem nor constructs an integral marked-moduli identification or global algebraic family carrier.

### The two remaining tests, now on a concrete restriction map (L022)

Normalize $F_0=F\otimes L^{-1/2}$; the square root exists because $k$ is even. If a mixed direction vanishes, the corresponding Hamiltonian partial operator on $F_0$ has symbol $v:L^{-1}\to T_Y$. Its obstruction is the contraction of the Atiyah class by $v$. Pulling back along $M\otimes L^{-1/2}\to F_0$ and using the Serre sequence turns a necessary part of this condition into a small conceptual test.

Let $h_1,h_2\in H^1(Y,L)$ be the two contractions of $c_1(M\otimes L^{-1/2})$. Under the ambient connecting isomorphism to $H^2(X,\mathcal O_X)$ they are nonzero multiples of the independent block forms $y_1\wedge y_2$ and $y_3\wedge y_4$. Independence at this stage is not sufficient: the map induced by the actual product section $P$ may kill them. The relevant classes are

$$
P_*h_i\in
C=\mathrm{coker}\big[H^0(Y,L\otimes A_Y)
\longrightarrow H^0(Z,(L\otimes A_Y)|_Z)\big].
$$

The cokernel measures which sections on the curve union fail to extend to the whole divisor. For a Čech representative of $h_i$, solve the coboundary equation $\delta w_i=P h_i$ in $L\otimes A_Y$; ample vanishing makes this possible. Since $P$ vanishes on $Z$, the restriction $w_i|_Z$ is a global section and represents the required cokernel vector up to sign. The ambiguity in choosing $w_i$ is precisely the image of global sections. Thus this is a test of actual equations, not just Chern classes.

If the two vectors span a subspace of dimension $e$, then the characteristic obstruction rank is at least $20+e$. Rank two rules out this particular rank-20 object, rank one also excludes rank 20, and rank zero only passes this necessary test; the full mixed characteristic classes still need checking. L023 evaluates this test by a uniform geometric argument for the general-position family, rather than by constructing a large numerical matrix.

### The exact rank-22 obstruction (L023)

The small divisors $D_j=(a_j=0)$ on $Y$ can be chosen smooth, with smooth reduced pairwise intersection curves and no shared intersection-curve components on a small divisor. These simultaneous general-position conditions are possible in the very ample systems of L018. Choose the complementary sections $b_j$ so the correction curves $Z_j=(a_j=b_j=0)$ are smooth and pairwise disjoint. Set $D_P=(P=0)$, the reduced union of the small divisors.

The Cartier divisor sequence gives

$$
0\longrightarrow L\xrightarrow{P} I_Z(L\otimes A_Y)
\longrightarrow I_{Z/D_P}(L\otimes A_Y)|_{D_P}
\longrightarrow0.
$$

To prove injectivity on first cohomology, it is enough to lift every section of the last sheaf. Restrict such a section to $D_j$: it is $b_jt_j$ because it vanishes along $Z_j$. On the intersection curve $W_{jl}=D_j\cap D_l$ the restrictions must agree, so

$$
b_jt_j=b_lt_l.
$$

The two large sections have no common zero there, because the correction curves are disjoint. Thus $t_j$ is divisible by $b_l$ wherever the latter has zeros; if $b_l$ vanishes identically on a component, the equality forces $t_j=0$ there directly. The quotient is a section of class $A+A_j+A_l-S$. This class is antiample by the strict inequality $S-2A$ ample from L020. Its restriction to a projective curve has no nonzero sections. Consequently $t_j$ vanishes along every pairwise intersection. Distinct reduced intersection divisors force divisibility by their product, leaving a section of class $2A_j$ on $D_j$.

Since $H^1(Y,A_j)=0$, that remaining section lifts to a section $U_j$ on $Y$. Writing $P_j=\prod_{l\ne j}a_l$, the sum

$$
\sum_j b_jP_jU_j
$$

vanishes on every correction curve and agrees with the given section on every small divisor. Because the union is reduced, this is a global lift of the original section. Hence the connecting homomorphism is zero and $P_*$ is injective.

The two independent classes $h_1,h_2$ remain independent after multiplication. L022 now gives a lower bound of 22; L019 gives the upper bound of 22. Thus the actual characteristic obstruction rank is exactly 22, with precisely the six ordinary annihilator directions in its kernel. The general-position complementary disjoint complete-intersection construction cannot be a rank-20 solution. The proof does not exclude arbitrary degenerations with nonreduced small divisors, other smooth rank-two bundles, higher-rank representatives, alternative rays, or the separate equivariant route.

### A different mechanism: intrinsic symplectic monads (L024/L025)

Instead of encoding the correction in the intersections of many surfaces, a monad encodes a bundle in the kernel and image of maps between bundles. A complex with locally free middle cohomology can carry the required characteristic classes without presenting a distinguished correction curve.

An October 2026 [research manuscript on Serre-duality obstructions to monads](https://rstation.ai/problems/hodge_conjecture/papers/7), Theorem 2.1 and Corollaries 2.2, 4.1–4.2, proves an obstruction for positive split monads whose maps form a complex on the ambient abelian variety. Its Section 6 identifies the intrinsic normal-translation sections on a divisor as a different possibility. This is research evidence, not certification or a novelty claim.

Take the smooth divisor of class $S=kD$ and write $L=\mathcal O_Y(S)$. Define

$$
\begin{aligned}
k&=24\ell^2q_0, &q&=144\ell^2q_0=6k,\\
B&=(k/12-2T)D+6H,\\
C&=(S+B)/2,& M&=(S-B)/2.
\end{aligned}
$$

For $\ell^2q_0>T$, these are integral ample classes, and the relevant forward line bundles are very ample. Here $B$ is a line class, not the middle term. Form the symplectic complex

$$
\mathcal O_Y(-C)\xrightarrow{u}
\mathcal O_Y^{\oplus2}\oplus
\mathcal O_Y(M)\oplus\mathcal O_Y(-M)
\xrightarrow{u^tJ}\mathcal O_Y(C).
$$

The alternating pairing $J$ makes the composition zero. If the four entries of $u$ have no common zero, the middle cohomology is a locally free rank-two bundle $V$ with trivial determinant. The entries are sections in the line classes $C,C,S,B$. One is chosen intrinsically: the normal component $p$ of a translation vector field on the divisor. The connecting homomorphism for the restriction sequence sends it to the nonzero class $\lambda$ given by contraction of $S$ with the invariant vector. Thus $p$ is not an ambient section. The other three entries can be chosen generally to avoid its zero locus.

K-theory gives $c_2(V)=C^2-M^2=SB$. The preceding identities for the two RM blocks yield

$$
S^2B=S^3/12+(kq/3)H^3.
$$

Consequently $F=V\otimes L^{1/2}$ gives the target character $2k(D-qH^3/6)$. The six ordinary directions lift the polarized abelian deformation, the divisor, the translation field and the three ample ambient sections; the actual monad therefore lifts. Square scaling is covered by the rational isogeny bridge L021.

A worked arithmetic example at trace $t=3$, $T=47$, $q_0=1$ and $\ell=7$ gives $k=1176$, $q=7056$, $B=4D+6H$, $C=590D+3H$ and $M=586D-3H$. The protected arithmetic companion checks both coefficients exactly, across 686 parameter instances in total (including this one). The construction is not inferred from those finite checks.

**Why this different mechanism still fails.** A projector onto a line summand of a graded term of the monad need not commute with its maps. But multiplying it by a suitable class $\beta\in H^2(Y,\mathcal O_Y)$ can allow the projector to be completed to an actual degree-two endomorphism in the derived category. This produces a dual witness that pairs with the partial Atiyah class, the obstruction to a Hamiltonian partial connection. The completion works if the cup products with the connecting residues of all maps incident to the projector vanish, and the final degree-two Hom term has vanishing first cohomology. For the stated positive split rank-two family, the latter follows from $2C-S$ ample.

The key distinction is *incident* rather than global: an intrinsic map elsewhere in the complex does not necessarily prevent a witness on the chosen summand. A nontrivial middle line summand has only two incident maps, with classes $C+M$ and $C-M$. At most one can be the normal line $S$, so the span of its nonambient connecting residues has dimension at most one. Then a nonzero $\beta$ can annihilate those residues while still detecting at least one mixed direction. When the residue has nonzero projections into both real-multiplication blocks, two independent witnesses detect both mixed directions. The exact rank is 22 for the generic L024 monad, and at least 21 for any nonzero normal residue in that construction.

For the positive split rank-two RM monads of this form, including two potentially nontrivial middle line pairs, L025 rules out rank 20 under the stated ampleness hypotheses. The obstruction does not establish failure of nonsplit middle terms, other endpoint ranks, or other supports. Its silence is not a proof of mixed vanishing.

The new design principle is therefore to construct a genuinely intrinsic coupled complex, with partial connections built into the object, not merely replace the old curve arrangement by an enlarged split monad. A partial connection along one Hamiltonian direction is not evidence for the second. Both actual mixed classes and all six ordinary relations must be tested.

### A presentation-independent design test: Hamiltonian residues (L026/L027)

The failed Serre and split monad mechanisms suggest seeking a bundle directly from its two required Hamiltonian partial connections. The next result makes that requirement concrete, without assuming a particular presentation of the bundle.

Let $Y$ be the smooth ample divisor of class $S=kD$, $L=K_Y$, and let $A=\mathrm{End}_0(F)$ be the bundle of trace-free endomorphisms of the candidate $F$. The symbol of a differential operator is its derivative coefficient. Each Hamiltonian symbol $v_i:L^{-1}\to T_Y$ vanishes along a degeneracy scheme $C_i$. The finite Gauss map of $Y$ takes values in projective three-space and is defined by four normal derivatives. Each $C_i$ is the inverse image of a projective line, obtained by setting the two derivatives in one real-multiplication block equal to zero. The two schemes are disjoint, nonempty codimension-two complete intersections, even when not reduced.

At a zero of its symbol a partial differential operator becomes a zero-order endomorphism. Its trace-free value is a section of $A\otimes L$ on the corresponding degeneracy scheme. A global zero-order correction changes this section by the restriction of a global section on $Y$. The part of the residue that cannot be removed in this way lies in

$$
R_i=\mathrm{coker}\left[
H^0(Y,A\otimes L)\longrightarrow
H^0(C_i,(A\otimes L)|_{C_i})
\right].
$$

For example, if every section on the degeneracy scheme is a restriction of a global section, the quotient is zero. Even a nonzero section on the scheme then gives no nontrivial residue. The distinction is between having a local endomorphism value and having a value that cannot be extended globally.

**Why both residues are required.** The two-entry Koszul sequences identify the kernel of contraction by $v_i$, after factoring through the ideal of $C_i$, with the two ambient constant cotangent directions in the complementary RM block. If the projected trace-free Atiyah class were zero, that class would lift to the complementary constant block. Its trace square would then pair trivially with the polarization component in that block: three holomorphic factors in a two-dimensional plane wedge to zero.

But the required discriminant has positive pairings with both polarization components. With relative weights $a_H,b_H>0$ and $a_Hb_H=1$, the exact values are

$$
\begin{aligned}
\int_Y\Delta(F)i^*D_1&=r^2k^3+4rNq\,b_H,\\
\int_Y\Delta(F)i^*D_2&=r^2k^3+4rNq\,a_H.
\end{aligned}
$$

Thus both projected Atiyah classes are nonzero for every smooth-divisor bundle of the target character, independently of its presentation. Vanishing of a full mixed characteristic class forces the corresponding contraction to vanish, so the nonzero projected class must come from a nonzero residue in $R_i$ by the connecting exact sequence. Surjective restriction for either block rules out that mixed direction. This is not a claim that failure in both directions proves independence of the two full obstruction classes.

**How the residues couple.** The two Koszul resolutions of the degeneracy schemes combine into the exact sequence

$$
0\to L^{-1}\to\Omega_Y^1\to
I_{C_1}L\oplus I_{C_2}L\to0.
$$

Tensor with $A$ and take cohomology. The combined boundary is the difference of the two individual boundaries, because the two normal lines are identified modulo the diagonal conormal. Let $\kappa_i:R_i\to H^2(Y,A\otimes L^{-1})$ denote the resulting length-two boundary maps. Simultaneous mixed vanishing requires

$$
\rho_1\ne0,\quad \rho_2\ne0,\quad
\kappa_1(\rho_1)=\kappa_2(\rho_2).
$$

For a fixed coefficient bundle $A$, the simultaneous contracted-Atiyah kernel modulo the image of $H^1(Y,A\otimes L^{-1})$ is exactly the kernel of $\kappa_1-\kappa_2$ on $R_1\oplus R_2$. This is a linear computation on a fixed bundle. It is not a theorem realizing arbitrary compatible pairs by vector bundles or proving the full mixed characteristic classes vanish.

Two quick exclusions follow. First, if both $H^1(Y,A)$ and $H^1(Y,A\otimes L^2)$ vanish, the individual Koszul sequence and Serre duality force the projected Atiyah groups to vanish, contradicting the required character. Second, a bundle pulled back from projective three-space along the Gauss map (or an iterated extension of such pullbacks) has Chern classes polynomial in $c_1(L)$. Its pushed-forward discriminant is a multiple of $S^3$, missing the required independent $H^3$ component. This does not exclude modifications introducing additional nonproportional classes.

The word residue here refers to a precise coherent-cohomology quotient, not a topological localization along the curves. The [exact exterior-algebra fixture](https://github.com/grandchallenge/MATHSOLVE/blob/84ec82cbf40863c47938b53af373af81bf967cd8/work_packages/HC_R021_P4_HAMILTONIAN_RESIDUE_REPLAY.py) verifies the block pairings and complementary wedge identities. The argument uses the exact sequences on the compact divisor and makes no claim about a topological localization formula.

The new construction interface is therefore to realize a compatible nonzero residue pair in the actual Atiyah class of a bundle with the target character, then test its full mixed Ext obstructions and six ordinary directions. A compatible abstract pair alone does not construct the bundle.

### Realizing the coupled equation: a split geometric control (L028)

The coupled residue criterion is not merely formal. We can construct actual bundles satisfying it on a comparison fourfold whose two tangent planes are rational.

Take two principally polarized abelian surfaces $X_1,X_2$, let $X_0=X_1\times X_2$, and choose slope-stable rank-two bundles $G_j$ with trivial determinants and positive second Chern numbers $m_j$. The classical stable-bundle existence theorem on projective surfaces provides such bundles for sufficiently large $m_j$ (Huybrechts–Lehn, The Geometry of Moduli Spaces of Sheaves, Theorem 5.1.6). Stability and Serre duality on an abelian surface give $H^2(X_j,\mathrm{End}_0G_j)=0$: its dual group consists of trace-free endomorphisms, and stability says all endomorphisms are scalar.

Form the rank-four tensor product

$$
G=p_1^*G_1\otimes p_2^*G_2.
$$

Fix these bundles first and take a sufficiently ample smooth divisor $Y$ of even class $S=kD$ in $X_0$, where $D=D_1+D_2$ is the product polarization. The two ambient tangent planes now come from the two factors.

**The ambient-to-Hamiltonian bridge.** Let $A_X=\mathrm{End}_0G$, $A=A_X|Y$. A normal displacement section $n_t$ of $L$ on $Y$ has connecting image $t\lrcorner S$, up to a common sign, in $H^1(X,\mathcal O_X)$. Write the ambient trace-free Atiyah class in the invariant basis as $\sum_j x_j\otimes u_j$ with $u_j\in H^1(X,A_X)$. For the block bivector $t_a\wedge t_b$, the contracted class of the restricted bundle is

$$
c_i=n_{t_a}u_b|Y-n_{t_b}u_a|Y.
$$

In the restriction sequence for $A_X(S)$, its connecting image is, up to a common sign,

$$
\partial c_i=k(y_a\cup u_b-y_b\cup u_a).
$$

The right-hand side is the ordinary ambient Atiyah obstruction in the skew-block Kodaira–Spencer direction. If $H^1(X,A_X(S))=0$, the connecting map is injective, so these obstruction conditions are equivalent. This vanishing holds for sufficiently large $k$ once the ambient bundle is fixed. The tensor product's first block obstruction factors through $H^2(X_1,\mathrm{End}_0G_1)=0$; the second similarly. Hence both Hamiltonian partial connections exist on $G|Y$.

The six ordinary symmetric-block directions also lift the actual bundles, divisor and half-normal twist. But this is not yet a calculation of the two full mixed Ext classes of the divisor-supported object.

The rank-four tensor product satisfies

$$
c_2(G)=m_1 D_1^2+m_2 D_2^2.
$$

For the restriction, the discriminant pairings with the complementary block polarizations are $32km_1$ and $32km_2$, respectively, both strictly positive. Thus both Atiyah projections are nonzero by the same complementary-block argument as L026. Both corresponding residues are nonzero. Since the Atiyah class lifts from the ambient constant cotangent bundle, each Koszul boundary individually vanishes:

$$
\rho_1\ne0,\qquad\rho_2\ne0,\qquad
\kappa_1(\rho_1)=\kappa_2(\rho_2)=0.
$$

This is an actual geometric realization of the coupled residue equation. The common boundary is zero; the residue classes are not zero. It proves that the criterion admits nontrivial geometric solutions, but does not realize the exact secant character or establish full mixed vanishing, and the rational factor planes are not the irrational RM planes of the target.

For the target character an ambient determinant-trivial bundle of rank $r$ would have to satisfy

$$
S c_2(G)=rS^3/24+NqH^3/6,\qquad N=rk.
$$

The split control fixes its bundles first and then chooses $k$ large for the cohomology vanishing, so it makes no claim to that exact numerical relation.

### The irrational-plane obstruction (L029)

The target real-quadratic action divides the real tangent of the fourfold into two parallel four-real-dimensional blocks, each complex two-dimensional. Unlike the split comparison, neither block corresponds to a rational abelian factor. The nontrivial quadratic Galois automorphism exchanges them. A rational cohomology class entirely in one pure positive-degree exterior block must therefore be zero, since it would have to lie in both distinct blocks.

This is not merely a problem with drawing a product diagram. It has a strong consequence for stable ambient bundles. Suppose a bundle $G$ stable with respect to $D$ on the genuine RM source has rational first Chern class zero and

$$
c_2(G)\in\mathrm{span}_{\mathbb C}\{D_1^2,D_2^2\}.
$$

Donaldson–Uhlenbeck–Yau supplies the unitary Hermitian–Einstein connection. Its mean curvature and trace curvature vanish. In each local skew-Hermitian coefficient, the curvature is a real primitive form of type $(1,1)$, with Hermitian matrix $H$ of trace zero. Pairing its square with $D_1D_2$ retains exactly the cross-block determinants

$$
\sum_{a\in P_1,\ b\in P_2}
(H_{aa}H_{bb}-|H_{ab}|^2)
=-(\mathrm{tr}H_{11})^2-\sum_{a,b}|H_{ab}|^2.
$$

The sign in the Chern–Weil formula for trace-free unitary curvature reverses this negative sum. Hence the vanishing of $\int_X c_2(G)D_1D_2$ forces all mixed curvature and both individual block traces to vanish pointwise. Each remaining block has anti-self-dual curvature.

The holonomy argument then uses the actual irrational geometry. On the universal cover the mixed-zero curvature makes parallel transport around a rectangle formed by paths in the two different blocks flat. The connected slice holonomies commute. Their Lie algebra bundles descend to the torus because deck translations preserve the two blocks. The adjoint curvature on each such bundle lies entirely in its own block. Its second Chern class is rational and pure-block, so it vanishes by the Galois argument. The anti-self-dual energy identity then forces the adjoint curvature to vanish. Ambrose–Singer implies that the restricted holonomy algebra is abelian.

The remaining scalar curvature is eliminated using stability: the weight spaces for the compact torus closure of restricted holonomy are permuted transitively by full holonomy. Passing to a finite torus cover makes them actual parallel subbundles. Deck translations act trivially on rational cohomology, so their first Chern classes are all equal and sum to zero. Their scalar primitive curvature forms are harmonic, and their zero cohomology classes force them to be zero. The original connection is flat.

**Application to the eight relations.** For a determinant-trivial stable ambient bundle restricted and twisted by the half-normal line, assume additionally $H^2(X,A_X(-S))=0$. The six ordinary annihilators of the supported object would imply the six ambient ordinary annihilators: its line-supported factor lifts, and its global two-term resolution splits its degree-two self-Ext groups into the two divisor-cohomology terms. The displayed vanishing makes restriction of the ambient degree-two obstruction injective. The two mixed vanishings imply the two additional skew-block ambient annihilators by the connecting map, regardless of whether its converse holds.

Together these eight ordinary ambient directions include all elementary matrices within each block. A degree-four $(2,2)$ class killed by all of them must have both holomorphic and antiholomorphic indices in one block, so the common kernel is exactly the two pure block squares. The stable-bundle flatness theorem would now give $c_2(G)=0$, contradicting the required nonzero target discriminant.

Thus the stable ambient-restriction mechanism with the stated cohomology hypotheses cannot realize the target. Intrinsic bundles, ambient bundles outside those hypotheses, different support geometries, and Route G remain open. The positive split model and the ambient bridge are retained. A useful intrinsic design target is a pair of nonzero residues with a nonzero common Koszul boundary, because such an Atiyah class cannot lift from the ambient constant cotangent bundle. This is not a proven universal necessity.

The [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/41ea6fc2a370f59ecf5140b8d5c86fc9677f318f/work_packages/HC_R021_P4_AMBIENT_RESIDUE_REPLAY.py) checks the two-dimensional kernel in the 36-dimensional exterior space and the cross-block energy identities. These finite checks support, but do not substitute for, the geometric and holonomy proofs.

### Relational reconstruction on the genuine RM source (L030–L032)

The canonical research target has not changed. For every abelian variety in the specified Hodge-generic CM/Weil component, every rational codimension-two Hodge class must be represented by a rational algebraic cycle with precisely that class. A deformation criterion is an intermediate construction route, not a replacement for this quantifier.

The immediate change in method is to construct the relations defining a deformable object, rather than to construct an object with the correct numerical character and then hope its operators exist.

Consider a locally free extension

$$
0\to P\to V\to Q\to0
$$

with extension class $e\in H^1(Y,\mathrm{Hom}(Q,P))$. A smooth splitting presents this holomorphic bundle by a triangular Dolbeault operator whose upper entry is a representative of $e$. This is a relation between the two graded bundles, not merely their direct sum. A partial differential operator in a prescribed Hamiltonian direction $v_i$ can have a reverse component $b_i:P\to Q\otimes L$. The diagonal entries of its Dolbeault correction are determined by the compositions $eb_i$ and $b_ie$.

Let $h_{P,i},h_{Q,i}$ denote the contracted Atiyah classes of the two graded terms after subtracting the common scalar trace of the total bundle. The necessary composition equations are

$$
h_{P,i}+eb_i=0,\qquad h_{Q,i}-b_ie=0.
$$

They are cohomology equations in the two endomorphism bundles tensored by $L$. The lower error says exactly that $b_i$ must be holomorphic. Once the diagonal errors are canceled by smooth corrections, the remaining upper error is a closed form in $\mathrm{Hom}(Q,P)\otimes L$. It must be removable by an upper correction, for some choice of the lower map and diagonal corrections. In particular, if

$$
H^1(Y,\mathrm{Hom}(Q,P)\otimes L)=0,
$$

the displayed equations are sufficient for the actual projective partial operator. This follows by writing the Dolbeault differential of the correction matrix: its lower entry is the derivative of the reverse map, its diagonal entries are the two compositions, and its upper entry is the remaining correction. The criterion is independent of the chosen smooth splitting because it tests the actual trace-free Atiyah class. It does not give integrability or full mixed characteristic vanishing.

**A genuine intrinsic control.** Choose even $k$ and the actual half-normal line $M=L^{1/2}$. For an extension

$$
0\to M\to V_e\to M^{-1}\to0,
\qquad e\in H^1(Y,L),
$$

the determinant is trivial. The two line Atiyah contractions $h_i=v_i\lrcorner c_1(M)$ are independent: the restriction connecting isomorphism $H^1(Y,L)\simeq H^2(X,\mathcal O_X)$ sends them to nonzero multiples of the two distinct within-block exterior forms. Here the reverse map is a constant scalar and the upper group $H^1(Y,L^2)$ vanishes by Kodaira. Thus for nonzero $e$,

$$
v\lrcorner\mathrm{At}_0(V_e)=0
\quad\Longleftrightarrow\quad
h(v)\in\mathbb C e.
$$

Choosing $e=h_1$ constructs the actual determinant-preserving Hamiltonian partial operator in the first direction on the genuine irrational RM divisor. The second independent direction fails. Choosing $e=h_2$ reverses the roles. Unlike the split control, this construction is intrinsic even to first order in the normal direction.

To see this, let $2Y$ be the first infinitesimal neighbourhood and let $L_{(1)}$ denote the restriction of the ambient normal line to it. The sequence $0\to\mathcal O_Y\to L_{(1)}\to L\to0$ has connecting isomorphism

$$
\epsilon:H^1(Y,L)\to H^2(Y,\mathcal O_Y)
$$

by ambient ample and antiample cohomology vanishing. The upper triangular endomorphism filtration of $V_e$, tensored by $L^{-1}$, gives an injection $j:H^2(Y,\mathcal O_Y)\to H^2(Y,\mathrm{End}_0(V_e)\otimes L^{-1})$: the two successive quotient lines are $L^{-1}$ and $L^{-2}$, with vanishing first cohomology. Lift the triangular transition matrices of the extension to $2Y$. Their triple-overlap defect is precisely the upper-entry class $j(\epsilon(e))$, up to sign. Because the injection holds in the full trace-free endomorphism bundle, arbitrary corrections, not merely triangular corrections, cannot remove it.

The standard Atiyah–Illusie square-zero obstruction formula identifies this defect with the conormal boundary of the Atiyah class. In the diagrams of L026/L027 both projected Koszul boundaries equal that same conormal boundary. They are nonzero. For $e=h_1$, however, only the first projection comes from an actual residue; the second projection has nonzero contraction and is not in its residue connecting image. This is a realization of one side of the coupled nonzero-boundary requirement, not the simultaneous pair.

The six ordinary directions preserving the polarization lift the actual extension through the relative restriction isomorphism with the abelian variety's second structure-sheaf cohomology. But the supported, normalized control has character

$$
\mathrm{ch}(i_*(V_e\otimes M))
=\exp(S)-\exp(-S)=2S+S^3/3.
$$

This is not the required secant character; in particular the second Chern class of $V_e$ is negative in the normal-line square direction. The control establishes an intrinsic operator construction and an exact nonzero normal obstruction, not a solution of the target.

**Why multiplicities cannot fix this mechanism.** Take two ambient line types, restricted to $Y$, and form an extension of constant copies of one by constant copies of the other. Assume their rational first Chern class difference is block-scalar. Equal numerical types give zero discriminant, which misses the target. For a nonzero difference, its two RM weights are nonzero. Each corresponding line Atiyah contraction is nonzero and they are independent.

If a nonsplit extension exists, the abelian index theorem and the restriction sequence force its coefficient line, minus the normal class, either to have mixed index two or to be the actual trivial line. In the mixed case the reverse maps vanish by cohomology, so they cannot cancel the diagonal obstruction. In the exceptional case the coefficient line is the actual normal line $L$. Write $p,q_r$ for the dimensions of the two constant multiplicity spaces and $r=p+q_r$. The two equations become

$$
e b_i=-(q_r/r)h_i^{\mathrm{diff}}I_p,\qquad
b_i e=-(p/r)h_i^{\mathrm{diff}}I_{q_r}.
$$

Applying a linear functional of value one on the nonzero cohomological direction gives two nonzero scalar identity matrix products. Both multiplicity spaces must have the same dimension and the reverse map must be invertible. The original equation then forces $e$ to be the tensor of that one cohomological direction with an invertible matrix. The same extension cannot be proportional to two independent cohomological directions. In the exceptional case every successful one-direction extension is, after a constant basis change, a direct sum of the rank-two relation, up to a common line twist.

Thus L032 excludes the entire two-level block-scalar ambient line-type family, even with arbitrary multiplicity, not all higher-rank graded bundles or general filtrations. Increasing the number of identical line components is not a new relational construction.

The next executable construction problem is to choose actual higher-rank graded constituents $P,Q$ with target-compatible summed character, one common extension $e$, and two reverse maps $b_1,b_2$ satisfying the two diagonal systems and both upper residuals. Only after both projective partial operators exist do we test the actual residue pair, two full mixed characteristic classes, and six ordinary lifts. The [exact finite replay](https://github.com/grandchallenge/MATHSOLVE/blob/98f7932cbe8c240e9756585f5581978d8c5243d6/work_packages/HC_R021_P4_RELATIONAL_EXTENSION_REPLAY.py) checks the scalar and matrix composition identities and the control character, not the continuum lifting proof.

### The trace radical of reverse morphisms (L033/L034)

The relational formulation enables us to test the maps before searching for the extension. For any locally free extension of $Q$ by $P$, write $e$ for its extension class and $b_i:P\to Q\otimes L$ for the reverse maps of two Hamiltonian partial operators. Let $\ell_i=v_i\lrcorner c_1(L)$ be the two independent normal-line Atiyah contractions in $H^1(Y,L)$. The diagonal equations of L030 are necessary:

$$
h_{P,i}+eb_i=0,\qquad h_{Q,i}-b_ie=0.
$$

The Atiyah class is natural under holomorphic bundle maps. Applied to $b_j$, with the tensor rule for the target line twist and the same common scalar trace subtraction on both sides, this gives

$$
h_{Q,i}b_j-b_j h_{P,i}=-\ell_i b_j.
$$

Substitution yields $b_i e b_j+b_j e b_i=-\ell_i b_j$. Since the left-hand side is symmetric in the two directions, the extension class disappears from a necessary relation:

$$
\ell_1 b_2=\ell_2 b_1
\quad\text{in } H^1(Y,\mathrm{Hom}(P,Q)\otimes L^2).
$$

For any holomorphic return map $c:Q\otimes L\to P$, compose with $c$ and take the trace. The result is an equality in $H^1(Y,L)$ with scalar coefficients $\mathrm{tr}(cb_i)$, since global scalar functions on the connected projective divisor are constant. Independence of the two normal-line classes implies

$$
\mathrm{tr}(cb_1)=\mathrm{tr}(cb_2)=0
\qquad\text{for every } c.
$$

A small model clarifies the difference between an invisible relation and the absence of a relation. For the full algebra of square matrices, the trace pairing with matrix units detects every entry. In a subalgebra of upper triangular matrices, strictly upper triangular matrices can instead have zero trace when composed with every allowed return matrix. They are nonzero maps, but invisible to this pairing. The geometric trace radical consists of all maps invisible to the return maps that actually exist between the two bundles. It is not a claim that every such map is zero or has small generic rank.

Thus neither reverse map can be split-injective or split-surjective; no linear combination of the two can be invertible. For the special case $P=G\otimes M$, $Q=G\otimes M^{-1}$ with $M^2=L$, the two reverse maps lie in the global endomorphism algebra of $G$. If that algebra is semisimple, its trace pairing is nondegenerate: each matrix-algebra block acts with a positive multiplicity. Both reverse maps then vanish, whereas the difference of the two diagonal defects is the nonzero class $\ell_i I_G$. This proves an obstruction to the entire semisimple common-twist extension mechanism. More generally the global algebra's trace radical is its Jacobson radical, so a nonsemisimple common-twist mechanism would require radical morphisms. For two genuinely different graded objects, trace-invisible morphisms can exist even if each object separately has scalar endomorphisms.

**An exact geometric test at the prescribed parameter.** This obstruction is not restricted to numerical line-type examples. On the genuine real-multiplication source write $H=aD_1+bD_2$, $a+b=T$, $ab=1$, and order $a>b$. For a class $B=xD+yH$ the two-coefficient identity is

$$
-DB^2=\frac{A(B)D^3+J(B)H^3}{3},
\quad
A(B)=-3x^2-2Txy-y^2,\quad
J(B)=-2xy-Ty^2.
$$

For the prescribed positive integer $q$, choose an even integer $k$ with $k^2>(T^2-2T-7)q/4$ and an integer $s>k/4$. On the ambient fourfold choose the line types

$$
B_+=s[(T+1)D-2H],\qquad
B_-=2s[-(T-1)D+2H].
$$

Write $A_\pm=T^2\mp2T-7$. The two coefficient pairs are $(s^2 A_+,4s^2)$ and $(4s^2 A_-,-16s^2)$. Both line types have one positive and one negative real-multiplication weight; the five distinct types $0,\pm B_+,\pm B_-$ have mixed-sign pairwise differences.

On the smooth divisor of class $S=kD$, there are actual nonsplit bundles $G_\pm$ fitting into

$$
0\to\mathcal O_Y(B_\pm)\to G_\pm
\to\mathcal O_Y(-B_\pm)\to0.
$$

Indeed the abelian index theorem gives only degree-two cohomology for the two ambient lines $2B$ and $2B-S$. With weights $u,v$ of $B$, their dimensions are $(4uv)^2$ and $[(2u-k)(2v-k)]^2$, respectively. The latter is strictly larger: the product is more negative because $2(u+v)>k$. The restriction sequence therefore supplies a nonzero extension class in $H^1(Y,2B)$. Distinct line types have no morphisms between them, since mixed signs eliminate ambient global sections and the even index eliminates the relevant ambient first cohomology in the restriction sequence. Each chosen nonsplit extension is simple (its only endomorphisms are scalars), and there are no cross morphisms between the two simple bundles or the trivial line.

The rational weights

$$
w_-=\frac{k^2-A_+q/4}{4s^2(A_++A_-)},
\quad w_+=\frac{q}{4s^2}+4w_-,
\quad w_0=1-w_+-w_-
$$

are positive and solve both required coefficient equations. Clearing denominators with a common denominator $m$ gives actual positive integer multiplicities $m_i=mw_i$. Define

$$
G=G_+^{\oplus m_+}\oplus G_-^{\oplus m_-}
\oplus\mathcal O_Y^{\oplus 2m_0}.
$$

This bundle has trivial determinant and semisimple global endomorphism algebra. Its rank is $n=2m$. Take the two half-normal twists of $G$ as the graded constituents and any extension $V$ between them, then set $F=V\otimes M$ and $E=i_*F$. With $r=2n$ and $N=rk$, the Chern character is exactly

$$
\mathrm{ch}(E)=N(D-qH^3/6).
$$

For clarity, the weights give $-i_*\mathrm{ch}_2(G)=nS^3/6+nkqH^3/6$. Additivity gives $\mathrm{ch}_2(V)=2\mathrm{ch}_2(G)+nS^2/4$, and the half-normal GRR multiplier is $1+S^2/24+\cdots$. The odd-degree terms of $\mathrm{ch}(V)$ are zero in the relevant range. Substituting yields the displayed supported character, including the zero intervening degrees. No square scaling is required in this construction.

One exact arithmetic witness has $T=47$, $q=1$, $k=24$, $s=7$, and multiplicities $m_+=4600$, $m_-=49$, $m_0=858535$. Its rank is $3452736$. The large rank is a theoretical existence witness, not a recommended dense computation. The extension existence and character proof are uniform; the finite replay checks arithmetic and inequalities, not the existence of a particular Jacobian with explicit section equations.

The obstruction is stronger than failure of simultaneous partial connections. For any one nonzero symbol in the two-dimensional Hamiltonian space, the sum of the two diagonal equations would give $2h_G+eb-be=0$. On the block consisting of copies of $G_+$, the global reverse map is scalar on each simple constituent and a constant matrix on the multiplicity space. The partial trace over the multiplicity space kills the commutator, even when the extension class has off-diagonal components. It therefore forces the contracted Atiyah class of $G_+$ itself to vanish. This is impossible by the mixed-difference case of L032. Every extension of this common-twist family fails even the contracted test for a single nonzero symbol.

No six ordinary lifts or full characteristic obstruction rank have been proved for this family. The result excludes a specific genuine higher-rank mechanism at the exact character, not every intrinsic bundle or every nonsemisimple extension. The next geometric search must test the actual trace pairing and cup compatibility between genuinely distinct graded objects or objects with a nonzero radical before solving either extension composition system. Passing those tests is necessary, not sufficient.

### Compatible radical maps and the subquotient obstruction (L035/L036)

The trace radical from L033 is not an empty formal possibility. On the genuine RM divisor, choose the intrinsic rank-two bundle of L031, denoted here by $G_0$, with inner extension class $f=h_1$:

$$
0\to M\xrightarrow{j} G_0\xrightarrow{p_G}M^{-1}\to0,
\qquad M^2=L.
$$

Every section $s$ of $L$ gives an endomorphism $j s p_G$. It has square zero, and any two of these maps compose to zero because the quotient map kills the upper subline. Conversely every endomorphism preserves $M$ (there is no map from $M$ to $M^{-1}$), and its two diagonal scalars agree since the extension is nonsplit. The global endomorphism algebra therefore consists of scalars and a square-zero radical isomorphic as a vector space to $H^0(Y,L)$.

Take the outer graded objects $P=G_0\otimes M$, $Q=G_0\otimes M^{-1}$. Two independent sections of $L$ provide two genuine nonzero trace-invisible reverse maps, since $Q\otimes L=P$. Moreover the cup products $\ell_i b_j$ factor through $H^1(Y,L^2)=0$ by Kodaira. Thus these maps satisfy the L033 equation, with both sides zero. This is a positive geometric realization of compatible reverse maps, not yet a realization of partial differential operators.

**The remaining diagonal obstruction.** In a general two-level inner extension

$$
0\to M\otimes U\xrightarrow{j}G
\xrightarrow{p_G}M^{-1}\otimes W\to0,
$$

write $f\in H^1(Y,L)\otimes\mathrm{Hom}(W,U)$ for its extension class, with $p=\dim U$, $w=\dim W$, $n=p+w$. Use the same common half-normal outer twists. Suppose the reverse map annihilates the upper subbundle and has image inside it, so $b j=0$ and $p_G b=0$. Precompose the first L030 diagonal equation with the inclusion and postcompose the second with the quotient. The terms containing the outer extension then vanish. Atiyah naturality says the two remaining scalar line defects must vanish in the relevant Hom-bundle cohomology. Their coefficients, after common trace subtraction, are $\alpha=1-(p-w)/(2n)$ and $-\gamma=-1-(p-w)/(2n)$.

The two inner Hom exact sequences identify the possible cancellations with the connecting maps given by composition with $f$. Thus there must exist constant maps $C,D:U\to W$ with

$$
f C=\alpha\ell I_U,\qquad D f=\gamma\ell I_W,
$$

where $\ell$ is the normal-line contraction for the proposed symbol; an irrelevant convention sign is absorbed in $D$. Both scalars are nonzero. Apply a linear functional that sends $\ell$ to one. The resulting two identity products force the ranks of $U,W$ to agree and the maps to be invertible. Substituting back into the cohomology equation forces $f=\ell\otimes T$ for an invertible constant matrix $T$. The two independent normal-line classes $\ell_1,\ell_2$ cannot both be proportional to this same nonzero inner extension.

This is a restriction on the common factorization of the reverse maps, not on their mere existence. It excludes all outer extensions of the indicated form when both reverse maps are strictly upper triangular with respect to this one inner filtration. In particular it excludes the compatible-map control just constructed: the trace radical of $G_0$ consists entirely of such upper maps. A nilpotent map in a general bundle need not factor through one such two-step filtration, so this is not a universal obstruction to nilpotent reverse morphisms.

**Matching the exact character as well.** The obstruction persists even if the arithmetic is solved. Reuse the two mixed midpoint classes $B_+,B_-$ from L034, the coefficient identity for $-DB^2$, and $B_0=0$. Choose the positive weights instead to solve

$$
\sum_j w_j A(B_j)=7k^2/4,\qquad
\sum_j w_j J(B_j)=q,\qquad \sum_j w_j=1.
$$

Explicitly,

$$
w_-=\frac{7k^2/4-A_+q/4}{4s^2(A_++A_-)},
\quad w_+=\frac{q}{4s^2}+4w_-,
\quad w_0=1-w_+-w_-.
$$

The same bounds on $k,s,T$ guarantee positivity. Clear denominators by $m$, writing $m_j=mw_j$, and take the actual bundle

$$
G=\bigoplus_{j=+, -,0}
\left[G_0(B_j)\oplus G_0(-B_j)\right]^{\oplus m_j}.
$$

Here $G_0(B)$ means tensoring by the line bundle of class $B$. Pairing the opposite twists cancels odd Chern components, and with $n=4m$ we obtain trivial determinant and

$$
\mathrm{ch}_2(G)=2\sum_j m_j B_j^2+m S^2/2,
\qquad
-i_*\mathrm{ch}_2(G)=n S^3/6+nkq H^3/6.
$$

The common half-normal outer extension $V$ therefore yields the exact supported character after twisting and pushing forward, just as in L034:

$$
\mathrm{ch}(i_*(V\otimes M))=N(D-qH^3/6),
\qquad N=2nk.
$$

Unlike L034, this family has a nonsemisimple global endomorphism algebra. Distinct midpoint twists have no Hom between them: all their line-type differences remain mixed even after adding or subtracting $S$, because both absolute block weights of every distinct midpoint difference exceed $k$. The algebra is a product of matrix algebras over the scalar-plus-square-zero algebra of $G_0$. We can choose independent radical reverse maps, with zero cup products, on its blocks. But any simultaneous operators would have radical reverse maps by L033; these are block diagonal and strictly upper on the inner filtrations. Restrict the L030 diagonal equations to the zero-midpoint block. Off-diagonal outer extension components cannot help because the reverse maps are block diagonal. The trace normalization is zero and the inner extension there is a direct sum of copies of the fixed $f=h_1$. The subquotient test would force it to be proportional to both independent classes, a contradiction.

At $T=47,q=1,k=24,s=7$ the exact arithmetic gives $m=863184$, multiplicities $(6328,481,856375)$ and outer rank $6905472$. This large rank is a theoretical existence witness, not a recommended computational dimension. The proof is uniform in the parameters; the companion regression checks arithmetic, not the existence of a particular Jacobian. There is no claim of six ordinary lifts or a computed full obstruction rank for this family.

**Research consequence.** L035/L036 separate three levels: the correct character, compatible trace-invisible reverse maps, and actual simultaneous partial operators. The first two can now be realized together on the genuine RM geometry; the third fails for the particular common two-step mechanism. Seek distinct graded objects or a genuinely multi-level relation algebra where the reverse maps escape this common subquotient factorization. Check the actual diagonal equations and upper residuals, then the full mixed and ordinary characteristic classes. Do not simply enlarge the tested family.

### Relational depth and Lie-algebraic rigidity (L037/L038)

Increasing depth is a natural response to the common two-step factorization obstruction. We now test a whole class of arbitrarily deep geometric bundles at once. The relevant class consists of ordered locally free filtrations on the smooth divisor $Y$, whose graded pieces have the form

$$
R\otimes L^j\otimes W_j.
$$

Here $R$ is a common line twist, $L=K_Y$ is the normal line, $j$ runs over finitely many integers, and $W_j$ are constant multiplicity spaces. Larger powers occur as subbundles before smaller ones; gaps and arbitrary higher gluing are allowed. We do not assume the filtration splits holomorphically. The common line twist cancels from the trace-free Atiyah class.

Write $W=\bigoplus_j W_j$, $n=\dim W$, $\mu=\sum_j j\dim W_j/n$. The centered grading operator is $J|W_j=(j-\mu)I$. A smooth splitting of the filtration expresses the Dolbeault operator as its diagonal part plus a strictly upper form $A$. A degree $d$ component raises the grading by $d$ and has coefficient line $L^d$. Its adjacent component is closed because the degree-one integrability equation has no quadratic term. Thus the adjacent extension data are

$$
E\in H^1(Y,L)\otimes\mathrm{End}(W)_{+1}.
$$

These data are genuinely realizable by geometric bundles: choose closed adjacent representatives, and solve the higher Maurer–Cartan equations successively. At degree $d\ge2$, the obstruction is a closed form in degree-two cohomology of $L^d$, which vanishes by Kodaira since $K_Y=L$. The lower equations ensure closedness by associativity. The finite grading terminates the process, and GAGA converts the holomorphic bundle to an algebraic bundle on the projective divisor.

**Exact partial-operator criterion.** For a Hamiltonian symbol $v$ write $\ell=v\lrcorner c_1(L)$. In the smooth splitting the trace-free diagonal Atiyah defect is $\ell J$. The correction to a smooth partial operator is a zero-order endomorphism with twist $L$. Its negative grading components below degree minus one vanish: beginning at the lowest degree, they are holomorphic sections of antiample lines, because every term involving $A$ raises the grading. The degree minus one component is instead a constant lowering matrix $b$, since its coefficient line is trivial.

The degree-zero equation is exactly

$$
[E,b]=-\ell\otimes J.
$$

Conversely, if this equality holds, solve the diagonal Dolbeault correction. Remove any common trace by a scalar correction. The remaining error is closed for the full Dolbeault operator. At the lowest remaining positive degree $d$ it is therefore closed under the diagonal Dolbeault operator. Its coefficient line is $L^{d+1}$ and its first cohomology vanishes by Kodaira. Kill this error and proceed until the finite grading ends. Thus the displayed finite-dimensional equation is both necessary and sufficient for an actual projective partial connection on this class of bundles. There is no replacement of a geometric obstruction by a numerical Chern-class test. Neither integrability nor full mixed characteristic vanishing is asserted.

**The two-direction obstruction.** Suppose both independent normal-line classes $\ell_1,\ell_2$ admit such operators. Extend them to a basis $\ell_a$ of $H^1(Y,L)$ and expand $E=\sum_a\ell_a\otimes E_a$. Comparing coefficients gives

$$
[J,E_a]=E_a,\qquad [J,b_i]=-b_i,
\qquad [E_a,b_i]=-\delta_{ai}J.
$$

If $J\ne0$, the first direction produces a representation of the classical Lie algebra of two-by-two trace-free matrices. Set $H=2J$, $X=E_1$, $Y_0=-2b_1$. Then

$$
[H,X]=2X,\qquad [H,Y_0]=-2Y_0,\qquad [X,Y_0]=H.
$$

The second raising matrix would satisfy $[H,E_2]=2E_2$ and $[Y_0,E_2]=0$. Think of the finite collection of graded matrix spaces as a ladder of weights: raising moves upward, lowering downward. In a finite representation a vector with positive weight cannot be the bottom of a nonzero ladder.

For completeness, on the matrix space put $x=[X,-]$, $y=[Y_0,-]$, $h=[H,-]$. If $hu=2u$ and $yu=0$, induction using $[y,x]=-h$ gives

$$
yx^m u=-m(m+1)x^{m-1}u.
$$

Since raising strictly increases the grading on a finite matrix space, it is nilpotent. If $u$ were nonzero, take the first positive exponent $m$ with $x^m u=0$. The formula contradicts the nonzero previous iterate. Apply this to $u=E_2$: then $E_2=0$, and the second cancellation equation forces $J=0$, contrary to the assumed nontrivial grading. We did not assume that the two raising matrices or the two lowering matrices commute.

Consequently an ordered normal-line tower with two distinct occupied grades can never admit both projective partial operators. For a single nonzero symbol the same proof shows that all extension coefficients transverse to its class vanish, and the remaining adjacent operator algebra is a finite representation of the same Lie algebra.

**A positive geometric control at arbitrary depth.** Take the intrinsic rank-two bundle of L031 with $M^2=L$, whose chosen extension class yields a genuine determinant-preserving operator for one symbol. Its symmetric power $\mathrm{Sym}^d G$ inherits an actual partial operator by the Leibniz rule and has graded lines

$$
M^d,M^{d-2},\ldots,M^{-d}.
$$

These are normal-line powers with a common shift. Every positive integer $d$ therefore supplies a geometric one-direction tower of depth $d+1$ on the genuine RM divisor. The new theorem excludes the second independent direction for every such tower. This is not just a failure of one sampled choice of extension matrices.

The discriminant of a single tower is also determined by its grading:

$$
\Delta(V)=-n\sum_j(\dim W_j)(j-\mu)^2c_1(L)^2.
$$

A nontrivial tower has negative discriminant in the normal direction, whereas the required pushed-forward discriminant has positive pairings and an independent correction component. Direct sums with distinct midpoint twists could adjust the character, but any direct sum containing a nontrivial tower still fails the simultaneous projective operator test. Indeed inclusion and projection induce the individual contracted Atiyah classes, and subtracting each summand's own trace preserves the vanishing implication.

**Boundary and next step.** The result covers arbitrary finite ordered normal-line towers with split constant-multiplicity graded pieces, not arbitrary filtrations with non-normal steps, unipotent extensions within one grade, or genuinely higher-rank graded bundles. The next mechanism must use graded objects whose Atiyah defects are not simply scalar multiples of a common normal class, or change the support or complex. The actual two mixed characteristic classes and six ordinary relations remain open. The [exact matrix replay](https://github.com/grandchallenge/MATHSOLVE/blob/eccee64ee1ee1529d1f3c35f20bf7e0a22556b0a/work_packages/HC_R021_P4_NORMAL_TOWER_REPLAY.py) checks 12 irreducible and five reducible representations, including the absence of transverse raising vectors killed by lowering. It supports but does not replace the finite-dimensional proof or the geometric argument.

### Non-scalar cotangent coupling and exterior rigidity (L039/L040)

The next geometric mechanism is not another normal-line tower. Write $K=\Omega_Y^1$ for the rank-three cotangent bundle (the canonical line remains $L=K_Y$). Its dual is $T_Y$. The conormal exact sequence on the smooth ample divisor is

$$
0\to L^{-1}\xrightarrow{n}U\otimes\mathcal O_Y
\xrightarrow{p}K\to0,
$$

where $U$ is the four-dimensional space of invariant ambient one-forms, with basis $x_j$, and $n=\sum_j x_j n_j$ for normal sections $n_j$. Smoothness says that the four sections have no common zero. The associated Gauss map to projective three-space is finite and surjective, as in L026. Let $W=H^1(X,\mathcal O_X)=H^1(Y,\mathcal O_Y)$. In the basis $y_j$ given by the normal connecting images of the $n_j$, the normal restriction sequence identifies $H^1(Y,L)$ with $\Lambda^2 W$ and sends $n_j\cup w$ to $y_j\wedge w$, with a common sign absorbed in the convention. The two Hamiltonian normal classes are nonzero multiples of the two within-block exterior forms; rescale the symbols to normalize them. Kodaira and Serre duality give vanishing intermediate cohomology of negative normal powers. It follows that $H^1(Y,K)=U\otimes W$ and that both $H^0(Y,KL^{-1})$ and $H^1(Y,KL^{-1})$ vanish.

**The invariant-generator obstruction.** Twist the conormal sequence by $L$. Its long exact sequence identifies the kernel of the map $U\otimes H^1(L)\to H^1(KL)$ with the image of

$$
w\longmapsto\sum_j x_j\otimes(y_j\wedge w).
$$

If $w\ne0$, this tensor defines a rank-three map from $U^*$ to $\Lambda^2 W$ (the map $y\mapsto y\wedge w$ has one-dimensional kernel). Thus the image contains no nonzero pure tensor $x\otimes\eta$, which would have rank one.

Atiyah naturality says that the Atiyah class of $K$ precomposed with the invariant generator map $p$ is zero, since its source is trivial. If the contracted trace-free class of $K$ were zero, its ordinary contracted class would be $(\ell/3)I$ because $\det K=L$. Precomposing with any nonzero invariant generator then forces the pure tensor $x\otimes\ell$ to vanish in $H^1(KL)$, a contradiction. Hence even one nonzero Hamiltonian contraction fails for $K$, its dual and their line twists. This is not a discriminant calculation. The result also persists under actual associated representations nontrivial on the trace-free matrix algebra, since the differential of such a representation admits an equivariant left inverse by the trace pairing.

**Can an extension with a trivial quotient absorb the defect?** There are actual nonsplit extensions of the trivial line by $K$; their extension space is $H^1(K)=U\otimes W$ of dimension 16. L030 would require a reverse map $b:K\to L$. The Koszul complex of the nowhere-zero normal sections gives the entire space of such maps as constant alternating matrices $A$: on invariant generators they take the form $b p_j=\sum_l A_{jl} n_l$. The exact sequence computing these first syzygies has terms $L^{-2}$, four copies of $L^{-1}$ and six copies of the trivial line; the negative intermediate cohomology vanishing ensures there are no additional global syzygies.

Write $e=\sum_i x_i\otimes u_i$ for the extension, $z_j=\sum_l A_{jl}y_l$, and $\eta=\ell/4$. The rank-four trace normalization and Atiyah naturality reduce the first diagonal equation, after precomposition with every invariant generator, to the existence of $w_j\in W$ such that

$$
z_j\wedge u_i-\delta_{ij}\eta=y_i\wedge w_j.
$$

An alternating matrix of rank zero or two has a constant kernel vector, which would force a forbidden pure tensor to vanish. At rank four take the alternating normal basis $z_1=y_2,z_2=-y_1,z_3=y_4,z_4=-y_3$. The off-diagonal equations, wedged with $y_i$ and using the two indices in the other pair, imply $u_i=\lambda_i y_i$. For fixed $j$, the two indices in the other pair then give equal corresponding scalars and $w_j=-\lambda_i z_j$. The diagonal equation makes $\eta$ proportional to $y_j\wedge z_j$. The first and third choices of $j$ give two independent exterior lines, forcing $\eta=0$. This contradicts the nonzero Hamiltonian symbol. Thus every extension in this rank-four family fails even one direction before testing the second diagonal equation or the upper error. Its discriminant is also the wrong one, namely $5c_1(L)^2$.

**A genuinely non-scalar cotangent–tangent pair.** Now let the subbundle be $P=K\otimes A$ and the quotient $Q=T_Y\otimes B$, with nonzero constant multiplicity spaces $A,B$. Such nonsplit extensions genuinely exist: tensoring the conormal sequence with $K$ shows that $H^1(K\otimes K)$ contains four copies of $H^1(K)$, because $H^1(KL^{-1})=0$. Even at unit multiplicities this gives at least 64 dimensions of extension data. The reverse maps are quite different from scalar lowering matrices. Adjunction identifies $T_Y\otimes L$ with $\Lambda^2 K$. The exterior conormal sequence is

$$
0\to KL^{-1}\to\Lambda^2 U\otimes\mathcal O_Y
\to\Lambda^2 K\to0.
$$

Its global sections identify $H^0(\Lambda^2 K)$ with $\Lambda^2 U$. Consequently every reverse map from $K$ to $\Lambda^2 K$, precomposed with $p$, is represented by a constant linear map $F:U\to\Lambda^2 U$. For it to descend it must satisfy $F(x)\in x\wedge U$ for every normal line in the Gauss image, hence for every $x$ by surjectivity. Write $F(x_j)=a_j\wedge x_j$ in a basis. The same condition on $x_i+x_j$ forces the coefficients of $a_i,a_j$ outside positions $i,j$ to agree. Their common coefficients define a single $a\in U$, and $F(x)=a\wedge x$. Conversely this wedge map always descends. Therefore the entire reverse-map space is exterior multiplication by invariant one-forms, entrywise in the multiplicity matrices.

**The new rigidity is exterior, not scalar.** Twist the exterior sequence by $L$. Its long exact sequence says that the kernel of $\Lambda^2 U\otimes H^1(L)\to H^1(\Lambda^2 K\otimes L)$ is the image of $H^1(K)=U\otimes W$ by

$$
\Phi(u)=\sum_i (x_i\wedge-)\otimes(y_i\wedge-)(u).
$$

Write $u=\sum_q u_q\otimes y_q$. The coefficient on the antiholomorphic pair $y_p\wedge y_q$ is $x_p\wedge u_q-x_q\wedge u_p$. If all mixed-block coefficients vanish, wedge each such equation with $x_p$. The two choices of $q$ in the complementary block force $u_p$ to belong to the intersection of two distinct planes containing $x_p$, hence $u_p=\lambda_p x_p$. Substitution gives $\lambda_p+\lambda_q=0$ for every mixed pair. Thus the only possible data are $u_1=t x_1,u_2=t x_2,u_3=-t x_3,u_4=-t x_4$. Their image is

$$
2t\left[
(x_1\wedge x_2)\otimes(y_1\wedge y_2)
-(x_3\wedge x_4)\otimes(y_3\wedge y_4)
\right].
$$

The compatibility equation of L033 for the two reverse maps, precomposed with each invariant generator, would require

$$
(a_2\wedge x_j)\otimes(y_1\wedge y_2)
-(a_1\wedge x_j)\otimes(y_3\wedge y_4)=\Phi(u^{(j)}).
$$

For $j$ in the second block, the first wedge factor cannot be a nonzero multiple of $x_1\wedge x_2$. For $j$ in the first block the second wedge factor cannot be a nonzero multiple of $x_3\wedge x_4$. Therefore the scalar $t$ is zero for every generator. This forces both $a_i$ to vanish, since they wedge to zero with every basis vector. Each multiplicity matrix coefficient obeys the same proof. With both reverse maps zero, the diagonal Atiyah equations would require the trace-free cotangent contraction to vanish, already excluded by the invariant-generator test.

This is a theorem for every extension with this ordered cotangent–tangent pair, not just one extension or one rank. It does not prove exclusion of the reverse orientation or arbitrary higher-rank graded objects. These particular extensions also have pure normal-square discriminant, not the exact secant character. No simultaneous partial operators, full mixed characteristic rank or six ordinary lifts are asserted for them. The [exact exterior replay](https://github.com/grandchallenge/MATHSOLVE/blob/b1cb378d6464e7d54d7a2fd2094d2049e6710a4c/work_packages/HC_R021_P4_COTANGENT_COUPLING_REPLAY.py) checks the three alternating normal forms, the mixed-projection rank 15 out of 16 and the joint wedge system rank 72 out of 72. The continuum geometric proof is independent of the finite checks.

The meaningful next construction must introduce graded constituents with non-ambient section or cohomology data, not just additional functors of the same Gauss conormal sequence. Intrinsic modifications with interacting subvarieties, or a genuinely different support or complex yielding a coherent sheaf, remain possible. Test the actual reverse-map compatibility kernel and both composition systems with upper residuals; then require the exact character and all eight characteristic relations. Passing a necessary test does not itself construct the desired operators.

### Intrinsic modifications and the Hamiltonian category (L041–L043)

The question is now which geometric objects and morphisms can coexist with both Hamiltonian operators. This is not just a search over extension presentations. The two prescribed symbols have no common proper invariant algebraic support, and this gives a categorical structure on the bundles carrying actual pairs of operators.

**No common invariant support (L041).** Weak Lefschetz identifies the first cotangent cohomology of the divisor with the ambient $(1,1)$ classes. In paired bases, write a class $B=\sum_j x_j\otimes B_j$, with $B_j$ in the space $W$ of antiholomorphic one-forms. The normal connecting formula identifies the contraction by the direction for block indices $a,b$, up to a common nonzero factor and sign, with

$$
y_a\wedge B_b-y_b\wedge B_a\in\Lambda^2W\simeq H^1(Y,L).
$$

If both contractions vanish, comparison of the mixed-block coefficients kills both off-diagonal blocks, and comparison of the pure-block coefficients kills each diagonal block trace. The polarization degree of a divisor class is a nonzero normalization times the total trace (multiply its ambient lift by $kD^3$). Hence a line carrying both actual partial operators has degree zero. By taking determinants the same holds for every bundle with such a pair. This is not an assertion that its entire rational first Chern class vanishes.

If a nonzero effective divisor were invariant, its ideal line would inherit both operators by restricting the derivations, and the dual divisor line would have degree zero. Effectiveness contradicts this. A common invariant curve must be contained in one of the disjoint degeneracy curves, because away from them the two symbols are independent. The other, nowhere-zero direction would force its tangent into a single real-quadratic eigenspace. Pairing the rational curve class with the polarization component of the complementary plane gives zero. The two components are obtained by spectral projectors over the real quadratic field and are exchanged by its Galois automorphism. Rationality forces the other pairing to be zero too, contradicting positive degree. Points cannot be invariant since there is no common zero. Thus no nonempty proper algebraic support is invariant. The argument applies to reduced components: a derivation preserving an ideal preserves its radical in characteristic zero by the iterated Leibniz rule (differentiate $f^m$ exactly $m$ times and reduce modulo the radical), and localization at minimal primes preserves the resulting tangency.

Define the paired-operator category to consist of bundles $G$ with two actual differential operators $\nabla_i:G\to G\otimes L$ with symbols $v_i$ and the Leibniz rule, and morphisms commuting with both. In local bases a horizontal morphism has matrix $M$ satisfying $\delta_i M=C_i M-M B_i$. Differentiating any minor gives a sum of minors of the same size by row and column multilinearity. Thus all rank-drop loci are invariant under both directions. They must be empty or the whole divisor; every horizontal morphism has constant rank.

Its kernel, image and cokernel are bundles, with induced operators. The usual tensor and dual rules therefore give a rigid abelian symmetric tensor category with scalar endomorphisms of its unit. Evaluation at any point is exact and faithful: a horizontal map vanishing at one point has rank zero everywhere. It is a neutral Tannakian category in the sense of [Deligne–Milne](https://www.jmilne.org/math/xnotes/tc.html). This means its objects can be described as representations of an affine group scheme determined by the tensor automorphisms of evaluation. No flatness, ordinary fundamental-group identification, or reductivity is asserted.

In particular the mixed annihilators of a target object would make its endomorphism bundle an actual paired-operator object by L016. Every object has finite length, because strict subobjects decrease rank. The endomorphism bundle has nonzero second Chern character equal to minus the target discriminant. Additivity along the composition series therefore requires a simple paired-operator constituent with nonzero second Chern character. If every rational divisor class is block-scalar, then a rank-one paired-operator object has rational first Chern class zero, so that constituent must have rank at least two. This last rank restriction is conditional, unlike the nonzero-character simple-constituent necessity.

**Non-horizontal elementary modifications (L042).** Constant rank rules out horizontal modifications along proper supports, not arbitrary modifications. A kernel of an inclusion between equal-rank bundles whose quotient has nonempty support of codimension at least two cannot itself be locally free: the determinant section would have a nonempty zero set without a divisor. This does not rule out locally free extensions with ideal-sheaf quotients. Divisor elementary transformations can be locally free. Let $j:Z\hookrightarrow Y$ be a smooth connected ample divisor of class $B$, and take a quotient bundle $Q$ on $Z$ of rank $d$ given by a surjection from the trivial bundle of rank $r$. The kernel $V$ is locally free and has determinant class $-dB$. Locally one can put the quotient into coordinate form, so duality gives

$$
0\to\mathcal O_Y^r\to V^*
\to j_*(Q^*\otimes\mathcal O_Z(B))\to0.
$$

If $V$ admits a projective partial operator for $v$, the ordinary contracted Atiyah class of its dual is $(d/r)h_B I$, where $h_B=v\lrcorner c_1(\mathcal O_Y(B))\in H^1(L)$. Naturality for the $r$ global generators in the dual sequence implies that their images of $h_B$ vanish in $H^1(V^*\otimes L)$. By exactness the boundary from

$$
H^0(Z,Q^*\otimes\mathcal O_Z(B)\otimes L|_Z)
$$

must contain the entire subspace $h_B\otimes\mathbb C^r$ of $H^1(L)^r$. If the two contracted divisor classes are independent, the same boundary must contain their joint tensor span of dimension $2r$. More generally for span dimension $t$ the source dimension must be at least $tr$. This is a necessary test of actual projective partial operators without assuming the inclusion is horizontal. Passing the dimension test alone does not establish inclusion of the subspace or vanishing of the remaining Atiyah defect.

An actual nonambient quotient-data example illustrates the distinction. Choose a sufficiently large multiple $B=mH|_Y$ of the other principal polarization, and a smooth connected divisor $Z$ of this class. Set $Q=\mathcal O_Z(B)\otimes L|_Z$. Three general global sections generate this line on the surface $Z$: vanishing of all three at a point imposes three conditions on the tuple, whereas the point varies in dimension two. We can require at least one section not to extend to $Y$. Indeed the sequence

$$
0\to L\to\mathcal O_Y(B)\otimes L\to j_*Q\to0
$$

gives a connecting surjection onto the six-dimensional $H^1(L)$ by Kodaira vanishing of the middle first cohomology. Both generating and nonextendability are nonempty open conditions. This produces actual nonambient quotient data and a rank-three locally free modification. Yet the correction source above is $H^0(Z,\mathcal O_Z)$, of dimension one. The contracted classes of $B$ are independent since the two RM weights of $H$ are strictly positive. Even one nonzero direction would require dimension at least three. Every such modification fails. Its discriminant, for quotient line and rank $r$, is $(r+1)B^2+2rBc_1(L)$ by divisor GRR. No exact target character or ordinary lifts are claimed. The obstruction does not cover all non-horizontal modifications.

**A positive two-operator construction (L043).** The category need not be restricted to scalar one-direction cancellation mechanisms. Take an actual nonsplit unipotent extension on the abelian fourfold,

$$
0\to\mathcal O_X\to G_X\to\mathcal O_X\to0.
$$

Choose a nonzero class in $H^1(X,\mathcal O_X)$. Hodge decomposition lifts it to a complex period character, whose upper triangular unipotent monodromy gives the holomorphic extension with a determinant-preserving flat connection. Restriction to $Y$ remains nonsplit by Lefschetz. The lower component of the trace-free endomorphism bundle of $G_X$ maps onto the trivial line; its kernel has two trivial graded line terms (upper and trace-free diagonal). After twisting by $\mathcal O_X(S)$, first cohomology of the kernel vanishes by ample vanishing. Hence a section of $\mathcal O_X(S)$ not proportional to the defining equation of $Y$ lifts to a twisted trace-free endomorphism whose lower component is nonzero on $Y$. Such a section exists by taking $k\ge2$.

Let $G=G_X|_Y$, let $D_i$ be the two contractions of its flat connection, and let $C$ be that restricted twisted endomorphism. Define

$$
\nabla_1=D_1,\qquad \nabla_2=D_2+C.
$$

These are two actual determinant-preserving partial operators on the same nonsplit bundle. They do not preserve any common line subbundle. In fact any horizontal line has degree zero by L041. A degree-zero line mapping nontrivially to the trivial quotient would map isomorphically (a nonzero section cannot have an effective zero divisor of degree zero), splitting the extension. Otherwise it maps isomorphically to the canonical upper line. But the nonzero lower component of $C$ ensures that the second operator does not preserve that line. Therefore $G$ with the pair is simple in the paired-operator category. Simplicity here refers to the simultaneous operator relations, not to the ordinary endomorphism ring of the underlying bundle.

This realizes an actual nonsplit two-operator object on the genuine RM divisor, with a single common geometry and irreducible paired-operator action. It is not the target: its positive-degree Chern character vanishes, and its actual Atiyah class and both residue classes are zero because the underlying bundle carries a flat connection. Merely obtaining both operators, or even a simple object for them, does not produce the nonzero characteristic data. The next meaningful construction must produce a simple paired-operator object with nonzero second Chern character, for example by making a non-horizontal modification with the full viable boundary image and then solving the actual operator equations. Alternative geometry and Route G remain open. The [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/59d82dfa88bad9ae97b8786415c748e3ecea48a2/work_packages/HC_R021_P4_HAMILTONIAN_CATEGORY_REPLAY.py) checks the line-contraction kernel, minor identities, modification discriminant and tensor-span dimensions; it does not replace the continuum proofs.

### Primitive RM geometry and an exact-character simple paired control (L044/L045)

The preceding objective is achievable on a special comparison fourfold with irrational RM eigenspaces, using additional algebraic divisor classes. The distinction from the prescribed genus-four Jacobian is essential: this is a positive comparison construction, not a new Hodge case or a transfer of the target to another moduli component.

**The geometric resource.** The exact line-contraction formula of L041 is also sufficient for the two actual line partial operators: the first Chern coefficient matrix must be block diagonal and trace zero within each RM block. A nonzero rational algebraic divisor class $B$ satisfying these conditions is primitive against the polarization on the threefold. The Hodge index theorem gives a strictly negative pairing of its square with the polarization, so the line has nonzero second Chern character and is a simple paired object. This is not an ordinary flat connection on the line. On a source whose rational divisor classes are all block-scalar, this mechanism is unavailable.

Choose a complex elliptic curve $E$ and the comparison $X_0=E^2_+\times E^2_-$. Let $P=P_+\otimes P_-$ be its product principal line and $D=c_1(P)$; each factor line is a product of two degree-one lines. The signs label the rational product factors, not the RM eigenspaces. Use the symmetric integral matrix and automorphism

$$
F=\begin{pmatrix}2&1\\1&1\end{pmatrix},
\qquad f=\mathrm{diag}(F,F).
$$

Its polynomial is $z^2-3z+1$. Each eigenplane has complex dimension two, and neither is rational in the period lattice. Let $\lambda>1$ be the larger eigenvalue, $a=\lambda^{-4}$, $b=\lambda^4$. Then $H=(f^{-2})^*D=aD_1+bD_2$ with $ab=1$ and $a+b=47$. This is the relative secant normalization used earlier, now on the comparison. The Galois-conjugate spectral projectors and positivity used in L041 still apply; irrationality does not require the ambient abelian variety to be simple.

Take the actual lines

$$
M_0=P_+\otimes P_-^{-1},\qquad
M_1=(f^{-1})^*M_0,
\qquad B_i=c_1(M_i).
$$

In each RM plane $B_0$ has diagonal entries $(1,-1)$. For $B_1$ they are $(\sqrt a,-\sqrt a)$ and $(\sqrt b,-\sqrt b)$ in the two planes. Thus both are trace zero and furnish actual line operator pairs. The square of a primitive diagonal block is minus its squared weight times the polarization block square. The product of two distinct primitive blocks is killed on multiplication by either corresponding polarization block. Consequently, as full rational cohomology classes rather than individual intersection numbers,

$$
DB_0^2=-D^3/3,\qquad DB_1^2=-H^3/3.
$$

This is the extra within-block geometry unavailable to the earlier scalar line constructions.

**The exact character.** Fix any positive integer $q$. Lagrange's four-square theorem gives integers $m_j$, for four indices $j$, with $\sum_jm_j^2=4q$. Take even $k$ sufficiently large and a smooth connected divisor of class $S=kD$; its canonical line is $L=P^k|_Y$. Form the direct sum $V$ of sixteen actual lines

$$
M_{j,s,t}=(M_0^{k/2}\otimes M_1^{s m_j})^t|_Y,
\qquad s,t\in\{1,-1\}.
$$

When $q$ is a square, use a single index with $m^2=q$ to get rank four instead. Tensor and dual rules provide actual determinant-preserving pairs $D_i$ on these sums. Opposite $t$ cancels all odd Chern components, while opposite $s$ cancels the cross term. With $r$ the rank, we get

$$
\mathrm{ch}_2(V)=rk^2B_0^2|_Y/8+rqB_1^2|_Y/2,
$$

and the two cohomology identities give

$$
i_*\mathrm{ch}_2(V)=-rS^3/24-rkqH^3/6.
$$

The half-normal twist has the even GRR multiplier $2\sinh(S/2)/S=1+S^2/24+\cdots$. Thus for $N=rk$ the supported sheaf has exactly the required numerical form

$$
\mathrm{ch}(i_*(V\otimes L^{1/2}))=N(D-qH^3/6).
$$

There is no square scaling of the prescribed integer parameter. Both contracted trace-free Atiyah classes vanish by the actual operator pairs; the induced pair also exists on the endomorphism bundle. The positive target discriminant pairings of L026 force both actual residues to be nonzero. Their Koszul boundaries agree by L027, and are individually zero since the bundle and its Atiyah class lift from the ambient fourfold. This is an actual compatible nonzero residue pair, not an assertion that the two full mixed characteristic classes vanish.

**Simplicity in the paired-operator category.** The underlying bundle is an ordinary split sum of degree-zero lines. A holomorphic degree-zero subbundle must be a direct summand: put zero-slope Hermitian–Einstein metrics on the lines, and use the degree formula for a subbundle, in which the degree is minus the squared norm of its second fundamental form. Equality gives an orthogonal holomorphic splitting. Nonisomorphic degree-zero lines have no nonzero Hom, since an effective nonzero zero divisor would have positive degree. Hence such subbundles consist of constant subspaces of the isotypic multiplicity spaces. The base line operators agree on repeated types and preserve all such subspaces.

We can change the actual pair without changing its characteristic classes. At a chosen point $y$, connect the labelled summands by bidirectional edges between all distinct vertices with equal $t$, and between $(j,s,t)$ and $(j,-s,-t)$. This graph is connected. Each equal-sign edge has twisted Hom line obtained by restriction of $P^k\otimes M_1^e$ for one of finitely many exponents $e$ independent of $k$; these are globally generated for large $k$. Across the other edges the line is $P^k\otimes M_0^{\pm k}=P_\pm^{2k}$, globally generated because its elliptic factors have degree at least two. Hence the edges correspond to actual twisted bundle morphisms nonzero at $y$.

Choose a trace-zero diagonal correction $A$ with distinct eigenvalues at $y$, by multiplying a constant matrix by a section of $L$ nonzero there. Choose a trace-free off-diagonal correction $C$ with sections that are nonzero at $y$ on every directed edge and zero elsewhere. Define

$$
\nabla_1=D_1+A,\qquad \nabla_2=D_2+C.
$$

Any horizontal subobject is locally free by L041 and has degree zero. The base operators preserve it, so its fiber at $y$ would be invariant under both corrections. The diagonal correction forces a coordinate subset, and the connected off-diagonal graph forces a nonempty invariant subset to contain all vertices. Thus there is no proper nonzero horizontal subobject. The pair is simple in the paired-operator category, with nonzero second Chern character and exact supported secant character. This does not make the underlying bundle simple as a holomorphic bundle.

**The remaining obstruction.** The comparison is a product with decomposable principal polarization, not the fixed Jacobian. The additional rational primitive divisor classes are not supplied on the fixed source. If that source has only block-scalar divisor classes, the line mechanism fails there. The parameter isogeny bridge L021 does not identify this comparison with the prescribed source.

Even on the comparison the full characteristic action on the supported sheaf respects its underlying line-supported direct summands, regardless of the choice of operators. L017 says that six ordinary symmetric-block annihilators on such a summand would force its normalized divisor class to be block-scalar. Each normalized class here is nonzero and trace zero within the blocks, so this is impossible. At least one ordinary relation fails. Paired simplicity has not removed the underlying direct-summand obstruction; neither full mixed vanishing nor exact rank of the full obstruction is claimed.

The [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/97d6dc5707edc7d3f7a32f20997429dc28dd1e48/work_packages/HC_R021_P4_PRIMITIVE_RM_REPLAY.py) checks both degree-six identities on all sixteen exterior entries and 256 integral-parameter and sixteen square-parameter character/connectivity fixtures. The continuum construction is proved separately. The new objective is to replace the comparison's extra primitive line classes with genuinely higher-rank characteristic geometry on the prescribed Jacobian, retaining actual paired operators and the exact character while removing the ordinary direct-summand obstruction. Alternative support and Route G remain open.

### Cancellation sectors and the elementary-transform first-jet test (L046–L048)

The previous comparison uses extra primitive divisor classes. Here we consider the genuine quadratic RM geometry with the **additional hypothesis** that its rational Néron–Severi classes are all block-scalar, as happens when the Rosati-symmetric rational endomorphism space is exactly the real quadratic field. This hypothesis must be verified for an individual source; real multiplication alone does not imply it. The first-jet criterion below is independent of that hypothesis.

**An exact selection rule (L046).** Weak Lefschetz and the exponential sequence identify the Picard groups of the fourfold and its smooth ample divisor. Let $T$ be an arbitrary line on the divisor, viewed also as its unique ambient lift. For nonzero rational block-scalar classes the two weights are Galois conjugates, so neither weight can vanish without the other vanishing. The abelian index theorem puts the cohomology of a nondegenerate line in degree zero, two or four, since each weight occurs twice. Nontrivial numerically trivial lines are acyclic. In particular, every nontrivial ambient line and its inverse have vanishing first cohomology.

In a two-level extension, a diagonal correction between two line constituents needs both an extension class in $H^1(Y,T)$ and a reverse map in $H^0(Y,L\otimes T^{-1})$. For nontrivial $T$, the reverse-map section extends to the ambient fourfold by the vanishing just established. The ambient line of class $S-c_1(T)$ is then effective, so it is either ample (nonzero block-scalar weight) or actually trivial. In the ample case $T(-S)$ is antiample and the restriction sequence forces $H^1(Y,T)=0$. In the trivial case $T=L$. Hence

$$
H^1(Y,T)\ne0,\quad H^0(Y,L\otimes T^{-1})\ne0
\quad\Longrightarrow\quad T\simeq\mathcal O_Y\ \text{or}\ T\simeq L.
$$

Both exceptions have nonzero factors. For $T=\mathcal O_Y$, the cup product into $H^1(Y,L)$ is wedge multiplication of the extension class in $W=H^1(X,\mathcal O_X)$ by the normal connecting image of the section of $L$. For $T=L$ the reverse map is constant. The selection rule involves actual line isomorphism types, including Picard-zero twists.

**Trace each cancellation sector (L047).** Consider any locally free extension of $Q$ by $P$ with both $P,Q$ finite sums of arbitrary lines. There is no common pair of line types, ordering, semistability or restriction on the extension class. Write $c_j$ for the constituent first Chern classes and $\bar c$ for their mean, with $r$ constituents. Partition the labelled list into sectors of $\mathrm{Pic}(Y)/\langle L\rangle$: two constituents belong to one sector exactly when they differ by an integral power of the normal line.

The diagonal equations from L030 are $h_P+eb=0$ and $h_Q-be=0$. Taking traces over a sector cancels every product of the extension and reverse map, since L046 forces both factors of a nonzero product to lie within that sector. Cross-sector extension entries may exist but contribute no diagonal products. Thus for every sector $C$ and a nonzero symbol $v$ we obtain

$$
h_v\left(\sum_{j\in C}c_j-|C|\bar c\right)=0.
$$

Here $h_v$ is contraction with the symbol. It is injective on rational block-scalar classes even for a single pure symbol: a vanishing weight forces its Galois conjugate to vanish. For a mixture of the two symbols the exterior block classes are independent. Therefore each sector has mean $\bar c$. All its constituents differ by multiples of $S$, and consequently every numerical deviation is $c_j-\bar c=t_jS$ for rational $t_j$ summing to zero. Additivity gives

$$
\Delta(V)=c_1(V)^2-2r\mathrm{ch}_2(V)
=-r\sum_j(c_j-\bar c)^2
=-r\left(\sum_jt_j^2\right)S^2|_Y.
$$

The discriminant has nonpositive polarization degree, contrary to the strictly positive target discriminant of L015. This excludes all two-level extensions between arbitrary split line sums in the block-scalar regime, even if only one nonzero contracted symbol is required. It is not an exclusion of general filtrations with nonsplit graded bundles or arbitrary multi-level extensions.

**An exact operator test for non-horizontal elementary modifications (L048).** Let $Z$ be a smooth effective divisor in $Y$ of class $B$, and take an actual surjection $q:\mathcal O_Z^r\to Q$ with $Q$ locally free of rank $d$, where $0<d<r$. Its elementary transform $V=\ker(\mathcal O_Y^r\to j_*Q)$ is locally free. The quotient and inclusion need not be horizontal. Off $Z$, trivialize by the original free bundle. A projective partial operator with prescribed symbol has a unique trace-free correction $C$ to the derivation $\delta$ in this frame, with at most a simple pole along $Z$. Thus $C$ is a global section of $\mathrm{End}_0(\mathcal O_Y^r)\otimes L(B)$, interpreted meromorphically.

Locally let $z$ be the equation of $Z$, and choose an invertible frame matrix $g$ adapted to the quotient and kernel on $Z$. In the new frame the coefficient is $C'=g^{-1}Cg+g^{-1}\delta(g)$. The modified bundle has frame $gP$, where

$$
P=\mathrm{diag}(z I_d,I_{r-d}).
$$

Its coefficient is $P^{-1}C'P+P^{-1}\delta(P)$. The diagonal blocks acquire the pole $\delta(z)/z$ on the quotient block and the scalar trace subtraction $d\delta(z)/(rz)$. The upper-right block becomes $C'_{12}/z$, and the lower-left becomes $zC'_{21}$. With $R=z C'$, regularity of the trace-free coefficient is equivalent to

$$
\begin{aligned}
R_{11}&=-(1-d/r)\delta(z) I_d\pmod z,\\
R_{22}&=(d/r)\delta(z) I_{r-d}\pmod z,\\
R_{12}&=0\pmod {z^2}.
\end{aligned}
$$

The lower-left block is unrestricted. Conversely, these conditions make the trace-free coefficient regular in each modified frame, so the meromorphic projective operator extends. Every regular projective operator produces such a polar coefficient by the inverse frame change, with at most a simple pole. This is a necessary and sufficient finite affine-linear test in the global section space, involving the divisor and its first infinitesimal neighborhood. For both symbols one solves two such systems on the same actual quotient geometry. No commutation or integrability is imposed.

In particular, the residue acts by the prescribed scalar on the kernel and quotient. With $\sigma_v=\delta(z)|_Z$, subtracting the kernel scalar gives a twisted map $s:Q\to\mathcal O_Z^r\otimes L(B)$ satisfying $qs=-\sigma_v I_Q$. But that condition alone is not sufficient: it must lift globally and the upper-right first jet must also vanish. A residue can look correct while the transformed operator still has a pole.

**The full boundary image, not just its dimension.** Suppose $Q=R_0(B)|_Z$ for an actual bundle $R_0$ on $Y$, with $H^1(Y,R_0^*\otimes L(-B))=0$, which holds for fixed $R_0$ and sufficiently positive $B$ by Serre duality and vanishing. The quotient generators $q_j$ have connecting classes $e_j\in H^1(Y,R_0)$ in the restriction sequence. The dual modified bundle embeds in $\mathcal O_Y(B)^r$, with quotient $Q^*\otimes\mathcal O_Z(B)$. Every section of $R_0^*\otimes L|_Z$ extends to $Y$. Multiplying its lift by local lifts of the quotient generators identifies the entire generator boundary of L042 with the image of

$$
\Psi:H^0(Y,R_0^*\otimes L)\to H^1(Y,L)^r,\qquad
s\mapsto(s\cup e_j)_j.
$$

For a projective operator, the image must contain the entire tensor span of the contracted divisor class with the generator space. For simultaneous symbols it must contain both tensor spans. Only after this necessary test passes should one solve the exact polar first-jet systems. Surjectivity of the quotient generators must be checked independently.

For a fixed extended quotient line $R_0=T$, sufficiently positive $B$, and rank $r\ge3$, the block-scalar hypothesis rules out even one nonzero symbol. If $T$ is neither exceptional line, L046 makes the cup image zero. If $T=L$, its domain is one-dimensional. If $T=\mathcal O_Y$, the image is $(e_j\wedge w)_j$ for a common $w\in W$. A nonzero mixture of the two pure contracted block classes is nondecomposable, so it cannot be a wedge of two one-forms. For a pure symbol, every $e_j$ must be nonzero in its two-plane to hit the whole required tensor span. Inputs yielding only pure-block output must then lie in that two-plane, so the image has dimension at most two, not $r$. This is a full image obstruction, even when there are many sections of the correction line. Actual nonextendable quotient generators exist in the trivial exceptional case: the restriction sequence gives a surjective connecting map, and generation by a general tuple of at least three sections on a surface and nonextendability are intersecting nonempty open conditions.

The [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/3e87b9adb8717842977a6d54c1c463545add98fd/work_packages/HC_R021_P4_CANCELLATION_SECTORS_REPLAY.py) checks index arithmetic, exterior images, shared-input rank bounds and local lattice block identities. The geometric proofs are separate. The next construction should use genuine higher-rank extended or intrinsic quotient geometry, verify its joint boundary image and solve both first-jet systems, then test exact character and all eight characteristic classes. No fixed-source target has yet been constructed.

### Higher-rank joint cup realization and quotient-residue trace (L049/L050)

The generator boundary test from L048 is achievable by actual higher-rank quotient data on the genuine RM divisor, without assuming block-scalar Néron–Severi classes. But the quotient itself must also receive the prescribed residue, and this supplies another obstruction. The following construction assumes the divisor class $S=kD$ is sufficiently positive. Set $L=K_Y$, and use the paired bases in which $H^1(Y,L)=\Lambda^2 W$, with $W=H^1(X,\mathcal O_X)$ and the independent normal classes $\ell_1=y_1\wedge y_2$, $\ell_2=y_3\wedge y_4$.

**Actual quotient with full joint image (L049).** Choose a surjective two-by-six matrix of ambient sections of $\mathcal O_X(S)$. Such a matrix exists for large $k$: evaluations are arbitrary by global generation, and rank drop has codimension five, exceeding the dimension four of the ambient variety. Restrict its kernel sequence to $Y$:

$$
0\to R_0\xrightarrow{i}\mathcal O_Y^6
\xrightarrow{A}L^{\oplus2}\to0.
$$

The bundle $R_0$ has rank four. Because the entries extend to the ambient variety, their normal connecting images are zero. The induced map on first cohomology from $W^6$ to $H^1(L)^2$ vanishes by the normal cup formula. Therefore $H^1(R_0)\to W^6$ is surjective.

Choose six classes $e_j\in H^1(R_0)$ whose images $E_j$ are the columns of a block-diagonal matrix with three identical blocks

$$
\begin{pmatrix}y_1&y_2\\y_3&y_4\end{pmatrix}.
$$

An extendable correction row $s:R_0\to L$ comes from six sections of $L$ on the trivial bundle; their normal connecting images are arbitrary elements of $W$. On each consecutive pair of rows choose those images to be $a y_1+b y_2$ and $c y_3+d y_4$. The cup values on the corresponding two columns are, up to a common sign,

$$
b\ell_1+d\ell_2,\qquad -a\ell_1-c\ell_2.
$$

All four coefficients are independently selectable, and the three blocks are independent. Thus the full required twelve-dimensional span of the two pure classes tensored with the six-dimensional generator space lies in the image of the joint cup map, already using extendable correction rows.

For sufficiently positive $B$ proportional to $D|_Y$, choose a smooth connected divisor $Z$ and set $Q=R_0(B)|_Z$. Serre vanishing makes the connecting map from sections of $Q$ onto $H^1(R_0)$ surjective. The tuples of six sections with the specified connecting classes form an affine space. Because $R_0(B)$ is globally generated, varying the tuple by global lifts gives arbitrary evaluations at any point of $Z$. The rank-drop condition has codimension three, greater than the dimension two of the surface. Hence a generating tuple with the specified classes exists. Its elementary transform $V$ is an actual bundle of rank six. The section-extension hypothesis of L048 holds for sufficiently large $B$ by Serre duality and vanishing. Thus the actual generator boundary of this transform contains the full joint tensor span. Its discriminant is

$$
\Delta(V)=40B^2-24BS|_Y,
$$

which has positive polarization degree for large $B$, but is not the required independent secant character.

**The independent quotient condition (L050).** For the more general sequence with kernel $R_0$ of rank $d=n-m$, source $\mathcal O_Y^n$, and target $L^{\oplus m}$, keep the same assumptions on ambient sections and section extension. Let $r>d$ be the number of quotient generators. Suppose a projective partial operator exists. Its polar residue has the form

$$
\rho=(d/r)\sigma I_r+s q,\qquad
q s=-\sigma I_Q.
$$

Here $q$ is the quotient map and $\sigma$ is the normal displacement of $Z$ along the symbol. Each component of $s$ extends to a map $s_j:R_0\to L$ by the assumed vanishing. Write $h\in H^1(L)$ for the connecting image of $\sigma$, the contracted divisor class up to the common normal sign. Taking the boundary of the globally liftable residue gives one matrix equation; taking the boundary of the quotient identity gives another:

$$
s_j\cup e_k=-(d/r)h\delta_{jk},
\qquad
\sum_j e_j s_j=-hI_{R_0}.
$$

The first equation alone does not enforce the second. Tracing them on the original generator and quotient spaces gives the same scalar, so the obstruction is not a direct trace contradiction there.

Dualize the kernel sequence and twist by $L$:

$$
0\to\mathcal O_Y^m\to L^{\oplus n}
\to R_0^*\otimes L\to0.
$$

Its map from $H^1(\mathcal O_Y)^m$ to $H^1(L)^n$ is zero by the ambient section hypothesis. Thus the next map is injective. Let $\xi_j\in W^m$ be the connecting class of a correction row $s_j$; this measures its failure to extend across the trivial bundle of rank $n$. Push the quotient equation along $i$ on the output and apply the connecting map of the dual sequence. The right side lifts through $L^{\oplus n}$ and has zero boundary. The left side gives

$$
\sum_j E_j\wedge\xi_j=0.
$$

For each component of $\xi_j$, multiply this equation by the normal connecting image of any extendable row and sum over the $n$ entries. Exterior associativity gives $\sum_j(s\cup e_j)\wedge\xi_j=0$ for all extendable rows. If those rows supply the full joint tensor span, one can isolate either $\ell_1$ or $\ell_2$ in each single column. Therefore $\ell_1\wedge\xi_j=\ell_2\wedge\xi_j=0$. The two exterior multiplication kernels in $W$ are complementary planes, so every $\xi_j$ vanishes.

All corrections now extend over $\mathcal O_Y^n$. Write $a$ for the matrix of extended rows and $E$ for the matrix of connecting columns. The first residue equation becomes $aE=-(d/r)hI_r$. The second, pushed along $i$ and using the cohomology injection above, becomes $Ea=-hI_n$. Cyclicity of trace for a degree-zero and a degree-one factor implies

$$
-dh=\mathrm{tr}(aE)=\mathrm{tr}(Ea)=-nh.
$$

For $m>0$ and $h\ne0$ this is impossible. The mismatch comes from the larger ambient generator rank after the intrinsic correction boundaries have been forced to vanish.

This excludes the actual L049 transform for every nonzero Hamiltonian symbol, because the contracted class of a positive multiple of $D$ is nonzero. It also excludes all such ambient kernel sequences under the stated full-image-by-extendable-rows assumption. It is an obstruction at the globally liftable residue stage, so there is no need to test the first jet of an impossible residue. It does not exclude arbitrary intrinsic higher-rank quotient geometry.

The [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/c41bc357649ef490ddcd0f15452dd80af06c0d44/work_packages/HC_R021_P4_HIGHER_RANK_CUP_REPLAY.py) verifies the joint image and exterior boundary kernel at even matrix sizes from two to twelve, together with the trace mismatch and discriminant calculation. The geometric existence and obstruction arguments are independent of these finite checks. The next target is to satisfy both matrix residue equations without forcing the correction rows to extend through a larger trivial object; then test the first jets, exact character and all eight characteristic relations on the same geometry.

### Joint residue annihilation and the generic geometric generator threshold (L051–L053)

The matrix equations of L050 constrain the extension and correction morphisms themselves. A second, independent obstruction comes from the pointwise geometry of their combined image. Neither obstruction requires the earlier block-scalar Néron–Severi assumption.

**A common annihilator law (L051).** Fix an actual bundle $R$ of rank $d$ on $Y$, a quotient $q:\mathcal O_Z^r\to R(B)|_Z$ with $r>d$, and a sufficiently positive modification class $B$, so the correction rows extend to $Y$. Write $c=d/r$. The generator classes form a common column matrix $e$ in first cohomology of $R$; the two matrices $s_i$ consist of actual maps from $R$ to the canonical line $L$. Let $h_i$ denote the normal boundary of the displacement $\sigma_i$ of $Z$ along the two symbols. For $B$ proportional to $D$, the $h_i$ are nonzero multiples of the complementary exterior classes $\ell_1,\ell_2$.

The residue equations are

$$
s_i e=-c h_i I_r,\qquad e s_i=-h_i I_R.
$$

Associativity of $(e s_i)e=e(s_i e)$ gives $(1+c)h_i\cup e=0$: the degree-one scalar $h_i$ anticommutes with the degree-one factor $e$. For a degree-zero correction row there is no such sign. Associativity of $s_j(e s_i)=(s_j e)s_i$ gives $h_i s_j=c h_j s_i$. Since $0<c<1$, the same-index relation and the swapped-index relation yield

$$
h_i\cup e=0,\qquad h_i s_j=0\qquad (i,j=1,2).
$$

The first product lives in second cohomology of $R\otimes L$ and the second in first cohomology of $R^*\otimes L^2$. These conditions specify a common annihilator in twisted cohomology rather than just a large cup-product image.

For every map $t:R\to\mathcal O_Y$, the images of the classes $e_j$ lie in $W=H^1(X,\mathcal O_X)$. Their products with both pure normal classes vanish in $H^2(L)=\Lambda^3W$. The kernels of the two exterior products are complementary planes, so $t_*e_j=0$. In particular, for any ambient-extendable syzygy sequence

$$
0\to R\xrightarrow{i}\mathcal O_Y^n\to L^{\oplus m}\to0,
$$

we have $i_*e=0$. Pushing the quotient residue equation along $i$ then gives $h_i i=0$. The dual sequence twisted by $L$ induces an injection from $H^1(L)^n$ into $H^1(R^*\otimes L)$, because the preceding map from $H^1(\mathcal O_Y)^m$ is zero by ambient extendability. The class of $h_i I_n$ cannot vanish under this injection. This excludes simultaneous matrix residue solutions for these sequences without the full-image hypothesis of L050; it includes a trivial $R$.

For actual pointwise residues there is also a condition on maps in the opposite direction. For any $t:L\to R$, the equality $h_i s_i t=0$ forces the constant matrix $s_i t$ to vanish. The pointwise identity $q s_i=-\sigma_i I_Q$ implies $\sigma_i t|_Z=0$. Since the displacement has nonzero boundary and $Z$ is integral, $t|_Z=0$. For fixed $R$ and sufficiently large $B$, restriction is injective by vanishing of $H^0(R\otimes L^{-1}(-B))$. Thus an actual residue even in one direction requires $\mathrm{Hom}(L,R)=0$.

**A small positive control (L052).** The two matrix cup identities themselves are consistent for one symbol. Take $R=\mathcal O_Y^2$ and $r=4$. For each of the two trivial factors choose an extension row $(y_1,y_2)$ and the corresponding correction column with normal connecting values $(-y_2/2,y_1/2)$. The two independent rectangular blocks give, with $h=y_1\wedge y_2$ in the chosen normalization,

$$
s e=-hI_4/2,\qquad e s=-hI_2.
$$

For sufficiently positive $B$, these four classes lift to actual quotient sections of $\mathcal O_Z(B)^2$. Varying the lifts by global sections gives arbitrary point evaluations; the rank-drop locus of a two-by-four matrix has codimension three, exceeding the surface dimension. Thus an actual generating tuple exists. The rank-four transform has discriminant $12B^2$. This establishes both necessary matrix cup equations for one direction on actual data. It does **not** establish the pointwise residue identity: a section with zero boundary need not be zero. No actual operator is claimed, and the second direction is excluded by L051.

**A geometric rank threshold (L053).** Now fix $R,d,r$ independently of $B$, with $d<r\le2d$. A sufficiently positive general smooth connected modification divisor cannot carry the two pointwise residue identities for any generating quotient of this fixed extended type.

To see this, form the combined map

$$
S=[s_1\ s_2]:R\oplus R\longrightarrow L^{\oplus r}.
$$

At a point of $Z$ the displacement map $[\sigma_1 I_R\ \sigma_2 I_R]$ must kill the kernel of $S$. If that kernel contains a nonzero pair $(u,v)$, the relation $\sigma_1u+\sigma_2v=0$ confines the two displacement values to a proper linear subspace. Away from the fixed degeneracy curves the Hamiltonian symbols are independent. Thus the condition that the defining section vanish at a specified point and that its two derivatives obey this relation imposes at least two independent linear conditions on its first jet.

The space of combined maps has dimension $M=2r h^0(R^*\otimes L)$. Choose $N>M$ distinct points. Sufficiently high powers of a very ample line separate all their first jets uniformly: at each chosen point use the product of squared separating sections vanishing at the other points, multiplied by a section prescribing the chosen jet. Let $H=h^0(B)$.

If $S$ is rank deficient throughout $Y$, the incidence of maps, defining sections and ordered points has dimension at most $M+H+3N-2N=H+M+N$. For a divisor with a solution, its fixed map admits at least a $2N$ dimensional family of point tuples on the open surface. The locus of solution sections therefore has dimension at most $H+M-N<H$. This covers every case with $r<2d$.

When $r=2d$, a nonzero determinant with zeros defines a divisor of rank defect. The incidence dimension becomes at most $M+H+2N-2N=H+M$. Its intersection with an ample modification divisor has dimension at least one; choose the general modification divisor to contain no component of the fixed degeneracy curves. A solution then admits at least an $N$ dimensional family of tuples on that intersection in the independent-symbol open set. The same proper dimension bound follows. These incidence sets are constructible on rank strata, and the fiber-dimension bounds imply their closures in the section space are proper.

The final possibility is an everywhere invertible square combined map. It would give $R\oplus R\simeq L^{\oplus r}$, hence $R\otimes L^{-1}$ is a direct summand of a trivial bundle, and is trivial because a global idempotent matrix on connected projective $Y$ is constant. But $R=L^{\oplus d}$ violates the necessary condition on maps from $L$ just proved. This exhausts the square case.

The conclusion is generic in the modification divisor for a **fixed** extended quotient constituent. It does not rule out special divisors, a constituent varying with the modification class, intrinsic quotients, or the regime $r>2d$. Nor does the threshold assert that more generators suffice. The [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/45d9e698e2c8772f2843cae436770be51b00f1ed/work_packages/HC_R021_P4_JOINT_RESIDUE_REPLAY.py) checks the annihilator, the rectangular cup identities, and the incidence arithmetic. The continuum arguments are separate.

The next constructive problem is to realize nonzero common annihilator classes and actual correction maps on a nonsplit constituent, avoid the ambient and generic geometric obstructions, and then realize both pointwise residues with global lifting and the exact first jets. The exact target character and all eight characteristic relations remain separate requirements.

### Intrinsic common annihilators and special determinantal pencils (L054–L056)

The preceding generic threshold is conditional on a fixed constituent extending from the threefold. Here we test intrinsic geometry instead, at rank two. The positive operator control uses a previously known bundle, not an assumed solution of the target problem.

**Actual common annihilators (L054).** Let $W=H^1(X,\mathcal O_X)$, with the two pure normal classes $\ell_1,\ell_2$ on complementary planes. Choose the nonsplit extension

$$
0\to\mathcal O_Y\to R\to L^{-1}\to0
$$

with class $f=\ell_1+\ell_2$ in $H^1(L)=\Lambda^2W$. Its first cohomology is $W$, since the zeroth and first cohomology of $L^{-1}$ vanish. Twisting by $L$ gives a boundary from $H^1(\mathcal O_Y)$ to $H^2(L)=\Lambda^3W$ equal to wedge multiplication by $f$. It is an isomorphism by nondegeneracy of the two-form. Thus every $e$ in $H^1(R)$ is killed by both pure normal classes in $H^2(R\otimes L)$. The dual sequence twisted by $L^2$ is an extension of $L^2$ by $L^3$, so $H^1(R^*\otimes L^2)=0$ by Kodaira vanishing. All actual correction maps $R\to L$ are therefore in both correction annihilators. Also there are no maps from $L$ to $R$, by the negative-line filtration.

The generator pairing is nevertheless insufficient: every generator class comes from the upper trivial line, so its cup with a correction factors through the wedge of one vector in $W$ with another. For a fixed generator, that wedge image cannot contain both complementary pure two-forms. The two diagonal generator identities would require both. This is actual common-annihilator geometry, not a simultaneous residue solution.

**A genuinely intrinsic special divisor (L055).** Take the nonsplit rank-two bundle $G$ of L043, with trivial determinant, zero positive-degree Chern character and both actual Hamiltonian operators. Let $A=\mathcal O_Y(mD)$ for large odd $m$, using the same letter for its Chern class. Two general sections of $G^*\otimes A$ give a map

$$
M:G\otimes A^{-1}\longrightarrow \mathcal O_Y^2.
$$

The bundle of sections is globally generated for large $m$. The evaluation at every point is surjective onto the space of two-by-two matrices. Rank zero has codimension four, exceeding the dimension three of $Y$, so a general map has no rank-zero point. The universal rank-one determinant stratum is smooth; generic smoothness gives a smooth determinant divisor $Z$ in the linear system of $2A$. It is nonempty and connected by ampleness. Its map has rank one everywhere along $Z$. The local normal form is $\mathrm{diag}(z,1)$ for a defining equation $z$ of the divisor. Therefore, writing $j:Z\to Y$, the sequence is

$$
0\to V=G\otimes A^{-1}\to\mathcal O_Y^2
\to j_*Q\to0,
$$

with an actual line quotient $Q$ on $Z$. The two quotient generators define a morphism $p:Z\to\mathbb P^1$ and $Q=p^*\mathcal O(1)$. Write $b=c_1(Q)$. Divisor GRR gives $\mathrm{ch}_2(V)=2A^2-j_*b=A^2$, hence $j_*b=A^2$ and $b^2=0$. The morphism is nonconstant by positivity. If $Q$ extended from a line on $Y$, hard Lefschetz would force that line's class to be $A/2$. But a principal polarization is primitive in integral cohomology, and remains primitive on the smooth ample divisor by integral weak Lefschetz. Odd $m$ makes $A/2$ nonintegral. Thus the quotient itself is genuinely intrinsic, not simply a line with nonextendable generators.

Twisting $G$ by a line preserves its projective partial operators. In the trivial frame away from $Z$, the projective coefficient is the trace-free part of

$$
M C_i M^{-1}-\delta_i(M)M^{-1},
$$

where $C_i$ is the local coefficient on $V$. The local determinant normal form gives at most simple poles, and projective covariance makes the coefficient global. The exact criterion of L048 then gives both pointwise residues, global polar lifting and first-jet regularity. The two displacement boundary classes are nonzero and independent because the modification class is proportional to $D$. This construction works with two generators and a quotient line, outside the fixed extended-constituent hypothesis of L053. It is a genuine positive intrinsic pencil control, but has zero discriminant. Its operators come from the already known $G$, and do not prove existence of a new nonzero-character bundle.

**The exact fiber-class target (L056).** Conversely take any smooth connected divisor $Z$ of class $2A$ and a two-generator line quotient on it. Normalize its rank-two elementary transform by setting $G=V\otimes A$. Then its determinant is trivial and its Chern character satisfies

$$
\mathrm{ch}_2(G)=A^2-j_*b,\qquad
\mathrm{ch}_3(G)=0,\qquad
\Delta(G)=4(j_*b-A^2).
$$

The pencil class has square zero. For even $k$, the half-normal twist and GRR identify the full secant character at rank two with the curve-class identity

$$
i_*j_*b=i_*(A^2)+S^3/12+kqH^3/3.
$$

This requires equality in rational cohomology on $X$, not merely a match of intersection degrees. It says precisely which class the fiber curves of a pencil must represent. The operator equations remain separate.

For $A=mD|_Y$, put $T=a+b_{\rm RM}$, where the two RM weights of $H$ are $a,b_{\rm RM}$ with product one. The full curve-class condition specifies the ambient projection of the pencil class:

$$
P=uD+v(3H-TD),\qquad
u=\frac{m^2+k^2/12}{2m},\quad v=\frac{q}{6m}.
$$

Indeed $D^2(3H-TD)=H^3$. The projection formula makes $b-P|_Z$ orthogonal to every ambient divisor restriction. In particular it is primitive for the ample class $D|_Z$. The Hodge index theorem gives its square nonpositive, with equality only when the primitive rational class vanishes. Because $b^2=0$, the square of $P|_Z$ must be nonnegative. Computing with the two polarization blocks gives

$$
\int_Z P^2=24km[2u^2+2Tuv+(6-T^2)v^2].
$$

Consequently a necessary numerical bound is

$$
m^2\ge \frac q6(\sqrt{3T^2-12}-T)-k^2/12.
$$

Strict inequality requires a nonzero intrinsic orthogonal component of the pencil class. Equality forces a rational ambient class, not necessarily an integral extension. The bound is not sufficient to produce a pencil or its operators, and it does not require the ambient Néron–Severi group to be block-scalar.

**The two controls must be joined.** The determinant presentation uses global generation and trivial normalized determinant, not zero discriminant. Apply it to the actual normalized rank-two bundle of L018/L019 on its auxiliary parameter ray: it gives a smooth special divisor with an actual pencil of exactly the required fiber class. Its supported sheaf is the original Serre sheaf, so its six ordinary lifts persist, and the full mixed failure of the general-position object tested in L023 persists as well. No additional lift or projective operator is inferred. The rational isogeny bridge L021 remains separate from this construction.

We thus have an actual intrinsic pencil with both operators and zero discriminant, and an actual auxiliary-ray exact-character pencil with six ordinary relations. They are not the same pencil. The next task is joint realization on one pencil, followed by the full two mixed and six ordinary tests. One intrinsic interface is multiplication by the two generating sections of $Q$: the pointwise normal displacements, sections of $K_Z=L(B)|_Z$, must be in its image from the two copies of $K_Z\otimes Q^{-1}$. This is a residue test before global polar lifting and the first jets, not a sufficiency claim.

The [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/8664e367c413f990abaa8c388505a04f79994c32/work_packages/HC_R021_P4_INTRINSIC_PENCIL_REPLAY.py) checks the exterior annihilator, normalized Chern formulas, block coefficients and thirty-six exact bound fixtures. The continuum arguments establish existence of the stated controls separately. No new Hodge case, target pair or independent certification follows.

### Intrinsic pencil obstruction spaces and determinant-preserving jets (L057–L059)

A useful next step is not to make the canonical multiplication map surjective. We need its image to contain just the two Hamiltonian normal displacements of the special divisor. The intrinsic cohomology of its fiber curves specifies exactly which linear tests matter.

**The pointwise residue test (L057).** Write $K=K_Z=L(B)|_Z$ and let $q=(q_1,q_2)$ generate the pencil line $Q=p^*\mathcal O_{\mathbb P^1}(1)$. The basepoint-free pencil sequence, tensored by the canonical line, is

$$
0\to KQ^{-2}\to (KQ^{-1})^{\oplus2}
\xrightarrow{\mu_Q} K\to0.
$$

The pointwise residue identity is $qs=-\sigma$ for a column of correction sections $s$ in the middle term. Thus the displacement $\sigma$ must lie in the image of the induced map on sections. Serre duality identifies the dual cokernel with the canonical subspace

$$
\mathcal W_p=\ker\bigl[H^2(Z,\mathcal O_Z)
\xrightarrow{(q_1,q_2)}H^2(Z,Q)^{\oplus2}\bigr].
$$

Equivalently this is the connecting image from $H^1(Z,Q^2)$ in the pencil sequence with terms $\mathcal O_Z,Q^{\oplus2},Q^2$. Both pointwise residues exist exactly when both displacements annihilate this same subspace under Serre duality.

For sufficiently positive determinant presentations of a fixed normalized rank-two bundle $G$, the subspace has an explicit relative interpretation. Write $V=G\otimes A^{-1}$, with $A=mD|_Y$, and let $M:V\to\mathcal O_Y^2$ give the pencil. The graph of $p$ in $Y\times\mathbb P^1$ is the zero locus of $qM$, a section of $V^*\boxtimes\mathcal O(1)$. The local diagonal form of the matrix identifies the graph scheme-theoretically. Its Koszul resolution is

$$
0\to\mathcal O_Y(-2A)\boxtimes\mathcal O(-2)
\to V\boxtimes\mathcal O(-1)\to\mathcal O
\to\mathcal O_{\mathrm{graph}}\to0.
$$

Every fiber is a Cartier curve on the smooth surface, and the map is flat over the curve base. For large $A$, the negative bundle terms have vanishing cohomology below degree three by duality and Serre vanishing. The fiber Koszul sequence gives $H^0(\mathcal O_F)=\mathbb C$ even for nonreduced fibers. Consequently $p_*\mathcal O_Z=\mathcal O$ and $\mathcal E=R^1p_*\mathcal O_Z$ is locally free by base change.

Apply relative hypercohomology to the graph resolution. In total degree one the ambient term $W\otimes\mathcal O$, with $W=H^1(Y,\mathcal O_Y)$ of dimension four, survives. The other term is a surviving kernel inside $H^3(Y,\mathcal O_Y(-2A))\otimes\mathcal O(-2)$. Hence there is an exact sequence with subbundle $W\otimes\mathcal O$ and quotient embedding in a sum of $\mathcal O(-2)$. The splitting theorem for vector bundles on the projective line and vanishing of the relevant extension groups give

$$
\mathcal E\simeq \mathcal O^{\oplus4}\oplus
\bigoplus_{a\ge2}\mathcal O(-a)^{\oplus n_a}.
$$

Leray identifies $H^2(Z,\mathcal O_Z)$ with $H^1(\mathbb P^1,\mathcal E)$. The common kernel of multiplication by the two base coordinates is exactly the contribution of the summands of degree minus two: those one-dimensional first cohomology groups are killed by both coordinates, while for lower degrees the dual polynomial multiplication by the two coordinates spans every polynomial of the required degree. Thus $\dim\mathcal W_p=n_2$. The obstruction subspace is canonical even though the splitting is not.

There is a growing lower bound. Write $C=c_2(G)$, $g$ for the arithmetic fiber genus and $p_g=h^2(\mathcal O_Z)$. Adjunction and Riemann–Roch give

$$
\begin{aligned}
g&=1+\tfrac12\int_Y(S+2A)(A^2+C),\\
p_g&=3+\int_Y(4A^3/3+SA^2+S^2A/3).
\end{aligned}
$$

Indeed the ample restriction sequence gives $p_g=6+h^0(L(2A))-h^0(L)$, and $h^0(L)=k^4+3$. The tangent Chern classes of $Y$ are $c_1=-S,c_2=S^2$. The splitting yields $g-4=\sum n_a$ and $p_g=\sum(a-1)n_a$, so

$$
n_2\ge 2(g-4)-p_g
=\int_Y(2A^3/3-S^2A/3+(S+2A)C)-9.
$$

This grows cubically with $m$ for fixed $G$. Even the known zero-discriminant pencil with actual operators has a large multiplication cokernel for sufficiently positive presentation. Its displacements annihilate that space; the multiplication map is not surjective. Dimension alone cannot decide the two specified displacement tests.

**Global polar lifting (L058).** Let $\mathcal H=H^0(KQ^{-1})^{\oplus2}$. For $s\in\mathcal H$, define the trace-free residue candidate $\gamma(s)=sq-(qs)I_2/2$. Write $\beta(s)=\partial\gamma(s)$ for the entrywise boundary in the restriction sequence from $L(B)$ to $K_Z$. The displacement admits a globally liftable residue exactly when $-\sigma\in\mu_Q(\ker\beta)$. The Serre transpose of $\beta$, using the matrix trace pairing, sends an ambient trace-free matrix $A_0$ in $\mathfrak{sl}_2\otimes H^2(Y,\mathcal O_Y)$ to $q(A_0|_Z)$, up to the common connecting sign. The transpose of multiplication sends $x$ to $qx$. Thus the exact enlarged obstruction space is

$$
\mathcal W_p^{\mathrm{lift}}=
\{x\in H^2(Z,\mathcal O_Z):qx=q(A_0|_Z)
\text{ for some } A_0\in\mathfrak{sl}_2\otimes H^2(Y,\mathcal O_Y)\}.
$$

It contains $\mathcal W_p$, with at most eighteen additional dimensions, since $h^2(\mathcal O_Y)=6$. Both displacements must annihilate this same enlarged space. The test is necessary and sufficient for globally liftable residues, not yet for actual operators.

Equivalently choose a pointwise solution and vary it by $\kappa w$ where $\kappa=(-q_2,q_1)^{\mathsf t}$ and $w\in H^0(KQ^{-2})$. The dual adjustment test is the kernel of the map from ambient trace-free cohomology matrices to $H^2(Q^2)$ given by $A_0\mapsto q(A_0|_Z)\kappa$. This is multiplication by quadratic base sections on the actual ambient restriction in relative cohomology. Summands of degree minus two or minus three do not contribute to $H^1(\mathcal E(2))$; lower degrees can contribute. The ambient restriction data, not just multiplicities, must be retained.

**The final jet correction (L059).** After a global residue lift, the only possible remaining pole in the transformed rank-two frame is the upper-right entry. Its residue is a section of $Q^2L|_Z$, using the restricted sequence

$$
0\to Q(-B)\to V|_Z\to Q^{-1}\to0.
$$

What freedom remains to remove that pole? The answer is exactly the determinant-preserving infinitesimal variations of the inclusion matrix. Define $\mathcal T$ by

$$
0\to\mathcal T\to\mathrm{Hom}(V,\mathcal O_Y^2)\otimes L
\xrightarrow{\det'} L(B)\to0,
$$

where $\det'(N)=\mathrm{tr}(\mathrm{adj}(M)N)$. The map is surjective as a sheaf map because $M$ has rank at least one everywhere. In the adapted local frame $M=\mathrm{diag}(z,1)$, the homogeneous residue corrections have form

$$
N M^{-1}=\begin{pmatrix}a&b\\c/z&-a\end{pmatrix}.
$$

The transformed matrix has upper-right entry $b/z$. Thus the first-jet defect of the correction is $b$ modulo $z$, intrinsically the map from $Q^{-1}$ to $QL$ induced by $qN$ on the restriction of $V$. This proves the exact sequence

$$
0\to\mathrm{End}_0(V)\otimes L\to\mathcal T
\xrightarrow{\mathrm{jet}}j_*(Q^2L|_Z)\to0.
$$

Given any globally lifted residue, its remaining defect $\tau$ has a canonical coset modulo the image of the global sections of $\mathcal T$. That coset vanishes exactly when the projective operator exists. The two symbols are tested on the same pencil, without imposing integrability.

These are three separate tests: intrinsic pointwise residue, ambient global lifting, and actual first-jet correction. The zero-discriminant control passes because its operators are already known. No new evaluation of the auxiliary-ray exact-character pencil or new simultaneous nonzero-character operator pair is claimed. The full mixed failure of the earlier tested Serre sheaf does not by itself determine these contracted obstructions. The [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/2627472be5d3fa05696a5e0ac412f96bbb0e67ad/work_packages/HC_R021_P4_PENCIL_OBSTRUCTION_REPLAY.py) verifies the polynomial multiplication, arithmetic formulas and local matrix identities; the continuum proofs are separate. Seek a new or varied exact-character pencil for which both displacements annihilate the enlarged subspace and both final jet cosets vanish, then test all eight characteristic relations on that object.

### Actual pencil variation and moving Bott controls (L060–L062)

We now evaluate actual families rather than merely count obstruction dimensions. The key is to distinguish varying a presentation of a bundle from changing the bundle itself.

**The final jet obstruction vanishes at sufficiently high positivity (L060).** Fix a normalized rank-two bundle $G$ with trivial determinant and choose a smooth determinant presentation of $V=G\otimes A^{-1}$ by two generators as in L055. Twist the graph Koszul resolution of L057 by $L\boxtimes\mathcal O(2)$. Its two negative terms are $L(-2A)\boxtimes\mathcal O$ and $V\otimes L\boxtimes\mathcal O(1)$. For sufficiently positive $A$, both negative terms have vanishing cohomology below degree three on $Y$, by Serre duality and vanishing. The base twists have no first cohomology. Thus in total degree zero only the term $L\boxtimes\mathcal O(2)$ contributes, and restriction gives

$$
H^0(Y,L)\otimes H^0(\mathbb P^1,\mathcal O(2))
\simeq H^0(Z,Q^2L|_Z).
$$

This holds for every smooth determinant presentation once $A$ is sufficiently positive for the fixed bundle; the positivity can be uniform in a bounded family. For a global trace-free matrix $C$ with coefficients in $H^0(Y,L)$, the variation $N=CM$ preserves the determinant to first order. Its jet correction is

$$
q C\begin{pmatrix}-q_2\\q_1\end{pmatrix}
=bq_1^2-2aq_1q_2-cq_2^2
$$

when the matrix has entries $a,b,c,-a$. The three coefficients freely span all quadratic polynomials on the pencil base. By the restriction isomorphism, they span the entire remaining jet defect space. The final jet coset therefore always vanishes once a globally liftable residue is found. In this presentation regime, global lifting is equivalent to actual projective partial operator existence. This is not surjectivity of the pointwise canonical multiplication map.

The previous general-position exact-character Serre bundle of L018/L023 has no nonzero contracted operator direction. This follows from the actual Atiyah naturality test of L022: the independent nonzero classes $h_\alpha$ have injective image under the product map of L023, even before the full mixed test. Hence on **every** sufficiently positive smooth determinant presentation of such a bundle, every nonzero displacement fails the enlarged annihilation test of L058. This evaluates the combined pointwise and global-lifting condition, not which constituent obstruction is nonzero. Varying its presentation cannot remove its intrinsic obstruction. The auxiliary character and six ordinary relations remain valid; the known full mixed failure is unchanged.

**A moving nonzero-Chern family (L061).** Take a nondegenerate bivector $\pi$ in the span of the two RM bivectors. These are precisely the combinations with both coefficients nonzero. The normal derivative row $n=(n_1,\ldots,n_4)$ of $Y$ defines the tangent sequence $0\to T_Y\to\mathcal O_Y^4\to L\to0$. Its connecting images form a basis of $H^1(X,\mathcal O_X)$. Invertibility of $\pi$ gives a nowhere-zero Hamiltonian line map $v_\pi:L^{-1}\to T_Y$. The actual quotient

$$
G_\pi=T_Y/v_\pi(L^{-1})
$$

is locally free of rank two, with trivial determinant and $c_2(G_\pi)=S^2|_Y$. In particular its second Chern character is nonzero, though it does not have the independent $H^3$ correction required by the secant target.

The characteristic line has a Bott partial connection on its quotient: for a local generator $v$ and a tangent lift $w$, take $[v,w]$ modulo the line. This is independent of the lift and scales by the correct factor under a change of line generator. Thus $G_\pi$ has an actual operator along $\pi$. The bundles vary algebraically over the projective parameter line minus its two degenerate points. Relative Serre vanishing makes the determinant presentation positivity uniform on this bounded family. For each parameter, a general pair of sections gives an actual smooth determinant pencil with the successful displacement globally liftable and its final jet correctable.

**The exact successful line (L062).** The moving family belongs to the symplectic normal monads

$$
L^{-1}\xrightarrow{u}\mathcal O_Y^4
\xrightarrow{u^{\mathsf t}J}L,
$$

where $J$ is a fixed invertible alternating matrix and the maps have constant ranks. Allow arbitrary sections of $L$ in $u$. Let $\lambda_i,\nu_j$ be the normal connecting images of the incoming and outgoing sections, spanning the same subspace $U_0$ of $W=H^1(X,\mathcal O_X)$. The contracted Atiyah cocycle of the monad has diagonal curvature class $(-h,0,h)$ with $h=v\lrcorner c_1(L)$. Its total-degree-zero primitive, if it exists, has internal degrees minus two, minus one and zero. The first component can be removed because $H^2(L^{-1})=0$. The next component is closed and has row and column classes $x_j,y_i$ in $W$. The middle diagonal cohomology equation, using the normal cup formula, becomes

$$
\lambda_i\wedge x_j+\nu_j\wedge y_i=0.
$$

The endpoint class $h$ must be proportional, up to common sign, to $\sum_j\lambda_j\wedge x_j$. This is necessary, without claiming that solving it suffices for the full contracted Atiyah class.

If $U_0$ has dimension zero or one, the endpoint lies in $U_0\wedge W$, which cannot contain both complementary pure normal classes. If its dimension is at least two, wedging the middle equation by $\nu_j$ and choosing an independent $\lambda_i$ forces each $x_j$ into $U_0$ (and if $\nu_j=0$, two independent $\lambda_i$ force $x_j=0$). Thus dimensions two and three cannot supply both pure classes, whose supporting planes together span $W$.

In dimension four, both lists are bases. Intersecting the planes spanned by $\nu_j$ and two different independent $\lambda_i$ forces $x_j=t_j\nu_j$. The symmetric argument gives $y_i=w_i\lambda_i$. For independent pairs the equation forces $t_j=w_i$. The bipartite graph of independent pairs is connected since each vertex misses at most one opposite vertex. Hence all these scalars coincide, and the endpoint class lies on the single line spanned by $\sum_j\lambda_j\wedge\nu_j$. It cannot produce both independent RM directions.

For the Bott quotient, the known actual operator supplies that one direction. Thus its successful operator space is exactly the line spanned by $\pi$, and on every sufficiently positive determinant pencil the map from the two-dimensional displacement space to the dual of the enlarged lifting obstruction has rank one. Varying $\pi$ moves the kernel but never makes it two-dimensional. The degenerate endpoints, where the quotient need not be locally free, are not included.

This is an actual variation of rank-two bundles, not an increase in ambient rank or a numerical dimension test. It does not supply a simultaneous nonzero-Chern pair. The next constructive mechanism must change the normalized bundle outside the stated trivial-middle symplectic normal monads, for example through a nonsplit middle geometry. Both global-lifting annihilations must hold on the same object; the high-positive final jets are then automatic. The exact target and all eight characteristic relations remain separate obligations. The [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/5bb4627d8e87af4296977485e7c1073cbb2f42c1/work_packages/HC_R021_P4_PENCIL_VARIATION_REPLAY.py) checks the quadratic span, thirteen exterior-cochain fixtures and Chern identity. These support the continuum proofs; they are not samples of an explicitly supplied Jacobian or independent certification.

### Actual nonsplit symplectic middle variation (L063/L064)

The preceding normal-monad obstruction concerned a trivial middle bundle. We now change that bundle itself. Two natural nonsplit constructions give actual rank-two cohomology bundles with nonzero second Chern class on the genuine RM source, but neither supplies simultaneous operators.

**Independent unipotent blocks (L063).** Let $W=H^1(X,\mathcal O_X)$, and choose a basis $f,a_0,g,b_0$ adapted to the two RM planes. The required endpoint classes are nonzero multiples of $f\wedge a_0$ and $g\wedge b_0$. Take actual nonsplit extensions $E_f,E_g$ of the trivial line by itself on the ambient abelian fourfold. In a smooth trivial frame their Dolbeault differentials are $\bar\partial+fN$ and $\bar\partial+gN$, where $N$ is the square-zero two-by-two matrix with upper-right entry one. Constant invariant forms supply flat connections. The determinant forms give a symplectic middle bundle $E=E_f\oplus E_g$.

For sufficiently positive $S=kD$, the ambient bundle twisted by $S$ is globally generated. Its restriction is $E\otimes L$. The normal connecting map from sections onto $H^1(X,E)$ is surjective; for any prescribed connecting class, varying the lift by ambient sections permits arbitrary point evaluations. The rank-four zero-section incidence has codimension four, exceeding the dimension three of $Y$. Thus actual nowhere-zero sections with the prescribed class exist. Taking the symplectic transpose as the second arrow gives the constant-rank monad

$$
L^{-1}\longrightarrow E\longrightarrow L.
$$

Its actual locally free cohomology has rank two, trivial determinant and $c_2=S^2|_Y$. This is nonzero but not the required secant character. The normalized cohomology bundle is not asserted to be indecomposable merely because the middle term is nonsplit.

The cohomology of these flat bundles is computed by invariant forms with the nilpotent Dolbeault differential. Indeed on a nonzero Fourier mode of the real torus, contraction against a vector pairing to one with the scalar differential gives identity plus a nilpotent endomorphism. This is invertible, giving a contracting homotopy with polynomially bounded Fourier multiplier. The nonzero modes contribute no cohomology. Unipotent filtrations and ample/antiample vanishing identify the normal connecting cup products with their ambient invariant counterparts. The necessary degree-zero primitive equation of L062 therefore holds modulo actual exact endomorphism-valued forms, with middle curvature zero.

Write the two normal boundary columns as $(a,\beta f)$ and $(b,\delta g)$; write dual cochain rows as $(rf,s)$ and $(tg,z)$, and cochain columns as $(u,vf)$ and $(w,lg)$. All these shapes follow from closedness. Put $F=\mathrm{span}(f,g)$ and project the scalar endpoint modulo $f\wedge g$. It is the sum of the two components $f\wedge(-ra+\beta s)$ and $g\wedge(-tb+\delta z)$.

In the cross block from $E_g$ to $E_f$, the exact endomorphism two-forms have shape $f\wedge NB-g\wedge BN$. The bottom-left entry vanishes; the diagonal entries lie in $f\wedge W$ and $g\wedge W$, respectively. The middle cochain equation therefore requires $\beta t+\delta v=0$ and $\delta r+\beta l=0$, together with the four projected diagonal conditions in the [proof](https://github.com/grandchallenge/MATHSOLVE/blob/0ead325985d0f37a22855dfb26a0e8e0eae7c439/work_packages/HC_R021_P4_NONSPLIT_MIDDLE_VARIATION.md). The diagonal trace conditions within each block constrain the same coefficients. When both lower coefficients are nonzero and both upper classes have nonzero images in $W/F$, substitution gives $r/\beta=t/\delta$. Thus the projected endpoint image is at most one-dimensional, not two independently selectable pure forms. If an upper class projects to zero, the corresponding component is missing. If one lower coefficient vanishes, the cross-block condition forces the corresponding endpoint coefficient to vanish. If both vanish, the cross diagonal conditions force the two required components to be incompatible. These cases exclude simultaneous operators for all sections of this specified middle family. They do not exclude every flat middle bundle.

**An indecomposable middle term (L064).** Use three independent covectors $f,g,h$ in $W$ and the rank-four symplectic bundle with upper-right Dolbeault extension matrix

$$
\begin{pmatrix}f&g\\g&h\end{pmatrix}.
$$

The coefficient matrices commute and square to zero. Their common centralizer consists of scalars plus arbitrary upper-right blocks, a square-zero radical. In particular it has no nontrivial idempotent, proving that the middle bundle is indecomposable. Restriction preserves its endomorphism algebra by the antiample filtration. The same global-generation and incidence argument gives actual monads with nonzero second Chern class.

For closed invariant first-cohomology forms, the two lower entries must obey

$$
f\wedge p+g\wedge q=0,\qquad
g\wedge p+h\wedge q=0.
$$

The first equation puts $p,q$ in the span of $f,g$, and the second puts them in the span of $g,h$. Independence then forces both to be zero. Consequently all first-cohomology representatives can be chosen in the upper half, and the symplectic dual representatives annihilate that half. The scalar endpoint pairing is identically zero. No nonzero contracted direction can therefore be realized by the prescribed monads with this middle geometry.

The two-block family and the indecomposable family are genuine geometric variations with actual locally free cohomology, not merely variations of a pencil presentation. The negative conclusions are uniform under their stated hypotheses. At sufficiently positive determinant presentations, L060 transfers the contracted obstruction to the combined polar-lifting test. A balanced two-block fixture has a one-dimensional endpoint cochain image; this is not an actual operator. No new one-direction operator or simultaneous nonzero-character pair is asserted here. The [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/0ead325985d0f37a22855dfb26a0e8e0eae7c439/work_packages/HC_R021_P4_NONSPLIT_MIDDLE_REPLAY.py) checks twenty-seven rational cochain fixtures, the upper-only closed-form calculation and the indecomposable centralizer. The next mechanism should allow nonflat middle curvature to participate in the cancellation, rather than increase rank or add more flat unipotent parameters. The exact target and all eight full characteristic relations remain open.

### Curved middle endpoint realization and uniform nested compatibility (L065–L067)

**Both scalar endpoint classes on one nonflat middle (L065).** Take the actual Bott bundle $G_\pi$ from L061 for $\pi=\pi_1+\pi_2$ and the symplectic middle $E=G_\pi\oplus\mathcal O_Y^2$. The normal monad for the Bott bundle has incoming column $u_0=\pi n$, where $n$ is the normal derivative column. Its symplectic form is denoted by $J$, so $u_0^{\mathsf t}J=n^{\mathsf t}$. Choose a constant self-adjoint matrix $B$ for $J$, in the sense $B^{\mathsf t}J=JB$. Then $B\pi$ is alternating and $Bu_0$ is tangent to $Y$. Its image $u_G$ in the Bott quotient defines a section of $G_\pi\otimes L$. Together with two sections $p,q$ of $L$, it gives the outer incoming section $u=(u_G,p,q)$.

For a non-scalar self-adjoint $B$, the zero locus of $u_G$ is the preimage under the finite Gauss map of one or two projective eigenlines. It has dimension one. Prescribe the normal boundary values of $p,q$ arbitrarily. Varying ambient lifts gives arbitrary point evaluations, and the common-zero incidence has codimension two over the one-dimensional locus. Hence actual nowhere-zero outer sections exist with the prescribed boundaries. The symplectic transpose makes the outer monad locally free in cohomology, of rank two and trivial determinant. Its second Chern class is $2S^2|_Y$, whereas the middle itself has second Chern class $S^2|_Y$. In particular this is nonflat geometry, not another flat extension. It does not supply the independent secant correction.

The normal tangent sequence identifies the image of $H^1(T_Y)$ in $W^4$ with the kernel of $(w_j)\mapsto\sum_j y_j\wedge w_j$. Moreover $H^1(T_Y)\simeq H^1(G_\pi)$ by the two negative-line vanishings. The curved section pairs with these classes through the row $n^{\mathsf t}B$. Choose the self-adjoint block exchange

$$
B=\begin{pmatrix}0&I_2\\I_2&0\end{pmatrix}.
$$

The normal kernel vector with $w_1=y_4$, $w_4=y_1$ and both other entries zero gives the curved scalar endpoint class $h_2-h_1$, in the normalization $h_1=y_1\wedge y_2$, $h_2=y_3\wedge y_4$. Prescribe the boundary of $p$ to be $y_1$ and that of $q$ to be $y_2$. The trivial pair supplies $h_1$ by pairing with the dual class $y_2$. Thus the scalar endpoint cup image for this one actual outer section contains both pure Hamiltonian classes. This is the positive pairing result missing from L064. It does not establish that either class has a compatible full matrix solution.

**Account for the curvature by exact nested reduction (L066).** The two columns $(u_0,0)$ and $(Bu_0,p,q)$ define an isotropic rank-two subbundle of the trivial symplectic bundle of rank six after the normal twist. Reducing by the first line and then by the second is the same as reducing by their plane. Thus the identical normalized bundle has the flattened monad

$$
(L^{-1})^{\oplus2}\longrightarrow\mathcal O_Y^6
\longrightarrow L^{\oplus2}.
$$

Its degree-zero primitive equations have a middle matrix equation and two endpoint equations demanding scalar identities on the two-dimensional endpoint spaces. They retain more information than the scalar cup image of the outer monad.

For distinct eigenvalues of $B$, a symplectic eigenbasis and an endpoint basis change yield three rank-two blocks of the normal boundary matrix, with row blocks $(l_A,0)$, $(0,l_B)$ and $(l_C,-l_C)$. The first two lists form bases of complementary planes in $W$. The middle equations for the diagonal and cross blocks force the possible endpoint class into the span of the two eigenplane exterior volumes. The off-diagonal endpoint equations identify the contributions from the third block with the appropriate first- or second-plane volume. If the third block projects with rank at most one onto either plane, the corresponding volume coefficient must vanish. If both projections have rank two, the cross equations force that contribution to be a scalar multiple of the third block's exterior square, which has nonzero projection to both volumes. It cannot equal a nonzero multiple of just one. Both volume coefficients vanish. Consequently this family has at most one compatible endpoint direction; in the full-projection case it has none. The positive scalar-pairing control of L065 is in this latter case.

**Exhaustive inner-block certificate (L067).** The same nested mechanism can be evaluated uniformly, including the nonsemisimple parameters. The characteristic polynomial of a symplectic self-adjoint matrix in dimension four is the square of a quadratic: multiply its characteristic pencil by $J$ and use the Pfaffian. With distinct eigenvalues its two generalized eigenspaces are orthogonal symplectic planes, and a self-adjoint map on a symplectic plane is scalar. With just one eigenvalue, subtract it. Every cyclic subspace of the resulting nilpotent map is isotropic by self-adjointness, hence has dimension at most two. The nonzero nilpotent is square-zero of even rank two; its image equals its kernel, a Lagrangian plane. Symplectic basis changes and endpoint column operations preserving the first column therefore reduce every non-scalar $B$ to one of two canonical forms:

$$
\begin{array}{ll}
B=\mathrm{diag}(1,1,-1,-1),&
J=\mathrm{diag}(J_2,J_2),\\
B=\begin{pmatrix}0&J_2\\0&0\end{pmatrix},&
J=\begin{pmatrix}0&I_2\\-I_2&0\end{pmatrix},
\end{array}
\qquad J_2=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
$$

A scalar parameter gives zero curved section, so two sections of the ample line would have to generate it everywhere on a threefold, which is impossible.

Retain only the inner four-by-four middle equations, the first endpoint column and the first dual endpoint row. The two extra trivial-middle rows do not occur, because the first incoming column has zero entries there. There are 120 linear equations in 64 cochain variables and six coefficients of the two-form endpoint class. Their matrices for the two canonical forms have five explicit integer row combinations each, giving the following necessary constraints in the ordered basis of exterior pairs:

$$
\begin{aligned}
\text{distinct eigenvalues:}\quad&
h_{02}=h_{03}=h_{12}=h_{13}=0,\quad h_{23}=h_{01},\\
\text{nilpotent:}\quad&
h_{01}=h_{03}=h_{12}=h_{23}=0,\quad h_{13}=h_{02}.
\end{aligned}
$$

The [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/3c97daa94498d879ff0323712837f32befa95a58/work_packages/HC_R021_P4_CURVED_MIDDLE_REPLAY.py) verifies all ten row identities by integer matrix multiplication. This is a uniform certificate, not an inference from sampled boundary values: the two canonical forms exhaust the non-scalar parameters, and the retained subsystem is independent of the outer sections. Thus at most one endpoint direction can survive for every member of the specified nested construction. Eight additional nilpotent full-system fixtures exclude every direction for those particular boundary pairs; no such stronger conclusion is asserted for all nilpotent boundaries.

We have realized both scalar cancellations on an actual nonflat middle, but the full matrix compatibility obstructs their joint realization throughout this nested mechanism. No new actual simultaneous operators, exact target or full-eight relations are obtained. The next construction must use a genuinely different curvature coupling outside this nested class, rather than search more of its parameters. The high-positive pencil jet corrections of L060 remain available after global lifting.

### Full Atiyah line detection and complete endpoint matrices (L068–L071)

The new obstruction is independent of the charge and rank of a Gauss pullback. It uses the full endomorphism-valued Atiyah class, not a characteristic number.

**Detecting the full class on lines (L068).** Write $\gamma:Y\to\mathbb P(W^*)$ for the finite flat Gauss map, with $\gamma^*\mathcal O(1)=L$. For a line $\ell=\mathbb P(\mathrm{span}(a,b))$, its scheme-theoretic inverse image $C$ is a regular codimension-two complete intersection by flat pullback, even if singular or nonreduced. Let $c,d\in W$ be the two linear equations of the line in the normal-boundary coordinates. The Koszul sequence for $I_C L$ and vanishing of the first two cohomology groups of $L^{-1}$ give

$$
\ker[H^1(Y,L)\to H^1(C,L|_C)]
=c\wedge W+d\wedge W.
$$

Thus a normal class $h\in\Lambda^2W$ survives restriction exactly when $h(a,b)\ne0$. For an arbitrary bundle $H$ on the Gauss target with trivial determinant, the contracted Atiyah class of $\gamma^*H$ comes from the Atiyah class of $H$ by the differential of $\gamma$ and the chosen symbol $v$. Restrict to $C$ and push forward along the finite map $p:C\to\ell$. The contracted differential gives a sheaf map $\alpha:\Omega_{\mathbb P^3}^1|_\ell\to p_*(L|_C)$, whose map on cohomology sends the restricted first Chern class of $\mathcal O(1)$ to $h|_C$, where $h=v\lrcorner c_1(L)$.

If $h(a,b)\ne0$, Serre duality on $\ell$ gives a sheaf map $\psi:p_*(L|_C)\to K_\ell$ detecting this nonzero class. Since $\Omega_{\mathbb P^3}^1|_\ell$ splits as $\mathcal O(-2)\oplus\mathcal O(-1)^2$, the composite $\psi\alpha$ is a nonzero scalar multiple of the natural restriction of differentials to $\ell$. Apply the same map to the full endomorphism-valued contracted class via the projection formula. Its vanishing forces $\mathrm{At}(H|_\ell)=0$. The splitting theorem on the projective line then forces every summand of $H|_\ell$ to have degree zero. Thus that restriction is trivial.

A line where a normalized bundle restricts nontrivially is a jumping line, detected by nonzero $H^0(H|_\ell(-1))$. If all lines are trivial, the bundle itself is trivial: pull back to the blowup of $\mathbb P^3$ at a fixed point, viewed as the projective-line bundle of lines through that point. Fiberwise triviality gives descent by base change, and the exceptional section makes the descended bundle trivial. Pushforward proves the assertion. If one nonzero Hamiltonian class succeeds, a nonjumping line exists and generic restriction is trivial. If the bundle is nevertheless nontrivial, the jumping locus is a nonempty divisor. To see the divisor assertion, on each local trivialization of the universal projective-line family use a sufficiently positive relative twist and subtract a divisor consisting of a multiple of a section. The resulting cohomology computation is a map between equal-rank vector bundles (the fiber Euler characteristic of $H(-1)$ is zero). Its determinant vanishes exactly at jumping lines and is generically nonzero.

The line-detection result puts this divisor inside the Plucker hyperplane $h(a,b)=0$ for every successful nonzero $h$. Distinct hyperplane sections of the smooth Plucker quadric are integral and have no common divisor. Hence two independent successful classes force $H$ to be trivial. This excludes every normalized Gauss pullback with nonzero positive Chern character, without a stability or Neron-Severi hypothesis. It does not exclude arbitrary intrinsic bundles on $Y$.

**Regular-boundary monads (L069).** In a normal monad with trivial middle and equal endpoint multiplicity $k>0$, suppose the normal boundary matrices themselves define a regular linear monad on $\mathbb P^3$. The actual defining sections need not be Gauss-linear. Transfer the degree-zero cochain equations to a line by sending a first-cohomology entry $x\in W$ to the class in $H^1(\mathcal O(-3))$ paired with a linear form $l$ by $(l\wedge x)(a,b)$. Section multiplication on the line gives exactly this pairing in $H^1(\mathcal O(-2))$. The transferred diagonal equations suffice for vanishing of the line Atiyah class: after removing the diagonal component, the remaining internal degree-one derivative would be a holomorphic section of $\mathcal O(-1)$, hence zero. This sufficiency is on the line, not on $Y$. The boundary bundle has nonzero second Chern class $k c_1(\mathcal O(1))^2$, so the same jumping argument excludes both symbols. Regularity of the boundary is an extra hypothesis. Nonregular boundary complexes are not closed.

There is also an explicit line test for a regular linear monad. On a line with coordinates $s,t$, write its arrows as $sL_a+tL_b$ and $sN_a+tN_b$. The jumping matrix is $N_aL_b$: the Cech representative $1/(st)$ maps to $L_a/t+L_b/s$ and splitting this on the charts then applying the outgoing arrow gives the matrix. Its determinant is a section of Plucker $\mathcal O(k)$. A successful nonzero class requires this determinant to be proportional to $h(a,b)^k$ on the Grassmannian. This is a necessary condition, not sufficiency.

**Actual complete endpoint matrices (L070).** Use the nonflat hyperbolic middle $E=\Omega_Y^1\oplus T_Y$ of rank six. Split the normal vector $n$ into its two RM blocks and take invertible two-by-two matrices $D,F$. Let $A$ have only upper-right block $D$ and let $B$ have only lower-left block $F$. Two incoming sections have cotangent components given by the images of $An,Bn$ and tangent components $\pi_1 n,\pi_2 n$, respectively. They are isotropic because their components lie in separate blocks, and independent everywhere: where either normal block is zero the corresponding invertible cross-block map supplies a nonzero cotangent component. Their symplectic transpose is surjective. The resulting regular outer monad has locally free normalized cohomology of rank two and $c_2=3S^2|_Y$. It is a Gauss pullback, but it provides a new positive endpoint control on actual nonflat geometry.

For $D=I_2$ and $F=\mathrm{diag}(1,-1)$, the two outgoing arrows induce a map $H^1(E)\to H^1(L)^2$. In the invariant cotangent coordinates and tangent kernel of $\sum y_j\wedge w_j$, the four explicit cup controls give

$$
(h_1,0),\quad(0,h_2),\quad(h_2,h_1),\quad(-h_2,h_1).
$$

For the cotangent controls use the first and third coordinate cochains $y_1,y_3$. For the tangent controls use $w_1=y_4,w_4=y_1$, or $w_2=y_3,w_3=y_2$, all other entries zero. Both tuples belong to the tangent kernel. The four outputs span both pure directions independently in both slots. For each $h$ in their two-dimensional class span we can therefore choose two column cochains $Y$ with $bY=hI_2$. Symplectic dual row cochains $X$ give $Xu=-hI_2$. These are both complete endpoint matrix identities, not merely their scalar traces, on the same actual defining data.

**The complete middle equation fails (L071).** This failure can be established before evaluating derivative terms. Choose the pure RM line on which the proposed nonzero class has nonzero evaluation. The same Serre-dual map $\psi$ transfers all internal Hom terms of the outer monad and commutes with their internal differential, because all maps are pulled back from the Gauss target. It sends the complete contracted curvature diagonal to a nonzero scalar multiple of the line Atiyah diagonal.

On this pure line the outer monad splits into an acyclic complex with middle $\mathcal O(-1)\oplus\mathcal O(1)$ and a regular complex with trivial hyperbolic middle of rank four. In the latter, the incoming arrow lands entirely in the upper trivial plane and the outgoing arrow kills that plane. The cohomology is $\mathcal O(1)\oplus\mathcal O(-1)$. Projection to the corresponding diagonal endomorphism block commutes with the internal differential. Its full middle equation would force the upper-to-upper block $uX$ to vanish in cohomology, since $Yb$ vanishes on upper inputs and the middle is trivial. The trace of this block is precisely the nonzero required endpoint $Xu$, a contradiction. This block trace follows from the full middle equation; it is not a replacement by its global trace.

Thus both complete endpoint matrices can be realized without the complete middle curvature compensation. The obstruction holds for every nonzero RM direction in the specified block off-diagonal family. The exact replay checks exterior restriction kernels, the four pure slots, both endpoint matrices, the jumping matrix on the two pure lines, the block trace identity and the Chern identities. No new paired nonzero-character object, exact target, or full-eight closure is asserted.

The next geometry must genuinely escape the Gauss-pullback and regular-boundary mechanisms, not vary their rank or parameters. The high-positive pencil jet correction of L060 remains available for a different intrinsic candidate after global lifting.

### Quadratic support and actual paired spinor (L072–L075)

The preceding obstruction directed us away from normal monads and Gauss pullbacks. The new idea is to construct the support and bundle together. The ambient composition is now the defining equation of the support rather than zero. This gives a direct full matrix correction, not merely scalar or endpoint cancellation.

**Actual paired orthogonal quotient (L072).** On the prescribed RM fourfold choose $S=kD$ with $k$ divisible by four and sufficiently large. Take an actual line $B$ with first Chern class $S/4$, and put $M=B^2$, so $M^2=\mathcal O_X(S)$. Five general sections $u=(u_1,\ldots,u_5)^{\mathsf t}$ of $M$ define

$$
s=u^{\mathsf t}u,\qquad Y=(s=0).
$$

They have no common zero: their zero-vector incidence has codimension five in the evaluation fibers, exceeding the ambient dimension four. The universal isotropic nonzero vector locus is smooth because its quadratic derivative is nonzero and evaluation is surjective. Generic smoothness supplies smooth divisors, connected by the ample restriction sequence. This chooses a new smooth support on the same prescribed fourfold, not a bundle on the previously fixed individual divisor.

On $Y$, the arrows $M^{-1}|_Y\to\mathcal O_Y^5\to M|_Y$ with column $u$ and row $u^{\mathsf t}$ form a regular monad. Its rank-three cohomology $G=\ker(u^{\mathsf t})/\mathrm{im}(u)$ is orthogonal with trivial determinant and second Chern class $S^2|_Y/4$. In local frames let $\delta=\pi(ds,-)$ for any invariant ambient bivector and put

$$
A=2\sum_{a,b}\pi^{ab}(\partial_a u)(\partial_b u)^{\mathsf t}.
$$

The defining quadratic identity gives the exact whole-matrix identities

$$
A^{\mathsf t}=-A,\qquad Au=-\delta u,\qquad
u^{\mathsf t}A=\delta(u^{\mathsf t}).
$$

Therefore $\delta+A$ preserves the kernel and image and induces the desired orthogonal partial operator. Changing the local frame of $M$ by a function $g$ scales the symbol by $g^{-2}$ on $Y$. The matrix has the same scaling plus a correction of the form $u a^{\mathsf t}-a u^{\mathsf t}$ after removing the common scale. This maps the kernel into the radical, hence vanishes on the quotient. The operator glues with values in $L=M^2|_Y$. Both required operators actually exist on the same nonzero-Chern bundle. No integrability between the two symbols is imposed.

**Return to rank two (L073).** Use the five-dimensional space of trace-free symplectic self-adjoint endomorphisms of a symplectic four-space. Its matrices have block form

$$
T=\begin{pmatrix}C&bJ_2\\cJ_2&C^{\mathsf t}\end{pmatrix},
\qquad \mathrm{tr}(C)=0,\qquad
J_2=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
$$

Their square is $q(T)I_4$, where $q=-\det C-bc$ is a nondegenerate quadratic form. An explicit linear coordinate choice gives $q=\sum z_j^2$. Applying the matrix to the five sections gives $\Phi^2=sI_4$. On $Y$ the nonzero square-zero matrix has even rank by symplectic self-adjointness, hence rank two. Its image $U$ is a Lagrangian subbundle, equal to its kernel in local frames. The alternating two-vector of the matrix generates $\Lambda^2 U\otimes M|_Y$, giving $\det U=M^{-1}|_Y$.

In an adapted symplectic splitting, trace orthogonality to the isotropic matrix forces the lower-left block of a trace-free self-adjoint matrix to vanish. Restriction to $U$ then gives its traceless upper-left block, with kernel exactly the isotropic line. This is an intrinsic bundle identification $G=\mathrm{End}_0(U)$. Set $F=U\otimes B|_Y$. The determinant is trivial and the adjoint trace pairing provides an equivariant left inverse to the adjoint representation, so both actual operators on $G$ imply vanishing of the contracted Atiyah classes of $F$ and hence actual partial operators on $F$. Its rank is two and

$$
c_2(F)=S^2|_Y/16.
$$

The discriminant is $S^2|_Y/4$, not an integral multiple of $S^2|_Y$. Since a rank-two bundle on the Gauss projective space has integral discriminant coefficient and line twists preserve it, this construction is not even a line-twisted Gauss pullback. It achieves the actual joint realization missing from the earlier controls.

**Full first-order action for its own ray (L074).** The matrix is invertible off $Y$, has locally free rank-two image on $Y$, and its cokernel is killed by $s$. Thus it resolves the supported spinor

$$
0\to(B^{-1})^{\oplus4}\xrightarrow{\Phi} B^{\oplus4}
\to E\to0,\qquad E=i_*(F\otimes M|_Y).
$$

The character is $4(\exp(S/4)-\exp(-S/4))=2S+S^3/48$. The opposite line bundles have degree-one Atiyah actions of opposite signs on invariant tangent vectors and identical scalar actions. If $\varphi:T\to W$ is the polarization isomorphism for $B$, their common degree-two annihilator consists of the ordinary kernel of exterior alternation, of dimension ten, and the six bivector directions adjusted by the scalar $-\Lambda^2\varphi(\pi)$. To transfer their vanishing to the supported sheaf requires more than K-theory.

For a triangle $A\to D_0\to E\xrightarrow{p}A[1]$, let a natural degree-two action vanish on $A$ and $D_0$. Suppose $\mathrm{Ext}^1(A,D_0)=\mathrm{Ext}^2(D_0,A)=0$. Naturality and exactness factor the action on $E$ as $fp$, and give $p[2]fp=0$. The second Ext vanishing makes precomposition by $p$ injective on maps from $A[1]$ to $A[3]$, hence $p[2]f=0$. The first Ext vanishing makes postcomposition by $p[2]$ injective on maps from $A[1]$ to $E[2]$, hence $f=0$. This proves the full annihilation on $E$. For the displayed resolution the two vanishings follow from ample and antiample line cohomology. The actual kernel thus contains sixteen dimensions. The scalar and ordinary contractions of the polarization first character give independent images of rank six each, so semiregularity compatibility yields the exact rank

$$
\mathrm{rank}(\mathrm{ob}_E)=\mathrm{rank}(c_{\mathrm{ch}(E)})=12.
$$

This is equality of kernels for this character, not the rank-20 secant character. All six required ordinary directions also lift the construction geometrically: they preserve $B$, the sections of $M$ lift by ample first-cohomology vanishing, and the relative map to the quadric pulls back the tautological Lagrangian bundle. There are actually ten polarization-preserving ordinary directions.

**Negative normal-cube control (L075).** Symmetric powers of $F$ retain actual operators and the ordinary lifts. The symmetric power of degree $d$ has rank $r=d+1$, trivial determinant and formal roots $(d-2j)x$ with $x^2=-S^2|_Y/16$. Summing squares and using the half-normal GRR multiplier gives

$$
\mathrm{ch}(i_*(\mathrm{Sym}^d F\otimes M|_Y))
=rS+\frac{r(4-d(d+2))}{96}S^3.
$$

Degree two, of rank three, gives $3S-S^3/8$. Thus even the negative sign of the supported cube correction can coexist with the actual paired operators and ordinary lifts. Full mixed annihilation for this associated bundle is not established by the spinor line resolution.

The positive construction has removed the previous joint-operator existence barrier on the genuine source. The exact secant correction is still independent of the normal cube direction. The new problem is to preserve this curved matrix compensation while introducing the prescribed independent $H^3$ contribution, and to verify the full mixed classes on the same object. No symmetric power or rescaling of the normal cube can supply the missing direction. Neither the rank-12 spinor control nor the rank-three sign control is the rank-20 target. The [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/9192716d274392f8bc31c35810f5f6fc4320d55c/work_packages/HC_R021_P4_QUADRATIC_SUPPORT_REPLAY.py) checks the whole matrix and frame identities, the Clifford square and trace block, the exterior ranks and twenty symmetric-power character identities. The continuum proof of geometric existence and full annihilation is separate. No Hodge case or independent certification is claimed.

### Weighted Clifford characteristic engineering and full mixed tests (L076–L079)

We now vary the symplectic ambient bundle rather than the normalized rank. Let $A,C$ be actual line bundles with rational RM-class first Chern classes $a=xD+yH$ and $c=uD+vH$. Set $V=A\oplus C\oplus A^{-1}\oplus C^{-1}$, with the symplectic form pairing opposite lines. Its trace-free self-adjoint bundle has five line summands, the trivial line and the four products $A^{\pm1}C^{\pm1}$. With $B^4=\mathcal O_X(S)$ and $M=B^2$, its section matrix $\Phi$ twisted by $M$ again satisfies $\Phi^2=sI$. Require the five section lines to be ample, and scale all discrete exponents so that they are globally generated. The zero-vector and isotropic incidences of L072 apply equivariantly. A general section therefore gives a new smooth support and an actual normalized spinor of rank two. The same Lagrangian quotient construction yields the resolution

$$
0\to V B^{-1}\xrightarrow{\Phi}V B\to E\to0.
$$

Its character is

$$
\mathrm{ch}(E)=2S+\frac{S^3}{48}+\frac S2(a^2+c^2).
$$

The new term can carry the independent secant direction. In the RM weights $a_{\rm RM},b_{\rm RM}$ with product one and sum $T$, define $P(x,y)=-3x^2-2Txy-y^2$ and $J(x,y)=-2xy-Ty^2$. Expanding $D(a^2+c^2)$ gives the exact two equations $P(x,y)+P(u,v)=k^2/8$ and $J(x,y)+J(u,v)=2q$. The first rational quadratic form has signature $(2,3)$ and is isotropic by Meyer's theorem. Its rational points are dense in the real quadric by rational parametrization. A real solution at zero secant correction has weights of $a$ equal to $k/\sqrt8$ and $-k/\sqrt8$, with $c=0$; the weight-polynomial Jacobian is invertible there, so small positive correction preserves the strict ampleness inequalities. Rational approximation on the quadric and clearing denominators give actual exact auxiliary secant data, with $q$ scaling quadratically. For example at $T=47$ take $(x,y)=(75,-3)$, $(u,v)=(15,-1)$, $k=200$, $q=5$, before further global-generation scaling. This establishes an auxiliary positive ray, not arbitrary prescribed $q$ or its square class. The nontrivial ambient symplectic transition terms also mean that the unweighted Hamiltonian gluing calculation cannot be transferred without a new proof.

**Full mixed failure of the weighted family (L078).** For any two-term line resolution, if every nonzero differential entry is a section of an ample line, naturality of $\alpha_E=0$ implies that the action on the target term factors through the differential shifted by two. Project to each target line: the reverse Ext group in degree two for each nonzero entry vanishes by antiample cohomology on the fourfold. Thus every target line's degree-two action would vanish. On the weighted factorization each of the two required mixed classes instead has a strictly positive scalar adjustment plus the square of the real line weight, in its independent RM plane. Both fail independently. The six ordinary directions do lift the lines and sections. The exact obstruction rank is 22, rather than the desired 20, throughout this exact auxiliary-character family. This does not determine the weighted contracted operators.

**Full mixed failure of the rank-three control (L079).** The actual quadratic orthogonal quotient of L075 has an ambient complex

$$
M^{-2}\xrightarrow{u}(M^{-1})^{\oplus5}
\xrightarrow{sI-uu^{\mathsf t}}M^{\oplus5}
\xrightarrow{u^{\mathsf t}}M^2,
$$

in degrees minus two through one, with sole cohomology the supported rank-three control in degree zero. Local projection onto the row $u^{\mathsf t}$ and the nowhere-zero hypothesis give exactness of the other terms. This complex is pulled back along the finite flat map to $\mathbb P^4$ given by the five ample sections. Write $R=f_*\mathcal O_X$; finite duality gives $R^*=R(5)$. The exterior Euler sequence and Serre duality give a sheaf map from $R$ to $\Omega^2_{\mathbb P^4}$ detecting any chosen nonzero class in $H^2(R)$. Tensor with the internal Hom complex. The leading diagonal action is a polynomial in the line exponent $j=-2,-1,1,2$, with constant scalar term, linear ordinary term and quadratic bivector term. After the detector, a nonzero leading diagonal is invariant under the orthogonal group of the universal complex. The first two possible incoming differentials are zero by the indicated cotangent-bundle cohomology vanishings. The third has source a subquotient of $H^4(\Omega^2(-4))$, dual to $H^0(\Omega^2(4))$. There is no invariant constituent there: the latter embeds in the tensor product of alternating two-tensors and symmetric two-tensors on the five-dimensional space. Sign changes of two axes force even index multiplicities, and a determinant-one exchange of the two alternating axes reverses every remaining possible coefficient. Reductivity then excludes a nonzero invariant incoming boundary. The full action can vanish only if all four diagonal line polynomials vanish. Interpolation forces zero scalar and bivector terms and the ten polarization-preserving ordinary directions are the exact kernel. Thus the actual obstruction rank is 18, while its own cohomological rank is 12. Both actual contracted Hamiltonian operators survive, but every nonzero adjusted bivector fails the full action. The original unweighted spinor retains its exact rank 12 for its own ray.

### Nonsplit cross-Ext controls and the exact source defect (L080–L083)

The previous one-sided factorization condition can always be realized by changing the presentation of an actual supported bundle. This observation separates a useful diagnostic from a genuine new deformation construction.

Let $E=i_*F_0$ with $F_0$ locally free on a smooth ample divisor. For a sufficiently large positive integer $n$, choose the evaluation resolution

$$
0\longrightarrow K\xrightarrow{d}Q\longrightarrow E\longrightarrow0,
\qquad Q=(P^{-n})^{\oplus m},
$$

where $P$ is the ample polarization line and $m=h^0(E P^n)$. Serre generation gives surjectivity; the local Cartier-divisor presentation makes $K$ locally free. Positive Serre vanishing makes the following map an isomorphism:

$$
\mathrm{Ext}^2(Q,K)\xrightarrow{d[2]\circ-}
\mathrm{Ext}^2(Q,Q).
$$

Thus every degree-two action $\alpha$ has a unique $t_\alpha$ with $d[2]t_\alpha=\alpha_Q$. The cross-Ext group has dimension $6m^2$ and nonzero target line actions give actual nonzero compositions. Dualizing the resolution and twisting by $Q$ gives

$$
0\to\mathrm{End}(Q)\to\mathrm{Hom}(K,Q)
\to\mathrm{Ext}^1_X(E,\mathcal O_X)\otimes Q\to0,
$$

where the last term denotes the sheaf Ext and is supported on the divisor. Negative twists of that locally free dual on the smooth threefold have vanishing first two cohomology groups by Serre duality. Therefore the induced map from $H^1(\mathrm{End}(Q))$ to $H^1(\mathrm{Hom}(K,Q))$ is an isomorphism.

**Exact full-action test (L081).** Define

$$
\Delta_\alpha=\alpha_K-t_\alpha d.
$$

The internal degrees of the derived self-Hom complex are minus one, zero and one. A primitive of a zero full action must have a closed lowest internal component; its differential gives the two diagonal identities $t_\alpha d=\alpha_K$ and $d[2]t_\alpha=\alpha_Q$. Conversely if both identities hold, remove the two diagonal cohomology classes and their exact representatives. The remaining internal degree-one component is a closed first-cohomology class of $\mathrm{Hom}(K,Q)$, removed by the dual-sequence isomorphism just proved. Thus

$$
\alpha_E=0\quad\Longleftrightarrow\quad\Delta_\alpha=0.
$$

There is also an intrinsic identification of the complete self-Ext group in degree two with the kernel of postcomposition from $\mathrm{Ext}^2(K,K)$ to $\mathrm{Ext}^2(K,Q)$, by the two long exact sequences. The trace of $\Delta_\alpha$ is the difference of the two ambient action traces, so vanishes on every cohomologically annihilating direction. This is an exact trace-free source-side test, not just a necessary factorization.

**Positive and negative nonsplit controls (L082).** Apply the evaluation resolution to the unweighted spinor. For each of its six own adjusted bivectors the full action is zero by L074, while the line action on $Q$ is nonzero for $n>k/4$ (it is the polarization exterior action multiplied by $n^2-(k/4)^2$). Hence both nonzero compositions of $t_\alpha$ realize the two ambient actions. This is an actual two-sided cancellation in a nonsplit presentation, but the underlying bundle and ray have not changed. Applying the same construction to the weighted exact auxiliary target gives complete codomain cancellation but two independent nonzero trace-free source defects. For the rank-three control there are six such defects on its own cohomological kernel.

The new kernel bundle cannot be filtered by lines with classes in the rational span of $D,H$. Distinct actual lines of this class have zero first Ext: nontrivial numerically trivial lines are acyclic and nonzero class differences have even abelian index. Line-filtered bundles thus decompose across line types into trivial-line extensions twisted by the corresponding lines. Any block injecting into $Q$ must have either an ample target-to-source line difference or the identical line type. In the latter case its determinant is trivial after twisting; a nonzero maximal minor into the trivial bundle is constant and gives a trivial summand, which can be canceled. All residual blocks would then have antiample reverse Ext vanishing in degree two, contradicting the isomorphism above for the nonzero remaining $Q$. This proves departure from the RM-line-filtered category, not stability or indecomposability.

**Uniform symmetric-shift exclusion (L083).** Suppose $V$ is any such RM-line-filtered ambient bundle and $V B^{-1}\to V B$ presents an exact negative secant object. Select a line-type block of maximal polarization degree in $V$. In the codomain it has strictly greater degree than every domain block. A nonzero incoming map requires an ample line difference, by the line filtration and the RM weights; hence the reverse second Ext vanishes. The full-action factorization would force the action on this selected codomain block to vanish. Its trace on either pure mixed class is the rank times the positive scalar adjustment plus square of the real line weight. Independent planes exclude all nonzero mixed combinations, even adding ordinary generators. The full rank is therefore at least 22, including for unipotent ambient extensions. No full Neron-Severi assumption or ordinary-lift hypothesis is required for this bound. The next construction must genuinely change the ambient curvature beyond this filtered category or change the intrinsic bundle, rather than merely make a cross-Ext group nonzero. It must eliminate the two source defects on the same prescribed secant object. Exact target rank 20, transport, family coverage and certification remain open.

### Simple fixed-rank nonsplit ambient factorizations (L084–L087)

The general evaluation transfer of L080–L082 is now available at fixed small ambient rank, and the simple controls can be proved simple without a stability conjecture. These are refinements of the presentation-level mechanism, not a new underlying rank-20 object.

**Arbitrary line-filtered two-term presentations (L084).** Restrict the rational classes of the line subquotients to the span of the two RM polarizations $D,H$, allowing arbitrary numerically trivial twists. Distinct actual line types have zero first Ext by the even abelian index or numerical-trivial acyclicity. Thus a line-filtered bundle splits into sectors of actual line types, each tensored with a bundle filtered by trivial lines. Between distinct sectors a nonzero map requires an ample line difference, so its reverse second Ext is zero. If a degree-two action on a two-term complex vanishes, its lowest internal-degree primitive supplies a single reverse class $t$ with both diagonal identities. Take the trace sector by sector. Cross-sector contributions vanish, and within-sector compositions cancel by cyclic trace. The multiplicities of each line type in the two terms must agree whenever the action on that line is nonzero. For any nonzero combination of the two target mixed classes, even after adding the six ordinary classes, the line action is nonzero: the pure RM coefficients are a positive target scalar plus a squared real slope. Equal multiplicities force the entire K-theory difference to vanish. Thus no nonzero target character can occur with full mixed annihilation in this class of two-term complexes. This extends the symmetric-shift exclusion of L083. It covers every line filtration if the full Neron-Severi space is block-scalar; that stronger hypothesis is not inferred from RM.

**Simplicity of the supported controls (L085).** For the unweighted spinor, the negative reverse Hom and first Ext vanish. Its endomorphisms are constant pairs intertwining the five Clifford coefficient matrices. The five sections are independent by the finite-map dimension argument. The four products of the first Clifford matrix with the other matrices generate the entire four-by-four matrix algebra: their sixteen square-free products are trace-orthogonal and independent. The commutant consists only of scalars. For a nonempty open family of weighted exact auxiliary spinors, the two polarization weights and their sum and difference can all be chosen mixed. The strict inequalities in L077 persist under small real perturbations and rational approximation on the arithmetic quadric. The four line types then have zero off-diagonal Hom, and all reverse first Ext groups vanish by the even index. The five nonzero Clifford coefficients give a connected graph of diagonal intertwiners, so again only the common scalar survives. These are actual simple supported objects; the weighted example still has rank 22, not rank 20.

**Fixed rank and genuine nonsplitting (L086).** On a smooth supporting threefold take a sufficiently negative ambient line $T$ and a supported bundle $E=i_*J$ of rank $r$ on that support. Positive twisting makes $J\otimes T^{-1}|_Y$ globally generated with no higher cohomology. A general space of $r+3$ independent sections generates it everywhere, because the rank-drop incidence has codimension four. Write the resulting exact sequence

$$
0\to P_0\xrightarrow{d} P_1=V\otimes T\to E\to0,
\qquad \dim V=r+3.
$$

The kernel is locally free of that same rank. Since the support equation annihilates the quotient, it defines a unique reverse map $g:P_1\to P_0(S)$ satisfying both twisted matrix factorization identities $d(S)g=sI$ and $gd=sI$.

The forward second Ext map from $\mathrm{Ext}^2(P_1,P_0)$ to $\mathrm{Ext}^2(P_1,P_1)$ is an isomorphism by positive Serre vanishing. Divisor duality and Serre duality give the reverse precomposition isomorphisms in degrees zero, one and two. The total self-Hom spectral sequence has only three internal columns. In total degree two the outer two graded pieces vanish, leaving the diagonal row modulo reverse compositions. Subtract the unique reverse class that cancels the codomain action. This gives the exact source defect of L081,

$$
\Delta_\alpha=\alpha_{P_0}-t_\alpha d,
\qquad d[2]t_\alpha=\alpha_{P_1}.
$$

The full action on $E$ is zero exactly when this defect is zero. There is no residual derivative test under these high-negative presentation hypotheses. This is another proof of the existing transfer, not an additional independent annihilation result.

The kernel is nonsplit even without the RM hypothesis. If it split into lines, the degree-zero reverse precomposition isomorphism and nonzero columns would force each column to be a constant vector times the unique section of a line. Generic invertibility diagonalizes these columns by a constant basis change. The reduced smooth support and locally free quotient of rank $r$ force exactly $r$ of them to vanish along that divisor, and the remaining three to be isomorphisms. The latter contradict independence of the generating sections. Moreover, every endomorphism of the kernel uniquely extends to a constant matrix on the codomain, again by the degree-zero isomorphism. It descends to an endomorphism of $E$ preserving the generator subspace, and the converse follows by restriction. This identifies the endomorphism algebra of the kernel with the stabilizer algebra of that subspace in $\mathrm{End}(E)$. In particular a simple supported object gives a simple ambient kernel.

**Actual fixed-rank controls (L087).** For both simple supported spinors the ambient rank is five and the cross-Ext dimension is $6\cdot5^2=150$. For the original spinor choose the negative twist with magnitude larger than $k/4$. All six nonzero adjusted bivectors of its own ray have nonzero codomain action, hence nonzero reverse classes. The full annihilation of L074 supplies both diagonal identities, with both compositions nonzero. On the weighted exact auxiliary secant object the two target mixed classes also have genuine nonzero codomain compensation, but the two trace-free source defects are independent by L078 and the exact transfer. The supported objects themselves are unchanged, and the weighted rank is still 22. These controls establish that neither simplicity, nonsplitting nor making cross-Ext compositions nonzero is enough. The next construction must change the actual supported geometry to kill both source defects, while preserving the required characteristic class.

```text
HC-R021: algebraic Weil component on the chosen deformation family
  -> Markman source and nonzero Weil projection           imported
  -> L006/L007: 8 annihilator directions                 Solve
  -> L014/L015: exposed support / rank-one routes fail    Solve
  -> L016/L017: exact discriminant boundary               Solve
  -> L018/L019: actual rank-two bundle + 6 lifts           Solve
  -> L020: nonsimplicity established                     Solve
  -> L021: pointwise rational isogeny bridge              Solve
  -> L022: restriction-cokernel test                     Solve
  -> L023: both mixed classes independent; rank 22        Solve
  -> L024: intrinsic monad, exact character + 6 lifts    Solve
  -> L025: incident-residue obstruction, split family    Solve
  -> L026: both nonextendable residues necessary         Solve
  -> L027: exact coupled boundary equation               Solve
  -> L028: actual nonzero paired residues, split control Solve
  -> L029: stable ambient RM flatness obstruction         Solve
  -> L030: exact relative operator composition calculus   Solve
  -> L031: genuine RM one-direction intrinsic control     Solve
  -> L032: two-level line family excluded                 Solve
  -> L033: reverse morphism trace radical                 Solve
  -> L034: exact-character common-twist family excluded   Solve
  -> L035: actual compatible radical maps                 Solve
  -> L036: exact-character radical family excluded        Solve
  -> L037: exact ordered tower operator criterion         Solve
  -> L038: all-depth normal-line Lie rigidity             Solve
  -> L039: invariant-generator cotangent obstruction       Solve
  -> L040: cotangent–tangent exterior cup obstruction      Solve
  -> L041: paired Hamiltonian category, constant rank     Solve
  -> L042: non-horizontal modification boundary test      Solve
  -> L043: simple nonsplit two-operator zero-Chern control Solve
  -> L044: primitive RM comparison line geometry           Solve
  -> L045: exact-character simple paired comparison       Solve
  -> L046: line cohomology cancellation selection        Solve
  -> L047: sector trace obstruction                       Solve
  -> L048: exact elementary-transform first-jet criterion Solve
  -> L049: actual higher-rank joint cup realization        Solve
  -> L050: quotient-residue trace obstruction              Solve
  -> L051: joint residue annihilator law                  Solve
  -> L052: one-direction matrix cup control              Solve
  -> L053: generic geometric generator threshold         Solve
  -> L054: actual intrinsic common-annihilator geometry Solve
  -> L055: actual paired intrinsic determinantal pencil Solve
  -> L056: exact fiber-class target and auxiliary pencil Solve
  -> L057: intrinsic pencil relative obstruction space Solve
  -> L058: dual global polar-lifting obstruction       Solve
  -> L059: determinant-preserving final jet map         Solve
  -> L060: high-positive jet elimination and evaluation Solve
  -> L061: moving nonzero-Chern Bott pencil family       Solve
  -> L062: exact one-direction and normal-monad bound    Solve
  -> L063: actual nonsplit two-block variation          Solve
  -> L064: indecomposable middle pairing obstruction    Solve
  -> L065: actual curved middle full scalar endpoint span Solve
  -> L066: nested matrix compatibility                 Solve
  -> L067: exhaustive canonical inner-block certificate Solve
  -> L068: full Atiyah line detection and jumping divisor Solve
  -> L069: regular-boundary monads excluded             Solve
  -> L070: actual complete endpoint matrices              Solve
  -> L071: full middle equation obstruction             Solve
  -> L072: actual paired quadratic orthogonal quotient Solve
  -> L073: actual non-Gauss rank-two paired spinor       Solve
  -> L074: full rank12 for own spinor character          Solve
  -> L075: negative normal-cube paired control           Solve
  -> L076/L077: weighted exact auxiliary secant spinor  Solve
  -> L078: weighted full rank22                         Solve
  -> L079: rank-three full rank18                       Solve
  -> L080/L081: nonsplit exact source-defect criterion  Solve
  -> L082: actual two-sided cross-Ext controls           Solve
  -> L083: RM-line-filtered symmetric-shift exclusion   Solve
  -> L084: arbitrary RM-line-filtered two-term exclusion Solve
  -> L085: simple actual spinor controls                Solve
  -> L086: fixed-rank simple nonsplit presentation       Solve
  -> L087: actual fixed-rank cross-Ext controls          Solve
  -> simultaneous fixed-source target / Route G            OPEN
  -> all-orders transport or an adequate alternative      OPEN
  -> algebraic Weil class on the target component         OPEN
```

The rank-two representative changes the search from an existence problem for numerical Chern data into a specific test of an actual sheaf. The general-position construction is not a rank-20 representative: L023 excludes it exactly. L024/L025 similarly construct and reject a distinct positive split monad mechanism; the next object must avoid both failures.

## Claim boundary

### Support route and debt audit

For $E=i_*F$ with smooth divisor support and locally free $F$, the sheaf Ext groups occur in degrees zero and one. The remaining global Ext degree two can receive contributions from $H^2(Y,\mathrm{End}F)$ and $H^1(Y,\mathrm{End}F\otimes L)$, subject to the local-to-global differential. In particular local splitting does not establish global vanishing. The mixed directions include a bivector component; extending a curve through an ordinary commutative deformation is not a test of this deformation.

| Debt | Completion test |
| --- | --- |
| A3-MIX | L076/L077 give actual weighted exact auxiliary character; L078 rank22, L079 rank18 for rank-three sign control. L080–L082 exact source-defect criterion, nonzero two-sided cancellation for the original spinor, two trace-free mixed defects for the weighted object. L084 extends L083 to arbitrary RM-line-filtered two-term complexes. L085–L087 prove simplicity and fixed ambient rank five for both controls, with exact source-defect test and independent weighted defects. Change the supported object, eliminate both defects on prescribed target |
| A3-SIMPLE | Negative for the constructed family by L020; supply a substitute only if the applicable transport theorem requires simplicity |
| A3-CM-MARK | Pointwise rational comparison supplied by L021; integral marking and global family coverage not claimed |
| A2 | Establish the all-orders stability needed for algebraicity transport after positive first-order evidence |
| G3/G6 | Retain the distinct weak equivariant semiregularity route and bind explicit family coverage |

## Trust quartet

**Proved:** internally proved under the stated classical and source hypotheses: L012–L083, including the restricted constructions and the earlier six object-level lifts, nonsimplicity, rational-isogeny comparison, Serre and monad obstructions, coupled residue criterion, split-control realization, stable ambient RM exclusion, relative extension operator calculus, intrinsic one-direction control, two-level line-family exclusion, reverse trace radical, exact-character common-twist obstruction, compatible radical maps, the subquotient factorization obstruction, exact ordered tower calculus, all-depth Lie rigidity, the invariant-generator and cotangent–tangent exterior obstructions, the paired Hamiltonian category, non-horizontal modification bound and actual simple zero-Chern control, primitive RM line criterion, exact-character simple paired comparison, conditional line selection and sector trace obstruction, exact elementary-transform first-jet criterion, actual higher-rank joint cup realization and quotient-residue trace obstruction, joint annihilator law, one-direction matrix cup control generic geometric generator threshold, intrinsic common-annihilator control, actual intrinsic paired pencil exact rank-two fiber-class reduction, relative pencil obstruction space, global polar-lifting dual test determinant-preserving jet map, high-positive jet elimination, actual moving Bott pencils normal-monad cochain exclusion, actual nonsplit middle variation indecomposable endpoint pairing obstruction, curved middle full scalar span uniform nested compatibility certificate, full Atiyah line detection, regular-boundary exclusion, actual complete endpoint matrices full middle obstruction, actual paired quadratic support and spinor, full rank12 for own ray, negative normal-cube paired control, weighted exact auxiliary secant character and rank22, rank-three full rank18, nonsplit source-defect criterion and two-sided controls, RM-line-filtered symmetric-shift and arbitrary two-term exclusion, simple spinor and fixed-rank nonsplit controls. Checked: exact finite arithmetic and protected review/readback. Open: a different rank-20 object or separate equivariant route, global family coverage, all-orders transport and the restricted and general Hodge conjectures. External verification: imported source and classical geometry theorems; independent evidence required for MATHCERT certification or external theorem promotion. No novelty or priority claim. The November 2026 [Bhattacharjee–Bhattacharya preprint](https://www.preprints.org/manuscript/202611.0672/v1) overlaps earlier local negative results and notes the remaining divisorial-bundle route. It is not certification of our proofs.

## Challenge ladder

| Stage | Exercise or research duty | Completion test |
| --- | --- | --- |
| Exercise | Compare the point class on $\mathbb P^1$ with the middle-degree question on a fourfold | Explain why a divisor theorem is not a codimension-two theorem |
| Exploration | Compute the trace of a commutator of finite matrices | Explain the exact contradiction over dual numbers when $c\ne0$ |
| Fixture | Expand $D^2H,DH^2$ using the two blocks; replay the 122-piece example | Both rational coefficients agree, not merely a single degree |
| Lemma candidate | Verify the normal determinant of an intersection of complementary divisors | Adjunction gives the required subcanonical condition |
| Open direction | Genuine non-line-filtered ambient curvature or changed intrinsic bundle | Both trace-free source defects vanish on prescribed exact secant object; all eight relations |
| Certification path | Package a precise claim and its dependencies for independent MATHCERT evidence when justified | No status promotion from CI or finite computations |

## First executable step

L076–L079 achieve the weighted exact auxiliary secant character but find rank22, and evaluate the rank-three control at rank18 rather than its own cohomological rank12. L080–L083 give actual nonsplit two-sided cancellation for the original spinor and an exact source-defect test: the weighted object still has two independent trace-free mixed defects. Symmetric-shift RM-line-filtered ambient bundles are excluded. Construct genuinely different ambient curvature or intrinsic geometry and eliminate both defects on the prescribed exact secant object. Do not mistake a new presentation or auxiliary ray for target realization. Earlier conditional hypotheses remain explicit. Other supports and Route G remain open. A positive first-order result would still require all-orders transport and family coverage.

## Bibliography and source audit

- [L084–L087: simple fixed-rank nonsplit ambient factorizations](https://github.com/grandchallenge/MATHSOLVE/blob/70259d9f58a60ef6f500e4298be7b392ba43f9a3/work_packages/HC_R021_P4_NONSPLIT_AMBIENT_EXT_TRANSFER.md); [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/70259d9f58a60ef6f500e4298be7b392ba43f9a3/work_packages/HC_R021_P4_NONSPLIT_AMBIENT_EXT_REPLAY.py).

- [L076–L079: weighted Clifford engineering and full mixed tests](https://github.com/grandchallenge/MATHSOLVE/blob/2e2bf950c72ae3e65aeddfd0fc44612d1d31f944/work_packages/HC_R021_P4_WEIGHTED_CLIFFORD_FULL_MIXED.md); [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/2e2bf950c72ae3e65aeddfd0fc44612d1d31f944/work_packages/HC_R021_P4_WEIGHTED_CLIFFORD_REPLAY.py).
- [L080–L083: nonsplit cross-Ext controls and exact source defect](https://github.com/grandchallenge/MATHSOLVE/blob/1937e7e5c7c497c9b523c2b57de4a1d6ebf12e16/work_packages/HC_R021_P4_NONSPLIT_SOURCE_DEFECT.md); [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/1937e7e5c7c497c9b523c2b57de4a1d6ebf12e16/work_packages/HC_R021_P4_NONSPLIT_SOURCE_DEFECT_REPLAY.py).

- [L072–L075: actual paired quadratic support and spinor](https://github.com/grandchallenge/MATHSOLVE/blob/9192716d274392f8bc31c35810f5f6fc4320d55c/work_packages/HC_R021_P4_QUADRATIC_SUPPORT_SPINOR.md); [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/9192716d274392f8bc31c35810f5f6fc4320d55c/work_packages/HC_R021_P4_QUADRATIC_SUPPORT_REPLAY.py).

- [L068–L071: full Atiyah line detection and actual complete endpoint matrices](https://github.com/grandchallenge/MATHSOLVE/blob/118858a507c7869751b6a662b81a331556cafbcd/work_packages/HC_R021_P4_GAUSS_LINE_DETECTION.md); [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/118858a507c7869751b6a662b81a331556cafbcd/work_packages/HC_R021_P4_GAUSS_LINE_REPLAY.py).

- [L065–L067: curved middle endpoint realization and uniform nested compatibility](https://github.com/grandchallenge/MATHSOLVE/blob/3c97daa94498d879ff0323712837f32befa95a58/work_packages/HC_R021_P4_CURVED_MIDDLE_NESTED_COMPATIBILITY.md); [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/3c97daa94498d879ff0323712837f32befa95a58/work_packages/HC_R021_P4_CURVED_MIDDLE_REPLAY.py).

- [L063/L064: actual nonsplit symplectic middle variation](https://github.com/grandchallenge/MATHSOLVE/blob/0ead325985d0f37a22855dfb26a0e8e0eae7c439/work_packages/HC_R021_P4_NONSPLIT_MIDDLE_VARIATION.md); [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/0ead325985d0f37a22855dfb26a0e8e0eae7c439/work_packages/HC_R021_P4_NONSPLIT_MIDDLE_REPLAY.py).

- [L060–L062: actual pencil variation and moving Bott controls](https://github.com/grandchallenge/MATHSOLVE/blob/5bb4627d8e87af4296977485e7c1073cbb2f42c1/work_packages/HC_R021_P4_PENCIL_VARIATION_BOTT_CONTROLS.md); [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/5bb4627d8e87af4296977485e7c1073cbb2f42c1/work_packages/HC_R021_P4_PENCIL_VARIATION_REPLAY.py).

- [L057–L059: intrinsic pencil obstruction spaces and determinant-preserving jets](https://github.com/grandchallenge/MATHSOLVE/blob/2627472be5d3fa05696a5e0ac412f96bbb0e67ad/work_packages/HC_R021_P4_INTRINSIC_PENCIL_OBSTRUCTION_SPACES.md); [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/2627472be5d3fa05696a5e0ac412f96bbb0e67ad/work_packages/HC_R021_P4_PENCIL_OBSTRUCTION_REPLAY.py).

- [L054–L056: intrinsic annihilators and special determinantal pencils](https://github.com/grandchallenge/MATHSOLVE/blob/8664e367c413f990abaa8c388505a04f79994c32/work_packages/HC_R021_P4_INTRINSIC_DETERMINANTAL_PENCILS.md); [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/8664e367c413f990abaa8c388505a04f79994c32/work_packages/HC_R021_P4_INTRINSIC_PENCIL_REPLAY.py).

- [L051–L053: joint residue annihilation and geometric generator threshold](https://github.com/grandchallenge/MATHSOLVE/blob/45d9e698e2c8772f2843cae436770be51b00f1ed/work_packages/HC_R021_P4_JOINT_RESIDUE_ANNIHILATION.md); [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/45d9e698e2c8772f2843cae436770be51b00f1ed/work_packages/HC_R021_P4_JOINT_RESIDUE_REPLAY.py). The uniform first-jet separation used here has an elementary proof above; terminology also appears in [Pareschi–Popa, Regularity and Generic Vanishing on Abelian Varieties](https://people.math.harvard.edu/~mpopa/papers/reg3.pdf).

- [L049/L050: higher-rank joint cup realization and residue trace obstruction](https://github.com/grandchallenge/MATHSOLVE/blob/c41bc357649ef490ddcd0f15452dd80af06c0d44/work_packages/HC_R021_P4_HIGHER_RANK_CUP_RESIDUE.md); [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/c41bc357649ef490ddcd0f15452dd80af06c0d44/work_packages/HC_R021_P4_HIGHER_RANK_CUP_REPLAY.py).

- [L046–L048: cancellation sectors and elementary-transform jets](https://github.com/grandchallenge/MATHSOLVE/blob/3e87b9adb8717842977a6d54c1c463545add98fd/work_packages/HC_R021_P4_CANCELLATION_SECTORS_AND_JETS.md); [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/3e87b9adb8717842977a6d54c1c463545add98fd/work_packages/HC_R021_P4_CANCELLATION_SECTORS_REPLAY.py).

- [L044/L045: primitive RM geometry and exact-character paired comparison](https://github.com/grandchallenge/MATHSOLVE/blob/97d6dc5707edc7d3f7a32f20997429dc28dd1e48/work_packages/HC_R021_P4_PRIMITIVE_RM_PAIRED_CONTROL.md); [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/97d6dc5707edc7d3f7a32f20997429dc28dd1e48/work_packages/HC_R021_P4_PRIMITIVE_RM_REPLAY.py). Classical arithmetic input: [Lagrange four-square theorem](https://mathworld.wolfram.com/LagrangesFour-SquareTheorem.html).

- [L041–L043: Hamiltonian category, intrinsic modification test and simple paired-operator control](https://github.com/grandchallenge/MATHSOLVE/blob/59d82dfa88bad9ae97b8786415c748e3ecea48a2/work_packages/HC_R021_P4_HAMILTONIAN_CATEGORY_MODIFICATIONS.md); [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/59d82dfa88bad9ae97b8786415c748e3ecea48a2/work_packages/HC_R021_P4_HAMILTONIAN_CATEGORY_REPLAY.py). Classical Tannaka reconstruction: [Deligne–Milne, Tannakian Categories](https://www.jmilne.org/math/xnotes/tc.html), LNM 900 (1982), Theorem 2.11.

- [L039/L040: intrinsic cotangent coupling and exterior rigidity](https://github.com/grandchallenge/MATHSOLVE/blob/b1cb378d6464e7d54d7a2fd2094d2049e6710a4c/work_packages/HC_R021_P4_COTANGENT_COUPLING_OBSTRUCTION.md); [exact exterior replay](https://github.com/grandchallenge/MATHSOLVE/blob/b1cb378d6464e7d54d7a2fd2094d2049e6710a4c/work_packages/HC_R021_P4_COTANGENT_COUPLING_REPLAY.py).

- [L037/L038: normal-line tower calculus and Lie rigidity](https://github.com/grandchallenge/MATHSOLVE/blob/eccee64ee1ee1529d1f3c35f20bf7e0a22556b0a/work_packages/HC_R021_P4_NORMAL_TOWER_LIE_RIGIDITY.md); [exact matrix replay](https://github.com/grandchallenge/MATHSOLVE/blob/eccee64ee1ee1529d1f3c35f20bf7e0a22556b0a/work_packages/HC_R021_P4_NORMAL_TOWER_REPLAY.py). Classical weight-string identities: [Representations of sl(2)](https://openmaths.org/courses/RT-LIE/RT-LIE-05.html); the needed opposite-weight identity is proved above.

- [L035/L036: compatible nilpotent reverse maps and subquotient obstruction](https://github.com/grandchallenge/MATHSOLVE/blob/d4c07fa6b02eca2c33a236bfe8fbd6035e957441/work_packages/HC_R021_P4_NILPOTENT_REVERSE_REALIZATION.md); [exact arithmetic replay](https://github.com/grandchallenge/MATHSOLVE/blob/d4c07fa6b02eca2c33a236bfe8fbd6035e957441/work_packages/HC_R021_P4_NILPOTENT_REVERSE_REPLAY.py).

- [L033/L034: reverse morphism trace radical and exact-character obstruction](https://github.com/grandchallenge/MATHSOLVE/blob/1cdcfd52339282913b7572faa7a9e42d6ef4e695/work_packages/HC_R021_P4_REVERSE_MORPHISM_TRACE_RADICAL.md); [exact arithmetic and trace replay](https://github.com/grandchallenge/MATHSOLVE/blob/1cdcfd52339282913b7572faa7a9e42d6ef4e695/work_packages/HC_R021_P4_REVERSE_MORPHISM_REPLAY.py).

- [L030–L032: relational extension calculus and genuine RM intrinsic control](https://github.com/grandchallenge/MATHSOLVE/blob/98f7932cbe8c240e9756585f5581978d8c5243d6/work_packages/HC_R021_P4_RELATIONAL_EXTENSION_REALIZATION.md); [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/98f7932cbe8c240e9756585f5581978d8c5243d6/work_packages/HC_R021_P4_RELATIONAL_EXTENSION_REPLAY.py).
- Illusie, Atiyah–conormal square-zero lifting obstruction; explicit statement and proof in [Deformations of modules and of their morphisms, Theorem 3.10](https://openmaths.org/courses/cotangent-complexes-and-deformations-in-ringed-topoi/deformations-of-modules-and-of-their-morphisms.html). Imported obstruction formula, not independent certification of the extension-specific deduction.

- [L028/L029: ambient residue realization and stable RM exclusion](https://github.com/grandchallenge/MATHSOLVE/blob/41ea6fc2a370f59ecf5140b8d5c86fc9677f318f/work_packages/HC_R021_P4_AMBIENT_RESIDUE_REALIZATION.md); [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/41ea6fc2a370f59ecf5140b8d5c86fc9677f318f/work_packages/HC_R021_P4_AMBIENT_RESIDUE_REPLAY.py).
- Huybrechts–Lehn, *The Geometry of Moduli Spaces of Sheaves*, Theorem 5.1.6; Uhlenbeck–Yau, CPAM 39 (1986), S257–S293; Ambrose–Singer, Trans. AMS 75 (1953), 428–443. Imported stable-bundle and holonomy inputs.
- [Recent rStation manuscript 127](https://rstation.ai/problems/hodge_conjecture/papers/127) reports exclusion of full semiregularity on RM secant classes. It explicitly leaves the weak/restricted condition open; not certification or a substitute for our target test.

- [Presentation-independent Hamiltonian residue coupling L026/L027](https://github.com/grandchallenge/MATHSOLVE/blob/84ec82cbf40863c47938b53af373af81bf967cd8/work_packages/HC_R021_P4_HAMILTONIAN_RESIDUE_COUPLING.md); [exact exterior algebra replay](https://github.com/grandchallenge/MATHSOLVE/blob/84ec82cbf40863c47938b53af373af81bf967cd8/work_packages/HC_R021_P4_HAMILTONIAN_RESIDUE_REPLAY.py).

- [Intrinsic monad construction and incident-residue obstruction L024/L025](https://github.com/grandchallenge/MATHSOLVE/blob/4ff51c73e432a8a48ef5d59ef14e6004517c29fe/work_packages/HC_R021_P4_INTRINSIC_MONAD_OBSTRUCTION.md); [exact arithmetic and projection replay](https://github.com/grandchallenge/MATHSOLVE/blob/4ff51c73e432a8a48ef5d59ef14e6004517c29fe/work_packages/HC_R021_P4_INTRINSIC_MONAD_REPLAY.py).

- [Exact general-position Serre rank-22 obstruction L023](https://github.com/grandchallenge/MATHSOLVE/blob/229a76ee86899511974ed9d86ed7189d9995ecab/work_packages/HC_R021_P4_SERRE_GENERAL_POSITION_RANK22.md).

- [Serre bundle endomorphisms, rational-isogeny bridge and mixed restriction test L020–L022](https://github.com/grandchallenge/MATHSOLVE/blob/c4066560032f74bfc12a0c5b4c25e9e173a5b187/work_packages/HC_R021_P4_SERRE_ENDOMORPHISM_AND_MIXED_TEST.md).

- [Current protected construction L018/L019](https://github.com/grandchallenge/MATHSOLVE/blob/38b83b5eefc04acd50d5d6b892d13b0f172048f1/work_packages/HC_R021_P4_SERRE_BUNDLE_CONSTRUCTION.md) and [exact arithmetic replay](https://github.com/grandchallenge/MATHSOLVE/blob/38b83b5eefc04acd50d5d6b892d13b0f172048f1/work_packages/HC_R021_P4_SERRE_BUNDLE_REPLAY.py).
- [Global partial-connection result L016/L017](https://github.com/grandchallenge/MATHSOLVE/blob/38b83b5eefc04acd50d5d6b892d13b0f172048f1/work_packages/HC_R021_P4_GLOBAL_PARTIAL_CONNECTION.md), [internal adjudication and source crosswalk](https://github.com/grandchallenge/MATHSOLVE/blob/38b83b5eefc04acd50d5d6b892d13b0f172048f1/work_packages/HC_R021_INTERNAL_ADJUDICATION_20261203.md).
- [Arbitrary-multiplicity local obstruction L014](https://github.com/grandchallenge/MATHSOLVE/blob/38b83b5eefc04acd50d5d6b892d13b0f172048f1/work_packages/HC_R021_P4_MULTIPLICITY_TRACE_OBSTRUCTION.md), [smooth-divisor defect obstruction L015](https://github.com/grandchallenge/MATHSOLVE/blob/38b83b5eefc04acd50d5d6b892d13b0f172048f1/work_packages/HC_R021_P4_DIVISOR_DEFECT_OBSTRUCTION.md).
- Eyal Markman, [Secant sheaves on abelian n-folds with real multiplication and Weil classes on abelian 2n-folds with complex multiplication, v1](https://arxiv.org/abs/2509.23079v1), historical source lock; [v2](https://arxiv.org/abs/2509.23079v2), concordance for Question 11.2.2 and Example 11.2.7, Lemma 11.2.8.
- E. Arrondo, *A home-made Hartshorne–Serre correspondence*, Rev. Mat. Complut. 20 (2007), 423–443; imported classical construction.
- [Selected theorem statement](https://github.com/grandchallenge/MATHSOLVE/blob/38b83b5eefc04acd50d5d6b892d13b0f172048f1/work_packages/HC_R021_CM4_EIGHTFOLD_CODIM2.md), [active theorem spine](https://github.com/grandchallenge/MATHSOLVE/blob/70259d9f58a60ef6f500e4298be7b392ba43f9a3/campaign_ledgers/HC-001/post_wp00_proof_obligation_dag.json), [current research handoff](https://github.com/grandchallenge/MATHSOLVE/blob/70259d9f58a60ef6f500e4298be7b392ba43f9a3/handoffs/HC-001/README.md), [live tracker](https://github.com/grandchallenge/MATH-PROGRAMME/issues/65#issuecomment-7620042600).

**Reader's next move:** use L080–L087 to test the full source defect on genuinely different supported geometry, not just obtain nonzero cross-Ext compositions or change a presentation. Require both actual operators, exact character and all eight relations on one object. Do not mistake an invariant Chern character for a deformable object.
