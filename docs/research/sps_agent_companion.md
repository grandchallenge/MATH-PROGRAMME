# Structural Proof-Seeking: research agent companion

<p class="page-deck">Transform the next mathematical obstruction into a tractable and verifiable investigation.</p>

**Status (8 December 2026):** methodological guidance supplementing the [canonical SPS method](structural_proof_seeking.md) and [human discovery guide](sps_discovery_guide.md). It does not add an approval stage, role, queue, mandatory return grammar, authority or computational budget. Use the existing repository and work-package contracts. The examples are classical pedagogical material, not claims of new mathematics.

## The working instruction

Discover the structure. Establish the law. Prove the consequence. Convey the understanding.

Act on a live authorized mathematical target, not on the task of producing a process description. Retrieve its exact statement, existing proof frontier, trusted source and counterexamples. Reuse evidence and established procedures. Identify the smallest consequential obstruction; prefer a new proved local fact, a falsified precise conjecture or an independently justified bridge to a broad inventory of possibilities. Select a method because it has a credible route to changing the frontier.

These prompts are instruments, not a sequential checklist. An agent may work directly if the proof is already within reach.

| Research operation | Agent question | Mathematical output |
| --- | --- | --- |
| Concept formation | What relation cannot presently be expressed economically? | Definition, nontrivial examples, discriminating counterexample, candidate law |
| Abduction | What independently attainable lemma would force the target? | Exact target and two implication directions, with remaining proof debt |
| Representation selection | What is obstructing the present representation? What would preserve the required witnesses and expose a simpler law? | Candidate map, fidelity and return obligations, resource comparison |
| Conjecture evolution | Is the counterexample to the target, an auxiliary claim, or the transfer? | Original claim, witness of failure, revised claim and proof status |
| Mechanism extraction | What part of the proof would survive changed data or domain? | Parametric law, hypotheses, proof, failure case and transfer test |
| Taste | Does this result resolve the actual obstruction or merely generate a valid statement? | Short reason for prioritization and a consequential next test |
| Comparative validation | What evidence would distinguish the method from ordinary reasoning? | Matched-access, matched-budget outcomes, independent checks and failures |

When an object resists simplification, consider both enrichment and information reduction. For an impossibility result, formulate the target-forced demand and independent capacity in the same model. For local-to-global work, seek joint compatibility, not isolated witnesses. For limits, state topology, uniformity and hypotheses; do not replace convergence with pointwise agreement. For computational claims, charge the full cost of building, accessing, manipulating and recovering a representation. If a cheaper direct route is found, use it.

## Test for transfer

Use the [square argument](structural_proof_seeking.md#why-do-odd-numbers-build-squares) to explain a new case. Ask what happens if a sequence starts at 5, rises to 9 and falls to 6.

- **Reconstruct.** The signed changes are 4 and −3. Their sum is 1. The final value is 6 because the starting value was 5.
- **Challenge.** Replacing changes with their magnitudes gives 7. That measures total variation, so it cannot generally recover the endpoint difference. Equality with the signed sum requires every increment to be nonnegative.
- **Transfer.** Sum successive differences along a path. Interior values cancel. Two paths between the same endpoints must therefore agree if the edge labels are differences of a single potential.
- **Identify the remaining proof.** To reverse that implication, choose a root in each connected component of an undirected graph with antisymmetric edge labels. Define each potential by a path sum from its root. Path independence makes this well defined. Appending one edge proves that the potential realizes its label.

An explanation that reproduces the square identity but loses the initial value or the sign has missed the mechanism. Revisit the representation and show exactly where the mistaken inference enters. This is a teaching exercise, with no change to admission or certification.

## A worked agent investigation

The human guide proves the circulation criterion for finite connected graphs with integer edge labels. Here is its discovery record in miniature, to be adapted in substance rather than copied as a return format.

- **Target:** find a single potential satisfying all edge differences.
- **Initial obstruction:** local equations always admit individual solutions, but a cyclic triangle with labels $1,1,1$ has sum $3$ instead of zero.
- **Candidate concept:** signed circulation of a closed walk.
- **Abductive bridge:** vanishing on fundamental cycles implies a simultaneous potential. Necessity follows from telescoping. Sufficiency still needs a construction.
- **Construction:** tree path sums yield the potential; each non-tree edge checks exactly one missing compatibility relation.
- **Boundary:** exact finite graph theorem over additive labels; not a general sheaf-descent theorem or a lower bound for arbitrary algorithms.
- **Transfer:** try ordered group products or another relative-measurement setting; prove the relevant altered contract. The cost model in the original theorem counts arithmetic operations, not arbitrary bit operations.

### Finite reproducibility fixture

The following standalone Python 3 code uses no external data, network or dependencies. It compares all triples of cyclic triangle edge labels in the set $\{-1,0,1\}$ with exhaustive potential search after fixing the first potential at zero. The other two coordinates must lie in the same set because the first and last edge constrain them directly. Consequently the finite brute-force comparator is complete on the specified domain.

```python
from itertools import product

labels = (-1, 0, 1)
cases = feasible = 0
for a, b, c in product(labels, repeat=3):
    direct = any(
        x == a and y - x == b and -y == c
        for x, y in product(labels, repeat=2)
    )
    law = a + b + c == 0
    assert direct == law, (a, b, c)
    if law:
        p = (0, a, a + b)
        assert (p[1] - p[0], p[2] - p[1], p[0] - p[2]) == (a, b, c)
    feasible += int(law)
    cases += 1
assert (cases, feasible) == (27, 7)
assert sum((1, 1, -2)) == 0  # separate positive example
assert sum((1, 1, 1)) != 0
print(f"cases={cases} feasible={feasible} infeasible={cases-feasible}")
```

Expected output: cases=27 feasible=7 infeasible=20. This fixture tests a finite domain, not the general theorem; the latter has its own proof in the human guide. The fixture provides a small exact replay and negative control, not a measure of research capability.

## Make mechanisms cumulative without new bureaucracy

A reusable mechanism is a mathematical contract, not an inspirational phrase. When actual work yields one, record it in the existing research note, source-normalized statement, or proof artifact. Link it from the ordinary result or handoff. Use current MATHFORGE, MATHSOLVE, MATHCERT and INTELLECT surfaces as appropriate rather than invent another registry.

A sufficient record describes the carrier and hypotheses; the obstruction and target; the new definition or transformation; the exact law and proof or evidence; the return direction; a failing example; and the cost and scope limits. Include exact source revisions and evidence identifiers when the mechanism depends on external or protected claims. Preserve the old failed conjecture as history. For a new target, identify the overlap and the new bridge before counting transfer as established. A protected copy or retrieval success is not a proof of applicability.

For the graph example the mechanism interface is additive edge data on a finite graph, vanishing fundamental circulations, and the output of a compatible vertex potential. The tree construction proves the return; the positive and negative triangles distinguish success from failure. The rank-factorization example in the human guide is a different mechanism: injectivity demand versus dimension ceiling. Do not collapse the two into a purported universal conservation theorem.

## Research proving grounds

Use eligible existing assignments only. These directions are illustrations of how to act, not newly opened work packages or permission to change a frozen protocol.

| Setting | Candidate next mathematical move | Excluded inference |
| --- | --- | --- |
| Erdős compendium | Derive a sharper local lemma from an actual failed conjecture or construction; test minimal counterexamples before expanding proof search | Finite enumeration alone proves the unrestricted conjecture |
| PNP-ABOVE / SCC | Derive simultaneous continuation obligations forced by the target; seek an independent compositional capacity law in a fixed model | A large representation or many separately revealable relationships gives a superpolynomial acquisition bound |
| Condensed mathematics | Identify the exact restriction, compatibility and descent conditions; use a small failure example to delimit the proposed bridge | A graph gluing analogy establishes descent in a different category |

The [Three tests of necessity](three_tests_of_necessity.md) offers source-bound research examples. Read the underlying protected mathematical source before reusing any result. Preserve conditional hypotheses and existing unresolved bridges. The RH-A26 example is a local conditional reconstruction, not certification of the headline claim.

## How efficacy could be established

This is a proposed comparative design, not an activated campaign or a result. First gain substantive experience within authorized existing research. Before a separately authorized comparison, freeze task statements, difficulty strata, time of source lock, held-out targets, model/version, tools, access to literature and prior work, token/compute/time budgets, randomization or matched seeds, scoring and adjudication criteria. Record deviations.

Use three arms where meaningful: direct mathematical reasoning with the same verification tools; existing SPS repertoire; SPS with explicit generative and mechanism-retrieval assistance. A formal search baseline is appropriate for a formalized subset, with statement equivalence and library access matched. Keep prior solution exposure and mechanism retrieval separate; held-out transfer tasks must not leak into mechanism acquisition. Count all failed runs, costs of retrieval and verification, and shared overhead. Do not select only solved instances. Use blinded outcome review where possible, with the owning domain responsible for applicable adjudication; do not manufacture independence.

Distinguish exact new proved results, validated partial advances at predeclared frontier obligations, counterexamples, correct reconstructions of known results, unresolved attempts and invalid claims. Report counts, time and cost to first accepted result, and held-out transfer success, with uncertainty and limitations. A reusable mechanism is counted as transferred only if an independently checked new instantiation or bridge is established. Compare paired outcomes rather than inventing a taste score. A positive toy fixture cannot establish superiority; a null or negative comparison can identify where simpler search is preferable.

The [Formal Conjectures benchmark](https://arxiv.org/abs/2605.13171) is a candidate resource, not a preselected cohort. Audit actual task statements, splits, source exposure and contamination before use. The scholarly references in the human guide motivate comparison and provide lineage; they are not evidence of GCL performance.

## Return to the existing workflow

MATHFORGE owns source normalization, MATHSOLVE investigates and constructs, MATHCERT retains certification jurisdiction, MATH-PROGRAMME coordinates and conveys, and INTELLECT provides broader infrastructure. Apply the [Substance-First Execution Discipline](../governance/SUBSTANCE_FIRST_EXECUTION_DISCIPLINE.md) and [Grand Challenge Pedagogy Standard](../GRAND_CHALLENGE_PEDAGOGY_STANDARD.md). Return the strongest justified result with exact identity, hypothesis and failure boundaries, a reproducible proof or computation where applicable, and the next action that could change the result.

Do not turn this document into another universal checklist, award authority from an agent's assertions, or mistake a protected merge for certification. A meaningful failure is an exact obstruction, not merely a failed tool call. Continue through recoverable mechanics; stop claim advancement where the real mathematical or governance boundary requires it.

The next action is to apply one of these instruments to the currently authorized live obstruction and return the resulting mathematical work, not to produce another methodology plan.
