# Domain 04 · Birch–Swinnerton-Dyer

**Millennium status, 29 December 2026:** Clay lists Birch–Swinnerton-Dyer as **Active**, not Solved. The December rank and full-formula releases have external formal verification reports; manuscript semantics, mathematical understanding and prize disposition remain separate. GCL’s own bounded research is unchanged by these external reports. [Full comparison](../MILLENNIUM_PRIZE_STATUS.md).

## The question in everyday language

An elliptic curve is a smooth algebraic curve described by an equation that often has rational-number solutions. The Birch–Swinnerton-Dyer conjecture proposes a remarkable connection between those solutions and the behavior of a related mathematical function.

GCL's investigations study selected pieces of that connection, including difficulties around the prime number two. A result in one special case cannot by itself establish the conjecture for every elliptic curve.

**What remains uncertain:** the full conjecture is open. Its predictions about ranks, associated groups and precise leading terms require their own proofs.

## Detailed research record

**Accessible research guide:** [BSD-001 Research Guide](BSD_001_RESEARCH_GUIDE.md)


!!! info "Research surface authority"
    **LIVE:** https://github.com/grandchallenge/MATH-PROGRAMME/issues/66  
    **AUTHORITY:** `DOMAIN_04_BIRCH_SWINNERTON_DYER_MASTER_PLAN.md`.  
    **EXPOSITION:** this page is the human-facing projection; the issue governs mutable research state and protected records govern admitted claims.

**Campaign ID:** `BSD-001`  
**Mathematical status:** open conjecture  
**Canonical field:** elliptic curves over `Q`  
**Governance:** `ADR-0005`

## Canonical challenge

The campaign separates three nearby obligations that must not be conflated:

- equality of Mordell–Weil rank and complex analytic rank;
- finiteness of the Tate–Shafarevich group;
- the strong leading-term formula with all normalization data explicit.

A parity statement, family result, one-prime theorem, finite computation, or `p`-adic formula does not by itself establish the universal complex conjecture.

## Programme posture

WP00–WP04 have completed source normalization, false-proof analysis, theorem-ledger construction, computational/formal substrate review, and restricted-target selection. The selected target `BSD-R2-A1` remains unproved. No WP05 or theorem-strengthening stage is inferred from promotion of the documentary stack.

## Canonical artifacts

- [Canonical Domain 04 entry](https://github.com/grandchallenge/MATH-PROGRAMME/blob/main/DOMAIN_04_BIRCH_SWINNERTON_DYER_MASTER_PLAN.md)
- [Detailed historical master-plan filename](https://github.com/grandchallenge/MATH-PROGRAMME/blob/main/DOMAIN_03_BIRCH_SWINNERTON_DYER_MASTER_PLAN.md)
- [Campaign directory](https://github.com/grandchallenge/MATH-PROGRAMME/tree/main/campaigns/birch_swinnerton_dyer)
- [Review records](https://github.com/grandchallenge/MATH-PROGRAMME/tree/main/reviews/birch_swinnerton_dyer)
- [Governing decision ADR-0005](../decisions/ADR-0005_BSD_SOURCE_EQUIVALENCE.md)

## Claim boundary

The programme has not proved BSD, a new rank theorem, finiteness of `Sha`, or a new leading-term formula. The current selected target is a bounded research obligation inside the normalized theorem ledger.