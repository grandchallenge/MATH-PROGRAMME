---
hide:
  - navigation
---

# Auditing the 2026 Riemann Hypothesis claim: what the mathematics actually says

<p class="page-deck">Final qualified source-semantic assessment, principal mathematical reconstruction, and retained technical audit of the original proof.</p>

## Final assessment

**11 December 2026 · SEMANTICALLY_REVIEWED (qualified archival custody).** The [protected final dossier](https://github.com/grandchallenge/MATHFORGE/tree/b1505b9d6105001268e09a732c7f907bd4647296/docs/handoffs/RH_A26_FINAL_CLOSEOUT_2026_12_11) and [adjudication #735](https://github.com/grandchallenge/MATHFORGE/pull/735) consolidate source hashes, five exact theorem cards, external checker evidence, scoped local replay, six reconstruction notes and the limitations of the work. Final adversarial and referee passes examined the exact reviewed candidate. No consequential mathematical contradiction was identified in the principal interfaces. These are distinct logical passes of the authoring system, not an independent external certification.

| Evidence | Conclusion |
| --- | --- |
| Original source | Original PDF, 14 archive parts and recombined archive rehashed; identities match the external record. |
| Semantic concordance | Five declaration names and types match across the original and both rewrites. `Statements.lean` is byte-identical. Classical RH matches the protected Solve interface at source level; the Dirichlet statements include imprimitive characters. |
| External formal checks | [Original](https://math.mit.edu/~drew/grh/) and [rewrites](https://math.mit.edu/~drew/shortgrh/) pass the reported full comparators and use only the three standard axioms in the five headline theorems. |
| GCL scoped replay | Original Lemma K and joined target checked; local target kernel replay passed. The warning-associated artifact differences are classified, not explained by that classification; one known external LocModel discrepancy remains. |
| Reconstruction | Principal upper bound, determinant lower bound, filling, and analytic exclusion mechanisms reconstructed at theorem-input level using the pinned readable edition. |
| Limitations | Detailed geometry, theta and Hecke arithmetic, Selmer estimates and integral estimates remain supplied checked results. No full GCL headline replay. Original redistribution rights and write-once archive storage are unestablished; private custody and protected digest identity are distinct. |

The shorter mathematical route compares the very same family of independent forms on both sides of a covolume estimate. The dimension requirement is $n\ge(1-4/b^2)D$ before applying the lower bound. Its central inequality is $mR\le fa(\log b)^5$. The source makes $p=2$ split; the earlier explanation of strictly negative coupling valuation is valid only for inert $p>2$. The source-level prime and asymptotic estimates do not assume GRH. See [the consolidated mathematical explanation](rh_a26_why_the_proof_works.md).

This assessment is not MATHCERT certification, a new proof by GCL, or a change to RH-001's protected mathematical status. The earlier reconstruction below is preserved as a historical audit of the original source. Its unresolved original-route obligations are not silently discharged or represented as flaws in the submitted proof. The current qualified assessment is the conclusion of our mathematical and semantic review; operational publication and archive disposition are tracked in [#577](https://github.com/grandchallenge/MATHFORGE/issues/577).

!!! note "Historical research checkpoint · 27 November 2026"
    **Result:** independent conventional-mathematics reconstructions of *conditional* group-cohomology and local-Selmer transfer statements, with exact finite computational checks. The admitted evidence includes the denominator and conductor-change reconstruction and the new torsion-layer, counting and reciprocity reconstruction. The conditional character inequality `ML.vChar` has now been independently reconstructed, including the auxiliary-system construction, exact Bernoulli comparison, primitive ramification and exceptional vanishing. The finite-Galois character transport, aggregate good-prime bound and separate bad-prime Stickelberger estimate have also been reconstructed under their stated classical inputs. The composite-field degree restriction and combined conditional odd-prime bound are now reconstructed, as is their deterministic conversion to a downstream exponential budget under the required numerical hypotheses. The simultaneous-window selection has also been reconstructed conditional on the source's arithmetic tower estimates and Lemma K. The actual arithmetic tower descent, determinant centers and linear growth estimates have now also been reconstructed conditional on the generator bound and limiting Poitou–Tate identity. The finite-to-limit Poitou–Tate length identities have also been reconstructed under the stated finite-level classical hypotheses. The uniform arithmetic rank bound and quadratic transfer have now been reconstructed under the source's classical inputs, completing the conditional simultaneous-window spine through Lemma K. The parallel finite-module reduction behind Lemma K has been reconstructed under KBridge and the homology torsion input. The exact headline dependency has also been corrected: it uses the alternative finite class-counting route, whose conditional numerical assembly and final local contribution have now been reconstructed. The odd homology weight elimination and conditional rank argument have also been reconstructed, followed by the actual Hecke spectral contraction under its explicit classical arithmetic and measure-theoretic inputs. The Hecke detection theorem has also been reconstructed under the actual finite-generation and stability inputs, with a conventional split-extension proof of the affine vanishing. The compact-local evaluation bridge has now been reconstructed, joining the two conditional decay estimates on the same cycle evaluations. The source height and smooth partition of unity have now been conventionally reconstructed, with the dimension-independent height exponent one. The finite height-moment theorem is now conventionally reconstructed with the source's dimension threshold; the actual representing-form construction remains open. The counting and reciprocity arguments retain their stated classical-duality inputs.

    **Not established:** a new proof of the Riemann Hypothesis (RH) or Dirichlet Generalized Riemann Hypothesis (GRH); mathematical correctness of every definition in the submitted Lean source; complete independent Lean kernel replay; exact formal correspondence of all foundational hypotheses and downstream mathematical bridges; MATHCERT certification.

    **Evidence classes:** source audit, conventional conditional mathematical proof, exact finite verification, and regression tests. Repository merge, finite computations, and public exposition are **not** proof certification.

    **Authority:** [RH-001 live programme tracker](https://github.com/grandchallenge/MATH-PROGRAMME/issues/163) · [RH-A26 audit tracker](https://github.com/grandchallenge/MATHFORGE/issues/577) · [original claim verification guide](riemann_hypothesis_2026_lean_announcement.md) · [MATHFORGE protected audit PRs](#the-evidence-a-reader-can-open).

**Start here:** [The Riemann Hypothesis through arithmetic amplification](rh_a26_why_the_proof_works.md). A reader-first account of the submitted proof, from independent arithmetic information to the exclusion of zeros.

## Editorial standard and current boundary

The public guide and this audit serve different purposes. The guide follows mathematical dependency, with motivating examples before abstract constructions. The audit preserves the precise hypotheses, proofs, limitations, source identities and verification evidence.

**RH-A26 editorial standard (8 December 2026).** For future additions to the guide:

1. Begin with the question that necessitates a construction, then state its mathematical role.
2. Introduce definitions before use, and give the simplest illuminating exact example or counterexample. Clearly separate examples from proofs of the actual setting.
3. Explain what each material hypothesis prevents. Identify the key mechanism of the proof, not just the operations performed.
4. State the result with its scope, then connect it to the next mathematical obligation. Integrate it into the appropriate dependency chapter rather than append a chronological progress report.
5. Distinguish local normalization, independence, collective coverage and uniform estimates. Never replace a stronger requirement by a weaker illustrative one.
6. Keep source and admission receipts in the audit; link to precise derivations from the guide. Preserve deep links, mathematics, diagrams and claim boundaries when reorganizing.

Editorial review checks these requirements alongside mathematical rendering, terminology and scope. It does not replace specialist review or alter certification authority.

**Historical original-route reconstruction, 8 December 2026:** The conventional local coefficient, nonvanishing, Bessel packet and reproduced-space uniqueness chain is reconstructed in the specified large-gap setting. Arithmetic reduction, the folded seed, global Hilbert-space inclusion and exact orbital Gram expansion are reconstructed under their specified witnesses. The normalized identity contribution and absolute convergence of the remaining orbital series are established in the supplied Full/TypedRed setting. See [Forge #702](https://github.com/grandchallenge/MATHFORGE/pull/702), [#708](https://github.com/grandchallenge/MATHFORGE/pull/708), [#709](https://github.com/grandchallenge/MATHFORGE/pull/709), [#716](https://github.com/grandchallenge/MATHFORGE/pull/716) and [#718](https://github.com/grandchallenge/MATHFORGE/pull/718). The nonrelevant orbital vanishing is now reconstructed in [Forge #722](https://github.com/grandchallenge/MATHFORGE/pull/722). Uniform relevant remainder and family bounds, the outstanding arithmetic mass and moment comparisons, the genuine global family construction and complete simultaneous-window production remain open reconstruction obligations. FullExists is not established by the conditional orbital argument.

The original Lemma K dependency closure (27,910 modules), joined target and separate target kernel replay are documented in [Forge #661](https://github.com/grandchallenge/MATHFORGE/pull/661). This is target-level verification, not full RH/GRH kernel verification. The downstream headline dependency trace and bounded conventional reconstructions are distinct evidence classes. No independent certification of RH or Dirichlet GRH is claimed here. The earlier dated checkpoint is historical; the current assessment is at the top of this dossier.

## 1. The question

The Riemann Hypothesis concerns the hidden regularity of prime numbers. It asserts that every *nontrivial* zero of the analytically continued Riemann zeta function has real part one-half:

$$
\zeta(s)=0,\quad 0<\Re(s)<1
\quad\Longrightarrow\quad
\Re(s)=\frac12.
$$

In November 2026, an external submission by Alpöge and Claude claimed a formal Lean proof of RH and certain generalized statements. Our task is to establish **what the actual formal source says**, **which mathematical bridges can be reconstructed independently**, and **which evidence would warrant accepting the whole claim**. See the separate [source-critical announcement guide](riemann_hypothesis_2026_lean_announcement.md) for the submission, external replay reports, original sources, and historical context.

### Why anyone studies this question

Counting primes is easy for a small range: list the numbers, eliminate those that are not prime, and count what remains. Predicting the count across arbitrarily large ranges is much harder. The striking fact is that a smooth mathematical function predicts this irregular staircase remarkably well. RH would give strong control over the error in suitable prime-counting estimates.

![Linear complex-plane diagram of five known zeta zeros on the middle line of the critical strip](../assets/rh-a26-critical-line.svg)

*Figure A. What RH says.* The horizontal position of a zero is its real part. The five dots show known zeros; their vertical positions are calculated from known zero heights. RH says **every** nontrivial zero is on the middle line, including those beyond the plotted range. The figure does not show that there are no other zeros elsewhere.

![Prime counting staircase from 2 to 100 alongside the smooth Riemann R approximation](../assets/rh-a26-prime-count.svg)

*Figure B. Why the zeros matter.* The black staircase counts actual primes; it rises by one each time another prime appears. The blue curve is a smooth approximation called Riemann's prime-counting approximation, sampled at integer arguments. Their closeness illustrates the kind of regularity number theory seeks to explain. It does not prove an error bound or RH.

### How to read this investigation

The authors' claimed proof is not a calculation of more zeta zeros. It proceeds through a long sequence of arithmetic statements. Our investigation works backward from the final claim, identifying the statements it needs and testing whether their hypotheses really justify the next step. The mathematical tools introduced below are examples of that work.

The underlying problem is infinite. Testing many primes, evaluating many zeta zeros, or compiling many files can inform an investigation; none of those facts alone proves the intended mathematical statement.

**A useful distinction:** the arithmetic object called `Sha` in this source is a specifically defined kernel of first-cohomology restriction maps with selected local conditions. It must not silently be identified with every classical use of the notation “Tate–Shafarevich group”. Its meaning comes from the *definition in the source*.

## 2. The obstruction: a change of viewpoint can discard information

Much of the proposed argument replaces a difficult arithmetic object by another description in which its structure is easier to study. The first question is whether that replacement preserves the information one needs.

For example, let $C_3$ be a cyclic group of order three, acting trivially on the field $\mathbb F_3$. A first-cohomology class here is essentially an additive homomorphism from $C_3$ to $\mathbb F_3$. There are three:

$$
H^1(C_3,\mathbb F_3)\cong\mathbb F_3.
$$

But the trivial subgroup has no nonzero first-cohomology classes:

$$
H^1(\{1\},\mathbb F_3)=0.
$$

![Three cohomology classes 0, 1 and 2 all map to the single zero class under restriction](../assets/rh-a26-restriction.svg)

*Figure C. A concrete information-loss test.* Imagine three genuinely distinct answers to a mathematical question. After restricting the question to a smaller setting, all three answers look the same. In this exact example, the two nonzero classes become zero, and the zero class stays zero. The labels are literal class representatives; their placement is only for readability.

Why does the collapse occur? The subgroup index is three, and three is zero in the coefficient field. Averaging by dividing by three is impossible. We need to know when a proof's change of viewpoint preserves the distinctions that matter.

This is not a counterexample to RH. It is a precise counterexample to a *careless version of a technique* that the submitted proof must use correctly.

### A closer look: what is a cohomology class?

For this example, think of a group as a set of operations that can be composed, and a cocycle as a consistent rule recording how those operations change a quantity. Two such rules are treated as equivalent if they differ only by a change of reference value. A cohomology class records the distinction that survives those changes of reference. In the example above the action is trivial, so this reduces to the very concrete question of which additive values the generator may take.

### Worked example A · exact loss of information

The exact calculation enumerates all cyclic one-cocycles and their coboundaries:

| Group and coefficients | Action | Number of distinct $H^1$ classes | Meaning |
| --- | --- | ---: | --- |
| $C_3$ on $\mathbb F_3$ | trivial | 3 | index divisible by characteristic; information survives in the large group |
| $C_2$ on $\mathbb F_3$ | trivial | 1 | prime-to-index case; no nonzero class |
| $C_4$ on $\mathbb F_5$ | multiplication by 2 | 1 | nontrivial scalar action; cocycles are all coboundaries |
| $C_2$ on $\mathbb F_2$ | trivial | 2 | another excluded-index case |

For a generator acting by a scalar $a$ on $\mathbb F_p$, the calculation is entirely explicit:

$$
Z^1=\{z:(1+a+\cdots+a^{m-1})z=0\},
\qquad
B^1=\{(a-1)b:b\in\mathbb F_p\}.
$$

Here $a^m=1$ in $\mathbb F_p$. The first set contains possible cocycles; the second contains those representing the zero cohomology class. The quotient $Z^1/B^1$ is what the test computes.

## 3. A rule for when information is preserved

Let $U'$ be a normal subgroup of $U$ with finite index $m$. Suppose $m$ is invertible in the coefficient ring and the usual continuous cohomology hypotheses hold.

Then restriction identifies the first cohomology of $U$ with the invariant part, under $U/U'$, of the first cohomology of $U'$:

$$
H^1(U,M)\;\cong\;H^1(U',M)^{U/U'}.
$$

The reason is an averaging argument. When division by $m$ is available, the finite quotient's higher cohomology vanishes, making restriction reversible onto the invariant classes.

But arithmetic imposes **additional local tests**. At each prescribed local subgroup $D$, an allowed class must become zero after restricting to $U\cap D$. Denote the set of such classes by $S(U)$.

The same argument extends to these *local-kernel* classes:

$$
S(U)\;\cong\;S(U')^{U/U'}.
$$

Crucially, the local index

$$
[U\cap D:U'\cap D]
$$

divides $m$. The ability to divide by the global index therefore applies to every local comparison. Without that divisibility argument, the local conclusion would not follow from the global one.

**What we learned:** it is not enough for a transformation to preserve the ambient cohomology. It must preserve the exact restrictions that define the arithmetic object.

## 4. The second transformation: forgetting ramification without forgetting the mathematics

A Galois group encodes ways of permuting algebraic numbers while preserving the base field. Some of these symmetries are grouped into *inertia groups* associated with primes. At a prime, inertia records how a field extension is ramified.

To see how one can deliberately forget certain distinctions without losing a particular answer, start with six permutations of three objects. We can group them into two types: those that are even and those that are odd. Any function taking the same value on all permutations of each type can be described by only two values.

![Six permutations grouped by parity, each group mapped to its corresponding quotient class](../assets/rh-a26-quotient.svg)

*Figure D. A small model of a quotient.* The six permutations and their grouping into two cosets are exact; box sizes and arrow placement carry no mathematical scale. If a function cannot distinguish the three members of each group, the two-class description contains all the information that function uses. This is a finite analogy to the Galois quotient, not a picture of the actual infinite Galois group.

In the arithmetic argument we need more than an arbitrary function: we need a continuous cocycle, a function satisfying a special compatibility rule under composition. Fix a finite set of primes $S$. Let $G$ be the relevant absolute Galois group, and let $N$ be the **closed normal subgroup generated by all inertia groups outside $S$**. The quotient $G/N$ deliberately forgets those ramification symmetries. The point of the proof is to establish that the cocycle truly cannot distinguish elements within a coset, not to assume that the discarded information is irrelevant.

The source's `InfUnram` mechanism states that, if the coefficient representation already factors through $G/N$, a continuous class in $H^1(G,M)$ comes from the quotient exactly when it restricts to zero on all inertia groups outside $S$.

The central argument is short enough to understand:

1. Because the representation factors through $G/N$, elements of $N$ act trivially on the coefficients.
2. If a cocycle's class is zero on a specified inertia group, its restricted cocycle is a coboundary; here such a coboundary is literally zero because that inertia group acts trivially.
3. The cocycle-zero elements inside $N$ form a **closed normal subgroup**. They contain all the specified inertia groups, and thus contain the closed normal subgroup generated by them: all of $N$.
4. The cocycle is constant on cosets of $N$, so it descends to a continuous cocycle on $G/N$. Conversely, any inflated quotient cocycle vanishes on $N$.

This proves the mathematical descent principle **under its stated continuity, Hausdorffness, normal-closure, and representation hypotheses**. Removing those assumptions would change the statement.

The associated `shaInfl` comparison makes an additional step: local vanishing on one chosen decomposition group over a prime must represent the same condition at **all** places over that prime. This uses the standard Galois-theoretic transitivity of places and the conjugation behavior of cocycles. The original source contains explicit constructions for these comparisons.

### Worked example B · the local condition is not decorative

We tested local restriction kernels in exact finite cyclic groups, including both prime-to-index and excluded-index cases. The separate MATHFORGE fixture passed **7,448** prime-to-index comparisons and recorded **1,306** excluded-index failures.

A stronger noncommutative test used $G=S_3$, its normal subgroup $N=A_3$, and quotient $G/N=C_2$, with six possible local subgroups and finite-field coefficients. All **72** tested local-Selmer comparisons matched. In one nontrivial coefficient setting, dropping the inertia condition outside $S$ admitted **two additional cohomology classes** that could not have come from quotient inflation.

Separate exact programs perform the full noncommutative enumeration and representative cyclic local-kernel calculations. Neither bounded test replaces the general argument or independently checks the original Lean kernel.

## 5. Where these results belong in the submitted proof

These objects are not isolated puzzles. They form a *dependency structure* whose links need individual verification. The following map is a reading guide to the audit as recorded on this page, not the entire original proof or a measurement of percentage complete.

![Historical schematic audit map of the earlier Bernoulli valuation frontier](../assets/rh-a26-frontier.svg)

*Figure E. Earlier audit snapshot, 24 November 2026.* We have reconstructed rules for moving information between mathematical descriptions. The diagram records the earlier boundary; sections 8 and 9 explain the subsequent auxiliary-system and Bernoulli valuation advances. Section 10 records the subsequent complete conditional character inequality; source replay and downstream proof obligations remain open. The arrows give a reading order, not a complete theorem-dependency graph. Neither a successful transfer nor this map establishes RH.

For readers who want to see the precise source statements, the following table identifies the named components:

| Source component | Role | Current audit boundary |
| --- | --- | --- |
| `InfUnram` | Recover classes on the unramified quotient from specified inertia-vanishing conditions | Conditional mathematical argument independently reconstructed; full source replay open |
| `shaInfl` | Match quotient-local `Sha1` with full-group `ShaAbs` | Conditional mathematical argument reconstructed, assuming standard Galois place-transitivity foundations |
| `shaModel`, `shaLenEq` | Connect the original arithmetic `Sha` module and its Galois eigenspaces to the transported Selmer model | Genuine source-level constructions located and dependency-traced; exact implementation not independently verified |
| `eigV`, `selUnit` | Transfer eigenspace lengths across a finite-index subgroup under an invertibility condition | Abstract and local-kernel mechanisms independently reconstructed |
| `shaToShT` | Pass from uniformly bounded torsion layers to the full group | Independent mathematical proof under the source unit and ramification hypotheses |
| `ML.recip`, `ML.count` | Derive local cancellation and count by a finite valuation budget | Reconstructed using classical duality and the auxiliary-system contract; construction of the latter now independently reconstructed |
| `NuSysEx` | Construct the compatible auxiliary arithmetic system | Independently reconstructed using stated classical number-theoretic results |
| `zEval` | Connect the auxiliary sum to normalized generalized Bernoulli values | Exact valuation equality and both divisibilities reconstructed on the nonexceptional branch |
| `primRam`, `exc` | Establish primitive ramification and exceptional vanishing | Reconstructed using stated classical cyclotomic and local-field facts |
| **`ML.vChar`** | Relate generalized Bernoulli quantities to the lengths of these arithmetic eigenspaces | **Full conditional inequality reconstructed**; source `Rec` and the stated classical foundations retained |

The word **conditional** matters. In the source, the valuation theorem begins with a hypothesis `Rec → ...`. To obtain an unconditional consequence one must establish that hypothesis, discharge all other assumptions, and verify that the formal statements describe the claimed classical problem.

We have reconstructed important pieces of the *transfer machinery*. We have **not** turned a conditional source theorem into an unconditional RH proof.

## 6. Why Bernoulli numbers appear

Ordinary Bernoulli numbers arise in formulas linking sums of powers, special values of the zeta function, and other arithmetic identities. *Generalized* Bernoulli numbers incorporate a Dirichlet character: a multiplicative rule that assigns numbers to residue classes.

For conductor $N$, a character $\chi$, and positive integer $k$, the source uses a normalization of the form

$$
B_{k,\chi}
=N^{k-1}\sum_{a=1}^{N}
\chi(a)B_k\!\left(\frac aN\right),
$$

where $B_k(x)$ is the Bernoulli polynomial of order $k$. This is an **exact algebraic expression**, not an approximation to a zeta zero.

### Worked example C · exact Bernoulli arithmetic

The following examples use exact fractions rather than decimal approximations:

| Character and index | Generalized Bernoulli value | Sufficient denominator multiplier | Exact product |
| --- | ---: | ---: | ---: |
| Odd primitive character modulo $4$, $k=1$ | $-1/2$ | $8$ | $-4$ |
| Quadratic even character modulo $5$, $k=2$ | $4/5$ | $30$ | $24$ |

The source defines the conservative bound

$$
d(N,k)=N\prod_{p\le k+1,\;p\text{ prime}}p.
$$

The two computations demonstrate *how* a denominator multiplier can turn a rational generalized Bernoulli value into an integer. They do **not** establish the source's general integrality lemma, its valuation estimates at the prime $p$, or the desired inequality on genuine cohomology groups.

A divisibility measurement asks how many times a prime divides a number. For example, 24 is divisible by 2 three times, but 25 is not divisible by 2 at all. The source uses a more general version of this measurement, a valuation, and compares it with the length of an arithmetic module. That length measures its algebraic complexity in a precise sense; it is not the physical size of an object.

The character inequality `ML.vChar` requires a quantitative comparison between the divisibility of such arithmetic values and a cohomological length. The routine conductor reduction and denominator divisibility lemmas support this step, but they are not the step itself.

### What changes when we use a larger modulus?

A periodic arithmetic rule can be described using a longer period than it really needs. The shortest modulus supporting the character is its *conductor*. For example, a character with conductor 5 can also be represented modulo 10, by pulling back its values on invertible residues and assigning zero on the nonunits.

But there are two different calculations one might perform. The primitive Bernoulli value uses the original conductor. The ordinary generalized sum at the larger modulus includes the additional nonunit exclusions. They need not agree.

| Calculation | Exact value |
| --- | ---: |
| Primitive Bernoulli value at conductor 5, order 2 | 4/5 |
| Same primitive value represented at modulus 10 | 4/5 |
| Ordinary generalized sum at modulus 10 | 12/5 |
| Primitive value multiplied by the denominator bound at level 5 | 24 |
| Primitive value multiplied by the denominator bound at level 10 | 48 |

The last number doubles for a simple reason: the source's denominator multiplier doubles, while its primitive value stays fixed. Computing the ordinary sum instead would produce 144, an incorrect substitute for the quantity required by the proof.

Our independent reconstruction explains why the multiplier clears denominators in general, using the classical von Staudt–Clausen theorem for Bernoulli numbers. It also establishes the exact cost of raising the modulus: when the larger modulus is a multiple of the conductor, the scaled primitive quantity is multiplied by their ratio. At a prime not dividing that ratio, the divisibility measurement does not change.

For example, 24 and 48 are each divisible by 3 once. The extra factor of 2 makes no difference at prime 3. This is a precise way to prevent a change of mathematical description from silently increasing the arithmetic bound.

**Evidence:** the independent [arithmetic audit PR #604](https://github.com/grandchallenge/MATHFORGE/pull/604) records the argument and exact tests: 5,100 coefficient calculations, 192 conductor cases, and 576 nonzero valuation comparisons. The proof uses standard classical Bernoulli and finite-character results; the examples are supporting checks, not a proof of the cohomology inequality. The primitive-character estimate requires a genuine compatible auxiliary system and its connection to the Bernoulli value. The following section explains the independently reconstructed counting and reciprocity mechanisms.

## 7. How a bound on finite pieces controls the whole group

A torsion element is one that becomes zero when multiplied by some nonzero integer. In this investigation we work with successive powers of a prime, and more generally of a uniformizer in the coefficient ring. Each layer contains the elements killed at that level.

Imagine that a mathematical structure has an unknown size. Every part of it can eventually be captured in a growing sequence of layers. If **each layer has the same upper bound**, the whole structure must obey that bound. Otherwise we could choose finitely many elements witnessing a violation and find one layer containing all of them.

There is an important distinction: each layer being finite is not enough. The sequence of cyclic groups of orders $3,9,27,81,\ldots$ can be nested in an infinite group. Their lengths are $1,2,3,4,\ldots$; there is no common upper bound.

The original arithmetic proof has an extra difficulty. A cohomology class is represented by a cocycle, and the local restrictions must survive when we put it into a torsion layer. We reconstructed the required normalization: a certain invertible difference makes one representative unique; compactness then bounds its values, and the ramification hypotheses give a common bound on its local witnesses.

This proves the source's full-group transfer under its actual hypotheses. It does not assume in advance that the full group is finite.

### Counting by eliminating possibilities

The next argument compares two quantities: the length of the module of still-allowed cocycles and the divisibility of a number associated with an auxiliary arithmetic system. Each chosen auxiliary prime imposes another local test. If any nonzero cocycle remains, a carefully chosen prime detects one.

The proof measures its progress with an integer budget:

The remaining module length plus the divisibility measurement is at most the fixed budget. In symbols, $\ell(S_L)+j(L)\le J$.

Here $L$ is a list of auxiliary primes, $S_L$ is the module satisfying the resulting local tests, $j(L)$ is a divisibility measurement of an annihilator, and $J$ is a fixed upper bound. At every nonzero stage the next prime strictly increases $j$, while the length lost from $S_L$ is no greater than the increase in $j$. After finitely many steps there must be no nonzero cocycles left. Running that comparison backward bounds the starting length.

For an illustration, suppose $J=5$ and the starting divisibility measurement is 2. The remaining length can be at most 3. A step increasing the measurement by one can remove at most one unit of length. It cannot keep increasing beyond 5. These numbers illustrate the logic, not measured values of the actual arithmetic module.

**Why reciprocity is needed:** local data at distinct primes are not independent. The proof pairs two arithmetic cocycles, obtaining a degree-two class whose local contributions must cancel globally. If every contribution except one is zero, the remaining contribution is zero too. The local duality property then converts that vanishing into the product-zero relation needed in the counting step.

We independently reconstructed the pairing argument from the stated classical global and local duality properties, the auxiliary-prime selection using Chebotarev, and the counting inequality using the actual auxiliary-system contract. The construction of the compatible auxiliary system has since been independently reconstructed, as explained in the next section. The Bernoulli divisibility witnesses and exceptional case have since been reconstructed, as explained in sections 9 and 10.

The [technical audit PR #605](https://github.com/grandchallenge/MATHFORGE/pull/605) supplies the mathematical arguments and exact finite checks, with the imported theorems identified. Those checks exercise the algebra, not the global arithmetic duality theorem.

## 8. Building arithmetic objects that agree at different primes

The counting argument above needs a family of compatible arithmetic objects. We have now independently reconstructed its construction from classical number theory, rather than assuming the family exists.

The starting point is a *Jacobi sum*. To form one, assign a root of unity to every nonzero residue modulo a prime, using a rule that respects multiplication. Multiply the value at each residue by a suitable power of the value at its complement, then add these products over the residue field. The result is an exact algebraic number. Products and ratios of these sums have prime-ideal factorizations that can be controlled by integer arithmetic.

### A worked example of compatibility

A small calculation illustrates the arithmetic behind that control. Use level 3 and an auxiliary prime 7, giving the larger level 21. With the integer parameter 2, the source's exponent at a residue is the difference between two rounded-down fractions: twice the residue divided by the level, minus twice the opposite residue divided by the level.

At level 3, the residue 1 has exponent −1. At level 21, its invertible lifts are as follows.

| Residue at level 21 | Exponent |
| ---: | ---: |
| 1 | −1 |
| 4 | −1 |
| 10 | −1 |
| 13 | 1 |
| 16 | 1 |
| 19 | 1 |
| **Sum** | **0** |

The other lift, 7, is excluded because it is not invertible modulo 21. The six retained exponents cancel exactly. This is not a coincidence: the general floor-distribution identity says that their sum equals the difference of two level-3 exponents. Here both are −1 because 7 acts as 1 modulo 3. The calculation shows one small part of how a prime-ideal factorization at a larger level relates to the smaller one; it is not itself a construction of the entire auxiliary system.

### From exact arithmetic to the counting argument

The construction proceeds through three mathematical stages.

1. **Build the starting elements.** The Jacobi sums determine the needed prime-ideal factors. A classical ideal-class argument extends the construction from suitable split primes to the particular ideals required by the proof.
2. **Make the elements agree across levels.** The norm and congruence relations initially hold up to roots of unity, which are numbers whose positive integer powers equal 1. A carefully chosen transformation removes these factors, producing exact relations and leaving the arithmetic values that the proof needs.
3. **Extract compatible classes.** A derivative construction and an extraction of roots give the arithmetic cocycles used in the counting argument. We established the required vanishing away from the specified primes, the exact relation between consecutive levels, and the correct initial value.

The central achievement is not another finite computation. It is the conventional mathematical reconstruction of the auxiliary system for every admissible finite prime list, using stated classical cyclotomic, class-field and local-field theorems. Its transitions multiply by a unit, so the information used to detect a surviving cocycle is not lost.

The [technical audit PR #606](https://github.com/grandchallenge/MATHFORGE/pull/606) records the construction and the precise imported foundations. Supporting tests checked 49,560 exponent-distribution identities, 3,256 finite-field Jacobi reductions, and further derivative and character-sum identities. These are checks on the arithmetic ingredients, not a verification of the complete submitted formal proof.

The precise divisibility comparison with the generalized Bernoulli value has now been reconstructed, as explained in the next section. The character-ramification bridge and exceptional case have since been reconstructed. We have also not independently replayed the original Lean proof or verified the exact correspondence of all its foundational imports.

## 9. Connecting the auxiliary system to Bernoulli values

The previous sections explain how to construct a system of arithmetic objects and use it to bound the length of a cohomology group. One connection was still missing: the number governing that bound had to be related to the generalized Bernoulli value appearing in the submitted proof.

We have independently reconstructed that connection, under the original nonexceptional character hypothesis. The argument compares the auxiliary integer-weighted sum with a Bernoulli polynomial expression, retaining the denominator that is necessary to control the error.

### Why divisibility can be stable even when numbers differ

Suppose we are measuring divisibility by 3. The numbers 24 and 51 differ by 27. Both are divisible by 3 exactly once. Adding a multiple of 27 cannot change that first nonzero level of divisibility.

More generally, if two nonzero quantities agree to a precision exceeding the divisibility measurement of one of them, their measurements agree exactly. This is the decisive property of the prime-adic valuation. It replaces a familiar real-number error estimate with a different kind of precision: agreement modulo increasingly high powers of a prime.

### The genuine arithmetic comparison

The source uses a finite weighted sum at a modulus that grows by powers of a prime. Its weights approximate the prescribed character values at that precision. A Bernoulli polynomial expansion gives a congruence linking that sum to the normalized generalized Bernoulli value. The proof explicitly clears denominators before estimating the error.

The nonexceptional hypothesis supplies a multiplier that is invertible at the chosen prime. This ensures that the comparison does not silently erase the divisibility information. Once the modulus is large enough, the error lies beyond the first nonzero valuation of the target, so the auxiliary value and normalized Bernoulli value have exactly the same valuation.

For the quadratic character of conductor 5, the generalized Bernoulli value at order 2 is $4/5$, and the normalized value is $2/5$. At prime 3, the following exact integer sums occur:

| Auxiliary modulus | Integer-weighted sum | Divisibility by 3 |
| ---: | ---: | ---: |
| 15 | 8 | 0 |
| 45 | 8 | 0 |
| 135 | 8 | 0 |
| 405 | 8 | 0 |

These are finite representative sums, not explicit computations of absolute Galois automorphisms. The general proof establishes that the actual auxiliary value agrees with the representative sum at the required precision. Both have valuation zero at prime 3 in this example. The conservative denominator-cleared Bernoulli quantity is 24, with valuation one. The new argument accounts for that extra factor rather than treating it as an unknown loss.

A second example shows that the equality is not limited to units: for the quadratic character of conductor 8 at order 4, the normalized value is −11, with valuation one at prime 11. The high-precision finite representatives have that same valuation.

**The exceptional condition is necessary.** For the trivial character at order 2 and prime 3, the normalized value is $1/12$. Its valuation is negative, whereas the auxiliary sum is integral. The invertible multiplier required by the proof does not exist in this case. The nonexceptional comparison cannot be extended to it by the same argument.

The [technical audit PR #607](https://github.com/grandchallenge/MATHFORGE/pull/607) reconstructs both divisibility witnesses for every nonzero input and proves the exact valuation identity. It also identifies the precise precision threshold and the loss from the conservative denominator multiplier. The exact regression checked 18,261 pointwise identities, including 6,342 requiring the denominator, 173 level-change identities, 146 weighted congruences, 315 stable representative valuations and 528 divisibility comparisons. These are checks on the arithmetic, not a replacement for the general argument.

Section 10 explains the subsequent reconstruction of character ramification and exceptional vanishing, completing the conditional primitive estimate. The foundational correspondence and original Lean replay remain open.

## 10. Completing the character inequality: two routes to the bound

The last part of this arithmetic argument divides into two cases. We have now independently reconstructed both, using the stated classical arithmetic foundations, and assembled the full conditional character inequality.

In the ordinary case, a suitable arithmetic multiplier is invertible at the prime under consideration. The preceding auxiliary-system construction, counting argument and Bernoulli comparison then give a bound on the length of the cohomology group. A primitive character cannot discard a prime that actually divides its conductor: otherwise it would be describable at a smaller modulus. When its order is prime to the measuring prime, its nonidentity values differ from 1 by a unit. This supplies the precise ramification condition needed to transfer the bound to the full group.

In the exceptional case, the multiplier is not invertible. Instead of using that comparison anyway, the proof establishes that the cohomology group itself is zero.

### Why a rational power can resolve an exceptional case

Consider the rational number −8/125. Its prime exponents are 3 at the prime 2 and −3 at the prime 5, with zero at every other prime. Every exponent is divisible by 3, so the number is exactly the cube of −2/5.

This observation is general: if every prime exponent of a nonzero rational number is divisible by an odd prime, the rational number is a power of that order. The sign causes no additional obstruction for odd powers.

The exceptional-case proof translates a residual cohomology class into an algebraic root of a rational number. Its vanishing on inertia means that at each rational prime the root lies in an unramified local extension, where its normalized valuation is integral. Consequently the rational number has a prime exponent divisible by the chosen odd prime at every place. It must already have the required rational root.

The class therefore represents a coboundary, a change of reference rather than new arithmetic information. Normalization makes this coboundary zero. Repeating this reasoning through the torsion layers proves that the full locally constrained cohomology group vanishes.

### What has actually been established

| Branch | Result of the reconstruction |
| --- | --- |
| Nonexceptional | The cohomology length is bounded by the valuation of the generalized Bernoulli value divided by its order. |
| Exceptional | The entire relevant cohomology group vanishes. |
| Character represented at a larger modulus | The underlying Galois character is unchanged, and the source's denominator-cleared quantity is multiplied by the ratio of moduli. |

Combining these cases gives the exact conditional statement `ML.vChar` in the submitted source. The nonexceptional estimate is actually sharper than its conservative denominator-cleared bound. This sharper estimate must not be applied in the exceptional case, where the normalized Bernoulli value can have negative valuation.

The [technical reconstruction PR #608](https://github.com/grandchallenge/MATHFORGE/pull/608) records the primitive ramification proof, exceptional Kummer argument and assembled inequality. Supporting exact computations enumerate 490 characters at levels up to 40, check 348 primitive ramification kernels, 3,357 unramified kernels, 28 exceptional and 3,158 nonexceptional comparisons, and 3,750 signed rational-power examples. These are finite controls, not a computation of the full cohomology groups.

This is a substantive advance in understanding the submitted arithmetic argument, not a proof of RH. The inequality explicitly retains the source reciprocity hypothesis, which has been reconstructed from specified classical duality properties. The exact formal correspondence of those foundations, the subsequent use of the inequality in the larger proof and independent replay of the original Lean declarations remain to be established.

## 11. How separate character bounds become one shared arithmetic budget

The preceding character inequality bounds one part of a larger arithmetic object. To apply it to the number field itself, we must first separate the object into character components, and then bring their bounds back together. This is a change of mathematical viewpoint that needs the same care as the earlier restriction arguments.

The field's finite group of symmetries acts on the arithmetic cohomology group. Characters describe the possible scalar responses to those symmetries. At an odd prime that does not divide the field degree, the group order is invertible in the coefficient ring. Averaging with the character weights therefore gives projections onto separate components. Their sum is the identity, so no information is lost. Complex conjugation selects precisely half the characters of a CM field for either prescribed sign. The relevant sign here is determined by the order of the Bernoulli value; it is not always minus one.

The reconstructed character inequality controls each of these components. Their lengths can be added, with the precise correction for the coefficient ring's valuation normalization.

### One integer, many local bounds

There is a further simplification. The denominator-cleared Bernoulli values for the full selected character set are algebraic integers. Although individual values may be complex, the collection is preserved by algebraic conjugation. Their product is consequently a rational algebraic integer, hence an ordinary integer. It is nonzero by the previously reconstructed Bernoulli nonvanishing argument.

For example, take the field generated by a fifth root of unity, with Bernoulli order 3. Two character values contribute the following denominator-cleared numbers.

| Contribution | Exact value |
| --- | ---: |
| First character | 72 + 36i |
| Conjugate character | 72 − 36i |
| Product | 6480 |
| Prime factorization | 2⁴ × 3⁴ × 5 |

The prime factorization of 6480 bounds the total divisibility available across the selected characters. At prime 5, for example, the product contains just one factor of 5. The corresponding arithmetic length is therefore at most 1. At a good prime not dividing 6480, that length must be zero. These are consequences of the conditional theorem, not computations of the actual cohomology groups.

In general the product of all selected character contributions serves as a common budget. The sum of the local lengths weighted by the logarithms of their primes is bounded by the logarithm of the absolute value of that one integer. A classical bound on Bernoulli polynomials controls its ordinary size. We have reconstructed this argument with the exact constant in the submitted source and obtained a factor-of-two improvement by using the precise parity count.

The [technical reconstruction PR #609](https://github.com/grandchallenge/MATHFORGE/pull/609) records the field-action transport, the sign and coefficient-ring identifications, and the good-prime aggregate bound. Exact finite controls checked 1,056 projection products, 68 sign decompositions, 36 parity-selected integer products and 360 local valuation sums. The proof uses the stated classical Galois, local-field and reciprocity inputs.

**Why this does not finish the proof:** the projection argument requires division by the group order. It cannot be carried over automatically to primes dividing the field degree, or to the prime 2. The submitted proof has a separate bound for those cases, reconstructed in the following section.

## 12. Controlling the primes where character projections fail

At a prime dividing the field degree, the previous averaging argument cannot be used: the order of the symmetry group is no longer invertible. This is a mathematical obstruction, not merely a computational inconvenience. The submitted proof has a separate route that we have now independently reconstructed under its stated classical foundations.

The alternative is to construct an arithmetic annihilator. An annihilator is a scalar or operator that sends every element of a given module to zero. In this setting, its existence establishes a limit on the number of successive torsion layers that the module can possess.

### Depth and width

Imagine four successive layers of arithmetic information, of lengths 5, 4, 3 and 2. Each successive layer injects into the first. If we only know that the first has length at most 5 and that there are at most 4 layers, the total length is at most 20. The actual illustrative total is 14. The same reasoning works for the true arithmetic module without assuming its finiteness beforehand.

There are three steps in the genuine proof.

| Step | What it establishes |
| --- | --- |
| `killPow` | A single power of the prime annihilates the specified sign component; this bounds the number of layers. |
| `gen` | The first layer of the ambient cohomology group injects, through radical extraction, into a finite group controlled by units and the ideal class group of a cyclotomic extension. |
| `lenPow` | Every subsequent layer injects into the first, so the two bounds multiply. |

### Why a determinant replaces division by the group order

The proof starts with the classical Stickelberger annihilation theorem, which concerns ideal classes in cyclotomic fields. It transports the annihilation relation through the class field correspondence and compares the resulting finite-level expressions with a single prime-adically integral operator. The Bernoulli distribution and congruence identities make that operator independent of the level used in the approximation.

Complex conjugation pairs group elements. Imposing the prescribed sign identifies one member of each pair with either the other member or its negative. The resulting module has one basis element per pair, even when division by 2 or by the full group order is impossible.

Multiplication by the annihilating operator on this signed quotient has an integral matrix. Its determinant is a scalar that also annihilates the original sign component. Over the complex numbers, the determinant is a product of character evaluations involving ordinary generalized Bernoulli values, which are nonzero at the matching parity and order. Here the complex character calculation establishes nonvanishing and an upper bound on size; it does not assert a decomposition of the original arithmetic module at a bad prime.

The ordinary size of the determinant bounds how many factors of the measuring prime it can contain. Together with a finite-index correction and the first-layer estimate, this bounds the full cohomology length.

### The quantitative result

For a CM field of degree $d$ contained in a cyclotomic field of modulus $N$, the reconstructed annihilating-power estimate has constant 5, rather than the source proof's constant 30. The first-layer estimate retains the source constant 8. Multiplying gives a uniform constant 40 in the source's `StickBound` inequality, compared with 240 obtainable from the submitted intermediate estimates.

The improvement uses the exact half-rank of the signed determinant and a direct bound on the factorial and denominator factors. It is not an assertion that 40 is optimal. The proof requires the source's procyclic cyclotomic-image condition, which is automatic at odd primes; at prime 2 the additional condition must hold.

The [technical reconstruction PR #610](https://github.com/grandchallenge/MATHFORGE/pull/610) records the full conventional argument. Exact computational controls passed 1,212 twisted congruences, 1,572 distribution identities, 126 signed determinants, 180 bad-prime comparisons, 2,500 length bounds and 1,200 constant inequalities. These are finite checks, not a direct computation of the full arithmetic cohomology.

The classical Stickelberger theorem, Hilbert class field reciprocity, S-unit theorem, conductor-discriminant formula and Minkowski theorem are explicit inputs, as is compatibility of the source's arithmetic Galois data. Their exact formal correspondence and original Lean replay remain open. The following section checks which primes divide the composite-field degree and assembles both estimates.

## 13. Combining the two prime estimates without losing uniformity

We have now checked how the submitted proof combines its separate good-prime and bad-prime bounds. It matters which field is being measured. The composite field used by the proof is generally much smaller than the cyclotomic field in which it is represented.

### The extra field symmetries do not introduce odd bad primes

A number field's degree counts its independent coordinates over the rational numbers. For the abelian fields here, it also counts the distinct field automorphisms. The actual composite-field definition describes these automorphisms through four tests: a condition at a power of two, a condition inherited from the original abelian field, and two tests taking values plus or minus one.

The first test permits only a power-of-two number of distinct responses. The last two are binary. Only the original abelian field can supply an odd prime factor of the number of responses. The original responses are still all represented in the composite field, so its odd prime divisors are exactly those of the original degree. This follows from the genuine fixing-subgroup criterion, not an assumption that the four tests are independent.

| Exact example | Degree | Prime factorization |
| --- | ---: | --- |
| Original abelian field | 3 | 3 |
| Actual composite field | 48 | 2⁴ × 3 |
| Cyclotomic ambient field | 10,560 | 2⁶ × 3 × 5 × 11 |

In this example the starting modulus is 7, with the subgroup consisting of the residues 1 and −1. The auxiliary primes are 11 and 23, and the power-of-two modulus is 16. The actual bad-prime set contains only 3, not 5 or 11. The exact subgroup enumeration checks this example as well as overlapping moduli, where naive multiplication of the degrees would give the wrong answer.

### A shared budget for all odd primes and all required orders

Every odd prime belongs to exactly one of two categories. If it does not divide the field degree, the character argument of section 11 applies. If it does, the integral annihilator of section 12 applies. Both estimates first establish that the relevant length is finite.

We can therefore add their bounds, for any finite collection of odd primes and for all integer orders in the required range. The good-prime part is controlled by the size of a common integer for each order. The bad-prime part is controlled by the fixed finite list of odd divisors of the original field degree. The resulting bound is uniform even when the two auxiliary primes vary.

This is the exact mathematical role of the theorem named `thmBcFree_of` in the submitted source. It concerns only the sign component designated by the source as minus; the other sign component and the prime 2 need separate treatment.

The [technical reconstruction PR #612](https://github.com/grandchallenge/MATHFORGE/pull/612) gives the precise degree divisibility and the complete finite-set inequality with the original good-prime term and the previously reconstructed bad-prime constant 40. Exact controls checked 55 fixing-group cases, 57,216 unit actions, 5,460 Bernoulli size inequalities, 273 sums over orders and 360 polynomial domination inequalities.

### Why the bound has the right growth rate

The next part of the proof uses a scale parameter tending to infinity. It needs to show that its arithmetic error budget grows more slowly than an exponential threshold. Our reconstruction checks the relevant deterministic comparison, not the existence of the necessary window.

The field degree is no larger than its least cyclotomic modulus. Multiplying that modulus by the height cutoff and calling the product the scale, the combined odd-prime bound is at most a fixed constant times the fourth power of the scale. The constant depends on the original field's degree, not on the varying auxiliary primes.

The source's conductor and height assumptions bound the logarithm of that scale. This yields a controlled exponential bound for the minus contribution. If the separate other-sign and prime-2 estimates hold on the required interval, the three budgets together are eventually below the submitted threshold. The reason is that exponentials with strictly smaller powers of the same large variable are eventually dominated by the exponential with the larger power.

The exact inequalities and their assumptions are retained in the technical proof. We have not established the required simultaneous interval of validity by this calculation. Establishing a bound under its window assumptions and establishing that such a window exists are different mathematical tasks. The following section reconstructs the selection procedure under its precise arithmetic inputs.

## 14. Finding one interval where the arithmetic estimates agree

The submitted proof needs several bounds to hold simultaneously on a whole interval of scales. Establishing that each bound holds somewhere, or at a separate collection of scales, would not suffice. We have now reconstructed the interval-selection argument, conditional on its precise arithmetic inputs.

### Why there are exceptional orders

The source's arithmetic tower estimate describes a finite collection of centers in a prime-adic number field. An integer order can be unusually close to a center, making the usual length estimate ineffective. Here closeness means agreement modulo high powers of the prime, not closeness on the ordinary number line.

Among integers from 1 to a fixed cutoff, at most one can lie sufficiently close to any one center. Indeed, if two did, the difference between them would have to be divisible by a prime power larger than the entire integer range. The difference must then be zero. Consequently a bound on the number of centers gives a bound on the number of exceptional orders. This uses a strict distance threshold; replacing it with a non-strict one can invalidate the argument.

The source does not assume these exceptional orders are harmless. It supplies a second estimate, using a fixed-degree reference layer of the arithmetic tower. That estimate is effective when an exceptional order is sufficiently small relative to the current scale.

### Choosing the interval

At any scale, an exceptional order must either exceed the calculation's cutoff or be small enough for the second estimate. An order lying between those two thresholds is inconvenient. On taking logarithms, each inconvenient order forbids a definite interval of scales.

The submitted selection argument starts with the full logarithmic search range. If an exceptional threshold is too high to accommodate safely near the top of that range, the argument lowers the upper endpoint enough to exclude it, and removes that threshold from the remaining list. Each such reduction removes at least one threshold. With only finitely many thresholds, the process terminates, leaving an interval on which all the implications hold.

For illustration, use base-two logarithms and three exceptional orders: 2 raised to 80, 2 raised to 20, and 4. Let the maximum permitted order at scale $x$ be $x^2$, and let the second estimate apply to orders at most $x$.

| Step | Upper end of logarithmic search range |
| --- | ---: |
| Start | 128 |
| Exclude the first large exceptional order | 32 |
| Exclude the second large exceptional order | 8 |
| Retain the interval from 4 to 8 | 8 |

Returning to the ordinary scale gives the entire interval from 16 to 256. Throughout that interval the first two exceptional orders exceed the cutoff, and 4 is small enough for the alternative estimate. This is a worked example of the mechanism, not an exceptional set computed for one of the submitted proof's number fields.

The proof combines the exceptional sets for the prime 2 and all the specified auxiliary odd primes **before** choosing the interval. The size of their union is bounded by the sum of the individual size bounds. This is what makes the selection simultaneous.

### What this verifies, and what it does not

On the selected interval, every required order is either governed by the ordinary tower estimate or by the smaller-order estimate at a fixed reference layer. The latter uses the source's Lemma K, a quantitative bound on a second cohomology group. The exponents in the estimates are arranged so that summing over all required orders stays below the target exponential budget. We have reconstructed that quantitative comparison with the original constants.

The [technical reconstruction PR #613](https://github.com/grandchallenge/MATHFORGE/pull/613) verifies this interval and arithmetic-budget argument under the actual stated tower and Lemma K inputs. Exact finite controls checked 5,240 whole-interval implications, 10,944 strict-neighborhood cases and 259 logarithmic and exponent comparisons. These checks verify finite cases of the selection mechanism, not the existence of the source's arithmetic centers.

The remaining issue is precisely where those centers and their uniform number come from. The source uses the Ferrero–Washington theorem, arithmetic tower descent, a twisted linear operator and a separate argument controlling the two varying auxiliary primes. In particular, a rank bound for each fixed field does not automatically supply a bound uniform across a family of varying fields. The following section reconstructs the actual tower length estimates under their precise inputs; the varying-field rank passage and Lemma K require further independent scrutiny. The other-sign estimate remains separate.

This is the difference between verifying the selection procedure and verifying that the arithmetic supplies every input to that procedure. Both are needed for the larger proof.

## 15. Where the exceptional arithmetic centers come from

The preceding section explains how a finite list of exceptional orders permits the selection of a common interval. We have now reconstructed the mechanism that gives the list its finite size, subject to the precise generation and duality assumptions used by the submitted proof.

### One operator for an entire tower

A cyclotomic tower is a nested sequence of number fields obtained by adjoining roots of unity of successively higher prime-power orders. Rather than construct a new unrelated cohomology group at every level, the source identifies its locally constrained classes with certain invariant homomorphisms on the common cyclotomic kernel. The homomorphisms vanish on the required inertia groups and on the decomposition groups over the measuring prime.

Taking the dual transforms invariants into a quotient by the image of a linear operator minus the identity. The operator is twisted by the arithmetic order and raised to a power determined by the tower level. The dual action uses the inverse Galois generator; the change from the negative twist on the homomorphisms to the positive twist on their dual is essential. This verifies the actual locally constrained module, not an analogy based on a different vector space.

### Why there are only finitely many centers

Suppose the dual module is generated by a fixed number of elements. It need not be free: a matrix on a free module of that rank can lift the operator on the original module. Its determinant bounds the length of the original quotient.

The determinant factors into one factor for each eigenvalue, counted with multiplicity. As the arithmetic order changes, a factor can become very small in the prime-adic metric, and its valuation can become large. A compactness argument associates one prime-adic center with each factor, giving a distance bound that holds for every integer order. The center is a point of the prime-adic integers, even if the eigenvalue belongs to a larger field. It need not be an exact zero of the factor.

For a simple illustration, take prime 3 and a scalar operator whose twisted value at order $e$ is 4 raised to the power $e-2$. At level $m$, the operator-minus-identity is 4 raised to the power $(e-2)3^m$, minus 1. The center is the integer 2. Moving the order from 2 to another integer whose difference from 2 is divisible by a higher power of 3 increases the valuation, which increases the quotient length. At the exact center the illustrative quotient has infinite length; away from it the length is finite. This example is a scalar model of the calculation, not a computed number-field cohomology group.

The general proof does not assume that the module decomposes into independent eigenvectors. It uses the matrix only to obtain a determinant bound. The number of centers is therefore at most the number of generators, rather than the size of the tower.

### Growth between levels

Modulo the measuring prime, the cyclotomic generator acts unipotently: subtracting the identity produces a nilpotent operator. The source obtains this property from the continuous action on the actual discrete arithmetic characters. A sufficiently high prime power of the operator is then congruent to the identity modulo the square of the prime.

The geometric-sum factor linking consecutive tower levels has a quotient of length no greater than the number of generators. This proves the source's linear growth bound beyond its fixed reference level, even for modules with torsion. Thus the proof can treat ordinary orders using the determinant and treat exceptional orders by returning to a fixed-degree reference field.

The [technical reconstruction PR #614](https://github.com/grandchallenge/MATHFORGE/pull/614) establishes the descent, duality of invariant kernels and quotients, unipotence, growth and determinant-center arguments under the stated arithmetic inputs. Exact finite controls checked 3,300 valuation identities, 387 ball-intersection cases and 4,617 mixed-module quotient and determinant comparisons. The excluded prime-2 distance condition and a singular matrix lift were also tested.

### Remaining arithmetic dependencies

The number of generators must still be proved uniformly bounded for the actual family of varying base fields. A fixed-field rank bound alone is insufficient. The source uses the Ferrero–Washington theorem and additional ramification arguments for the varying fields.

In addition, the reference-layer comparison uses the limiting Poitou–Tate identity that equates the length of the first locally trivial cohomology group with the length of the corresponding locally trivial submodule of the second group. This identity implies the required inequality by submodule inclusion. The following section reconstructs its precise passage from finite-level duality and local finiteness to the source's limiting groups.

We have thus explained and reconstructed the mechanism that produces the centers and their two associated length bounds, conditional on the source's generator and limiting duality inputs. We have not assumed that those inputs follow automatically, or that the full simultaneous arithmetic window is already verified without them.

## 16. Why finite-level duality controls the full arithmetic groups

The tower argument requires a comparison between two different cohomology groups. One has prime-adic integral coefficients; the other has torsion coefficients. Poitou–Tate duality, one of the classical inputs in the submitted proof, supplies a comparison for finite coefficients. The source must show that this comparison survives when the coefficient precision grows without bound.

We have now reconstructed that passage under the precise finite-level duality and finiteness hypotheses.

### Two ways of increasing precision

The integral coefficients are reduced modulo successively larger powers of the measuring prime. The complementary torsion coefficients are included in successively larger torsion groups. These operations run in opposite directions. The source's cyclotomic twists are also complementary: the integral twist has order $e+1$, while the torsion twist has order $-e$.

Finite-level duality gives equality of the sizes of the two locally trivial groups. The argument does not simply take a limit of those equalities. It must first ensure that the groups being counted are genuine approximations of the intended full groups.

On the integral side, a cocycle can be lifted to higher precision because the relevant third cohomology group with residual coefficients vanishes. Conversely, a cocycle that is a coboundary at every finite precision is a genuine integral coboundary: the finite first cohomology groups allow compatible choices of primitives. Together these results identify the finite reductions of the full second cohomology group and establish finite generation.

### A trap in comparing kernels

Even when every finite reduction is correct, taking a kernel need not commute with reduction.

Consider multiplication by 3 on the 3-adic integers. Its integral kernel is zero. But modulo 9, the residues 0, 3 and 6 all map to zero. Modulo 27, the residues 0, 9 and 18 all map to zero. The finite kernels are nontrivial at every precision, although none of these nonzero residues gives a genuine nonzero element of the integral kernel.

| Precision | Kernel of multiplication by 3 |
| --- | --- |
| Modulo 9 | 0, 3, 6 |
| Modulo 27 | 0, 9, 18 |
| Integral 3-adic coefficients | Only 0 |

The source therefore checks a specific compatibility condition for its actual localization map. At nonzero arithmetic order, the local second cohomology groups have finite length and are annihilated by one sufficiently large prime power. Beyond that precision, the condition holds. At order zero, a different argument uses the finite-level cokernel sizes to establish that the integral cokernel is torsion-free. This also establishes the required compatibility. The zero-order case cannot simply be inferred from the nonzero case.

On the torsion side, each actual locally trivial class has a cocycle and finitely many local coboundary witnesses. They all lie in some finite torsion layer. The source also proves that, at sufficiently large precision, distinct finite-level classes cannot become identified merely by enlarging the coefficient module.

### The resulting length identity

The two finite counts now describe the right objects. On one side, the finite quotients of the integral locally trivial group recover its length. On the other, an increasing sequence of finite subgroups exhausts the torsion locally trivial group. Taking the supremum of the lengths gives the equality required by the source, including the possibility that both lengths are infinite.

This verifies the conditional limiting identity named `PTShaAt`, together with the local second-cohomology length identity and the global localization cokernel identity. The locally trivial second cohomology group is a submodule of the entire second cohomology group. Its length therefore supplies the inequality needed in the reference-layer argument of section 15.

The [technical reconstruction PR #615](https://github.com/grandchallenge/MATHFORGE/pull/615) records the full continuous-cochain and module argument. Exact controls checked 828 kernel and cokernel comparisons, 591 stabilized cases, 135 cases where spurious finite kernels occur, 7,110 complementary-twist and coefficient-inclusion identities and 144 zero-twist cardinal-growth comparisons. The finite controls illustrate the algebra; they do not compute the cohomology of an actual number field.

The classical finite-level Poitou–Tate theorem, local finiteness, local Tate duality and the identification of the source decomposition groups with local Galois groups remain explicit inputs. This is a length argument, not a new construction of compatible limiting perfect pairings. Original formal correspondence and Lean replay remain separate obligations.

The following section reconstructs the uniform bound on the number of generators for the actual family of base fields.

## 17. Why the arithmetic rank stays bounded as the auxiliary primes vary

The earlier tower argument produces at most one exceptional center per generator of an arithmetic module. This gives a useful common interval only if the number of generators is bounded independently of the auxiliary primes.

The classical Ferrero–Washington input supplies a uniform bound for the class-group ranks along the cyclotomic tower of a fixed abelian field. It does not, simply by being applied to different fields, give a bound uniform over those fields. The submitted proof handles this distinction explicitly.

### Start with one fixed field

Begin with the original abelian field, of degree $D$, and adjoin a fourth root of unity. The field is fixed before choosing the auxiliary primes. The finite class-group rank bound gives an upper bound $g$ for the number of independent binary characters of the infinite cyclotomic kernel that are unramified everywhere.

Why does the passage to the infinite kernel preserve the bound? A continuous character into a finite group extends to some sufficiently deep finite cyclotomic level. Compactness and the finite number of relevant local conjugacy families ensure the required inertia conditions are preserved. Any finite collection of such characters appears together at a sufficiently deep level. If there were more independent characters than the finite-level bound allows, that would contradict the bound at that level.

### Let the two primes introduce controlled ramification

The auxiliary primes are required to be congruent to 3 modulo 8 and 7 modulo 16, respectively. These are not arbitrary choices. In the cyclotomic tower at prime 2, their Frobenius actions have tightly controlled indices. The congruences imply that the square of the first prime differs from 1 by exactly three factors of 2; the square of the second differs from 1 by exactly four factors of 2.

The resulting bounds on the numbers of orbits of places are $2D$ and $4D$. At an odd prime, a binary character on inertia is determined by at most one tame-generator value. Wild inertia cannot supply an additional binary character, since its finite quotients have odd prime-power order. Therefore allowing ramification at the first prime can add at most $2D$ independent binary parameters, and the second at most $4D$.

The calculation is carried out on the same fixed subgroup before adjoining the quadratic fields.

| Step | Upper bound on binary character dimension |
| --- | ---: |
| Fixed-field bound | g |
| Permit ramification at the first prime | g + 2D |
| Permit ramification at the second prime | g + 6D |
| First quadratic extension | 2(g + 6D) |
| Second quadratic extension | 4(g + 6D) |

### Why a quadratic extension can at most double the bound

At prime 2, one cannot split a vector space into plus and minus components by dividing by 2. The source instead uses the operator formed by subtracting the identity from an involution. Its square is zero in characteristic two. The image of this operator lies in its kernel, so the dimension of the whole space is at most twice the dimension of the invariant subspace.

One must also check which invariant characters extend across the quadratic extension. An invariant character extends exactly when it vanishes on the square of a coset representative outside the subgroup. That condition has codimension at most one; the binary character detecting the two cosets supplies the matching dimension in the larger group. Hence the invariant subspace is no larger than the old character space. This proves the doubling bound without using a false semisimplicity assumption.

The two extensions give exactly the source's generator bound, four times the sum of the fixed-field rank and six times the original field degree. The dual arithmetic module can be generated by that many elements because its first torsion layer has the corresponding dimension bound. The argument uses divisibility of the torsion coefficient group to extend coordinate maps and then dualizes. It does not assume the module is free.

### Transfer to the field the proof actually uses

The actual composite field differs from a layer over this constructed base by an extension of degree at most two: the cyclotomic fixing condition allows either plus one or minus one instead of just plus one. Restriction of the first locally trivial cohomology to the larger field can have a kernel at prime 2, but its length is at most one. The source therefore retains an explicit extra unit of length in the comparison. It does not pretend that restriction is injective.

The [technical reconstruction PR #619](https://github.com/grandchallenge/MATHFORGE/pull/619) verifies these arguments, preserving the source constants. Exact finite controls checked 456 dyadic Frobenius indices, 27 characteristic-two involutions, 35 character-extension cases and 20 composite-field index comparisons. These are controls for the algebraic and cyclotomic calculations, not computations of the actual infinite class-group towers.

Combined with the previous tower and interval arguments, this reconstructs the source's simultaneous-window theorem under its stated finite-level duality, local finiteness, Ferrero–Washington and Lemma K inputs. The classical tame-inertia, local-place and class-field identifications remain explicit. The following sections distinguish the parallel reduction from the active class-counting route and reconstruct their conditional quantitative estimates; the active counting and homology inputs, opposite-sign and joint height/count arguments remain open.

## 18. How Lemma K compares cohomology with arithmetic group homology

The common-window argument requires a quantitative bound on the entire second Galois cohomology group, not just its locally trivial subgroup. The source calls this Lemma K. There are two routes in the source. One uses a comparison module with a direct map into arithmetic group homology. The route actually invoked by the headline proof instead counts finite cyclotomic-layer classes through homology evaluations and then uses Poitou–Tate duality to control the whole group.

The parallel comparison route has three separate tasks: construct the comparison module, bound the amount of information lost by its maps, and bound the torsion of the arithmetic matrix group's homology. We have now reconstructed the middle task and the conversion of its estimate into the required exponential budget.

### Measuring information that is lost in the comparison

The source postulates, in its precise intermediate statement called KBridge, a finite prime-adic module with two maps. One is a surjection onto the second Galois cohomology group. The other takes values in arithmetic group homology after extending the coefficients to the prime-adic integers. The kernel of the second map must be annihilated by a specified prime power, with exponent $e(2e+5)$ for arithmetic order $e$.

Consider the image of that kernel in the cohomology group. Its depth is bounded by the annihilating power, and its width is bounded by the cohomology group modulo the prime. The quotient by this image is itself a quotient of the image in arithmetic group homology. Counting the two pieces proves that the cohomology size is no greater than the residual cohomology size raised to the prescribed exponent, multiplied by the size of the homology torsion.

Why only torsion? Every element in the image of a finite module has finite order. Extending coefficients to the prime-adic integers does not create finite-order elements from the torsion-free quotient of an abelian group. The finite image is therefore accounted for by the original torsion subgroup. This argument does not require the full arithmetic homology group to be finite.

For example, take the product of two cyclic groups of order 9 as the comparison and target modules, with the identity as the surjection. Reduce both coordinates modulo 3 for the homology map. The kernel is killed by 3, the residual group has 9 elements, and the homology image has 9 elements. The bound is exactly 81, the size of the target. In contrast, the zero map from a cyclic group of order 27 does not have a kernel killed by 3. Dropping the annihilation condition would incorrectly bound 27 by 3.

### Controlling the residual contribution

The previously reconstructed finite-level cohomology reduction and Poitou–Tate argument identify the residual group. The field contains the relevant roots of unity, so the residual cyclotomic action is trivial. Class-field reciprocity bounds the locally trivial residual characters by the class number; each prime above the measuring prime contributes at most one residual dimension. There are no more such places than the field degree.

The resulting bound on the residual cardinality is the class number multiplied by the measuring prime raised to the field degree. Classical ideal counting bounds the class number in terms of the discriminant, and the root-of-unity condition bounds the measuring prime by one more than the field degree. Combining these with the kernel estimate produces the exact source's quantitative reduction. We have also verified the source's subsequent elementary exponential comparison, retaining its constants.

### The parallel route and its limitation

The actual KBridge construction is not established by this calculation. Its contract includes the existence of a finite comparison module, which already implies finiteness of the target cohomology group. A rational K-theory comparison alone would not prove that contract. The source's K-theoretic inputs include plus construction, homological stability, finite generation, Borel rank, the Hurewicz map and Dwyer–Friedlander comparison. The exact supplying theorem and its prime-power kernel estimate require independent verification.

Both routes use the source's actual torsion bound for the homology of integral matrix groups. Its proof uses a geometric tuple complex, orbit and stabilizer estimates, and a homological torsion inequality. Those geometric and homological arguments have not yet been independently reconstructed.

The [technical reconstruction PR #620](https://github.com/grandchallenge/MATHFORGE/pull/620) records the exact conditional reduction and the numerical conversion. Finite controls checked 32,536 admissible module comparisons, rejected 44,252 cases failing the kernel condition, and checked 2,500 exponent inequalities. They are finite algebraic controls, not computations of the full number-field cohomology or arithmetic homology.

During this audit the authenticated source workstation was unavailable. Source access was recovered using a pinned public mirror whose declared archive digest matches the original intake; the exact file identities are recorded in the technical dossier. The full original archive was not independently rehashed during this recovery.

## 19. The route actually invoked by the headline proof

An important source distinction emerged when we traced the final theorem's exact dependency chain. The parallel comparison-module reduction in section 18 is a genuine mathematical argument, but it is not the supplying theorem used by the headline. The active route invokes the source's alternative class-counting construction, rather than assuming KBridge. We have corrected the dependency map accordingly.

### Counting over a growing cyclotomic layer

The active argument counts equivariant classes in a finite layer after adjoining roots of unity. The number of potential homology evaluations contains a factor growing with the order of those roots. A second inequality in the source contains exactly the same positive factor on the other side. Cancelling it leaves a bound that depends only on the reference field, the arithmetic order and two fixed-degree homology torsion groups, not on the level of the cyclotomic tower.

This cancellation has now been reconstructed under the source's exact finite counting hypotheses. It is an important distinction: it would be meaningless merely to bound the number of classes by something growing without limit as the layer grows. The required finite counting and detection constructions themselves remain to be verified.

### From locally trivial classes to the entire cohomology group

The limiting Poitou–Tate length identities in section 16 express the length of the second cohomology group in terms of the locally trivial first cohomology and the local contributions. The latter can be bounded explicitly. For each local field the cyclotomic image has index no greater than the number field degree. Raising one plus the square of the measuring prime to that index gives an element of the image. The exact prime-adic valuation of its arithmetic power minus one bounds the invariant torsion group.

This gives a uniform bound for the local contributions. Adding them to the conditional bound on the locally trivial classes proves the source's actual final step. In particular it does not assume finiteness of the whole group before obtaining a finite upper bound on its length.

The source next enlarges the field by a controlled cyclotomic extension. Its degree and discriminant inequalities permit the bound to be transferred back to the original field. We have reconstructed the numerical comparison, not yet the arithmetic construction of that extension. All original exponent choices have been retained.

### The remaining load-bearing inputs

The active route requires a rank estimate called BOdd: the rank of the image of an iterated difference operator on odd-degree arithmetic group homology is at most the number of complex places. This is a particular homology-image bound, not an assertion about the rank of the whole homology group. The finite class constructions, their detection by residue-field evaluations, their transfer to actual locally trivial cohomology, the cyclotomic extension and the shared geometric homology torsion bound also require independent scrutiny.

The [active-route technical reconstruction PR #621](https://github.com/grandchallenge/MATHFORGE/pull/621) records the corrected dependency chain and the conditional counting assembly and final local estimates. Exact controls checked 1,600 valuation identities, 2,500 descent/local/exponent cases, and 495 polynomial inequalities. No inference that an unresolved KBridge hypothesis invalidates the headline is warranted: the active path does not invoke it. The mathematical obligations of that active path remain open.

## 20. Selecting the odd homology information that matters

The active counting route needs to control the rank of a particular image of arithmetic group homology. It does not require a bound on the rank of the entire homology group. The submitted proof constructs the relevant image by a sequence of difference operations on block matrices.

### Separating different scaling behaviors

Consider two ways to place a matrix into a larger matrix group. The first pads the original matrix with an identity block. The second makes several identical copies on the diagonal. A homology measurement of weight $j$ is unchanged by the first operation and multiplied by the number of copies raised to power $j$ by the second.

The source subtracts an appropriately weighted padding operation from each replication operation. At the first step the weight-two measurement vanishes. At the second step the weight-three measurement vanishes. Continue until every weight from two through the homology degree has disappeared.

For a concrete example, use three copies and homology degree three. The first difference multiplies a measurement of weight $j$ by $3^j-9$, and the second multiplies it by $3^j-27$.

| Weight | First factor | Second factor | Combined factor |
| --- | ---: | ---: | ---: |
| 1 | -6 | -24 | 144 |
| 2 | 0 | -18 | 0 |
| 3 | 18 | 0 | 0 |

The weight-one contribution survives, while the other two vanish exactly. No diagonalization of the homology group is required. The source works with measurements and chain maps and preserves the integral homology class throughout the calculation.

### Why there is at most one weight-one measurement per complex place

At each complex place, invariant alternating forms are constructed from contractions of Hermitian matrices. Each cycle of a permutation in the contraction produces a trace of a matrix product. Replicating the matrices in identical blocks multiplies each trace by the number of copies; a pattern with several cycles therefore has a higher weight.

A one-cycle pattern uses just one complex place. Reversing the order of Hermitian matrices conjugates the complex trace. Alternation changes by the sign of the reversal permutation. In odd degree these two observations imply that either the real or the imaginary alternating trace vanishes. This leaves at most one canonical weight-one measurement for each complex place. It does not assert that every such measurement is nonzero or independent.

The reconstruction uses classical invariant tensor theory explicitly and checks the source's actual trace and block identities. The source's detailed invariant-form extension and integration arguments remain separate verification tasks.

### Why this is not yet a complete rank proof

The weight-one measurements must detect all the transformed homology that survives. If an undetected nonzero class remained, merely counting the available measurements would not bound the rank.

The source handles this by first passing to a sufficiently large matrix group in the homological stability range. If a transformed cycle is not a boundary, a real cocycle separates it from the boundaries. An analytic surjectivity theorem must then realize that cocycle's evaluations by an invariant differential form. The weight decomposition makes its higher-weight evaluations vanish on the transformed cycles. If its weight-one evaluations vanish as well, the form cannot detect the cycle, a contradiction.

This proves the rank bound conditional on the analytic detection theorem, the stated stabilization, and the invariant-form and evaluation inputs. The rank argument works even when the ambient integral homology has torsion; real coefficients detect its free rank, not its torsion size.

The analytic theorem is substantive. The submitted proof constructs smooth forms with controlled height growth, subtracts their invariant means, uses a Hecke spectral contraction with factor three fifths, and bounds cycle evaluations by the resulting decreasing norms. Another Hecke argument must show that such decreasing evaluations force the original evaluations to vanish. We have traced and reconstructed that conditional assembly, not yet its analytic premises.

The [technical reconstruction PR #622](https://github.com/grandchallenge/MATHFORGE/pull/622) records the exact active rank reduction and its remaining dependencies. Exact controls checked 648 weight factors, 33 block-contraction identities and 24 Hermitian trace-parity cases, with a negative control illustrating why detection is necessary.

The workstation connection and original source tree are restored. All fourteen publisher archive parts and the assembled archive match the recorded SHA-256 identities; the original manuscript also matches. All 64 recorded source blobs in technical PRs 620, 621 and 622 match the restored original archive bytes. The subsequent spectral contraction audit uses the restored original source directly. Original Lean kernel replay remains open; source-byte verification is not kernel verification.

## 21. Why the Hecke averages contract

The analytic detection step of the preceding section needs a quantitative statement about averaging a mean-zero function over arithmetic matrix transformations. The source proves this estimate by examining three related subgroups, rather than assuming a spectral gap for the entire arithmetic quotient.

### A finite geometry behind the averaging

Let the chosen prime element of the ring of integers have residue field of size at least 25. The three subgroups arise by conjugating the integral determinant-one matrix group by diagonal matrices with zero, one or two coordinates scaled by that prime. Their adjacent intersections become stabilizers of a line or a hyperplane after reduction modulo the prime.

The determinant-one group over the residue field can take any ordered pair of distinct lines to any other such pair. Consequently the stabilizer of one line has only two kinds of relative positions: the original line and every other line. The same property holds for hyperplanes.

For a mean-zero function constant on the cosets of such a stabilizer, its correlation with its translate has only two possible values. On the stabilizer it is the squared norm of the function. Outside it, the correlation is constant and nonpositive, because summing every translate gives zero. Averaging over a second subgroup therefore bounds the squared norm of the projected function by its original squared norm divided by a subgroup index.

The actual arithmetic subgroups have the required index at least 25: distinct residues give distinct cosets through elementary matrix transformations. Taking square roots gives the pairwise correlation bound of one fifth.

### From pairwise correlation to a uniform contraction

The proof represents functions invariant under the three pairwise intersections as three closed subspaces of a Hilbert space. Each orthogonal projection preserves the components invariant under its subgroup and discards the rest.

The sum of the three complementary projections is a positive operator. The pairwise correlation inequalities give it a uniform lower bound of three fifths on the orthogonal complement of the common invariant subspace. This implies that the correlation between two of the relevant intersection spaces is at most two fifths.

The common invariant subspace consists of constants. This is an arithmetic as well as an analytic statement: the first two conjugated subgroups generate all elementary transformations with coefficients in the ring obtained by inverting the prime. That ring is dense in the product of the complex embeddings. The density proof uses the growth of a number-field norm and Minkowski's convex body theorem; it does not assume the prime is large in every individual embedding. Invariance under the generated dense subgroup forces measurable functions to be constant almost everywhere.

A mean-zero function is perpendicular to the constants. Its Hecke average is an orthogonal projection between the relevant intersection spaces, once the integrals are moved to a common finite-index domain. Hence the two-fifths correlation bound is a two-fifths norm contraction. The source uses the slightly weaker three-fifths contraction in its subsequent argument. We have retained that choice.

| Step | Bound |
| --- | ---: |
| Residue-field index | At least 25 |
| Pairwise correlation | At most 1/5 |
| Combined projection norm | At most 2/5 |
| Norm bound used by the source | At most 3/5 |

The passage to the actual general linear Hecke average is also part of the verification. A determinant-unit diagonal matrix commutes with the scaling matrix, so every relevant general linear coset has a determinant-one representative. Normalizing the scaling matrix at each complex place by a scalar makes it determinant one without altering the value of a scalar-invariant function. This identifies the actual finite Hecke average with the projection just analyzed, preserving its mean-zero and square-integrability conditions.

The [technical reconstruction PR #623](https://github.com/grandchallenge/MATHFORGE/pull/623) records the finite-group correlation proof, arithmetic subgroup geometry, density, Hilbert-space inequality and measure-theoretic transfer. Exact controls include 381,045 distinct projective-plane pairs, 50 centered function tests, 5,139 Hilbert-space configurations satisfying the correlation hypotheses, 10,486 configurations excluded by those hypotheses, and 636 elementary-matrix comparisons. These test the algebraic mechanisms, not the spectrum of an actual infinite arithmetic quotient.

### What the contraction does not establish

Iterating the average makes the norm of a mean-zero function decay geometrically. It does not follow merely from that decay that its original cohomology class vanishes. The source requires another theorem, called SHecke, to establish that implication, and a compact-local evaluation bound, called SLoc, to relate the norm to cycle evaluations. These are the next distinct obligations. The form construction, height moments and homological stability also remain explicit.

## 22. Why a nonzero cohomology evaluation cannot decay too quickly

The preceding contraction acts on analytic functions. To turn it into a cohomology theorem, the source must establish that a nonzero cohomology evaluation cannot decay at that same rate. It does so by comparing Hecke averaging in two matrix groups, one embedded into the other by adding an identity block.

### The arithmetic significance of the affine block

The relevant cosets in the large group correspond to projective lines over a finite residue field. Some are contained in the coordinates of the smaller group. The rest have a nonzero coordinate in the added block.

For a coset of the latter kind, the source uses an inverse modulo the prime to construct a matrix that changes just one column. Its determinant is the inverse of the prime. Multiplication by the original Hecke scaling matrix then restores an integral matrix with unit determinant in the ring of integers. Conjugating a stabilized group element by this column-changing matrix gives an upper-triangular block matrix whose diagonal consists of the original group element and an identity block.

Why does the off-diagonal block not change real homology in the relevant degrees? The source selects a unit of the number field whose products of embedding moduli, up to the required degree, are never one. The logarithms of unit moduli form a lattice in a hyperplane. When the degree is less than the number of complex places, the excluded products correspond to finitely many proper hyperplanes, so a suitable unit exists.

The off-diagonal additive matrix group is a finite-rank free abelian group. Its positive-degree cohomology is generated by exterior products of linear characters. Multiplication by the chosen unit acts on those products with eigenvalues different from one. Yet the corresponding central element of the diagonal group must act trivially on the diagonal group's cohomology. This forces the off-diagonal contributions to vanish in the relevant degrees.

Our independent conventional reconstruction uses the classical cohomological spectral sequence for the split group extension. The source implements the same mechanism using an explicit filtered cochain argument; that implementation has not been independently replayed. The strict degree restriction is essential to the unit-selection argument, not a dispensable technicality.

### Preserving evaluations through the coset sum

An individual complementary coset need not preserve every cycle evaluation of the small group. The source proves preservation on cycles in its stabilizer. To pass to the entire small group, it constructs primitives on the stabilizers and transports them around each finite orbit. Summing the transported primitives gives an invariant primitive, so its coboundary evaluates to zero on all cycles.

Thus the sum over the complementary cosets preserves the original evaluation. The remaining cosets contribute exactly the smaller Hecke average. This establishes an identity on cycle evaluations, not a pointwise equality of the original cochain functions.

### The contradiction between two rates

Fix a finite set of cycles spanning the homology of the smaller matrix group. Their evaluations form a finite vector. The smaller Hecke average defines a linear correction on this vector, because a cocycle with zero evaluation on all cycles retains zero evaluations after Hecke averaging. Every linear operator on a finite-dimensional space has a finite norm bound.

Let $a$ be the ratio of the smaller Hecke coset count to the larger one, and let $M$ bound the small-group correction. For the vector $x_j$ of evaluations after $j$ Hecke iterations, the exact transfer identity gives

$$
x_{j+1}=(1-a)x_j+a y_j,
\qquad \|y_j\|\leq M\|x_j\|.
$$

The source increases the matrix dimension until the ratio is small enough that $a(1+M)\leq 1/5$. The reverse triangle inequality then gives

$$
\|x_{j+1}\|\geq \frac45\|x_j\|.
$$

In other words, a nonzero initial evaluation vector cannot decay faster than four fifths per iteration. If the analytic argument gives a bound of the form $C(3/5)^j$ for the same vector, the two bounds imply

$$
\|x_0\|\leq C(3/4)^j.
$$

As the number of iterations tends to infinity, the right-hand side tends to zero. The original evaluation vector must therefore vanish. Homological stability then transfers the conclusion to all cycles in the larger group.

The [technical reconstruction PR #624](https://github.com/grandchallenge/MATHFORGE/pull/624) establishes this detection argument conditional on the actual finite-generation and stability inputs. Exact controls checked 295 affine matrix cases and integral stabilizers, excluded 137 unsuitable pivots, verified 18 projective coset partitions and checked 1,381 admitted recurrence cases, with 12,083 cases excluded by the required hypotheses. These are finite controls, not a computation of the full arithmetic homology. The source's finite generation depends on its geometric tuple resolution and orbit and stabilizer estimates, which remain to be audited, as does its actual homological stability proof.

The remaining direct analytic bridge is SLoc: the bound that connects the integral norm of a form to its evaluation on an actual cycle. Without it, the two rates concern different quantities and cannot yet be combined. The height, smooth form and invariant mean constructions remain separate obligations.

## 23. How an integral norm controls evaluation on a cycle

The two decay rates established in the preceding sections concern different quantities. The analytic contraction bounds a bulk integral norm of a differential form. The cohomological detection theorem bounds the evolution of its evaluations on cycles. The source's SLoc theorem is the bridge between them.

A general square-integrable function can be arbitrarily large near a lower-dimensional surface while having a small integral norm. Therefore it would be invalid to bound a simplex integral simply by the bulk norm. The source avoids that error by averaging the simplices in a way that preserves their evaluation on a full cycle.

### Averaging without changing the cohomological information

Choose a small closed ball about the identity in the space of positive definite Hermitian matrices. It lies entirely in the positive cone and has finite positive volume. Independently sample one point from this ball for every vertex of a simplex, then apply the prescribed group transformation to each point.

These perturbed simplices need not have the same integral individually. The source instead forms an averaged cocycle. Deleting one vertex from a product probability distribution leaves exactly the required product distribution on the remaining vertices. Thus the alternating coboundary still vanishes after averaging. The bar-prism identity says that the evaluations of this averaged cocycle on a cycle are the same whether the basepoint flags select the original vertices or the randomly perturbed ones.

This is an exact equality of cycle evaluations, not an approximation that improves as the ball shrinks.

### Why averaging creates an ambient integral

A point in a simplex of degree $q$ is a convex combination of its $q+1$ vertices. At least one of its barycentric weights is at least $1/(q+1)$. Hold the other sampled vertices fixed and vary this particular vertex. The resulting affine transformation of the ambient vector space is invertible, with a Jacobian bounded away from zero independently of the point's barycentric coordinates.

For a real ambient dimension $d$ and an invertible vertex transformation $A_i$, the inverse Jacobian is bounded by

$$
|\det(\tau_i A_i)|^{-1}\leq (q+1)^d|\det A_i|^{-1}.
$$

This remains true at the boundary of the simplex, where some other weights may vanish. Integration over the remaining vertices and then over the simplex gives a uniform bound by an integral of the form norm over a compact region of the ambient space. The tangent-vector factors are bounded because all sampled vertices range over fixed compact sets.

For a simple illustration, the average of two independent uniform points in the unit interval has a triangular probability density on that interval, bounded by two. A fixed point can sample an arbitrarily narrow spike in a function, whereas integration against this bounded density is controlled by the function's ordinary integral. The submitted proof uses the higher-dimensional affine Jacobian argument, not an assumption that this one-dimensional example covers all forms.

### Moving the integral to the arithmetic fundamental domain

The source next thickens the compact region using a compact identity neighborhood in the determinant-one matrix group. Each point of the positive cone can be represented by an inverse matrix congruence of the identity. On a compact region the representing matrices and their determinant-normalized versions can be chosen with uniformly bounded entries.

The scalar-invariance condition ensures that determinant normalization does not change the moving-frame form. The moving frame converts the varying tangent-vector coordinates to a single vector space at the identity. Its norm controls the original form on the compact region, with a finite factor depending only on that region and the form degree. Changing variables and averaging over the compact identity neighborhood moves the integral to a compact subset of the determinant-one group. This uses both the left and right Haar invariance supplied by the source.

Finally, the embedded integral determinant-one group is discrete. Only finitely many of its elements can occur in the compact product of the chosen group region and its inverse. Consequently every point of the arithmetic fundamental domain can be counted only a bounded number of times when its translates are unfolded into that region. This bounds the compact-region integral by a finite multiple of the integral over the fundamental domain, even though the domain itself need not be compact.

Cauchy–Schwarz converts the final integral into the desired square-integral norm, using the finite volume of the domain. Summing over the finitely many simplices in the cycle yields

$$
|\langle\omega,z\rangle|
\leq C_z
\left(\int_D\|\mathrm{fr}\omega(x)\|^2\,d\mu(x)\right)^{1/2}.
$$

The constant depends on the cycle, the group and the domain, but not on the form. This independence is precisely what is needed for repeated Hecke averaging.

The [technical reconstruction PR #625](https://github.com/grandchallenge/MATHFORGE/pull/625) records the actual probability averaging, simplex Jacobian estimate, compact unfolding and lattice overlap argument. Exact finite controls checked 8,580 barycentric determinant comparisons, 10,000 mixed-flag cocycle identities, 2,880 overlap cases, 2,145 interval density bounds and 770 scalar-frame identities. These verify the finite mechanisms, not the full infinite-dimensional or number-field analytic theorem by computation.

### What this closes, and what remains

The two rates can now be applied to the same cycle evaluations, provided the form construction supplies the actual continuity, cocycle, invariance, square-integrability and zero-mean conditions. The Hecke contraction bounds the analytic norm by successive powers of three fifths. The local evaluation bound transfers that estimate to the cohomological evaluation vector. The conditional Hecke detection theorem gives the incompatible lower rate of four fifths for any nonzero initial vector.

This reconstructs the direct analytic bridge. It does not yet produce a representing form for an arbitrary group cocycle. The source must still construct its smooth partition of unity, control its height and height moments, produce the Whitney form, perform scalar averaging and construct the invariant mean form. The finite-generation geometry and homological stability inputs also remain open. Only after the exact supplying arguments have been verified can the whole analytic surjectivity theorem be regarded as reconstructed.

## 24. Constructing a smooth partition with controlled arithmetic growth

The preceding three analytic estimates now have to be applied to an actual differential form representing the cocycle that we started with. An arbitrary representative need not be square-integrable. The source addresses this by constructing a partition of unity whose derivatives grow at most as the first power of an arithmetic height. This growth control is a substantive part of the proof, not merely a technical choice of coordinates.

### A lattice can become thin in two different ways

At each infinite place, a positive definite Hermitian matrix specifies a quadratic metric on the embedded arithmetic lattice. Let $\lambda(h)$ denote its shortest nonzero squared lattice length. The source also considers the metric with blocks $(h_w^{-1})^T$, and writes its minimum as $\lambda_D(h)$.

The transpose is significant: the pairing in the arithmetic dual calculation is bilinear over the number field, rather than the usual real Euclidean pairing. The actual metric dual of the embedded integral lattice involves the trace pairing and the discriminant. Those factors must be retained when the source uses lattice transference.

The height is the reciprocal product of these two minima. Scaling all the original metric blocks by a common positive number multiplies the primal minimum by that number and divides the dual minimum by it. The product is unchanged.

For example, take a two-dimensional lattice metric with diagonal entries $t$ and $1/t$, with $t\geq 1$, over the Gaussian integers. Both squared minima are $1/t$, so the height is $t^2$. The determinant remains one throughout. Consequently the determinant alone would not detect this degeneration, whereas the height grows with it.

The original source proves that the height is positive, continuous, bounded below by a positive constant and invariant under integral changes of basis. Right translation by any matrix in a fixed compact set changes it by at most a fixed multiplicative factor. The conventional reconstruction uses the exact inverse and transpose actions and a lattice volume estimate; it does not differentiate the shortest-vector minimum, which need not be smooth.

### Replacing a discontinuous choice of shortest vector by a smooth minimum

The shortest squared length is continuous, but a particular shortest vector can change abruptly as the metric varies. The source avoids choosing such a vector globally.

For a scale $s>0$, sum a smooth cutoff of the ratios of all squared lattice lengths to $s$. The cutoff equals one below ratio one and zero at and above ratio four. Each sum is locally finite, because only finitely many lattice points can lie inside a bounded metric ball. It includes the zero vector, which ensures a positive denominator in subsequent constructions.

At scales $4^j$, form a smooth indicator $X_j$ that detects whether a nonzero vector has entered the cutoff region. If the shortest length lies between $4^m$ and $4^{m+1}$, only two consecutive scale differences contribute to the source's smooth minimum. It is exactly

$$
\nu(h)=4^mX_m(h)+4^{m+1}(1-X_m(h)).
$$

It therefore lies between one quarter and four times the true minimum. A lattice counting bound controls the number of vectors contributing when the metric is perturbed by a small relative amount. In particular, the smooth minimum changes by at most a constant times that relative perturbation times the smooth minimum itself. The number of active scales in this comparison is bounded independently of the degenerating metric.

Applied to the dual metric, this gives the source's smooth positive arithmetic-invariant function $\mu(h)$ comparable to the dual minimum.

### Moving every metric into a thick region

The source constructs a smooth map of positive metrics by starting with $\mu(h)h$ and adding positive semidefinite rank-one corrections built from the lattice vectors at geometric scales. At scale $s$, the correction is a weighted sum of outer products of the vectors $h_wv_w$, divided by the positive cutoff sum and by $s^2$.

Why does the correction prevent a short vector from remaining short? For a fixed nonzero integral vector $u$, choose a scale between four and sixteen times its squared length. The cutoff then includes both every sufficiently short vector $v$ and its translate $v+u$. Their real pairings with $u$ differ by the squared length of $u$. At least one of these pairings must be substantial.

For a concrete scalar example, if two numbers differ by 10, their squared values sum to at least 50. The smallest sum occurs at minus five and plus five. The source uses exactly this elementary inequality inside a lattice count and a normalized sum of squares. It supplies a positive lower bound on the primal minimum of the corrected metric, unless the initial scaled term already does so.

The dual lower bound requires another argument. Lattice transference gives a covering estimate: every point of the ambient metric space is close to an integral lattice vector, with squared error bounded by a constant divided by the dual minimum. The conventional reconstruction obtains this from shortest-vector projection and rounding, and then transports it through the trace pairing. The square of the discriminant enters the comparison of the two dual norms.

For a nonzero dual vector, consider a shortest integral vector with which it has nonzero arithmetic pairing. That pairing has modulus at least one at some infinite place, by the integer field norm. Transference bounds the required primal length. The source combines this lower pairing bound with a geometric sum bounding the rank-one corrections in the corresponding direction. Cauchy–Schwarz for the corrected metric then gives a positive lower bound on its dual minimum.

Thus the corrected metric has both minima bounded away from zero, with constants that may depend on the number field and the matrix dimension, but not on the original metric.

The source further proves that metrics satisfying both lower bounds have compact representatives modulo integral changes of basis. The covering estimate supplies a basis of short vectors over the number field. Their determinant norm is bounded by Hadamard's inequality and the lower bound on the primal minimum. There are only finitely many row lattices of that bounded index. In each representative basis, the metric entries are bounded above and the determinant estimate prevents an eigenvalue from tending to zero. This produces a compact set of representatives inside the positive cone, rather than merely a bounded set that could touch its boundary.

### Why the derivative exponent is exactly one

The retraction is arithmetic-equivariant and smooth. Its scale corrections also admit a relative perturbation estimate. A change of size $\delta$ in the input metric produces a change bounded, relative to the corrected metric, by

$$
C\delta\left(1+\frac{1}{\lambda(h)\lambda_D(h)}\right).
$$

This is the key growth estimate. The small-scale contributions are bounded by a geometric sum starting at a constant multiple of the primal minimum. Division by the initial positive scaled metric introduces the dual minimum. The ratio of the two smoothed dual minima before and after perturbation stays bounded, so the terms involving the change of the upper cutoff do not create an unbounded number of active scales.

The source normalizes the common positive scale by a product of determinants. This normalization is smooth, preserves the height and has a bounded relative perturbation constant. It then composes the normalization and retraction with a smooth compactly supported bump on the thick region. The bump is divided by a smooth positive normalization of the sum of its arithmetic translates. Every corrected metric has a representative in the thick region, so the sum of the translated partition functions is exactly one.

Discreteness gives both local finiteness of this sum and the stronger finite-overlap property of the supports required by the source. The partition is bounded, smooth and unchanged by common positive rescaling.

Finally, the relative metric perturbation estimate is differentiated along the actual moving-frame directions. The source obtains

$$
\|D\phi_{Q_x}\circ A_x\|\leq C_{L,N}h(x).
$$

The positive lower bound on height absorbs the additive one in the preceding estimate. The exponent of height is one for every positive matrix dimension. Only the constant depends on dimension. This quantifier is essential: choosing a different power after choosing the dimension would not supply the subsequent moment argument.

The [technical reconstruction PR #626](https://github.com/grandchallenge/MATHFORGE/pull/626) records the source height and partition constructions, with explicit classical lattice, trace, spectral and smooth bump inputs. The conventional argument uses some alternative estimates for the source's intermediate existential constants, while retaining its actual constructions, hypotheses and exponent. It is not original formal replay. Exact controls checked 270 height and distortion cases, 13,872 scale interpolation cases, 324 normalization comparisons, 10,440 primal pairing comparisons and 24 dual-bound controls. These tests check the component arithmetic, not the existence of a smooth arithmetic partition by computation.

### The remaining integrability obligation

A bound by the first power of height is not itself an integrability theorem. Even a finite-volume arithmetic domain can have infinite moments of an unbounded function. The next source theorem, SMom, must show that every fixed height moment becomes finite in all sufficiently large matrix dimensions. Its reduction cone, rational translates, actual Haar density and dimension-dependent tail exponents need verification. Only then can the representing-form construction use the height and partition estimates to obtain square-integrability.

## 25. Why every fixed height moment becomes finite in large dimension

The partition construction has a dimension-independent growth exponent. But the differential forms constructed from it may still grow as a power of height when their arithmetic geometry becomes thin. The next theorem, SMom, must prove that this growth is integrable. The source establishes a concrete sufficient threshold: for a nonnegative integer moment order $A$, every matrix dimension $N\geq A+2$ admits a finite-volume arithmetic fundamental domain with finite integral of the height power of order $A$.

### Reducing an unbounded geometry to diagonal coordinates

The source first makes a rational change of basis in the adelic group, which describes the number field at its infinite and finite places together. The reduced basis is built by choosing a rational row of least adelic height and applying the same construction to the remaining block. The minimum exists because a bounded-height family of rational lines has finitely many representatives up to rational scaling. This follows using the product formula, discreteness of rational vectors, and compact representatives of idele classes in a bounded positive interval of modules.

A two-row approximation supplies the crucial inequality between adjacent diagonal entries. The source uses a pigeonhole argument in the coefficient box of an integral basis: more candidate integral multiples than small subboxes force two multiples to have close fractional coordinates. Their difference gives a nonzero rational row of controlled norm. Applied to the last two rows of a triangular matrix, the approximation bounds their diagonal ratio because the last row was chosen to have minimal height.

The source reduces the remaining upper triangular entries into compact additive adele representatives, and the norm-one parts of the diagonal into compact idele representatives. These standard compactness inputs are explicit in the reconstruction. A finite cover by cosets of the open group of integral finite matrices then supplies a finite set of rational translates for the infinite-place geometry. Finally, the unit group modulo its powers of order $N$ is finite; using these residues converts the integral change of basis to one of determinant one.

The resulting reduction region consists of products

$$
x=c_j p D(s)k,
\qquad
D(s)=\mathrm{diag}(e^{s_1},\ldots,e^{s_N}),
$$

at each infinite place. Here $c_j$ ranges over a finite set of rational matrices normalized locally to determinant one, $p$ ranges over a compact triangular set, and $k$ is unitary of determinant one. The same real vector $s$ is used at all infinite places. Its coordinates sum to zero and satisfy $s_{i+1}\leq s_i+T$ for a fixed constant $T$. In particular, they may decrease arbitrarily, but their consecutive increases are bounded.

Define the total consecutive variation

$$
W(s)=\sum_{i=1}^{N-1}|s_i-s_{i+1}|.
$$

The height estimate follows from the triangular shape. For a nonzero rational column vector, its last nonzero coordinate survives multiplication by an invertible upper triangular matrix with the appropriate diagonal factor; for a lower triangular matrix use the first nonzero coordinate instead. The rational translates permit denominators to be cleared simultaneously across all embeddings. The integer norm of the resulting nonzero integral coordinate supplies a positive lower bound, independent of the vector.

Applied to the inverse matrix and its transpose, these observations bound the two squared minima below by constants times $e^{-2\max_i s_i}$ and $e^{2\min_i s_i}$ respectively. The height is their reciprocal product, so the source obtains

$$
h(x)\leq C_j e^{2W(s)}.
$$

The constants may depend on the rational translate, field and dimension, but not on the unbounded diagonal coordinates.

### Packing supplies the Haar-volume estimate

It is not enough to show that height grows at a known exponential rate. The proof must establish how much volume is available in the regions where it grows.

Define the sum of all pairwise ordered differences,

$$
\Phi(s)=\sum_{i<j}(s_i-s_j).
$$

The source partitions the diagonal coordinate region into integer unit boxes. Consider one such box $X_m$, with each coordinate between $m_i$ and $m_i+1$, and choose a point $s$ in its allowed diagonal parameters. At one complex place, form upper unitriangular Gaussian integer matrices by independently choosing the real and imaginary parts of each strict upper entry from the integers between zero and the ceiling of $e^{s_i-s_j}$ minus one. There are at least $e^{2\Phi(s)}$ distinct matrices.

Translate the reduction box by each of these matrices in that one factor of the ambient group. These need not be arithmetic lattice translations. Haar measure is invariant under *all* ambient left translations, which is exactly what this argument requires.

After multiplication by $D(-s)$, every translated box is contained in the same bounded matrix region. Indeed, the upper triangular entries cancel the potentially unbounded diagonal ratios, leaving only the bounded upward-step condition and the variation within the unit box.

The translates are not necessarily disjoint. However, if two overlap, their relative triangular matrix can be expressed using two compact triangular factors, a unitary matrix and two diagonal vectors from the same unit box. The unitary matrix must itself be triangular, hence diagonal. This removes the uncontrolled off-diagonal terms. The relative matrix therefore has uniformly bounded entries. Since these entries are Gaussian integers, there are only finitely many possibilities. Fixing any one translate containing a given point bounds the number of all the others uniformly.

Integrating the indicators of the translated boxes now gives the actual estimate

$$
\mu(X_m)\leq C e^{-2\Phi(s)}.
$$

Here the compact envelope has fixed finite Haar volume and the overlap multiplicity is bounded independently of the chosen diagonal box. No formula for Haar density in diagonal coordinates is assumed.

### Why dimension is the decisive parameter

For adjacent differences $d_i=s_i-s_{i+1}$, every difference $s_i-s_j$ is the sum of the intervening adjacent differences. The adjacent difference at index $i$ consequently appears in exactly $i(N-i)$ ordered pairs. Thus

$$
\Phi(s)=\sum_{i=1}^{N-1}i(N-i)d_i.
$$

In a decreasing sequence all $d_i$ are nonnegative, and the smallest coefficient is $N-1$. Therefore the total pairwise separation is at least $(N-1)$ times the consecutive variation. Allowing bounded upward steps changes this estimate only by a fixed additive amount. The source's actual summability argument yields constants $c$ and $\epsilon>0$ such that

$$
2A W(s)-2\Phi(s)\leq c-\epsilon\sum_i|s_i|
$$

whenever $A<N-1$.

The left side is the logarithm of the bound on the height power multiplied by the volume of its diagonal box. The right side decreases linearly with distance from the bounded region. Summing the box estimates reduces to a product of convergent two-sided geometric series. This proves finiteness of the moment.

For intuition, concentrate all the decreasing variation in the first gap and leave the other coordinates equal. Then $\Phi=(N-1)W$. At $A=N-1$ the two exponents exactly cancel. Below that value there is strict decay. This example identifies the boundary of the source's estimate, not a proof that the actual height moment diverges at equality.

The finite reduction cover transfers the estimate to the actual arithmetic fundamental domain, using invariance of height and left Haar measure. Taking moment order zero in the same argument establishes finite volume. The source does not need to assume finite volume in order to establish the moment theorem. The resulting domain also has right Haar invariance, as required by the preceding analytic arguments.

The [technical reconstruction PR #627](https://github.com/grandchallenge/MATHFORGE/pull/627) records the source's reduction, rational transport, triangular height estimates, Gaussian integer packing and geometric summation, with classical adelic, lattice and measure-theoretic inputs identified. Exact finite controls checked 37,320 cone and root-weight comparisons, 490 packing-count comparisons, 7,371 determinant normalization cases, 1,296 primal and dual coordinate cases and 728 threshold and endpoint comparisons. The packing-count tests use rational base-two scales; they check the integer counting mechanism, not numerical Haar volume. This is a conventional reconstruction, not original formal replay.

### What has become possible

The height and partition estimates now have the integrability theorem they need. For each fixed moment order, increasing the matrix dimension eventually makes the source's estimate summable. The next step is to construct the actual Whitney differential form from the original group cocycle, establish its closedness and exact cycle evaluation, and verify its precise height growth before using this integrability result. The later scalar averaging and invariant mean must still be reconstructed.

## 26. Turning an arithmetic cocycle into a differential form without losing its periods

The preceding height, partition and moment arguments become useful only if the analytical object represents the original arithmetic data. The source's theorem SWhit supplies that construction. It starts with an invariant homogeneous group cocycle of degree $p=k+1$, not necessarily alternating, and produces a smooth closed differential form of degree $p$. Its integrals on every arithmetic cycle equal the original cocycle evaluations.

### One operation at a time

Let $U$ be the open convex cone of positive definite Hermitian matrix tuples, and let $A(\gamma)$ denote the linear action of the integral matrix group on the ambient Hermitian space. From the source's partition function define

$$
\psi_\gamma(h)=\phi(A(\gamma^{-1})h).
$$

These functions sum to one. Moreover, around every point there is a single finite family containing all locally nonzero functions. This permits differentiation of their weighted sums.

For a group cochain $\beta$ with differential-form values, the source introduces the contraction

$$
(K\beta)(g_0,\ldots,g_{r-1})
=\sum_\gamma\psi_\gamma\beta(\gamma,g_0,\ldots,g_{r-1}).
$$

It inserts an extra group argument, weighted by the local partition, thereby lowering the group degree by one. The alternating deletion operator $\delta$ is the group coboundary. Applying it before and after the contraction gives

$$
\delta K+K\delta=1.
$$

The first deletion face removes the inserted argument and contributes the original cochain multiplied by the sum of the partition functions, which is one. Every other deletion face cancels against its counterpart in the other term.

Starting with the original cocycle $c$ as a constant differential form of degree zero, the source recursively defines

$$
\eta_0=c,\qquad \eta_{j+1}=dK\eta_j.
$$

Here $d$ is exterior differentiation. Each step exchanges one unit of group degree for one unit of differential-form degree. Invariance of the original cocycle is retained by reindexing the weighted sum. Closedness follows from the fact that applying the exterior derivative twice gives zero. The group cocycle condition also persists, because the exterior derivative commutes with the finite alternating group coboundary.

After $p$ steps the remaining group degree is zero. The cocycle condition in group degree zero says that the resulting differential form has the same value for every choice of its remaining group argument. Thus the source obtains an actual differential form on the cone, rather than a family indexed by an unresolved group label.

### Exact recovery on cycles: the signed comparison

Producing a closed form is not sufficient. We have to verify that it represents the arithmetic cocycle we began with.

For an ordered group tuple $(g_0,\ldots,g_p)$, the source evaluates the intermediate form of degree $j$ on the affine simplex whose last $j+1$ vertices are the corresponding orbit points of the identity metric. Call that integral $W_j$. In degree zero, integration is evaluation, so $W_0=c$. At the top degree, $W_p$ is the integral of the constructed differential form over the full orbit simplex.

The source also defines an auxiliary cochain $B_j$ by integrating $K\eta_j$ over the appropriate trailing simplex on one fewer group argument. The exact identity is

$$
\delta B_j=W_j+(-1)^{p-j-1}W_{j+1}.
$$

The early deletion faces contribute the group coboundary of the contracted form. The later faces contribute the oriented boundary of an affine simplex. Stokes' theorem turns their sum into the integral of its exterior derivative. The source proves the simplex Stokes identity using coordinate slices, the fundamental theorem of calculus, and alternating multilinearity on the face opposite the initial vertex. It works even when the simplex is degenerate.

Successively substituting the comparison identities gives an invariant cochain $b$ of degree $p-1$ and a sign $s\in\{1,-1\}$ with

$$
c=\delta b+sW_p.
$$

The sign recurrence in the source gives $s=(-1)^{p(p+1)/2}$. The reconstructed form is $\omega=s\eta_p$.

The extra term $\delta b$ is not claimed to vanish on every tuple. It vanishes when evaluated on a cycle: evaluation of a coboundary on a chain equals evaluation of the underlying cochain on the boundary of that chain. A cycle has zero boundary.

The source uses inhomogeneous group chains. Their ordered simplex vertices are the partial products starting at the identity. Deleting an internal vertex multiplies two adjacent group elements; deleting the first vertex corresponds to translating all the suffix vertices by the first group element. Invariance of $b$ supplies exactly the required first-face identity. This verifies the comparison even when the group is noncommutative.

Thus no arithmetic period is lost in the construction. This is an exact statement on every cycle, not an approximate reconstruction or a claim that individual simplex integrals are unchanged.

### Why an unbounded cocycle can still give controlled growth

The arithmetic group is infinite, and the original cocycle may take arbitrarily large values. A naive sum of all its values would not yield a useful analytical bound.

The source instead uses the stronger overlap property of the partition. Let $O$ be the finite set of relative group elements for which the closures of two translated supports can meet. At any point choose one active translate with label $\gamma_0$. Every other active label $\gamma$ has relative label $\gamma_0^{-1}\gamma$ in $O$. Consequently at most $|O|$ labels are active.

When every argument of the original cocycle is an active label, simultaneous translation by $\gamma_0^{-1}$ converts all the arguments into this one finite set. Invariance of the cocycle then bounds the relevant values uniformly. The cocycle itself does not have to be globally bounded.

Using closedness of the intermediate forms, the product rule reduces their recursive derivative to

$$
\eta_{j+1}
=\sum_\gamma d\psi_\gamma\wedge\eta_j(\gamma,\ldots).
$$

There are at most $|O|$ nonzero terms, and each wedge product with a one-form has at most $j+1$ alternating contributions. If every translated partition derivative in the chosen moving frame has norm at most $M$, induction bounds the norm of the intermediate form by $C_jM^j$, with $C_{j+1}=|O|(j+1)C_j$. One must use support closures here: the source excludes a derivative contribution only when the function is identically zero on a neighborhood, not merely because its value is zero at a point.

For the top form, independence of the last group argument allows it to be chosen among the active labels. The chain rule and arithmetic invariance of height then give the exact source estimate

$$
\|\mathrm{fr}\,\omega(x)\|\leq C h(x)^p.
$$

This is where the earlier partition estimate is consumed. The source's growth exponent for the partition is one, so the power in the resulting differential form depends only on its degree, not on the matrix dimension.

The form is also invariant under common-modulus scalar tuples: such a tuple acts on the positive cone by a common positive rescaling, and the partition is homogeneous under that rescaling. This is not yet invariance under independent changes of modulus at each infinite place.

### What the construction establishes, and what remains

Squaring the moving-frame norm requires a height moment of order $2p$. The preceding moment theorem supplies that integrability for $N\geq2p+2=2k+4$. Thus the source has constructed a smooth closed representative of the original arithmetic periods with the necessary square-integrability bound on the special-linear domain.

The [technical reconstruction PR #628](https://github.com/grandchallenge/MATHFORGE/pull/628) records the actual recursive construction, Stokes comparison, sign recurrence, exact evaluation on bar cycles and finite-overlap growth. The exact finite tests checked 2,174 descent faces, 680 top independence and equivariance cases, 592 nonalternating cocycle controls, 2,360 contraction identities and 7,464 noncommutative bar faces. The tests use affine finite partitions to check the algebraic mechanisms; they do not establish the arithmetic partition or replace the conventional proof. Standard smooth calculus and simplex integration are explicit inputs, and original formal replay remains outstanding.

The next source theorem, SCen, must extend the common-modulus invariance to arbitrary scalar tuples, preserving all arithmetic cycle evaluations and the growth bound. Only after that can the remaining invariant-form and mean constructions be used.

## 27. From arithmetic scalar invariance to continuous scalar invariance

The Whitney construction preserves the arithmetic cocycle but initially gives invariance only under scalar tuples having a common modulus. The source's spectral argument requires independent scalar moduli at every infinite place. Its theorem SCen supplies this stronger invariance without changing the original periods or increasing the power of height in the growth bound.

### The arithmetic units supply the missing directions

Let $t=(t_w)$ be a real vector indexed by the infinite places of the number field. Write $\mathrm{sc}(t)$ for the tuple of scalar matrices with entries $e^{t_w}$. The inverse-congruence action on the positive cone multiplies each metric block by $e^{-2t_w}$. For a general nonzero complex scalar, only its modulus matters; the phase cancels between the inverse and its conjugate transpose. Thus it suffices to establish invariance for all real logarithmic vectors $t$.

The common-modulus invariance already provides the entire line of constant logarithmic vectors. An integral unit $u$ gives another direction,

$$
v(u)_w=\log|w(u)|.
$$

The scalar matrix $uI$ is an integral invertible matrix, so arithmetic invariance implies invariance under this logarithmic translation. The product formula implies

$$
\sum_w m_w v(u)_w=0,
$$

where $m_w=1$ at a real place and $m_w=2$ at a complex place. Dirichlet's unit theorem supplies finitely many units whose logarithmic vectors span this weighted hyperplane. To see why that suffices, subtract from any logarithmic vector its weighted mean times the constant vector. The remainder belongs to the hyperplane. The constant line together with the unit directions therefore spans the full space.

For example, in the real quadratic field $\mathbb Q(\sqrt{2})$, the unit $1+\sqrt{2}$ has conjugate $1-\sqrt{2}$, whose absolute value is reciprocal. Its two logarithmic coordinates are $(a,-a)$ with $a>0$. The common-scale direction $(1,1)$ and the unit direction $(a,-a)$ span the plane. The problem is that arithmetic invariance gives a period along the second direction, not yet invariance under every real displacement along it.

### One compact average converts a period into a continuous symmetry

For a unit logarithm vector $v$, the source defines the actual average

$$
\mathcal A_v\omega=\int_0^1 \mathrm{sc}(\tau v)^*\omega\,d\tau.
$$

The star denotes pullback: both the point of evaluation and every tangent argument of the form are transformed. The integrand is continuous on the compact interval because the form is continuous on the positive cone. The source does not require the form to be differentiable for this theorem.

For a fixed point, the form-valued function of $\tau$ inside the integral is periodic with period one. Pulling the average back by an arbitrary real displacement $\sigma v$ replaces the interval of integration by $[\sigma,\sigma+1]$. Integration of a continuous periodic function over a complete period is independent of the starting point. Thus the average is invariant under every real multiple of $v$, including multiples that do not correspond to integral units.

This is exact averaging over a finite interval, not a limit of longer and longer averages on a noncompact group. Because scalar transformations commute with the entire matrix group, the operation preserves every invariance already present. Repeating it for the finite list of fundamental units therefore retains the symmetries gained at earlier stages.

### Why the arithmetic periods do not change

The source's condition Good means that the form is continuous and its simplex-integral cochain has zero coboundary. It does not assume smoothness. Consequently the preservation proof must work without differentiating the original form.

An affine simplex is carried by the linear scalar action to the simplex with transformed vertices. Its edge vectors transform by the same linear map. Hence integration of a pullback over a simplex equals integration of the original form over the transformed simplex. The joint integrand is continuous on the product of the compact averaging interval and compact standard simplex. Fubini's theorem exchanges the two integrals. It also follows that the averaged simplex-integral cochain has zero coboundary, since the original one does.

For an arithmetic cycle, the transformed orbit vertices can be obtained by keeping the same group elements and changing only the identity basepoint of the orbit. This uses the commutation of scalar and arithmetic actions. The previously reconstructed basepoint-independence theorem says that a closed invariant homogeneous cochain has the same evaluation on a cycle for either basepoint. Its proof is the mixed-vertex prism identity: the boundary of the prism is the difference of the two chains, with the other terms cancelling on cycles.

Every value inside the averaging integral is therefore the original cycle evaluation. Integrating a constant over an interval of length one preserves it exactly. Individual simplex integrals need not be preserved; the assertion is about entire cycles.

### Why the growth estimate survives

The moving-frame value of the averaged form is the average of the original moving-frame values at centrally translated matrices:

$$
\mathrm{fr}(\mathcal A_v\omega)(x)
=\int_0^1\mathrm{fr}\,\omega(\mathrm{sc}(\tau v)x)\,d\tau.
$$

By centrality this is a right translation. The averaging path is compact, so the earlier compact-translation height bound controls the growth uniformly along the whole path. If the original frame norm is bounded by $B(x)$ and compact right translations multiply $B$ by at most a constant, then the averaged norm is bounded by $CB(x)$. This uses a uniform pointwise bound on the continuous integrand, rather than assuming that the majorant itself is measurable.

In particular, if $B(x)=C_0h(x)^p$, then the new bound is still a constant times $h(x)^p$. The finite number of averaging steps changes the constant but not the exponent. Consequently the previous square-integrability threshold is retained.

Combining the newly acquired real unit directions and the original common-scale line yields invariance under all logarithmic scalar vectors, by the spanning argument. Since the phases have no effect on the Hermitian action, this gives invariance under arbitrary nonzero complex scalar tuples.

The [technical reconstruction PR #629](https://github.com/grandchallenge/MATHFORGE/pull/629) records the actual scalar action, weighted logarithmic span, compact periodic average, simplex Fubini comparison, cycle preservation and growth estimate. It retains Dirichlet's unit theorem, the product formula and standard integration as explicit classical inputs. Exact rational controls check 1,224 shifted-period cases, 1,554 weighted logarithm decompositions and 3,000 scalar phase cancellations. These are finite checks of the mechanisms, not proof of the unit theorem or original formal replay.

The next theorem, SMean, must show that averaging the moving-frame values over the arithmetic fundamental domain produces the value of a genuinely invariant differential form. This requires compatibility with the compact unitary stabilizer of the identity metric; a mere average of coefficient vectors is not automatically such a form.

## 28. Why averaging produces an intrinsic geometric form

The arithmetic form may vary across the quotient. Its moving-frame average, however, is a single alternating tensor at the identity metric. The source integrates over the product of special linear groups, not the whole general linear group. A unitary representative can be multiplied by an inverse determinant phase to obtain a determinant-one representative with precisely the same congruence action. Right translation of the fundamental domain therefore shows that the mean is fixed by every unitary change of frame.

$$
M=\frac{1}{\mu(D)}\int_D F_\omega(y)\,d\mu(y),
\qquad M\circ A_u^{\times q}=M.
$$

Here $A_g(H)=(g^{-1})^*Hg^{-1}$ and $F_\omega(g)=\omega_{A_g(I)}\circ A_g^{\times q}$. For $H=A_g(I)$ define the averaged form by transporting $M$ back along $A_g$; two choices of $g$ differ by a stabilizer element, so the answer is independent of choice. Its moving frame is constant.

This does **not** establish preservation of arithmetic periods by averaging. The residual must be treated separately by Hecke contraction and cycle detection.

## 29. Why the invariant-form list is exhaustive

A symmetry argument is only as strong as the completeness of the objects it classifies. Here the source complexifies the Hermitian tangent space, represents multilinear forms by coefficient matrices on a tensor power, and identifies their commutant. Place-labelled permutations generate an adjoint-closed unital algebra $\mathcal A$. Block-unitary tensor powers span $\mathcal B$. The finite-dimensional double-commutant argument gives $\mathcal A''=\mathcal A$.

To identify $\mathcal A'=\mathcal B$, consider a linear functional vanishing on every unitary tensor power. For Hermitian blocks, diagonalize and vary their eigenvalues on the unit circle. The resulting polynomial has degree at most $q$ in each variable; testing on $q+1$ distinct roots of unity in each coordinate forces it to vanish identically. Extend from Hermitian blocks to arbitrary complex blocks by a second interpolation, then extract the coefficient of $t_1\cdots t_q$ to obtain symmetrized matrix-unit tensors. These exhaust the commutant of the place-labelled permutations.

![Two independent algebraic steps identify the entire space of invariant forms](../assets/rh-a26-invariant-completeness.svg)

Consequently every invariant alternating form is a real linear combination of alternated real and imaginary parts of trace products. A permutation cycle contributes one trace factor, provided its place labels agree. This is a spanning result, not an assertion that the generators are independent or that the rank exceeds the degree.

## 30. Why invariant forms vanish on primitive cycles

The invariant form is smooth and closed without a separate regularity hypothesis. In local square coordinates $H=x^2$, invariance expresses the form using the inverse of the slot map $Y\mapsto xYx$. At the identity the square-map derivative is twice the identity. The inverse function theorem gives smoothness; differentiating the slot map introduces $XY+YX$, symmetric in the two arguments that exterior differentiation alternates. Every such contribution cancels. Transitivity and Stokes then give a closed simplex cochain.

For a product of $j$ traces, replication into $d$ diagonal blocks multiplies evaluation by $d^j$. Stabilization preserves evaluation. Primitivity in homology instead makes two-block replication equivalent to twice the original stabilized cycle. Therefore

$$
(2^j-2)a_j(z)=0.
$$

![Two-block replication produces incompatible scaling laws for every weight above one](../assets/rh-a26-invariant-weights.svg)

The exceptional weight $j=1$ is absent in even degree: cyclic rotation preserves a single trace but reverses the sign of its alternation. Thus every remaining weight vanishes on primitive cycles. This is the invariant-form half of the analytical assembly; the mean-zero residual half still requires the Hecke and detection join.


## 31. Why contraction gives exact representation, not just approximation

SPrime uses the Hilbert class field: identity Frobenius corresponds to the principal ideal class, and Chebotarev gives positive density. Removing the finitely many prime ideals of norm at most 25 leaves an eligible principal prime. The imported formal dependencies still require audit.

For a totally complex field and degree $q=k+1<r_2(L)$, SSurj chooses rank $N$ before the cocycle as the maximum of the detection threshold, moment threshold, requested starting rank and 3. The height moment uses twice the growth exponent. Subtract the invariant mean: each tangent-tuple coordinate of the residual is continuous, invariant, square integrable and mean zero. Hecke iteration contracts its squared integral by $(9/25)^r$. Coordinate reconstruction and SLoc give a cycle bound $C_z(3/5)^r$.

Decay alone does not prove initial vanishing. A nonzero eigenvector of eigenvalue $3/5$ decays at this rate. The separate arithmetic detection theorem SHecke supplies the implication. Thus the residual has zero periods and the invariant form has exactly the original periods. This is SSurj, not universal vanishing.

## 32. Integral rank and the information it loses

In odd degree $q=k+1$, with $k$ even, successive block replication minus weighted stabilization eliminates weights 2 through $q$. In weight one, reversing a Hermitian trace word conjugates its value, and the reversal sign kills either its real or imaginary alternation. At most one detecting coordinate survives per infinite place. The real homology map factors through these coordinates. Integer independent vectors remain independent after tensoring with the reals by flatness. Hence the integral rank of the filtered image is at most $r_2(L)$, conditional on stability and the previous inputs.

Tensoring with the reals destroys torsion. The groups $\mathbb Z^2\oplus\mathbb Z/M\mathbb Z$ give the same real vector space for every $M$. A rank bound is not a bound on finite arithmetic information.

## 33. Two torsion costs in modular counting

Write $Q=\ell^\nu$, $N_*=2(k+1)+4$ and $t_j$ for the integral torsion order in degree $j$ at stable rank $N_*$. SUpper bounds finite sets of primitive modular cycle values, after multiplication by $\ell^k$:

$$
|S|\le Q^{r_2(L)}t_{k+1}t_k.
$$

The first torsion cost is intrinsic: a subgroup of rank $r$ evaluated in a group killed by $Q$ has at most $Q^r$ free-coordinate combinations, multiplied by the possible torsion values. The second cost is a lifting obstruction. A modular cycle lifted to an integral chain $a$ satisfies $\partial a=Qw$; the class of $w$ in degree $k$ is killed by $Q$. If it vanishes, subtract a multiple of $Q$ from $a$ to get an integral cycle. Differences within any obstruction fiber lift, so counting fibers introduces the torsion factor in degree $k$.

![Rank and two adjacent torsion factors enter the finite-coefficient count](../assets/rh-a26-rank-torsion.svg)

The filter's weight-one multiplier is $\ell^k\prod_{s=1}^k(1-\ell^s)$. The product is invertible modulo $Q$, but $\ell^k$ is not generally invertible. Retain that loss.

STors needs a uniform upper bound on the logarithm of torsion order. The proposed bound is $(2D)^{(2Ed)^{24}}$, where $d=[L:\mathbb Q]$, $D=|\mathrm{disc}(L)|$, $1\le N\le4E+6$, $m\le2E+1$, and $E\ge1$. Independent verification of equivariant face exactness, orbit counts, finite stabilizers, integral chain bounds and homological stability remains open. This is not certification of Lemma K.


## 34. Why geometry can constrain integral torsion

The earlier rank argument cannot see finite-order classes. Here the source changes tools. An exact augmented equivariant chain complex built from geometric simplices has permutation modules $P_p=\mathbb Z[X_p]$. Let $A$ bound their orbit counts, $s$ the stabilizer orders, and $b$ the final boundary column's integral one-norm. These are separate sources of arithmetic complexity.

Taking coinvariants identifies generators in each orbit. The final relations still have one-norm at most $b$. Choose independent relation columns and complete them by unit vectors. The index of the resulting full-rank lattice is the absolute determinant, at most $b^A$. The saturation quotient representing torsion is bounded by this index, even for a rank-deficient relation module.

For a transitive orbit with stabilizer $H$, Shapiro's lemma identifies its permutation-module homology with the homology of $H$. In positive degree $j$, the latter is killed by $|H|$ and is generated by at most $|H|^j$ elements. With at most $A$ orbits, its order is at most $s^{As^j}$. The long exact sequence of homology shifts one degree at a time, multiplying these costs. Thus

$$
|\mathrm{Tor}\, H_m(G,\mathbb Z)|\le b^A s^{A\sum_{j=1}^{m}s^j}\le b^A s^{mAs^m}.
$$

For ordinary face deletion $b=m+2$. This is the general theorem behind KH.mainFace. Exactness, finite orbit counts and finite stabilizers are indispensable; a mere quotient cell count would not suffice.

![The determinant cost and positive-degree stabilizer costs combine in the homology bound](../assets/rh-a26-geometric-torsion.svg)

## 35. From number-field lattices to finite orbit counts

For totally complex $L$, let $d=[L:\mathbb Q]$, $D=|\mathrm{disc}(L)|$ and $v=dN$. Hermitian tuples $h=(H_w)$ define a quadratic function on the embedded lattice $\mathcal O_L^N$. The Ryshkov region imposes $q_h(y)\ge1$ for every nonzero integral vector. A real Gram determinant calculation and a lattice-volume bound imply positive definiteness and

$$
I_0\prod_w\det H_w\ge1,\qquad I_0=D^N v^v.
$$

Vertices are determined by finitely many active inequalities. The source builds simplices as ordered tuples of vertices with a common minimizing strictly positive functional. The positive dual cone is convex, and its normal-cone cover is locally finite on compact convex hulls of finite subsets. Finite supported cycles reduce to a finite convex nerve. The conventional proof uses sufficiently small open convex thickenings preserving the finite intersection pattern. The source implements a closed-convex separation and gluing proof instead; exact ordered-tuple formal correspondence still requires replay.

A simplex has common minimal vectors spanning $L^N$: otherwise a nonzero positive semidefinite perturbation vanishing on those vectors could lower its common objective without violating any constraint. Pick $N$ independent columns of a matrix $U$. Pullback by $U$ gives diagonal entries at most one, so Hadamard's inequality and the determinant lower bound give $|\mathrm{Norm}(\det U)|\le I_0$. Scaled inverses modulo this norm distinguish left integral matrix orbits. Minimal vectors in the resulting coordinates lie in a bounded conjugate box, and a vertex is identified by a bounded list of active constraints. This yields the source's orbit estimate

$$
A_m\le(2Dv)^{12(m+1)v^3N}.
$$

Stabilizers permute the finite set of minimal vectors and are determined by the images of independent ones. Reduction modulo 3 is injective on a finite subgroup of the units of the matrix ring, because the principal congruence kernel has no finite-order elements except the identity. Hence $s\le 3^{dN^2}$. No freeness of the original group action is assumed.

Substitution into the general torsion estimate and elementary exponent comparisons recover the proposed bound STors with constant 24:

$$
\log t_m(L,N)\le(2D)^{(2Ed)^{24}}
$$

for $E\ge1$, $1\le N\le4E+6$ and $m\le2E+1$. This is a conventional reconstruction using classical lattice, nerve and homology inputs. The original formal dependencies, exact chain correspondence and stable-range theorem remain open; it does not certify Lemma K.


## 36. Why stabilization does not enlarge the torsion budget

The proof uses two types of rank. The analytic representation may need a very large matrix rank, and block replication increases it further. The geometric torsion theorem must instead use a rank bounded explicitly in terms of degree. Integral homological stability reconciles them.

The source KStability asserts that the block inclusion $GL_n(R)\to GL_{n+1}(R)$ induces an integral homology isomorphism in degree $i$ for $n\ge2i+s+2$, where $s$ bounds Bass stable rank. The ring of integers has stable rank at most two: in a unimodular row choose a nonzero coordinate, use the Chinese remainder theorem over its finitely many maximal prime divisors to modify another coordinate by a multiple of the last, then delete the last. No maximal ideal contains the resulting row. The case with all earlier coordinates zero is immediate.

There is also independent classical support: van der Kallen, [Homology Stability for Linear Groups](https://webspace.science.uu.nl/~kalle101/homstab1980.pdf), Inventiones Mathematicae 60 (1980), pp. 269–295, convention 2.2 and Theorem 4.11 on p. 289, gives an even stronger range for integral constant coefficients. The source's mathematical stability contract is therefore established by classical literature, without asserting replay of the submitted proof.

The submitted implementation constructs split vector-covector sequences satisfying $\lambda_i(v_j)=\delta_{ij}$. Their stabilizers are smaller general linear groups acting on complementary coordinates. Shapiro identifies the first-page homology; alternating face maps reduce to stabilization or zero. The source uses syzygy exact sequences to obtain the same staircase conclusion as the homological spectral sequence. Its rank accounting is verified. The lower-level ordered-sequence link acyclicity and affine-translate induction remain original-source correspondence obligations.

Consequently, in the claimed stable range, the integral homology groups themselves are isomorphic, not merely their real scalar extensions. An additive isomorphism preserves torsion in both directions. This is exactly the information real differential forms alone could not retain.

![The stable rank transports both adjacent torsion orders back to an explicit finite rank](../assets/rh-a26-stability-transport.svg)

In SUpper, the witnesses occur at a common rank $n$ and the filtered classes at rank $\ell^kn$. Both may be much larger than $N_*=2(k+1)+4$. Their relevant torsion cardinalities agree exactly with those at $N_*$. In SFew take $k=2e+2$ and $E=e+1$. Then $N_*=4E+6$, and the two homological degrees are $2E$ and $2E+1$, precisely those covered by STors. No rank-dependent loss is introduced.


## 37. How a global divisor relation becomes a homology cycle

The source's starting point is not an arbitrary class. A cyclic Galois extension $F/L$ carries a primitive root of order $Q=\ell^\nu$ and a generator $\gamma$ acting on it by the power $\kappa=1+\ell^c$. Write $E=e+1$, $M=2e+3$. DivDel asserts

$$
\mathrm{ord}_P(\alpha)=\mathfrak d(\gamma P)-\kappa^E\mathfrak d(P).
$$

The weighted norm $\mathcal N(\alpha)=\prod_j\gamma^j(\alpha)^{\kappa^{Ej}}$ encodes the cyclotomic action; the product runs over the powers of the cyclic generator. It is not the ordinary field norm.

A second polynomial filter now acts on divisors, rather than trace weights. Let $P(X)=\prod_{j=0}^{M-1}(X-\kappa^j)$ and let $P_E$ omit the factor indexed by $E$. Applying $P_E$ through inverse Galois action to $\alpha$ produces an element whose divisor is the result of applying $P$ to $\mathfrak d$. The surviving evaluation factor is $P_E(\kappa^E)$, not generally a unit modulo $Q$.

The two cyclic-group periodic resolutions give $H_{2E}(C_Q^2,\mathbb Z/Q\mathbb Z)$ with $2E+1$ free generators over the coefficient ring. The $2E+2$ pushed-forward cyclic classes therefore have a relation with a unit coefficient (lift to an integer free module, find a dependence, divide the common integer gcd before reduction). The source constructs an integral group-ring element with zero pushforward along all projections $(x,y)\mapsto x+ty$ except the selected projection. In the selected projection it realizes the polynomial distribution.

Fractional-ideal lattices convert these projections to commuting block maps with prescribed determinants. The determinant-one maps on unselected blocks and the distinguished determinant on the selected block come from Steinitz classification. Relative compositions preserve the original lattice even if each transport map does not. Prism identities produce a genuine cycle in its stabilizer. A finite projective module embeds as a direct summand of a free module, with the complementary action trivial; there is no assumption that a ring of integers is a principal ideal domain.

On the residue side, a symmetric carry cocycle from a cyclic logarithm, its cup powers and a residue logarithm give a cocycle of degree $2E+1$. Projective-line transfer yields additivity under direct sums because the fiber sizes are one modulo $Q$. The evaluation of the resulting integral-group cycle is the residue logarithm of the weighted norm times $P_E(\kappa^E)$. The matrix rank and finite exceptional set are fixed before the residue field and evaluation are chosen. This is the mathematical content of SClass; exact formal reduction, chain and transfer correspondence remains an original-source replay obligation.

## 38. Why residue observations give a finite global count

SDetect is a Kummer separation statement. If a nonzero element of $F$ is not a power of exponent $Q$, adjoining a root gives a nontrivial finite Galois extension because $F$ contains the roots of unity. Chebotarev supplies a prime with nonidentity Frobenius outside the finite exceptional set. Primes of absolute residue degree greater than one have density zero, so a degree-one prime can be chosen. Its residue field is a prime field, and the base integer ring maps onto it. A residue power of exponent $Q$ would force Frobenius to fix the reduction of every root, contradicting faithful reduction of roots of unity away from the residue characteristics dividing $Q$. This is a conventional independent proof of the source contract; its formal Chebotarev dependencies still require replay.

![Arithmetic classes become distinguishable modular evaluations, then inherit a finite homology count](../assets/rh-a26-class-cycle-detection.svg)

For a finite family $S$ satisfying Few's separation condition, take one product of the primitive evaluation maps over all eligible primes. The potentially infinite index set is harmless: the image of the finite family is finite. The weight filter contributes $\ell^{2E}$, while $P_E(\kappa^E)$ divides $\ell^{M(c+M)}$ modulo $Q$. One must retain both losses rather than cancel a nonunit. Equality of the product evaluations implies that the ratio of weighted norms raised to $\ell^{2E+M(c+M)}$ is a local power of exponent $Q$ at every eligible prime; SDetect makes this a global power. Few's separation condition makes the encoding injective.

The exact SFew bound is therefore

$$
|S|\le Q^{r_2(L)}t_{2E+1}(L,4E+6)t_{2E}(L,4E+6).
$$

It holds under the source's Lay hypotheses, the divisor and separation conditions, $M<\ell^c$, and $M<r_2(L)$. It is not a count of every class group or Selmer group. The next theorem SCount must remove the factor $Q^{r_2(L)}$ using a separate arithmetic counting identity, before the uniform Selmer bound can be inferred. No Lemma K or RH/GRH certification follows at this stage.


## 39. The arithmetic cancellation: two ways to count one group

The preceding bound grows with the modulus $Q=\ell^\nu$. The source SCount removes that growth by counting an intermediate finite group of divisor relations in two different ways.

Use additive notation $Y=F^\times$, $I=\mathrm{Div}(F)$, $d_F=\mathrm{div}$, and $T=\mu(F)$. Let $a=(1+\ell^c)^E$, $n=\ell^{\nu-c}$, and $\delta=g-a$, $\delta_I=g_I-a$ for the compatible inverse Galois actions on elements and divisors. Since $g_I^n=1$ and the divisor group is torsion-free, $\delta_I$ is injective. Put $U=d_F^{-1}(\delta_I I)$, $W=U/(\delta Y+T)$, $EQ=\ker d_F/(\delta\ker d_F+T)$ and $ClQ=I/(d_F Y+\delta_I I)$.

The unique divisor solving $\delta_I D=d_F y$ for $y\in U$ gives a map from $W$ to the kernel of the twisted endomorphism of the ideal class group. Its kernel is precisely $EQ$. The class group is finite and an endomorphism of a finite group has equal kernel and cokernel orders. Hence $|W|=|EQ||ClQ|$. The desired equivariant characters are homomorphisms from $ClQ$ to the residue coefficient ring, so their number is bounded by the order of its primary part.

The equivariant Dirichlet logarithmic lattice identifies the free unit group with a full lattice in the sum-zero hyperplane of the infinite-place coordinates. The Galois permutation consists of $r=r_2(L)$ cycles of length $n$. The full determinant of $g-a$ has absolute value $(a^n-1)^r$. Remove the constant coordinate line, on which the operator acts by $1-a$. The lattice index is exactly

$$
|EQ|(a-1)=(a^n-1)^r.
$$

Writing $v=v_\ell(E)$, lifting the exponent gives $v_\ell(a-1)=c+v$ and $v_\ell(a^n-1)=\nu+v$. Thus $v_\ell(|EQ|)=r(\nu+v)-c-v$. The unit determinant supplies precisely the layer-dependent factor needed in the count.

![The unit determinant and weighted norm bounds count the same intermediate group, canceling the layer dependence](../assets/rh-a26-scount.svg)

For the second count use the weighted norm operator $\mathcal N=\sum_{j=0}^{n-1}a^j g^{n-j}$. Telescoping gives $\mathcal N\delta=\delta\mathcal N=(1-a^n)g$. Consequently $f([y])=[\ell^b\mathcal N y]$ defines a map from $W$ to $Y/(QY+T)$. Its image has cardinality at most the Few bound $B$. If $a^n-1=Q\ell^v m$ with $\ell\nmid m$, the identity shows that the primary kernel is killed by $\ell^{b+v}$, without canceling a nonunit modulo $Q$.

The number of primary generators is bounded separately. From $\ell y=\delta z+t$ with torsion $t$, the class of $z$ is invariant modulo powers and roots of unity and has divisor divisible by $\ell$. This gives an injection of $W[\ell]$ into SelInv. Hilbert 90 shows that invariant representatives with the same root-of-unity exponent and norm of the power correction differ by a base-field SelL class. There are at most $\ell^2$ such pairs. Faithful cyclotomic action implies unramifiedness away from $\ell$, so the descended valuations have the required divisibility. The base-field unit rank, class group and primes above $\ell$ give

$$
|W[\ell]|\le \ell^G,\qquad G=2[L:\mathbb Q]+\lfloor\log_2 h_L\rfloor+2.
$$

It follows that the primary order of the kernel is at most $\ell^{(b+v)G}$. Combining the two counts and the exact unit determinant recovers SCount:

$$
|\mathrm{EqHom}|Q^r\le B\ell^{(b+v)G+c+v}.
$$

Substitute SFew and divide by the positive integer $Q^r$. The resulting bound is independent of the layer $\nu$:

$$
|\mathrm{EqHom}|\le t_{2E+1}(L,4E+6)t_{2E}(L,4E+6)\ell^{(b+v)G+c+v}.
$$

Here $b=2E+(2E+1)(c+2E+1)$. This is a conventional reconstruction conditional on the previously reconstructed SFew and the stated classical arithmetic inputs. It is not yet the global Sha bound: SSha must compare the finite-layer character groups with the intended global cohomology, and SLayer, SNum and SFinal must finish the quantitative assembly. Exact original formal replay and foundational obligations remain open.


## 40. Why a uniform finite-layer bound controls global cohomology

The actual invariant shaInv is the module length of a subgroup of continuous first Galois cohomology with coefficients $\mathbb Q_\ell/\mathbb Z_\ell(-E)$. The negative twist means that the action is multiplication by the inverse cyclotomic character to the power $E$. The local conditions require vanishing on decomposition groups above $\ell$ and on inertia groups elsewhere. It is not the unrestricted first cohomology group.

Let $L_\nu=L(\mu_{\ell^\nu})$ and let $U_\nu$ be its absolute Galois subgroup inside the absolute Galois group of $L$. Their intersection is $U_\infty$, the kernel of the full cyclotomic character. Under TopRoot, the cyclotomic image is the principal group $1+\ell^c\mathbb Z_\ell$: it is closed, lies in this group and not in its next principal subgroup. The principal group is topologically cyclic (with the additional source condition $c\ge2$ at the prime two).

Restriction to $U_\infty$ is injective on first cohomology. Indeed, a cocycle vanishing there descends to the procyclic quotient. Multiplication by the nonzero scalar $\chi(\gamma)^{-E}-1$ on $\mathbb Q_\ell/\mathbb Z_\ell$ is surjective, so subtract a coboundary making the cocycle zero at a topological generator. The cocycle identity and continuity make it zero everywhere. On the cyclotomic kernel the action is trivial, so the restricted cocycle is an additive character, independent of the representative of its cohomology class. The local coboundary conditions imply vanishing on the relevant intersections, and the cocycle identity gives equivariance under conjugation.

The subtle step is not restriction but extension. An infinite-layer character need not automatically be a finite-layer character. Its open kernel permits extension to $U_\infty N$ for a sufficiently small open normal subgroup $N$ of the ambient Galois group, by assigning the same value to $hn$ as to $h$. Compactness of the descending closed subgroups gives a layer contained in this neighborhood. The extension might fail local vanishing or equivariance there. The bad loci are closed and avoid the infinite-layer intersection. The union of decomposition groups above $\ell$ is compact by finite base primes and compact conjugation images; away from $\ell$, inertia is already in the cyclotomic kernel. The equivariance defect is locally constant on a compact product. Shrinking to a deeper layer removes both defects uniformly. The finite image of a locally constant character on a compact group has bounded exponent; a further depth ensures annihilation by $\ell^\nu$.

![Compactness extends the infinite-layer character and restores local conditions and equivariance](../assets/rh-a26-ssha.svg)

At depth at least two, the cyclotomic field is totally complex. Class field theory identifies its unramified abelian characters with characters of the ordinary ideal class group; the decomposition condition above $\ell$ kills the corresponding prime classes. Artin reciprocity is surjective and natural under conjugation. Identifying the subgroup annihilated by $\ell^\nu$ of $\mathbb Q_\ell/\mathbb Z_\ell$ with $\mathbb Z/\ell^\nu\mathbb Z$ gives exactly the source ClInj injection. On prime classes its sign is important: the negative twist implies $f(\gamma^{-1}P)=(1+\ell^c)^E f(P)$. Principal divisor relations vanish, and prime classes generate the class group. The target EqHom may contain more characters than the locally admissible source; only injectivity is claimed.

Now take any finite collection of distinct global classes. Their restrictions are distinct. Choose one common cyclotomic depth beyond all their individual extension thresholds. Each extends at this depth and maps to a distinct member of the same EqHom group, since equality of extensions would imply equality of restrictions. The uniform count $B$ bounds the size of every finite collection. If the global group were infinite, a collection of size $B+1$ would contradict this. Thus it is finite, and its order is $\ell^s$, where $s$ is its length as a module over the local ring $\mathbb Z_\ell$. This is SSha. No uniform threshold for an a priori infinite family is assumed.

This conventional reconstruction uses classical class field theory, profinite compactness and the exact negative twist. It retains original formal Artin transport, source correspondence and kernel replay as distinct obligations. SLayer must still remove the restrictions on base-field size and roots of unity; SNum and SFinal must finish the quantitative and duality joins.


## 41. Enlarging the field without losing the cohomological bound

SLayer makes the hypotheses of the preceding arithmetic and homological estimates available for an arbitrary base field satisfying HasMuQ. This condition requires a primitive root of order $\ell$ for odd primes, and of order four at the prime two. It guarantees a procyclic cyclotomic image.

The independent restriction argument is especially short. Every finite cyclotomic enlargement $L'/L$ has the same infinite cyclotomic extension and hence the same cyclotomic kernel $U_\infty$. A global class that vanishes on the absolute Galois group of $L'$ vanishes upon restriction to this kernel. Injectivity of restriction to the kernel, proved in the preceding section, makes the original class zero. Restriction preserves the local coboundary conditions on decomposition and inertia groups. Therefore the Sha module of $L$ injects into that of $L'$, and its length cannot decrease on enlargement.

The submitted proof uses a related dual description. The common module of admissible characters on the kernel has twisted cyclotomic action. Inflation-restriction and local procyclic vanishing identify the Sha modules with its invariant submodules at successive layers. Algebraic duality with the injective cogenerator $\mathbb Q_\ell/\mathbb Z_\ell$ identifies their lengths with the lengths of cokernels of $T^{\ell^m}-1$, for one common dual operator $T$. This argument does not require a finite-rank module. The factorization $T^d-1=(T-1)\sum_{i=0}^{d-1}T^i$ gives a surjection of the larger-layer cokernel onto the original one. This independently reconstructs the source's sha_le mechanism, while original formal descent and local comparison remain replay obligations.

Let $n=[L:\mathbb Q]$, let $c_0$ be the largest root depth in $L$, and set $m=\lceil\log_\ell(4E+4)\rceil$. The field $L'=L(\mu_{\ell^{c_0+m}})$ has extension degree $d=\ell^m$ exactly, since the cyclotomic image is the full principal group of depth $c_0$. No disjointness of fields is assumed. Writing $n'=dn$ and $w=\ell^c$ for the maximal root order in the enlarged field, the following inequalities are simultaneous:

$$
4E+4\le d\le(n+1)(4E+4),\qquad
2E+1<w\le2n',\qquad
2E+1<r_2(L').
$$

Indeed, $d<\ell(4E+4)$, $\ell\le n+1$, and the field is totally complex. The bound on $w$ follows because the degree of the rational cyclotomic subfield is at least $w/2$.

![Controlled cyclotomic enlargement preserves the global bound and controls degree and discriminant](../assets/rh-a26-slayer.svg)

The discriminant bound uses the relative different, not a presumed power basis for the ring of integers. Let $z$ be an integral primitive root of order $N=\ell^{c_0+m}$ and $f$ its minimal polynomial over $L$. The derivative $f'(z)$ belongs to the different ideal, even if the order generated by $z$ is not maximal. The factorization $X^N-1=fh$ over the integer ring, differentiated and evaluated at $z$, gives $N=f'(z)h(z)z$. Thus the different contains the principal ideal generated by $N$. Its absolute norm divides $N^{n'}$. The tower discriminant identity gives

$$
D'=|\mathrm{disc}(L')|\le D^d w^{n'}.
$$

These are precisely the inequalities required by SLayer. The previous uniform finite-layer count and SSha now give a finite Sha bound for the original field, conditional on the preceding homological and arithmetic inputs. The numerical theorem SNum must absorb all enlargement costs into a bound expressed solely in $E,n,D$. SFinal must then join that bound to the desired cohomological duality statement. No Lemma K or RH/GRH certification follows yet.


## 42. Absorbing the enlargement cost into one universal exponent

SNum is the numerical join of the preceding conditional bounds. It is important that the field enlargement is measured in the variables that enter the homological estimate, rather than by the discriminant alone.

Write $n=[L:\mathbb Q]$, $D=|\mathrm{disc}(L)|$ and $x=2En$. SLayer gives $d\le16En=8x$, $n'=dn\le4x^2$ and $w\le2n'$. Thus $2En'\le8x^2\le x^5$. Taking logarithms of the discriminant bound yields

$$
\log(2D')\le \log 2+d\log D+n'\log w
\le73x^4\log(2D)\le x^{11}\log(2D).
$$

The arithmetic generator count can also be bounded independently. Minkowski gives an integral ideal of norm at most $\sqrt{D'}$ in every ideal class (the Minkowski constant is at most one). Ideals inject into ordered positive integer tuples of length $n'$ with product their norm: order the primes above each rational prime, assign the corresponding residue-degree-weighted exponents to the coordinates, and pad unused coordinates. Summing recursively and using the harmonic sum bound gives at most $X(1+\log X)^{n'-1}$ tuples of product at most $X$. Consequently the class number logarithm is at most $(\log D')/2+n'\log(1+(\log D')/2)$ and the generator parameter satisfies $G\le2n'+4n'\log(2D')+2$.

Set $u=2En'$ and $Y=\log(2D')$. The loss parameters obey $b\le u+2u^2$, $c,v,\log\ell\le u$, and $G\le u+2uY+2\le6uY$. Since $u\ge2$ and $Y\ge1/2$, the arithmetic contribution satisfies

$$
\Delta\log\ell=((b+v)G+c+v)\log\ell\le19u^4Y\le u^9Y.
$$

The two torsion terms and this polynomial loss fit inside a single exponential. If $C_0$ is the torsion exponent, put $A=u^{\max(C_0,9)}Y\ge1$. Then $2\exp(A)+A\le\exp(4A)\le\exp(u^2 A)$. The exponent at the enlarged field is $C_1=\max(C_0,9)+2$. By SLayer monotonicity the original length is finite and no greater than the enlarged length. Substitution of the degree and logarithmic discriminant bounds yields

$$
s\log\ell\le\exp(x^{5C_1+11}\log(2D)).
$$

With the previously reconstructed torsion exponent $C_0=24$, the source's universal exponent is $5(24+2)+11=141$. This is ShaK(141) conditional on the preceding audited mathematical contracts for totally complex fields satisfying HasMuQ, and positive $E$. It does not yet assert Lemma K: SFinal must compare the global Sha and local terms to the intended second cohomology group via the explicit duality hypotheses. At this stage the conventional derivation does not establish original formal source correspondence; the subsequent original target replay is recorded in Section 51.


## 43. Lemma K: the last local-to-global assembly

The desired group is not the Sha group itself. The coefficient lattice is $T=\mathbb Z_\ell(E+1)$ and its complementary discrete Tate dual is $A=\mathbb Q_\ell/\mathbb Z_\ell(-E)$. The global Galois group here is unramified outside the finite primes $S$ above $\ell$. Lemma K seeks finiteness and a uniform logarithmic order bound on $H^2(G_{L,S},T)$.

SFinal explicitly takes three foundational inputs: PoitouTateDuality, LocalFinitenessK and LocalTateDualityK. They are not discharged by SFinal. Poitou–Tate identifies the kernel of the second-cohomology localization map with the dual of the first-cohomology Sha group; its cokernel is dual to the global invariants of $A$. Local Tate duality identifies the orders or lengths of local second cohomology with local invariants. The total-complex hypothesis eliminates real-place corrections, including at the prime two.

![Global second cohomology is bounded by the Sha length and local invariants, followed by numerical absorption](../assets/rh-a26-sfinal.svg)

Write $s$ for the global Sha length and $V$ for the length of second cohomology. Two short exact sequences with a common localization image give the length identity

$$
V+\mathrm{length}\,H^0(G_{L,S},A)
=s+\sum_{v\mid\ell}\mathrm{length}\,H^0(G_{L_v},A).
$$

The nonnegative global invariant term can be dropped without subtracting infinite lengths. The conventional passage from finite coefficients uses the dual coefficient inclusions and reductions, compactness of finite inverse systems, the vanishing of the inverse-limit derived term for finite first cohomology, and exact filtered colimits for the discrete dual. The original formal cup-product normalizations, comparison of valuation groups with local fields and precise limit transport remain separate foundational replay obligations.

The local estimate is elementary after identifying the cyclotomic image. Rational local cyclotomic extensions are totally ramified, so the inertia image over the rational local field is the full group of local-adic units. Intersecting with the absolute Galois group of $L_v$ reduces its image by index at most $[L_v:\mathbb Q_\ell]\le n$. The decomposition image $U$ thus has finite index $i\le n$. The element $(1+\ell^2)^i$ lies in $U$. Its power of exponent $E$ differs from one with valuation exactly $2+v_\ell(i)+v_\ell(E)$ by lifting the exponent, also at the prime two. Any invariant under the negative twist is killed by that power of $\ell$. There are at most $n$ primes over $\ell$, so the total local length is at most $n(2+\lfloor\log_\ell n\rfloor+E)$.

Consequently $V\le s+n(2+\lfloor\log_\ell n\rfloor+E)$ is finite under ShaK. A finite-length module over the local ring $\mathbb Z_\ell$ has cardinality $\ell^V$, since every simple factor is the residue field. The root-of-unity hypothesis gives $\ell\le n+1$, so the local logarithmic contribution is at most $n(E+3)\log(n+1)$.

Put $x=2En$ and $Y=\log(2D)$. The source NumFin bounds its larger auxiliary polynomial by $10x^2Y\le(x^9-1)x^{\max(C,0)}Y$. Since $\exp(a+b)\ge\exp(a)+b$ for nonnegative $a,b$, the universal exponent grows from the Sha exponent $C$ to $\max(C,0)+9$. Inserting the preceding conditional exponent 141 yields

$$
\log\left|H^2(G_{L,S},\mathbb Z_\ell(E+1))\right|\le (2D)^{(2En)^{150}}.
$$

This is the conventional conditional reconstruction of LemmaK(150). The actual final assembly in LemmaKOfLitN also takes BOdd. The analytical rank bound, the other mathematical input contracts, exact source correspondence, the three explicit duality/finiteness hypotheses and original kernel replay must retain their distinct evidence statuses. This is not an unconditional proof of Lemma K, RH or GRH and is not certification.


## 44. The foundational duality bridge

The original submission contains actual candidate proofs of all three duality inputs to SFinal, not merely assumptions with familiar names. Its local comparison uses `Gcoh.top_locfin` and `Gcoh.top_tate`. Its global comparison uses `poitouTateNormalised_holds` and the normalized-to-conjugation bridge. The downstream literature bundle passes these into Lemma K. Their targeted original Lean kernel and axiom replay has now passed; see section 46.

The classical-to-formal dictionary is explicit: continuous inhomogeneous cocycles and coboundaries, the cyclotomic Cartier dual, and the evaluation cup product. The local invariant has a common negative sign relative to the usual arithmetic Frobenius convention, because the Kummer cocycle precedes the unramified character. The source accounts for this sign. A uniform sign change preserves the exactness of the global sequence.

For positive twist parameter $E$, put $T=\mathbb Z_\ell(E+1)$ and $A=\mathbb Q_\ell/\mathbb Z_\ell(-E)$. The actual source compares finite-coefficient cardinalities using reduction, separation and finite generation. Surjectivity of reduction follows by successively correcting a lifted two-cocycle using vanishing of third cohomology modulo $\ell$. Separation uses compatible finite-level primitives and compactness. No choice of mutually compatible existential perfect pairings is needed.

For integral localization $f:X\to Y$, once $\ell^rY=0$, the finite-level kernel is

$$
\ker(f_r)\cong \ker(f)/(\ker(f)\cap\ell^r X).
$$

This induced filtration is essential: kernel formation does not generally commute with reduction. Finite-level Sha classes exhaust the discrete Sha group, and bounded local invariants eliminate the possible shallow-level failure of injectivity. Stabilized cardinalities give the integral kernel and cokernel lengths used in SFinal.

The conventional correspondence and positive-twist coefficient transport are reconstructed in [MATHFORGE PR #641](https://github.com/grandchallenge/MATHFORGE/pull/641), with 53 pinned source files and 4,944,601 finite algebraic controls. These controls do not replace proof or original kernel replay. The zero-twist branch is outside this review.

## 45. What the independent kernel checks establish

The question of concealed assumptions is now supported by substantially stronger evidence. The [MIT verification dossier](https://math.mit.edu/~drew/grh/), updated 27 November 2026, reports a separate offline, read-only-source rebuild of the original 20 November archive and exact reproduction of its exported proof. The five canonical RH and Dirichlet GRH statements pass multiple independently implemented kernels and statement comparators. The [axiom audit](https://math.mit.edu/~drew/grh/audit.log) reports only propositional extensionality, classical choice and quotient soundness for the five headline theorems.

Think of the source as the construction instructions, the compiled declarations as the assembled parts, and the exported proof as a certificate that can be checked independently of the elaborator. Matching the final theorem against a canonical challenge prevents the certificate from proving a weaker replacement. Rebuilding the source in an isolated environment and obtaining the same certificate ties that certificate back to the actual submission.

GCL independently recomputed the original archive's digest, and reconciled its two foundational import closures against both external compilation manifests. All 312 local modules and all 1,915 global modules match across the two builds, comprising 1,925 distinct modules. All corresponding source hashes match members of the original archive. This is a module-specific comparison, not merely reliance on a headline assertion.

The local duality entry module, normalized Poitou–Tate entry module, conjugation bridge and Lemma K assembly all have matching compiled hashes. No discrepancy was found in these closures. The full external manifests differ in just one module outside the audited union; the external dossier explains why the difference does not affect the exported proof.

This evidence strongly supports the formal theorem under standard classical foundations. It does **not** constitute GCL's own completed independent kernel replay, or a GCL certification. The targeted local build and declaration-level axiom checks remain separate obligations. The shorter 25 November proof is another artifact; its evidence must not silently replace the original. See [technical reconciliation #642](https://github.com/grandchallenge/MATHFORGE/pull/642).

## 46. Replaying the original local duality proofs

GCL has now compiled all 312 original modules in the import closure of the local duality entry module, using the original Lean v4.33.1 toolchain, compiler options and nine pinned dependency repositories. The official dependency cache was used, but none of the original submission's source or compiled proof artifacts was substituted. The final module `GcohTop` was separately replayed by Lean's kernel checker.

The declarations `Gcoh.top_locfin : LocalFinitenessK` and `Gcoh.top_tate : LocalTateDualityK` both have precisely three transitive axiom dependencies: propositional extensionality, classical choice and quotient soundness. The underlying `finite_cohomology_galois_top`, `subsingleton_cohomology_galois_top` and `localDualityHypotheses` declarations have the same axiom sets.

This distinction is important. A familiar theorem name is no evidence of a proof. The actual type, checked term, transitive assumptions, and mathematical interpretation must agree. Here the two local foundations have passed the original-source compilation and declaration-level checks; the global duality declaration has subsequently passed its own targeted replay.

The final local duality compiled artifact is byte-identical to both external builds. Of the 312 local artifacts, 280 match exactly; all 32 differences occur in warning-bearing modules, with an observed local source path inside a warning-bearing artifact. Selected differing artifacts passed kernel replay. This is consistent with diagnostic metadata differences, not a complete explanation of every differing byte.

The exact normalized-to-conjugation bridge adds two modules to the previous global closure, bringing the combined local and global union to 1,927 distinct original modules. All 1,927 corresponding external artifact hashes agree between the independent builds. See [technical replay #643](https://github.com/grandchallenge/MATHFORGE/pull/643). GCL's own global target replay has now passed, separately from the completed external proof checks. No GCL certification is implied.

### Global duality: completing the foundational replay

The normalized Poitou–Tate theorem and the bridge to conjugation-compatible duality both compiled from the original source and passed separate target kernel replay. The first proves the normalized statement; the second converts that statement into the exact global duality input required by Lemma K. GCL checked their composition as a theorem of type `GlobalTheory.Published.PoitouTateDuality`. Each declaration and the composed theorem depends only on propositional extensionality, classical choice and quotient soundness.

All 1,927 distinct original modules in the combined closure compiled, and their source hashes were reverified. Of the compiled artifacts, 1,390 match both external manifests byte for byte; 537 differ, all in warning-bearing modules. The normalized target matches exactly; the bridge differs and passed kernel replay. Warning association is not an exhaustive byte-level explanation. Pinned dependency caches were used, not independently rebuilt. This is targeted local verification, not exhaustive independent replay of the submission.

The protected technical record is [MATHFORGE #645](https://github.com/grandchallenge/MATHFORGE/pull/645). Together with #643 it establishes direct original-source evidence for all three explicit duality inputs. The BOdd replay and axiom audit subsequently passed in #648, and the original four-input Lemma K composition passed in #661. The independent reconstruction of the downstream RH/GRH proof spine remains open. This does not certify RH or GRH.

## 47. How BOdd enters the actual RH/GRH proof

The remaining rank input has an explicit proof term, rather than an assumed classical result. In the original source, `UpperTheory.V.ZK.bOdd` is `PositivityTheory.KB.bOdd_zk`, obtained by identifying two recursive stabilization and replication constructions. Its mathematical content is a rank ceiling for filtered odd-degree integral homology, not a bound on all homology.

For a totally complex number field $L$, even $k$ with $k+1<r_2(L)$, and stable matrix size $n\ge 2(k+1)+4$, the recursion

$$
z_{t+1}=(\Psi_\ell-\ell^{t+2}I)z_t
$$

kills replication weights $2,\ldots,k+1$: a functional of weight $j$ is multiplied by $\prod_{r=2}^{k+1}(\ell^j-\ell^r)$. The weight-one functionals are indexed by the complex places. The rank proof shows that a filtered real cycle on which every such functional vanishes is a boundary. It uses stabilization, cocycle separation, surjectivity of invariant form evaluation and the weight decomposition. The homology map consequently factors through at most $r_2(L)$ real coordinates. Flatness transfers the ceiling back to integral rank.

The substantive analytic bridge is `JoinReconstruction.key`, which supplies the invariant representative using polynomial height growth, integrable moment bounds, central averaging and Hecke detection. Tracing its exact construction does not independently reconstruct every analytic estimate.

The rank ceiling is used in `SUpperOf`, where it gives the free-rank factor $q^{r_2(L)}$ in a finite evaluation count with two additional torsion factors. The subsequent class counts, Sha bounds and field enlargement produce the numerical bound; the already replayed three duality foundations complete the passage to Lemma K. The two different files named `LemmaKOfLitN` must not be confused: the ClassCounting file assembles 21 subsidiary witnesses and the four foundations, while the DenseThresholdCases file extracts the cohomological inputs from the literature bundle. `KFinal.lemmaK_litN_alt` supplies `bOdd` explicitly.

The route to RH is not the imported small-class-number corollary. The actual term in `WindowBoundOfLiteratureLevel` uses Lemma K for counts I, II, III and V, and `HV.Core.of_four_alt` also uses it in the abelian bound and joint height/vanishing estimates. These produce `VWin`. For each primitive character, `supplyChi` constructs the required host at window parameter 401. Together with the theta-integral agreement, local matching, covolume estimates, Green and definite-side hypotheses, the connected-family machinery yields `ZeroFreeAll`. The primitive-conductor reduction gives `EveryCharacter`: nonvanishing of the continued Dirichlet L-function on the right of the critical line, excluding the principal pole pair. The ordinary functional equation and gamma-factor nonvanishing then give the critical-line statements. Modulus one yields RH. All five exact assignments in Main are traced in the technical record.

[Technical trace #647](https://github.com/grandchallenge/MATHFORGE/pull/647) retains the original tar member and both external compiled hashes for 1,447 distinct modules, including the 1,413-module BOdd closure and 46 named trace modules. All external compiled hashes agree. This is source-level proof-spine evidence, not a new local axiom or kernel pass for BOdd. The subsequent original-source BOdd replay (#648) and typed four-input Lemma K composition audit (#661) supply separate completed local execution evidence.

## 48. Reproducibility and technical references

The numerical illustrations and exact finite examples are independently reproducible. Readers do not need any mathematical software to follow the explanation.

For specialists who wish to repeat the calculations, the [computational source](../assets/wolfram/rh_a26_audit_exhibits.wl) and [figure source](../assets/wolfram/rh_a26_visuals.wl) are retained in Wolfram Language format. The original 14 checks passed, and all five figures were generated from the retained source. The arithmetic audit additionally supplies an independent exact rational program. None of these computations constitutes a replay of the original Lean proof.

The computational companion independently checks four cyclic-cohomology examples, two local-kernel examples, two Bernoulli values, two denominator products, both character parities, and two introductory prime-counting facts. The last two are orientation only. For instance, at $X=1000$:

$$
\pi(1000)=168,\qquad R(1000)\approx168.359446.
$$

The approximation's closeness to the exact prime count is a finite observation, not a theorem about all primes.

To inspect the research evidence rather than the illustrations, follow the protected PRs below. Their source-locked dossiers and tests form the durable audit trail.

## The evidence a reader can open

| Admitted MATHFORGE evidence | What it establishes within its boundary |
| --- | --- |
| [PR #587](https://github.com/grandchallenge/MATHFORGE/pull/587) | Initial independent source audit and bounded analytic / arithmetic checks |
| [PR #591](https://github.com/grandchallenge/MATHFORGE/pull/591) | Prime-to-index group cohomology transfer and excluded-index counterexample |
| [PR #592](https://github.com/grandchallenge/MATHFORGE/pull/592) | Local Selmer restriction, source identification of `shaModel`, and 7,448 finite comparisons |
| [PR #594](https://github.com/grandchallenge/MATHFORGE/pull/594) | Independent `InfUnram` / `shaInfl` reconstruction and 72 noncommutative local checks |
| [PR #604](https://github.com/grandchallenge/MATHFORGE/pull/604) | General denominator and conductor-change argument, with exact arithmetic tests |
| [PR #605](https://github.com/grandchallenge/MATHFORGE/pull/605) | Full torsion-layer transfer, conditional counting and reciprocity reconstruction |
| [PR #606](https://github.com/grandchallenge/MATHFORGE/pull/606) | Genuine auxiliary-system construction from Jacobi sums, including local compatibility and initial value |
| [PR #607](https://github.com/grandchallenge/MATHFORGE/pull/607) | Exact Bernoulli valuation bridge and uniform divisibility witnesses |
| [PR #608](https://github.com/grandchallenge/MATHFORGE/pull/608) | Primitive ramification, exceptional Kummer vanishing and assembled conditional character inequality |
| [PR #609](https://github.com/grandchallenge/MATHFORGE/pull/609) | Finite-Galois eigenspace transport and good-prime aggregate budget |
| [PR #610](https://github.com/grandchallenge/MATHFORGE/pull/610) | Integral Stickelberger annihilator, generator and length bounds, and uniform bad-prime estimate |
| [PR #612](https://github.com/grandchallenge/MATHFORGE/pull/612) | Composite-field degree restriction, combined minus-length bound and conditional exponential domination |
| [PR #613](https://github.com/grandchallenge/MATHFORGE/pull/613) | Conditional simultaneous-window selection, exceptional-order control and exact arithmetic dependency map |
| [PR #614](https://github.com/grandchallenge/MATHFORGE/pull/614) | Actual tower descent, arithmetic centers and growth under the stated generator and limiting duality inputs |
| [PR #615](https://github.com/grandchallenge/MATHFORGE/pull/615) | Finite-to-limit Poitou–Tate length identities and genuine localization kernel compatibility |
| [PR #619](https://github.com/grandchallenge/MATHFORGE/pull/619) | Uniform generator bound, tame ramification, quadratic transfer and conditional window assembly |
| [PR #620](https://github.com/grandchallenge/MATHFORGE/pull/620) | Parallel conditional Lemma K reduction, kernel loss estimate and numerical conversion |
| [PR #621](https://github.com/grandchallenge/MATHFORGE/pull/621) | Active Lemma K dependency correction, conditional finite-layer assembly and local length estimate |
| [PR #622](https://github.com/grandchallenge/MATHFORGE/pull/622) | Odd homology weight elimination, trace parity and conditional rank detection |
| [PR #623](https://github.com/grandchallenge/MATHFORGE/pull/623) | Finite residue-field geometry, Hilbert-space contraction and actual Hecke averaging |
| [PR #624](https://github.com/grandchallenge/MATHFORGE/pull/624) | Affine homology vanishing, exact coset transfer and conditional Hecke detection |
| [PR #625](https://github.com/grandchallenge/MATHFORGE/pull/625) | Probability averaging, simplex density and compact-local cycle evaluation |
| [PR #626](https://github.com/grandchallenge/MATHFORGE/pull/626) | Height, smooth minimum, rank-one retraction, thick part and uniform partition exponent |
| [PR #627](https://github.com/grandchallenge/MATHFORGE/pull/627) | Adelic reduction, rational height estimates, Haar packing and finite height moments |
| [PR #628](https://github.com/grandchallenge/MATHFORGE/pull/628) | Whitney representing form, signed comparison, cycle equality and overlap growth |
| [PR #629](https://github.com/grandchallenge/MATHFORGE/pull/629) | Central scalar averaging, unit directions, cycle and growth preservation |
| [PR #630](https://github.com/grandchallenge/MATHFORGE/pull/630) | Invariant mean, exhaustive trace spanning, closedness and primitive-cycle vanishing |
| [PR #631](https://github.com/grandchallenge/MATHFORGE/pull/631) | Principal prime and actual analytic surjectivity assembly |
| [PR #632](https://github.com/grandchallenge/MATHFORGE/pull/632) | Integral rank transfer, modular counting, Bockstein lifting and exact torsion frontier |
| [PR #633](https://github.com/grandchallenge/MATHFORGE/pull/633) | Equivariant integral torsion, arithmetic orbit geometry and conventional STors estimate |
| [PR #634](https://github.com/grandchallenge/MATHFORGE/pull/634) | Classical integral stability, source induction and exact torsion transport |
| [PR #635](https://github.com/grandchallenge/MATHFORGE/pull/635) | Class-to-cycle construction, Kummer separation and exact SFew bound |
| [PR #636](https://github.com/grandchallenge/MATHFORGE/pull/636) | SCount exact unit determinant, primary kernel descent and layer cancellation |
| [PR #637](https://github.com/grandchallenge/MATHFORGE/pull/637) | SSha global restriction, compact finite-layer extension and class field comparison |
| [PR #638](https://github.com/grandchallenge/MATHFORGE/pull/638) | SLayer common-kernel monotonicity, dual cokernels and controlled cyclotomic enlargement |
| [PR #639](https://github.com/grandchallenge/MATHFORGE/pull/639) | SNum class-number and universal exponent absorption |
| [PR #640](https://github.com/grandchallenge/MATHFORGE/pull/640) | SFinal conditional Lemma K assembly, local terms and exponent 150 |
| [PR #641](https://github.com/grandchallenge/MATHFORGE/pull/641) | Exact duality source correspondence, common sign, positive-twist coefficient transport |
| [PR #642](https://github.com/grandchallenge/MATHFORGE/pull/642) | Original source and external kernel evidence reconciliation; all 1,925 foundational compiled hashes agree |
| [PR #643](https://github.com/grandchallenge/MATHFORGE/pull/643) | Original local duality target replay, 312 compiled modules and exact declaration axiom audits |
| [PR #645](https://github.com/grandchallenge/MATHFORGE/pull/645) | Global duality target replay, composed theorem audit and 1,927-module reconciliation |
| [PR #647](https://github.com/grandchallenge/MATHFORGE/pull/647) | Exact BOdd discharge and actual Lemma K to VWin to headline source trace; subsequent local replay documented below |
| [PR #648](https://github.com/grandchallenge/MATHFORGE/pull/648) | Original BOdd compilation, declaration audit and kernel replay |
| [PR #661](https://github.com/grandchallenge/MATHFORGE/pull/661) | Original Lemma K target compilation, typed joined declaration, axiom audit, separate kernel checker and complete artifact reconciliation |

**What protected merge means:** the evidence and bounded conclusions were admitted to the repository's reviewed documentary record. It does **not** mean that MATHCERT, an independent external referee, or the original Lean kernel has certified RH.

## 49. What the investigation taught us about checking extraordinary mathematical claims

**Inspect the exact theorem before its headline.** A theorem with an explicit hypothesis can be perfectly correct without resolving the unconditional problem.

**Test the failure conditions, not only the successes.** The $C_3/\mathbb F_3$ example shows why a transfer assumption matters. The $S_3/A_3$ test shows why a local inertia condition matters. A negative control gives a method the ability to catch certain kinds of error.

**Separate the mathematical object from its representation.** A length equality about a transformed module helps only if the source has justified the equivalence with the intended arithmetic module, including the local conditions and character action.

**Distinguish finite computation, mathematical proof, and machine formalization.** Exact arithmetic demonstrates individual calculations; an independent conventional argument covers a stated conditional theorem; kernel replay checks an exact formal declaration and its dependencies. None can silently stand in for the others.

**Make counterexamples and open obligations public.** A useful audit tells the reader not merely *what works*, but precisely *where it stops working* and what evidence would change that conclusion.

## 50. The actual local covariance and stabilizer

The downstream analytic bridge now has a source-locked conventional reconstruction of the normalized quotient measure, frame-independent tensor factorization, nonzero K-finite test selection, scalar transfer conditional on multiplicity one, explicit stabilizer coordinate chart and character cancellation. See [PR #659](https://github.com/grandchallenge/MATHFORGE/pull/659) and [PR #660](https://github.com/grandchallenge/MATHFORGE/pull/660), and the [illustrated proof guide](rh_a26_why_the_proof_works.md#b-continued-why-the-local-integrals-share-the-same-normalization) for the derivations.

These are bounded mathematical implications under their identified hypotheses. In particular, choosing a normalized coefficient is not evidence of its nonvanishing, and equality of totalized Bochner integrals is not evidence of absolute convergence. The next independent analytic obligations are the genuine positive mass and smooth-density leaves, bounded orbit maps, cutoff convergence, coefficient-cap and the analytic inputs to slab summability, followed by the arithmetic generic and nongeneric interaction estimates. No specialist certification is asserted.

## 51. Original Lemma K replay completed

The original pinned Lean 4.33.1 dependency closure compiled successfully on CHAD: all 36,615 Lake jobs completed, including 27,910 original project modules. The exact joined declaration `gcl_original_lemmaK_join` establishes `∃ CK, UpperTheory.V.LemmaK CK` by supplying all four original inputs. Both this declaration and the original Lemma K theorem report exactly the classical axioms `propext`, `Classical.choice`, and `Quot.sound`. Separate target kernel replay of LemmaKOfLitN and LocModel passed.

All 27,910 original project source identities and compiled artifacts were reconciled against the retained external manifests: 14,667 compiled artifacts match both external manifests, 13,242 differences occur in modules with recorded compiler warnings, and the one previously identified external disagreement concerns LocModel. Its locally compiled artifact differs from both external hashes but passed the local kernel checker. Association with a warning does not establish why the compiled bytes differ. The pinned dependency cache was reused; this is not an independently rebuilt complete toolchain and does not verify the full RH/GRH development.

The protected evidence, typed audit, checker records and complete reconciliation ledger are admitted in [MATHFORGE PR #661](https://github.com/grandchallenge/MATHFORGE/pull/661). The original Lemma K replay obligation is complete. The downstream analytic estimates and complete headline verification remain open.

## 52. The actual absolute-convergence mechanism

[PR #662](https://github.com/grandchallenge/MATHFORGE/pull/662) reconstructs the finite Levi fibre argument and the slab summability implication for the source's actual selected Theorem S route. Twenty-three source files were matched byte-for-byte against the pinned original archive.

The negative flag pairs and distinguished negative vector exhaust the negative signature. Their orthogonal residual space is positive definite at every real place. The trace form on the projected rational lattice is therefore positive definite, so its isometry group is finite. Rational stabilizers act by these residual isometries; equality of residual actions reduces their difference to the appropriate unipotent subgroup when the flag and lattice conditions hold. The construction bounds the number of preimages of each rational coset index by a finite number $M$ for the fixed arithmetic data.

Scalar coordinate majorants, nonnegative unfolding and the compact reproduction estimate then give the bound

$$
\int_{F_\Gamma}\left(\sum_{\delta\in D}|P(\delta x)|\right)
\left(\sum_{\delta'\in D'}|P'(\delta' x)|\right)\,dx
\le a L(P) I(P'),
$$

where $L(P)$ is the unweighted subgroup-quotient integral and $I(P')$ is the multiplicity-weighted subgroup-quotient integral. The slab covering and finite-fibre argument transfer this finiteness to the absolute orbit integrals. The rank-one operator norm is the product of the two vector norms. Consequently the operator-norm series is absolutely summable under these hypotheses, without relying on a totalized integral's value.

The unresolved analytic work is to establish the genuine weighted Bessel decay and compact reproduction conditions, the polynomial multiplicity bound and the remaining arithmetic uniform estimates. The source supplies named formal inputs, but this conventional reconstruction is not their independent proof and does not establish the full RH/GRH theorem. See the [proof guide](rh_a26_why_the_proof_works.md#b-continued-why-the-infinite-overlap-sum-is-legitimate).

## 53. The weighted-decay mechanism and its precise premises

[PR #664](https://github.com/grandchallenge/MATHFORGE/pull/664) records the next conventional reconstruction, with 31 source files matched against the original archive.

For a self-adjoint noncompact matrix $Y$, Cauchy–Binet turns the leading minors of $e^{tY}$ into moment-generating functions. The squared coefficients of the leading exterior vector in the spectral basis give probability weights. The derived exterior action gives mean zero and variance $V_m=\sum_{b\le m<a}|Y_{ab}|^2$. Rank at most $2q_0$ bounds the random variable by $\sqrt{2q_0}\|Y\|_F$. A rescaled exponential lower bound gives $\log D_m(1)\ge tV_m/4$ with $t=\min(1,1/(\sqrt{2q_0}\|Y\|_F))$ away from zero. Telescoping the weight differences across cuts gives the scalar decay displayed in the [proof guide](rh_a26_why_the_proof_works.md#b-continued-why-a-representation-weight-gap-produces-decay).

The Haar volume growth bound uses a two-fibre integral over the smaller-sign column frame space of real dimension $2nq_0$. The group action preserves its Lebesgue volume; a fibre in the group direction lies in a translate of a fixed compact set. Consequently $\mu_G(B_R)\le C R^{2nq_0}$. The tail in polar coordinates is summable by dyadic shells under the strict threshold

$$
h>8\sqrt{2q_0}(N+2nq_0).
$$

The Cayley gap requirement supplies this inequality with slack. Positive compact averaging avoids a dimension loss. Weighted packet integrability follows by nonnegative unfolding, and the squared norm estimate additionally uses the chart bound. Compact reproduction and the local convolution scalar reduction are reconstructed conditionally; the latter uses Schur idempotence and justified Fubini to show a nonzero reproduction scalar is one. The multiplicity estimate has exponent $4n^2$, absorbed by $N_1$ in the actual signature. Integrating it requires the arithmetic section and its bounded stabilizer integral, not just a pointwise majorant.

The original premises included coefficient identification, BesselNVGap, BesselOfW and BesselMultOne, ABound and packet interchange, and LatCount, OmCover and SinfSection. Subsequent sections reconstruct coefficient identification and BesselNVGap; section 63 reconstructs ABound and packet interchange. Section 64 reconstructs Bessel-map identification of the given function in the actual large-gap setting. Independent multiplicity one and arithmetic section obligations remain. Uniform quantitative row bounds and the later headline chain remain open. The reconstructed implications do not establish unconditional weighted decay or FoldOK. No new original-source kernel replay or certification is claimed.

## 54. Identifying the coefficient through lowest-K rigidity

[PR #665](https://github.com/grandchallenge/MATHFORGE/pull/665) reconstructs the actual FormulaF and anyF mechanism; 25 files were matched to the pinned original archive.

The embedding $Jv(x)=\langle u,\Psi_M(x)v\rangle$ is injective by compact irreducibility and its nonzero value at the identity. Its Gram operator is $J^*J=bI$ with $b>0$. In the enveloping-algebra filtration, the source's Bochner bound separates new compact highest vectors by at least $2m(h-n+1)$ in compact Casimir at degree $m$. Finite-layer Riesz duality propagates orthogonality of a compact intertwiner to the generated algebraic module. The analytic-vector Taylor estimate extends the result to the closed orbit space. In particular there is only one copy of the original lowest K-type there.

The orthogonal projection of $R(g)Jv$ onto $J(W)$ is $Jq$. Compact averaging of the remainder with the coefficient of $\Psi_M(g)v-q$ produces a compact intertwiner perpendicular to the unique lowest K-type, hence zero. Compact-set Fubini and continuity justify recovering its value at the identity; Schur orthogonality gives $q=\Psi_M(g)v$. This proves the compression identity in the regular realization. Direct-sum rigidity and equality of orbit Gram matrices yield the unitary equivalence with the given discrete series, and normalized compression gives $j^*\sigma(g)j=\Psi_M(g)$.

The conventional implication is reconstructed, not all its source premises. In particular the source proves the actual discrete-series Casimir value using Vogan minimality and a Fock/Dirac argument, and uses the Bochner position and lift estimates and analytic-vector growth estimates. These, the smooth Casimir identity for PsiM and the smooth L² bridge, still require independent reconstruction. Actual Bessel nonvanishing, multiplicity one and the arithmetic sections remain separate obligations. No new original-source replay or certification is claimed.

## 55. The actual Bochner spectral separation

[PR #667](https://github.com/grandchallenge/MATHFORGE/pull/667) reconstructs the one-slot gap and the layer bound from 23 archive-matched source files. In the finite tensor model the factor action is the matrix commutator, the material action is the original representation, and the cross-operator couples their compact matrix units. Its one-slot eigenvalue on a compact highest vector of weight $\Lambda+e_r-e_s$ is $\lambda_r-\lambda_s+(\rho_N)_r-(\rho_N)_s+1-n/2$. Counting opposite-sign indices gives the positive and negative gap alternatives in the proof guide.

The negative modes have highest weights of the form $\Lambda-e_a+e_b$ for $a<b$ of opposite signs. The signed full-Casimir identity yields a contradiction at the stipulated scalar, because $\lambda_a-\lambda_b\ge h>npq+1$ whereas $1+2\langle\rho_C,\rho_N\rangle\le npq+1$. The contraction of a negative mode is zero. In a longer word, commuting a negative slot to the right leaves only lower-degree commutator terms. Orthogonal lifting to the complement of the lower-layer contraction kernel then excludes all negative slices, independently for each slot; joint diagonalization is not assumed.

The exact compact Casimir expansion gives the lower bound $c_K(\mu)-c_K(\Lambda)\ge2m(h-n+1)$. An independent upper bound from the same finite tensor filtration, together with the signed adjoint relation, supplies the derivative norm estimate and the Taylor majorant retained in the previous reconstruction.

This closes the conventional Bochner and derivative-growth implications under their stated full-Casimir and smooth datum hypotheses. The actual discrete-series Casimir scalar via the Fock/Dirac identity, the Casimir identity for PsiM and the smooth L² derivative bridge remain open. No new original-source replay or certification is claimed.

## 56. The Fock–Dirac Casimir scalar

[PR #668](https://github.com/grandchallenge/MATHFORGE/pull/668) reconstructs the actual CFPrime argument with 21 archive-matched files. The downward cross-sign root shift of the lowest compact weight strictly decreases the Vogan norm; its exclusion does not require the full Casimir scalar.

The unshifted exterior spin action has a lowest wedge of weight $\nu_0=\rho_H-\rho_N$ that minimizes its pairing with the decreasing parameter $\lambda$. The sum $\mu=\Lambda+\nu_0=\lambda-\rho_C+\rho_H$ is compact dominant by compact integrality. Construct a compact irreducible module of weight $\mu$ and tensor it with the dual of the physical exterior algebra. The highest vector tensored with the dual lowest wedge has weight $\Lambda$. Highest-weight uniqueness yields a nonzero intertwiner to the given lowest type, and tensor–Hom adjunction produces the required nonzero highest tensor.

Both Dirac operators commute with the diagonal compact action and change the material central weight by one in opposite directions. An extremal nonzero exterior coefficient of either image would be a material highest vector in the first derivative layer. The central shift, the minimum spin pairing and Vogan exclusion rule out its three possible weight alternatives. Both images therefore vanish. The canonical anticommutation relations give the spin Casimir $nN$, with $N$ the physical occupation number, and cancellation of the quartic terms yields the exact squared-Dirac identity in the proof guide. Five finite exact-integer matrix diagnostics also passed, but are not discrete-series tests or a substitute for the algebraic proof.

The highest tensor weight in that identity gives the scalar $\|\lambda\|^2-\|\rho\|^2$ because $\rho_C$ and $\rho_H$ are orthogonal and $\|\rho_C\|^2+\|\rho_H\|^2=\|\rho\|^2$. Coefficient contraction and centrality give the scalar on the lowest compact type, then on all smooth vectors using the previously reconstructed dense generated module and Casimir symmetry. The source's standard compact highest-weight and smooth datum inputs are retained. The actual discrete-series scalar is reconstructed; the constructed PsiM differential Casimir identity and smooth L² derivative bridge remain open. No new original Lean replay or certification is claimed.

## 57. The actual smooth L² derivative bridge

[PR #670](https://github.com/grandchallenge/MATHFORGE/pull/670) reconstructs ClassTwoEntries.r0bG and the regular smooth-vector bridge, with 16 archive-matched source files. The logarithmic Frobenius radius is smooth and nonnegative on the nontrivial matrix group, and its real directional derivative is bounded by $2\|X\|_F$. Its sublevels are compact. Unimodularity and compact support justify differentiating the translated Haar integral, so the integral of a compactly supported right derivative is zero.

For a smooth cutoff $\chi_R$ and weight $w=e^{2ah}$ the derivative of $w\chi_R^2$ is bounded by $K_{ij}w\chi_R$, with $K_{ij}$ independent of $R\ge1$. Applying compact integration by parts to $w\chi_R^2u\overline{E_{ij}u}$, summing with the signed conjugation identity and using the quadratic product inequality gives

$$
\sum_{ij}\|\chi_R E_{ij}u\|_w^2
\le (1+\sum_{ij}K_{ij}^2)\|u\|_w^2+\|(2C_K-C)u\|_w^2 .
$$

The cutoff is removed by monotone convergence, not by assuming a derivative tail estimate. The signed Casimir difference preserves the derivative-length filtration because the full Casimir is central and compact commutators do not increase word length. Induction supplies all weighted derivative norms. Ordinary signed adjoint pairings then follow from a second cutoff argument whose error tends to zero.

The regular representation is strongly continuous. A finite-interval fundamental-theorem-of-calculus identity and Fubini identify the translated scalar derivative with its Hilbert-space norm derivative. In a smooth local retraction to the matrix group, the differential is a finite sum of translated derivative functions with smooth matrix coefficients. Iterating this norm argument proves smoothness of the actual regular orbit. Applying it to the scalar coefficients of PsiM still requires their Casimir eigenfunction identity and the specified smoothness/equivariance inputs. Those are the next independent reconstruction obligations. No new original Lean replay or certification is claimed.

## 58. The actual differential Casimir and normalized coefficient identification

[PR #672](https://github.com/grandchallenge/MATHFORGE/pull/672) reconstructs PhiCas, CasLPsM, PsMInfNhd, PsiMLocal and LholClmEventually with 33 archive-matched files. The triangular principal-minor scaling law gives diagonal left derivatives $-\mu_a\Phi_\mu$ and annihilation by strictly lower triangular generators. Left holomorphic differentiation has the negative matrix bracket. The second-order terms therefore sum to $\|\mu\|^2-2\langle\mu,\rho\rangle=\|\lambda\|^2-\|\rho\|^2$. Conjugation preserves the trace-dual Casimir tensor. Differentiation under the compact integral is justified uniformly on a small complex ball avoiding all minor zeros.

The compact infinitesimal covariance requires more than conjugation invariance. For a Hermitian block matrix $A$, write $B=k^{-1}Ak$ and $D=B_{\mathrm{lower}}-B_{\mathrm{upper}}$. Triangular scaling contributes $-2\sum_a\mu_a B_{aa}$, while the anticommutator with the highest-weight projection contributes $2\sum_a\Lambda_a B_{aa}$. The variable-coefficient compact divergence contributes $-4\sum_a(\rho_C)_aB_{aa}$. Their exact cancellation uses $\mu-\Lambda=2\rho_C$. Haar integration kills this divergence. The resulting differential identities extend to a complex neighborhood by the one-variable identity theorem along Hermitian lines. A short compact exponential path and central signature symmetry give the local formula $\Psi_M(g)=\tau(k_0)S(g^{-1}k_0)$. Two right derivatives become two negative left derivatives, giving the required differential Casimir on the group. Schur averaging gives $\Psi_M(1)=I$ and polar covariance gives bi-compact equivariance.

In the actual large-gap regime the sufficient Haar growth bound of #664 supplies the integrability used by #670. The latter gives the smooth regular datum, #668 supplies the same Casimir on the actual discrete series, #667 supplies the rigidity estimate, and #665 identifies the normalized compression $j^*\sigma(g)j=\Psi_M(g)$. The coefficient bridge is thereby reconstructed in that regime, using standard compact highest-weight and Lie/Haar facts. No sharper general Haar threshold, original-source recompilation or certification is claimed. The actual Bessel nonvanishing, uniqueness, chart and arithmetic estimates remain open.

## 59. The phase-corrected Gaussian Bessel seed

[PR #677](https://github.com/grandchallenge/MATHFORGE/pull/677) reconstructs the seed and conditional transmission from 42 archive-matched source files. The affine weight family $\Lambda_t=td+\Lambda_0$ has eventually increasing cross-sign gaps, while its first $k$ compact weights stay fixed. A signed Vandermonde frame realizes the character phase $\psi_t(\exp Y)=\exp(t\,\mathrm{tr}(DPYP^{-1}))$. The polynomial nilpotent exponential chart has Haar Jacobian one, and the coefficient decay bounds the phase-corrected integrand by $(1+\|Y\|^2)^{-\gamma t}$ for fixed $\gamma>0$.

The signed Casimir identity bounds the noncompact lowering norms independently of $t$. The centered infinitesimal action has an $O(\sqrt t)$ bound. Moving the complementary root directions across the coefficient by the signed adjoint relation gives an ODE whose scalar phase is $\sqrt t\,\ell(M)$ and whose linear correction is $s\,\ell([M,M_-])$. The integrating factor yields the complex Gaussian limit at the rescaled coordinates. Dominated convergence applies with the fixed integrable majorant $(1+\|Y\|^2/T)^{-\gamma T}$ when $2\gamma T>\dim E$. Its strict inequality below one away from zero forces positive definiteness of the real part of the limiting quadratic form. Simultaneous reduction of the real and imaginary forms gives a nonzero Gaussian integral. Compact Schur orthogonality identifies the scalar integral divided by the compact dimension with a pairing of the vector-valued Bessel integral. This supplies BesselNZ for all sufficiently large integers $t$, without a numerical threshold.

The two-stage interlacing walk first raises the tail coordinates, then lowers the first $k$ coordinates in reverse order. Each unit step preserves the lattice, strict order and cross-sign gap and avoids every resonance midpoint. The following section reconstructs StepUp and StepDown relative to the source K-type premises, including the needed subgroup integrability. Section 61 reconstructs the geometric conjugacy and transport to BesselAll. The terminal operator lift is reconstructed: the isometric compact inverse action makes the operator integrand integrable whenever its nonzero vector evaluation is integrable, so evaluation commutes with integration. Section 61 reaches the actual target-data nonvanishing, with the original K-type premises discharged in section 62; no new Lean replay or certification is claimed.

## 60. Capelli evaluation and the shifted coefficient witness

[PR #680](https://github.com/grandchallenge/MATHFORGE/pull/680) reconstructs the quantum minor, evaluation, quotient and analytic mechanisms from 60 archive-matched source files. Both row and column expansions require the diagonal correction for the gl(n) commutator. Their equality follows by summing the complementary commutators and cancelling each replacement term. Alternation gives frame covariance and centrality. The highest-weight evaluation, negative transpose, compact integral and local inversion formula give the full central character, not merely its quadratic Casimir.

Choose the root $\omega=(n-1)/2-\lambda_s$. The standard and dual cofactor tensors have respective Euler eigenvalues $-\omega$ and $\omega-n+1$. Their tensor Casimirs match the two unit shifts. The frame character derivatives have nonzero entries along the noncompact chain. Successive last-column and first-row expansions reduce the complementary minor to the compact determinant with argument shifted by r; the resulting factors are $u_j-\lambda_s-1/2$ for the plus shift and $u_j-\lambda_s+1/2$ for the minus shift. The trivial unipotent radical reduces directly to the compact minor.

For the analytic bridge, put $b_S=2rn^2$, $b_G=2nq_0$ and $\beta=h/(8\sqrt{2q_0})-1$. StepGap gives $\beta>4\max(b_G,b_S)$. The finite polynomial logarithm bounds nilpotent Haar sublevels by $O(R^{b_S})$. Compact stabilizer multiplication and fixed translations only change constants. An exact compactly supported reproducing kernel fixing the lowest type transfers derivatives to the kernel; every derivative retains the original power decay. Multiplying by the standard or dual linear matrix coefficient loses one power. The resulting $O(\|g\|^{-\beta})$ bounds give smooth regular vectors and justify differentiation under the period.

The transferred period-null subspace is Lie-invariant. Use the exact source k2V/k2Vd and k3V/k3Vd highest-line and quotient-highest-type results, reconstructed in section 62. Projection to the orthogonal complement of the shifted cyclic type would kill the unique highest line, and so must kill the whole selected image. Compact layer gaps then give algebraic generation. If the period-null image intersected the shifted type nontrivially, irreducibility would make it contain the selected witness, contradicting nonvanishing. Schur reproduction and absolute Fubini recover a nonzero period of a left-translated shifted reference coefficient. Thus the interlacing walk reaches the target BesselNZ relative to those premises. The original K-type weight-cone analysis is reconstructed in section 62; no new Lean replay or certification is claimed.

## 61. Geometric transport and actual-data nonvanishing

[PR #683](https://github.com/grandchallenge/MATHFORGE/pull/683) reconstructs the final BesselNVG bridge from 30 archive-matched source files. In the Witt decomposition the middle space has signature $(k,1)$ and the negative vector has squared Hermitian norm $-T_z$. Normalize the target vector by $s=\sqrt{T_z/T_{z'}}$. For $v=z-sz'$ and $\alpha=v^*Hz\ne0$, the isometry $b=I-\alpha^{-1}vv^*H$ sends z to $sz'$ and fixes the outer basis. Its isometry identity uses $v^*Hv=\alpha+\bar\alpha$. When the denominator vanishes, compose the two reflections through the negative of the target vector; their denominators are nonzero. Set $\delta_r=s$ and $\delta_j=\delta_{j+1}c_j/c'_j$. The paired diagonal scaling d uses $\delta_j$ and $1/\bar\delta_j$, leaving the middle space fixed. Then $a=db$ conjugates the stabilizers, preserves the level-triangular radical and satisfies $c'_j\ell'_j(ama^{-1})=c_j\ell_j(m)$ for every character coordinate. The trivial radical is included.

The transported compact frame is bg; the diagonal scaling commutes with its stabilizer. Any other admissible frame differs by an embedded U(k) element, so highest-weight uniqueness gives a unitary intertwiner U with $\pi'(aha^{-1})U=U\pi(h)$. Haar pushforwards are positive multiples $t_W\mu'_W,t_N\mu'_N$. The product-measure change of variables gives

$$
\begin{aligned}
A'(U\xi;x_0,x)
&=\kappa U A(\xi;a^{-1}x_0,a^{-1}x),\\
\kappa&=(t_Wt_N)^{-1}>0.
\end{aligned}
$$

 The previous polynomial logarithm subgroup bound and coefficient decay give absolute integrability, including after fixed translations and Cayley conjugation. Cayley changes from $P_0$ to P right-multiply both observations by $P_0^{-1}P$. Equivalent compact realizations preserve the normalized coefficient via conjugation of the highest-line projector and compact average.

The period is sesquilinear in its two lowest-type vectors. Bi-compact covariance absorbs independent compact translates into the two observations. The orbit span of any nonzero vector is the whole irreducible lowest type, so universal vanishing of its diagonal periods would imply vanishing of the transported pair witness. This proves BesselAll. For the actual signature, negative indices are $k,k+2,\ldots,k+2r$; the minimum adjacent b gap bounds every cross-sign gap. With $Q=r+1$ and $t\ge n+5$, the source bound $2(n+2Qt)^3+t+3$ dominates all three terms of hNeed (each at most $160Q^2n^2$). Thus GapBig supplies StepGap and GapLap.

Unitary Cayley choices differ by an inner compact conjugation and leave lowest-type subspaces unchanged. The prior normalized coefficient identification and rigidity transfer the actual lowest-type vector to a nonzero vector in the reference model; the actual coefficient is a positive scalar multiple of the reference coefficient. Unitarity rewrites its two translated vectors as the coefficient at $x_0^{-1}hm x$. The operator-valued integral is absolutely integrable since the scalar coefficient is integrable and the compact inverse action has norm one. Evaluation commutes with integration and is nonzero for the transported test vector. This is BesselNVG with its actual-data quantifiers and large-gap assumption, with #680's original K-type premises discharged in section 62. Neither BesselNV0 nor independent formal verification is claimed.

## 62. K-type weight cone, highest line and nonzero quotient

[PR #686](https://github.com/grandchallenge/MATHFORGE/pull/686) reconstructs the four remaining K-type shift lemmas from 41 archive-matched source files. On the open inverse principal-minor domain use the scalar function $\phi(z)=\Phi_M(z^{-1})$. Right holomorphic derivatives give a lowest-weight module: lower matrix units kill the scalar generator and diagonal weights are $m=\lambda+\rho$. For standard tensors the Euler operator B commutes with the total gl(n) action T. If $g_t=e_t\otimes\phi$, then

$$
(B-\theta_t)g_t=\sum_{d>t}T_{td}g_d,
$$

where $\theta_t=\lambda_t-(n-1)/2$. The descending flag generated by successive tails of these tensors has scalar Euler action on each quotient. Its distinct-root polynomial annihilates the module. The quotient at s is generated by the weight $m+e_s$ with lower generators killing it. PBW ordering and positive-root height show that all selected weights belong to $m+e_s+C_+$, where $C_+$ is the nonnegative integral positive-root cone, and the base weight space has dimension at most one. The product of subsequent Euler factors kills the later flag and transfers this statement to the actual eigenspace.

For material tensors use finite free-word sums with the compact action on letters by commutator, on V by its derived action, and on the finite tensor slot. The positive Frobenius and compact inner products give the compact adjoint relation and orthogonal highest-vector lifts in bounded-length spaces. The map T evaluates the words on V; Theta evaluates the same words on the holomorphic scalar generator, weighted by the highest-line functional. Both intertwine the free prepend-and-move Euler operator. The diagonal action on Theta has weight offset $\Lambda-m$, with $\Lambda=\lambda+\rho_N-\rho_C$. The kernel implication is valid on compact-stable subspaces, not on arbitrary scalar-null word sums: rotate the word sum by each compact k, use the vanishing scalar identity inside the differentiated compact average, and use the local inversion formula. The resulting material coefficients vanish against the entire translated lowest type; cyclicity forces the evaluated word sum to vanish.

The distinct-root polynomial thus annihilates the material Euler operator. Its interpolation projector onto the selected eigenvalue lifts highest vectors to free words; all compact lowering words have nonnegative root-height loss. If the highest weight lay outside the translated cone, every scalar image of those lowering words would vanish, forcing the material highest vector to vanish. At the base weight, two scalar images are dependent and all nonempty lowering words have weights below the cone; the same implication gives dependence of the material highest vectors. This proves k2V. For k2Vd, complex conjugation and index reversal of the real unitary group induce the signed negative-transpose Lie twist; on tensor coordinates the signed reversal intertwines the two Euler operators. Negative reversal preserves the positive-root cone and sends the shifted standard parameter to the shifted dual parameter.

For k3V and k3Vd, a nonzero signed-unitary intertwining image Y of the selected tensor eigenspace is locally finite under the compact action. The Euler projector commutes with the Lie action, so its image on the finite tensor of the original lowest type generates the selected eigenspace. A highest vector in the nonzero projected compact image lifts to that finite tensor. A nonzero coordinate gives prefix-sum bounds on the difference from $\Lambda$. Choose a highest type of minimal integral cone height among those bounded by these initial prefix sums. In the standard case the prefixes of the difference lie in [0,1]; in the dual case in [-1,0]. Therefore each coordinate differs by at most one, and the candidate parameter $\ell=\nu+\rho_C-\rho_N$ retains the lattice and strict ordering, with cross-sign gaps at least $h-2$.

The negative one-slot cross eigenspaces have compact highest weights $\nu-(e_a-e_b)$ for opposite-sign $a<b$. A nonzero contraction would produce a type in Y of lower root height and no larger prefixes, contradicting the choice. This gives the Schmid annihilation without assuming a Casimir scalar. A highest-vector lift in the orthogonal first layer must therefore lie in the positive sector, excluding every lower-root highest weight. The algebraic Fock-Dirac calculation of #668 applies with that exclusion in place of Vogan minimality; it determines the Casimir on the chosen type as $\|\ell\|^2-\|\rho\|^2$. The tensor Casimir expansion gives the same scalar with $\lambda^*=\lambda\pm e_s$ in place of ell. As $\ell=\lambda^*+\beta$ and $\beta\in C_+$,

$$
0=2\langle\lambda^*,\beta\rangle+\|\beta\|^2
\ge\|\beta\|^2.
$$

Thus the chosen type is exactly the intended shifted type. Its highest vector lifts to the unique highest line established by k2V/k2Vd. This discharges the explicit K-type shift premises of #680 and #683 in the conventional BesselNVG reconstruction; it retains the earlier D05 results, source gap/lattice hypotheses and standard compact representation theory. No new original-source Lean replay or independent certification is claimed.

## 63. Quadratic nilpotent chart and absolute packet interchange

[PR #688](https://github.com/grandchallenge/MATHFORGE/pull/688) reconstructs the local packet construction from 34 archive-matched source files. In paired Witt coordinates the Hermitian form has outer identity pairings and middle signature D. Write the level-triangular radical element as

$$
m=\begin{pmatrix}A&B&C\\0&I&E\\0&0&F\end{pmatrix}.
$$

Unitarity gives $A^*F=I$, $B^*F+DE=0$ and $C^*F+F^*C+E^*DE=0$. Hence A upper unitriangular, B arbitrary and K skew-Hermitian are free coordinates, with

$$
\begin{aligned}
F&=(A^{-1})^*,& E&=-DB^*F,\\
M&=K-\tfrac12 E^*DE,& C&=AM.
\end{aligned}
$$

Conversely recover $M=F^*C$ and $K=(M-M^*)/2$. The chart and inverse are polynomial in real coordinates. For a fixed left multiplier with subscript zero, the new A and B are $A_0A$ and $A_0B+B_0$. The change in row a only involves rows c>a. Moreover

$$
M'=M+F^*F_0^*(B_0E+C_0F).
$$

The skew-coordinate translation depends on A and B, not K. Ordering rows in decreasing order followed by skew coordinates gives a triangular translation shear with unit real Jacobian. Coordinate Lebesgue measure pushes forward to Haar up to finite positive scale. The dimension is $d=2r^2+2rk+r$. Since every entry is bounded by the operator norm and $M=F^*C$, the source obtains

$$
1+\|\Phi^{-1}(m)\|_\infty\le(r+2)\|m\|^2.
$$

The prescribed $N_H=4n^2\sqrt{2(r+1)}$ satisfies $N_H/2>d$. The inverse-power integral over N is bounded by a finite constant times the integral of $(1+\|t\|_\infty)^{-N_H/2}$ over real d-dimensional coordinates. This proves NIntDecay at the actual exponent, avoiding the coarser polynomial-logarithm volume estimate.

Let $c(y)=\langle\sigma(x_0)w,\sigma(y)w\rangle$ and $J_c=\int_G|c(y)|\|y\|^{N_H}\,dy$, finite by the earlier weighted coefficient result. A compact reproducer alpha gives $c(y)=\int_G\alpha(g)c(yg)\,dg$. On its support, the inverse norm is bounded by L and the kernel by a, so left Haar change of variables gives $|c(y)|\|y\|^{N_H}\le aL^{N_H}J_c$. For $y=hmx$, the inverse relation in the unitary Hermitian form gives $\|m\|\le K_W\|y\|\|x\|$, with $K_W$ bounding compact inverse norms. The integral of the norm of the packet integrand is bounded by a finite constant times $\|x\|^{N_H}$ (ABound). Local boundedness gives a common integrable majorant for continuity.

The compact stabilizer normalizes N, fixes its character and preserves its Haar measure because a continuous positive scaling character of a compact group is trivial. N is unimodular. For right multiplication by $h_0m_0$ in S, substitute $h'=hh_0$ and $m'=h_0^{-1}mh_0m_0$. Product Haar is preserved, and the conjugate character and inverse compact action give $A(h_0m_0x)=\psi(m_0)\pi(h_0)A(x)$. The packet norm and infimum norm $q(x)=\inf_{s\in S}\|sx\|$ descend to the quotient.

Retain the source quotient unfolding measure witness with finite positive scale $C_S$. With $a(x)=\int_S|c(sx)|\,ds$, the weighted L1 bound follows from $\|A(x)\|\le\|\xi\|a(x)$ and $q(x)\le\|sx\|$. For L2, unfold one factor of the nonnegative invariant a to obtain

$$
\begin{aligned}
\int_{S\backslash G}a(x)^2\,d\nu(x)
&=C_S\int_G|c(y)|a(y)\,dy\\
&\le C_SC_aJ_c<\infty.
\end{aligned}
$$

Here ABound gives $a(y)\le C_a\|y\|^{N_H}$. Actual BesselNVG gives a nonzero packet value, continuity gives a positive norm on a nonempty open neighborhood, and nonnegative indicator unfolding gives positive quotient measure for the norm superlevel. Thus normalization is legitimate.

For any measurable reproducing kernel beta with finite weighted L1 norm, the absolute joint integral over G and the stabilizer is bounded by

$$
C\|x\|^{N_H}\int_G|\beta(g)|\|g\|^{N_H}\,dg.
$$

Bochner Fubini and bounded linear evaluation of the vector reproduction identity give $\int_G\beta(g)A(xg)\,dg=A(x)$. This applies to the compact reproducer and the formal-degree kernel by Schur orthogonality and weighted decay. All identities survive normalization. The source WlocExists construction is therefore reconstructed in its stated scope. Section 64 reconstructs BesselOfW for the given local function by a convolution-projector route, without the stronger DecInf estimate. Independent multiplicity one is still needed for unconditional global WuWeighted; no FoldOK closure follows yet.

## 64. Identification by the formal-degree convolution projector

[PR #691](https://github.com/grandchallenge/MATHFORGE/pull/691) reconstructs the actual large-gap instance of BesselOfW, from 21 archive-matched source files. The original proof uses DecInf, DecLow, discrete_series_form_one and bow_core. The alternative below only needs the integrable formal-degree kernel, source quotient witness, unitary square-integrable representation, smoothness of its lowest vector and local Sobolev estimates. It does not prove the original general infinitesimal-decay or rank-one period identities.

The source measure nu is an ambient representative satisfying nonnegative unfolding. Testing the complement of G shows concentration on G. Local smooth quotient sections tau on open U give test functions $f(s\tau(b))=\eta(s)\phi(b)$ with $\eta$ compactly supported and of subgroup integral one. Their fibre integrals are phi, so unfolding determines the pushforward measure on the quotient and gives its right invariance from right Haar invariance on G. No invariance of the ambient representative is assumed. Let E be the Hilbert space of square-integrable equivariant sections with this quotient measure. Right translation R is unitary and strongly continuous by local section approximation. For a compact K in G, a nonempty fibre of K lies in a right translate of $S\cap KK^{-1}$. Consequently, with $M_K=\mu_S(S\cap KK^{-1})$,

$$
\int_K\|F(x)\|^2\,dx\le M_K\|F\|_E^2.
$$

Thus quotient square integrability controls local square integrability of lifts on G.

Let $P(g)=d_\sigma\overline{\langle w,\sigma(g)w\rangle}$ for the actual unit lowest vector. This is the source eFun, including its precise Haar-dependent formal degree. By weighted coefficient decay P belongs to L1. With convolution defined using left Haar, Schur orthogonality gives

$$
P*\delta_t*P=\langle w,\sigma(t)w\rangle P.
$$

Indeed the integrand divided by $d_\sigma^2$ at y is the product of the conjugate coefficient $\overline{\langle w,\sigma(g)w\rangle}$ and $\langle\sigma(y)w,\sigma(g)\sigma(t)w\rangle$. Square integrability and Cauchy-Schwarz ensure absolute integrability, and orthogonality gives the identity. Taking t equal to the identity proves idempotence. Unitarity gives self-adjointness under the convolution involution. The bounded integrated action $Q=R(P)$ satisfies $Q^2=Q$ and

$$
QR(t)Q=\langle w,\sigma(t)w\rangle Q.
$$

The given W has positive finite quotient squared norm and pointwise absolute P-reproduction. The local lift estimate gives integrability in ordinary local L2 of the integrated translates, bounded by $M_K^{1/2}\|W\|_E\|P\|_1$. On compact K this also bounds joint absolute L1. Fubini and the pointwise reproduction imply QW=W as a quotient Hilbert vector. Therefore

$$
\begin{aligned}
\langle R(x)W,R(y)W\rangle_E
&=\|W\|_E^2\langle\sigma(x)w,\sigma(y)w\rangle.
\end{aligned}
$$

The matching of finite orbit sums is well defined by this Gram identity. Irreducibility gives density of the original orbit span, so the rule $J(\sigma(x)w)=R(x)W$ extends to a bounded intertwiner with $\|Jv\|_E=\|W\|_E\|v\|$.

Evaluation on E itself is not defined at a point. For smooth v, the iterated right-action derivatives of Jv are J applied to the corresponding derived vectors. Continuous lifting to local L2 identifies these derivatives with weak derivatives on G, by testing difference quotients against smooth compactly supported functions and changing variables with Haar. In a compact coordinate chart, ordinary derivatives are bounded combinations of the invariant derivatives, including lower-order terms. A smooth cutoff and local Sobolev embedding give a unique smooth lift $F_v$ and, for an integer j larger than half the real group dimension,

$$
\|F_v(1)\|\le C\|W\|_E\sum_{|I|\le j}\|d\sigma(X_I)v\|.
$$

The words are from a fixed real Lie algebra basis, including the empty word. The usual Fourier proof of this bound uses Cauchy-Schwarz with the integrable inverse Sobolev weight. Higher orders give all derivatives. Representatives agree on overlapping charts since continuous equality almost everywhere implies equality everywhere. The equivariance of the lift and the intertwining identity therefore hold pointwise. Define B by $B(v)=F_v(1)$ on smooth vectors. This is the source IsBesselMapSm: smooth linearity, character equivariance and the finite-word continuity bound. Since the original W is continuous and Jw=W, we get $W(x)=B(\sigma(x)w)$ everywhere.

Apply the same construction to the reference packet from section 63. Proportionality by the source BesselMultOne theorem now transfers weighted integrability and the compact reproducer. This step is conditional: #660 identified the source UniqGap route through OrbitMult.uniq_of but explicitly retained independent stMFix, bounded, CutLim, decay and smooth-density obligations. Those are not discharged by the projector proof. The finite product of local L2 masses is one up to the specified positive finite quotient factor, hence each local mass is positive and finite. Global reproduction splits into local reproduction up to nonzero scalars; the local Hilbert projection identity forces each such scalar to be one. The earlier frame and Cayley changes transfer the weighted norms and kernels, with their Haar factors. Tonelli on the specified product quotient gives the global estimate, and Bochner Fubini transfers compact reproduction. This removes the BesselOfW dependency of that implication, but not the independent uniqueness or arithmetic section dependencies. No unconditional WuDecayOfGap, FoldOK or certification claim is made.

## 65. The positive kernel and regular-cell symmetry

The [source-locked reconstruction](https://github.com/grandchallenge/MATHFORGE/pull/692) matches 49 original files and separates uniqueness for the actual reproduced L2 functions from the stronger statement for all smooth Bessel maps. For orbit vectors u and v define the absolutely convergent period operator

$$
T(u,v)=\int_S\langle v,\sigma(s)u\rangle\rho(s)^*\,ds.
$$

The established coefficient decay and quadratic subgroup chart dominate this integral locally uniformly on pairs of orbit vectors. Adjoint and Haar changes give its Hermitian symmetry and covariance. With the same formal degree d as the previous section, put $K(x,y)=dT(\sigma(x)w,\sigma(y)w)$. Each column $K_y\eta=K(\cdot,y)\eta$ is an actual continuous, reproduced, square-integrable function by the packet construction. Unfolding absolute reproduction of W and using inversion in S proves

$$
\begin{aligned}
W(x)&=\int_{S\backslash G}K(x,y)W(y)\,d\nu(y),\\
\langle K_x\eta,W\rangle_{L^2}&=\langle\eta,W(x)\rangle.
\end{aligned}
$$

In particular,

$$
\langle\eta,K(x,y)\xi\rangle
=\langle K_x\eta,K_y\xi\rangle_{L^2}.
$$

These scalar coefficients form positive semidefinite Gram matrices. The columns detect every reproduced function, and at least one is nonzero by the established nonvanishing. Vanishing of all two-by-two minors is equivalent to multiplicity at most one for this space, by equality in Cauchy-Schwarz followed by the evaluation identity. Compactly smoothed orbit vectors approximate the required period coefficients: joint continuity and a compact-uniform absolute subgroup majorant justify Fubini and passage to the orbit limit. Hilbert-space convergence alone would not suffice for this step.

The general smooth-vector extension leaves are also separated out. Finite Lie derivative seminorms give a bounded linear map on a finite derivative graph; extend to its closure and precompose with orthogonal projection to obtain the finite derivative factorization. For smooth cyclic density, first smooth by a compact approximate identity, then approximate the vector in Hilbert norm, then approximate its compactly supported orbit integral by finite sums in each required derivative seminorm. The cutoff argument uses derivatives of a compact ambient bump scaled by R; nonempty cutoff derivatives vanish at the origin. Dominated convergence gives the required derivative convergence under the source L1 coefficient and bounded-orbit hypotheses. Those hypotheses themselves are not asserted here.

For the regular-cell argument, choose a middle Hermitian frame E taking the last negative unit vector to the normalized z. In that frame set

$$
b(g)=E\overline{E^{-1}gE}E^{-1},
\qquad \theta(g)=b(g)^{-1}.
$$

The automorphism b preserves the subgroup data and its Haar measure by involutivity; theta is an anti-involution. Diagonal scaling of paired flags normalizes the nonzero simple-root coefficients, after which the purely imaginary standard coefficient gives character invariance under theta. For a regular cell with complex middle parameter d0 of modulus greater than one, the middle two-direction block is

$$
\begin{pmatrix}
-\overline{d_0}&\sqrt{|d_0|^2-1}\\
-\sqrt{|d_0|^2-1}&d_0
\end{pmatrix}.
$$

This preserves the Hermitian form of signature (1,1), and its complex conjugate is its inverse. Together with the outer paired swaps it gives a theta-fixed representative. The compact subgroup U fixing the positive boost direction commutes with that representative. In the adapted frame, if a unitary block M is diagonalized by V and a is the real fixed direction, let x be V-star times a. Choose each phase p to be the conjugate of the corresponding x divided by x, using one for a zero coordinate. The unitary conjugator is

$$
L=\overline V\,\mathrm{diag}(p_j)V^*.
$$

It fixes a and conjugates M to its transpose. Thus theta sends each compact element to a conjugate by an element of U, not just by an unrestricted compact element.

Under absolute orbital integrability, the involution and exchange of subgroup variables change the compact matrix factor from pi(h) to pi(theta(h)) with the same scalar factor. Both orbital operators commute with pi(U). If Y is their difference, trace cyclicity gives

$$
\mathrm{tr}(Y^*\pi(\theta(h)))=\mathrm{tr}(Y^*\pi(h)).
$$

Integration yields $\mathrm{tr}(Y^*Y)=0$. This proves equality of the operator integrals without assuming scalarity. Compact covariance transports the identity to the regular section. The exceptional boundary circle has measure zero, so the identity gives the weighted beta symmetry once the source absolute integrability condition JCont is established.

Finally the ordinary group coefficient integral is evaluated by Schur orthogonality, with absolute double-subgroup integrability following from the product of the two absolute period integrals. The conjugate-representation dichotomy gives either orthogonality or an antiunitary swapping coefficient vectors. If the source limit bridge identifies beta with a nonzero multiple of betaInf and betaInf with that unregularized integral, the symmetry transfers to products of period operators. Compact Schur orthogonality then yields either zero or a separability identity of the form

$$
\kappa(A,B)\overline{\kappa(E,F)}
=\alpha(A,F)\gamma(B,E).
$$

Fix a nonzero entry on the left and divide: the scalar period matrix is an outer product, giving the requisite minors. This last implication is conditional. No claim that the regularized-limit hypotheses follow from Schur orthogonality is made.

## 66. The regularization and flag-majorant bridge

[Detailed reconstruction, Forge #696](https://github.com/grandchallenge/MATHFORGE/pull/696), with 49 byte-matched source identities. This is conventional mathematical reconstruction, not an additional original-source Lean replay.

For the two subgroup dilation parameters, write the compactly supported averaged integrand as $B_p(t)$. The Jacobian exponent for each dilation is

$$
\kappa=\sum_{i=0}^{r-1}2(2(r-i)+k)(r-i).
$$

This follows by counting the real weights of the triangular, rectangular and skew-Hermitian coordinates. It agrees with the cell-weight scaling. Applying $(1-\partial_1^2)(1-\partial_2^2)$ and integrating by parts gives the two inverse-square character weights. Under CoefBound and XiInt these dominate the regularized integral uniformly on compact positive parameter sets.

Frequency averaging is performed before the potentially nonabsolute double subgroup integration. With the source IntFormula normalization, unfolding the averaged squared orbital norm gives the regularized pairing. Fatou's lemma and continuity give a bounded orbital map at every positive parameter. The fifth derivative controls dilation differences in the fourth-derivative norm. Taking a sequence from the full-measure equality set and polarizing proves

$$
\beta_\tau(F,F')=\beta_{\infty,\tau}(F,F').
$$

When the unregularized group coefficient integrand is integrable, its continuous Fourier integral has the same test averages. This identifies the regularization at the required character parameter without an unproved pointwise convergence assumption.

The scalar CH and TailFin induction is driven by the exact identity (with $K$ the radial integral on the complex plane)

$$
\begin{gathered}
\mathrm{TailInt}(p,m,\alpha,\nu)\\
=K(2+\alpha+2\sum_i\nu_i)
 \mathrm{CHInt}(p,m,\nu+\alpha e_0).
\end{gathered}
$$

Completing the square in one complex coordinate and rescaling the remaining coordinates yields this identity, including its critical exponents. Polynomial sublevel bounds, the singular kernel estimate, and a slowly varying weight bound establish the source's OS scalar estimate. Ordinary Gram–Schmidt on an isotropic flag gives the exact prefix-volume factors in TLeft and TBoth. Exterior-power bounds then establish CoefStep from AAt; compact conjugation establishes XiIntStep from BAt.

For the actual mixed periods, Schur orthogonality loses $b=n^2+1$ from the available exponent $a=N_H$. The remaining decay still exceeds the quadratic inverse-chart Haar threshold:

$$
a-b>n^2>2\dim_{\mathbb R}N.
$$

Thus the mixed-period convergence does not require the stronger universal decay premise. The outstanding geometric work is AAt/AStep and BAt/inner_bound, including exact one-step Haar and flag determinant identities. IntFormula and IntNormB remain normalization premises in this reconstruction. No claim of unconditional Bessel uniqueness or of the full general adjointness package is made.

## 67. The first flag-minor bases

[MATHFORGE #698](https://github.com/grandchallenge/MATHFORGE/pull/698) reconstructs both rank-zero induction bases under their source Haar inputs GNIntSharp and NBase. For the actual group of signature $(k,1)$ and sole flag exponent $0<s<k$, a complex unit-sphere coordinate $Z$ gives the finite uniform constant

$$
C_{k,s}=\sup_{0\le t\le1}\mathbb E|1-tZ|^{-s}.
$$

The circle case uses one-dimensional angular integrability and the disk case uses the density $(1-|z|^2)^{k-2}$. Two independent compact rotations yield a uniform double average of the inverse minor bounded by $2^s C_{k,s}^2$. Both rotations preserve the Frobenius norm weight, so the source GNIntSharp exponent is sufficient without additional decay loss. The rank-zero nilpotent subgroup is a singleton; the other base follows from finite compact mass.

The [protected reconstruction](https://github.com/grandchallenge/MATHFORGE/blob/c4e0e1a0334019ce8cac42d29cad584c640e62cf/docs/handoffs/RH_A26_D05_XI_RANK_ZERO_BASES_2026_12_05.md) gives the details of the two averages. No fresh Lean replay has been made.

## 68. The Heisenberg induction closes XiExists

[Protected mathematical reconstruction, Forge #700](https://github.com/grandchallenge/MATHFORGE/pull/700). Thirty original source identities are byte-matched; the algebra was additionally checked in 120 finite-dimensional cases. The proof uses the scalar estimates of #696, the bases of #698 and standard Cartan and quotient Haar integration. It is a conventional reconstruction, not a fresh original Lean replay.

In the source order $e,V,f$, the Hermitian form exchanges the two outer null vectors and restricts to $H'$ on $V$. With $b=-[y,y]/2+it$, the Heisenberg matrix is

$$
h(y,t)=\begin{pmatrix}1&-y^*H'&b\\0&I&y\\0&0&1\end{pmatrix}.
$$

Its group law is a real translation shear; conjugation by the lower unitary group acts by $y\mapsto my$ and preserves measure. Consequently the Heisenberg and lower-group product measures give the source stabilizer and unipotent Haar recursions.

For the actual prefix vectors, use the orthonormal lower flag $v_j$, its Hermitian dual $v'_j$, and the remaining positive directions. Decompose $y$ into their coefficients $a'_j,a_j,u_i$. Changing the real coordinate to $\beta=t+\mathrm{Im}\sum_j a'_j\overline{a_j}$ preserves Lebesgue measure. Subtract the prefix combinations from the first column; the Schur complement of the remaining Gram block $I+aa^*$ gives

$$
\Delta_\ell^2=L_\ell R_\ell+|B_\ell|^2.
$$

This is FormulaF with precisely the scalar functions used in the earlier CH and OS estimates. It includes the final mixed middle vector and the $k=1$ edge case.

For one-step Haar integration the null-cone chart is $c(f+y+be)$, with $d=\dim_{\mathbb C}V$. The ambient real Jacobian is $|c|^{2d+2}$; coarea of the null constraint contributes $|c|^{-2}/2$. Hence the invariant cone measure has density proportional to $|c|^{2d}$. The complement $c=0$ is null. Quotient integration with the explicitly decomposed stabilizer gives the exact source one-step integral with this power.

For BStep, compact flag Gram–Schmidt factors the lower prefix volumes and rotates the linear character. The first scalar phase coefficient satisfies $t_0\eta'_0=[v_0,v_\star]$, a fixed nonzero number, with $|t_0|=\Delta_0(m)$. The OS bound therefore costs only a factor $\Delta_0(m)^\gamma$, equivalent to decreasing the first lower-rank exponent by $\gamma$. The source choice of positive deficits ensures the decreased vector remains in the previous induction's admissible range. Thus BAt closes.

For AStep, put $D=2d+1$. Directly computing the Frobenius norm of $w(c)L(g)h(y,t)$, followed by two ordinary real scalings, gives

$$
EInt(c,g)\le C_A\|g\|_F^{D-A}
                   \min(|c|^{-D},|c|^{-1}).
$$

The increment in the source decay threshold AB is $D+1$, so the lower-rank decay still suffices. Each singular minor of the one-step matrix factors as $c$ times its lower minor. A compact rotation of its first null vector reduces the remaining norm integral to the lower group; the prefix-volume factor is exactly the one in TLeft. Scaling the complex coordinate $c$ leaves the scalar CH integral with shifted deficits

$$
\nu_0=e_0+2\sum_{\ell\ge1}e_\ell,\qquad
\nu_\ell=-e_\ell\quad(\ell\ge1).
$$

All required prefix and prefix-plus-twice-suffix sums are strictly positive. This closes AAt at its prescribed threshold. The standard Cartan density of $U(p,q)$ is bounded by $\exp(2pq\,t_1)$ and the Frobenius norm is at least $\exp(t_1)$; the threshold $A\ge2pq+1$ therefore also supplies GNIntSharp for the rank-zero base.

Choose a single sufficiently small positive deficit vector satisfying AAt and both BAt bounds at character exponent $1/2$. The flag translation and compact conjugation steps of #696 then give CoefBound and XiInt at exponent $2$. This establishes the actual XiExists premise. The regularized pairing still needs the distinct two-sided IntFormula and IntNormB; no unconditional Bessel multiplicity-one theorem or certification follows yet.

## 69. Exact two-sided Haar normalization and actual reproduced Bessel uniqueness

[Protected reconstruction, Forge #702](https://github.com/grandchallenge/MATHFORGE/pull/702). Twenty-seven original source identities matched; 72 finite-dimensional diagnostics checked the section, residual stabilizer, unique recursive unipotent chart and coarea ratio. This is conventional reconstruction, not a new original-source Lean replay.

The one-step formula of #700 iterates because the Weyl swap of the removed isotropic pair commutes with the lower group. The unipotent product Haar is preserved when the lower-group factor is moved through the Heisenberg factor. Consequently the chart $n^{-1}B_c m n'$ has unique regular parameters and weight $\prod_a|c_a|^{2(Mdim_a-2)}$. Its complement is null by the successive one-step formulas. Here $m$ lies in the middle $U(k,1)$.

Choose Hermitian frames carrying the last negative unit vector to $z/\sqrt T$ and $z'/\sqrt{T'}$. Put $d=-\zeta/\sqrt{TT'}$ and $s=\sqrt{|d|^2-1}$. The source section is obtained by using the following block on the first positive and last negative directions and identity on the rest:

$$
\mu_d=\begin{pmatrix}-\overline d&s\\-s&d\end{pmatrix}.
$$

Conjugating between the two frames gives the prescribed Hermitian pairing $\zeta$. For any section obeying that pairing, both compact stabilizers act transitively on the corresponding double orbit. A pair of compact coordinates is unique modulo the common stabilizer $U(k-1)$, not unique individually.

In the negative hyperboloid coordinates $(v,b)$, the equation is $\|v\|^2-|b|^2=-T'$. The radial volume factor in $\mathbb C^k$ is $R^{2k-1}$, and coarea supplies the factor $1/(2R)$. With $\zeta=-\sqrt T b$ the invariant density is

$$
\frac{1}{2T^k}(|\zeta|^2-TT')^{k-1}\,d\zeta\,d\Omega.
$$

The boundary $v=0$ is null even for $k=1$. Compact Haar pushes forward to the sphere measure, up to a fixed positive constant. Quotient Haar integration over the stabilizer of $z'$ therefore yields RankOneInt. Commuting middle factors across $B_c$ and conjugating the two unipotent variables by compact elements leaves their Haar measures unchanged. Tonelli gives exactly the source IntConst:

$$
\int_G F\,d\mu_G
=C\int b(c,\zeta)\int
 F(h^{-1}n^{-1}g_q n'h')\,d\mu_{SS}\,dq .
$$

The constant $C>0$ is finite and depends only on the prescribed measures. Its reciprocal is the unique scalar normalizing the group Haar to IntFormula; uniqueness follows by testing a relatively compact group neighborhood of positive mass. This proves IntNormB, rather than assuming arbitrary Haar is already normalized.

The Xi majorant from #700 and the regularization estimates of #696 now have their exact integration premise. For fifth-order coefficient classes we obtain $\beta=c_{\rm Norm}\beta_\infty$, with the same positive constant for all pairs. Absolute orbital integrability almost everywhere follows by applying the normalized measure formula to the absolute coefficient norm. This supplies the JCont premise of the symmetry argument in #692.

For the actual smoothed orbit vectors and their twisted coefficients, the derivative decay exponent is $a=N_H=4n^2\sqrt{2(r+1)}$. The mixed-period argument loses $b=n^2+1$; the remainder satisfies $a-b>2\dim_{\mathbb R}N$. Thus the separately evaluated Schur coefficient pairing is integrable on the subgroup product. We do not assume an absolutely convergent unregularized triple integral or the stronger general threshold $4n^3$.

The regular-cell symmetry and group Schur calculation identify the operator pairings, canceling the common nonzero normalization and formal degree. Compact Schur orthogonality then gives, in the equivalent-representation branch, a scalar separability identity

$$
\kappa(A,B)\overline{\kappa(E,F)}
=\alpha(A,F)\gamma(B,E).
$$

If a scalar period is nonzero, fix that second pair and divide. All two-by-two minors vanish. In an inequivalent branch the periods vanish directly, so the same minor identity holds. Compact approximate identities transfer the minors from smoothed vectors to actual orbit vectors by the absolute subgroup majorant. The positive evaluation kernel of #692 therefore has rank at most one; the nonzero reference packet of #688 makes it exactly one.

This closes actual reproduced quotient $L^2$ uniqueness and discharges the retained uniqueness premise in the weighted transfer of #691. The specified product quotient witness and finite tensor data remain hypotheses. Under those hypotheses the given local factors inherit the reference packet's weighted integrability, and Tonelli gives the global weighted integral and absolute compact reproduction. No general ThmM, full adjointness package, arbitrary-smooth-map BesselMultOne or certification is asserted.

## 70. Arithmetic lattice separation, multiplicity and the bounded real section

[Protected reconstruction, Forge #704](https://github.com/grandchallenge/MATHFORGE/pull/704). Thirty-two original archive source identities matched. The following is a conventional reconstruction using standard Dedekind lattice theory, the Minkowski embedding and theorem, and matrix polar decomposition.

Write $O=\mathcal O_E$ for the ring of integers of the CM extension $E/F$, and $f=[F:\mathbb Q]$. The finite adelic lattice at $x$ is

$$
\Lambda_x=E^n\cap x_f L_f .
$$

The source full, finitely generated lattice $L$ is Hermitian self-dual by hypothesis. Clearing the finite denominators of the adelic transformation places $\Lambda_x$ between $mL$ and $m^{-1}L$. The primary decomposition of the finite quotient recovers each prescribed local lattice as the completion of this intersection. Duality commutes with completion for finite projective modules; since $x_f$ preserves the Hermitian form, $\Lambda_x$ is self-dual as well. This argument does not assume that the lattice is free over the ring of integers.

For an admissible rank $j$ submodule $B$, choose independent spanning vectors $b$ in $B$ and let $i=[B:Ob]$. Let $C_v$ be the matrix of these vectors in the source archimedean coordinates. Its height is

$$
H_x(B,b)=\frac{\prod_v\det(C_v^*C_v)}{i}.
$$

The real covolume of the embedded lattice in its span is $c_E^j H_x(B,b)$, where $c_E$ is the covolume of $O$ in the selected complex embeddings. In particular there is exactly one index in the denominator: complex exterior volume is squared when interpreted as real volume. Minkowski's first theorem yields a nonzero vector of squared length at most a fixed multiple of $H_x(B,b)^{1/(fj)}$. The shortest nonzero vector of the full discrete lattice is bounded away from zero, so the infimum defining $\tau_1(x)$ is positive. Local changes of archimedean coordinates have singular values uniformly near one; the exterior power $j$ cancels in the size root. The finite lattice is locally constant because its stabilizer is open. These observations prove continuity and the translation inequality

$$
\tau_1(x)\le \tau_1(x(g,1))\,\mathrm{normInf}(g)^{1/f}.
$$

The core separation argument works for a nonzero map $\delta:\Lambda_y\to\Lambda_x$ of any rank $j$. Let $U=(\ker\delta)^\perp$ for the Hermitian form. Choose vectors $u_c$ in $\Lambda_y$ whose images form a basis of the image, and a basis $b'_a$ of $U$ drawn from $\Lambda_y\cap U$. The image lattice and the saturated annihilator lattice have indices $i_1,i_2$ relative to these bases. Define $M_{ac}=h(b'_a,u_c)$. The pairing of $U$ and the quotient by the kernel is perfect. Let $R$ be the coordinate lattice of the image and $Q$ the conjugate row-coordinate lattice of the annihilator. Self-duality of $\Lambda_y$ gives the exact equality

$$
QM=R^\vee.
$$

Here the dual is taken for the ordinary row-column pairing. Local elementary divisors show $[O^j:R^\vee]=[R:O^j]$. Thus multiplying by $M$ and taking indices gives

$$
|\mathrm{Norm}_{E/\mathbb Q}\det M|
=[O^j:O^jM]=i_1i_2.
$$

This establishes the source index inequality, in fact with equality.

At each complex place let $A_v$ be the coordinate matrix of $\delta$, $C_v$ the input columns and $D_v$ the annihilator columns multiplied by the signature matrix. Then $\ker D_v^*=\ker A_v$, and $D_v^*C_v=\phi_v(M)$. Orthogonally projecting the input onto the column space of $D_v$ before applying $A_v$ does not change its image. The exterior norm estimate therefore gives

$$
\det((A_vC_v)^*A_vC_v)\det(D_v^*D_v)
\le \|A_v\|_F^{2j}|\phi_v(\det M)|^2.
$$

Multiplying over places and dividing by the two indices cancels the field norm. Taking roots gives the exact separation

$$
(\tau_1(x)\tau_1(y))^f\le\prod_v\|A_v\|_F.
$$

For two distinct rational matrices satisfying the finite-place stabilizer condition, their difference maps $\Lambda_y$ into $\Lambda_x$. The separation above shows a distance at least $\rho=\tau_1(x)\tau_1(y)$ at some place. The Cartan bound gives a Frobenius radius $R_v=\sqrt n e^{r_v}$. Products of open balls of radius $\rho/2$ centered on the rational matrices are disjoint and contained in products of balls of radius $R_v+\rho/2$. Volume comparison yields

$$
|S|\le\prod_v(1+2R_v/\rho)^{2n^2}
\le
\left(\frac{3\sqrt n}{\tau_1(x)\tau_1(y)}\right)^{2n^2f}
e^{2n^2\sum_v r_v}.
$$

This is LatCount with the exact constant. The polar decomposition identifies Cartan distance with the Euclidean norm of the logarithmic singular values. Exterior-power submultiplicativity and convex majorization give its triangle inequality. Choosing a single reference rational element in each nonempty finite count set reduces multiplicity to LatCount at $(x,x)$ with doubled radii. Hence

$$
\mathrm{mult}(\mathrm{Om}(r,K'),x)
\le C_\Omega(r)\tau_1(x)^{-4n^2f}.
$$

The finite projection of a compact adelic set has a finite cover by right cosets of the open lattice stabilizer. Its archimedean projection has bounded Cartan radii. This proves OmCover. Right translation of the counting set preserves multiplicity, and finite unions are subadditive. Taking the positive minimum of $\tau_1$ on a fixed compact set of base points and applying the translation inequality gives MultPoly with exponent $4n^2$. This is no larger than the source weight $N_1$ when a negative signature is present; in the definite case the operator norms are one. No uniformity in the arithmetic family is inferred.

For SinfSection, use the actual closed real stabilizer $S=NH$. The unipotent chart is unimodular, $H$ is compact, and conjugation by $H$ preserves unipotent Haar. Thus the pushforward of the specified product Haar by multiplication is two-sided Haar on $S$. For a compact $C$ in the real group put $C'=C\cap S$. Choose a compact identity neighborhood $V$ and a countable cover $W_i=(\mathrm{int}\,V)g_i$. Set

$$
O_i=SW_i,\quad P_i=C'W_i,\quad
A=\bigcup_i\left(P_i\setminus\bigcup_{j<i}O_j\right).
$$

The indicator $a=1_A$ is measurable. If an orbit first meets $W_i$ at $tx$, then every $ctx$ for $c\in C'$ belongs to $A$. Any other representative $sx$ in $A$ must belong to the same first-index layer. Taking its quotient with $tx$ shows $st^{-1}\in C'VV^{-1}\cap S$. Right invariance therefore bounds every fibre integral by the finite constant

$$
\int_{N\times H}a(nhx)\,d\mu_N\,d\mu_H
\le\mu_S(C'VV^{-1}\cap S)=B.
$$

This constructs the required section without a measurable choice of the witness $t$ and without using arithmetic unipotent cocompactness merely to prove right invariance.

The weighted function $w=\|W_u\|\nu_{\rm Inf}^{N_1}$ is invariant under the real stabilizer, nonnegative and measurable. The prescribed quotient unfolding now gives

$$
\int_{G_\infty}w(x)a(x)\,dx
\le B\int_{S\backslash G_\infty}w(x)\,d\nu_Q(x)<\infty
$$

using #702. For IUnfold we still require compact adelic rational reduction SCompact and the other specified level, column, equivariance and quotient witnesses. Given those, the approximate norm minimizer and the real-section witness can be chosen separately; compact reduction supplies a rational translate in the finite compact support with $a=1$. The resulting rational orbit-sum majorant unfolds to the finite weighted section integral times the finite-place Haar mass. Thus the source IUnfold implication is established with its retained premises; FoldOK and the uniform global and selected-family estimates are not yet independently reconstructed.

## 71. Compact adelic reduction of the rational stabilizer

[Protected reconstruction, Forge #706](https://github.com/grandchallenge/MATHFORGE/pull/706). Thirty-three original archive members byte matched. The following proof uses the actual source flag, level and Hermitian form. It replaces the polynomial Cayley coordinate reduction by finite exponential and logarithm coordinates and gives class finiteness using positive-definite trace lattices.

Write $r=r_S$, $n=2r+k+1$. The source rational vectors $e_a,f_a$ form hyperbolic pairs, and $z$ is orthogonal to them with norm $-T$. Put $U=\langle e_a\rangle$, $U'=\langle f_a\rangle$, $W_0=(U+U')^\perp$ and $W=W_0\cap z^\perp$. These are rational direct summands; $W_0=Ez\perp W$. The supplied orthonormal complement frame and dimension identity show that $W$ is positive definite at every infinite place. The pointwise stabilizer of the fixed frame is $H=\mathrm U(W)$, extended by identity on the other summands.

Over any algebra over $F$, use the Hermitian scalar algebra obtained by extension from $E$. The stabilizer $S$ consists of unitary elements satisfying $(g-1)e_a\in\langle e_b:b<a\rangle$ and $(g-1)z\in U$. The subgroup $N$ satisfies additionally $(g-1)U^\perp\subset U$. These are exactly the real and finite source conditions: the hyperbolic duals identify $U^\perp=U+W_0$ even over the finite scalar ring. In the ordered blocks $U,W_0,U'$ the matrix of $g$ is upper triangular by blocks. Its first diagonal block $A$ is unitriangular, the last is $(A^*)^{-1}$ and the middle block $B$ is unitary with $Bz=z$. Removing the identity extension of $B|_W$ leaves an element of $N$. The middle-block map has kernel $N$ and is split by $H$, so

$$
S=N\rtimes H=HN=NH .
$$

This is valid over the rational field and over both adelic components. Rational points satisfying the source conditions have their rational factors in these groups, by injectivity of the embeddings. Thus the source rational subgroup $S_{\rm rat}$ is the diagonal $S(F)$, and the subgroup Gam is the diagonal $H(F)$. The subgroup closure in the definition is algebraic, not a claim of topological density.

For the unipotent group grade the basis by assigning levels $a,r,2r-a$ to $e_a,W_0,f_a$. Let $P_d$ consist of matrices lowering the level by at least $d$. The Gram matrix pairs complementary levels, so its adjoint preserves $P_d$. Products satisfy $P_iP_j\subset P_{i+j}$, and $P_{2r+1}=0$. The preceding block equations identify $N$ with the unitary locus in $1+P_1$. The skew-adjoint spaces

$$
\mathfrak n_d=\{Y\in P_d:Y^\dagger=-Y\}
$$

are linear over $F$, and their defining kernels commute with scalar extension. The polynomial maps

$$
\exp Y=\sum_{j=0}^{2r}\frac{Y^j}{j!},
\qquad
\log(1+A)=\sum_{j=1}^{2r}\frac{(-1)^{j+1}A^j}{j}
$$

are inverse on the corresponding nilpotent matrices, by the truncated one-variable identities. Adjoint takes the exponential to its inverse exactly for skew-adjoint logarithms. Consequently the maps identify $\mathfrak n_d$ with the group $N_d=N\cap(1+P_d)$; on successive quotients the group law is addition. The construction works in characteristic zero over the finite adelic algebra, with no assumption that these polynomials preserve an integral model without clearing denominators.

The source congruence subgroups give the usual finite matrix topology. Indeed for some positive integer $b$ the completed lattice lies between $b\widehat O_E^n$ and $b^{-1}\widehat O_E^n$. If both a unitary matrix and its inverse differ from identity by entries in $b^2 q\widehat O_E$, the differences carry the completed lattice into $q$ times itself, so the matrix belongs to $K_g(q)$. Conversely membership in $K_g(q)$ bounds the difference entries by $(q/b^2)\widehat O_E$. The inverse is the Gram adjoint. These comparisons show equality of the identity neighborhood bases, and the lattice stabilizer is compact by the closed unitary and lattice-preservation conditions in a bounded product of local integral matrix spaces.

All the reference vectors defining $K_2$ are in the finite lattice, and the modulus $g$ is positive. Thus the principal subgroup $K_g(g)$ is contained in $K_2$ directly from the congruence conditions. It is compact open. We use the smaller subgroup

$$
K_*=x_uK_g(g)x_u^{-1}
$$

rather than require character multiplicativity to obtain compact representatives. Given the source level-subgroup-character premise, $K_2$ is itself compact open, and the corresponding subgroup $K_u$ of $H_f$ contains $H_f\cap K_*$.

For finite-place density, a finite adelic scalar lies in $D^{-1}\widehat O_F$ for some positive integer $D$. To approximate it in a neighborhood modulo $m\widehat O_F$, multiply by $D$ and choose an integral representative modulo $Dm$ by the Chinese remainder theorem. Dividing back by $D$ gives a rational approximation. Applying this in a rational basis of $\mathfrak n_1$ and taking the polynomial exponential proves NDenseAt: the approximating element is a diagonal rational unitary point, in the actual nilradical at both components.

For real cocompactness, choose rational linear complements $L_d$ to $\mathfrak n_{d+1}$ in $\mathfrak n_d$. In a basis of each $L_d$, multiply the ring-of-integers lattice by a sufficiently divisible integer $m$. One integer works for the finitely many basis vectors, factorial denominators and congruence conditions: both $\exp Y-1$ and $\exp(-Y)-1$ then have entries sufficiently divisible to place the finite component of $\exp Y$ in $K_*$. Let $\Gamma_N$ be the real projection of the rational unipotent subgroup at this principal level. It lies in the actual NOinf, and it is discrete since compact finite components bound all rational denominators and the Minkowski embedding of the resulting fractional lattice is discrete.

The embedded integral lattice in $L_d$ has a compact fundamental parallelepiped $Q_d$ at infinity. For $x\in N_d(\infty)$ reduce the projection of its logarithm modulo that lattice, writing it as $Y+Z$ with integral rational $Y$ and $Z\in Q_d$. On the successive quotient the group law is additive, so

$$
x=\exp(Y)x'\exp(Z),\qquad x'\in N_{d+1}(\infty).
$$

Iterating through the finite filtration, with rational factors collected on the left and compact remainder factors on the right in reversed order, gives

$$
N_\infty=\Gamma_N C_N,\qquad
C_N=\exp(Q_{2r})\cdots\exp(Q_1).
$$

This proves NOCocompact at the prescribed level, not merely for unrestricted rational points. If $r=0$, the group is trivial and the compact remainder is the identity.

We next establish finite classes for the definite unitary group $H$. Fix a full ring-of-integers lattice $M$ in $W$. For a finite adelic point $h_f$ define

$$
M(h_f)=W\cap h_f\widehat M.
$$

The completion and Chinese remainder argument from #704 recovers the exact local lattices from this rational intersection. Choose a positive integer $a$ so that the positive-definite trace form

$$
B(w,w')=a\,\mathrm{Tr}_{E/\mathbb Q}h(w,w')
$$

is integral on $M$. The same form is integral on every $M(h_f)$ because its local values are integral and the finite component preserves the Hermitian pairing. Their Euclidean covolumes for $B$ are constant: at each rational prime the determinant of the underlying rational-linear unitary transformation is the field norm of its determinant, hence one. In split places the conjugate factors must be taken together. Factoring the finite indices of a common lattice intersection over rational primes shows equality of global covolumes.

The shortest nonzero length in the trace metric is therefore bounded below by one. Minkowski's second theorem bounds the largest successive minimum in terms of the common covolume and dimension. Choose independent vectors of bounded length; their integral span has uniformly bounded index in the full lattice by volume comparison. A superlattice of the integral coordinate lattice of index at most $J$ is contained in the lattice obtained by dividing by $J!$. There are finitely many such superlattices, and choosing a basis of each gives uniformly bounded integral bases for the original trace lattices.

The integral Gram matrices in these bases have bounded entries. The integral matrices describing multiplication by a fixed integral basis of $O_E$ also have bounded entries: the real basis matrices and their inverses are uniformly bounded, the latter because the absolute determinant is fixed. There are finitely many simultaneous Gram and action data. Identical data yield a rational-linear trace isometry commuting with $O_E$, hence an isometry linear over $E$. Preservation of the trace pairing after multiplication by arbitrary elements of $E$, and nondegeneracy of the field trace, imply preservation of the original Hermitian form. This proves finiteness of the Hermitian lattice classes without a free $O_E$ basis hypothesis.

The finite stabilizer of $\widehat M$ is compact open by the same lattice comparison as above. Equality of completed lattices identifies its double cosets with the Hermitian lattice classes. Intersecting this compact open stabilizer with $H_f\cap K_*$ has finite index, so refining the finite classes yields a finite cover

$$
H_f=\bigcup_{j=1}^J H(F)_f h_j(H_f\cap K_*).
$$

This gives ClassFin for the actual $K_u$ whenever the level-subgroup-character premise is given. No uniform bound on the number of classes over the arithmetic family is asserted.

To assemble SCompact, set

$$
C_H=\bigcup_j h_j K_*,
\qquad C_S=(C_N H_\infty)\times(K_*C_H).
$$

These are compact. For $y=(y_i,y_f)\in S_\infty\times S_f$, write $y_i=h_i n_i$ and $y_f=h_f n_f$. Choose diagonal rational $\eta\in H(F)$ such that $\eta_f^{-1}h_f=h_j\kappa=a_f$, with $\kappa\in H_f\cap K_*$. Put $a_i=\eta_i^{-1}h_i$. By normality of $N$,

$$
\eta^{-1}y=(m_i a_i,m_f a_f),
\quad m_i=a_i n_i a_i^{-1},\quad
m_f=a_f n_f a_f^{-1}.
$$

Finite density gives a diagonal rational $\nu\in N(F)$ with $\nu_f^{-1}m_f\in K_*$. Real cocompactness then gives diagonal rational $\gamma\in N(F)$ with $\gamma_f\in K_*$ and $\nu_i^{-1}m_i=\gamma_i c_N$, for some $c_N\in C_N$. Therefore

$$
\begin{aligned}
\sigma&=\eta\nu\gamma\in S_{\rm rat},\\
c&=(c_Na_i,\gamma_f^{-1}\nu_f^{-1}m_fa_f)
\in C_S,\qquad y=\sigma c .
\end{aligned}
$$

The real remainder belongs to $C_N H_\infty$ and the finite remainder to $K_* C_H$, since $K_*$ is a subgroup. This proves the actual compact-reduction proposition. No commuting of the rational factors is used. The finite approximation precedes the real reduction so that the latter can correct the potentially large real component introduced by the former.

For ColBound, evaluate a given column $T$ on the finitely many representatives $h_j$. This gives bounded linear functionals $L_j$ on the specified finite-dimensional representation space. For $h_f=\eta_f h_j\kappa$ with $\kappa\in K_u$, covariance gives

$$
T(\xi)(1,h_f)
=\psi_K(\kappa)L_j(\pi_{\rm Rep}(\eta_i^{-1})\xi).
$$

The level character has absolute value one and the real representation is unitary. Thus the maximum of the finitely many functional norms gives the required bound for this $T$.

The finite additive character is unit modulus on the entire scalar ring: multiplying any finite adele by a sufficiently divisible positive integer makes it integral, so its character value raised to that power is one. This proves PsiUnit. For rational unipotent elements the character arguments are obtained from the single rational scalar

$$
a=\frac{1}{g}\sum_{b=0}^{r-1}
h(f_b,\nu\,\mathrm{nxt}(e,z,b)).
$$

The finite value is the character of the finite inclusion of $a$ and the infinite value is the source $\psi_{E,\infty}(a)$, by transport of the Hermitian pairing. Their product is one by the specified rational character identity. This proves PsiProd.

The diagonal rational subgroup is countable and discrete: bounded finite denominators give a discrete Minkowski lattice in real coordinates. The ambient matrix group is locally compact, Hausdorff and second countable. Choose a countable open cover by neighborhoods $W_j$ small enough that $W_jW_j^{-1}$ meets the rational stabilizer only at identity. Then

$$
F_S=\bigcup_j\left(W_j\setminus
\bigcup_{i<j}S_{\rm rat}W_i\right)
$$

is a Borel fundamental domain in the full ambient group: each orbit meets its first neighborhood exactly once. Its rational translates are disjoint and cover the group. This gives the specified measure-theoretic SratFund.

With the previous MultPoly and SinfSection estimates, the compact-reduction hypothesis in the proof of IUnfold is now discharged. The implication in the source still takes WuDecay and PhWellDef as premises; the level character, quotient Haar and representation witnesses retain their stated roles. Given those premises in their established scope, the multiplicity-weighted integral is finite. In particular, compact reduction is not by itself a proof that the finite-level section is well defined or that it has the reproduction property.

## 72. Finite-level character compatibility and the folded test function

[Protected reconstruction, Forge #708](https://github.com/grandchallenge/MATHFORGE/pull/708). Twenty-six original archive members byte matched. We use the source HidaSetting, the completed lattice and arithmetic counting of #704, the compact reduction of #706, and the real Bessel reproduction and weighted-integrability scope established in #702 and #691.

Let $g=B.g>0$ be the source level modulus, $x=x_u$, $K=Kset$ and $M=L_f/gL_f$. The completed lattice $L_f$ is integral for its Hermitian pairing by rational self-duality and extension of scalars. The source InMod conditions are statements in $M$ over $\widehat O_E/g\widehat O_E$. Write $E_j=\langle e0_b:b<j\rangle$, $B_j=E_r+\langle bw_l:l<j\rangle$ and $Z=E_r+\langle z0\rangle$. The level $K_2$ is exactly the set of $s\in K$ satisfying

$$
(s-1)e0_a\in E_a,\quad
(s-1)z0\in E_r,\quad
(s-1)bw_i\in B_i
$$


in the quotient. Thus the difference from identity lowers the two filtrations $E_0,\ldots,E_r,Z$ and $E_0,\ldots,E_r=B_0,\ldots,B_k$. Multiplication preserves these conditions by the product expansion. On each top filtered module the inverse is a finite geometric series in $-(s-1)$, so the inverse also satisfies the conditions. No freeness or independence of the reference vectors modulo the level is needed.

Define $w0_a=\mathrm{nxt}(e0,z0,a)$, the next isotropic vector or the last vector $z0$. The source character is $\chi_2(s)=\psi_{Ef}(A(s)/g)$ with

$$
A(s)=\sum_{a=0}^{r-1} h(f0_a,sw0_a)
+\sum_{i=0}^{k-2}h(bwd_i,s\,bw_{i+1}).
$$


All reference pairings of $f0_a$ with earlier $e0_b$ or with $w0_a$ vanish modulo $g$; the pairings of $bwd_i$ with all $e0_b$ and with other $bw_j$ also vanish. These are precisely the off-diagonal Gram conditions, including the split idempotent data of the source. The identity $st-s-t=(s-1)(t-1)-1$ shows that the cross terms on $w0_a$ land in $E_a$, and those on $bw_{i+1}$ land in $B_i$. The relevant pairings vanish modulo $g$, as do the constant terms. Hence $A(st)-A(s)-A(t)$ belongs to $g\widehat O_E$ and $\chi_2$ is multiplicative by the integral-character identity. Every finite scalar has an integral positive integer multiple, so its additive-character value has finite order and modulus one.

The principal congruence subgroup $K_g(g)$ fixes all reference vectors modulo $g$, so lies in $K_2$ and has trivial character there. By the topology and lattice compactness of #706, $K_2$ is a compact open subgroup, of positive finite Haar measure; its character is locally constant. This proves LevelSubgroupCharacter and LevelSubgroupNormalized.

For integral splitting, the actual source Lam_split, transported through the coordinate identification, is

$$
L_f=\bigoplus_a\widehat I_a e_a\;\oplus\;
 L_{b,f}\;\oplus\;\bigoplus_a\widehat I_a^{-1}f_a,
\qquad I_a=\mathfrak d^{-(r-a)} ,
$$


where $\mathfrak d$ is the extension to $E$ of the absolute different of $F$, and $L_b$ is orthogonal to the hyperbolic pairs and contains $z$. Completion is exact by the finite projective lattice argument. The projection

$$
p(v)=v-\sum_a h(f_a,v)e_a-\sum_a h(e_a,v)f_a
$$


preserves $L_f$. If $nh\in K$, $n\in N_f$, $h\in H_f$, and $v\in L_f$, put $q=hp(v)$. Then $nq-q\in U$, so $p(nq)=q$. Since $nq=nhp(v)$ belongs to $L_f$, so does $q$. Hence $hv=v-p(v)+q$ belongs to $L_f$. Apply the same proof to $(nh)^{-1}=(h^{-1}n^{-1}h)h^{-1}$. Normality of $N$ implies $h^{-1}$ also preserves $L_f$, and therefore both $h$ and $n$ lie in $K$. This is KsetSplit.

Now let $n\in N_f\cap K$ and $s=x^{-1}nx$. The conjugation preserves $K$ since $x\in K$. We first prove $s\in K_2$. Only places dividing $g$ matter for this membership. At those places, the coprime multipliers in the reference-frame approximation are units, so the rational frame vectors are integral and agree with the reference vectors modulo $g$. The distinguished vector satisfies $x^{-1}z=z0$ modulo $g$. The integral dual hyperbolic coordinates give

$$
U_a\cap L_f\ \longrightarrow\ E_a
$$

in the local quotient: the coefficient of $e_b$ is $h(f_b,v)$, which is integral there. As $x$ fixes the hyperbolic pairs, $(s-1)e_a=(n-1)e_a\in U_a$ and $(s-1)x^{-1}z=x^{-1}(n-1)z\in U_r$. This gives the first two level conditions.

For the $bw_i$ condition put $v=x\,bw_i$. Its hyperbolic $f_a$ coordinates are in $g\widehat O_E$ at these places, by the reference Gram relations and the fact that $x$ fixes the pairs. Subtracting $\sum_a h(e_a,v)f_a$ gives an integral vector $v'\in U^\perp$ congruent to $v$. Therefore $(n-1)v'\in U$, and $(s-1)bw_i$ lies in $E_r\subseteq B_i$ modulo $g$. Away from $g$ the quotient by $g$ is zero. This proves the required level membership, without assuming that the rational frame is integral away from $g$.

The character calculation has a second, genuinely global part. Write $w_a=\mathrm{nxt}(e,z,a)$ and

$$
B(n)=\sum_{a=0}^{r-1}h(f_a,nw_a).
$$

For $a+1<r$, preservation of the completed lattice gives

$$
h(f_a,n e_{a+1})\in \widehat I_a\widehat I_{a+1}^{-1}
=\widehat{\mathfrak d}^{-1}.
$$

For the last root $z$ is integral and the coordinate lies in $\widehat I_{r-1}=\widehat{\mathfrak d}^{-1}$. Thus $B(n)\in\widehat{\mathfrak d}^{-1}$. Here $\mathfrak d$ is the **extended different of $F$**, not an assumed equality with the absolute different of $E$.

The finite additive character is trivial on this completed inverse ideal. Indeed for $a\in\mathfrak d^{-1}$, the rational trace $\mathrm{Tr}_{E/\mathbf Q}(a)$ is integral: its relative trace lies in the inverse different of $F$ by the integral trace pairing. The prescribed product identity for the finite and infinite characters therefore annihilates the diagonal rational element $a$. For a general finite adele in the completed inverse ideal, choose an integer clearing its denominators, approximate the resulting integral adele by an algebraic integer modulo that integer using the Chinese remainder theorem, and divide back. The original adele differs from a rational element of $\mathfrak d^{-1}$ by an integral adele. Additivity and triviality on integral adeles finish the proof of PsiDd.

At the primes dividing $g$, the preceding reference congruences give $A(s)-B(n)\in g\widehat O_E$; the $bw$ terms vanish because their differences lie in $E_r$, which the dual $bwd$ vectors annihilate. At all other primes $A(s)$ is integral and $B(n)$ belongs to the inverse different, and $g$ is a unit. Hence globally

$$
\frac{A(x^{-1}nx)-B(n)}{g}\in\widehat{\mathfrak d}^{-1},
\qquad
\chi_2(x^{-1}nx)=\psi_{\rm fin}(n).
$$

This proves UnipotentConjugateInLevel.

The simple-root sum $B(n)$ is additive on $N_f$: the product cross term on $w_a$ lands in $U_a$ and pairs to zero with $f_a$. It is invariant under conjugation by $H_f$, since $H_f$ fixes the rational frame. This gives the unipotent character homomorphism and its conjugation property. Combining these facts with integral splitting, whenever $x^{-1}nhx\in K_2$, each of $x^{-1}nx,x^{-1}hx$ belongs to $K_2$, and

$$
\chi_2(x^{-1}nhx)=\psi_{\rm fin}(n)\chi_2(x^{-1}hx).
$$

This is the exact LevelDec compatibility.

For a column $T$, define the bounded linear functional $L_h(v)=T(v)(1,h)$. The source column covariance gives $L_{hq}=\chi_2(x^{-1}qx)L_h$ whenever $q\in H_f$ and $x^{-1}qx\in K_2$. If two factorizations satisfy

$$
y_f=nhxk=n'h'xk',
$$

put $m=h'^{-1}n'^{-1}nh'\in N_f$ and $q=h'^{-1}h\in H_f$. Then

$$
x^{-1}mqx=k'k^{-1}.
$$

LevelDec shows $x^{-1}qx\in K_2$, and its character identity gives

$$
\chi_2(k'k^{-1})
=\frac{\psi_{\rm fin}(n)}{\psi_{\rm fin}(n')}
 \chi_2(x^{-1}qx).
$$

Substitution in the column covariance proves

$$
\psi_{\rm fin}(n)\chi_2(k)L_h(v)
=\psi_{\rm fin}(n')\chi_2(k')L_{h'}(v).
$$

This is PhWellDef: for $v=W_u(y_\infty)$ the formula defines a single value $\Phi_T(y)$. No measurable choice of the factors is required. The support $N_fH_fxK_2$ is clopen, being a union of cosets of the open subgroup $K_2$; its complement is also a union of such cosets. The right covariance

$$
\Phi_T(y(1,\kappa))=\chi_2(\kappa)\Phi_T(y)
\quad(\kappa\in K_2)
$$

holds on the support by multiplying $k$, and off it by the stability of its complement. On every right coset of $K_g(g)$ the function is either zero or a fixed scalar multiple of $L_h(W_u(y_\infty))$. It is thus continuous and Borel measurable.

For a rational stabilizer element write $\sigma=\nu\eta$ by RatLevi, with $\nu\in N(F)$ and $\eta\in H(F)$. The finite factors of $\sigma y$ are $\nu_f\eta_fn\eta_f^{-1},\eta_f h,k$. The real equivariance is

$$
W_u(\sigma_\infty y_\infty)
=\psi_\infty(\nu_\infty)\pi_U(\eta_\infty)W_u(y_\infty).
$$

The column law implies $L_{\eta_fh}(\pi_U(\eta_\infty)v)=L_h(v)$. The two unipotent phases cancel by PsiProd, so $\Phi_T(\sigma y)=\Phi_T(y)$. The finite support and its complement are stable under these left translations. Thus the rational covariance holds everywhere.

The exact real convolution identity in the source Wu_spec transfers through $L_h$: if $\beta(z)W_u(tz)$ is Bochner integrable and its integral equals $W_u(t)$, then

$$
\int_{G_\infty}\beta(z)\Phi_T(y(z,1))\,dz=\Phi_T(y)
$$

with absolute integrability. The finite decomposition remains fixed along this real integral, so bounded linearity of $L_h$ justifies passing it through the integral. Off the finite support the integrand is zero. Taking $\beta=X.ph$ establishes the reproduction clause of PhProps, together with the preceding measurability and covariance clauses.

For the compact reproduction inequality, take the compactly supported real reproducing kernel $\alpha$ from WuReprod, with compact support contained in $\Omega_i\ni1$ and $|\alpha|\le a$. The previous identity with $\beta=\alpha$ gives

$$
|\Phi_T(y)|\le a\int_{\Omega_i}|\Phi_T(y(z,1))|\,dz.
$$

Right level covariance preserves absolute value, and $\mu_f(K_2)>0$ is finite. Tonelli gives

$$
\int_{\Omega_i\times K_2}|\Phi_T(y\omega)|\,d\omega
=\mu_f(K_2)\int_{\Omega_i}|\Phi_T(y(z,1))|\,dz.
$$

Thus, with $\Omega_0=\Omega_i\times K_2$,

$$
|\Phi_T(y)|\le\frac{a}{\mu_f(K_2)}
\int_{\Omega_0}|\Phi_T(y\omega)|\,d\omega .
$$

Both the coefficient and $\Omega_0$ are independent of $T$ and $y$. Every larger compact averaging set preserves the bound. This is PhReprod and the local averaging condition in IsFoldDatum.

The IUnfold implication of #704 and #706 now has its previously missing PhWellDef premise. Within the established WuWeighted scope, for every column, compact $\Omega$ and measurable rational stabilizer fundamental domain $F_S$, it yields

$$
\int_{F_S}\mathrm{mult}(\Gamma,\Omega,y)|\Phi_T(y)|\,dy<\infty .
$$

The Borel fundamental domain constructed in #706 supplies the existence clause. These statements establish the actual source FoldOK under WuDecay and the prescribed HidaSetting witnesses. In the scope of #702 and #691 the weighted and compact reproduction hypotheses have the conventional reconstruction already described. Neither the full automorphic Hilbert-space inclusion InHH nor uniformity over the global arithmetic family follows merely from FoldOK; the summation and convolution-projector passage still need to be established.

## 73. Absolute Poincare convergence, Gram unfolding and InHH

[Protected reconstruction, Forge #709](https://github.com/grandchallenge/MATHFORGE/pull/709). Twenty-seven original archive members byte matched. We reconstruct the actual PoincareSeriesFinite, PoincareSeriesMemLp and PoincareSeriesInner statements, and the actual InHH and PuLinear implications using #708, the preceding large-gap coefficient integrability and the specified HidaSetting witnesses.

Let $G$ be locally compact, second-countable and Hausdorff, with left Haar measure $\mu$. Let $\Gamma$ be discrete, $S\le\Gamma$, and $D$ a transversal with unique factorization $\Gamma=SD$. The sets are countable by second countability. A discrete subgroup is closed: a sufficiently small neighborhood of identity has difference set meeting the subgroup only at identity, so its translates contain at most one group element. Consequently its intersection with each compact set is finite.

A fundamental domain $F_S$ has translates covering up to a null set and disjoint up to null overlaps. Null-measurable domains may be replaced by Borel representatives without affecting these properties because the subgroups are countable. For nonnegative measurable $f$, partitioning and left invariance give

$$
\int_G f(y)\,d\mu(y)=
\int_{F_S}\sum_{s\in S} f(sy)\,d\mu(y).
$$

If $f$ is invariant under $S$, then its integrals over any two $S$ fundamental domains agree, by partitioning one into intersections with the translates of the other and translating back. If $F_\Gamma$ is a fundamental domain for $\Gamma$, the union of $\delta F_\Gamma$ over $\delta\in D$ is an $S$ fundamental domain by the unique factorization, with the pieces disjoint up to null sets. Thus for nonnegative $f$ invariant under $S$,

$$
\int_{F_\Gamma}\sum_{\delta\in D} f(\delta x)\,d\mu(x)
=\int_{F_S}f(y)\,d\mu(y).
$$

These nonnegative unfolding identities allow infinite values before any convergence has been proved.

For a compact $\Omega$ containing identity the source multiplicity is

$$
m(x)=\sup_{y\in G}\#
 \{\gamma\in\Gamma:x^{-1}\gamma y\in\Omega\}.
$$

It is at least one by choosing $y=x$. Fixing one $\gamma_0$ from any nonempty set counted here, we have $\gamma\gamma_0^{-1}\in x\Omega\Omega^{-1}x^{-1}$ for every other counted element. Hence $m(x)$ is at most the cardinality of the discrete subgroup intersected with this compact set; it is finite at each $x$. It is invariant under left multiplication by $\Gamma$ by relabeling $\gamma$. To see Borel measurability, $m(x)\ge j$ iff there exist $j$ distinct $\gamma_i\in\Gamma$ and $t\in\Omega$ with all $x^{-1}\gamma_ixt\in\Omega$, where we may normalize $\gamma_1=1$ by replacing the original tuple with $\gamma_i\gamma_1^{-1}$. For each tuple this defines a closed condition in $G\times\Omega$, whose projection is closed by compactness of $\Omega$. There are countably many tuples. The superlevel set is therefore Borel. This addresses the supremum over an uncountable space without assuming uniformity of the multiplicity.

Let $\Phi$ be a measurable seed invariant under $S$ satisfying the FoldOK reproduction inequality

$$
|\Phi(g)|\le a\int_\Omega|\Phi(g\omega)|\,d\mu(\omega).
$$

Write $L=\int_{F_S}|\Phi|$, $M=\int_{F_S}m|\Phi|\lt\infty$ and $A(x)=\sum_{\delta\in D}|\Phi(\delta x)|$. Since $m\ge1$, $L\le M$. Left Haar invariance gives for each summand the upper bound $a\int_G1_\Omega(x^{-1}\delta^{-1}y)|\Phi(y)|\,d\mu(y)$. Sum and unfold this nonnegative integral over $F_S$. The coefficient of $|\Phi(y)|$ is

$$
\sum_{\delta\in D}\sum_{s\in S}
1_\Omega(x^{-1}\delta^{-1}sy)\le m(x),
$$

since $(\delta,s)\mapsto\delta^{-1}s$ bijects onto $\Gamma$ by inversion of the unique factorization. Tonelli gives $A(x)\le a m(x)L\lt\infty$, proving pointwise absolute convergence. The complex sum $P$ is measurable as a countable limit and independent of the transversal by invariance under $S$. Both $A$ and $P$ are invariant under $\Gamma$ because right multiplication permutes the left $S$ cosets. Applying the quotient unfolding to $|\Phi|$ and $m|\Phi|$ gives

$$
\int_{F_\Gamma} A\,d\mu=L,\qquad
\int_{F_\Gamma} mA\,d\mu=M.
$$

Multiply the pointwise bound by $A$ and integrate:

$$
\int_{F_\Gamma}|P|^2\,d\mu
\le\int_{F_\Gamma}A^2\,d\mu
\le aLM\le aM^2.
$$

These are precisely the source PoincareSeriesFinite and PoincareSeriesMemLp conclusions with their specified constants. There is no need for right invariance of Haar in these folding arguments, nor for bounded multiplicity across the quotient. In particular, $P$ has a well-defined $L^2$ class rather than a merely formal series.

For two seeds $\Phi,\Phi'$ associated to $S,S'$, take the same compact averaging region (enlarge the two witnesses by their union, which FoldOK permits). Write $P,P'$ for the series and $A,A'$ for their absolute series. The first pointwise bound gives

$$
\int_{F_{S'}}|\Phi'(x)|A(x)\,d\mu(x)
\le aLM'<\infty.
$$

By unfolding the absolute series $A'$ and using the ambient rational invariance of $A$, the left side equals $\int_{F_\Gamma}AA'$. Thus the complex pairing may be unfolded by absolute Fubini:

$$
\int_{F_\Gamma}P(x)\overline{P'(x)}\,d\mu(x)
=\int_{F_{S'}}\sum_{\delta\in D}
\Phi(\delta x)\overline{\Phi'(x)}\,d\mu(x).
$$

Choose representatives $r$ of $S\backslash\Gamma/S'$. In the orbit of $Sr$ under right $S'$ multiplication, the left-coset representatives are $rt$, where $t$ runs over representatives of $H_r\backslash S'$ and $H_r=S'\cap r^{-1}Sr$. The integrand $\Phi(rx)\overline{\Phi'(x)}$ is invariant under $H_r$. Unfold the inner sum in $t$ from $F_{S'}$ to a fundamental domain for $H_r$. Left translation by $r$ takes that domain to one for $J_r=S\cap rS'r^{-1}$. Let $F_r$ be any fundamental domain for $J_r$. First apply this regrouping to the nonnegative absolute expansion:

$$
\sum_r\int_{F_r}|\Phi(y)|\,|\Phi'(r^{-1}y)|\,d\mu(y)
=\int_{F_{S'}}|\Phi'(x)|A(x)\,d\mu(x)<\infty .
$$

The resulting complex formula is justified by absolute integrability of every term and absolute convergence of the outer sum:

$$
\int_{F_\Gamma}P(x)\overline{P'(x)}\,d\mu(x)
=\sum_r\int_{F_r}
 \Phi(y)\overline{\Phi'(r^{-1}y)}\,d\mu(y).
$$

This proves the exact source PoincareSeriesInner, with the inverse on the second seed and the stabilizer intersection in the prescribed order. The formula identifies Gram entries but does not yet imply their diagonal dominance.

For the automorphic application let $G=G_A$, $\Gamma=rr_{GF}$, and $F$ equal to B.fund. The setting supplies the Haar product and $F$ with its measurable covering and null-overlap conditions. This is FundBridge. The actual group is unimodular. At every local place the unitary algebraic group becomes a general linear group over an algebraic closure; conjugation on the matrix Lie algebra has determinant $\det(g)^n\det(g^{-1})^n=1$. Thus the local adjoint determinant is one, and the left-invariant local analytic Haar density is right invariant. For the finite restricted product, any element lies in an open subgroup which is the product of finitely many local groups with the compact integral groups elsewhere, so the product measure is right invariant there. This gives right invariance of the full adelic Haar product. In particular for every nonnegative measurable function $q$ invariant under $\Gamma$,

$$
\int_F q(xg)\,d\mu(x)=
\int_{Fg}q(y)\,d\mu(y)=\int_F q(y)\,d\mu(y).
$$

The second equality is the fundamental-domain identity, since $Fg$ is another fundamental domain. This works without assuming finite quotient volume.

For a measurable representative of an $L^2(F)$ class, a measurable extension to the group is obtained by choosing the first element of an enumeration of $\Gamma$ sending the point into $F$. Ambiguities occur only in a countable union of translates of null overlaps. The exceptional set is invariant and null, and the extension can be set to zero there. The source choice of orbit representative agrees with this selection off that set. The lift of any null set of $F$ to the group is null, and each right translate of it remains null. Therefore for a measurable invariant function $f$ representing the class $v$, the exact source right-regular specification represents $B.R(g)v$ by $x\mapsto f(xg)$ on $F$, almost everywhere for every fixed $g$. The preceding integral equality makes this translation isometric.

We now use the actual seed $\Phi_T$ of #708. Its finite character covariance passes through the pointwise absolutely convergent series:

$$
P_T(y(1,\kappa))=\chi_2(\kappa)P_T(y)
\quad(\kappa\in K_2).
$$

The source kernel is exactly

$$
e(\kappa)=\frac{1_{K_2}(\kappa)\overline{\chi_2(\kappa)}}{\mu_f(K_2)}.
$$

The positive finite volume and unitary character give $\|e\|_1=1$. The product of this kernel with the translated function is constant on $K_2$ and zero outside it, hence

$$
\int_{G_f}e(\kappa)P_T(y(1,\kappa))\,d\mu_f(\kappa)
=P_T(y)
$$

at every point. This is the finite-level reproduction, not an assertion about a substitute kernel.

For the real convolution, write $\phi=X.ph$ for the full source kernel, distinct from the compact averaging kernel used above. PhProps gives its absolutely integrable reproduction on each seed. PhInt supplies $\phi\in L^1(G_\infty)$; in the previous large-gap scope this follows from the weighted local lowest-vector coefficient bounds (weight at least one), finite formal degrees and the product formula for phInf. We do not infer PhInt from square-integrability alone. To justify the passage to the series set

$$
J(y)=\int_{G_\infty}|\phi(z)|A_T(y(z,1))\,dz .
$$

It is measurable and invariant under $\Gamma$. Using the quotient right-invariance identity and Tonelli,

$$
\int_F J(y)\,d\mu(y)=
\|\phi\|_1\int_F A_T(y)\,d\mu(y)=\|\phi\|_1 L_T<\infty.
$$

Thus $J$ is finite almost everywhere on $F$, hence on $G$ by countable rational translation and invariance. At such points it bounds the sum of the absolute convolution integrals. Absolute Fubini and the seed reproduction give

$$
\int_{G_\infty}\phi(z)P_T(y(z,1))\,dz=P_T(y)
$$

almost everywhere on ambient Haar measure. This is the precise PserRph clause; a pointwise assertion everywhere is not needed.

The remaining step concerns the actual Hilbert operators. A reproduced scalar function does not by itself identify the weak operator on equivalence classes. Suppose $v$ is represented on $F$ by a measurable function $f$ invariant under $\Gamma$, with $f\in L^2(F)$. For a measurable map $\iota:H\to G$, an integrable scalar kernel $b$ on a measure space $(H,\nu)$ and an operator $Q$ satisfying the actual weak specification,

$$
\langle u,Qv\rangle=\int_H b(t)
 \langle u,R(\iota(t))v\rangle\,d\nu(t),
$$

the source inner product is conjugate-linear in its first argument. The right-regular identity above represents the matrix coefficient by integration of $\overline{u(x)}f(x\iota(t))$ over $F$. Cauchy-Schwarz and quotient right-invariance give

$$
\int_F |u(x)|\,|f(x\iota(t))|\,d\mu(x)
\le\|u\|_2\|v\|_2 .
$$

Multiplying by $|b(t)|$ and integrating shows that the paired double integral is absolutely integrable, with bound $\|b\|_1\|u\|_2\|v\|_2$. Hence Fubini is justified. If the pointwise convolution of $f$ by $b$ reproduces $f$ almost everywhere, then

$$
\langle u,Qv\rangle
=\int_F\overline{u(x)}
\left(\int_H b(t)f(x\iota(t))\,d\nu(t)\right)d\mu(x)
=\langle u,v\rangle .
$$

Since this holds for every test class $u$, we have $Qv=v$. This is a weak-operator proof of the actual fixing implications: it does not require pointwise evaluation of arbitrary Hilbert classes or finite quotient volume.

Apply it to the real kernel $\phi$, with $\iota(z)=(z,1)$ and the operator $X.Rph$ specified by Rph_spec, then to the finite kernel $e$, with $\iota(\kappa)=(1,\kappa)$ and the operator $X.B.Re$ specified by Re_spec. The preceding reproduction and integrability identities show that both operators fix the class $v_T$ represented by $P_T$. Therefore

$$
X.B.Re\,(X.Rph\,v_T)=v_T .
$$

The source space HHX is the range of this composition, so $v_T$ belongs to HHX with preimage itself. PuFun takes its genuine $L^2$ branch, rather than the fallback zero branch. Pointwise absolute convergence, independence of representatives, square-integrability and this operator identity are all four InHH clauses. Linearity of the seed in the column $T$ passes through the absolutely convergent series and its $L^2$ class, proving PuLinear.

We have now reconstructed the global inclusion with the exact source FoldOK and PhInt hypotheses, both available in the established #664/#691/#702/#708 scope with the specified setting witnesses. The mixed Gram identity above applies to the resulting columns and different words (enlarge the compact averaging witnesses using FoldOK). This is not yet a uniform Gram estimate, injectivity assertion, dimension equality or proof of the final global bounds.

## 74. Exact identity-cell Gram normalization

The source-locked conventional reconstruction in [MATHFORGE #716](https://github.com/grandchallenge/MATHFORGE/pull/716) uses the supplied HidaSetting and Full data. All 29 source comparisons matched. It establishes the identity-cell part of the prescribed operator expansion, not FullExists or KExpansion.

For an exact left fundamental domain $\Omega$ for a discrete rational subgroup of $N$, the set of $n\in N$ with $ny\in\Omega$ is itself a fundamental domain in $N$. Comparison of translated pieces by Haar invariance gives constant fibre mass $\mu_N(\Omega)$, positive and finite for the cocompact unipotent lattices on the diagonal.

The frame identifies $H$ with the product of compact unitary groups. The supplied tensor inner-product and spanning identities give a unitary tensor-product identification of $V_\pi$. Local irreducibility implies product irreducibility by taking commuting operator blocks in one tensor factor at a time. With $d=\dim_{\mathbb C}V_\pi$, Schur averaging and the trace give

$$
\int_H \mathrm{rk1}(\pi(h)v,\pi(h)v)\,d\mu_H(h)
=\frac{\mu_H(H)\|v\|^2}{d}I.
$$

The source quotient-measure identity and $\int\|W\|^2\,d\nu=1$ give rank-one operator integrability on finite-covolume domains. If $\gamma^{-1}\in N$,

$$
\mathrm{OO}(\Omega,\gamma)
=\overline{\psi(\gamma^{-1})}
\frac{\mu_N(\Omega)\mu_H(H)}{d}I.
$$

The conjugate comes from the second slot of the rank-one operator.

**Trivial stabilizers.** A rational compact-unitary element satisfying the conjugated level condition preserves the full lattice on the positive-definite rational complement. Its isometry group is finite by boundedness of images of an integral basis. At either level prime the transported frame is integral with invertible Gram matrix modulo the prime. Orthogonal projection identifies the residual complement. The weight-vector flag gives a unitriangular action on the split component, with inverse transpose on its dual. The fixed frame is acted on trivially. Reduction is therefore unipotent. A torsion of order coprime to $p$ element in the principal congruence kernel of a DVR is trivial: writing $A=1+B$, the least valuation $l>0$ of the nonzero entries of $B$ is the valuation of $mB$ for $p\nmid m$, whereas the higher terms of $A^m-1$ have valuation at least $2l$. The order is thus a power of each of two distinct level primes, hence one. This proves the prescribed NeatKu condition.

**Equal covolumes.** Put $U_h=N_f\cap(hx_u)K_2(hx_u)^{-1}$ and let $\Gamma_h$ be the real rational unipotent group satisfying this finite condition. The completion and level compatibility identify it with the column lattice stabilizer. For its positive finite covolume $F(h)$, rational density gives equality of relative indices, hence

$$
\frac{F(h)}{F(1)}
=\frac{\mu_{N_f}(U_1)}{\mu_{N_f}(U_h)}.
$$

Since $U_h=hU_1h^{-1}$, this is a positive multiplicative character, invariant under rational $H(F)$ on the left by compact conjugation at infinity, and under the column level subgroup on the right. There are finitely many double classes. Its finite image must be trivial, so every column covolume equals that of $F_N$.

**Identity blocks.** The identity flag condition places the same-word carrier in $S(F)$. Factor it into rational unipotent and compact-unitary components. A meeting with two columns forces them into the same double class; their indices coincide and NeatKu makes the compact-unitary component trivial. The carrier lies in the rational unipotent lattice automorphism group. All such carriers belong to the single identity double class, which exists by the identity isometry and row witnesses. Its stabilizer is the column unipotent lattice. The rational character product cancels the finite level character against the conjugated real inverse character. Thus with

$$
c_0(u)=\frac{\mu_f(K_2)\mu_N(F_N)\mu_H(H)}{d},
$$

the unique meeting diagonal block equals $I$ and all other blocks vanish. Only finitely many terms have nonzero blocks. This proves IdCellDiagC in the supplied Full scope.

**Mixed words.** Conjugation by the unitriangular identity carrier preserves the simple-root character, since the first superdiagonal is additive under unitriangular multiplication. On the isotropic orthogonal quotient it induces a unitary identification of positive complements. The transported compact product representation differs from the prescribed representation for the other word only by inner conjugations. The source letter injection, positive letter separation and common base parameter imply distinct compact highest weights. There is no nonzero intertwiner, so the mixed compact rank-one average vanishes. This proves IdCellOffC with FundExists and OOIntAll retained. For infinite unipotent fibre mass, orbital norm integrability forces the product of vector norms to vanish almost everywhere for the quotient measure.


## 75. Exact orbital regrouping and absolute convergence

The [source-locked reconstruction](https://github.com/grandchallenge/MATHFORGE/pull/718) works in the supplied Full, TypedRed, FoldOK and InHH setting. It compares 49 locked archive members. It does not construct Full, replay the original Lean source, or independently certify the theorem.

For a column with finite representative $a_\rho$, the supported quotient is partitioned into slabs $\Omega_\rho\times a_\rho K_2$. Rational unipotent density and the column decomposition give coverage; LevelDec and NeatKu give uniqueness. Exact Borel fundamental domains exist for the discrete rational lattice groups, without requiring finite covolume. Product Haar integration then disintegrates the mixed unfolded form with the factor $\mathrm{vol}(K_2)$.

Let $\Phi_T$ be the seed and $B_T$ its absolute Poincare series. The earlier nonnegative unfolding and square-integrability results imply

$$
\int_{S\backslash G(\mathbb A)}|\Phi_T|B_{T'}
=\int_{\Gamma\backslash G(\mathbb A)}B_T B_{T'}<\infty.
$$

This gives integrability on every supported slab. For a general arithmetic carrier $\gamma$, lattice transport puts its finite comparison element in the integral stabilizer with the normal flag congruences. The split weight quotient has the typed finite Levi action. Lifting an inverse Levi element to an integral isometry on the split complement, with inverse adjoint on the paired component, corrects the comparison into $K_2$. Consequently the carrier has support at the base source column even when it does not meet a given pair of columns.

The normal character is multiplicative on the integral normal-flag subgroup. For an element of the orbital stabilizer, the two finite conjugate comparisons have equal normal character; the rational product identities then give equal real unipotent characters. The rank-one integrand is invariant under the orbital stabilizer. Exact fundamental-domain comparison gives domain independence; left and right unipotent changes of carrier alter the real operator and finite character by inverse phases.

For absolute convergence, choose finitely many column coordinate functionals. Their absolute values dominate the two vector norms on the supported points. For each fixed source row, unfold the orbital norm integrals back to its column domain. The resulting rational transporter map has finite fibres, bounded by a finite sum over pairs of target rows. Indeed the transporter quotient acts on the positive definite projected lattice in the orthogonal quotient of the isotropic flag. That lattice has finite isometry group; the kernel is the lattice unipotent subgroup. The two transporter keys coincide only when both the term class and the unipotent coset coincide.

Tonelli and the slab majorant now give

$$
\sum_t\int_{\Omega_t}
\|W(y)\|\|W'(\gamma_t^{-1}y)\|\,dy<\infty.
$$

The bound is for the fixed supplied data, not uniform in the varying arithmetic parameters. Since the rank-one operator has norm equal to the product of vector norms, the orbital operators are Bochner integrable and absolutely summable. Finite block and row dimensions give the two absolute series required by AbsConvT.

For fixed column representatives $a,a'$, meeting carriers satisfy $a^{-1}\gamma_f a'\in K_2$. Their right stabilizer classes identify, by inversion, with the contributing left rational cosets. The source lattice unipotent action partitions these classes into the actual meeting GRel terms, with stabilizer $N_\Lambda\cap\gamma N'_{\Lambda'}\gamma^{-1}$. Integrating over the translates of the column domain recovers the orbital domains. This justifies the complex regrouping by the absolute integrability already proved.

With the inner product conjugate-linear in its first variable, the inverse finite character of the second seed agrees with the first-slot conjugation of the character-weighted orbital block. Summation over the finite column sets therefore gives the source KExpansion identity

$$
K_{\rm form}(T,T')=
\left\langle\left(\sum_t A_t\right)v_{T'},v_T\right\rangle.
$$

Combining with the identity-cell calculation identifies the assembled normalized Gram matrix as $K=I+E$. This is an equality of the actual Gram form, not a formal proposed decomposition. Nonrelevant vanishing and the uniform operator-norm estimate on the remaining terms are still open in the reconstruction.

## 76. Nonrelevant orbital cancellation

[Protected reconstruction, Forge #722](https://github.com/grandchallenge/MATHFORGE/pull/722), with 31 locked source-member comparisons. We reconstruct RCocompactC, NonRelCharC and LemmaVC in the specified Full setting, using the actual integrability and character-triviality result of #718.

**The common intersection.** Let the two rational flags be $F_1,F_2=\gamma F_{u'}$ (with $F_1=F_u$). Each has a self-dual filtration consisting of its isotropic prefix spaces $U_a$, followed by $U^\perp$ and the reversed orthogonal prefix spaces. Skew-adjoint maps lowering the isotropic flag and sending $U^\perp$ into $U$ lower every step, by adjointness. For a unitary unipotent $n$, the same is true of $n-1$, using the triangular inverse. Thus the algebra of lowering endomorphisms is nilpotent of index at most $2r+1$ and stable under the Hermitian adjoint. Intersect the two lowering algebras and take the skew-adjoint part $L$. This is a kernel linear over $F$, with $F$ the totally real base field. Row reduction over $F$ commutes with scalar extension to the real places, where the CM extension becomes complex. Finite polynomial exponentials and logarithms give inverse bijections between the resulting real Lie algebra and the closed common unipotent group $R$. Indeed $\log(n)^*=-\log(n)$ and $\exp(Y)^*\exp(Y)=1$. The source ROinf is the real image of the rational elements in this common group preserving both $\Lambda$ and $\gamma\Lambda'$. Its discreteness follows from the faithful Minkowski lattice embedding.

**Compact reduction.** Filter $L$ by the number of steps lowered in the first flag, writing $L_k$ for maps lowering at least $k$ steps. Products of lowering maps add their orders, so the corresponding subgroups $R_k$ have additive successive quotients $L_k(\mathbb R)/L_{k+1}(\mathbb R)$ via logarithm. Choose a rational basis adapted to this filtration. Clear denominators in matrices of all basis endomorphisms in both rational lattice bases, with integer multiplier $b$. Scaling the basis further by $(2r+1)!$ ensures that each integral combination $Y$ has both $\exp(Y)$ and $\exp(-Y)$ preserving both lattices: every exponential coefficient $Y^j/j!$ is integral on both. The projected integral combinations form full lattices in each successive additive quotient. Reduce the logarithmic coordinates in each quotient to a fixed closed parallelepiped, writing

$$
x=\exp(Y)y\exp(Z),\qquad y\in R_{k+1},
$$

where $\exp(Y)$ is in ROinf and $Z$ is a bounded real complement remainder. Iteration gives a compact product covering $R$ modulo ROinf. This is RCocompactC via a logarithmic filtration argument, rather than the source's Cayley-coordinate reduction. No compactness of the entire ambient quotient is claimed.

**Nontrivial phase.** The source Relevant compares the trace of the sum of adjacent flag coordinates of a common rational skew-adjoint lowering map. Nonrelevance implies failure of this equality for the actual carrier flags (they themselves are an admissible representative). Choose $Y\in L$ with $\delta=\mathrm{Tr}_{E/F}(\ell_{F_1}(Y)-\ell_{F_2}(Y))\ne0$. Since $E/F$ is CM, $\delta$ equals the difference plus its conjugate. With $N$ the number of infinite places, take $s=g/(2N\delta)$ in $F$ and $n=\exp(sY)$. For each successor vector $w_a$, the constant term pairs to zero with the dual $f_a$, and $Y^j w_a\in U_a$ for $j\ge2$. Hence

$$
h(f_a,nw_a)=s\,\mathrm{coef}_{e_a}(Yw_a).
$$

The same computation on the transported flag uses the transported dual. The character exponent difference is $2\pi i/g$ times the sum of the infinite-place images of $s\delta=g/(2N)$. Therefore the common-group element $r=n_\infty$ has mismatch $\chi(r)=-1$. This establishes NonRelCharC. The character is continuous and multiplicative because simple-root coordinates add under the unipotent product. It is trivial on ROinf by #718; the new witness is not required to be in ROinf.

**Averaging on the actual quotient.** Write $\Gamma_R$ for ROinf, $\mu$ for ambient left Haar and $\nu$ for left Haar on $R$. Choose an exact Borel fundamental domain $D$ in a compact covering set of $R$. Its mass is positive and finite by compactness and countable covering. Right translation $Dr$ is again a fundamental domain for $\Gamma_R$, so equality of domain masses forces the modular function of $R$ to be one. Inversion also preserves $\nu$. Since $\chi$ is trivial on the discrete subgroup, its integral over $D$ is unchanged by changing fundamental domain. Right translation by the element with phase minus one forces $\int_D\chi=0$.

Let $\Omega$ be the exact ambient orbital domain and $f$ the rank-one operator integrand, which is genuinely Bochner integrable there by #718. It satisfies $f(rx)=\chi(r)f(x)$. To avoid assuming a left action of $R$ on the discrete left quotient, put $H(r,x)=1_\Omega(r^{-1}x)f(x)$. This is invariant under the diagonal left action of $\Gamma_R$ on $R\times G_\infty$. The two sets $R\times\Omega$ and $D\times G_\infty$ are exact domains for this action. For fixed $x$, the set of $s\in R$ with $sx\in\Omega$ is a fundamental domain in $R$, of mass $\nu(D)$. Inversion and Tonelli give $\int_{R\times\Omega}\|H\|=\nu(D)\int_\Omega\|f\|$, which is finite; domain comparison gives the same finite norm integral on the other domain. Thus vector-valued Fubini and left Haar invariance justify

$$
\nu(D)\int_\Omega f\,d\mu
=\int_{R\times\Omega}H
=\int_{D\times G_\infty}H
=\left(\int_D\chi\,d\nu\right)\int_\Omega f\,d\mu=0.
$$

The positive mass implies the orbital integral is zero. Every block of a nonrelevant term is either zero or a scalar multiple of this integral, so LemmaVC follows. Absolute summability permits deletion of all nonrelevant terms from the exact Gram expansion. Uniform bounds for the surviving relevant nonidentity terms and the arithmetic moments still remain. No Full existence, new original-source Lean replay or independent certification is asserted.

**Historical original-route boundary:** `RH_A26_RELEVANT_ORBITAL_UNIFORM_MOMENTS_OPEN`. The independent reconstruction of those original families remains incomplete; see the [final assessment](#final-assessment) for the distinct, externally verified shorter route.






The live [RH-A26 tracker](https://github.com/grandchallenge/MATHFORGE/issues/577) carries execution status. This page explains protected audit evidence, not certification of RH or GRH.
