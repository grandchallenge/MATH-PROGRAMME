# YM-001 Accessible Research Guide

!!! info "Research surface authority"
    **LIVE:** [YM-001 canonical tracker #164](https://github.com/grandchallenge/MATH-PROGRAMME/issues/164), with historical, **closed** contribution returns [MATHSOLVE #716](https://github.com/grandchallenge/MATHSOLVE/issues/716), [#717](https://github.com/grandchallenge/MATHSOLVE/issues/717), and [#718](https://github.com/grandchallenge/MATHSOLVE/issues/718). These returns are not active child controllers.
    **AUTHORITY:** `YM-WP00-source-normalization-equivalence-audit.md` and `governance/governed_campaign_registry.json`.  
    **EXPOSITION:** this guide explains protected state; it does not promote or certify mathematics.

## 1. Status

Yang–Mills existence and mass gap remain open. GCL has a promoted source-normalized baseline, an executable false-proof layer, a theorem/dependency ledger, and bounded source-completeness work. No protected record constructs the full four-dimensional theory or proves the physical mass gap.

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

The present residual is not merely ultraviolet control. Protected work recognizes bounded four-dimensional UV/large-field input, but the route still requires infrared/infinite-volume removal, uniqueness or full continuum identification, complete Osterwalder–Schrader reconstruction, and physical scale identification before a mass-gap theorem can be claimed.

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

Open debt includes the full continuum/reconstruction bridge, theorem-grade convergence on the downstream-required domain, uniformity sufficient for a Schwinger hierarchy, preservation of Slavnov identities in the limit, and the physical mass-gap implication.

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

**Proved:** elementary vanishing-gap lemma, and only bounded source claims protected by GCL. **Checked:** rational matrix fixture and closed historical D003 returns. **Open:** construction, full reconstruction, spectral gap. **External verification:** convergence and reconstruction in actual primary sources, not the finite toy model.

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

## 9. First executable step

Read #164, then re-fetch the current protected Solve handoff for the smallest surviving D003 proof-completeness node. Work only against protected source locks and return an exact theorem, falsification, or blocker.
