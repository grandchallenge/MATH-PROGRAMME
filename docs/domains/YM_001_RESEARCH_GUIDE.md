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


## Collective relaxation and the environmental information problem (December 2026)

!!! info "Result status: exact conditional relaxation and a new environmental susceptibility criterion"
    **Conditional on:** the finite fundamental SU(2) stationary Wilson transfer, retained subgraph and independent hidden-link geometry. The coherent-history comparison uses specified pinned endpoints. **Strongest supported claim:** arbitrarily many conditionally independent hidden trajectories relax with a maximal correlation bounded by $\tanh(\beta)^n$; a dimension-independent Fisher metric identifies the remaining collective susceptibility. A prescribed coherent history has a provable extensive relative density cost. **Not claimed:** a uniform susceptibility bound under the actual stationary law, full physical-size blocking, phase correspondence, physical mass gap or independent certification. **Foundation:** conditional probability, Haar integration, compact transfer operators, covariance projections and dominated finite-patch asymptotics. **Evidence:** [collective conditional relaxation](https://github.com/grandchallenge/MATHSOLVE/blob/0a21038654c18d880edf6b996f64f2f48d118047/work_packages/YM_D003_WILSON_CONDITIONAL_WORLDLINE_RELAXATION.md) and [latent field susceptibility and coherent histories](https://github.com/grandchallenge/MATHSOLVE/blob/4ea45532601c19d18f20d0311374ae4de2bdd25c/work_packages/YM_D003_WILSON_LATENT_FIELD_SUSCEPTIBILITY.md).

### Many hidden links can relax together without paying for their number

On an even cubic spatial torus of side $\ell\ge4$, hide positive x-directed links starting at vertices with even y and z coordinates. The set $H$ has $r=\ell^3/4$ links. Every spatial plaquette has at most one hidden link. Retain all other links, the set $R$. This is a growing set but not yet a full coarse graph at fixed physical blocking scale.

Fix the retained links at every time of a finite interval and the complete configurations at the two endpoints. The unknown endpoint ground-state factors are then fixed. A hidden link follows an actual conditional Wilson path with weight

$$
\exp\left[\beta\sum_t U_t\cdot U_{t+1}
+\beta\sum_{t\,\mathrm{interior}}U_t\cdot s_t\right],
$$

where $s_t$ is the sum of four spatial staples and the measure is a product of normalized SU(2) Haar measures. Since no two hidden links share a spatial plaquette, their paths factorize exactly. The staples may be frustrated and may vary arbitrarily with time.

For each path the forward and reverse conditional transitions have density proportional to $e^{\beta U\cdot V}$ times a positive destination-dependent field and message. The four-point log likelihood oscillation is at most $4\beta$. As in the earlier overlap comparison this bounds both forward and reverse total-variation row distances by $d=\tanh\beta$. Conditional expectation and its adjoint therefore both contract the oscillation of bounded real functions by $d$. Their positive compact composition has eigenvalues at most $d^2$ on centered functions: nonzero eigenfunctions are bounded by the compact positive kernel, and the oscillation inequality applies to each. This establishes a centered conditional L2 operator norm at most $d$, even for nonstationary single-link marginals. Composing over $n$ steps gives $d^n$.

Tensorization is crucial. Each hidden link's conditional L2 space splits into constants and centered functions. In a product sector with $k\ge1$ centered factors the channel norm is at most $d^{nk}$. Thus the entire nonconstant collective sector has norm at most $d^n$, not $r d^n$. The bound covers arbitrary square-integrable functions of the hidden configuration. It is independent of the number of hidden links.

For the stationary physical energy $\mathcal E_n(h)=\langle h,(I-K^n)h\rangle$, conditional covariance and reversibility now give

$$
\mathcal E_n(h)\ge(1-d^n)\mathbb E\,\mathrm{Var}(h(X_0)\mid\mathcal C_L),
$$

where $\mathcal C_L$ includes retained history and full endpoints of the buffered interval from $-L$ to $n+L$. This is a physical energy comparison, not a statement about a sampling chain.

### Distant boundaries can be forgotten, nearby history cannot be discarded

For positive messages $f,g$ define their log-ratio oscillation $D(f,g)=\mathrm{osc}(\log(f/g))$. The integral operator with kernel $e^{\beta U\cdot V}$ contracts this distance by $d$. To see this, interpolate geometrically between the two messages. The derivative of the log integral is a conditional expectation of their log-ratio, and the row overlap bounds its oscillation. Common field multiplication cancels in the ratio. Changing a fixed hidden endpoint initially costs at most $4\beta$ in oscillation; after $L$ edges its cost is at most $4\beta d^{L-1}$.

For all hidden lines and both endpoints, the resulting pair density ratio has log-oscillation bounded by $\epsilon_L=8\beta r d^{L-1}$. Normalizing and mixing over actual endpoint values costs at most $e^{2\epsilon_L}$ in the energy comparison. At fixed finite spatial lattice and coupling, sending the buffer to infinity removes this cost by convergence of conditional expectations. With $\mathcal R_\infty$ the full retained temporal history, the result is

$$
\mathcal E_n(h)\ge(1-d^n)\mathbb E\,\mathrm{Var}(h(X_0)\mid\mathcal R_\infty).
$$

The order of limits here is fixed: this history limit is taken separately at each finite spatial lattice. No continuum/infinite-volume interchange is assumed. If the running law is $\beta\sim b\log(1/a)$ and $na\to T>0$, then $d^n\le\exp[-2n/(1+e^{2\beta})]$ tends to zero for $2b<1$. This sufficiency condition no longer depends on $r$, but concerns history-conditioned variance rather than instantaneous fine variance. The external existence specification does not give a numerical slope sufficient to assert this condition in our chart.

Integrating out the hidden trajectories also generates retained interactions. For one hidden path its log partition function has mixed field Hessian equal to $\beta^2$ times its two-time covariance. The channel estimate bounds this Hessian at time separation $j$ by $\beta^2 d^j$ in unit field directions. Counting plaquettes (at most four affected hidden fields for one retained link, at most twelve staple-link occurrences per field) bounds the induced two-sided temporal interaction tail beyond distance $m$ by $96\beta^2d^m/(1-d)$ per retained link and time. Near-time interactions can remain large.

The missing variance is exactly the difference between prediction from the full retained history and prediction from the retained slice alone. Since the two conditioning algebras are nested,

$$
\|Q_Rh\|^2=\mathbb E\,\mathrm{Var}(h\mid\mathcal R_\infty)
+\|\mathbb E[h\mid\mathcal R_\infty]-P_Rh\|^2 .
$$

The first term is controlled collectively; the second is not. A slow physical mode may be recoverable from neighboring retained slices even though every hidden path relaxes when those slices are prescribed. This is the environmental information problem.

### The environment is an exact mixture, not an independent collection of fields

Let $Z=X_{0,R}$, let $U$ be the hidden midpoint, and condition additionally on the two full neighboring slices $X_-$ and $X_+$. The unknown ground-state factors cancel. Given these variables the hidden law is a product of tilted Haar measures,

$$
d\nu_S(U)=\prod_{e\in H}
\frac{e^{\beta U_e\cdot S_e}}{Z_1(\beta|S_e|)}\,d\omega(U_e),
\qquad S_e=s_e(Z)+X_{-,e}+X_{+,e},
$$

with $Z_1(t)=2I_1(t)/t$. Given only the instantaneous retained links, the actual hidden law is a mixture of these products with mixing distribution $\sigma_z$, the conditional law of $S$ given $Z=z$. It is essential not to assume the field coordinates of $\sigma_z$ are independent.

For $m_z(S)=\mathbb E_{\nu_S}h_z$ and $v_z(S)=\mathrm{Var}_{\nu_S}(h_z)$, total variance gives

$$
\|Q_Rh\|^2=W(h)+V(h),\qquad
W(h)=\mathbb E[v_Z(S)],\quad
V(h)=\mathbb E\,\mathrm{Var}_{\sigma_Z}(m_Z).
$$

The Markov property at the full neighboring slices implies that the retained-history predictor is the conditional expectation of $m_Z(S)$ given that history. Its additional variance beyond the retained midpoint is therefore bounded by $V(h)$. Conditioning on the neighboring slices also gives $W(h)\le2\mathcal E_1(h)$, because the one-step prediction variance is $\|h\|^2-\|Kh\|^2$.

The actual environmental mixing law has a useful explicit density. Put $w(x)=e^{-\beta H_{sp}(x)/2}$, where $H_{sp}$ is the spatial Wilson deficit, and let $\psi$ be the positive ground state. Integrating out the hidden midpoint gives the density of the adjacent full slices conditional on the retained midpoint, relative to product Haar and up to normalization:

$$
\psi(x_-)w(x_-)\psi(x_+)w(x_+)
\exp\left[\beta\sum_{e\in R}z_e\cdot(x_{-,e}+x_{+,e})\right]
\prod_{e\in H}Z_1(\beta|s_e(z)+x_{-,e}+x_{+,e}|).
$$

The field law is the pushforward under the displayed field map. The product of Bessel factors is local in the hidden-link index, but the two endpoint weights still contain the actual unknown ground state. Replacing these weights by products would change the problem.

For example, let $\mu(X_0)$ and $C(X_0)$ be the mean and covariance of the hidden-link quaternion vector at the next time conditional on the full midpoint. The past and future neighbors are independent with the same conditional law. Consequently

$$
\mathrm{Cov}_{\sigma_z}(S)=
2\mathbb E[C(X_0)\mid Z=z]+4\mathrm{Cov}(\mu(X_0)\mid Z=z).
$$

The second term can encode coherent predictions across many links. Bounds on individual diagonal variances do not control its largest eigenvalue.

### A dimension-independent metric for the remaining susceptibility

A shift of $S_e$ changes the hidden conditional distribution through the score $\beta(U_e-\mathbb E U_e)$. Let $C_e$ be the positive definite covariance of $U_e$ in $\nu_S$. Exact differentiation yields $\nabla_{S_e}m_z=\beta\mathrm{Cov}_{\nu_S}(h_z,U_e)$. Centered coordinate functions of different hidden links are mutually orthogonal. Projecting the centered observable onto their span gives the exact inverse Fisher metric inequality

$$
\sum_e(\nabla_e m_z)^T(\beta^2C_e)^{-1}\nabla_e m_z
\le v_z(S).
$$

The constant is one regardless of hidden-set size, and this applies even to nonlinear functions of the entire hidden slice. For $t=\beta|S_e|$, the covariance eigenvalues are $A'(t)$ in the radial direction and $A(t)/t$ in the transverse directions, where $A=Z_1'/Z_1$; at zero both are $1/4$. The earlier radial Haar estimate gives $C_e\preceq C_0(1+t)^{-1}I$. A scalar metric with weight $(1+t)/(C_0\beta^2)$ is therefore an alternative, more restrictive gradient budget.

A sufficient target is a weighted variance inequality under the actual environmental field law:

$$
\mathrm{Var}_{\sigma_z}(m_z)
\le M\int\sum_e(\nabla_e m_z)^T
(\beta^2C_e)^{-1}\nabla_e m_z\,d\sigma_z.
$$

It is enough to prove this for attainable conditional predictors, or in integrated form over retained $z$; a full weighted Poincare inequality for arbitrary functions of the field is stronger than necessary. We have not proved it. If established, it gives $V(h)\le M W(h)$ and hence

$$
I-K\succeq\frac{1}{2(1+M)}Q_R.
$$

The earlier physical-time amplification then supplies a strict relative energy budget if $M(a)=o(1/a)$. Even $M(a)\le C/a$ can suffice by choosing a sufficiently long fixed physical time. We do not need a cutoff-independent environmental Poincare constant. The independent coarse gap, full physical blocking and phase correspondence still remain.

For a necessary additive test choose local invariant loop observables $W_e$ with conditional means $m_e$ and variances $v_e$. Given $Z=z$, the within-environment variance of a weighted sum is $\sum_e c_e^2\mathbb E_{\sigma_z}v_e$, while its between-environment variance is $c^T\mathrm{Cov}_{\sigma_z}(m)c$. The latter matrix must be controlled relative to the former diagonal matrix for the accessible invariant coefficients. This is a genuine collective susceptibility test, not a sufficient condition for all nonlinear observables.

### A coherent environment can amplify very small local differences

A working control is necessary before trying to prove the weighted inequality. Use the same independent hidden set and fix full endpoint configurations at times -2 and 2 to identity. Fix the retained midpoint to identity. Compare two genuine retained histories. In the first all retained links are identity. In the second, at times -1 and 1 all retained x-links are the same quaternion $q_\theta$ with angle $\theta/\sqrt\beta$ from identity; all other retained links are identity. Every hidden link sees four identical retained spatial staples at each time. These configurations satisfy the exact plaquette incidence constraints; there is no independent fitting of effective fields.

The hidden three-layer conditional path has four temporal bonds and four spatial anchors at each interior time. In coordinates $U_t=\exp(x_t/\sqrt\beta)$ its rigorous finite-patch Laplace limit has per-color precision

$$
L=\begin{pmatrix}6&-1&0\\-1&6&-1\\0&-1&6\end{pmatrix}
$$

and linear source $(4\theta,0,4\theta)$ in the displacement direction. The anchors dominate a positive quadratic norm uniformly in the scaled chart, with a finite constant depending on the fixed displacement. The scaled Haar Jacobian is bounded, so dominated convergence applies to moments as well as normalization. The midpoint variance per component is $3/17$, and the midpoint mean in the displaced direction is $4\theta/17$. Set $\theta=17/4$ so that this mean is one.

For each hidden link use the genuine gauge-invariant spatial plaquette trace at the midpoint, scaled as $W_e=2\beta(1-u(U_p))$. It tends to the squared Gaussian norm. In the first history its mean and variance tend to $9/17$ and $54/289$; in the second they tend to $26/17$ and $258/289$. A single loop is noisy, but averaging many independent loops suppresses its conditional variance by $1/r$.

In a test mixture assigning equal weights to these two conditional laws, the fraction of collective variance explained by the history tends exactly to

$$
\frac{289r}{289r+624}.
$$

It tends to one as the hidden set grows. Both histories have local mean plaquette deficit of order $1/\beta$. Thus small local deficits and conditional independence alone do not exclude coherent collective information. The binary mixing weights in this test are artificial, not actual stationary Wilson probabilities. We have falsified a proof shortcut, not the physical gap.

### The actual Wilson weight pays for this specific coherent disturbance

It is important to calculate the actual cost rather than infer typicality from the test mixture. Still with the same pinned endpoints and retained midpoint, compare the two continuous conditional retained-history densities after integrating the hidden paths. Let $I_\theta(\beta)$ be the single-line integral of the nonnegative deficit action. All retained-only spatial plaquettes have zero deficit in both specified histories; the $3r$ retained x-links each contribute four temporal deficits. The exact density ratio is

$$
\frac{p_\beta(\theta)}{p_\beta(0)}
=e^{-12\beta r(1-\cos(\theta/\sqrt\beta))}
\left(\frac{I_\theta(\beta)}{I_0(\beta)}\right)^r.
$$

The same Laplace limit gives the hidden free-energy change $20\theta^2/17$: minimize the quadratic energy with precision $L$ and source $(4\theta,0,4\theta)$, including its constant $4\theta^2$. The retained temporal cost is $6\theta^2$ per hidden line. Therefore

$$
\lim_{\beta\to\infty}\frac1r\log\frac{p_\beta(\theta)}{p_\beta(0)}
=-\frac{122}{17}\theta^2 .
$$

The per-line limit is independent of hidden-set size. The specified coherent displaced history is exponentially disfavored in relative density. The mechanism is clear: collective observations can amplify a common signal, but generating this particular common signal costs extensive action. The actual stationary problem requires balancing the energy and entropy of all admissible competing environments, not just these two point configurations. A pointwise density ratio does not control the mass of neighborhoods or establish a Poincare constant; the endpoint boundary is pinned here and not the full stationary mixture.

### Trust quartet and next decisive estimate

| Question | Answer |
| --- | --- |
| What is proved? | Actual growing-set conditional factorization and relaxation; endpoint forgetting and temporal Hessian localization; exact stationary latent field mixture and covariance identities; dimension-independent Fisher metric charge; conditional susceptibility criterion; coherent-history test and actual pinned relative density cost. |
| What is checked? | Five lattice sizes, exact conditional-channel and tensor controls; final latent-field replay includes 80 score projections, 9 mixture controls, 5 incidence budgets, 12 Gaussian ratio checks, 32 two-sided covariance identities and the exact free-energy coefficient. |
| What remains open? | Actual collective susceptibility of the environmental mixing law on growing sets, successive-color physical blocking, independent coarse infrared coercivity, phase-compatible reconstruction and physical mass gap. |
| What requires external verification? | Independent mathematical and source-semantic scrutiny and eventual certification. |

**Next bounded proof attempt:** estimate the collective covariance of the actual conditional staple-field law with instantaneous retained geometry fixed, including its endpoint ground-state weights and the energy/entropy of competing coherent histories. First test the necessary additive loop-mean covariance inequality; then extend to the attainable nonlinear predictors. The proof target is a susceptibility growing more slowly than inverse physical mesh, or a different direct energy estimate. Do not replace the actual mixing law by independent fields, equate conditional history relaxation with an instantaneous physical gap, or assume global clustering.


## A geometric discriminator: non-Abelian holonomy and the Maxwell control (December 7, 2026)

!!! info "Result status: exact geometric comparison, not a mass-gap proof"
    **Conditional on:** a finite spatial SU(2) Wilson lattice with specified square loops; a coverage assumption is needed for unweighted connection coercivity. **Strongest supported claim:** incompatible parallel transports create an explicit connection-Laplacian potential at physical length, controlling the horizontal projector's sensitivity on regular gauge orbits. **Not claimed:** actual running Wilson frustration, quantum physical coercivity, or a mass gap. **Evidence:** [protected geometric derivation and Maxwell control](https://github.com/grandchallenge/MATHSOLVE/blob/0a195e3c2bf4a500bd5ffc6bdb0a260f79a35191/work_packages/YM_D003_WILSON_HOLONOMY_COERCIVITY_MAXWELL_CONTROL.md).

The preceding conditional information bounds remain useful tools. But the principal nonperturbative burden has moved repeatedly into the environment. We now require a specifically non-Abelian discriminator and a route to physical energy before pursuing further conditional reductions. General connection-Laplacian frustration theory is established; see [Bandeira, Singer and Spielman](https://arxiv.org/abs/1204.3873). No novelty over that literature is asserted.

### Incompatible parallel transports

For holonomies $U,V$ based at one vertex, define the gauge-invariant commutator deficit

$$
J(U,V)=1-\frac12\mathrm{Re}\,\mathrm{Tr}(UVU^{-1}V^{-1}).
$$

For unit quaternions $U=(u_0,u)$ and $V=(v_0,v)$, the difference $UV-VU$ has imaginary part $2u\times v$ and zero scalar part. Multiplication by unit quaternions preserves norm, so $J=2|u\times v|^2$. The matrix measuring the two adjoint transport mismatches is

$$
M=4[(|u|^2+|v|^2)I-uu^T-vv^T].
$$

Writing $s=|u|^2+|v|^2$, its minimum eigenvalue is $2(s-\sqrt{s^2-4|u\times v|^2})$. For positive $s$, rationalization and $s\le2$ give $M\succeq(2J/s)I\succeq JI$. At zero $s$, both vanish. No nonzero adjoint direction can remain invariant under two incompatible transports. Commuting holonomies have a common invariant axis; the Abelian adjoint action is trivial.

### Use physical-size loops, not just bare plaquettes

Let $D_e\phi=\phi_x-\mathrm{Ad}_{U_e}\phi_y$ for an oriented edge from $x$ to $y$. Its squared norm is gauge invariant. For each vertex take three coordinate squares of side $k$ lattice edges, with physical side $L=ka$. Let $F_k(x)$ be the largest commutator deficit of a pair of their holonomies. Telescoping around a loop of $4k$ edges bounds its mismatch square by $4k$ times the sum of squared edge differences. Across all translated squares each positive edge occurs exactly $4k$ times. Consequently

$$
\frac1{a^2}\sum_e|D_e\phi|^2
\ge\frac1{16L^2}\sum_x F_k(x)|\phi_x|^2 .
$$

This holds for every spatial link configuration. For fixed physical $L$ there is no mesh penalty. For shrinking loops in a smooth bounded-curvature connection, their imaginary parts are of order $L^2$, so the commutator deficit is of order $L^8$. That estimate alone gives no fixed physical coercivity scale.

If the lattice is partitioned into cubes of side $k$ and each cube has fraction $p>0$ of its sites with $F_k\ge f_0>0$, then

$$
\sum_x|\phi_x|^2
\le k^2\left(\frac{32}{pf_0}+1+\frac2p\right)\sum_e|D_e\phi|^2 .
$$

Apply scalar block Poincare to $|\phi|$, whose edge differences are bounded by the covariant differences. Good sites control the block mean; the gradient controls deviations. This is a coverage assumption, not a consequence of positive average frustration. A large identity-link region supports an adjoint test field with a Rayleigh quotient of order inverse squared physical radius. Probabilistic arguments must account for concentration in rare nearly flat regions.

### What does the operator measure?

The infinitesimal gauge action on links has tangent map $D$. Thus $D^*D$ is the gauge-orbit metric. When invertible, the orthogonal horizontal projector is $\Pi=I-D(D^*D)^{-1}D^*$. Writing $D^+=(D^*D)^{-1}D^*$, differentiation gives

$$
\dot\Pi=-\Pi\dot D D^+-(\Pi\dot D D^+)^*.
$$

A link velocity $\eta$ satisfies $\|\dot D\|\le2\sqrt3\|\eta\|_\infty$. The coverage estimate bounds the inverse singular value of $D$, hence horizontal sensitivity uniformly in mesh for velocities of order $a$. This controls one regular-quotient geometric singularity. It does not bound the quantum orbit measure's curvature or prove a Poincare inequality on physical wavefunctions.

### Exact massless negative control

In the noncompact quadratic lattice Maxwell theory remove zero spatial modes and quotient linear gradient gauge directions. A transverse Fourier mode has curl eigenvalue $\lambda=4\sum_i\sin^2(ap_i/2)$. Its rescaled transfer kernel is proportional to

$$
\exp[-\alpha(q^2+q'^2)/2+qq'],\qquad \alpha=1+\lambda/2.
$$

Gaussian integration gives the ground state proportional to $e^{-\gamma q^2/2}$ with $\gamma=\sqrt{\alpha^2-1}$. The normalized stationary transfer has conditional mean $e^{-\omega}q$, where $\omega=2\mathrm{arsinh}(\sqrt\lambda/2)$. Its centered quadratic $q^2-1/(2\gamma)$ has eigenvalue $e^{-2\omega}$. Summing over three independent free color copies makes a global color singlet without changing that eigenvalue. This is a linear gauge control with a global singlet restriction, not the nonlinear Gauss law.

At lowest nonzero momentum on a torus of physical period $R=a\ell$, the physical energy is

$$
\frac{4}{a}\mathrm{arsinh}(\sin(\pi/\ell))
\longrightarrow \frac{4\pi}{R}.
$$

It tends to zero as physical volume grows. Any uniform gap argument also applying to this free control is insufficient. The non-Abelian commutator potential, by contrast, vanishes identically for Abelian holonomies. The question is whether it enters an actual quantum energy estimate and survives at fixed physical length in the interacting Wilson measure.

**Trust quartet:** commutator identity, loop incidence, coverage bound, horizontal projector formula and Gaussian dispersion proved; 128 rational quaternion forms, five exact loop incidence counts, 32 projector and 32 coverage controls replayed on the exact candidate, with five floating dispersion checks; actual physical-scale frustration, rare-region control, quantum energy bridge, phase and gap open; independent verification required before certification.

## A diagnostic correction: thin-loop frustration is not infrared coercivity (December 7, 2026)

!!! info "Result status: actual stationary Wilson estimates, not a mass-gap proof"
    **Conditional on:** the finite fundamental SU(2) stationary chart and square loops of side $k$ with spatial period at least $2k$. **Strongest claim:** at fixed physical contour length and logarithmic running, the two thin loop holonomies approach independent Haar, and their centered commutator loses its low physical-energy spectral weight. **Not claimed:** renormalized holonomy convergence, a gap on all physical states, phase correspondence, or independent certification. **Evidence:** [protected proof and exact-candidate replay](https://github.com/grandchallenge/MATHSOLVE/blob/34becc5317a48238852c3faa85980a2382c2d02e/work_packages/YM_D003_WILSON_THIN_LOOP_SPECTRAL_CONTROL.md).

### Conditional microscopic randomness accumulates along a thin loop

Choose the xy and xz squares of side $k$ at a common vertex. Their opposite x-directed sides each contain $k$ exclusive links. No two selected links share a spatial plaquette. Conditional on the two full neighboring slices and every other midpoint link, their law factors exactly into the six-staple Haar tilts. Each factor is a translate of the central density

$$
p_t(q)=\frac{e^{tq_0}}{Z_1(t)},\qquad
t\le6\beta,\qquad Z_1(t)=2I_1(t)/t.
$$

In the irreducible representation of dimension $d$, its Fourier scalar is $I_d(t)/I_1(t)$, by the SU(2) character integral. The integer-order Bessel ratios decrease with order: the ratio $I_{j+1}/I_j$ equals the mean of $x$ under the positive density proportional to $e^{tx}(1-x^2)^{j-1/2}$, by integration by parts. Thus the largest nonconstant Fourier scalar is at most $I_2/I_1$. The tilted Haar radial integral bounds its defect from one below by $c/(1+t)$. The squared Haar L2 density norm is $Z_1(2t)/Z_1(t)^2$, at most $C(1+t)^{3/2}$ by the same radial estimates.

Multiplication by fixed group elements preserves Haar L2 norms, and convolution of the selected independent factors contracts the centered density norm. The resulting single-loop density differs from Haar in L2 by at most

$$
\epsilon=C(1+\beta)^{3/4}e^{-c(k-1)/(1+\beta)}.
$$

The pair's joint density differs from Haar product in L1 by at most $2\epsilon$. These bounds are uniform in the conditioned environment, including frustration and endpoint values. They therefore also hold after averaging the remaining midpoint links or conditioning only on the previous full slice. At $ka\to L>0$ and $\beta=O(\log(1/a))$, the error vanishes faster than any power of the mesh. This is related to the established length-dependent ultraviolet divergence of thin Wilson lines; see [Monahan](https://doi.org/10.1103/PhysRevD.97.054507). The present estimate uses the actual conditional Wilson kernel rather than perturbation theory.

### Raw holonomy incompatibility has abundant coverage, but is spectrally fast

For $J=2|u\times v|^2$ with independent Haar quaternions, the imaginary squared norms have first and second moments $3/4$ and $5/8$, and the angle cosine of the two axes is uniform on [-1,1]. Thus the Haar mean of $J$ is $3/4$, its second moment is $5/6$, and its variance is $13/48$. The stationary Wilson moments approach these constants.

On each prescribed cube of $k^3$ sites, partition the basepoints into $k^2$ groups of size $k$: hold x fixed, take y through the block and choose z by a cyclic offset of y. Within a group, the exclusive opposite sides are disjoint and no two selected links share a spatial plaquette. Conditional on the rest and both adjacent slices, its $k$ loop pairs are independent. For sufficiently small error, each has mean deficit at least $1/2$ and hence probability at least $1/8$ of deficit at least $1/4$, since $0\le J\le2$. Hoeffding's inequality and a union bound over groups give

$$
\Pr(\#\{x\in B:J_x\ge1/4\}<k^3/16)\le k^2e^{-k/128}.
$$

This verifies the preceding geometric coverage hypothesis with high probability for each prescribed block, not simultaneously at arbitrary spatial volume. It controls the connection Laplacian, not the physical Hamiltonian.

To test physical relevance, center $f=J-\mathbb E_\pi J$. Its stationary squared norm tends to $13/48$. The uniform conditional Haar bound implies $\|Kf\|_2=O(\epsilon)$, using prediction from the previous full slice. Let $H_a=-(1/a)\log K$ be the normalized physical energy generator in this chart. For its spectral projection onto energies from zero to $M$,

$$
\|E_{[0,M]}f\|^2\le e^{2aM}\|Kf\|^2.
$$

For each fixed finite physical energy threshold this tends to zero, although the original variance does not vanish. Thus the raw commutator's nontrivial fluctuations have vanishing low-energy spectral weight. A thin loop can exhibit almost maximal random noncommutativity from ultraviolet perimeter fluctuations alone. It cannot, by that fact alone, establish dynamically generated infrared mass. The conclusion does not exclude slow physical modes with negligible overlap with this bounded raw observable.

### Revised geometric target

We should now require a physically resolved geometric observable, not just a contour of fixed length assembled from bare links. Gauge-covariant smoothing at a fixed physical radius is one candidate; properly renormalized extended observables are another, but scalar renormalization need not preserve group-valued holonomies. Neither has yet been matched to the reviewed phase. A new geometric comparison and an actual physical-energy identity are required on the same resolved variables. In particular the weighted orbit-curvature approach depends on the ground-state weight, as in [Mondal](https://doi.org/10.1007/JHEP12(2023)191); unweighted connection coercivity is not enough.

**Trust quartet:** proved uniform conditional Fourier contraction, raw joint Haar limit, Haar moments, block coverage and physical spectral exclusion; checked six lattice geometries, exact moments and coverage constants, and 180 floating Bessel order controls; open resolved geometry, a physical coercivity mechanism, phase correspondence and mass gap; independent mathematical scrutiny required before promotion.

## Exact blocking can lose the mass scale: a forward Wilson response (December 8, 2026)

!!! info "Result status: exact RG falsifier and finite-lattice scale-response identity"
    **Conditional on:** fundamental SU(2) periodic Wilson action; stationary physical chart for the spectral statement; fixed coarse box for the uniform action limit. **Strongest claim:** exact thin-path blocking drives the whole coarse action toward Haar while losing overlap with the finite-energy centered sector. A massless Maxwell control exhibits the same crossover. An alternative Maxwell-normalized Wilson flow response has an exact evolution law. **Not claimed:** a weak-coupling sign, physical-scale mass generation, resolved RG closure, phase correspondence or a gap. **Evidence:** [protected derivation](https://github.com/grandchallenge/MATHSOLVE/blob/aea5775852205e9ceb5101e08a235f7a55d294ef/work_packages/YM_D003_WILSON_RG_SKELETON_FLOW_RESPONSE.md).

### The whole coarse action, not merely a single loop

On the fine torus of side $km$, retain the coarse vertices on the grid of spacing $k$ and represent each coarse edge by the product of its $k$ fine links. The exact maps compose for multiplicative blocking factors. Select the $k-2$ interior links of every path. No selected pair shares a plaquette, since different parallel paths are at least $k$ links apart transversely and selected perpendicular paths cannot meet a coarse vertex. Condition on the complement, and also the neighboring full slices in the stationary spatial case. The selected links have independent six-staple Haar tilts. Two applications of the Haar L2 density bound, with the intervening Fourier contractions, give

$$
\|p_e-1\|_\infty\le
\eta=C(1+\beta)^{3/2}e^{-c(k-4)/(1+\beta)}
$$

for the conditional density of each coarse product. If there are $N$ coarse edges, the joint density lies between $(1-\eta)^N$ and $(1+\eta)^N$; these bounds survive averaging. Thus the exact effective action relative to product Haar satisfies

$$
\mathrm{osc}(S_{\mathrm{eff}})\le N\log\frac{1+\eta}{1-\eta}.
$$

It tends uniformly to a constant in a fixed coarse box at fixed physical block length and logarithmic running. The bound includes all induced interactions, not only a plaquette truncation. It is not uniform in arbitrarily large coarse volume.

For the stationary spatial transfer, both the stationary coarse density and the next-slice coarse density conditional on the full current slice satisfy the same bounds. Their ratio differs from one by at most $\tau=((1+\eta)/(1-\eta))^N-1$. Cauchy-Schwarz gives $\|Kf\|_2\le\tau\|f\|_2$ for every centered coarse observable. Consequently the centered coarse conditional projection $P_L$ satisfies

$$
\|P_LE_{[0,M]}\|\le e^{aM}\tau
$$

for the physical energy spectral projection of $H_a=-a^{-1}\log K$. This tends to zero at fixed physical energy and fixed coarse box. Even mesh-dependent normalization cannot restore the lost overlap. A small exact coarse action is not sufficient; a useful blocking must preserve the physical sector.

### An exact massless crossover control

In quadratic noncompact Maxwell on the four-torus, remove gradients and harmonic modes, and observe compact exponentials of line integrals along the same coarse paths. Independent uniform compact torons and vertex gauges complete the observed holonomies; the nonzero-mode Gaussian theory is unchanged. Fourier coefficients indexed by integer coarse currents vanish unless the current is conserved and has zero winding. In the remaining case its fine lift $J$ has squared norm $k\|n\|^2$ and the Gaussian covariance is at least $1/(16\beta)$ on transverse nonzero modes. Thus $|\widehat p(n)|\le e^{-k\|n\|^2/(32\beta)}$. Summing the absolutely convergent Fourier series proves that the entire compact coarse density tends uniformly to Haar in fixed coarse boxes. Yet the underlying Maxwell soft modes are massless, as established above. A Haar-like crossover without spectral retention is not a mass-generation mechanism.

### A directly measurable Wilson scale response

Instead of thin-path randomization, let $S_W$ be the Wilson action without the coupling factor and use dimensionless gauge-equivariant gradient flow $dU_s/ds=-\nabla S_W(U_s)$. Its linearized flow is transverse heat flow, with physical smoothing radius proportional to $a\sqrt{s}$. Write

$$
D(s)=\frac92\sum_{p\ne0}e^{-2s\lambda(p)},\qquad
R(s)=-D'(s),\qquad
g_{\mathrm{res}}^2(s)=\frac{\mathbb E_\beta S_W(U_s)}{D(s)},
$$

where $\lambda(p)=4\sum_\mu\sin^2(p_\mu/2)$ on the four-torus. The denominator is the exact flowed quadratic energy of three free color copies at unit inverse coupling. The Gaussian control therefore has constant response $1/\beta$ at every lattice spacing. Differentiation of the actual Wilson flow gives

$$
\frac{d}{ds}g_{\mathrm{res}}^2(s)
=\frac{g_{\mathrm{res}}^2(s)R(s)-\mathbb E_\beta\|\nabla S_W(U_s)\|^2}{D(s)}.
$$

This measures departure from free curvature-energy decay rather than the randomization of a thin contour. Gradient-flow running couplings are established numerical tools, including pure SU(2) step scaling in [Ramos (2014)](https://arxiv.org/abs/1409.1445); our explicit periodic normalization is not the twisted-boundary scheme used there.

At initialization the exact group integration by parts identity is $\beta\mathbb E_\beta\|\nabla S_W\|^2=12(N_p-\mathbb E_\beta S_W)$, since the plaquette trace is linear in each of its four quaternion links and the sphere Laplacian eigenvalue is -3. With $V$ sites, $N_p=6V$, $D(0)=9(V-1)/2$, and $R(0)=72V$, the initial derivative is positive exactly when

$$
\mathbb E_\beta S_W>\frac{12N_p}{12+16\beta V/(V-1)}.
$$

At the Haar endpoint $\beta=0$ the fractional initial growth rate is $16V/(V-1)-3>0$, by the orthogonality of distinct plaquette traces and their Haar variance $1/4$. Finite-volume analyticity extends this to a neighborhood of zero at each fixed lattice. This is not a result in the running weak-bare-coupling regime.

For smooth periodic continuum connections, the covariant Bianchi identity gives the exact relation

$$
\int\sum_{\rho,\mu,\nu}|D_\rho F_{\mu\nu}|^2
=2\int\sum_\nu\left|\sum_\mu D_\mu F_{\mu\nu}\right|^2
+2\int\sum_{\rho,\mu,\nu}\langle F_{\mu\nu},[F_{\rho\mu},F_{\nu\rho}]\rangle.
$$

The cubic curvature term vanishes in Maxwell, but its ensemble sign is not proved. The smooth identity is not yet a renormalized identity for the continuum Wilson field.

**Trust quartet:** exact skeleton RG limit, coarse spectral exclusion, Maxwell Fourier control, finite Wilson scale response and initialization, smooth commutator identity proved; six skeleton geometries, three current lifts, 64 conditional L2 comparisons, four Haar incidence and free trace checks and 32 curvature identities replayed on the candidate; actual weak-running scale response, physical spectral retention and resolved coercive RG crossover remain open; independent scrutiny required before promotion. The flow diagnostic is not itself an RG integration or a spectral gap theorem.

## Actual Wilson scale response: a positive pilot and a finite-box discriminator (December 9, 2026)

!!! info "Result status: exact homogeneous-field limit and exploratory ensemble data"
    **Strongest claim:** an explicitly prescribed noncommuting homogeneous field has positive cutoff-stable excess over the periodic free nonzero-mode reference. Nine exploratory Wilson chains also exhibit positive measured excess. **Not claimed:** infrared equilibration, matched continuum trajectory, regulator-independent ensemble excess or a mass gap. **Evidence:** [protected derivation, source and raw observations](https://github.com/grandchallenge/MATHSOLVE/blob/c48fc8b3e3905d36031437e5376f254a5a1abe9a/work_packages/YM_D003_WILSON_SCALE_RESPONSE_PILOT.md).

The accumulated excess is the logarithm of the ratio of the two ensemble-mean Maxwell-normalized flowed energies. A positive result is evidence of slower fractional curvature-energy decay than in the free control, not a direct spectral measurement. It is important to distinguish bulk scale evolution from periodic constant modes. The finite-volume gradient-flow literature treats zero modes separately; see [Fodor et al.](https://arxiv.org/abs/1208.1051). The free normalization used here deliberately removes harmonic modes, not the interacting constant sector.

### A rigorous warning from a homogeneous non-Abelian configuration

Take the three spatial link directions to be constant unit quaternions with equal angle $\theta$ about three orthogonal imaginary axes, and the fourth direction identity. With $V$ sites, the Wilson action is $6V\sin^4\theta$. The opposing staples cancel transverse force components, so the exact flow preserves this sector and obeys

$$
\frac{d\theta}{ds}=-8\sin^3\theta\cos\theta .
$$

Fix physical period $R=a\ell$, initial angle $\theta=aA$, and physical flow time $t=a^2s$. Rescaling $\sin^2\theta$ by $a^2$ gives a scalar ODE converging to $dw/dt=-16w^2$. Hence

$$
S_W(U_{t/a^2})\longrightarrow \frac{6R^4A^4}{(1+16A^2t)^2}.
$$

The free reference converges to the periodic heat trace $D_R(t)=\frac92\sum_{n\ne0}e^{-8\pi^2t|n|^2/R^2}$ on integer four-vectors. Its negative logarithmic derivative is at least $8\pi^2/R^2$. Thus the normalized action of this configuration has logarithmic derivative bounded below by

$$
\frac{8\pi^2}{R^2}-\frac{32A^2}{1+16A^2t},
$$

strictly positive for $0<AR<\pi/2$. This is a genuinely non-Abelian, regulator-independent response of a specified classical field, not an expectation over the quantum ensemble. The amplitude was imposed externally. Choosing $A=1/R$ keeps the excess unchanged at fixed fractional smoothing radius even as the curvature density tends to zero in growing boxes. This is why noncommutativity, positive running and cutoff stability in a periodic box are not by themselves evidence of quantum mass generation. The example does not assert that the Wilson ensemble is dominated by constant fields.

### Exploratory measurements of the actual ensemble

The implementation uses the Wilson six-staple single-link heatbath law and normalized midpoint gradient flow. The heatbath rejection scheme samples the tilted Haar marginal; a negligible small-tilt shortcut and numerical step errors are disclosed in the research record. At each resolution, two cold-start and one hot-start chain were evolved for 180 burn sweeps and ten sweeps between observations. Smoothing radii were 0.25 and 0.35 times the box period. There were 156 recorded main observations, with correlations within chains.

| Lattice | Bare inverse coupling | Reference mean | Later mean | Log of ratio |
| --- | --- | --- | --- | --- |
| 8 to the fourth power | 2.6 | 1.346 | 1.782 | 0.281 |
| 12 to the fourth power | 2.9 | 1.088 | 1.428 | 0.272 |
| 16 to the fourth power | 3.0 | 1.204 | 1.905 | 0.459 |

The table pools the recorded samples descriptively; it is not an equilibrium estimate. All nine individual chain ratios are positive. At the finest resolution the two cold estimates of the logarithmic ratio are 0.176 and 0.174, but the hot estimate is 0.755. Bare Schwinger-Dyson diagnostics near one do not resolve this discrepancy. Topological charge was not measured. In limited paired-configurations tests, halving the flow step changed the response by less than 0.25 percent; this does not establish a global integration error bound. The sampling discrepancy is much larger. Reference couplings were not matched; no continuum extrapolation or confidence interval is justified.

**Trust quartet:** proved exact homogeneous flow and physical cutoff limit; checked 32 rational action/force identities, paired integration controls and actual sampled data; all 21 embedded raw data digests and source digest verified, nine chain summaries recomputed and two observations replayed bit-for-bit on the exact candidate; actual equilibrium, matched cutoff limit, volume control, spectral retention, coercive crossover and independent verification remain open.

## Separating the free-reference box effect from interacting scale evolution (December 9, 2026)

!!! info "Result status: exact reference correction and exploratory actual Wilson measurements"
    **Strongest claim:** the periodic free-reference artifact can be calculated exactly and disappears in the ordered continuum and bulk limits. The observed positive response persists on larger boxes at one fixed regulator and at two nearby-matched cutoffs. **Not claimed:** full equilibration, a controlled continuum fit, regulator-independent interacting growth, phase correspondence or physical mass generation. **Evidence:** [protected derivation, implementation and raw observations](https://github.com/grandchallenge/MATHSOLVE/blob/43aaec2e505630d7b9164eed05c58de935d8547e/work_packages/YM_D003_WILSON_BULK_SCALE_RESPONSE.md).

### Which part of the scale response comes from the reference?

The four momentum directions separate in the free heat trace. Define $k_\infty(s)=e^{-4s}I_0(4s)$ and $B_\ell(s)=9\ell^4k_\infty(s)^4/2$, the infinite-lattice free reference multiplied by the box volume. The periodic free reference has ratio

$$
r_\ell(s)=\frac{D_\ell(s)}{B_\ell(s)}
=\left(1+2\sum_{j\ge1}\frac{I_{j\ell}(4s)}{I_0(4s)}\right)^4
-\frac{1}{\ell^4 k_\infty(s)^4}.
$$

Discrete Fourier orthogonality gives the image sum exactly. The Bessel power series bounds each quotient by $(2s)^{j\ell}/(j\ell)!$. If the original log response is $\mathcal I$ and the same sample means are normalized using $B_\ell$ instead to give $\mathcal J$, then $\mathcal I-\mathcal J=\log r_\ell(s_1)-\log r_\ell(s_2)$. This is a known reference correction, not a removal of interacting finite-volume effects. The periodic free Gaussian control has exactly zero $\mathcal I$, not exactly zero $\mathcal J$ at finite volume.

With physical period $R=a\ell$ and fixed physical flow time $t=a^2s$, Poisson summation gives the limiting ratio

$$
r_R(t)=\sum_{m\in\mathbb Z^4}e^{-R^2|m|^2/(8t)}
-\frac{64\pi^2t^2}{R^4}.
$$

It converges to one uniformly on compact positive flow-time intervals as the physical box grows. If the positive finite bulk flowed-action density $e(t)$ exists on a matched trajectory, the actual limiting response is the logarithm of the ratio of $t^2e(t)$ at the two times. No interacting sign estimate follows from the free correction alone.

### Fixed-regulator and nearby-matched comparisons

The revised actual Wilson sampler performs two energy-preserving overrelaxation sweeps after each heatbath sweep and measures flowed clover charge and squared mean winding-loop trace. A fixed-staple overrelaxation is an orthogonal reflection preserving the staple scalar product and Haar measure, hence preserving the conditional Wilson law. This does not guarantee rapid mixing. Three independently initialized chains were used for each row; observations within chains are correlated.

| Side length | Bare inverse coupling | First lattice flow time | Observations | Periodic excess | Bulk-reference excess |
| --- | --- | --- | --- | --- | --- |
| 8 | 2.70 | 0.5 | 90 | 0.2106 | 0.1088 |
| 12 | 2.70 | 0.5 | 90 | 0.1927 | 0.1725 |
| 16 | 2.70 | 0.5 | 60 | 0.1831 | 0.1768 |
| 12 | 2.85 | 1.125 | 72 | 0.2157 | 0.1048 |
| 12 | 2.90 | 1.125 | 72 | 0.1979 | 0.0870 |

The later smoothing radius is always 1.4 times the first. The first three rows hold the regulator, coupling and smoothing radii fixed and enlarge the box. The corrected excess is close on the two largest volumes. The first and fourth rows hold the nominal physical box and smoothing radii fixed under a lattice-spacing change of a factor of two-thirds; their periodic reference couplings are 1.1355 and 1.1247, within about one percent. Their corrected excesses are within about four percent. These are descriptive comparisons, not statistically established equilibrium means. All 15 completed chains have positive corrected excess. In the largest fixed-regulator box, the three corrected excesses are 0.1740, 0.1767 and 0.1799. At the finer matched cutoff the flowed clover charge remains close to zero; agreement of the starts is not proof of correct sector weights. The third-cutoff attempt and individual recovery exceeded execution windows and produced no complete observation records. Failed runs are excluded. No controlled continuum or joint bulk/cutoff fit is justified.

**Trust quartet:** exact normalization correction and its ordered-limit behavior proved; 384 completed observations, 15 source-bound raw files, all chain signs and reference identities checked and first two observations reproduced byte-identically; actual ensemble equilibration, matched limiting energy density, strict interacting scale growth, coercive RG crossover and phase transfer open; independent verification required. Established [twisted-boundary SU(2) numerical running](https://arxiv.org/abs/1409.1445) and [periodic zero-mode treatment](https://arxiv.org/abs/1208.1051) should guide the next analytic work rather than further exploratory repetition.

## Local equilibrium scores: follow the interacting response, not merely the running coupling (December 10, 2026)

!!! info "Result status: exact finite Wilson identities and an ensemble obstruction"
    **Proved:** local score identities, a bare-coupling-uniform conditional second moment, finite-range score covariance, and arbitrarily large late-flow periodic-reference excess in each fixed finite box. **Not proved:** continuum bulk scale growth, a nonperturbative crossover, phase correspondence or a physical mass gap. **Evidence:** [protected derivation](https://github.com/grandchallenge/MATHSOLVE/blob/35968926152f44a80df43cbe3a127bf07d6a118f/work_packages/YM_D003_WILSON_LOCAL_SCALE_SCORE.md).

The largest-box exploratory excess from the previous section is 0.17684. The conventional formal bulk one- and two-loop predictions with the same initial reference coupling are 0.15334 and 0.18621. Thus the data do not establish an effect beyond ordinary running. These perturbative values are benchmarks, not controlled finite-regulator predictions. In the tree-level normalization $g^2=4u$, the formal beta function in length units is

$$
\frac{du}{d\log L}=\frac{11}{3\pi^2}u^2+\frac{17}{3\pi^4}u^3+\cdots.
$$

### An exact identity on the original equilibrium measure

Let $H_s=H\circ\Phi_s$, where $\Phi_s$ is Wilson gradient flow. For a link $e$, define the equilibrium score $B_e=\Delta_e H-\beta|\nabla_e H|^2$. Integration by parts in the original Gibbs measure gives

$$
\mathbb E[B_e\mid U_{\ne e}]=0,\qquad
\mathbb E|\nabla H(U_s)|^2=-\sum_e\mathrm{Cov}(H_s,B_e).
$$

With the six-staple field $S_e$, $r=|S_e|$ and $x=U_e\cdot S_e$, the exact score is $3x-\beta(r^2-x^2)$. Conditional integration by parts gives

$$
\mathbb E_e B_e^2=r^2+5\mathbb E_e x^2\le216.
$$

Scores on links with no shared plaquette have zero covariance, even if ordinary observables have long-range dependence. There are at most 18 other links sharing plaquettes with any given link, so the variance of the sum of scores is at most $16416V$ for $V$ lattice sites. This is an extensive bound with no bare-coupling penalty, not a physical Poincare inequality. A second expression for the covariance uses a single-link conditional Gibbs replacement:

$$
\mathrm{Cov}(H_s,B_e)=\frac12\mathbb E[(H_s(U)-H_s(U^{(e)}))(B_e(U)-B_e(U^{(e)}))].
$$

It isolates the signed sensitivity of the resolved energy to local equilibrium changes. The conditional radial variable $y=\beta(r-x)$ has uniformly bounded moments and tends to a Gamma distribution of shape 3/2 and rate 1 as $\beta r$ grows. The exact decomposition is

$$
B_e=-2r(y-\mathbb E_e y)+\beta^{-1}
[(y^2-3y)-\mathbb E_e(y^2-3y)].
$$

The remainder is uniformly of order inverse beta in conditional square mean norm. The leading term is not independent noise; its weighting and its coupling to the resolved observable retain the actual interacting environment. The signed sum and its physical scaling remain uncontrolled.

### Why even a large ensemble response is not yet mass generation

The homogeneous non-Abelian configuration from the previous section can be surrounded by a small open set of initial configurations in the actual Wilson measure. A Hessian lower bound near the homogeneous trajectory controls their separation under the flow. At any fixed lattice and bare coupling this yields, for terminal smoothing time $T\ge1$,

$$
\mathbb E_\beta H(U_T)\ge c_\ell T^{-(12V+2)}e^{-24\beta V/T^2}.
$$

The constant is positive but depends on the finite lattice. The periodic free reference decays exponentially, so for each fixed factor $\rho>1$ the logarithm of the normalized energy ratio at $\rho s$ and $s$ tends to positive infinity as $s$ grows. This is an actual ensemble theorem, not a prescribed amplitude comparison. Its rare-set bound is useless for a uniform infinite-volume conclusion, and it gives no analogous bulk-reference growth result. Arbitrarily large periodic-box excess is not by itself evidence of a physical mass scale.

**Trust quartet:** analytic local score, conditional moment, support and homogeneous-tube estimates; 96 rational coefficient identities, three lattice incidence checks, tube constants and five formal perturbative comparisons replayed on the exact candidate; signed physical response, nonperturbative crossover and actual spectral energy bridge open; independent verification required.

## Adaptive tangent transport and a signed equilibrium correction (December 10, 2026)

!!! info "Result status: exact finite-cutoff Wilson force comparison"
    **Proved:** adaptive tangent identity, exact microscopic Hessian budget, strict absolute initial force derivative comparison with the quadratic Maxwell reference, local gauge Ward covariance law. **Not proved:** normalized fractional decay sign, positive physical-scale excess, coercive RG crossover or mass gap. [Protected derivation and replay](https://github.com/grandchallenge/MATHSOLVE/blob/9e2c236aef43e65a61711057273d117751957292/work_packages/YM_D003_WILSON_ADAPTIVE_TANGENT_RESPONSE.md).

Let $F=\nabla H$, $J_s=D\Phi_s$ and $A_s=J_s^*J_s$ for Wilson gradient flow. The autonomous force is transported by its own flow, so $F(\Phi_s U)=J_s F(U)$. Twice applying Gibbs integration by parts in the original measure gives

$$
Q(s)=\mathbb E_\beta |F(\Phi_s U)|^2
=\beta^{-1}\mathbb E_\beta\mathrm{tr}(A_s\mathrm{Hess}H)
+\beta^{-2}\mathbb E_\beta\mathrm{div}\,\mathrm{div}\,A_s.
$$

The second term records the dependence of the evolving tangent map on the initial field. In quadratic Maxwell the Hessian is constant, the map is deterministic, and this term vanishes. In the interacting theory averaging or freezing the tangent map would lose this contribution.

Let $G$ be the sum over links of the squared disagreements between all unordered pairs of their six oriented staples, and $P=\sum_p(1-u_p^2)$. Both are gauge invariant and nonnegative. The one-link diagonal Hessian block is $x_e I_3$, where $x_e$ is the link-staple scalar product. Each mixed block for links sharing a plaquette has squared Hilbert-Schmidt norm $2+u_p^2$, by the quaternion insertion identity. Summing blocks and applying the one-link conditional integration identity yields

$$
\mathbb E_\beta\|\mathrm{Hess}H\|_{\mathrm{HS}}^2
=648V-3\mathbb E_\beta G-12\mathbb E_\beta P-3Q(0).
$$

On the product of unit three-spheres, the Ricci tensor is twice the metric, and $\Delta H=12(N_p-H)$. The Bochner identity and Gibbs integration give

$$
Q'(0)=-2\beta^{-1}\mathbb E_\beta\|\mathrm{Hess}H\|_{\mathrm{HS}}^2
+20\beta^{-1}Q(0).
$$

Hence the bare-coupling-matched free derivative comparison is strictly positive:

$$
Q'(0)-Q'_{\rm free}(0)
=\beta^{-1}(6\mathbb E_\beta G+24\mathbb E_\beta P+26Q(0)).
$$

This is an exact signed correction on the actual equilibrium measure at microscopic resolution, not a normalized fractional rate or an exclusively non-Abelian effect. Compact Abelian staple disagreement is also possible. No sign extrapolation to a fixed positive physical radius is justified.

Gauge symmetry also fixes the untransported force covariance. At a vertex, the eight outgoing oriented link forces have common squared norm expectation $\sigma^2=Q(0)/(4V)$. The color covariance block is $\sigma^2 I_3/3$ for equal directions, zero for opposite directions, and $-\sigma^2 I_3/18$ for perpendicular directions. At distinct vertices untransported covariance vanishes by independent gauge rotations. The directional covariance has eigenvalues 0, 1 and 4/3 with multiplicities 1, 4 and 3 after removal of its scalar factor. This covariance form is also forced by the quadratic Gaussian Ward and contact identities. The nonlinear information needed for physical-scale evolution must therefore involve transported correlations and the joint dependence of the force and tangent map, not just the untransported covariance.

**Trust quartet:** exact analytic identities; 384 rational mixed plaquette derivative checks, 64 staple disagreement identities, three lattice incidence and Hessian trace checks, Ward spectrum and symbolic derivative replay on the exact candidate; independent scrutiny, signed normalized physical response and physical spectral coercivity remain open. No new exploratory simulation.

## Covariant diffusion and curvature-dependent tangent transport (December 10, 2026)

!!! info "Result status: exact geometric comparison and conditional physical-scale control"
    **Proved:** all-field local Hessian comparison, critical four-dimensional block energy form bound, gauge-damped physical derivative equivalence, and opposite-sign horizontal mode corrections surviving physical refinement. **Not proved:** typical small curvature blocks on the actual flowed ensemble, a signed bulk response, physical spectral coercivity or a gap. [Protected derivation and replay](https://github.com/grandchallenge/MATHSOLVE/blob/39dfa5fb3adae542c4bb722e16fdd4bcca314c52/work_packages/YM_D003_WILSON_COVARIANT_HODGE_RESPONSE.md).

Let $v_i(x)$ be the left logarithmic tangent to a link, $T_i$ the covariant forward transport on site colors and $\nabla_i=T_i-I$. The covariant curl is $C_{ij}v=\nabla_i v_j-\nabla_j v_i$. The infinitesimal gauge action is $D\phi=-\nabla\phi$. With $K(v)=\sum_{i,j}\|\nabla_i v_j\|^2$, the exact Hodge expansion is

$$
\sum_{i<j}\|C_{ij}v\|^2+\|D^*v\|^2
=K(v)+2\sum_{i<j}\langle v_i,[T_i,T_j^*]v_j\rangle .
$$

The mixed transport commutator is bounded locally by the plaquette deficit $\delta_p=|U_p-1|$. Differentiating the exact plaquette quaternion product along link geodesics compares the actual Wilson Hessian to this curl form. The resulting bound is

$$
|\langle v,(\mathrm{Hess}H+DD^*)v\rangle-K(v)|
\le22\sum_p\delta_p\sum_{e\in p}|v_e|^2.
$$

For blocks of side $k$ sites let $H_B$ sum the deficits of plaquettes incident to edges assigned to the block, $N_B$ be its squared tangent norm and $K_B$ the covariant gradient energy on internal site differences. The scalar norm of the vector tangent field obeys a reverse triangle inequality. Reflecting each block into a periodic box and applying four-dimensional Sobolev embedding gives the all-field critical energy estimate

$$
|\langle v,(\mathrm{Hess}H+DD^*)v\rangle-K(v)|
\le C_*\sum_B\sqrt{H_B}(K_B+k^{-2}N_B).
$$

The constant is independent of volume and mesh. If every block has energy at most $h$ and $\theta=C_*\sqrt h<1$, the damped Hessian is bounded below by the form $(1-\theta)K-\theta k^{-2}I$. Its damped tangent evolution differs from the ordinary tangent evolution only by an infinitesimal gauge action, by equivariance of the flow. It therefore gives identical derivatives of invariant observables. At physical block length $L=ka$ the tangent norm amplification from physical flow time $t_1$ to $t_2$ is at most $\exp(\theta(t_2-t_1)/L^2)$, conditional on the block threshold throughout that interval. This is physical-scale stability, not a mass term.

### Curvature does not have a universal sign

Take two homogeneous link directions about perpendicular quaternion axes, with equal angle $\vartheta=aA$, and the other two directions identity. The exact two-angle action is $2V\sin^2\vartheta_1\sin^2\vartheta_2$. On symmetric and antisymmetric angle variations, both horizontal, the Hessian Rayleigh quotients are $12z-16z^2$ and $-4z$, with $z=\sin^2\vartheta$. The covariant diffusion quotients are both $4z$. In physical units these converge to $12A^2$, $-4A^2$, and $4A^2$, respectively. Thus the correction can strengthen dissipation or destabilize a direction even in smooth weak-curvature geometry. The actual force on this homogeneous path points along the symmetric direction and dissipates faster than its covariant diffusion for $0<z<1/2$. This is not a comparison with the free ensemble. A universal curvature-induced slowing inequality is false.

### The remaining ensemble charge

The actual force $F=\nabla H$ is horizontal and follows its own tangent transport. Hence its squared norm evolution differs from minus twice the covariant gradient energy by at most twice the local form error. After averaging the original Wilson law and integrating flow time, the charge to control is the expectation of the sum of $\sqrt{H_B}(K_B(F)+k^{-2}N_B(F))$ on the actual flowed field. Small probability of large block energy does not control a force-weighted charge. Nor does an unsigned charge determine the correction's sign. The next substantive problem is a signed force-curvature orientation estimate with actual joint ensemble bounds at positive physical radius, rather than another assumption of typicality.

**Trust quartet:** exact analytic geometry and conditional form bound; 128 rational plaquette checks, nine floating full-lattice checks and exact symbolic horizontal signs replayed on the candidate; actual physical ensemble response and physical spectral bridge open; independent review required. No new ensemble simulation.

## Signed equilibrium orientation and the physical scalar channel (December 11, 2026)

!!! info "Result status: strict normalized microscopic sign and exact physical contact identities"
    **Proved:** actual equilibrium transported-force covariance, strict normalized initial slowing uniformly over sufficiently weak bare coupling on dyadic tori, and local scalar representatives of force and Hessian contractions in separated physical correlations. **Not proved:** excess at fixed positive physical radius, nonzero continuum spectral norm, coercive RG crossover or mass gap. [Protected derivation](https://github.com/grandchallenge/MATHSOLVE/blob/3edd8720feb0f591e1f56a32c8d10415cb291965/work_packages/YM_D003_WILSON_SIGNED_ORIENTATION_CONTACT.md).

Let $h_j(x)$ be the force on a positive link and $T_i$ the covariant forward transport. Equilibrium integration by parts gives zero transported covariance between consecutive collinear forces. For perpendicular transport, the two parallel force links share one plaquette and the transported mixed Hessian trace equals minus three times its normalized real trace. Summing gives the exact equilibrium identity

$$
\mathbb E_\beta K(F)=9Q(0).
$$

Define $R_0=\mathbb E_\beta[\mathrm{Hess}H(F,F)-K(F)]$. By the preceding Bochner calculation, with $d_p=1-u_p$ and $D_e=\sum_{p\ni e}d_p$,

$$
-2R_0=Q'(0)+18Q(0)
=\beta^{-1}(120\mathbb E H-6\mathbb E\sum_e D_e^2-24\mathbb E\sum_p d_p^2+20Q(0)).
$$

The sum of squared staple deficits is at most 24 times the sum of squared plaquette deficits. On dyadic periodic lattices the classical site-reflection chessboard estimate applied to unit cubes, and a product Haar small-ball partition lower bound, give

$$
\Pr_\beta(d_p\ge\delta)\le e^{60}\beta^6 e^{-\beta\delta/4}.
$$

The one-link tilted Haar integration identity also gives $\mathbb E d_p\ge1/(4\beta+1)$. Choosing $\delta=4(60+10\log\beta)/\beta$ bounds the second moment divided by the first moment by less than one-quarter for $\beta\ge4096$. Consequently

$$
\frac{Q'(0)}{Q(0)}+18>\frac{20}{\beta}.
$$

The free Gaussian normalized initial derivative is minus eighteen. The actual initial force therefore has slower fractional dissipation than the free reference, uniformly over these dyadic volumes. This is a signed ensemble effect, not a claim about every configuration or an effect exclusive to non-Abelian versus compact Abelian theories. The correction is at most of order $\log\beta/\beta$, so it tends to zero at weak bare coupling. It cannot be extrapolated to fixed physical smoothing time.

### The physical contact boundary

An insertion centered conditionally on the complement of a local link has zero correlation with any probe independent of that link. When its support is strictly inside the positive Euclidean-time half, it is null in the reflection-positive physical norm. The local equilibrium score is such an insertion. More generally, equality tested against all probes independent of the differentiated links gives an exact local physical-state equivalence, denoted below by $\equiv$, for positive-time supported insertions. This is not equality of Euclidean random variables.

With $x_e=6-D_e$, the local force-square representative is $|h_e|^2\equiv3x_e/\beta$. The covariant difference insertion reduces to

$$
|T_i h_j-h_j|^2\equiv
\frac3\beta(x_{j,x}+x_{j,x+i}+2{\bf1}_{i\ne j}u_{ij}(x)).
$$

For an invariant-frame Hessian block $A_{ef}$, two applications of Gibbs integration by parts give

$$
h_e^T A_{ee}h_e\equiv\frac{3x_e^2}{\beta}-\frac{3x_e}{\beta^2},
\qquad
h_e^T A_{ef}h_f\equiv\frac{2+u_p^2}{\beta}-\frac{9u_p}{\beta^2}.
$$

The second formula applies to distinct links sharing the unique plaquette $p$. Its residual vanishes against probes independent of both differentiated links, not necessarily against probes independent of just one. These formulas convert the local signed correction to scalar staple and plaquette polynomials in separated physical correlations.

For an explicit physical channel, let $S_n$ sum spatial plaquette deficits at time $n$, $T_n$ sum temporal plaquette deficits beginning at $n$, and $W_n$ be $\beta/3$ times the sum of force squares on the four positive link directions beginning at $n$. Strictly inside the positive half, the centered $W_n$ represents the negative of the centered scalar

$$
4S_n+3T_n+T_{n-1}.
$$

Their reflected vectors and separated two-point functions agree up to the insertion sign. This is exact at finite cutoff, not a nonzero continuum spectral overlap estimate. The bare force response is not an independent infrared channel. The conditional identities cannot be reused after smoothing as if the evolved law were still Gibbs. Four-dimensional smoothing also mixes Euclidean-time supports, so a physically resolved observable needs a justified positive-time construction.

**Trust quartet:** exact analytic signed comparison and contact identities; 384 rational transported mixed contractions, 384 adjoint derivative cancellations, 128 double Laplace traces, two dyadic incidence checks, 48 conditional diagonal coefficient checks and symbolic constants replayed on the candidate; physical-scale sign, scalar spectral retention, coercivity, phase correspondence and independent review remain open. No new simulations.


## Physical vacuum response and a massless signed-bias control (December 11, 2026)

!!! info "Result status: exact finite physical source identity and a massless Wilson control"
    **Proved:** finite stationary SU(2) force-square physical spectral factorization and an actual compact U(1) Wilson trajectory with positive microscopic bias and massless resolved scalar correlations. **Not proved:** actual SU(2) continuum susceptibility, its gap, phase correspondence or independent certification. [Research record](https://github.com/grandchallenge/MATHSOLVE/blob/0a1a7a1a1a3cb958cf0ce70becba9725a2674f6b/work_packages/YM_D003_WILSON_VACUUM_SOURCE_RESPONSE.md).

### Coupling response of the actual physical vacuum

Separate the spatial and temporal couplings $\beta_s,\beta_t$ in the finite stationary transfer. Let $\psi$ be its normalized positive leading eigenfunction, $K$ its ground-state-transformed physical transfer, and $v_s=\partial_{\beta_s}\log\psi$, $v_t=\partial_{\beta_t}\log\psi$ the centered vacuum responses. If $f$ is the centered spatial plaquette deficit sum and $g$ the centered conditional expectation of the next temporal plaquette deficit sum given the present spatial slice, differentiation of the exact eigenpair gives

$$
(I-K)v_s=-\tfrac12(I+K)f,\qquad (I-K)v_t=-g.
$$

The previous contact identity represents the centered force-square insertion at time $n$ by the negative centered sum of four spatial plaquette energies, three forward temporal plaquette energies and one preceding temporal plaquette energy. At $n\ge2$ in the positive half, its physical vector is therefore

$$
w_n=-K^{n-1}[4Kf+(3K+I)g]=(I-K)K^{n-1}r,
\qquad r=8K(I+K)^{-1}v_s+(3K+I)v_t.
$$

For physical Hamiltonian $H_a=-a^{-1}\log K$, its spectral measure is exactly

$$
d\mu_{w_n}(E)=(1-e^{-aE})^2e^{-2(n-1)aE}\,d\mu_r(E).
$$

The norm in the energy band from zero to $M$ is at most $4aM(\|v_s\|+\|v_t\|)$. The force-square insertion is a discrete physical-time difference of the vacuum source response, not an independent excitation channel. Along the isotropic coupling direction $v=v_s+v_t=\partial_\beta\log\psi$, one has $r=4v-(I-K)[4(I+K)^{-1}v_s+3v_t]$. Thus on bounded physical energies, the leading rescaled insertion is $4H_aK^{n-1}v$, with error bounded by $aM^2(2\|v\|+4\|v_s\|+3\|v_t\|)$. The source norms may themselves diverge; no uniform susceptibility or continuum normalization is claimed. This is an actual physical transfer identity, not an extrapolation of gradient-flow time.

### Positive microscopic bias does not force mass

For compact U(1) Wilson theory the same local curvature calculation uses the flat circle metric, trivial adjoint transport and a single scalar force component per link. Writing $Q(s)$ for its expected squared force under action gradient flow gives

$$
Q'(0)+18Q(0)
=\beta^{-1}\left(72\mathbb EH-2\mathbb E\sum_eD_e^2-24\mathbb E\sum_pd_p^2+8Q(0)\right).
$$

At each fixed finite torus the compact plaquette map is a homomorphism onto a connected subtorus. Haar pushes forward to its Haar measure; the Wilson energy has its unique minimum there at the identity. Ordinary finite-dimensional Laplace scaling of principal plaquette angles by $\sqrt\beta$ gives the standard Gaussian on the real exact-form subspace, with all fixed polynomial moments. Thus the second plaquette deficit moment is of smaller order than its first and, for sufficiently large beta at that lattice, $Q'(0)/Q(0)+18>8/\beta$. This is an actual compact Wilson expectation.

Choose a diagonal sequence of growing physical tori and decreasing spacings, then choose the bare inverse coupling at each finite lattice sufficiently large to ensure the signed bias and convergence of spatially smeared magnetic moments to their Gaussian counterparts. The couplings may grow arbitrarily fast; this is not a prescribed logarithmic trajectory or a fixed-beta Coulomb-phase theorem. Heat smoothing of the gauge-invariant U(1) magnetic field on a single spatial slice at fixed physical length $L$ retains a finite nonzero centered energy norm. Fourier projection onto exact forms, the periodic temporal resolvent and the subsequent infinite-volume vacuum limit give its physical-time two-point function

$$
C_L(T)=\frac1{6\pi^4}\left(\int_0^\infty p^3 e^{-2L^2p^2-Tp}\,dp\right)^2 .
$$

Its positive Laplace spectral density is

$$
\frac{d\mu_L}{dE}=\frac1{6\pi^4}\int_0^E p^3(E-p)^3e^{-2L^2[p^2+(E-p)^2]}\,dp .
$$

Every interval of positive energies approaching zero has spectral weight. The correlation is asymptotic to $6/(\pi^4 T^8)$ at long physical times. Hence a positive microscopic signed orientation bias at every cutoff is compatible with a nonzero gapless resolved physical scalar channel. The bias alone cannot explain mass generation. A specifically non-Abelian quantitative physical response is still needed.

**Trust quartet:** analytic source differentiation, contact and spectral factorization, compact Haar Laplace limit and free scalar continuum kernel; 96 exact finite source/susceptibility checks, three incidence controls, exact rational compact field checks, 64 Fourier projection and 36 temporal resolvent checks replayed on the candidate; actual SU(2) low-energy vacuum susceptibility, phase transfer and dense physical contraction open; independent verification required. No new ensemble sampling.

## Non-Abelian vacuum susceptibility and uniform stationary curvature moments (December 11, 2026)

!!! info "Result status: uniform stationary moment estimates and actual vacuum source response"
    **Proved:** removal of the logarithmic loss in stationary bare curvature moments; nonzero normalized commutator expectation; integrated ground-state susceptibility under a curvature source; pointwise extensive susceptibility lower bound at the original Wilson vacuum for sparse probes. **Not proved:** physical renormalization, finite-energy retention, nonperturbative enhancement over a multicolor Gaussian field, phase correspondence or mass gap. [Protected derivation](https://github.com/grandchallenge/MATHSOLVE/blob/d29a6457dcb52f9ad9b47a124dff90a91bf4de42/work_packages/YM_D003_WILSON_VACUUM_ORIENTATION_SOURCE.md).

### Sharper stationary measure control

At spatial site count $N$ use the exact unnormalized stationary Wilson transfer, with largest eigenvalue $\lambda_\beta$. Its electric norm bounds it above, and a normalized product-ball trial vector bounds it below. Both estimates have the same bare logarithmic pressure term:

$$
-\tfrac92\log\beta-26\le N^{-1}\log\lambda_\beta
\le-\tfrac92\log\beta+5.
$$

On a rectangular dyadic periodic torus, disseminate a large plaquette deficit by the site-reflection chessboard inequality. Splitting the Wilson weight into two equal halves retains a partition ratio at $\beta/2$ and $\beta$. In the stationary time limit its volume-normalized logarithm is bounded by 35 from the pressure estimate. Hence for $\beta\ge2$ on dyadic spatial tori,

$$
\Pr_\beta(d_p\ge\delta)\le e^{35}e^{-\beta\delta/8},
\qquad
\mathbb E_\beta d_p^k\le e^{35}k!(8/\beta)^k.
$$

These nonsharp constants are uniform over spatial volume. The logarithmic losses in the earlier bare-moment bounds are removed in the stationary chart. This is not physical smoothness or clustering.

### A source sensitive to noncommuting curvature

For two based plaquette quaternions $P,Q$ with imaginary parts $\mathbf p,\mathbf q$, define $J=1-\mathrm{Re}(PQP^{-1}Q^{-1})=2|\mathbf p\times\mathbf q|^2$. It is identically zero for Abelian gauge groups. Let $V_\beta=\beta^2\sum_x J(P_{12}(x),P_{13}(x))$. Conditional on all spacetime links except two selected links belonging to distinct plaquettes, their actual tilted Haar laws factorize. Their raw second moments dominate $I/(224\beta)$. The cross-product identity gives

$$
c_J=\frac3{12544}\le N^{-1}\mathbb E_\beta V_\beta\le C_J=1024e^{35}.
$$

Deform the exact physical transfer by positive multipliers $e^{-\eta V_\beta/2}$ on both spatial boundaries. Only zero source strength is the original Wilson law. With ground state $\psi_\eta$, define centered source $f_\eta=V_\beta-\mathbb E_\eta V_\beta$, vacuum derivative $v_\eta=\partial_\eta\log\psi_\eta$, and normalized pressure $p=N^{-1}\log\lambda_\eta$. Then

$$
(I-K_\eta)v_\eta=-\tfrac12(I+K_\eta)f_\eta,
\qquad
Np''(\eta)=\langle f_\eta,(I+K_\eta)(I-K_\eta)^{-1}f_\eta\rangle .
$$

The corresponding fidelity susceptibility is $\chi=\|v_\eta\|^2=\|\partial_\eta\psi_\eta\|_{\rm Haar}^2$, the usual ground-state response metric. A product-ball estimate with radius decreased by $(1+\eta)^{-1/4}$ bounds the pressure loss by $31+(9/4)\log(1+\eta)$. Convexity then bounds the normalized mean source at $\eta=10^6$ by less than $c_J/2$. Since $4\chi\ge Np''$,

$$
N^{-1}\int_0^{10^6}\chi(\eta)\,d\eta\ge c_J/8.
$$

This is a quantitative integrated response of the actual deformed ground states. It is not an endpoint fidelity distance or a physical transition scale.

For a pointwise result at zero source, restrict the sum to sites with coordinates divisible by four. Each of the $N/64$ probes has two independent hidden links, and the selected pairs for different probes share no plaquettes. Conditional on the second quaternion, the commutator deficit is a rank-two quadratic form of the first. Its compression to the three-dimensional tangent space has eigenvalues including zero and $2|\mathbf q|^2$. Uniform sphere fourth moments bound the conditional variance from below. Thus the fidelity susceptibility of this sparse source at the original Wilson vacuum satisfies

$$
\frac{\chi_{\rm sparse}(0)}N\ge\frac1{960}(3/224)^4>0.
$$

The Abelian commutator source has zero response. The result does not establish a nonperturbative distinction from a Gaussian field with several color components.

### The physical energy test

For any bounded gauge-invariant spatial source, the exact vacuum response multiplier in physical energy $E$ is

$$
d\mu_v(E)=\tfrac14\coth^2(aE/2)d\mu_f(E),
\qquad
Np''=4\int\tanh(aE/2)d\mu_v(E).
$$

For the dense bare source the integrated low-energy source weight per lattice site over the auxiliary interval is bounded above by $C_J\tanh(aM/2)$ for energies at most $M$. This tends to zero at fixed physical $M$ but is only an interval-averaged statement in the specified bare normalization, not a pointwise result or an estimate in physical-volume normalization. The full fidelity lower bound can reside entirely at cutoff energies. The next test must use a spatially resolved source with justified physical normalization and examine its vacuum susceptibility after a fixed positive physical-time filter. Trace-anomaly identification also requires the actual running coefficient and renormalized separated operators; it does not follow from the bare commutator source.

**Trust quartet:** analytic uniform stationary moment and conditional variance bounds, exact vacuum source and pressure formulas; 96 rational susceptibility identities, 288 energy-band comparisons, 16 finite numerical eigenpair checks, three sparse incidence checks, 48 rational tangent variance bounds and 32 positive-matrix orientation checks replayed on the candidate; physical-energy response, continuum normalization, phase transfer and dense-domain coercivity open; independent verification required. No new ensemble simulation.

## Resolved orientation and the physical vacuum response window (December 11, 2026)

!!! info "Result status: exact physical response identity, raw transport obstruction and massless control"
    **Proved:** one-slice gauge-invariant source construction; finite physical-time window for its vacuum derivative without uniform inverse-energy control; actual Wilson suppression of straight raw orientation transport at physical distance; exact fourth-chaos multicolor Maxwell response. **Not proved:** actual SU(2) resolved continuum normalization, finite-energy retention, nonperturbative enhancement, phase correspondence or gap. [Protected derivation](https://github.com/grandchallenge/MATHSOLVE/blob/84add9458a14a8768432cfd10dcd28c15f2c40c3/work_packages/YM_D003_WILSON_RESOLVED_ORIENTATION_RESPONSE.md).

For an imaginary quaternion vector $p$ let $A(p)=pp^\top-|p|^2I/3$. The commutator deficit after subtracting its uniform relative-rotation average is

$$
Z(p,q)=-2\mathrm{tr}(A(p)A(q)).
$$

This is a magnitude-weighted orientation contrast in the dimension-five spin-two representation. Apply spatial Wilson gradient flow to a single slice at lattice smoothing time $L^2/a^2$, with $L$ fixed physically, and form the contrast of two based spatial plaquettes of the evolved field. The source $O_{a,L}=a^{-8}Z(p_L,q_L)$ has classical geometric normalization and is bounded and nonconstant at every finite cutoff. Quantum renormalization, possible operator mixing and physical spatial locality on rough fields still require justification. Spatial-only gradient flow is an established [glueball smearing technique](https://arxiv.org/abs/2211.15176) and preserves the Euclidean time support.

### Exact finite response window

For centered source $f$ use the perturbation $M_\eta=e^{-a\eta O/2}M e^{-a\eta O/2}$ of the actual stationary transfer. The factor $a$ couples at Hamiltonian scale. The vacuum derivative is $v=-a(I+K)(I-K)^{-1}f/2$. A finite response window is

$$
v_{n,m}=(I-K^m)K^n v
=-\frac a2(I+K)\sum_{j=n}^{n+m-1}K^j f.
$$

It obeys $\|v_{n,m}\|\le am\|K^n f\|$. If the source spectral measures converge weakly as finite measures, $na\to T>0$ and $ma\to D>0$, the window multiplier tends uniformly on nonnegative energies to $-e^{-TE}(1-e^{-DE})/E$, with its removable zero-energy value. Hence the limiting squared norm is

$$
\|v_{T,D}\|^2=\int_0^D\int_0^D C_f(2T+u+w)\,du\,dw .
$$

No gap assumption is used. The full filtered susceptibility is the monotone limit as $D$ grows; its interchange with cutoff removal requires additional infrared uniform integrability.

### Actual raw transport obstruction

Use two endpoint plaquettes in the 23 plane, separated by $k$ straight direction-1 links. No path link occurs in the endpoint plaquettes and no two path links share a plaquette. Condition on the other midpoint links and both neighboring full slices. The actual tilted Haar laws factorize, and the spin-two Fourier coefficient is $I_5(t)/I_1(t)$, with tilt at most $6\beta$. The previously proved uniform one-link contraction bounds the conditional expectation of $Z(p,\mathrm{Ad}_W q)$ in absolute value by $(4/3)\exp[-ck/(1+\beta)]$. For weighted sums of such contrasts, with absolute weight sum $B_a$, the centered source satisfies

$$
\|Kf\|_\infty\le(8/3)B_a e^{-ck/(1+\beta)}.
$$

At fixed positive physical separation and logarithmic bare running, any polynomially bounded weight sum gives decay faster than every power of the mesh. The bounded physical-energy bands of the raw source and every fixed positive physical-time finite response window vanish. This is not a mass-gap estimate; arbitrarily small energies could amplify a small overlap in the unwindowed response. Nor does the argument cover smeared transport or exponential perimeter renormalization.

### An exact multicolor massless comparison

Take three independent Maxwell copies with global color rotations, not a locally SU(2)-invariant interacting theory. At a point the two distinct magnetic components are independent three-color Gaussian processes after spatial heat smoothing. Their component covariance is

$$
c_L(T)=\frac1{6\pi^2}\int_0^\infty p^3 e^{-2L^2p^2-Tp}\,dp .
$$

The centered traceless quadratic tensors have covariance twice $c_L(T)^2$ times the rank-five symmetric traceless projector. Wick contraction gives the pure fourth-chaos orientation correlation $C_Z(T)=80c_L(T)^4$. Its spectral density is positive at every positive energy and behaves as $80 E^{15}/(\pi^8 15!)$ near zero. The continuum linear-response vector has multiplier $-1/E$ and its filtered squared norm satisfies

$$
\chi_L^{\rm free}(T)=\int_0^\infty u C_Z(2T+u)\,du
\sim\frac8{21\pi^8}(2T)^{-14}.
$$

This is a nonzero, finite response at physical resolution, with arbitrarily low energies. No stable nonlinear free Hamiltonian deformation by the indefinite quartic is claimed. Noncommuting colors, orientation subtraction and positive resolved susceptibility are insufficient criteria for mass generation. The next substantive estimate is an actual renormalized separated-time orientation correlation in the Wilson family, with an exponential physical contraction rather than merely a deviation from the Gaussian comparison.

**Trust quartet:** exact analytic window, spin-two transport and Gaussian formulas; 64 rational contrast identities, four path geometries, six Bessel comparisons, 64 exact window identities and free spectral/asymptotic checks replayed on the candidate; actual SU(2) continuum spectral retention, physical contraction and phase bridge open; independent verification required. No new interacting ensemble simulation.

## Actual separated-time orientation correlations and scalar mixing (December 11, 2026)

!!! info "Result status: exact Gaussian comparator and exploratory interacting measurements"
    **Proved:** finite-period Gaussian clover reference and scalar-mixing-invariant positive-time Gram diagnostic. **Observed:** positive orientation-magnetic-energy cross-correlation on six actual periodic Wilson chains. **Not established:** equilibrium, continuum normalization, independently persistent orientation signal, physical excitation threshold or gap. [Protected source, raw data and derivations](https://github.com/grandchallenge/MATHSOLVE/blob/a8e59afedad7a129849356d902f7dee7c225db9b/work_packages/YM_D003_WILSON_RESOLVED_CORRELATION_MIXING.md).

Use spatial-only Wilson flow and the three imaginary spatial clover curvatures $B_i$. With the previous contrast $Z(p,q)=-2\mathrm{tr}(A(p)A(q))$, measure the cubic-symmetric pair average $Z_\beta=\beta^2\sum_{i<j}Z(B_i,B_j)/3$ and magnetic magnitude $S_\beta=\beta\sum_i|B_i|^2/3$. This is a clover/pair-average modification of the earlier based-plaquette source; quantum normalization is not assumed. Measure local temporal products averaged over all basepoints, not zero-momentum projected correlations.

In the three-color Gaussian comparison the linear clover multiplies each curvature component by the two corresponding half-angle cosine factors. If $\hat q_i=2\sin(q_i/2)$, $\lambda=\sum_\mu\hat q_\mu^2$ and $\lambda_{\rm sp}=\sum_i\hat q_i^2$ over spatial axes, its exact finite-period diagonal covariance is

$$
c(n)=\ell^{-4}\sum_{q\ne0}
\frac{(\hat q_1^2+\hat q_2^2)\cos^2(q_1/2)\cos^2(q_2/2)}
{\lambda}e^{-2s\lambda_{\rm sp}}\cos(nq_0).
$$

Reflection parity removes cross-plane covariance at the same spatial point. Wick contraction gives $C_{ZZ}=80c^4/3$, $C_{SS}=2c^2$ and $C_{ZS}=0$, including finite periodic images and the lattice dispersion. Thus $C_{ZZ}=(20/3)C_{SS}^2$ independently of a common Gaussian curvature amplitude.

### Mixing-insensitive diagnostic

For the stationary physical transfer let $G(T)$ be the two-source Gram matrix. With centered sources, define

$$
D(T)=C_{ZZ}(T)-C_{ZS}(T)^2/C_{SS}(T)
=\min_b\langle Z-bS,e^{-TH_a}(Z-bS)\rangle.
$$

The ratio of two positive $D$ values is unchanged by a constant additive admixture of $S$ or multiplicative normalization of $Z$. It does not remove arbitrary composite mixing, and the optimizing $b$ may depend on the separation. A stationary physical gap $m$ implies $D(T+\Delta)\le e^{-m\Delta}D(T)$; the converse does not hold because shared soft modes can be canceled. In the finite periodic trace the exact correlation Gram matrices are positive semidefinite, but the stationary contraction bound is not applicable.

### Actual pilot and limitations

The frozen protocol uses three cold/hot/cold starts per box, 120 heatbath-plus-overrelaxation burn sweeps and 24 records per chain at five-sweep intervals. Spatial flow maximum step is 0.035. Boxes are side 8 at beta 2.70 and flow time 0.5, and side 12 at beta 2.85 and flow time 1.125. Nominal spacing ratio is two-thirds, with the same physical box and smoothing length. Couplings reuse exploratory choices rather than independent scale matching. All 144 records completed. Numerical spatial-flow force, gauge covariance and strict time-slice locality checks passed. This is a periodic measure pilot, not a stationary vacuum measurement.

The observed equal-time orientation-magnitude correlation coefficients are 0.5248 and 0.5293; all six chain-local estimates are positive. The exact Gaussian reference has zero cross-correlation. The large raw Z variance excess partly reflects magnetic magnitude: the amplitude-independent equal-time Wick ratios are 1.351 and 3.148, rather than the unadjusted excess factors 157 and 572. This can reflect nonlinear dynamics, operator mixing or cutoff effects, not necessarily a nonperturbative continuum effect.

At the same nominal physical time, two coarse lattice steps and three fine steps:

| Retained correlation | Coarse | Fine |
| --- | --- | --- |
| Magnetic magnitude | 0.018653 | 0.012397 |
| Orientation | 0.006015 | 0.002559 |
| Schur residual | 0.004357 | 0.000392 |
| Gaussian orientation | 0.000218 | 0.000131 |

Ratios use the respective zero-separation values. Chain-local residual estimates and leave-one-chain-out finer estimates include negative values, and pooled Gram matrices fail positivity at longer separation. These are unresolved sampling errors, not negative physical spectra. No clipping, mass fits, or statistically established residual persistence. No claim that the orientation channel is absent. Classical two-point normalization does not stabilize the two cutoff values. Full slow-sector equilibration, integration-step sensitivity and physical scale matching remain open.

Next priority is variance reduction for the separated-time residual, not an expensive finer-cutoff repetition. Condition on both temporal boundary slices to separate periodic Wilson interiors and sample conditionally independent insertions. The spatial-only flow is compatible with this multilevel estimator. Validate the estimator and quantify signal-to-noise versus cost before larger volumes and continuum matching. This is a proposed next implementation, not executed multilevel sampling.

**Trust quartet:** exact Gaussian and mixing algebra; all nine source/data digests and 144 observations checked, 128 rational mixing controls, two Gaussian parity controls and two byte-identical replay observations; actual stationary resolved continuum correlation and dense-domain coercivity open; independent verification required.


## Conditional temporal-slab variance reduction (December 14, 2026)

!!! info "Result status: exact variance identity and exploratory estimator benchmark"
    **Proved:** conditional factorization and variance decomposition for two disjoint Wilson temporal regions with fixed boundary spatial links. **Measured:** a cost-variance improvement over all-origin direct sampling at one finite cutoff. **Not established:** equilibrated stationary orientation correlation, continuum normalization, mass gap or independent certification. [Protected implementation, derivation and raw records](https://github.com/grandchallenge/MATHSOLVE/blob/dcd55fa6de37ee3c40088585b51a0e468589bb01/work_packages/YM_D003_WILSON_CONDITIONAL_SLAB_VARIANCE.md).

Fix spatial links on two boundary slices of the periodic time circle. Each remaining temporal link belongs to the region beginning at its time coordinate. No plaquette contains variable links from both regions, so the conditional Wilson measure factors. Spatial-only flowed observables in the two interiors remain separate. Let $R=Z-z_0-b(S-h_0)$ use the fixed subtraction coefficient and centers of the preceding coarse pilot. For spatial residual vectors $A,B$ at the insertion times and their conditional means $\alpha,\gamma$, the spatial average of the product has expectation equal to the boundary expectation of $n^{-1}\alpha^\top\gamma$, where $n$ counts spatial sites. A connected estimate also subtracts the squared true residual mean.

If the outer sample is at equilibrium, its conditional interiors are independent and stationary. Initialize the two restricted inner chains from these interiors with independent random streams. Every inner step preserves the conditional law. For their sample means $a_m,b_m$ and conditional covariance matrices $C_A(m),C_B(m)$, the exact conditional variance of the product estimator is

$$
\mathrm{Var}(n^{-1}a_m^\top b_m\mid\mathcal B)
=n^{-2}\left[
\gamma^\top C_A(m)\gamma+
\alpha^\top C_B(m)\alpha+
\mathrm{tr}(C_A(m)C_B(m))
\right].
$$

The total variance adds the boundary floor $\mathrm{Var}(n^{-1}\alpha^\top\gamma)$. No independent spatial sites or inner Markov steps are assumed. For independent inner draws only, the variance has the form $F+A_0/m+B_0/m^2$. The product-noise contribution can therefore decrease quadratically until the boundary fluctuations dominate. With correlated inner draws use actual covariance matrices of the means. This explains why allocating compute to conditional averages can help; cost-optimal allocation still needs measurement.

The frozen pilot uses the coarse $8^4$ lattice, beta 2.7, spatial flow time 0.5, four cold/hot starts, 240 burn sweeps, and 64 outer observations per chain separated by five sweeps. The residual centers and coefficient are taken from the prior experiment. The two interior chains sample up to 16 conditional sweeps each. The primary run records nested prefixes. Boundary preservation, mask separation, energy-preserving overrelaxation and single-slice flow equivalence pass. A stronger comparator subsequently replays the identical 256 outer action records, but averages direct products over all eight time origins. It is not an independent data set.

| Inner depth | Elapsed seconds per outer record | Residual product SD | Efficiency gain over all-origin direct, block 8 |
| --- | --- | --- | --- |
| Direct all-origin | 0.0693 | 6.942e-8 | 1.00 |
| 4 | 0.1546 | 4.646e-8 | 0.60 |
| 8 | 0.2477 | 2.320e-8 | 1.76 |
| 16 | 0.4349 | 1.254e-8 | 4.55 |

At depth 16 the marginal variance reduction is about 31 times. Including measurement cost, the efficiency gain is 2.23 to 4.88 times depending on block length. This is descriptive, host-dependent elapsed-time evidence, excluding startup burn, not a guaranteed speedup. The depth-16 connected plug-in estimate is 1.861e-9; one of four chain means is negative, and the between-chain descriptive standard error is 1.193e-9. Neither a positive physical correlation nor a mass can be asserted. Equilibration and finite-period control remain unresolved. The estimator is an exploratory resource-saving improvement, not an infrared theorem.

Next use an independent depth/allocation test, including the boundary variance floor and longer time period, before refining the lattice. Validate actual physical correlation and normalization rather than treating the pilot efficiency as a mass-gap result.

**Trust quartet:** exact conditional variance algebra; 12 embedded digests, 64 rational covariance checks, 256 paired outer observations and two exact primary replay records excluding timing columns; actual stationary continuum correlation, dense-domain coercivity and phase bridge open; independent verification required.

## Reflected slab allocation and held-out decay test (December 14, 2026)

!!! info "Result status: exact reflection identity and finite-cutoff estimator benchmark"
    **Proved:** even-lag reflected conditional-mean square identity on the periodic Wilson measure. **Measured:** depth 64 wins among depths 16, 32, 64 at temporal periods 8 and 16; the independent period-16 experiment reproduces the residual at lag two, but not longer lags. **Not established:** stationary equilibrium, physical continuum normalization, a decay mass, or the mass gap. [Protected implementation, derivation and all 384 records](https://github.com/grandchallenge/MATHSOLVE/blob/428b9eac4d1c5774808fbb6169954a35c6533d9a/work_packages/YM_D003_WILSON_REFLECTED_SLAB_ALLOCATION.md).

Condition on the spatial links of two opposite temporal boundary slices, at zero and half the even period. Time reflection fixes these spatial configurations, exchanges the conditional interiors and reverses temporal link orientation. For the fixed scalar-mixing residual $R$ of the preceding pilot, define $\alpha_j(x)=\mathbb E[R_j(x)-\mathbb ER\mid\mathcal B]$. Conditional factorization and reflection imply

$$
C_R(2j)=N^{-1}\mathbb E\sum_x|\alpha_j(x)|^2.
$$

Here time is in lattice units and $N$ counts spatial sites. The exact correlation is nonnegative. Multiplying separate conditional means avoids the positive noise bias from squaring a single sample mean. The conditional variance decomposition of the preceding result still applies. Independent random-stream replicas sharing the full initial outer field estimate a finite-depth shared-state covariance, not necessarily the true boundary variance floor. That distinction matters when allocating inner versus outer work.

The frozen fresh benchmark retains spatial side 8, beta 2.7, spatial flow time 0.5, and the earlier fixed subtraction coefficient and centers. At each of periods 8 and 16 there are four cold/hot starts, 320 burn sweeps, 32 outer observations per chain, five sweeps between observations. Measure nested depths 16, 32 and 64. The all-origin direct comparator uses the identical outer fields. Additional independent random-stream pairs start from the same full outer configuration every fourth record. Timing excludes startup and the replica diagnostic. The predeclared selection rule minimizes the median cost-variance product over within-chain blocks of lengths 1, 4 and 8.

| Depth | Period 8 gain | Period 16 gain |
| --- | --- | --- |
| 16 | 3.159 | 4.140 |
| 32 | 6.659 | 8.570 |
| 64 | 8.897 | 23.952 |

Gains are the ratios of median cost-variance products to the direct baseline, not guaranteed speedups. Depth 64 wins among the tested depths at both periods; no global optimum. Replica covariance is small compared to half-difference variance, particularly at period 16, but 32 pairs per period are insufficient to determine the true boundary floor. At depth 64 the connected plug-in estimates at lag two are 2.96811e-9 and 2.79664e-9 respectively, positive in every individually centered chain.

A separate frozen holdout at period 16 uses four new seeds, 480 burn sweeps and 32 observations per chain at the selected depth. Reuse each pair of conditional trajectories at the three reflected insertion pairs. No change of mixing coefficient and no clipping.

| Lag | Connected residual | Descriptive between-chain standard error |
| --- | --- | --- |
| 2 | 2.55380e-9 | 3.49773e-10 |
| 4 | 1.20510e-10 | 2.60905e-10 |
| 6 | -2.50099e-10 | 2.61716e-10 |

All four holdout lag-two individually centered estimates are positive. Longer lags are unresolved; the negative point estimate is sampling noise compatible with zero, not a negative spectrum. No validated confidence interval or mass fit. Bare action and raw clover charge checks do not demonstrate slow-sector equilibrium. The period comparison does not establish the stationary limit. Times are multiples of the fixed lattice spacing, not calibrated physical units. The connected estimator subtracts a squared sample mean and is not exactly unbiased at finite sample.

The next bounded objective is a more selective estimator for the longer separations: vary conditional slab thickness and inner depth beyond 64, with explicit boundary-floor and cost diagnostics, rather than blindly multiplying outer records. At the present unresolved lag-four effect estimate and unchanged variance a three-descriptive-standard-error measurement would take about 42 times the effective sampling; this is an illustrative extrapolation, not a reliable budget. Actual stationary physical decay, continuum matching and normalization, phase correspondence and dense-domain contraction remain open.

**Trust quartet:** analytic conditional reflection identity; 18 embedded file digests, three reflection geometries (periods 8, 16, 24), 384 outer records and two exact allocation observation replays excluding timings; actual long-time continuum spectral control open; independent mathematical verification required.

## Excitation threshold versus observable overlap (December 14, 2026)

!!! info "Result status: exact spectral-weight criterion and held-out overlap experiment"
    **Proved:** stationary finite-source spectral-weight inequalities, finite-period transition-frequency matrix bounds, and reflected cross-lag Gram identity. **Measured:** the fixed orientation residual at lags two and three; a trained two-source combination fails to reproduce its apparent late-time advantage. **Not established:** stationary equilibration, physical continuum normalization, a vacuum excitation threshold or mass gap. [Protected derivation, implementation and data](https://github.com/grandchallenge/MATHSOLVE/blob/544e9ed9d35727d37a26b1691e109845eef34446/work_packages/YM_D003_WILSON_SPECTRAL_OVERLAP_DISCRIMINATION.md).

In the stationary physical Hilbert space, use a finite family of centered source vectors with synthesis map $F$ and Gram matrix $G(t)=F^*e^{-tH}F$. For any source coefficient vector $c$ with a nonzero denominator,

$$
r_c=\frac{c^*G(t+\Delta)c}{c^*G(t)c}
=\int e^{-\Delta E}\,d\nu_c(E).
$$

Here $\nu_c$ is the probability spectral measure of the normalized filtered source $e^{-tH/2}Fc$. At a proposed energy threshold $E_*>0$,

$$
\max\left(0,\frac{r_c-e^{-\Delta E_*}}{1-e^{-\Delta E_*}}\right)
\le \nu_c([0,E_*])
\le \min(1,e^{\Delta E_*}r_c).
$$

A large quotient can witness soft spectral weight. A small quotient constrains weight, not absence of soft excitations. An arbitrarily small additional positive spectral measure with support accumulating at zero is invisible within any finite measurement tolerance. A finite operator basis therefore cannot establish a lower bound on the full gap. Uniform contraction on a dense centered physical domain, with a common positive rate and fixed positive filtering time, would imply the physical semigroup norm bound by continuity.

### Periodic time and reflected cross-lags

The simulation is periodic, not stationary. Its symmetric correlation matrix $G_P(n)$ is a positive matrix cosh measure over the dimensionless transition frequency $x=a|E_i-E_j|$, including excited-to-excited transitions. For temporal period 16, define

$$
A=G_P(2)-G_P(4),\qquad B=G_P(4)-G_P(6).
$$

The exact multiplier quotient is $q(x)=\sinh(3x)/\sinh(5x)$, decreasing from $3/5$ to zero. Thus $0\le B\le (3/5)A$ in quadratic-form order. Differences remove constant terms but downweight soft transitions quadratically and cannot identify vacuum energies. A generalized eigenvalue is interpretable only with valid denominators and positivity-consistent evidence.

Condition on the spatial links at two opposite temporal boundaries. For reflection-even sources $f_i$, write $\alpha_j^i$ for the centered conditional spatial vector at time $j$. Conditional independence and reflection give $[G_P(j+k)]_{ih}=N^{-1}\mathbb E[(\alpha_j^i)^\top\alpha_k^h]$. Thus every pair among three slices yields all lags 2 through 6 without additional inner updates. The reflected block Hankel matrix is positive semidefinite in the exact law. Finite-sample products can violate this property; such violations diagnose unresolved sampling.

### Held-out experiment

The preceding protected data selected the fixed combination $Z-0.034339374227369691S$, compared with the original $Z-0.04183528155304026S$. The coefficient was frozen before fresh measurements. Spatial side 8, temporal period 16, beta 2.7, spatial smoothing time 0.5, four cold/hot starts, 480 burn sweeps, 16 outer observations per chain and five sweeps between records. Nested inner depths 64 and 128 share trajectories. All 64 fresh records completed.

| Lag | Original connected residual | Trained connected residual |
| --- | --- | --- |
| 2 | 2.67128e-9 | 1.82416e-9 |
| 3 | 3.23799e-10 | 1.41140e-10 |
| 4 | -1.87505e-11 | -3.14487e-11 |
| 5 | -1.83488e-10 | -2.00989e-10 |
| 6 | 3.33756e-10 | 3.81936e-10 |

At depth 128 all four original lag-three chain estimates are positive; the descriptive between-chain standard error is 9.91088e-11. The trained residual's lag-three retention is smaller, and its training advantage fails on the independent seeds. The empirical difference and block Hankel matrices remain indefinite at both depths. Long-lag nonmonotonicity, including positive lag-six point estimates, is unresolved noise; no clipping, PSD projection or mass fit. At depth 128, the original residual's difference cost-variance improvement over depth 64 is 2.21, 1.45 and 0.99 for block lengths 1, 4 and 8, respectively. Not a robust allocation optimum. No stationary equilibration or matched physical continuum scale.

The next task is a materially richer spatial source basis, not merely another subtraction coefficient. Use multiple physical smoothing lengths and extended gauge-invariant scalar sources, independently selected fixed combinations and shared reflected Gram measurements. Use the zero-spatial-momentum sector for a rest-mass target; establish finite-period control and positive-time normalization. Demand spectral consistency before any energy interpretation. The unresolved boundary is low-energy overlap and stationary continuum control, not evidence of masslessness or of a positive gap.

**Trust quartet:** analytic stationary and periodic spectral bounds; nine new and 18 predecessor embedded digests, 128 rational periodic quotient controls, 32 weighted/Hankel controls, two exact observations excluding timings and isolated byte-identical analysis replay; actual stationary continuum spectrum and dense physical contraction open; independent verification required.


## Multiscale zero-momentum reflected Gram test (December 15, 2026)

!!! info "Result status: exact difference inequalities and exploratory seven-source comparison"
    **Proved:** periodic reflected difference matrix constraints and the finite-box Gaussian zero-momentum magnetic comparator. **Observed:** longer-lived magnetic signal at the largest tested spatial smoothing scale. **Not established:** positivity-consistent full spectral matrix, stationary equilibration, continuum normalization, excitation threshold or mass gap. [Protected derivation, implementation and all 96 records](https://github.com/grandchallenge/MATHSOLVE/blob/a7ff224afe561eb86878e012d907a4b57dfad3b0/work_packages/YM_D003_WILSON_MULTISCALE_ZERO_MOMENTUM_GRAM.md).

Use spatially averaged magnetic magnitude and traceless orientation clover sources at flow times 0.25, 0.5 and 1.0, and the spatial and plane average of a 2 by 2 Wilson loop deficit at flow time 0.5 divided by 16. Spatial means select zero momentum on the finite spatial torus. Incremental spatial flow uses fixed step 0.03125, a slight change from the previous numerical protocol. All seven sources pass gauge-invariance and time-locality checks. Fixed numerical conditioning factors are not continuum renormalization.

For the reflected conditional mean vector at distance $j$ from the fixed boundary, adjacent differences cancel constant terms before multiplication. Use independent conditional trajectory averages in the two slabs. The exact periodic difference matrices are

$$
A=G(2)-2G(3)+G(4),\quad
B=G(4)-2G(5)+G(6),\quad
C=G(3)-2G(4)+G(5).
$$

At temporal period 16, the positive cosh transition-frequency measure gives the exact multipliers $2(\cosh x-1)$ times $\cosh(5x)$, $\cosh(3x)$ and $\cosh(4x)$ respectively, where $x=a|E_i-E_j|$. Hence

$$
0\preceq B\preceq C\preceq A,\qquad
\begin{pmatrix}A&C\\C&B\end{pmatrix}\succeq0.
$$

The quotient for a fixed vector is the expectation of $q(x)=\cosh(3x)/\cosh(5x)$ in its normalized A-weighted spectral measure. This decreases from one to zero. A proposed lower bound on all contributing nonconstant frequencies implies $B\preceq q(x_*)A$. Small quotients bound weighted soft overlap, not absence of soft states. The weight vanishes quadratically at zero; finite-period transitions are not stationary vacuum energies. Every in-range shifted-time Hankel matrix must also be positive semidefinite.

### Independent source selection and holdout

Retain spatial side 8, temporal period 16 and beta 2.7. Four fresh cold/hot starts, 480 burn sweeps, 12 outer records per chain and five sweeps between records form the training cohort at inner depth 64. The selection rule maximizes the B/A quotient over singletons, pairs, the three magnetic sources and the full seven-source space, subject to the stated reduced matrix constraints. Only the magnetic source at flow time 1 passes training. Freeze it. Four independent held-out starts use the same outer protocol, with nested depths 64 and 128. All 96 outer records and the two slabs' raw means are retained.

| Lag | Selected connected magnetic correlation | Descriptive between-chain SE |
| --- | --- | --- |
| 2 | 7.23114e-7 | 1.38831e-7 |
| 3 | 2.82620e-7 | 8.56862e-8 |
| 4 | 1.18218e-7 | 3.25066e-8 |
| 5 | 4.62647e-8 | 1.94679e-8 |
| 6 | 2.57426e-8 | 1.93012e-8 |

At depth 128 all four chains are positive through lag five, but two are negative at lag six. The selected scalar passes its reduced difference and unshifted Hankel tests, yet the shifted two-by-two Hankel matrix has a negative eigenvalue. Its difference quotient falls from 0.43973 in training to 0.17067 on holdout, slightly below the flow-time-0.5 magnetic source. The full seven-source matrices are indefinite at both depths. No projection to PSD, mass fit or claim that selection improved the true spectral overlap.

### Finite-box massless comparison

The exact linearized Gaussian magnetic comparator for the spatial mean follows by spatial Parseval and Wick contraction. For spatial lattice momentum $p$, let $h_i=2\sin(p_i/2)$, $\lambda=\sum_i h_i^2$, $c_i=\cos(p_j/2)\cos(p_k/2)$ for the complementary plane, and $M_{ij}=c_i c_j(\lambda\delta_{ij}-h_i h_j)$. Write $R_p(t)$ for the periodic temporal resolvent. With $N=8^3$ and three independent Gaussian colors,

$$
G^{\rm free}_{S,s}(t)=\frac{2}{3N^2}
\sum_{p\ne0}\|M(p)\|_{\rm HS}^2 e^{-4s\lambda}R_p(t)^2.
$$

At flow time 1 the interacting lag-three through lag-six retention ratios relative to lag two are approximately 0.391, 0.163, 0.0640 and 0.0356; the finite-period Gaussian values are 0.216, 0.0474, 0.0107 and 0.00256. These are not uncertainty-controlled physical continuum differences. The massless free vacuum has a finite spatial box two-photon threshold in this zero-momentum channel, $4\mathrm{arsinh}(\sin(\pi/8))$, in lattice units, which vanishes as the spatial period grows. The periodic trace also includes excited-to-excited transitions.

Prioritize the more persistent magnetic channel with stationary-period and spatial-volume controls before increasing the source dimension again. Require shifted as well as unshifted spectral consistency; use a matched physical scale and justified normalization for any continuum inference. The larger basis is not dense in the full physical domain, and finite-precision overlaps cannot exclude arbitrarily soft states.

**Trust quartet:** analytic difference and Gaussian comparator; 15 embedded digests, 128 rational spectral controls, frozen selection and analysis summaries reproduced byte-for-byte, one exact observation replay excluding timing from the lost-receipt chain; stationary continuum spectrum and dense-domain contraction open; independent verification required.


## 9. First executable step

Read #164 and the protected audit and physical-gap records above. The MRS lane requires the actual rooted source activity bridge. The Wilson lane has a multiscale zero-momentum scalar basis and a more persistent measured magnetic signal, but full and shifted-time spectral consistency fail. Prioritize stationary-period and spatial-volume controls, positive-time precision and matched physical scales before any mass extraction. Continuum reconstruction, phase correspondence and dense-domain contraction remain open.
