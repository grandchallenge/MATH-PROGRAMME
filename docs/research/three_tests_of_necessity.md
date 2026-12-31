---
hide:
  - navigation
---

# Three tests of necessity

<p class="page-deck">A compact symmetry, a spectral anchor and a common affine subspace: three distinct mathematical advances in the research programme inspired by the architecture of impossibility.</p>

!!! info "Research status · 5 December 2026"
    These are protected exploratory mathematical records, with source-bound reconstruction and exact finite author-side checks where applicable. They are not independent mathematical certification, a new proof of RH or an unrestricted computational lower bound. [The Architecture of Impossibility](architecture_of_impossibility.md) supplies the methodological context. The three tracks retain distinct theorem contracts.

## I. RH-A26: how symmetry controls a singularity

The [independent reconstruction of the Alpöge–Claude submission](../domains/rh_a26_audit_explained.md) reached a subtle integrability question in [MATHFORGE #696](https://github.com/grandchallenge/MATHFORGE/pull/696). A local regularized pairing can be used only when two distinct families of integrals are finite. One measures inverse powers of group flag minors; the other involves character-weighted decay on a nilpotent subgroup.

A flag is a nested collection of subspaces. A minor records how a collection of vectors projects into a chosen coordinate system. Its determinant can approach zero even while the underlying group element remains well defined. An inverse power of that determinant can become arbitrarily large.

The proof does not require every determinant to be separated from zero. It requires the singularity to have sufficiently small integrated mass.

[The new reconstruction, MATHFORGE #698](https://github.com/grandchallenge/MATHFORGE/blob/c4e0e1a0334019ce8cac42d29cad584c640e62cf/docs/handoffs/RH_A26_D05_XI_RANK_ZERO_BASES_2026_12_05.md), isolates the first step of the actual source induction. At flag parameter zero the group is the indefinite unitary group with signature $(k,1)$, where $k\ge1$. It is not compact. The flag has one unit isotropic vector

$$
v=(e_1-e_{k+1})/\sqrt{2}.
$$

Isotropic here means that the indefinite Hermitian length is zero, not that the Euclidean length is zero. Write $H$ for the diagonal Hermitian form of signature $(k,1)$. The sole minor has absolute value $|v^*Hgv|$. Its permitted exponent satisfies $0<s<k$.

### Two averages, no extra decay cost

A vector of unit length chosen uniformly in complex dimension $k$ has first coordinate $Z$. For $k=1$, this coordinate lies on the unit circle; for larger $k$, it lies in the disk with density proportional to $(1-|z|^2)^{k-2}$. Near $z=1$, its density suppresses the inverse-power singularity.

The key constant is

$$
C_{k,s}=\sup_{0\le t\le1}
\mathbb E|1-tZ|^{-s}<\infty,\qquad 0<s<k.
$$

Indeed for $t\le1/2$ the denominator is bounded below. Otherwise $|1-tZ|\ge t|1-Z|$, because the real part of $1-Z$ is nonnegative. The circle integral is locally integrable for $s<1$; the disk integral is bounded by a radial integral with exponent $k-1-s$. This is precisely the permitted range.

One compact rotation of the positive coordinates controls angular singularity but not the possible contraction of the isotropic vector by a noncompact group element. A second rotation controls that contraction in expectation. The last row of a group element has components $(a,d)$ with $|d|^2-\|a\|^2=1$. Thus the parameter $\|a\|/|d|$ belongs to the interval on which the angular bound is uniform.

![Two compact angular averages control the same inverse minor of a noncompact group element.](../assets/necessity-tests/compact-averages.svg)

*Plate I. Schematic. Both rotations are genuine compact group averages, not independent approximations of the entire noncompact group. The uniform bound controls the integrated inverse minor; the diagram does not assert that the minor is pointwise separated from zero.*

With normalized compact Haar measure on $L=U(k)$ embedded in the positive block, the two estimates give

$$
\int_L\int_L |v^*H l g l'v|^{-s}\,dl\,dl'
\le 2^s C_{k,s}^2.
$$

The Frobenius norm of $g$ is unchanged by the compact rotations. Thus, using Haar invariance and nonnegative integration, the original weighted integral is bounded by

$$
2^s C_{k,s}^2\int_G \|g\|_F^{-A}\,d\mu_G(g).
$$

The source's existing group Haar decay hypothesis, GNIntSharp at the specified exponent, makes this finite. There is no extra power of the noncompact norm to pay for. The other base integral concerns a subgroup that is a singleton at this parameter, and is finite by the source NBase and finite compact mass hypotheses.

**What is established:** the two rank-zero bases of the actual flag-minor induction, conditional on those source Haar inputs. The new proof is conventional mathematical reconstruction, not a fresh Lean replay. The successor flag determinant identities, Heisenberg coordinate formula and measure preservation, one-step Haar recursion and the remaining normalization premises still require reconstruction. The rank-one multiplicity criterion cannot yet be applied unconditionally.

The architectural lesson is to average along the symmetry that preserves the resource estimate. Bounding a singularity pointwise can consume decay which the original problem cannot afford.

## II. Spectral realization: the missing anchor

The original GCL spectral programme aims to construct arithmetic operators intrinsically, without fitting a list of zeta zeros. The finite Connes–Consani–Moscovici determinant is even, entire of order at most one, and has real zeros under the source's admissibility assumptions. The [protected normalization and Route C lineage](../domains/RH_001_RESEARCH_GUIDE.md) fix its value at the imaginary boundary point $i/2$ to one half.

A family of these functions can nevertheless converge to zero on every compact subset of the open critical strip. A boundary value alone does not prevent spectral mass from escaping.

[The new Route C result](https://github.com/grandchallenge/MATHSOLVE/blob/a29555e2ebc61ff3b033caa93bbbc72c2fd16afc/work_packages/RH_INTERIOR_ANCHOR_SIGN_INCIDENCE.md) makes the missing condition quantitative.

### The anchor is a measurement of crowding

For clarity take a general positive anchor height $\eta$ and normalized value $c>0$. Let the even entire function $F$ have real zeros of paired multiplicities $m_x$, and possible origin multiplicity $2m_0$. R059's paired product gives the positive ratio at a second imaginary height $b$, with $0<b<\eta$:

$$
\frac{F(ib)}{c}=
\left(\frac b\eta\right)^{2m_0}
\prod_{x>0}\left(\frac{x^2+b^2}{x^2+\eta^2}\right)^{m_x}.
$$

Each factor is at most one. A crowd of zeros makes this ratio small, even though the boundary anchor never changes. Define the paired zero energy

$$
Q_\eta(F)=\frac{m_0}{\eta^2}+
\sum_{x>0}\frac{m_x}{x^2+\eta^2}.
$$

This is not the number of zeros in the whole plane. It is a convergent, weighted count in which nearby zeros contribute more.

Set $\Delta=\eta^2-b^2$. For each squared zero coordinate $y\ge0$,

$$
\log\frac{y+\eta^2}{y+b^2}
=\int_{b^2}^{\eta^2}\frac{dt}{y+t}.
$$

The integrand decreases in $t$. Bound by its endpoint values and sum over the multiplicities. Including the possible zero at the origin, we obtain

$$
\Delta Q_\eta(F)\le
\log\frac{c}{F(ib)}
\le\Delta Q_b(F)
\le\Delta(\eta/b)^2Q_\eta(F).
$$

Therefore a uniform positive lower bound on a single interior anchor is equivalent to uniform boundedness of the earlier R059 zero-energy quantity. That earlier compactness theorem gives locally bounded determinants on the whole complex plane. The interior anchor rules out collapse to zero.

The calculation concerns functions of order at most one with real zeros. Without those hypotheses, a lower anchor alone need not imply compactness. In the actual CCM family these hypotheses come from compact support and the source's finite admissibility theorem, not from RH.

At the concrete heights $\eta=1/2$ and $b=1/4$ the anchor is the ratio of two weighted integrals of the finite arithmetic state:

$$
F(i/4)=
\frac{\int_0^a f(x)\cosh(x/4)\,dx}
{2\int_0^a f(x)\cosh(x/2)\,dx}.
$$

It can be investigated before consulting any reference list of zeta ordinates.

### An obstruction, not just a sufficient criterion

If the paired zero energy tends to infinity, every interior imaginary value tends to zero. More strongly, the ratio between any two fixed positive imaginary heights below the boundary tends to zero. No scalar rescaling can then produce a nonzero locally uniform limit on the strip. A nonzero analytic limit of real-zero functions would have nonzero values at both nonreal points by Hurwitz's theorem, contradicting the ratio.

An older protected calculation, R065, showed divergence through strict interlacing with the unmodified scaling lattice. Its Proposition 4.1 has a particular sign premise on the Fourier coefficients. The unconditional wording of its later divergence statement must not be read as establishing that premise. The new argument gives a conditional obstruction to the sign sector, not an unconditional impossibility of the CCM research programme.

### A viable family must change its coefficient geometry

Write the real even Fourier coefficients as $c_j$ and define $\alpha_j=2(-1)^j c_j$. The secular function between the squared lattice points $w_j=(\pi j/a)^2$ is

$$
h(w)=c_0+\sum_{j=1}^{N}\alpha_j\frac{w}{w-w_j}.
$$

If consecutive nonzero residues have the same sign, the singular limits at the two ends of their intervening interval have opposite signs. Continuity forces a real zero between them. A zero Fourier coefficient gives a zero at its own lattice point instead. Beyond the truncation there are untouched lattice zeros.

![Equal-sign adjacent secular residues force a zero in their interval; a zero coefficient gives a lattice-point zero.](../assets/necessity-tests/sign-incidence.svg)

*Plate II. Schematic of three distinct zero-producing events. The horizontal axis represents increasing positive lattice coordinates. The indicated zeros are consequences of sign and orthogonality, not numerical predictions of zeta zeros. The drawn spacings and root positions are illustrative.*

Let $M=\min(N,\lfloor aT/\pi\rfloor)$ for a fixed positive spectral height $T$. Let $S_M$ count adjacent equal-sign nonzero residue pairs, $V_M$ count zero coefficients, and $Z_T$ count positive determinant zeros up to height $T$, with multiplicity. The intervals and lattice points are disjoint. Thus

$$
\begin{gathered}
S_M+V_M+(\lfloor aT/\pi\rfloor-N)_+\le Z_T,\\
Z_T\le (T^2+\eta^2)Q_\eta(F).
\end{gathered}
$$

If a cofinal family maintains a positive interior anchor, there can be only a bounded number of these events at each fixed height, even as the number of low lattice indices grows. Away from those exceptions the secular residues must alternate signs; equivalently, the raw Fourier coefficients keep their sign. The earlier all-positive residue sector cannot accomplish this.

This is a necessary condition, not a construction. Magnitudes and high-frequency energy still matter. The earlier untouched-tail condition from R062 also remains a constraint. The actual cofinal simple-even family, its uniform anchor, projective shape transfer and exact identification with Xi remain open.

Even if RH is taken as an explicitly hypothetical premise, these constructive obligations remain. We have not imported the external proof as an admitted GCL premise. An intrinsic spectral explanation would still need to construct the arithmetic object and establish its spectrum, multiplicities and domain.

## III. Structural Capacity Calculus: what shared gates must accommodate

The central challenge of [Structural Capacity Calculus](../scc.md) is to find lower bounds that survive arbitrary reuse of intermediate results. Counting every consequence of an operation as a separate operation is invalid.

A restricted side experiment makes the composition issue completely visible. Consider a Boolean circuit with several quadratic outputs. Each charged gate is a multiplication of two available functions; affine combinations and reuse are free. We ask how many gates the shared circuit must use.

### A common affine geometry

Start with the entire input cube. Initially every available function is affine. After a multiplication, take each current affine cell and split it according to the value of one operand. On each of the two resulting cells that operand is constant, and the product of it with the other affine operand is affine.

After $t$ multiplications the circuit admits a partition of the input cube into affine cells of codimension at most $t$, on each of which **all** its outputs are affine simultaneously. The same cells work for every output. This remains true for arbitrary intermediate functions and reuse.

For quadratic targets $q_i$, let their polar forms be

$$
B_i(u,v)=q_i(u+v)+q_i(u)+q_i(v)+q_i(0)
$$

over the two-element field. A restriction of $q_i$ to an affine cell with direction $U$ is affine exactly when the alternating form vanishes on $U\times U$. Consequently every cell direction must be isotropic for all the forms at once.

Write $d_{\rm common}$ for the maximum dimension of such a common subspace. Since a cell direction has dimension at least $n-t$,

$$
t\ge n-d_{\rm common}.
$$

The demand comes from the targets. The ceiling comes from the actual gate composition. Independently choosing an isotropic subspace for each target would miss the constraint entirely.

### A finite test which separates the bounds

Take six inputs and three target quadratics:

$$
\begin{aligned}
q_1&=x_0x_3+x_1x_4+x_4x_5,\\
q_2&=x_1x_3+x_1x_5+x_2x_4,\\
q_3&=x_0x_1+x_1x_5+x_2x_5.
\end{aligned}
$$

The three quadratic forms are independent. Their seven nonzero linear combinations have alternating ranks 4, 4, 6, 4, 6, 4, 6 in binary mask order. The standard scalar quadratic lower bound is half the polar rank, so even testing every linear combination gives a lower bound of three gates. Counting independent output directions also gives three.

But no three-dimensional input subspace is simultaneously isotropic for all three forms. There are exactly

$$
\frac{63\cdot62\cdot60}{7\cdot6\cdot4}=1395
$$

such subspaces, counted by their ordered bases and deduplicated. The [exact certificate](https://github.com/grandchallenge/MATHSOLVE/blob/25365ba246c84e73e71165210a307607d9156e9f/research/SCC-001/common_isotropic_capacity_replay.py) checks all of them; a two-dimensional common subspace exists. Thus the shared demand is at least four multiplications. An explicit six-gate implementation gives an upper bound; we have not established the exact optimum.

![Comparison of gate lower bounds 3, 3, 4 and explicit upper bound 6 for the six-input fixture.](../assets/necessity-tests/common-isotropic.svg)

*Plate III. Exact finite bound comparison for the declared multi-output fixture. The bars are integer gate counts; the gap between four and six is unresolved, not an observed distribution of circuit costs.*

### The obstruction survives errors

For a quadratic restricted to an affine cell, the maximum possible correlation in absolute value with an affine function is at most two to the power minus half the polar rank. This follows by squaring the character average: the inner average vanishes outside the radical of the alternating form. If the rank is at least two, every affine approximation disagrees on at least a quarter of that cell.

For every circuit with at most three gates, every cell has dimension at least three. At least one of the three target restrictions has nonzero polar rank on each cell. Therefore the entire vector of outputs is wrong on at least a quarter of the uniform input cube. Different cells may have different failing output coordinates; averaging over the actual disjoint cell masses preserves the same bound.

This is a stronger statement than the existence of a single failing input. The exact lower bound carries a robust error margin. See the [full mathematical record](https://github.com/grandchallenge/MATHSOLVE/blob/25365ba246c84e73e71165210a307607d9156e9f/research/SCC-001/COMMON_ISOTROPIC_CAPACITY.md) for the general rank-dependent error bound and all hypotheses.

We have not transferred this theorem to the canonical single-output SAT problem. An arbitrary circuit computing a single output need not compute auxiliary quadratic outputs chosen by an analyst. The next task is to derive truly necessary simultaneous constraints on its actual shared computation. Even the maximum codimension is at most the input dimension, so this invariant alone cannot yield a superlinear lower bound.

## IV. What the three tests reveal

The mechanisms are not the same theorem. Their useful commonality is that a global claim must respect the structure of its actual mathematical representation.

| Track | Decisive structure | Remaining boundary |
| --- | --- | --- |
| RH-A26 | Two compact rotations control an integrated inverse minor without losing decay | Higher flag-minor recursions and Haar normalization |
| Spectral realization | The interior anchor controls weighted real-zero accumulation; coefficient incidence exposes necessary zero production | Actual cofinal admissible family, anchor and shape |
| SCC | A common affine partition forces simultaneous isotropy, even under reuse | Necessary simultaneous constraints for one output |

Reproduce the bounded algebraic fixtures from the protected Python sources: [spectral ratios and secular signs](https://github.com/grandchallenge/MATHSOLVE/blob/a29555e2ebc61ff3b033caa93bbbc72c2fd16afc/scripts/rh_interior_anchor_incidence_check.py) and [common-isotropic capacity](https://github.com/grandchallenge/MATHSOLVE/blob/25365ba246c84e73e71165210a307607d9156e9f/research/SCC-001/common_isotropic_capacity_replay.py). Run each with Python 3; neither requires third-party packages, reference zeros or large compute. The spectral replay checks 324 rational products and 243 secular coefficient patterns. The SCC replay checks all 1,395 three-spaces, seven ranks, 267,840 correlations and the six-gate upper-bound witness on all 64 inputs. The analytic proofs are distinct from the finite checks.

**Next actions:** reconstruct the actual Heisenberg flag-minor coordinate identity, measure the interior anchor and coefficient-incidence of an explicitly admissible CCM schedule with rigorous interval control, and investigate target-forced joint constraints for the canonical single-output SCC model. Each requires separate evidence. The present results do not authorize certification, a new dispatch, or an uncontrolled numerical campaign.

## V. From simultaneous constraints to an obstruction to extension

*Continuation, 6 December 2026.* The multi-output example in Section III exposed a genuine common demand, but a single-output circuit does not have to calculate separately the outputs that an investigator would like to inspect. The [protected continuation in MATHSOLVE #1487](https://github.com/grandchallenge/MATHSOLVE/pull/1487) addresses this distinction using an actual single-output target. It establishes a stronger finite lower bound and an exact local compatibility theorem, with no claim of a general SAT lower bound.

### Encode the constraints without requiring auxiliary outputs

Introduce three selector bits and retain the quadratic forms from Section III. The single cubic function is

$$
f(x,y)=y_1q_1(x)+y_2q_2(x)+y_3q_3(x).
$$

For every fixed selector value, the resulting quadratic has polar rank at most six and can be computed using at most three products. Yet one circuit implementing the cubic must be correct simultaneously across all selector settings. The challenge is to extract a necessary condition for that circuit without pretending that it explicitly calculates each quadratic.

The affine partition theorem supplies the connection. Every circuit with $t$ products has a partition of its full input space into cells of codimension at most $t$ on which its output is affine. For a cell of direction $W$ through $(x_*,y_*)$, write $U=W\cap X$ for the pure input directions and $V$ for the projection of $W$ onto the selector space. The dimension identity is $\dim W=\dim U+\dim V$. If the cell is compatible with the target, the selected polar form $B_{y_*}=\sum_i y_{*i}B_i$ vanishes on pairs in $U$. Moreover every $v\in V$ must annihilate every vector $(B_i(u,u'))_i$ for $u,u'\in U$; these are the mixed third differences of the cubic.

Let $r(U)$ denote the rank of that collective span. Then $\dim V\le m-r(U)$, where $m$ is the number of selector bits. Consequently

$$
t\ge \max_{y_*}
\min_{\substack{U\le X\\ B_{y_*}|_{U\times U}=0}}
\left(n-\dim U+r(U)\right).
$$

For the nine-input fixture this bound is four. The exhaustive check over the 2,825 subspaces of the six-dimensional input space gives minima $3,4,3,4,3,4,3,4$ in selector-mask order. This argument respects the actual common computation, rather than charging for the separate outputs. But it is only a projection of the true compatibility system: mixed directions in the full cell can still be incompatible.

### The exact extension system

Consider any Boolean polynomial $f$ of degree at most three on $E=\mathbb F_2^N$. Let $\Delta_u f(p)=f(p+u)+f(p)$, with addition in the binary field, and set

$$
D_p(u,v)=\Delta_u\Delta_v f(p),\qquad
T(u,v,w)=\Delta_u\Delta_v\Delta_w f(p).
$$

The third difference is independent of $p$ and is alternating and trilinear. This follows by expanding the degree-three square-free monomials; terms of lower degree disappear. On a cell $p+W$, the values of $D_p$ on basis pairs and $T$ on basis triples are exactly the quadratic and cubic coefficients in the basis coordinates. The restriction is affine precisely when these coefficients all vanish.

Fix such a compatible $W$. Which new directions can be added? First impose the linear third-order conditions

$$
K(W)=\{v\in E:T(u,u',v)=0
\text{ for all }u,u'\in W\}.
$$

Since $W\subseteq K(W)$, the actual candidates are classes in $K(W)/W$, not individual representatives. Define the quadratic map

$$
\beta_{p,W}:K(W)/W\longrightarrow W^*,\qquad
\beta_{p,W}([v])(u)=D_p(u,v).
$$

To see that this is intrinsic, use the difference identity $\Delta_{a+b}=\Delta_a+\Delta_b+\Delta_a\Delta_b$. In the first variable the failure of additivity is $T(u,u',v)$, which vanishes by the definition of $K(W)$. In the second variable, adding a direction $w\in W$ changes the value by $D_p(u,w)+T(u,v,w)$, both zero. Thus the value descends to the quotient. Its quadratic polarization is $T(u,v,v')$.

The extension theorem is exact: a nonzero class $[v]$ gives a compatible $W+\langle v\rangle$ if and only if $\beta_{p,W}([v])=0$. Extending a basis of $W$ by $v$ introduces precisely the new pair and triple differences tested by these conditions.

A maximal compatible subspace therefore has only the zero class in this joint zero locus. Maximality under inclusion does not mean maximum dimension: to prove a lower bound on circuits, one must exclude *all* sufficiently large compatible cells through at least one point.

### Count the common solutions, not the separate possibilities

Write $k=\dim W$, $d=\dim(K(W)/W)$, and $Q_u(z)=\beta_{p,W}(z)(u)$. Character orthogonality gives the exact number of zero classes, including zero:

$$
Z(p,W)=2^{-k}\sum_{u\in W}
\sum_{z\in K(W)/W}(-1)^{Q_u(z)}.
$$

The inner sum is a quadratic character sum. If the quadratic is nonzero on the radical of its polar form, a translation negates the sum and it vanishes. Otherwise the sum has magnitude $2^{d-r/2}$ for polar rank $r$, with a sign given by its values on a symplectic basis. The signs must be retained. A new compatible direction exists exactly when $Z(p,W)>1$.

There is also a capacity limit on the obstruction itself. Let $S$ be the span of the scalar equations $Q_u$, $s=\dim S$, and let $\ell$ be the dimension of its linear members. Every equation vanishes at zero. Choose a basis containing $\ell$ linear and $s-\ell$ genuinely quadratic members. The indicator of the common zero locus is the product of one plus each basis equation. Its Boolean degree is at most $2s-\ell$. If $d>2s-\ell$, the parity of the indicator sum on the quotient is zero, because every Boolean monomial of degree less than $d$ has even weight. The zero class already solves the equations, so there must be another solution. Consequently a maximal compatible $W$ necessarily satisfies

$$
\boxed{\dim(K(W)/W)\le 2s-\ell.}
$$

This is a dependency-sensitive polynomial zero-count argument, not a claim that the equation count alone characterizes feasibility. The effective span removes redundant equations and distinguishes linear from quadratic demands.

### A literal three-bit obstruction

Use integer masks for the full nine-bit input, with the six $x$ coordinates in the low bits and the three selector bits in the high bits. At the point $p=75$ (input mask 11, selector mask 1), the four-dimensional direction with basis masks $1,2,4,32$ is compatible. Its quotient has basis masks $8,16,64$. Calling these quotient coordinates $a,b,c$, the independent scalar equations are

$$
Q=a+c+ac,\qquad R=b+bc.
$$

| Quotient class $(a,b,c)$ | $Q$ | $R$ |
| --- | --- | --- |
| $(0,0,0)$ | 0 | 0 |
| $(1,0,0)$ | 1 | 0 |
| $(0,1,0)$ | 0 | 1 |
| $(1,1,0)$ | 1 | 1 |
| $(0,0,1)$ | 1 | 0 |
| $(1,0,1)$ | 1 | 0 |
| $(0,1,1)$ | 1 | 0 |
| $(1,1,1)$ | 1 | 0 |

The table lists the actual eight quotient classes, not a schematic. Each of $Q$, $R$ and $Q+R$ separately admits nonzero zero classes (respectively two, six and two zeros including zero). But their common zero locus has only one element. In the signed dual count, the four contributions are $8,-4,4,-4$, so the common count is $(8-4+4-4)/4=1$. All individual tests are feasible; their relationship is obstructed.

### The global finite certificate

The local obstruction does not by itself exclude a different five-dimensional direction. The [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/462d95a86ba3ef7eb548acfb9d7a34b3896d72fe/research/SCC-001/cubic_extension_obstruction_replay.py) therefore enumerates every five-space of the full nine-dimensional vector space using unique reduced row-echelon bases. Each direction is tested for third-order compatibility, then the zero sets of the pair differences are intersected across all possible centers.

| Exact test | Count |
| --- | ---: |
| Five-dimensional linear subspaces | 3,309,747 |
| Passing the triple differences | 3,595 |
| Admitting an affine translate | 1,056 |
| Distinct centers covered | 467 |
| Centers with no affine five-flat | 45 |

A second algorithm directly extends compatible subspaces through point 75, checking the finite differences on the entire smaller subspace. At dimensions zero through five its counts are 1, 511, 21,371, 45,615, 2,668 and 0. The methods give the same exclusion at that point. The exact upper-bound witness, six products for the quadratics and three products with the selector bits, is checked on all 512 inputs.

Every circuit with at most four products would require a compatible affine cell of dimension at least five through every point. The excluded centers make that impossible. Hence the true single-output cost is between five and nine products, inclusive. The exact optimum is not established.

The result is robust. For any circuit using at most four products, each of its affine cells has size a multiple of 32. The cells meeting the 45 excluded centers therefore cover at least 64 inputs. On each of these cells the difference between the cubic target and the circuit's affine restriction is a nonzero polynomial of degree at most three. Such a polynomial has relative weight at least one eighth (induct on degree using a nonzero derivative in a variable of a highest-degree monomial). Thus at least eight of the 512 inputs must be wrong:

$$
\Pr[f\ne \widetilde f]\ge 1/64.
$$

The lower bound is a theorem in the unrestricted AND-count model for this target, not an empirical circuit-search estimate. It is not a superlinear complexity bound. Affine cell dimension alone has an absolute ceiling given by the input dimension. The [full derivation](https://github.com/grandchallenge/MATHSOLVE/blob/462d95a86ba3ef7eb548acfb9d7a34b3896d72fe/research/SCC-001/CUBIC_EXTENSION_OBSTRUCTION.md) records the proof, replay contract and claim boundary. The exact-head replay and same-system logical review passed; independent mathematical adjudication and Lean certification have not been performed.

The new research question is how to transport these joint obstruction systems under actual computational acquisition. We must preserve their dependencies and shared realization, without confusing independently revealed consequences with newly acquired computational structure. That is the next step toward a calculus of necessary compatibility.

## VI. Transporting necessary compatibility

*Continuation, 7 December 2026 UTC.* The [next protected research tranche](https://github.com/grandchallenge/MATHSOLVE/pull/1496) establishes two different transport laws: one for the extension obstruction of Section V, and one for the actual computational products. The distinction matters. Acquiring a compatible vector-space direction is not the same as acquiring a Boolean gate.

### How the cubic obstruction changes

Keep the notation of Section V. Suppose the nonzero class $[v]$ is a zero of the obstruction map, so that $W'=W+\langle v\rangle$ is compatible. Write $H=K(W)/W$ and define the linear map

$$
\tau_v:H\longrightarrow W^*,\qquad
\tau_v([z])(u)=T(u,v,z).
$$

Changing representatives of $v$ or $z$ by a vector in $W$ does not change this map, because both directions lie in $K(W)$. Its kernel contains the class of $v$ by alternation. The new candidate space is exactly

$$
K(W')/W'\cong \ker\tau_v/\langle[v]\rangle.
$$

Indeed the new third-order conditions are precisely those involving the new direction and one old direction. If the old quotient had dimension $d$ and the rank of the new linear map is $\rho$, the new quotient has dimension $d'=d-\rho-1$.

What happens to the quadratic equations? The old equations restrict to the kernel and descend through the quotient by the new direction: their value on $v$ is zero, and their polar pairing with $v$ vanishes there. The only extra equation is $D_p(v,z)=0$, which is well-defined on the same quotient. Thus compatible extension has an exact contraction law, with the previously acquired relations retained.

If the weighted equation-space dimension is $\sigma=2s-\ell$, restriction and descent cannot increase it. Adding one quadratic equation increases it by at most two. Therefore $\sigma'\le \sigma+2$ and the change of the parity slack is exactly

$$
(d'-\sigma')-(d-\sigma)=-1-\rho-(\sigma'-\sigma).
$$

The quotient removes directions that have already been acquired. The rank measures genuinely new linear restrictions on the remaining directions, and the span of restricted quadratic equations removes their redundancies. This is a compositional law for compatibility of subspaces, not a cumulative lower bound on gates.

### A product provides three compatible eliminations

The earlier affine-refinement argument deliberately forgets some gate structure. It chooses one operand to split a cell into two parts. The actual product offers a more stringent constraint.

Let $V$ denote the available feature span, including constants and original inputs, and let $g=uv$ with $u,v\in V$. On any region where $g$ is not already available, the classes of $u$ and $v$ are independent modulo constants. A nonconstant sum is their third nonzero direction. All three give valid eliminations of the very same product:

| Fixed function | Old-feature expression for $g$ |
| --- | --- |
| $u=0$ | $0$ |
| $u=1$ | $v$ |
| $v=0$ | $0$ |
| $v=1$ | $u$ |
| $u+v=0$ | $u$ |
| $u+v=1$ | $0$ |

The last two rows follow from the Boolean identity $u^2=u$. This is not three acquisitions. It is one acquisition with three necessarily compatible alternative continuations. The quotient by constants is important: changing a representative simply exchanges its two branches.

For a target function $f$ and a region $C$, let $E_0(V,C)$ be the minimum weighted disagreement of an available feature with the target on the region, with fixed nonnegative point weights. Consider the following recursive lower bound for the remaining error with a budget of $t$ products:

$$
\begin{aligned}
c_t(h)&=E_{t-1}(V,C_{h,0})+E_{t-1}(V,C_{h,1}),\\
E_t(V,C)&=\min\left(E_0(V,C),\
\min_P\max_{h\in P\setminus\{0\}}c_t(h)\right).
\end{aligned}
$$

Here $P$ ranges over two-dimensional subspaces of the restricted available features modulo constants, and the region $C_{h,b}$ is the level set of a representative of the nonzero class $h$. If no plane exists, only the stop option is available. This is an auxiliary minimax game, not a circuit construction. We choose a plane, an adversary chooses one of its three slopes, and both complementary branches contribute to the disagreement count.

To prove the lower bound, fix one actual circuit producing a function $a$ with at most $t$ further products. If its first product adds no new feature on the region, eliminate it there. Otherwise choose its actual operand plane. For every one of the three slopes the first product is an old feature on both branches. The remaining products, after substitution, still form a legal continuation with at most $t-1$ products. Induction bounds the two errors by their distances to the same fixed circuit output $a$. Those distances sum to the original error, for every slope. Consequently

$$
E_t(V,C)\le \mathrm{distance}_w(f,a;C).
$$

For one product this lower bound is exact: two affine-in-features labels on the branches of one query are realized by one product and free affine combinations. For larger budgets the game relaxes the common future circuit, and equality is not asserted.

The plane game is hereditary under restriction to any smaller region. If a plane loses rank on the smaller region, one of its three nonzero directions becomes constant. Select its appropriate branch and continue. Otherwise all three choices restrict to the same complementary splits on the smaller region. Induction and nonnegative weights establish restriction monotonicity. This is why the sum direction, not merely two chosen basis directions, must be retained.

For exact completion with positive weights, let $P_V(f;C)$ be the minimum zero-error game depth. Enlarging the feature span cannot increase it. Heredity and the actual gate plane establish the unit resource transport

$$
0\le P_V(f;C)-P_{V+\langle uv\rangle}(f;C)\le1.
$$

An arbitrary optimized weighted game error does not automatically obey the analogous one-step inequality. The robust bound above instead follows by induction against one fixed actual circuit, so no unjustified sum of independently optimized errors is needed.

### A strict six-input obstruction

Consider the six-input Boolean function with truth-table mask `0xe99bb66eb98f26e0`, whose bit at position $x$ gives its value at binary input $x$. The [protected proof and exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/956f3c06fa5327cb73c5488734364908fd61ea44/research/SCC-001/PROJECTIVE_GATE_PLANE_COMPATIBILITY.md) specify two two-product branch circuits on five inputs. One selector product combines them into the single target, giving a five-product upper bound.

At a budget of three products, the exact two-round continuation scores of the 63 nonzero initial linear queries have the following histogram:

| Score (incorrect truth-table entries) | Number of slopes |
| ---: | ---: |
| 0 | 2 |
| 4 | 45 |
| 8 | 16 |

The only zero-score slopes have integer coefficient masks 32 and 58, representing $x_5$ and $x_1+x_3+x_4+x_5$ (inputs numbered from zero). Their sum has mask 26, representing $x_1+x_3+x_4$. The score of this third direction is four.

Two distinct viable directions therefore exist, but their whole plane is not viable. There are exactly $63\cdot62/6=651$ two-dimensional planes in the six-dimensional space. Testing all of them gives a minimum worst-direction score of four. The stop error cannot improve it.

Hence every circuit with at most three products disagrees with the target on at least four of its 64 possible inputs:

$$
C_{\times}(f)\ge4,\qquad
\Pr[f\ne\widetilde f]\ge1/16\quad
\text{for every circuit using at most three products}.
$$

The ordinary affine-tree method permits depth three, since fixing the selector leaves a two-product circuit. The elementary degree and essential-input bounds are also three: the target has degree four and six essential directions modulo affine functions. The new joint condition exceeds both. The exact circuit optimum remains four or five; the error floor is a lower bound, not a measured optimum.

The [standard-library Python replay](https://github.com/grandchallenge/MATHSOLVE/blob/956f3c06fa5327cb73c5488734364908fd61ea44/research/SCC-001/projective_gate_plane_replay.py) checks the 63 slope scores, all 651 planes and the explicit upper witness on all 64 inputs, as well as 327 cubic-extension transitions and 80 weighted region/actual-gate tests. The result received exact-head logical review and protected integration, not independent mathematical certification.

The mathematical advance is that the demand arises from a relation among alternative continuations which an actual gate is forced to satisfy. It is stronger than testing the alternatives one at a time. It still cannot produce a superlinear bound by scalar game depth alone: repeated affine-coordinate planes suffice to reach one-dimensional regions in at most $n-1$ rounds. The next task is to retain the identity and common coefficients of the subsequent gates across these three eliminations, so that the same future computational history, not three separately fitted ones, must satisfy the transported obligations.
