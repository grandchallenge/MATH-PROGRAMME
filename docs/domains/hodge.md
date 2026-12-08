# Domain 03 · Hodge Conjecture

**Millennium status, 20 October 2026:** Clay still lists the general Hodge conjecture as **Unsolved**. An [October 2026 manuscript](https://github.com/openai/math/blob/main/preprints/The-rational-Hodge-conjecture-for-CM-abelian-varieties-October-6-2026/README.md) reports a proof for **CM abelian varieties**, an important but restricted class. This is a research claim subject to assessment, not a proof of the general conjecture or a GCL-certified result. [Full comparison](../MILLENNIUM_PRIZE_STATUS.md).

## The question in everyday language

Many geometric shapes can be described using algebraic equations. The Hodge conjecture asks whether certain features discovered through more general geometric methods can always be explained using algebraic pieces of the shape.

This is a question about a precise class of complex algebraic varieties and rational-number coefficients. Changing those conditions can turn the conjecture into a different statement.

GCL has progressed from source normalization to a restricted algebraicity-transport programme. It has constructed a rank-two bundle with the desired source Chern character on a squareclass-preserving auxiliary ray and proved six of eight first-order obstruction relations. **What remains uncertain:** a different rank-20 representative or an equivariant alternative, and all-orders transport including global family coverage; no new case of the Hodge conjecture has been proved by this programme.

## Detailed research record

**Accessible research guide:** [HC-001: From Hodge Classes to Deformable Bundles](HC_001_RESEARCH_GUIDE.md) (updated 6 December 2026). This is the full current account of the object, successive failed constructions, actual rank-two construction, exact worked example and remaining proof debt.


!!! info "Research surface authority"
    **LIVE:** https://github.com/grandchallenge/MATH-PROGRAMME/issues/65  
    **AUTHORITY:** `DOMAIN_03_HODGE_CONJECTURE_MASTER_PLAN.md`.  
    **EXPOSITION:** this page is the human-facing projection; the issue governs mutable research state and protected records govern admitted claims.

**Campaign ID:** `HC-001`  
**Mathematical status:** open conjecture  
**Geometric category:** smooth projective varieties over `C`  
**Coefficient field:** rational  
**Governance:** `ADR-0004`

## Canonical challenge

For every smooth projective complex variety `X` and codimension `p`, determine whether every rational Hodge class of type `(p,p)` lies in the rational span of algebraic cycle classes.

The campaign preserves the rational Hodge conjecture exactly. Integral variants, generalized Hodge conjectures, analytic substitutes, and numerical evidence are separate statements.

## Programme posture

The restricted internal research target is HC-R021-A8-CM4-C2, the selected Hodge-generic Weil-type abelian-eightfold component. Current L018/L019 construct an indecomposable rank-two source bundle with six genuine first-order lifts, narrowing the obstruction rank to 20–22. L020 shows that this bundle is unstable and nonsimple (although indecomposable). L021 supplies a pointwise rational-isogeny bridge under square scaling of the secant parameter. L022 isolates two restriction-cokernel vectors. L023 proves both are independent for the general-position Serre construction, so its rank is exactly 22 and it cannot meet the rank-20 condition. L024 constructs a different intrinsic symplectic monad using a nonambient normal derivative, matching the character and six ordinary relations. L025 proves that the stated positive split rank-two monad family is still obstructed, even with intrinsic maps. L026/L027 give a presentation-independent necessary condition for smooth-divisor representatives: two nonextendable trace-free residues with equal Koszul boundary images. L028 realizes both nonzero residues with zero common boundary in an actual bundle on a split surface-product control. L029 excludes stable determinant-trivial ambient restrictions satisfying the stated cohomology vanishing on the genuine irrational RM source. L030–L032 reframe the intrinsic construction through the extension and reverse-operator composition equations. L031 realizes one Hamiltonian direction and a nonzero normal boundary on the genuine RM divisor, but its character is not the target and the second direction fails. L032 excludes two-level block-scalar line extensions even with arbitrary multiplicities. L033 forces the reverse maps into a categorical trace radical and gives a cup compatibility relation independent of the extension. L034 constructs actual higher-rank extensions from nonsplit simple graded constituents at the exact target character, but excludes every nonzero contracted Hamiltonian symbol in that family. Six ordinary lifts are unproved for L034. L035/L036 construct actual compatible nonzero trace-radical reverse maps, including at exact target character, but their common two-step factorization rules out simultaneous operators for every outer extension. L037/L038 establish an exact finite operator calculus for arbitrarily deep ordered normal-line towers and use Lie-algebraic rigidity to exclude two independent partial operators in every nontrivial such tower. L039/L040 test actual non-scalar cotangent and tangent constituents. Invariant generators exclude the cotangent and its extensions with trivial quotient, and exterior cup compatibility excludes simultaneous operators for all extensions with cotangent subbundle and tangent quotient, including constant multiplicities. These are restricted obstructions, not a general non-scalar exclusion. L041 proves absence of proper common invariant algebraic support and constant rank for horizontal maps, yielding a neutral Tannakian category of bundles with actual paired operators. L042 rejects a specific non-horizontal divisor modification using nonextendable quotient sections by an exact boundary-image test. L043 constructs a simple nonsplit rank-two paired-operator object on genuine RM, but its positive Chern character and residues vanish. L044/L045 realize a simple paired object with nonzero second Chern character and the exact secant character on a product comparison with irrational RM eigenspaces, using additional primitive divisor classes. Both actual residues are nonzero with zero common boundary. The comparison is not the prescribed Jacobian and its underlying line summands fail an ordinary characteristic relation. L046–L048 prove a line cohomology selection rule and sector trace obstruction for arbitrary two-level split-line extensions under an explicit block-scalar Néron–Severi hypothesis. An exact polar first-jet criterion for non-horizontal divisor elementary transforms applies without that hypothesis; sufficiently positive extended line quotients are excluded under it. L049 constructs actual higher-rank nonextendable quotient data with the full joint cup image and positive discriminant degree on genuine RM. L050 proves that the independent quotient-residue matrix identity and global lifting force an incompatible trace in the stated ambient syzygy family. These results require no block-scalar NS assumption; they do not realize actual operators or the target character. L051 derives common residue annihilators and excludes ambient-extendable syzygies without the earlier full-image hypothesis. L052 realizes both necessary matrix cup equations for one symbol on actual rank-four quotient data, without an actual residue. L053 establishes a generic geometric generator threshold for fixed extended constituents of rank d with d less than r and r at most twice d; special divisors, varying constituents and intrinsic quotients remain open. The next construction must realize intrinsic common-annihilator geometry, both pointwise residues, global lifting, exact first jets and all eight characteristic relations. No object with the target character and all eight relations has yet been obtained. Integral marking and global family coverage remain distinct from that bridge. A reformulation is accepted only when category, coefficients, cycle-class map and quantifiers are preserved.

## Canonical artifacts

- [Domain master plan](https://github.com/grandchallenge/MATH-PROGRAMME/blob/main/DOMAIN_03_HODGE_CONJECTURE_MASTER_PLAN.md)
- [WP00 campaign directory](https://github.com/grandchallenge/MATH-PROGRAMME/tree/main/campaigns/hodge_conjecture/WP00_FOUNDATION_STATUS)
- [Review record](https://github.com/grandchallenge/MATH-PROGRAMME/blob/main/reviews/hodge_conjecture/HC-WP00.agent_review.yaml)
- [Governing decision ADR-0004](../decisions/ADR-0004_HODGE_CONJECTURE_CAMPAIGN.md)

## Claim boundary

The programme has not proved a new case of Hodge or produced a formal certificate of the conjecture. The current internal Solve-level achievement is a concrete alternative source object with a sharply restricted first-order obstruction problem; its remaining obligations are explicit in the research guide and protected theorem spine. Internal research adjudication is not mathematical certification.