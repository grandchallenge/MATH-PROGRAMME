# CMDG-CM4 — Free Solid Abelian Groups on Profinite Spaces

<p class="page-deck">If you know the weight of every clopen piece of a space, do you know the measure? And if you know how a map acts on the points of that space, can you extend it to all those measures?</p>

For a finite set, write down one integer per point. The weight of a subset is the sum of the integers on it. For an infinite profinite space the first question still has a short answer. The second requires a theorem. CM4 proves the required extension property for the integer measure objects themselves.

**First test.** Give three points weights $2,-3,1$. Merge the first two. Can you recover the three weights from the resulting pair? Section 4 explains why the information lost in one such observation matters.

The [derived comparison](dispatches/001-derived-solidity.md) asks what survives in higher degrees. The [roadmap](CM_ROADMAP.md) connects both results to the current research.

!!! info "Research surface authority"
    **Closed CM4 record:** [https://github.com/grandchallenge/MATH-PROGRAMME/issues/355](https://github.com/grandchallenge/MATH-PROGRAMME/issues/355)  
    **Protected mathematical claims** on this page are projections of protected repository records.  
    **Live external-review status** is tracked in [MATH-PROGRAMME #1222](https://github.com/grandchallenge/MATH-PROGRAMME/issues/1222).  
    **Live mathlib-upstream status** is tracked in [MATH-PROGRAMME #1223](https://github.com/grandchallenge/MATH-PROGRAMME/issues/1223).  
    If this page and an issue disagree about active work, the issue governs the active-work state. If either conflicts with a protected theorem receipt about an already-certified claim, the protected receipt governs the claim.

## For readers new to condensed mathematics

Begin with [*Condensed Mathematics for the Perplexed*](CONDENSED_MATHEMATICS_FOR_THE_PERPLEXED.md), a foundational introduction from convergent sequences and profinite probes through sheaf descent and solid abelian groups. This page then explains GCL's restricted CM4 theorem and its exact evidentiary status.

## For independent readers and contributors

- [Self-contained mathematical note](CMDG_CM4_MATHEMATICAL_NOTE.md): the exact statement, a finite model, the proof spine, and falsification-oriented review questions.
- [Independent reproducibility protocol](CMDG_CM4_REPRODUCIBILITY.md): immutable source hashes, pinned Lean/mathlib environment, executable verification, expected local evidence and failure gates.
- [Specialist review packet](CMDG-CM4-EXTERNAL-MATHEMATICAL-REVIEW.md) and [review issue #1222](https://github.com/grandchallenge/MATH-PROGRAMME/issues/1222).
- [Mathlib integration assessment](CMDG-CM4-MATHLIB-UPSTREAM-ASSESSMENT.md) and [upstream issue #1223](https://github.com/grandchallenge/MATH-PROGRAMME/issues/1223).

No external expert-review conclusion or upstream mathlib acceptance is implied by the existence of these materials.

## 1. Status

| Field | Current meaning |
| --- | --- |
| Result status | **Protected formal proof** |
| Strongest supported claim | For every profinite space $S$, the governed integer-coefficient free solid abelian group is solid at the module level. |
| Formal target | `CMDG.CondensedCM4.cm4Target_via_pointFunctional : CM4Target` |
| Support route | Formal proof in Lean. The finite example tests only the detection mechanism. |
| Foundations | Classical (F3). The terminal axiom audit lists `propext`, `Classical.choice` and `Quot.sound`. The proof uses an integral basis without an algorithm for computing it. |
| Certification state | Lean checked, reviewed within GCL and protected. External mathematical review is open under #1222. |
| P3 disposition | `PROTECTED_CLOSED_BY_UNDERIVED_BYPASS` |
| P4–P6 | Unproved source-route auxiliaries; nonblocking for the selected proof |
| Not claimed | Derived/complex source theorem, arbitrary-ring generalization, C06, CM5, graph/global CMDG completion |
| Live next move | External mathematical review and staged mathlib port; see #1222 and #1223 |

Protected terminal merge: `28aa80edc08833b9945380a848552cd5fb1da363`.

## 2. Plain object

Start with a profinite space $S$: a compact, Hausdorff, totally disconnected topological space, such as an inverse limit of finite sets.

Condensed mathematics provides a way to form a free condensed abelian group on $S$. Solid mathematics then asks for a stronger object, usually written informally as

$$
\mathbb Z[S]^{\square}.
$$

The CM4 target asks whether this free solid object is actually **solid** in the precise sense encoded by mathlib's `CondensedMod.IsSolid` predicate.

Write $F_T$ for the free condensed abelian group on a profinite space $T$ and $G_T$ for the integer measure object constructed from finite quotients. The map $\eta_T:F_T\to G_T$ sends each point to its unit mass. To prove that $G_S$ is solid, we must show that for every $T$ the following map is bijective in condensed abelian groups.

$$
\mathrm{Hom}(G_T,G_S)\longrightarrow\mathrm{Hom}(F_T,G_S),
\qquad u\longmapsto u\circ\eta_T.
$$

Surjectivity gives existence of an extension. Injectivity gives uniqueness. Calling the object free solid before proving this property can obscure how much work the name asks us to do.

## 3. Exact obstruction

For finite $T$, its point masses form a basis. A homomorphism is forced by its values on that basis. For infinite $T$, even an integer measure of total mass zero can lie outside the span of the point masses. The [convergent sequence example](CONDENSED_MATHEMATICS_FOR_THE_PERPLEXED.md#an-infinite-measure-that-is-not-a-finite-sum-of-points) exhibits one.

So the finite argument has a specific gap. Why should two condensed morphisms agreeing on every point mass agree on that measure as well?

## 4. Working model

[![The triples (2, −3, 1) and (0, −1, 1) both become (−1, 1) when the first two cells merge.](assets/cm/merge.png)](assets/cm/merge.png)

**Can you run the arrows backward?** Cover the left side. How much weight could you move from $b$ to $a$ without changing either number on the right?

The weights $2,-3,1$ give $-1,1$ after the merge. So do $0,-1,1$. The difference $2,-2,0$ is invisible on that quotient. The indicator of the first singleton detects it immediately.

For a profinite space, the parts of a finite clopen partition play the role of the singletons. Integrating the indicator of any part gives its weight. If the functional vanishes on all locally constant integer functions, every such weight vanishes. A compatible measure with all projections zero is zero.

**Why can we use a point here?** In the [introduction](CONDENSED_MATHEMATICS_FOR_THE_PERPLEXED.md), looking at points alone missed a whole family. Here a *single section of the measure object* over the one-point test already contains weights on **every** finite quotient of $S$. The argument above recovers that section. It does not establish that evaluation at one point detects arbitrary condensed morphisms.

The proof must still pass from sections to morphisms. It uses an integral basis of locally constant functions, reconstructs sections from finite Boolean data and proves that the resulting scalar test detects the relevant coefficient morphisms. The [mathematical note](CMDG_CM4_MATHEMATICAL_NOTE.md) separates this uniqueness argument from the construction of extensions.

## 5. Restricted claim

The protected result is deliberately narrow:

```lean
def CM4Target : Prop :=
  ∀ S : Profinite.{u},
    CondensedMod.IsSolid (ULift.{u + 1} ℤ)
      ((Condensed.profiniteSolid (ULift.{u + 1} ℤ)).obj S)
```

and

```lean
theorem cm4Target_via_pointFunctional : CM4Target
```

The `ULift` is the universe-correct form of the integer coefficient ring used by the fixture. The human mathematical content is the integer-coefficient profinite-solid solidity theorem.

## 6. Theorem-spine location

```text
Foundations / sheaves / sites
          │
         CM0  condensed contact
          │
         CM1  discrete–underlying adjunction       [protected closed]
          │
         CM2  Cartesian-closed condensed sets      [protected closed]
          │
         CM3  abelian / homological structure      [protected closed]
          │
         C05  solid definition boundary            [protected closed]
          │
         CM4  solid mathematics                    [protected closed: module-level ℤ]
          │
         CM5  Liquid-Tensor-class benchmark        [open frontier]
```

Inside CM4, the selected route is:

```text
finite Boolean / Nöbeling data
          ↓
Point-measure reconstruction
          ↓
kernel product functional
          ↓
functional faithfulness
          ↓
coefficient solidity
          ↓
profinite-solid solidity
          ↓
CM4 target
```

The historical source route remains represented separately:

```text
P5 ──→ P4 ──→ P6
       ↑       ↑
       └── P3 ┘

P3 is closed by the underived bypass.
P4–P6 remain unproved source auxiliaries, not requirements of the selected route.
```

## 7. Support route

The critical formal interfaces are:

- `measurePointProjection_zero_reflects`
- `measurePointFunctional_zero_reflects`
- `measurePointIntegralFunctional_zero_reflects`
- `weightedFiniteBooleanMeasureLimitLift_measurePoint_allTrue`
- `kernelProductFunctional_eq_zero_of_solidification_kernel`
- `coefficient_eq_zero_of_solidification_kernel`
- `coefficientMappingOutInjectivity_of_pointFunctional`
- `coefficientObject_isSolid_via_pointFunctional`
- `profiniteSolid_isSolid_via_pointFunctional`

The terminal theorem has axiom readback

```text
[propext, Classical.choice, Quot.sound]
```

and no `sorryAx`.

For a reviewer-oriented treatment, see [External Mathematical Review Packet](CMDG-CM4-EXTERNAL-MATHEMATICAL-REVIEW.md).

## 8. Debt audit and claim boundary

### Trust quartet

**What is proved?**  
The governed module-level integer-coefficient CM4 target.

**What is checked?**  
Lean replay, axiom readback, policy/conformance gates, exact-head independent review, protected merge, and terminal protected-main readback.

**What remains open?**  
The broader derived/complex source theorem, arbitrary-ring generalizations, C06, CM5, graph certification, and global CMDG completion.

**What requires external verification now?**  
Independent specialist assessment of the mathematical proof architecture and community review of a mathlib-native upstream port.

### Why P4–P6 still appear

They are not deleted because they encode genuine proof debt for the historical source route. They are marked `NONBLOCKING_SOURCE_AUXILIARY` because the selected underived proof no longer consumes them.

That distinction is part of the result, not administrative cleanup.

## 9. First executable step

There are now two live bounded actions.

1. **External mathematical review:** independently audit the Point-functional proof and return a disposition on [issue #1222](https://github.com/grandchallenge/MATH-PROGRAMME/issues/1222).
2. **Mathlib upstream port:** refactor the downstream proof into mathlib-native layers and track the staged port on [issue #1223](https://github.com/grandchallenge/MATH-PROGRAMME/issues/1223).

The detailed upstream assessment is [Mathlib Upstream Readiness Assessment](CMDG-CM4-MATHLIB-UPSTREAM-ASSESSMENT.md).

## Protected evidence

- Terminal CM4 readback: [repository record](https://github.com/grandchallenge/MATH-PROGRAMME/blob/main/governance/cmdg_condensed_cm4_terminal_readback_001.json)
- Terminal P3 closure: [repository record](https://github.com/grandchallenge/MATH-PROGRAMME/blob/main/governance/cmdg_condensed_cm4_p3_underived_closure_001.json)
- Terminal CM4 reconciliation: [repository record](https://github.com/grandchallenge/MATH-PROGRAMME/blob/main/governance/cmdg_condensed_cm4_underived_reconciliation_001.json)
- Primary proof source: [Point-functional bridge](https://github.com/grandchallenge/MATH-PROGRAMME/blob/main/fixtures/formal/CMDG-NAT-CONCORDANCE-001/CMDGCondensedCM4P3GPointFunctional.lean)
- Final wrapper: [CM4 target fixture](https://github.com/grandchallenge/MATH-PROGRAMME/blob/main/fixtures/formal/CMDG-NAT-CONCORDANCE-001/CMDGCondensedCM4Blocker.lean)
