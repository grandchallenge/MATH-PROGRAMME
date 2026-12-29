# Millennium Prize Problems: Status in December 2026

<p class="page-deck">Where the seven famous problems stand, including the September Navier–Stokes announcement November Riemann Hypothesis verification, and December Birch–Swinnerton-Dyer developments. Last checked against primary sources: 29 December 2026.</p>

In 2000, the Clay Mathematics Institute (CMI) named seven mathematical problems, each carrying a one million US dollars prize. One, the **Poincaré conjecture**, is officially solved. Clay now lists Navier–Stokes, the Riemann Hypothesis and Birch–Swinnerton-Dyer as **Active**, rather than Solved. Three problems remain listed as Unsolved.

These are **Clay's problem statuses**, not assessments of who deserves prize credit, and not labels for GCL's separate research projects.

## Current position

| Millennium problem | Clay's public status | Recent developments and limits | GCL material |
| --- | --- | --- | --- |
| **Navier–Stokes existence and smoothness** | **Active; announced resolution under evaluation** | On **8 September 2026**, OpenAI reported an analytical proof, with Lean formalization, of finite-time blow-up under smooth forcing, addressing alternatives **C and D** in the official problem formulation. On **11 September**, Clay stated that the problem had *apparently been settled*; its public listing remains **Active**, has **not** yet changed to Solved, and the prize review process is continuing. | [Navier–Stokes study](domains/navier_stokes.md) |
| **Poincaré conjecture** | **Solved** | Grigori Perelman's work in 2002–03 established the theorem; Clay awarded its prize in 2010. GCL's material is a reconstruction of that known proof, not a new solution. | [Poincaré archive](domains/poincare_reconstruction.md) |
| **Riemann Hypothesis** | **Active** | On **20 November 2026**, Levent Alpöge released a Lean proof. The [21 November joint Lean FRO/Mathlib statement](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) reports independent comparison to the vetted Mathlib statement, reproducible compilation and multiple proof-checker acceptance. Clay's classification and prize disposition remain separate. | [Riemann research](domains/riemann_hypothesis.md) · [GCL arithmetic reconstruction](domains/rh_a26_audit_explained.md) |
| **Hodge conjecture** | **Unsolved** | The **6 October** collection includes a manuscript claiming the rational Hodge conjecture for **complex abelian varieties with complex multiplication**. This is a special family, not the full conjecture for every smooth projective complex variety; the manuscript must be assessed on its actual hypotheses and supporting proof. | [Hodge research](domains/hodge.md) |
| **Birch–Swinnerton-Dyer conjecture** | **Active** | The 19 December rank release and 25 December full formula release have substantial external formal evidence. Clay’s 23 December statement acknowledges the former; mathematical understanding, semantic comparison and prize disposition remain separate. | [Elliptic curves](domains/birch_swinnerton_dyer.md) |
| **Yang–Mills existence and mass gap** | **Unsolved** | Work on restricted settings and continuum constructions does not yet establish both parts of the complete four-dimensional problem. | [Yang–Mills research](domains/yang_mills.md) |
| **P versus NP** | **Unsolved** | Advances in computational complexity and related conjectures do not settle the full equality-or-separation question. | [Complexity research](domains/p_vs_np.md) |

[See Clay's official list of all seven problems](https://www.claymath.org/Millennium%20Problems/).

## The Navier–Stokes announcement needs two distinct labels

The **research announcement** and the **prize authority's disposition** are related, but they are not interchangeable.

OpenAI's [8 September 2026 account](https://openai.com/index/navier-stokes-solution/) describes a solution using smooth external forcing: a fluid starts at rest, has finite energy and nevertheless develops a singularity after finite time. The paper and a formalized Lean proof are publicly linked from that announcement. OpenAI says the result satisfies the *breakdown* alternatives C and D of Clay's official mathematical statement. That differs from showing that every smooth, unforced fluid remains regular.

On [11 September 2026, Clay said](https://www.claymath.org/news/navier-stokes-announcement/) that the problem had *apparently been settled* and that assessment and credit would follow the prize rules. Its [Millennium Problems list](https://www.claymath.org/Millennium%20Problems/) still places Navier–Stokes under **Active problems**, not the Solved category.

**For public reporting, the accurate status is “announced resolution under evaluation,” not an unqualified “solved” or “unsolved.”** GCL has not independently certified the announced global proof.

GCL's [NS-CI-001 campaign](domains/navier_stokes.md) asks a narrower, separate question involving a critical time-integrability estimate for certain unforced weak solutions. It should **not** be reclassified as solved simply because the broader prize problem has an announced forced-flow counterexample.

## The November Riemann Hypothesis development

The [joint Lean FRO and Mathlib Initiative statement](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) confirms that the released proof matches Mathlib's vetted RiemannHypothesis statement and that the inert exported proof was accepted by several independently implemented checkers. This is external formal verification, not merely an announcement of Lean code. Clay's [current list](https://www.claymath.org/millennium-problems/) places RH under Active problems.

GCL's separate [arithmetic reconstruction](domains/rh_a26_audit_explained.md) studies the proof's human-readable mathematical mechanisms. Its open internal obligations do not negate the external verification. No GCL certification is implied.

## The December Birch and Swinnerton-Dyer developments

The [19 December source release](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/history.md#december-19-2026) claims the rank equality for all elliptic curves over the rationals. The [25 December release](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/history.md#december-25-2026) claims the strong formula for all abelian varieties over number fields. Sutherland reports [48 of 48 checks](https://math.mit.edu/~drew/openai-bsd/) for the first release and [88 of 88 checks](https://math.mit.edu/~drew/full-bsd/) for the second (nine of eleven challenges use author-supplied patches). These reports check specified formal declarations, not paper-wide mathematical correspondence.

Clay’s [23 December statement](https://www.claymath.org/news/millennium-prize-problems-update-2/) addresses the 19 December release and emphasizes rigorous mathematical understanding as part of evaluation. The [current official list](https://www.claymath.org/millennium-problems/) now places BSD among Active problems. This does not imply that the prize has been awarded, or that GCL's separate BSD investigation has closed. See the [mathematical development dossier](MATHEMATICAL_DEVELOPMENTS.md).

## Historical October results for Hodge and Riemann

On [6 October 2026](https://openai.com/index/sharing-ai-progress-in-mathematics/), OpenAI published a large collection of mathematics manuscripts, with formal Lean proofs for some results but not all. The [public repository](https://github.com/openai/math) itself cautions that some unformalized results may require corrections.

Two manuscripts are especially relevant here:

- **Riemann:** [*The Quasi-Riemann Hypothesis: A Zero-Free Half-Plane Re(s) > 7/8*](https://github.com/openai/math/blob/main/preprints/The-Quasi-Riemann-Hypothesis-September-30-2026/README.md). Even if its stated theorem is established, it is **not** the Riemann Hypothesis that all nontrivial zeros satisfy Re(s) = 1/2.
- **Hodge:** [*The rational Hodge conjecture for CM abelian varieties*](https://github.com/openai/math/blob/main/preprints/The-rational-Hodge-conjecture-for-CM-abelian-varieties-October-6-2026/README.md). Its claim applies to a significant but **restricted class** of varieties; it is not a solution of the general Hodge conjecture.

These are **reported mathematical advances with their own verification status**, not additional Clay prizes awarded or proofs of the unrestricted Millennium statements by those October manuscripts. The OpenAI release and subsequent independent mathematical review should be examined at the level of exact theorem statements before any stronger status is published.

## How GCL reports progress

A mathematical **claim**, a machine-checked **formal statement**, an independently reviewed **proof**, a prize body's **public classification** and the decision to **award a prize** are different facts. None should be substituted for another.

For example, a complete and accepted proof of a restricted case of Hodge might be a substantial advance without solving the general conjecture. Similarly, a computer verification of a zero-free region beyond 7/8 is not proof of the critical-line requirement of the Riemann Hypothesis.

The status table is dated **29 December 2026**. It is not a live feed; the [Clay Mathematics Institute](https://www.claymath.org/Millennium%20Problems/) remains authoritative for its own classifications. GCL's domain records separately govern what GCL has actually proved, checked or left unresolved.
