# GCL-ATG-001 | Which information costs admit a holographic interpretation?

Research programme • 31 December 2026 • Working deductions for review. No certification or priority claim.

Imagine four laboratories. They could share one common random label, or each pair could have a private link. Knowing how much information any one laboratory holds need not tell us which arrangement they used. The decisive observation is what happens when laboratories join forces.

We ask how far the planar price in [GCL's Arithmetic Tensor Geometry exposition](../../docs/oai26/arithmetic_tensor_geometry.md) can take us toward a spatial geometry and ultimately a gravitational law. The starting point is the Euclidean part of ATG. No transfer through arithmetic approximation, heights or period relations is assumed. All logarithms are base two. We keep three quantities separate throughout: a scalar price, an entropy for each region, and a metric on sites.

| Stage | Question | Current evidence | What would advance it |
|---|---|---|---|
| I | Can we integrate entanglement to recover a Euclidean price? | Yes for shared labels and their independent products. | Test tensors with interacting labels. |
| II | Which spectral prices have cut formulas? | Fixed positive mixtures of log flattening ranks on all tensors are classified below. | Test a common local optimization across cuts. |
| III | Which entropy vectors obey classical holographic inequalities? | Exact criterion below for independent shared labels with all sites visible. | Allow a hidden site and contraction. |
| IV | Can prices recover negative curvature? | Finite distance test below, conditional on the price interpretation. | Identify curvature and bound instability from noisy data. |
| V | Can price variations yield field equations? | Fixed rank data have a first-order obstruction. | Construct a differentiable region observable and a physical dictionary. |

These are progressively stronger ambitions. A graph entropy model alone gives neither a unique metric nor a spacetime.

## I. Sweep a line across the laboratories

For a finite planar support $I$ and integer $d\ge2$, let $D_I(d)=\sum_{j=1}^d\bigotimes_{i\in I}e_j$. Use trivial factors elsewhere. The planar price is $W(I)\log d$, where $W$ is half the convex hull perimeter, segment length for a pair, and zero for a singleton. This is the input from the [Euclidean construction](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf).

Normalize the tensor by $1/\sqrt d$. Across any split of its support the Schmidt coefficients are all $1/\sqrt d$ with multiplicity $d$. The entropy is therefore $\log d$ when split and zero otherwise. At fixed normal angle $\theta$, the offsets $t$ that split the support fill its projection interval up to endpoints. Cauchy's perimeter formula gives

$$
\frac12\int_0^\pi\int_{\mathbb R} S_{\theta,t}\,dt\,d\theta
=\frac12\int_0^\pi w_I(\theta)\,d\theta\,\log d=W(I)\log d.
$$

Here $w$ is projected width. For a segment of length $L$, integrating $L|\cos\theta|$ gives $2L$, fixing the factor. For a unit equilateral triangle and one bit the answer is $3/2$ in bit-length units. Independent tensor products on separate registers add both entropies and logarithmic spectral prices, proving the extension. The measure already contains the geometry. This calculation recovers a price from it.

## II. What fails when cuts are evaluated separately?

Fix at least two finite parties over the complex numbers with arbitrary finite local dimensions. Merge complementary cuts and discard trivial ones. For nonzero tensors put

$$
F(T)=\prod_c r_c(T)^{a_c},\qquad r_c(T)=\operatorname{rank}\operatorname{Flat}_c(T),\qquad a_c\ge0.
$$

A cut integral of log ranks exponentiates to this form because there are finitely many distinct partitions. A normalized spectral point must preserve direct sums and products, take value one on a unit, and be monotone under local linear restrictions.

**Claim.** With $F(0)=0$, this formula is a spectral point on the full domain exactly when one cut has weight one and all others have weight zero.

**Proof.** Adding two units forces $\sum a_c=1$. Let $E$ be a rank-two entangled pair with trivial factors elsewhere. Two distinct cuts disagree on whether some pair is split, since the equivalence relation of being on the same side determines the cut. Choose such a pair for two positive-weight cuts. The total separating weight $p$ lies strictly between zero and one. Flattening ranks add under partywise direct sum. Hence

$$
F(E\oplus 1)=3^p2^{1-p}>2^p+1=F(E)+F(1).
$$

Strictness follows by applying strict convexity of $x\mapsto\log_2(1+2^x)$ at zero and one. A single flattening rank satisfies all the axioms by ordinary matrix algebra. This proves both directions.

**Why Stage I survives.** Agreement on shared labels leaves the value on a direct sum undetermined. In particular any spectral extension matching those values must correct the mixture on the displayed direct sum. At $p=1/2$ the discrepancy is $\sqrt6-1-\sqrt2$. No claim about all possible integral representations follows.

**Next test.** For probability weights compare the rank average with the supremum of the weighted sum of von Neumann entropies over a *single* normalized local filtering of the tensor. On $E\oplus1$ a common block probability $q$ gives $h_2(q)+pq$, where $h_2$ is binary entropy. Its maximum is $\log_2(1+2^p)$ at $q=2^p/(1+2^p)$. This is attainable by rescaling a block. For any filtering the two branches may overlap, so the block calculation alone gives a lower bound on the unrestricted supremum. Check the domain of existing [quantum functionals](https://arxiv.org/abs/1709.07851) before claiming an extension, especially for crossing cuts. The [Hexagon manuscript, Propositions 2.1 and 2.9](https://hexagonmath.org/pdf/2612.01168v1) distinguishes the lower functional on wire products from failure of ordered upper functionals for crossing cuts. We ask about the lower optimization. The immediate case is four parties with equal weights on $AB|CD$ and $AC|BD$. Establish multiplicativity or exhibit a strict gain under joint filtering of two copies.

## III. A complete test for independent shared labels

Take a pure tensor product of normalized shared labels on supports $e$, with independent registers even at overlapping sites. All sites, including any purifier, are visible. Write $b_e=\log d_e$. For a region $X$,

$$
S(X)=\sum_{e\text{ meeting both }X\text{ and }X^c} b_e.
$$

For disjoint regions $A,B,C$ write $D$ for their complement. Inclusion and exclusion in $I_3=S(A)+S(B)+S(C)-S(AB)-S(AC)-S(BC)+S(ABC)$ gives

$$
I_3(A:B:C)=\sum_{e\text{ meeting all four regions}} b_e.
$$

Indeed a missing one of the first three regions cancels terms in pairs. If only $D$ is missing, purity on the other three cancels complementary terms. If all four are met the coefficient is $3-3+1=1$.

**Criterion.** These entropy vectors lie in the static holographic graph cone exactly when every positive support has size at most three. A larger support can be split among four regions, violating [monogamy](https://arxiv.org/abs/1107.2940). Conversely replace each pair by an edge of weight $b_e$ and each triple by a triangle with edge weights $b_e/2$. Every split triple cuts exactly two edges. Singletons contribute zero. The resulting boundary graph realizes all entropies simultaneously in the [graph model](https://arxiv.org/abs/1505.07839). This establishes entropy compatibility only. It says nothing about equality of states or the existence of a specified CFT dual.

A triple of dimension four and three independent binary pairs on its triangle give identical cut entropies and planar price. Their two-site reduced states differ. The triple gives a separable mixture, while the pairs retain an entangled pair. This is a control for any proposed reconstruction from cuts.

**One hidden site can change the verdict.** In a [hypergraph cut model](https://arxiv.org/abs/2002.05317) put weight $a\ge0$ on a shared edge joining four visible sites. Connect each to a hidden center by an ordinary spoke of weight $b\ge0$. Minimize over the center's side. A nontrivial region of size $n$ costs $a+b\min(n,4-n)$. Hence $I_3=4(a+b)-3(a+2b)=a-2b$. For $a\le2b$ replace the hyperedge and star by a complete graph with each edge of weight $a/2$ and residual spokes of weight $b-a/2$. Its cost is $an(4-n)/2+(b-a/2)\min(n,4-n)$, exactly the same for every region. Above that threshold monogamy fails. This is a statement about cut functions. The hidden center changes the model.

**Unequal spokes.** Order the weights $u\le v\le w\le z$. Put $t=\max(0,\min(2u,u+v+w-z))$. The exact threshold is $a\le t$. Indeed the star alone has singleton sum $u+v+w+\min(z,u+v+w)$ and the three distinct pair costs sum to $(u+v)+(u+w)+\min(u+z,v+w)$. Subtraction gives $-t$. The hyperedge adds $a$ to this difference.

For sufficiency let $S_i,S_{ij}$ denote the full singleton and pair costs. Put an edge of weight $(S_i+S_j-S_{ij})/2$ between every pair and add a new center with equal spokes $(t-a)/2$. Pair weights are nonnegative by subadditivity (union of minimizing singleton cuts). At site $i$ the incident pair weights sum to $S_i+I_3/2$ since the sum of its three pair costs is the sum over the three complementary splits. Adding the spoke gives $S_i$. Each pair then costs $S_i+S_j$ minus twice its direct edge weight, as required. Complements exhaust all remaining regions.

**Next test.** Move to five visible regions and a separate purifier. For a six-site star with one shared label, compare the five-party cyclic inequality against all grouped monogamy tests. Seek a separating weight vector or prove redundancy on this family.

## IV. Recover distance before claiming curvature

Assume the two-site price divided by $\log d$ is geodesic distance. Use four sites with central distances $r,r,r$, opposite distance $2r$ and equal remaining distances $s,s$. In a hyperbolic plane of curvature $-k^2$, the center is the midpoint and the third ray is perpendicular by symmetry. The right triangle law requires

$$
\cosh(ks)=\cosh^2(kr).
$$

A Euclidean plane instead requires $s=\sqrt2 r$. For $r=1$ and $k=1$, $s$ is about $1.5134$. Small triangles lose sensitivity since $s^2=2r^2+k^2r^4/3+O(k^4r^6)$. Fit one scale and predict another without refitting. A finite sample can reject an assumed model. It cannot fix the geometry outside the sample. Compare with [holographic integral geometry](https://arxiv.org/abs/1505.05515), where boundary intervals supply a measure on geodesics. An independently supplied hyperbolic measure would build in the desired conclusion.

## V. What can vary?

On an open set where each flattening has maximal rank, every fixed log-rank mixture is locally constant. Nonvanishing maximal minors stay nonzero under small perturbations. Even the normalized state $\sqrt q|00\rangle+\sqrt{1-q}|11\rangle$ has constant rank two for $0<q<1$, while its entropy derivative is $\log_2((1-q)/q)$. Thus rank data alone miss smooth first-order responses.

A viable replacement must specify a family of states, a boundary region map, a modular Hamiltonian and a metric perturbation. With natural logarithms the first test is $\delta S_B=\delta\langle K_B\rangle$ for all vacuum balls, $K_B=-\ln\rho_{B,0}$. Compare with the [holographic derivation](https://arxiv.org/abs/1312.7856) under its gravitational assumptions. An identity for a single scalar price cannot supply these regionwise data. No gravitational equation follows here.

## Replay and scope

Run `python3 check.py` in this directory. The script checks finite examples and the inclusion-exclusion coefficients. The proofs above carry the general statements. The first open comparison is the crossing-cut optimization in Stage II. Track the spectral price, cut profile and state separately in every example.
