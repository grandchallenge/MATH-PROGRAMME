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
