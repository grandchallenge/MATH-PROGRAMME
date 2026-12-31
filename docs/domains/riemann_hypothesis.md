# Domain 08 · Riemann Hypothesis

**Millennium status, 26 November 2026:** Clay lists RH as **Active**, not Solved. The [21 November joint Lean FRO/Mathlib statement](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) reports independent formal verification of the classical statement Re(s) = 1/2 for nontrivial zeros. The October zero-free-region claim Re(s) > 7/8 is distinct. GCL's own reconstruction and certification remain separate. [Full comparison](../MILLENNIUM_PRIZE_STATUS.md).

!!! warning "20 November 2026 external proof announcement"
    Levent Alpöge reports a Lean-formalized proof of RH and Dirichlet GRH developed with Claude. An [MIT independent verification dossier](https://math.mit.edu/~drew/grh/) reports successful compilation, axiom audits, independent-kernel replay, and statement comparison. GCL has **not** issued a mathematical certification or promoted its RH-001 claim. Read the [Chaidez-style source, verification, and implications guide](riemann_hypothesis_2026_lean_announcement.md) for the precise distinction.

## The question in everyday language

Prime numbers seem irregular, yet their distribution is connected to a remarkable mathematical function called the Riemann zeta function. The Riemann Hypothesis predicts where certain zeros of this function must lie. It has been one of the most important open questions in mathematics; the November external proof has now been independently formally checked.

GCL has assembled the definitions, historical results and common weaknesses in attempted proofs. Checking many zeros by computer cannot settle a claim about every zero.

**What remains uncertain in GCL’s reconstruction:** independent reconstruction of the mathematical proof spine and exact claim boundaries. External formal verification is not GCL certification or a Clay prize disposition.

## Detailed research record


!!! info "Research surface authority"
    **LIVE:** [RH-001 canonical tracker #163](https://github.com/grandchallenge/MATH-PROGRAMME/issues/163), with route trackers in MATHSOLVE.  
    **AUTHORITY:** `RH-WP00-source-normalization-equivalence-audit.md`, registered protected campaign records, and `governance/rh_001_authority_transition_r080.json` for the latest protected Route C transition.  
    **EXPOSITION:** this page is a human-facing projection. The issue governs mutable research state; protected records govern promoted/certified claims.

**Campaign ID:** `RH-001`  
**GCL mathematical status:** no GCL certification; external formal verification reported
**Programme state:** WP00 promoted; WP01 and WP02 implemented, merged, and CI-passed but not formally promoted  
**Governance:** `ADR-0009`; `ADR-0010`

**Accessible research guide:** [RH-001 Research Guide](RH_001_RESEARCH_GUIDE.md)

**Comparative research and continuation:** [Beyond the critical line: from exclusion to spectral realization](rh_beyond_zero_location.md). This separates the original unconditional spectral route, the external RH-A26 verification evidence, and proposed future RH-conditional and capacity-calculus investigations.

## Canonical challenge

Every nontrivial zero of the meromorphically continued Riemann zeta function should have real part `1/2`, with zeros counted using the campaign's fixed multiplicity and range conventions.

The target is the classical Riemann Hypothesis. Generalized variants, simplicity, Lindelöf, density-one results, pair correlation, random-matrix evidence, finite verification, and incomplete spectral proposals are separate statements.

## Programme posture

`RH-WP00` fixes the `zeta`, completed-function, `xi`, `Xi`, and Hardy `Z` normalizations; pole and zero taxonomy; symmetry and multiplicity conventions; exact core equivalences; source-bound arithmetic criteria; spectral obligations; false-proof seeds; theorem spine; proof debt; and certification boundary.

PR #90 implemented and merged the two authorized successor packages:

- `RH-WP01` — an executable eliminative false-proof atlas;
- `RH-WP02` — a source-normalized theorem, criterion, computation, evidence, and barrier ledger.

Their deterministic replay and integrated programme-policy workflow passed. They are not formally promoted: the governing legacy review records retain `promotion_recommended: false` and blocking Referee findings pending independent source-locator review and a schema-bound or explicitly superseding promotion decision.

Mechanism generation, claimed-proof promotion, unrestricted numerical search, novelty claims, and any new zero-range certification remain closed.

### Latest protected forward transition

On MATHSOLVE protected `main` at `e3c15b95722048be5ff0f186d85d24b41fd57a81`, RH-R080 protects the signed-projective normality interface for Route C. It proves that pointwise positivity is stronger than necessary for the abstract C4 normal-family implication: uniform `kappa_delta` control on every strict substrip is sufficient. Actual CCM `kappa_delta` control remains open, so this does not discharge actual-family C4, determinant convergence, or RH.

## Canonical artifacts

- [WP00 integrated audit](https://github.com/grandchallenge/MATH-PROGRAMME/blob/main/RH-WP00-source-normalization-equivalence-audit.md)
- [WP01/WP02 integration dossier](https://github.com/grandchallenge/MATH-PROGRAMME/blob/main/RH-WP01-WP02-post-WP00-integration.md)
- [WP01 false-proof atlas](https://github.com/grandchallenge/MATH-PROGRAMME/tree/main/campaigns/riemann_hypothesis/WP01_FALSE_PROOF_ATLAS)
- [WP02 theorem ledger](https://github.com/grandchallenge/MATH-PROGRAMME/tree/main/campaigns/riemann_hypothesis/WP02_THEOREM_LEDGER)
- [Post-merge retained-blocker disposition](https://github.com/grandchallenge/MATH-PROGRAMME/blob/main/campaigns/riemann_hypothesis/RH_WP01_WP02_POST_MERGE_DISPOSITION.md)
- [Merge record PR #90](https://github.com/grandchallenge/MATH-PROGRAMME/pull/90)
- [Catalogue-integration decision ADR-0009](../decisions/ADR-0009_POST_MERGE_DOMAIN_COVERAGE.md)
- [Continuity and documentary authority decision ADR-0010](../decisions/ADR-0010_DOCUMENTARY_LIBRARY_AUTHORITY.md)

## Claim boundary

The programme has not proved or disproved RH, established a new zero-free region, critical-line proportion, prime-counting error estimate, equivalent criterion, Hilbert–Pólya operator, newly certified zero computation, or novelty result. Implementation, repository merge, replay, CI success, public documentation, and documentary publication are not theorem support.
