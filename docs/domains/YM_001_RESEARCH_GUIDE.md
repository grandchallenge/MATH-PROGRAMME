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

## 9. First executable step

Read #164, then re-fetch the current protected Solve handoff for the smallest surviving D003 proof-completeness node. Work only against protected source locks and return an exact theorem, falsification, or blocker.
