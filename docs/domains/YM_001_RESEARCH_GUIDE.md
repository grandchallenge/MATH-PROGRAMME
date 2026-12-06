# YM-001 Accessible Research Guide

!!! info "Research surface authority"
    **LIVE:** [YM-001 canonical tracker #164](https://github.com/grandchallenge/MATH-PROGRAMME/issues/164), with historical, **closed** contribution returns [MATHSOLVE #716](https://github.com/grandchallenge/MATHSOLVE/issues/716), [#717](https://github.com/grandchallenge/MATHSOLVE/issues/717), and [#718](https://github.com/grandchallenge/MATHSOLVE/issues/718). These returns are not active child controllers.
    **AUTHORITY:** `YM-WP00-source-normalization-equivalence-audit.md` and `governance/governed_campaign_registry.json`.  
    **EXPOSITION:** this guide explains protected state; it does not promote or certify mathematics.

## 1. Status

The full Yang–Mills existence-and-mass-gap target remains open. The externally assessed October 2026 Wilson construction provides subsequential existence at its reviewed scope; GCL has not independently certified it. GCL has a promoted source-normalized baseline, an executable false-proof layer, a theorem/dependency ledger, and bounded source-completeness work. No protected record constructs the full four-dimensional theory or proves the physical mass gap.

## 2. Plain object

The theorem has two inseparable trunks: construct the interacting four-dimensional continuum theory with the required axiomatic/reconstruction properties, and prove a strictly positive finite spectral gap above the vacuum.

## Reader entry and prerequisites

**Status:** open existence-and-mass-gap target, protected source/theorem interfaces only. **Audience:** graduate mathematical physics readers, source auditors, and proof-completeness reviewers. **Time to first example:** 10 minutes. **Time to first fixture:** 10 minutes.

| Level | Concepts |
| --- | --- |
| Required | Matrices, eigenvalues, limits of real sequences |
| Helpful | Hilbert spaces, spectra, positive operators |
| Deferred | Gauge fields, constructive QFT, Osterwalder–Schrader reconstruction and Slavnov identities |

## 3. Current obstruction

For the independent historical MRS route, the residual is not merely ultraviolet control. Protected work recognizes bounded four-dimensional UV/large-field input, but that route still requires infrared/infinite-volume removal, uniqueness or full continuum identification, complete Osterwalder–Schrader reconstruction, and physical scale identification before a mass-gap theorem can be claimed.

## 4. Working model

Programme state is routed through the exact theorem/dependency obligations rather than broad mechanism generation. The D003 line has been narrowed by source reconstruction and adversarial proof-completeness review; downstream work must state the function-space/topological framework, convergence domain, uniformity, Slavnov-identity passage, and regulator/IR interpretation needed by the intended theorem.

## Core bridge and first examples by hand

**Friendly example:** the finite Hermitian matrix $H=\mathrm{diag}(0,2)$ has vacuum energy 0 and first excited energy 2. Its finite spectral gap is exactly 2.

**Obstruction example:** the sequence $H_n=\mathrm{diag}(0,1/n)$ has a positive gap for each finite $n$, but the gaps tend to zero. Thus showing positivity **at every regulator** does not establish a strictly positive limiting physical gap. Neither matrix is a model of the actual four-dimensional Yang–Mills theory.

Bridge: finite spectrum → regulator-dependent gap → absence of uniform lower bound → continuum/OS reconstruction and positive physical gap as separate theorem obligations.

## First computation or fixture

Python 3 exact rational toy gap experiment:

```python
from fractions import Fraction
for n in (1, 2, 5, 10):
    gap = Fraction(1, n)
    print(n, gap)
# Expected: (1,1), (2,1/2), (5,1/5), (10,1/10), printed as separate rows
```

Input $n$; operation reads the nonzero eigenvalue of a two-dimensional diagonal matrix; output is exact rational arithmetic. **Support route:** elementary regression fixture. **Limitation:** no continuum, interacting QFT or Yang–Mills evidence.

## First theorem or local proposition

**Vanishing-gap lemma.** For $H_n=\mathrm{diag}(0,1/n)$, every finite $H_n$ has positive spectral gap but $\inf_n\mathrm{gap}(H_n)=0$. Proof: for any $\varepsilon>0$, choose an integer $n>1/\varepsilon$. This demonstrates why a regulator-independent bound is a separate analytic requirement; it cannot substitute for the full theory existence axioms.

## 5. Restricted claim

Protected records may be used as bounded source and theorem-interface inputs only. They do not establish Yang–Mills existence, a mass gap, confinement, an area law, or regulator-independent continuum control.

## 6. Theorem-spine location

Programme authority:
- `YM-WP00-source-normalization-equivalence-audit.md`
- `governance/governed_campaign_registry.json`

LIVE coordination:
- Programme #164 (canonical campaign mirror; current open-theorem work must be read from the protected Solve handoff)
- MATHSOLVE #716–#718 (closed historical D003 contribution returns; not new active work)

## 7. Debt audit

For the independent MRS route, open debt includes the full continuum/reconstruction bridge, theorem-grade convergence on the downstream-required domain, uniformity sufficient for a Schwinger hierarchy, preservation of Slavnov identities in the limit, and the physical mass-gap implication.

## 8. Claim boundary

Issue closure, source discovery, replay, numerical evidence, or this guide cannot create mathematical or certification authority. MATHCERT remains the certification surface.

## Challenge ladder

| Stage | Duty | Completion test |
| --- | --- | --- |
| Exercise | Find the eigenvalues of $H=\mathrm{diag}(0,2)$ | 0 and 2 |
| Exploration | Derive the finite $H_n$ gaps | $1/n$ |
| Fixture | Execute rational checker | Match all four values |
| Lemma candidate | Prove vanishing-gap lemma | Quantified $\varepsilon$ argument |
| Open direction | Trace one D003 theorem-grade convergence dependency | Name topology/domain/uniformity needed by actual downstream statement |

## Certification path and continuation graph

The finite-matrix lemma is independently provable but not a YM certificate. Native Solve proof-completeness work must source-lock the actual continuum/OS/Slavnov statements and preserve its function-space, IR, regulator and uniformity conditions before any Cert handoff.

`matrix fixture → uniform-gap obstruction → exact D003 source theorem → continuum/OS convergence bridge [OPEN] → physical-spectrum construction → Cert [not yet eligible]`

## Trust quartet

**Proved:** elementary vanishing-gap lemma, and only bounded source claims protected by GCL. **Checked:** rational matrix fixture and closed historical D003 returns. **Open:** MRS construction/reconstruction and physical spectral gap; external Wilson existence scope is recorded below. **External verification:** convergence and reconstruction in actual primary sources, not the finite toy model.

## Bibliography and source audit

| Source | Role | Audit state |
| --- | --- | --- |
| [YM WP00 source audit](https://github.com/grandchallenge/MATH-PROGRAMME/blob/main/YM-WP00-source-normalization-equivalence-audit.md) | Canonical Clay target and axiomatic floor | Protected Programme authority |
| [D003 UV/large-field supplement](https://github.com/grandchallenge/MATH-PROGRAMME/blob/main/campaigns/yang_mills/YM_D003_UV_LARGE_FIELD_SUPPLEMENT.json) | Bounded source context | Protected, not terminal bridge |
| Jaffe–Witten; Osterwalder–Schrader; Balaban / MRS sources (locked in protected ledger) | Imported theorem dependencies | Exact source scope and proof completeness remain controlling |

**First executable step / completion test:** Reproduce the finite counterexample and identify one actual missing D003 implication with named domain, topology, uniformity estimate and source identity; do not infer a physical mass gap from the toy sequence.


## Current D003 research: calibrating the mass counterterm

!!! info "Result status: restricted reference calculation, not a Yang–Mills theorem"
    **Conditional on:** ordinary Euclidean covariant gauge, canonical normalization, a flat constant external field, fixed other parameters, and an interior isotropic momentum shell.
    **Strongest supported claim:** the leading explicit gluon mass-insertion response in this sector does not vanish. **Not claimed:** the complete MRS response, convergence, removal of the infrared regulator or a physical mass gap.
    **Support route:** negative result (a proposed cancellation fails in the restricted sector), with exact finite verification of matrix algebra. **Foundation:** classical finite matrix algebra and Euclidean momentum integration; constructive measure and source correspondence remain open. **Certification:** provisional research, not independently certified.
    **Evidence:** [protected derivation and debt register](https://github.com/grandchallenge/MATHSOLVE/blob/7f1429affab2ba0e524ebf6cd9b75d33b2ca742d/work_packages/YM_D003_MRS_R002_R2P1_C4_LEADING_MARK.md).

### Two different meanings of mass

The Millennium Problem asks for an interacting continuum Yang–Mills theory and a positive physical spectral gap. That gap concerns the energies of physical excitations above the vacuum. The mass counterterm studied here is quite different. A regulator used to make the field integral manageable can introduce an artificial local quadratic term into the gauge-field action. The construction must calibrate that term away exactly. Removing this artifact does not assert that the theory has no physical mass gap.

Think of calibration across successive magnifications: a small proportional error at each magnification may accumulate into a large error over many magnifications. The relevant mathematical question is whether the accumulated response can be controlled uniformly when the number of ultraviolet scales grows.

### From a local insertion to a test of cancellation

The previous [fixed-mean response calculation](https://github.com/grandchallenge/MATHSOLVE/blob/cdcdcf82f41292ce52ad718fbb9b78c576378dd5/work_packages/YM_D003_MRS_R002_R2P1_C4_FIXED_MEAN_RESPONSE.md) isolates the explicit mass contribution to the effective action from the response of its fluctuations. In the reference covariant gauge, a constant external field aligned along one SU(2) color and one spacetime direction simplifies the matrix algebra. The two charged adjoint modes see opposite shifts of their momentum; the neutral mode makes no contribution to this particular probe.

Let $g_i$ denote the canonically normalized coupling at scale $i$ in the reference calculation, $M>1$ the ratio of consecutive momentum scales, and $z=1/\zeta$ the inverse gauge parameter. The explicit one-loop mass-insertion coefficient on a continuum isotropic shell entirely inside the cutoff plateau is

$$
L_i=\frac{3(1+z)}{16\pi^2}\,g_i^2\log M.
$$

The Feynman choice $z=1$ and Landau limit $z=0$ both give nonzero coefficients. This is not a gauge-invariant observable. It is a response coefficient in the explicitly stated action convention. In the cutoff transition, the cubic-pair and quartic contributions carry different powers of the propagator cutoff weight $\chi$:

$$
P_z(\chi)=(4+z+z^2)\chi^3-(3+z^2)\chi^2.
$$

The factor $3g_i^2/(2|p|^4)$ multiplies this polynomial before momentum integration. The additional propagator introduced by a mass mark explains the differing powers. At $\chi=1$ the polynomial is $1+z$; at $\chi=(3+z^2)/(4+z+z^2)$ the response changes sign. The latter fact is why we must retain the real regulator, not replace it by an unweighted shell in the complete construction.

**Working example:** set $z=1$. Then $P_1(\chi)=6\chi^3-4\chi^2$. At $\chi=1/2$ it is $-1/4$; at $\chi=2/3$ it vanishes; at $\chi=1$ it is $2$. The sign of a shell contribution is thus a structural question about the regulated interaction, not a generic consequence of positive propagator bounds.

### Why this redirects the proof

If $g_i^2$ decreases proportionally to $1/i$, a term proportional to $g_i^2$ is not absolutely summable over all scales. However, a multiplicative response can be renormalized rather than bounded in its raw form. In the simple scalar model

$$
R_{i+1}=\left(1+\frac{a}{i+i_0}+e_i\right)R_i,
$$

assume $i_0>0$, $a>0$, the factors are positive and $\sum_i|e_i|$ is finite. Taking logarithms turns the product into a sum. The leading harmonic term grows like $a\log N$, and the squared error is summable. Thus $R_N/(R_0 N^a)$ has a positive finite limit for nonzero $R_0$. Factoring a nonzero normalization out of a zero-mass equation preserves its zeros. This elementary model indicates a viable route; it is not the running MRS mass equation.

The proof must still establish which contributions survive the full gauge-restoring counterterms, subtraction forests and determinant normalization, and then control the remainder. In particular, the ordinary ghost determinant has no explicit mass derivative at fixed other parameters in this calculation; its effects in the dressed vertices and along the coupled flow cannot be dropped.

### Theorem spine and trust quartet

The local node is D003 → MRS-R002 → MT1-A1 → C4-MARK. It consumes the exact fixed-mean response and prior mixed-slice kernel bounds. It removes the assumption that the ordinary marked gluon diagrams cancel; it does not discharge the C4 mass-response or C5 background compatibility obligations.

| Question | Answer |
| --- | --- |
| What is proved? | The restricted interior-shell coefficient and cutoff polynomial, and the elementary scalar product lemma under its hypotheses. |
| What is checked? | 1,500 exact rational matrix cases across momentum directions, gauge parameters and cutoff weights, plus the angular average. |
| What remains open? | Actual MRS parameter normalization, anisotropic and finite-volume shell bridge, extra counterterm/determinant derivatives, full subtraction and a uniform differentiated remainder. |
| What requires external verification? | Independent scrutiny of the analytic derivation and source-semantic identification before any theorem promotion. |

The primary source is Magnen, Rivasseau and Sénéor, [Construction of YM4 with an infrared cutoff](https://doi.org/10.1007/BF02097397), CMP 155 (1993), pp. 325–383, Sections III and V–VI. The calculation is a native reconstruction of the ordinary-gauge subproblem, not a coefficient attributed to that paper. The inspected author-uploaded text is not a byte-locked primary PDF.

**First executable step:** use the actual MRS quadratic and quartic counterterm conventions to enumerate the explicit and implicit mass derivatives and project them onto the local quadratic mass coefficient. Completion requires an exact list of additional terms with their shell coefficients, or a precisely identified missing normalization datum, without counting the explicit bare term twice.


## Current D003 research: from local response to uniform scale transport

!!! info "Result status: conditional transport theorem, not closure of C4"
    **Conditional on:** a uniformly expanding scalar relevant block, slower marginal block, slowly varying coupling weights, and weighted off-diagonal estimates. Full marginal boundary control also requires bounded reference marginal evolution. **Strongest supported claim:** the accumulated coupled correction to the mass multiplier is bounded above and away from zero after diagonal normalization, uniformly in depth when the squared coupling weights are summable. **Not claimed:** actual MRS bounds, root existence without an admissible bracket, continuum convergence or physical mass gap. **Support route:** analytic conditional theorem, supported by exact finite verification. **Foundation:** finite-dimensional real normed linear algebra; constructive source and anisotropic estimates deferred. **Certification:** provisional native research.
    **Evidence:** [protected weighted transport theorem](https://github.com/grandchallenge/MATHSOLVE/blob/5b12582fbb3735798380a019d63847a66107173b/work_packages/YM_D003_MRS_R002_R2P1_C4_WEIGHTED_TRANSPORT.md).

### The two directions of calibration

A mass adjustment influences the other coefficients of the local action; those coefficients in turn influence the mass. The [forward response calculation](https://github.com/grandchallenge/MATHSOLVE/blob/e45ecd95e51c5d62a43d24ddecf89824aba6e59f/work_packages/YM_D003_MRS_R002_R2P1_C4_COUPLED_RESPONSE.md) made this chain rule explicit. Bounded coefficients alone do not control their derivatives: the function $a(t)=g^4\sin(t/(g^2 k^2))$ stays within $g^4$ in magnitude, but $k^2a'(0)=g^2$. A small dial can be extremely sensitive.

The [reverse response calculation](https://github.com/grandchallenge/MATHSOLVE/blob/007ee10e4ecfcf8a1abafd75f06145ade1ed7c67/work_packages/YM_D003_MRS_R002_R2P1_C4_REVERSE_RESPONSE.md) supplies the leading explicit mass-to-marginal slopes in a smooth isotropic Feynman-gauge reference sector. A mass insertion replaces a propagator by minus its square. This gives an extra inverse momentum-scale squared in a marginal local projection. The two quadratic slopes are bounded by constants times $g^2/k^2$, the two independent quartic slopes by $g^4/k^2$, and the cubic coupling slope by $g^3/k^2$ (power counting only for the last). The independent quartic tensors are distinguished by probing a single color direction and two noncommuting color directions, rather than reducing the gauge theory to a scalar. The exact coefficients, cutoff derivatives and signs belong to the linked derivation. These are local reference increments; they are not yet derivatives of the cumulative MRS running parameters.

### Following the expanding direction

Write $x_i$ for a dimensionless mass perturbation and $y_i$ for the weighted marginal perturbations. The linearized scale evolution is

$$
x_{i+1}=A_i x_i+B_i y_i,\qquad
y_{i+1}=C_i x_i+D_i y_i.
$$

The relevant multiplier $A_i$ is scalar. The remaining blocks act on a finite-dimensional marginal space. The weighted variables are important: the quartic variations are divided by the reference $g_i^2$, and the cubic variation by $g_i$; the quadratic variations are unscaled. These are reference linearization weights, not a nonlinear field redefinition. In these coordinates the preceding ordinary-gauge estimates motivate two off-diagonal bounds of order $g_i^2$. They do not prove those bounds for MRS.

Start from a pure mass variation, $x_0=1$, $y_0=0$. Define $r_i=y_i/x_i$. The exact recurrence is

$$
h_i=A_i+B_i r_i,\qquad
r_{i+1}=\frac{C_i+D_i r_i}{h_i}.
$$

Put $\epsilon_i=g_i^2$. Suppose $A_i\geq\lambda>1$, $\|D_i\|\leq d$, $\|B_i\|\leq b\epsilon_i$, $\|C_i\|\leq c\epsilon_i$, and $\epsilon_i/\epsilon_{i+1}\leq R$, $\epsilon_i\leq\epsilon_*$. A sufficient threshold is $Rd<\lambda$ and existence of $L>0$ such that

$$
\lambda_*=\lambda-bL\epsilon_*^2>1,\qquad
R(c+dL)\leq L\lambda_*.
$$

Induction gives $\|r_i\|\leq L\epsilon_i$ and $h_i\geq\lambda_*$. Thus $|h_i/A_i-1|\leq bL\epsilon_i^2/\lambda$. If the last bound is at most $1/2$, the logarithm inequality yields

$$
\exp(-2bLS_N/\lambda)
\leq\frac{x_N}{\prod_{i<N}A_i}
\leq\exp(2bLS_N/\lambda),\qquad
S_N=\sum_{i<N}\epsilon_i^2.
$$

The entire feedback loop has two small factors, one for each direction. This is why its order is $g_i^4$ rather than $g_i^2$, even after repeated transport. For $g_i^2$ bounded by a harmonic sequence (in either orientation), $S_N$ is uniformly bounded. The intrinsic mass multiplier has deliberately not been thrown away: its potentially nonsummable leading behavior belongs in the normalization.

**Working example:** take $A=2$, $D=1$, $B=C=\epsilon$. The first step gives $r_1=\epsilon/2$. The next multiplier is $2+\epsilon^2/2$, not $2+\epsilon$. Constant $\epsilon$ over infinitely many steps does not satisfy square summability, so this example illustrates the mechanism without proving the infinite-scale result.

### What the marginal sector still needs

Define $w_i=y_i-r_i x_i$. Then $w_{i+1}=(D_i-r_{i+1}B_i)w_i$, and $x_{i+1}=h_i x_i+B_iw_i$. This triangularization is exact. It gives a forward marginal solve and backward mass solve for mixed boundary data: the initial marginal variation and terminal mass variation. The inverse relevant evolution is geometrically decaying. The correction to the marginal transition is summable under the same coupling hypotheses, so bounded products of the reference $D_i$ survive the coupling (by discrete Gronwall).

But bounded reference products are a separate requirement. In the decoupled example $A_i=2$, $B_i=C_i=0$, $D_i=1+1/(i+8)$, the marginal product equals $(N+8)/8$; at $N=1000$ it is $126$. No feedback is present, yet arbitrary marginal perturbations grow. The result cannot replace a source-specific marginal stability argument.

If a nonlinear admissible interval of initial mass values exists and a positive path-independent diagonal normalization controls the product of the $A_i$, the normalized terminal mass map has a derivative bounded away from zero. An endpoint sign bracket then yields a unique root on that interval. These are separate hypotheses; a derivative estimate by itself does not prove root existence or compatibility of the chosen counterterm with the MRS background stability analysis.

### Spine and trust quartet

D003 → MRS-R002 → MT1-A1 → C4-MARK → C4-FLOW. This tranche connects the local forward and reverse reference calculations to a conditional transport theorem. It does not close C4.

| Question | Answer |
| --- | --- |
| What is proved? | Reference-sector local slopes and conditional invariant-slope, product and mixed-boundary transport estimates. |
| What is checked? | 1,458 rational derivative/trace checks, 3,888 tensor component checks and 72 quartic direction evaluations in the preceding tranches; 747 exact transport steps in 48 signed systems in this tranche. |
| What remains open? | Actual MRS anisotropic marked moments, weighted Jacobian, marginal reference products, normalization, admissible interval and Section VI compatibility. |
| What requires external verification? | Independent analytic scrutiny and exact source-semantic transfer before any claim promotion. |

**First executable step:** derive time and space second moments for the actual anisotropic mass-marked two-point activity using the full local Taylor projector and mixed-slice estimates. Completion requires a uniform weighted block estimate or an explicit failed inequality showing which vertical reserve is missing. The isotropic reference calculation cannot be silently substituted for that estimate.

## From the mass counterterm to the physical spectrum (December 5, 2026)

!!! info "Result status: qualified source audit and conditional physical spectral reduction"
    **Conditional on:** the exact Wilson existence interface, dense phase-specific physical words and phase-compatible lattice Gram limits; the block criterion additionally needs coarse/fine coercivity and small cross-coupling. **Strongest supported claim:** one fixed physical-time contraction on a dense centered state space implies a positive spectral gap. The first actual finite Wilson electric-transfer estimate is uniform in spatial volume, but the global magnetic comparison is not. **Not claimed:** MRS closure, equivalence of MRS and Wilson, uniform Wilson contraction, physical mass gap, independent GCL certification or novelty. **Support route:** source-relative audit, analytic lemmas and finite regression checks. **Foundation:** spectral calculus, positive transfer operators, gauge-invariant Hilbert spaces, Haar integration and Peter–Weyl decomposition. **Certification:** provisional native research.
    **Evidence:** [MRS proof-spine audit](https://github.com/grandchallenge/MATHSOLVE/blob/bfc80fde64ea4ad928a7ead33c106c2a3b7071f8/work_packages/YM_D003_MRS_SPINE_WILSON_RECONCILIATION.md) and [physical gap derivation](https://github.com/grandchallenge/MATHSOLVE/blob/bfc80fde64ea4ad928a7ead33c106c2a3b7071f8/work_packages/YM_D003_WILSON_PHYSICAL_GAP_REDUCTION.md).

### What has become of the MRS investigation?

The preceding transport result does not require symmetric smallness of the two feedback directions. With forward and reverse bounds proportional to $\epsilon_i$ and $\eta_i$, the relative mass correction is controlled by $\sum_i\epsilon_i\eta_i$ under the corresponding invariant-slope and adjacent-weight assumptions. A temporal Taylor moment in an elongated box can cost $M^{2(i-\alpha)}$ while one graph reserve pays only $M^{-(i-\alpha)}$. The finite temporal window can leave a factor of order $\ell_i^{-1}(1+|\log\ell_i|)$, where $\ell_i$ is the window parameter, not automatically the running coupling. If it is comparable to $g_i$, reverse response of order $g_i(1+|\log g_i|)$ and forward response of order $g_i^2$ suffice for summability when $g_i=O(i^{-1/2})$. This is a target, not an actual MRS estimate.

The subsequent work investigated whether that anisotropic cost is even present. For two overlapping temporal cutoff labels, if $w_++w_-=1$ and $w_\pm=1/2\pm Lp$ locally, summing every pair gives 1; summing only equal labels gives $1/2+2L^2p^2$. The restricted expression has second derivative $4L^2$, despite translation invariance. Mayer translation invariance does not itself prove the label cancellations needed before absolute moments. For surviving restrictions, a proved retained large-field exponential may absorb polynomial marked losses; the same reserve cannot be spent twice.

The background determinant is different. A four-dimensional continuum inverse quadratic spectral zero is integrable. A discrete resonant momentum contributes its full inverse eigenvalue and cannot be replaced by an integral without comparison. For rectangular momentum mesh $h_0\le h$ and positive spectral floor $\sigma^2$, the finite-volume estimate includes ordinary contribution of order $(R+h)^2$ and isolated-mode costs of order $h^3/\sigma+h^3h_0/\sigma^2$. An auxiliary positive floor permits a two-sided mass interval, but exact compensation in an unrestricted quadratic integral restores the original pole.

The restricted SU(2) resonant curvature energy reduces to $\alpha|X\wedge Y|^2$. Write $X=rn$, $Y=tn+z$ with $z$ perpendicular to $n$. Curvature sees $r^2|z|^2$, not $t$. The transverse volume shrinks like $r^{-(d-1)}$ while radial measure grows like $r^{d-1}$ and the parallel interval like $r$; the remaining integral behaves like $\int r\,dr$ and diverges. A norm quartic $\beta S^2$, $S=|X|^2+|Y|^2$, stabilizes the isolated integral. For $\mu\ge-K\sqrt\beta$, its normalized mass response has order $(\sqrt\beta+\max(\mu,0))^{-1}$. A background-induced quadratic term can help. None of this identifies the actual MRS residual measure or retention of that quartic after subtraction.

Full derivations and checks: [anisotropic moments and asymmetric transport](https://github.com/grandchallenge/MATHSOLVE/pull/1429), [marked forest and ancestor reserve](https://github.com/grandchallenge/MATHSOLVE/pull/1435), [integrated determinant mark](https://github.com/grandchallenge/MATHSOLVE/pull/1439), [finite-volume response](https://github.com/grandchallenge/MATHSOLVE/pull/1444), [interacting resonant valley](https://github.com/grandchallenge/MATHSOLVE/pull/1449).

### The critical self-audit

C0 defines a finite record and operations, not an amplitude-preserving map of every actual history. C1–C2 require all histories and incompatibilities to obey a common rooted activity budget, not just a per-box factor and abstract convergence criterion. For example, $N$ histories on one support, each of weight $\epsilon$, have total $N\epsilon$; the number of boxes has not changed. A finite cutoff does not imply a finite perturbation series.

C3 needs a complete Taylor jet, not just a projection onto a tensor basis. The translation- and parity-invariant kernel $K(p)=p_0^2 I$ differs at temporal and spatial momenta of the same length when tested on the same transverse spatial polarization. It cannot have degree-two form $c p^2 I+d pp^T$. Unless symmetry or recombination removes such terms, subtracting the source quadratic counterterms leaves a second-order remainder. Weighted diameter control needs an actual weighted Mayer-tree sum and common metric for vertical displacement. C4 needs actual differentiated activities, coupled Jacobian, marginal stability and admissible tuning interval.

The smallest upstream missing bridge is amplitude-preserving grouping of the actual decoupled low-leg histories into activities $z_i(P)$, followed by

$$
\sup_{\Delta}\sum_{P\ni\Delta} e^{\eta |P|}|z_i(P)|\leq\epsilon_i,
$$

uniform in UV depth and sufficiently small for actual incompatibility. Exact grouped cancellations may precede absolute values; unproved cancellations and repeated use of smallness reserves may not. Historical controller C3-closed/C4-authorized is not a certificate of this bridge. Further reference resonance models are deferred pending actual source correspondence.

### What changes with the Wilson existence result?

The [October 28 submission](https://github.com/yang-mills-group/OpenAI-YM-20261028/tree/3456e5e75cf8d4cd558955a5c7638fba2d68f464) and [November 10 external assessment](https://alexisdpc.github.io/yang-mills/references/assessment-1-2026-11-10.pdf) give an independent existence route at the assessed scope: one Wilson family per admitted group, subsequential continuum and infinite-volume correlations, phase reconstruction and Wightman axioms, registered local fields and short-distance checks. Stronger acceptance tests passed; the [November 25 statement](https://www.kitp.ucsb.edu/sites/default/files/4th-Statement-About-Quantum-YangMills-Theory_Nov-25.pdf) distinguishes reviewed from unassessed material and notes attribution debt. GCL inspected the pinned Lean statements, not a fresh rebuild. The positive-energy and vacuum statements do not exclude arbitrarily small positive energies. The review's `TwoPointScale.MassLimit` is a positive finite correlation-root limit for a fixed probe, not a physical spectral gap. MRS mass tuning is bypassed, not proved; equivalence, uniqueness, gap and area law remain open at the relevant scope.

### One time step suffices, if every physical direction contracts

Imagine the physical Hilbert space as the space of all ways to excite the vacuum with gauge-invariant observations. Euclidean time acts as a filter: an energy $E$ is attenuated by $e^{-TE}$. We need universal attenuation for all states perpendicular to the vacuum, including combinations of local words.

Let $H$ be the nonnegative physical Hamiltonian, $\Omega$ its vacuum and $\mathcal D_0$ a dense centered word space. At ONE fixed physical time $T>0$, seek

$$
\langle v,e^{-TH}v\rangle\leq q\|v\|^2,
\qquad v\in\mathcal D_0,\qquad 0<q<1.
$$

By boundedness the inequality extends to the entire vacuum-orthogonal space. If a spectral projection onto energies strictly below $-\log(q)/T$ were nonzero there, a vector in its range would violate the inequality. Conversely, spectral support above the threshold gives it. Thus the gap is at least $\Delta=-\log(q)/T$, and all centered cross correlations decay at least as $e^{-\Delta t}\|v\|\|w\|$. This is conditional on proving the contraction, not an inference from existence.

On the Wilson refinement, take finite lists of centered positive-time word representatives. Their reflection Gram matrix $G$ records squared norms of every linear combination; the shifted Gram matrix $K(T)$ records time-filtered inner products. A uniform matrix inequality $K(T)\preceq qG$ passes to the continuum by entrywise convergence of each finite list to the same phase-specific matrices. This needs word/density and phase correspondence, separated support or justified contact prescriptions, and $T_a\to T$ in physical units. A slow state may be orthogonal to one probe, and a mixed phase may retain between-phase variance. A finite periodic time trace is not automatically a ground-state expectation.

### How the coupled coercivity idea can help

Fix a positive normalized physical transfer in its ground-state stationary representation. Split centered functions into coarse functions of gauge-invariant block holonomies and the fine residual orthogonal to them. With conditional expectation $P$ onto the coarse variables and $Q=I-P$, write the transfer blocks as $A=PKP$, $D=QKQ$ and $B=QKP$. The off-diagonal blocks are adjoints, unlike the mass-tuning Jacobian. Suppose the actual estimates satisfy

$$
I-A\succeq\delta_c I,\qquad I-D\succeq\delta_f I,\qquad
\|B\|\le b,\qquad b^2<\delta_c\delta_f.
$$

For $u=v+w$ in the orthogonal sectors, Cauchy–Schwarz on the cross term and $2xy\le x^2+y^2$ with weights given by the square roots of the diagonal slacks yield

$$
\langle u,(I-K)u\rangle\ge
\left(1-\frac b{\sqrt{\delta_c\delta_f}}\right)
(\delta_c\|v\|^2+\delta_f\|w\|^2).
$$

The coarse transfer is the actual two-time marginal, not a guessed effective action. The cross block measures how much the prediction of a future coarse observable changes when fine initial information is revealed. This is a precise conditional-influence target. The product criterion is the descendant of our asymmetric transport mathematics; no original coupling powers transfer automatically. We must prove both diagonal coercivities and a leakage budget on the actual Wilson family.

### First actual finite Wilson estimate, and why it is insufficient

On a finite spatial SU(2) graph without loops or parallel edges and with girth at least four, the normalized one-link electric convolution has kernel proportional to $\exp[-\beta(1-\mathrm{Re}\,\mathrm{Tr}(U)/2)]$. Its character expansion has positive coefficients: powers of the fundamental character decompose into representations with nonnegative multiplicities. Subtracting a constant Haar kernel of size $e^{-2\beta}$ leaves a positive multiple of a probability convolution, so every nontrivial representation eigenvalue is bounded by $r=1-e^{-2\beta}$.

Gauge invariance eliminates a nontrivial representation support with a degree-one vertex: averaging its lone nontrivial representation over the vertex gauge group annihilates it. A nonempty invariant support must contain a cycle; at least four nontrivial edges are needed on this graph. Thus the electric transfer on the physical Haar-centered space is bounded by $r^4$, uniformly in the number of links.

The full Wilson transfer multiplies the electric kernel on both sides by the positive square root of the spatial plaquette weight. Global min-max comparison yields

$$
\frac{\lambda_1}{\lambda_0}\le
\min\{1,e^{2\beta N_p}(1-e^{-2\beta})^4\},
$$

where $N_p$ counts spatial plaquettes. The volume penalty is fatal to a continuum bound. This is not evidence that the theory is gapless. It identifies why the naive comparison fails. Known fixed-spacing strong-coupling gap results do not solve the weak-coupling continuum trajectory; the actual reviewed bare coupling grows logarithmically with inverse mesh. The next attempt must localize magnetic comparison using the actual coarse marginal.

### Spine, controls and trust quartet

MRS lane: source histories and rooted budget → weighted and marked summability → actual local jet → coupled tuning. Wilson lane: external existence interface → dense phase-centered Gram criterion → actual two-slab coarse/fine estimates → spectral bound. The lanes are not asserted equivalent.

| Question | Answer |
| --- | --- |
| What is proved? | Abstract one-time gap equivalence, block coercivity inequality and actual finite spatial SU(2) electric bound in its specified chart; global magnetic comparison loses uniformity. |
| What is checked? | Exact source identities, 4,095 support subsets, 32 SU(2) tensor powers, 3,179 rational Schur form tests and anisotropic Taylor falsifier. |
| What remains open? | MRS source bridge, Wilson phase-compatible Gram convergence, uniform coarse/fine coercivity and leakage, physical gap. |
| What requires external verification? | Independent mathematical scrutiny, external theorem replay and semantic transfer, eventual certification. |

**Working control:** take $H_n=\mathrm{diag}(0,1/n,1)$. A probe in the last direction sees a unit gap; the first excited direction violates every uniform contraction at fixed time. The inequality must cover all dense word combinations, not a chosen probe.

**First executable step:** derive the actual joint law of coarse block holonomies across two Wilson time slabs with fixed boundary convention. Compute one layer or patch by character integration, account for induced nonlocal terms, and seek local conditional influence control without the extensive plaquette penalty. No new reference models absent source correspondence, and no assumption of a gap or exponential clustering.


## From local Wilson interactions to a physical-time information budget (December 6, 2026)

!!! info "Result status: partial mathematical advance, not a mass-gap proof"
    **Conditional on:** the finite fundamental SU(2) stationary Wilson transfer and retained invariant subgraph chart. Fixed-boundary patch calculations have their own stated conditions. **Strongest supported claim:** all bridge-conditioned midpoint innovation charges sum to at most $2/n$ times the physical-time coarse loss, and actual one-step fine coercivity can amplify without commuting spatial projections. **Not claimed:** uniform full hidden-complement coercivity, inherited-boundary control, coarse infrared gap, equivalence of the stationary chart to the assessed phase, or independent certification. **Foundation:** Haar integration, positive operators, conditional variance and the spectral theorem. **Evidence:** [interior link decimation](https://github.com/grandchallenge/MATHSOLVE/pull/1458), [overlapping patch](https://github.com/grandchallenge/MATHSOLVE/pull/1461), [nested budget](https://github.com/grandchallenge/MATHSOLVE/pull/1472), [physical-time bridge budget](https://github.com/grandchallenge/MATHSOLVE/pull/1478). Each is a protected provisional research record.

### Why weak bare coupling does not eliminate information retained at a midpoint

A microscopic link in four dimensions belongs to six plaquettes. For SU(2), identify a group element with a unit quaternion. Orient the six staple paths from the start of the link to its end, and set $S$ equal to their sum. Integrating out the link $U$ replaces its six Wilson factors by

$$
e^{-6\beta} Z(\beta|S|),\qquad
Z(t)=\int_{S^3}e^{t x_0}\,d\omega(x)=\frac{2I_1(t)}t .
$$

The normalized Haar integral depends jointly on all six paths. Its log Hessian in $S$ is $\beta^2\mathrm{Cov}(U\mid S)$. At six aligned staples, the mixed curvature between the temporal pair divided by $\beta$ approaches $1/6$ as $\beta$ grows. The periodic Wilson measure has an elementary volume-uniform mean plaquette deficit of order $(1+\log\beta)/\beta$, so alignment is typical; the same rescaled mixed derivative along a common tangent perpendicular to both staples and their sum approaches $1/6$ in probability. This is not a lower bound on physical coarse leakage. Changing one staple can also concentrate two raw link conditional laws around distinct directions; their total variation distance tends to one. Thus ordinary worst-case microscopic Dobrushin contraction fails, not every possible gauge-invariant mixing argument.

For adjacent eliminated links the conditional factor is no longer a product of two independent single-link integrals. In a rotated retained chart it is $\int e^{\beta V\cdot T} Z(\beta|S+V|)\,dV$, times its constant action factor. We computed an actual overlapping patch consisting of two parallel spatial links across three time slices, with all exterior links fixed to identity. This is a specified conditional boundary, not a typical sample. There are seven shared plaquettes. In weak-coupling coordinates, the rigorous finite-patch limit is a Gaussian with per-color precision six times the identity minus the ladder adjacency matrix. Conditional expectations converge as well as joint moments, by the dominated radial integrals. Retaining one loop trace at the midpoint, the matched past/future loop covariance divided by its endpoint variance tends to $93864311/1764072737856$, approximately 0.005321 percent. The complementary loop gives approximately 0.108087 percent. These are nonzero local residuals, not uniform physical-time estimates. The patch spans a vanishing physical time as the mesh decreases.

### Three-time information and the exact relative loss

In the stationary chart let $K$ be the normalized positive reversible physical transfer, and $P$ a coarse conditional expectation. Write $A_n=PK^nP$, $B_n=(I-P)K^nP$. Inserting the two complementary projections between the time steps gives

$$
A_{2n}-A_n^2=B_n^*B_n.
$$

The quadratic form of this discrepancy on a coarse observable is the variance of its future predictor remaining after conditioning on the coarse midpoint. The full midpoint makes past and future independent, so it is also their expected conditional covariance given the coarse midpoint. A finite test basis can underestimate the conditional predictor norm, hence overestimate leakage; it cannot certify the whole physical space. No coarse Markov property is assumed.

Set $E_c=I-A_n$ and $E_f=I-QK^nQ$ on their respective sectors, with $Q=I-P$. Optimizing over fine response gives the exact effective loss $E_c-B_n^*E_f^{-1}B_n$, if $E_f$ is coercive. The goal is a strict uniform bound of the correction by a fraction of $E_c$, not a vanishing absolute interaction.

For nested retained subgraphs, the conditional projections $P_j$ are nested and $J_j=P_j-P_{j-1}$ are orthogonal. Their aggregate leakage is exactly $\sum_j\|J_jK^nf\|^2$, bounded by $\langle f,E_cf\rangle$ for coarse $f$. This does not yet pay the energy-inverted band charges. Indeed if $E_j$ are the band losses, an independent comparison $E_f\succeq\eta\bigoplus_j E_j$ permits the sufficient budget $\sum_j B_j^*E_j^{-1}B_j\preceq\eta(1-\theta)E_c$, where $B_j=J_jK^nP_0$ and $\theta>0$. The original unweighted sum has no guaranteed strict margin. A newly revealed block changes both the direct predictor and the conditional law of all links still hidden; one cannot charge only the new block and ignore that redistribution.

### A stationary local estimate and its limitations

If two initial configurations agree on the retained subgraph and differ on $r$ hidden links, the four-point log likelihood oscillation of the one-step stationary Wilson transfer is at most $4\beta r$. Magnetic and ground-state factors cancel from this oscillation. Comparing normalized transition rows yields a strict one-step fine energy form bound with coefficient $e^{-4\beta r}/2$, uniform in total volume. It deteriorates at weak coupling. The pointwise comparison alone does not improve by iteration.

We also obtained the mean plaquette deficit bound in the stationary chart itself: the top transfer eigenvalue is log-convex in inverse coupling by its positive variational characterization. Restricting a Rayleigh test vector to links within distance $\beta^{-1/2}$ of the identity bounds its log from below by minus a constant times volume times $1+\log\beta$. Differentiating the top eigenvalue gives the actual stationary spatial and temporal action expectation. Translation symmetry then gives the uniform per-plaquette bound $C(1+\log\beta)/\beta$. Typical alignment does not control arbitrary normalized states concentrated on rare events.

### The bridge: separate locally created information from inherited information

Condition on the full time slices immediately before and after the midpoint, denoted by $N$. The stationary three-time density is proportional to $\psi(x_-)T_1(x_-,x)T_1(x,x_+)\psi(x_+)$. At fixed $N$, the unknown ground-state endpoint weights cancel. The local midpoint law is exactly the six-staple Wilson integral, not a fitted law.

For a future predictor $g=K^nf$, let $M_j$ be its conditional expectation given the spatial reveal $Z_j$, and $L_j$ its conditional expectation given both $Z_j$ and $N$. The orthogonal innovation sum satisfies

$$
\sum_j\|L_j-L_{j-1}\|^2
\le\|g\|^2-\|Kg\|^2
\le\frac2n\langle f,(I-K^n)f\rangle.
$$

The last inequality follows from $\lambda^{2n}(1-\lambda^2)\le 2(1-\lambda^n)/n$ for every transfer eigenvalue $\lambda\in[0,1]$. At fixed physical time $na\to T$, this cost tends to zero relative to the coarse loss. It is uniform in volume and reveal depth. But the original increments obey the exact decomposition

$$
M_j-M_{j-1}=P_j(L_j-L_{j-1})+(P_j-P_{j-1})L_{j-1}.
$$

The first contribution is the local innovation just bounded. The second is the redistribution of information inherited from the neighboring slices. It is not orthogonal to the first within a band, and it may retain the slow physical modes. Conditioning on the neighboring slices is a proof instrument, not a new definition of the physical coarse space.

There is also an exact conditional rare-event estimate. For a single midpoint link, the total deficit of its six plaquettes is the sum of frustration $F=6-|S|$ and removable energy $D=|S|-U\cdot S$. The first is fixed by the neighboring environment. The second fluctuates with $U$. For $0<s<1$, the Haar integral gives

$$
\mathbb E[e^{s\beta D}\mid\text{environment}]
\le C(1-s)^{-3/2}.
$$

This follows from the two-sided radial estimate $Z(t)\asymp e^t(1+t)^{-3/2}$. It also bounds the sum of removable energies for independent conditional link sets with no shared plaquettes. A rare bridge event of conditional probability at most $p$ can carry predictor squared norm at most $4\mathcal E_n(f)/n+2p\|g\|^2$, with $\mathcal E_n(f)=\langle f,(I-K^n)f\rangle$. The remaining norm term cannot be paid out of the physical energy solely by taking $p$ small: a rare but persistent state can have arbitrarily small physical loss. Nor does this bound control the fixed frustration $F$. We need actual energy-weighted boundary control.

### Physical-time amplification: a more attainable microscopic target

A better comparison uses the common probability mass of the two transition rows rather than their pointwise density ratio. A log likelihood oscillation bounded by $4\beta r$ implies common mass at least $2/(1+e^{2\beta r})$. To see why this helps, compare two independent draws from the same hidden fiber by passing through a common future configuration. Integrating the squared triangle inequality against the overlap measure gives the one-step form

$$
I-K\succeq\delta Q,\qquad
\delta=\frac1{2(1+e^{2\beta r})}.
$$

The exponent is now $2\beta r$, rather than $4\beta r$. The projection $Q$ is the entire hidden complement of the retained subgraph, not merely a newly revealed link. This is a volume-independent estimate for fixed $r$.

The earlier pointwise estimate could not be improved by iterating the kernel. But the energy-form estimate CAN be amplified. For a positive contraction $K$, put $E=I-K$. The scalar inequality $1-\lambda^n\ge n(1-\lambda)/(1+n(1-\lambda))$ and inverse order of positive operators give

$$
I-K^n\succeq nE(I+nE)^{-1}
\succeq\frac{n\delta}{1+n\delta}Q.
$$

No commutation of $K$ and $Q$ is needed. This is the decisive difference between iterating the raw comparison and using the spectral calculus. Moreover $n(1-\lambda)\lambda^{2n}\le 1-\lambda^n$ gives

$$
\|QK^nf\|^2\le\frac{1}{n\delta}\langle f,E_cf\rangle
$$

for coarse $f$. Together the amplified fine loss and leakage estimate yield

$$
B_n^*E_f^{-1}B_n
\preceq\frac{1+n\delta}{(n\delta)^2}E_c.
$$

If $x=n\delta>(1+\sqrt5)/2$, the right coefficient is strictly less than one. As $x$ tends to infinity the fine loss tends to one and the cross charge tends to zero. In particular a microscopic loss tending to zero more slowly than $a$ suffices at fixed positive physical time. This does not require an independent lower bound on $E_c$ for the cross estimate; an actual coarse gap remains indispensable to the full theorem.

The assessed external statement [WilsonRegularity.running](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/ChallengeSpec.lean) gives a positive slope $b$ of $\beta/\log(1/a)$, not a numeric slope. Conditional on that running law in the present fundamental stationary chart, a fixed value of $r$ yields $n\delta$ of order $a^{2br-1+o(1)}$ at fixed physical time. The sufficient estimate works when $2br<1$, deteriorates when $2br>1$, and the equality case is undecided from the slope alone. No such conclusion is established for a growing hidden complement. No assertion is made that the actual selected Wilson family satisfies the condition for a fixed number of hidden links.

### What is still required?

The canonical proof spine now isolates a new target: derive an actual one-step fine form bound of order $a$ or stronger on a growing retained-complement projection, or a uniform energy-relative sum for inherited boundary information. A direct conditional variance estimate under the bridge law is not automatically such a bound: it omits the variance of the conditional mean inherited from neighboring slices. We must not assume away this low-frequency contribution. Coarse infrared coercivity and phase-compatible transfer on the dense physical word domain remain distinct obligations.

| Question | Answer |
| --- | --- |
| What is proved? | Actual local and overlapping Wilson integrals, fixed-patch limiting trace leakage, exact nested and three-time variance identities, volume-uniform stationary energy density, bridge-conditioned innovation sum, fixed-fiber overlap and noncommuting physical-time amplification. |
| What is checked? | Exact lattice incidences, quaternion identities, rational operator and conditional covariance checks; the latest tranche includes 3,930 scalar spectral tests, 256 probability-overlap tests, 24 nested three-time tests and 32 noncommuting matrix tests. |
| What remains open? | Full growing-block fine coercivity or inherited-boundary estimate, independent coarse infrared loss, source representation and phase bridge, positive physical mass gap. |
| What requires external verification? | Independent proof review, full source-semantic and continuum correspondence, eventual certification. |

**Working control:** a reversible four-state transfer can have a slow direction with one third of its squared norm in the coarse sector and two thirds in the fine sector. With eigenvalue $1-1/(2n^2)$, the direction survives $n$ steps. The limiting diagonal losses are $2/3$ and $1/3$, but the squared cross term is $2/9$, exhausting the Schur budget. Its bridge innovation is small. This is an abstract falsifier of a proof shortcut, not a counterexample to Wilson Yang–Mills.


## 9. First executable step

Read #164 and the protected audit and physical-gap records above. The MRS lane requires the actual rooted source activity bridge. The Wilson lane requires a growing-complement one-step fine form or inherited-boundary budget with physical-time amplification, independent coarse coercivity and phase-compatible physical Gram transfer. Work against protected source locks and return an exact theorem, falsification, or named blocker.
