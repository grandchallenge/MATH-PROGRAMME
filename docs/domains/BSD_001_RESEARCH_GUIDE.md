# BSD-001 Accessible Research Guide

!!! info "Research surface authority"
    **LIVE:** [BSD-001 canonical tracker #66](https://github.com/grandchallenge/MATH-PROGRAMME/issues/66).  
    **AUTHORITY:** `DOMAIN_04_BIRCH_SWINNERTON_DYER_MASTER_PLAN.md`.  
    **EXPOSITION:** this guide explains current protected state; it does not promote a BSD theorem.

## 1. Status

For the current arithmetic research frontier, read [Section 9: approaching 53a1 along a critical refinement](#9-current-research-approaching-53a1-along-a-critical-refinement) followed by [Section 10: specialization through finite duality](#10-specialization-through-finite-duality) and [Section 11: classical points and uniqueness of the measured class](#11-classical-points-and-uniqueness-of-the-measured-class). Sections 1–8 preserve the original introductory on-ramp and selection-stage context.

The Birch–Swinnerton-Dyer conjecture remains open. WP00–WP04 have normalized the source and statement lattice, built false-proof and theorem ledgers, audited computational/formal substrate, and selected restricted target `BSD-R2-A1`. That target remains unproved.

## 2. Plain object

The campaign keeps three obligations separate: Mordell–Weil rank equals analytic rank; finiteness of the Tate–Shafarevich group; and the refined leading-term formula with periods, regulator, Tamagawa numbers, torsion, and normalization data explicit.

## Reader entry and prerequisites

**Status:** BSD open, restricted target `BSD-R2-A1` unproved. **Audience:** graduate arithmetic readers and source auditors. **Time to first example:** 10 minutes. **Time to first fixture:** 10 minutes.

| Level | Concepts |
| --- | --- |
| Required | Modular arithmetic, polynomial equations, rational numbers |
| Helpful | Elliptic curves, group law, analytic functions |
| Deferred | Heights, Selmer groups, $\mathrm{Ш}$, $L$ functions and leading-term normalizations |

## 3. Exact obstruction

A parity theorem, family theorem, one-prime result, finite curve computation, or `p`-adic formula does not establish the universal complex conjecture. The selected restricted target must be proved under its exact one-prime and nonvacuity firewalls before it can enter certification.

## 4. Working model

Future theorem work is Solve-owned. The protected Programme stack supplies source normalization, false-proof exclusions, theorem dependencies, bounded computation, and target selection; it does not silently confer theorem status.

## Core bridge and first examples by hand

**Friendly example:** the curve $y^2=x^3-x$ has rational point $(0,0)$, since both sides vanish. Its reduction modulo 5 can also be checked by finite enumeration.

**Boundary example:** finding points modulo 5 does not determine the Mordell–Weil rank over $\mathbb Q$, the order of vanishing of a complex $L$ function, or finiteness of $\mathrm{Ш}$. Even a complete count over **one** finite field lacks the needed global-to-analytic bridge.

Bridge: rational curve equation → local finite-field points → arithmetic data → complex analytic rank → conjectural global rank equality.

## First computation or fixture

Python 3, an exact finite point count for one displayed polynomial:

```python
p = 5
points = [(x, y) for x in range(p) for y in range(p)
          if (y*y - (x*x*x-x)) % p == 0]
print(points)
print("affine", len(points), "projective", len(points)+1)
# Expected: [(0, 0), (1, 0), (2, 1), (2, 4), (3, 2), (3, 3), (4, 0)]
# affine 7 projective 8; the extra point is at infinity on this nonsingular cubic.
```

Inputs $p=5$, the polynomial and explicit enumeration are fixed; output is the enumerated list and its counts. The command is independently executable. **Support route:** exact finite arithmetic. **Limitation:** a local count does not prove rank, L-function statements, or BSD.

## First theorem or local proposition

**Pairing lemma (odd characteristic).** For fixed $x\in\mathbb F_p$, solutions of $y^2=f(x)$ occur as $y$ and $-y$, except $y=0$, which pairs with itself. This follows from $y^2=(-y)^2$ and explains the parity pattern in finite point counts. It says nothing about analytic rank.

## 5. Theorem-spine location

Authority is `DOMAIN_04_BIRCH_SWINNERTON_DYER_MASTER_PLAN.md`; LIVE state is tracker #66. The current bounded target is `BSD-R2-A1`.

## 6. Debt audit

Open debt is the proof package for `BSD-R2-A1`: exact local/global hypotheses, source dependencies, one-prime firewall, nonvacuity boundary, and a clean MATHCERT handoff.

## 7. Claim boundary

The rank equality, refined formula, finiteness of `Sha`, and `BSD-R2-A1` remain unproved. Computation and formal interfaces do not substitute for theorem proof.

## Challenge ladder

| Stage | Duty | Completion test |
| --- | --- | --- |
| Exercise | Verify $(0,0)$ lies on the displayed curve | Substitute both coordinates |
| Exploration | Count solutions for each $x\pmod5$ | Reconcile with script |
| Fixture | Re-run finite enumeration | Exact same list and counts |
| Lemma candidate | Prove pairing of $\pm y$ | Handle $y=0$ explicitly |
| Open direction | Read exact `BSD-R2-A1` profile | State one-prime/nonvacuity conditions without relaxing them |

## Certification path and continuation graph

Finite point enumeration is independently replayable. Any arithmetic/analytic rank claim needs theorem-grade local/global dependencies and an exact Cert interface; finite counts do not certify it.

`finite-field point fixture → local pairing lemma → exact global hypotheses → BSD-R2-A1 [OPEN] → checked theorem handoff`

## Trust quartet

**Proved:** elementary pairing under odd characteristic. **Checked:** one finite field point count. **Open:** BSD rank equality, $\mathrm{Ш}$ finiteness and leading term, including `BSD-R2-A1`. **External verification:** imported comparisons involving ranks and $L$ functions, and local/global bridges.

## Bibliography and source audit

| Source | Role | Audit state |
| --- | --- | --- |
| [BSD master plan](https://github.com/grandchallenge/MATH-PROGRAMME/blob/main/DOMAIN_04_BIRCH_SWINNERTON_DYER_MASTER_PLAN.md) | Statement and target contract | Protected Programme authority |
| [Tracker #66](https://github.com/grandchallenge/MATH-PROGRAMME/issues/66) | LIVE stage routing | No theorem authority |
| Classical Mordell–Weil and BSD literature (source ledger in master plan) | Mathematical prerequisites | Imported; not proved by the toy code |

**Introductory exercise / completion test:** Reproduce the finite enumeration, verify its pairing property, and write the exact `BSD-R2-A1` hypotheses and missing proof node before considering a solver.

## 8. Historical selection-stage step

Construct the Solve-owned `BSD-R2-A1` proof package from the protected target contract. Do not promote finite examples, statistics, or nonvacuity witnesses.

## 9. Current research: approaching 53a1 along a critical refinement

!!! info "Result status — 4 December 2026"
    **Locally proved / conditional.** The protected CURVE-01–22 results include exact arithmetic on 53a1, coefficient-control and obstruction lemmas, and conditional reductions for rational globalization. They do not prove the existence of the required compatible family class. The integral comparison and BSD-R2-A1 remain open. See [live investigation #1396](https://github.com/grandchallenge/MATHSOLVE/issues/1396) and [protected CURVE-16–19](https://github.com/grandchallenge/MATHSOLVE/blob/58e6b149afe24f22ca8700adaaf7e0a64ccba866/work_packages/BSD_R5_CW_P2_CURVE/05_53A1_TAME_AND_FINITE_SHEAF_CONTROL.md). The successor [CURVE-20–22](https://github.com/grandchallenge/MATHSOLVE/blob/e243f1c52d9685fa503fce936ffd1a13c99ad518/work_packages/BSD_R5_CW_P2_CURVE/06_DUAL_SEPARATION_AND_RESTRICTED_COMPARISON.md) has merged with exact artifact readback; its conditional interfaces are not promoted to theorems about the actual family.

### The arithmetic object and the reason to study it

The rank-one refined BSD formula compares two quantities that are defined in completely different ways. The derivative of an analytic function at its central zero is related to a regulator (the height of a generator of the rational points), a real period, local Tamagawa numbers and the size of the Tate–Shafarevich group. The latter measures local solutions that do not assemble into a global one. In our restricted problem, the comparison concerns the power of 2 in those quantities. With odd rational torsion, the desired equality is

$$
v_2\!\left(\frac{L'(E,1)}{\Omega_E R_E}\right)
=
v_2|\mathrm{Sha}(E/\mathbb Q)|+\sum_{\ell\mid N}v_2(c_\ell).
$$

The exact hypotheses and finiteness obligations belong to the protected target contract; the formula is not a new claim of this guide. The normalization of the Kato class matters because a comparison that knows only a rational line cannot measure its integral generator. A residual Kato nonvanishing statement is one possible way into that comparison, not by itself a proof of the displayed formula.

### Start with a curve one can calculate

Take $E:y^2+xy+y=x^3-x^2$, conductor 53, discriminant $-53$. Reduction modulo 2 gives three affine solutions $(0,0),(0,1),(1,0)$ and the point at infinity. Therefore $a_2=2+1-4=-1$. The two refinements of its weight-two form are encoded by

$$
X^2+X+2=(X-\alpha)(X-\beta),
\qquad v_2(\alpha)=0,\quad v_2(\beta)=1.
$$

The two roots label different choices of the local Hecke eigenvalue for the same unrefined representation; they are not different elliptic curves. The unit-root choice gives the ordinary branch, which keeps the local characteristic-zero representation reducible. That fails to supply the locally irreducible classical points used in the direct comparison. The slope-one choice is critical at weight two, but the same slope at higher weights is strictly below the classicality threshold. This is the structural reason for changing the refinement.

Choose the candidate classical weights $k_j=2+2^j$ for large $j$. Their difference from 2 has valuation $j$, so they converge in weight space while growing as ordinary integers. On a correctly matched normalized branch of slope one, the higher-weight, trivial-character, 2-old forms would have crystalline Newton slopes $1,k_j-2$, whereas the Hodge degrees are $0,k_j-1$. A reducible crystalline representation would have a rank-one crystalline constituent; its Newton slope and Hodge degree would agree. Neither slope is a permitted degree. This is the conditional irreducibility mechanism, not proof of the actual family chart.

The second local prime, 53, behaves differently. The discriminant has odd valuation there. Multiplicative reduction gives a nontrivial residual inertial transvection; on the proposed restricted family the same residual entry is a unit. At classical conductor-one points inertia is unipotent, so density forces its nilpotent part $J$ to satisfy $J^2=0$ throughout the coefficient quotient. In a suitable basis,

$$
J=\begin{pmatrix}0&1\\0&0\end{pmatrix},\qquad
\rho(\tau^a)=I+aJ.
$$

A unit entry cannot vanish at any characteristic-zero specialization. Thus the tame monodromy cannot disappear on the actual quotient if its dense classical points meet the specified hypotheses. This conditional theorem is not an assertion about every deformation of 53a1. It fixes the tame test vector at a uniform principal level $53^2$.

### Why many observations can replace a large space

A family can be thought of as a single object with a variable parameter, not as an unstructured collection of examples. In a coordinate disc with parameter $t$, take $f(t)\in\mathbb Z_2[[t]]$. Suppose $f\ne0$. Write $f=t^m g$, where $g(0)\ne0$. At $t=2^j$, the nonconstant terms of $g$ have increasingly large valuation; eventually the constant term dominates, so $f(2^j)\ne0$. The evaluation ideals therefore intersect in zero. Notice that all these evaluation points are identical modulo 2: it is characteristic-zero information, not more mod-2 samples, that distinguishes them.

The actual family carries functionals on local representations rather than just scalar series. Colmez–Wang's exceptional residual case gives a dual inclusion into a larger local sheaf; it does not give an integral equality. The local sheaf can be described on two disjoint charts of the projective line. The bounded separation lemma in [#1420](https://github.com/grandchallenge/MATHSOLVE/pull/1420) uses a nonzero coefficient of a nonzero functional on either chart, then chooses a classical evaluation that detects it. If the actual dual inclusion and topology have the required coefficient compatibility, this proves density of the classical vectors even in the exceptional case. A full factorization over all deformations, or equality with the whole exceptional sheaf, is unnecessary for this particular argument. The finite-level comparison of the actual maps remains open.

A smaller exact failure explains why one must be careful with duals: for $M=\mathbb Z_2$ and ideal $(2)$, every functional with values in $\mathbb Z_2$ killed by 2 is zero, yet $M/2M\ne0$. Treating these two operations as interchangeable loses the distinction between torsion and its saturation. The coefficient-detection argument avoids that inference. It does not eliminate the need to verify the actual family specialization maps.

### The route and the obstruction that survives

| Spine node | What must be conveyed | Current support |
| --- | --- | --- |
| Restricted target BSD-R2-A1 | Exact rank-one, 2-primary leading term | Open |
| R5-RES / R5-PRIM | Residual nonvanishing / integral primitivity | Open |
| CH15 / CURVE-01–08 | If classical fibers detect the obstruction, a rational global class can be lifted | Bounded proofs with explicit arithmetic interfaces |
| CURVE-09–15 | Full-Hecke descent, no division by two in trace reconstruction, forward rather than full factorization | Bounded proofs and conditional reductions |
| CURVE-16–19 | 53a1 exact arithmetic, conditional stable Steinberg monodromy, affine restriction | Protected |
| CURVE-20–22 | Exceptional-dual separation, fixed-slice comparison, uniqueness on the canonical period submodule | Protected bounded proofs and conditional reductions, [#1420](https://github.com/grandchallenge/MATHSOLVE/pull/1420) |
| Actual local Iwasawa class | Specialization recovers the normalized classical Kato class | Open |
| Integral comparison at $(2)$ | Preserve the precise power of 2 in the normalization | Open |

The original Chapter 15 proof excludes $p=2$. Its proof of factorization also uses classical density. The restricted approach aims to reconstruct only the forward map on the selected locus; it is not an application of the entire odd-prime theorem. The local construction is intended to take a modular-symbol functional, restrict it to the affine chart, and obtain a class fixed by the operator $\psi$. The missing compatibility is whether this operation on the actual exceptional dual commutes with classical specialization. An equality of characteristic-zero representations is not an equality of integral coefficient maps.

Even if the family produces a rational global class, the final obstacle is integral. In the simplest possible lattice $M=\mathbb Z_2 e$, $e$ and $2e$ generate the same rational line in $\mathbb Q_2e$ but reduce to different elements of $M/2M$. One is primitive and the other is not. Clearing denominators may therefore erase exactly the information needed for BSD at 2. No rational globalization result, by itself, resolves this.

### Replayable first fixture (Wolfram Language)

This self-contained companion uses exact arithmetic. It checks the finite point count, Hensel residues, and a concrete coefficient-detection example; it is not a universal proof or a simulation of a family. Run in a Wolfram Language kernel or replace the arithmetic with independent exact integer calculations. No specialized package is required.

~~~wolfram
pts = Select[Tuples[Range[0, 1], 2],
  Mod[#[[2]]^2 + #[[1]] #[[2]] + #[[2]] -
    #[[1]]^3 + #[[1]]^2, 2] == 0 &];
a2 = 3 - (Length[pts] + 1);
lift[b_, n_] := First@Select[{b, b + 2^(n - 1)},
  Mod[#^2 + # + 2, 2^n] == 0 &];
roots = FoldList[lift, 0, Range[32]];
residues = roots[[{5, 9, 17, 33}]];
tvals = 2^Range[1, 6];
f[t_] := t^2 (2 + t);
valuation[n_] := IntegerExponent[n, 2];
checks = {a2 == -1, Length[pts] == 3,
  residues == {10, 90, 24666, 3461111898},
  And @@ Table[Mod[roots[[n + 1]]^2 + roots[[n + 1]] + 2,
    2^n] == 0, {n, 1, 32}],
  (valuation /@ (f /@ Rest[tvals])) == (2 Range[2, 6] + 1),
  Mod[1, 2] != Mod[2, 2]};
If[And @@ checks, "PASS", "FAIL"]
~~~

Expected: all six checks are true, output PASS. The residues and point count were independently checked in Python in the protected CURVE-16 record. The Wolfram code here is a replayable reader fixture, not a claim of a Wolfram kernel replay. Resource budget: 32 integer Hensel lifts and six evaluations; no expensive search.

### Proof boundary, foundations and next test

**Proved:** the bounded abstract lemmas under their displayed hypotheses, and the 53a1 exact arithmetic. **Checked:** protected source identities, arithmetic replay and internal admission receipts. **Open:** actual normalized branch and compatible family local symbol, specialization of the exceptional dual, rational comparison, integral denominator removal, R5-RES/R5-PRIM and BSD-R2-A1. **External verification:** the precise arithmetic interfaces to Fontaine modules, local Langlands and classical Kato reciprocity at 2, followed by independent certification.

The carrier is a rank-two Galois representation over a complete Noetherian local coefficient algebra; the local period construction uses continuous representations, Fontaine's relative Laurent modules and nonarchimedean Banach duality. The reasoning is classical, not a Lean kernel proof. Pathology risk: nonflat base change, exceptional characteristic-two residual extensions, a weight-map ramification point, and factors of 2 hidden by rationalization.

**Previous executable step (advanced in Section 10):** The finite-level specialization test has a concrete input and output. Take the finite-coefficient construction of the dual local representation in Colmez–Wang §3.3, and the residue pairing on the two-chart sheaf. Verify that taking the affine restriction after coefficient specialization equals specializing the affine restriction before applying the Iwasawa comparison. Preserve the Tate-dual conventions and the actual maps, not just isomorphism classes. The completion test is a commutative square for the selected locally irreducible classical points or an explicit obstruction to that square. Only then is the previously proved rational globalization mechanism applicable.

### Source trail and continuation

- [Colmez–Wang, author PDF](https://webusers.imj-prg.fr/~pierre.colmez/KE.pdf), especially §3.3, Theorem 10.1, §13.3, §14.3 and Chapter 15. Locked SHA-256: 2e8ca214f3682dc54b3563b7527e4c3de953a858b12b1db9beffa21e1623693e.
- [Protected MATHFORGE source audit](https://github.com/grandchallenge/MATHFORGE/blob/eacfc2c9bf5652e9d09755dc88e5069e4be191fb/sources/BSD-001/CRITICAL_REFINEMENT_P2_CLASSICALITY_AND_EXCEPTIONAL_SYMBOL_SOURCE_AUDIT.md); [Howe, slope classicality](https://arxiv.org/abs/2111.15576); [Colmez, local sheaf construction](https://webusers.imj-prg.fr/~pierre.colmez/kirilov.pdf), §II.2. These supply source interfaces, not automatic application to our curve.
- [Protected restricted-cohomology package](https://github.com/grandchallenge/MATHSOLVE/blob/31e435da76c4f26b75db850e74e05f186c8ddeef/work_packages/BSD_R5_CW_P2_CURVE/02_POITOU_TATE_AND_FORMAL_CURVE_MODEL.md), [restricted Kirillov map](https://github.com/grandchallenge/MATHSOLVE/blob/2bdd2d36fad0a8146ab5716c0019c2da99fa501c/work_packages/BSD_R5_CW_P2_CURVE/04_RESTRICTED_KIRILLOV_CLOSED_IMAGE.md), [53a1 control](https://github.com/grandchallenge/MATHSOLVE/blob/58e6b149afe24f22ca8700adaaf7e0a64ccba866/work_packages/BSD_R5_CW_P2_CURVE/05_53A1_TAME_AND_FINITE_SHEAF_CONTROL.md).
- [Live investigation #1396](https://github.com/grandchallenge/MATHSOLVE/issues/1396) governs the next mathematical work. [Canonical BSD tracker #66](https://github.com/grandchallenge/MATH-PROGRAMME/issues/66) is the programme-level entry. The public guide projects protected work; it does not certify it.

## 10. Specialization through finite duality

!!! info "Result status — 4 December 2026"
    **Locally proved under explicit source hypotheses.** [CURVE-23–25](https://github.com/grandchallenge/MATHSOLVE/blob/81168ed38d8b3fe39e472c54b26e61e0371f1a30/work_packages/BSD_R5_CW_P2_CURVE/07_FINITE_DUAL_TATE_SPECIALIZATION.md) derives the affine specialization square through the finite sharp-quotient construction and its Tate module. At an absolutely irreducible classical point, the sharp/natural discrepancy admits a uniform bound across reduction levels. The actual 53a1 branch, canonical classical period comparison, local reciprocity at 2 and integral primitivity remain open.

### Why an injection is not enough

The object is a functional on a local representation. We want to obtain a local cohomology class by restricting the functional to an affine chart, and require that evaluating its family coefficient before or after restriction produce the same result.

A small example shows exactly what can go wrong with a quotient construction. Embed the cyclic group of order 2 in the cyclic group of order 4 by sending 1 to 2. In the second group, identify 0 with 2 by quotienting by the subgroup generated by 2. The original injection becomes the zero map. Thus an injection of coefficients does not imply an injection of the local representations constructed by taking quotients.

The useful alternative is to describe a functional on a quotient as a functional vanishing on its defining submodule. If a map preserves the submodules, its transpose carries the corresponding annihilator to the appropriate annihilator even when the quotient map has a kernel.

### The arithmetic mechanism

At a finite coefficient level, the actual Colmez–Wang construction is the quotient of a projective-line sheaf by its sharp lattice. Colmez's residue pairing identifies the dual of this quotient with the annihilator of that lattice in the Tate-dual sheaf. The affine pairing is a residue of the ordinary evaluation pairing, with the specified cyclotomic twist. Consequently, for compatible coefficient maps,

$$
\{f^\dagger x,y\}=\{x,fy\}.
$$

The projective line is partitioned into two disjoint compact charts. Its residue pairing is the sum of the two chart pairings, so the same identity holds globally. Taking the affine restriction commutes with the coefficient map; one need not prove that the two exceptional lattices are equal.

There is a further potential failure when passing to infinite precision. A Tate module retains compatible towers of torsion points. A finite group can contain nonzero torsion and yet have a zero Tate module. We therefore need to show that the discrete torsion module in this particular construction is divisible.

The new argument dualizes the finite quotients first. Their compact inverse-limit dual embeds into the full relative Laurent sheaf. That sheaf has no 2-torsion when the coefficient ring has no 2-torsion and the relative module is free. Thus the inverse-limit dual has no 2-torsion either, and duality implies divisibility of the original discrete torsion module. The Tate module then recovers its compact dual canonically. In terms of a compatible sequence $b=(b_n)$ with $2b_{n+1}=b_n$, its pairing with a compact dual element $u$ is specified by the compatible residues

$$
\langle u,b\rangle\bmod 2^n=2^n u(b_n)\bmod 2^n.
$$

This is an actual map-level construction under the stated finite-sheaf and coefficient hypotheses. It is not an assertion that formation of the whole exceptional local representation commutes with arbitrary nonflat base change.

### A bounded discrepancy rather than an exact lattice equality

At a locally absolutely irreducible characteristic-zero point, choose finitely many elements of the kernel of local abelianization whose common invariant space is zero. The map $F$ collecting their differences from the identity is injective over the coefficient field. A rational left inverse becomes integral after multiplying by a fixed power of 2. Consequently,

$$
F(v)\equiv0\pmod{2^n}
\quad\Longrightarrow\quad
2^c v\equiv0\pmod{2^n},
$$

where the same $c$ works for every reduction level $n$. Colmez's lattice-duality identities then bound the sharp/natural discrepancy at this particular irreducible point. The quotient comparison is a rational isomorphism with a canonical return map after multiplication by a power of 2.

Here is a finite illustration of the distinction. The equation $4v=0$ in the ring of integers modulo $2^n$ has four solutions for every $n\geq2$. Their values change as the precision changes, but all are annihilated by 4. The defect is uniformly bounded in exponent, not necessarily zero.

~~~wolfram
checks = Table[
  sol = Select[Range[0, 2^n - 1], Mod[4 #, 2^n] == 0 &];
  Length[sol] == 4 && And @@ (Mod[4 #, 2^n] == 0 & /@ sol),
  {n, 2, 10}];
If[And @@ checks, "PASS", "FAIL"]
~~~

Expected: PASS. This checks a finite illustration of a bounded defect; it does not establish a uniform bound across the actual arithmetic family. The proof of the bound in the protected package is linear algebra and finite-level duality, not enumeration.

### Revised theorem spine and remaining boundary

| Node | Supported result | Boundary |
| --- | --- | --- |
| CURVE-23 | Residue adjunction on the finite sharp quotient | Actual compatible central-character and sheaf interfaces |
| CURVE-24 | Canonical Tate pairing and affine coefficient square | Relative free Fontaine module on the selected quotient |
| CURVE-25 | Pointwise bounded sharp/natural discrepancy | Canonical classical period identification |
| CURVE-21 and CURVE-11 | Forward map, then a fixed-point local class | Actual branch, normalized modular symbol and local reciprocity |
| CURVE-01–08 | Rational global obstruction lift | Actual interpolation and central specialization |
| R5-RES/R5-PRIM | Integral residual witness and primitivity | Comparison at the prime ideal generated by 2 remains open |

**Proved:** the adjunction, Tate-pairing and discrepancy statements under their precise hypotheses. **Checked:** the source identities and protected arithmetic/control dependencies. **Open:** the actual normalized critical-refinement chart and its classical period normalization, then local reciprocity, rational globalization and integral comparison. **External verification:** source applicability and independent certification.

The foundational setting remains classical continuous arithmetic over a complete Noetherian coefficient ring, with Fontaine's finite-coefficient equivalence and topological duality. A pointwise isogeny after inverting 2 cannot determine the lost integral factor, and does not supply a uniform bound over the curve. The finite fixture is deliberately bounded; no expensive computation is needed.

**Previous executable step (advanced in Section 11):** identify the actual normalized slope-one chart at tame level 53, the induced coefficient quotient, and the canonical classical period embeddings on its locally irreducible points. Check the normalization of Colmez–Wang Corollary 13.10 and the direct irreducible comparison in Theorem 14.18, including the full cyclotomic group at 2. The completion test is a normalized classical local-class identity compatible with the finite-dual affine square, or an explicit failed source hypothesis. No BSD-R2-A1 promotion follows from the new lemmas alone.

Sources: [Colmez, pp.31–32, 52–53, 55–62](https://webusers.imj-prg.fr/~pierre.colmez/kirilov.pdf), especially I.2.2, I.3.3–4, II.1.13 and II.2.2–15; [Colmez–Wang, §3.3](https://webusers.imj-prg.fr/~pierre.colmez/KE.pdf). The exact source hashes, conditional theorem statements and debt register are in the [protected CURVE-23–25 package](https://github.com/grandchallenge/MATHSOLVE/blob/81168ed38d8b3fe39e472c54b26e61e0371f1a30/work_packages/BSD_R5_CW_P2_CURVE/07_FINITE_DUAL_TATE_SPECIALIZATION.md). Continue through [issue #1396](https://github.com/grandchallenge/MATHSOLVE/issues/1396).

## 11. Classical points and uniqueness of the measured class

!!! info "Result status — 4 December 2026"
    **Locally proved under stated theorem interfaces.** [CURVE-26–28](https://github.com/grandchallenge/MATHSOLVE/blob/3c78886ab02f9453b22b8dd56ec3901ab90abf4a/work_packages/BSD_R5_CW_P2_CURVE/08_CLASSICAL_POINTS_AND_RECIPROCITY_UNIQUENESS.md) develops the existence of a normalized branch through the critical refinement of 53a1, the resulting classical accumulation and Hecke trace descent, and a lowest-critical-moment uniqueness theorem at the prime 2. The existence argument uses the standard eigencurve and newform theorems; no explicit Fredholm equation has been computed. The actual canonical family period map and its normalized reciprocity formula remain to be established. BSD-R2-A1 is unproved.

### The object and the reason for measuring it

Our object is a local Iwasawa cohomology class, a compatible system of arithmetic classes as the cyclotomic precision increases. The Kato class is one such system. A modular-symbol construction produces another candidate system. Equality of their numerical measurements is not automatically equality of the systems: the measurement operation might have a nontrivial kernel.

The immediate objective is therefore an injectivity question. If the normalized special-value measurements of the difference vanish, is the difference zero? This is a much more specific question than proving the BSD formula. It is useful because, at the locally irreducible classical points, an affirmative answer can replace a direct comparison of two complicated classes by an exact comparison of their measured values.

### Classical accumulation at the critical refinement

The two roots of the weight-two Hecke polynomial of 53a1 have valuations zero and one. Select the slope-one root. At the center, slope one equals the strict classicality threshold. On the reduced cuspidal eigencurve at tame level 53, with the trivial finite tame character and the weight-two sign component fixed, the normalized local branch is a smooth disc after a finite coefficient extension and shrinking. We use the standard finite, flat local weight-map architecture, not the weight-one smoothness result of Bellaïche–Dimitrov.

With local parameter $t$ on the normalized branch, write the weight-coordinate difference as

$$
w(t)-w(0)=ct^e u(t),\qquad c\ne0,\quad u(0)=1.
$$

Here $e$ may exceed one: the original weight map may be ramified. Shrinking the disc makes the leading term dominate. The map is then finite onto a small weight disc, and every sufficiently close noncentral weight has a point above it, possibly over a larger finite field. This is an existence argument using rigid analytic geometry. It does not select a numerical branch equation or imply that all points lie in one fixed finite coefficient field.

Take weights $K_n=2+2^n$ for sufficiently large $n\geq2$. Their differences from weight two tend to zero in the 2-adic weight space. Continuity keeps the selected slope equal to one. Howe's strict classicality theorem applies at small tame level, followed by characteristic-zero descent to the original tame invariants, using the usual positive-weight normalization of the Hecke operator.

| Weight | Slope of selected branch | Strict classicality threshold | Slope of a 2-new eigenform |
| --- | --- | --- | --- |
| 2 | 1 | 1 | 0 |
| 6 | 1 | 5 | 2 |
| 10 | 1 | 9 | 4 |
| 18 | 1 | 17 | 8 |
| 34 | 1 | 33 | 16 |

The table illustrates the inequalities; existence is asserted only for sufficiently large indices on the shrunk chart. At these higher weights the slope-one eigensystem cannot be 2-new: the classical Atkin–Lehner relation gives the last column for trivial character and conductor exponent one. Thus its underlying form is 2-old. The crystalline Frobenius slopes are 1 and $K_n-2$, and the Hodge degrees are 0 and $K_n-1$ in the matching convention. Neither Newton slope equals either Hodge degree. A rank-one crystalline constituent would require equality by weak admissibility. This excludes reducibility even after finite coefficient extension.

This is the source-level mechanism giving locally absolutely irreducible accumulation, under the standard theorem inputs. The continuous analytic trace on the branch also supplies the coefficient substitution for the completed Hecke algebra: a relation among its away-prime generators vanishes on all these classical specializations, hence on the disc. The exact cohomological trace convention and maximal-ideal completion interface still require binding before constructing the family period map. No universal deformation density theorem is invoked.

### Why a single critical moment can determine the class

For a fixed cohomological weight, write Colmez–Wang's indices as $(k+2,j+1)$; here $k=2^n$ and $j$ is a fixed Tate index. The lowest critical moment is $r=1-j$. The local representation has Hodge–Tate weights $j,j-k-1$ in their direct definition; twisting by $r$ gives

$$
1,\ -k.
$$

An absolutely irreducible representation with these weights has no nonzero subrepresentation with all weights positive. It has no invariants under the kernel of the cyclotomic character either: such an invariant subspace would be stable under the whole local Galois group, and if it were the whole representation, the representation would factor through an abelian quotient.

Now take the difference of two local Iwasawa classes with equal normalized reciprocity measurements on the full test domain of that critical moment. At a finite cyclotomic layer, those measurements are trace pairings of a coefficient with the dual exponential of the projected class. The two parity choices for the test functions matter. Colmez–Wang's Propositions 14.12 and 14.15 quantify over arbitrary Betti vectors, not just a matching sign vector. Thus, for each fixed vector, both parity tests can be combined. Nondegeneracy of the field trace in characteristic zero forces the finite-layer dual exponential to vanish.

The kernel of the dual exponential is the de Rham local cohomology condition, denoted $H^1_g$. Berger's universal-norm theorem describes classes whose projections belong to that kernel at every layer. His theorem is stated for arbitrary prime and the full cyclotomic extension. Under our irreducibility and weight hypotheses its universal-norm submodule is zero. Applying it to the twisted difference and untwisting proves equality of the two original classes.

The important qualification is that one moment means one critical exponent with *all* its finite-layer tests, not a single special value. The actual modular-symbol family must be shown to satisfy the full normalized classical formulas. The argument supplies uniqueness, not the formula itself.

### A small trace-pairing fixture

Consider the quadratic extension of the 2-adic field obtained by adjoining $i$, with $i^2=-1$. Conjugation fixes 1 and negates $i$. For $z=a+bi$,

$$
\operatorname{Tr}(z)=2a,\qquad
\operatorname{Tr}(iz)=-2b.
$$

One trace alone misses a nonzero direction; the two jointly detect every rational class in this example. The determinant of the trace matrix in the basis $(1,i)$ is -4, nonzero in characteristic zero but not a unit at 2. This is why the rational argument cannot establish integral primitivity.

~~~wolfram
m = {{2, 0}, {0, -2}};
weights = 2 + 2^Range[2, 8];
checks = {
  Det[m] == -4,
  MatrixRank[m] == 2,
  MatrixRank[Mod[m, 2]] == 0,
  And @@ ((1 < # - 1 && 1 < (# - 2)/2) & /@ weights),
  And @@ (DisjointQ[{1, # - 2}, {0, # - 1}] & /@ weights)
};
If[And @@ checks, "PASS", "FAIL"]
~~~

Expected: PASS. This is an exact arithmetic illustration of trace detection and the slope inequalities, not a computation of an eigencurve or a proof of Berger's theorem. The example requires only a two-by-two matrix and seven weight values.

### Current dependency spine

| Node | Supported result | Boundary |
| --- | --- | --- |
| CURVE-26 | Normalized critical branch and classical accumulation argument | Named standard eigencurve and crystalline theorem interfaces |
| CURVE-27 | Hecke trace descent | Actual cohomological trace and completion convention |
| CURVE-28 | Full-test lowest-moment injectivity at literal 2 | Normalized moment formulas must hold for the actual family |
| CURVE-23–25 | Finite-dual and Tate specialization | Actual compatible family sheaf and period map |
| CURVE-21 / CURVE-11 | Forward local map and fixed-point class | Classical period embedding and normalized reciprocity |
| CURVE-01–08 | Rational global obstruction lift | Actual interpolation and central comparison |
| R5-RES / R5-PRIM | Integral nonvanishing and primitivity | Exact valuation at the prime ideal generated by 2 |

**Proved:** the geometric existence argument under named standard inputs, the conditional Hecke descent and the full-test uniqueness implication. **Checked:** source statements and the critical weight choice. **Open:** actual canonical family period identification and full classical reciprocity comparison, global lift, integral comparison and BSD-R2-A1. **External verification:** source applicability and independent certification.

The setting is classical rigid analytic geometry, crystalline representations, local Tate duality and Berger's de Rham universal-norm theorem. The proof is not kernel-formalized. The main pathology risk is substituting equality of a few special values for equality on the full test domain, or replacing a rational trace comparison by an integral unit statement.

**First executable step:** bind the actual reduced Hecke quotient and canonical classical period embedding to Colmez–Wang Corollary 13.10, then verify the normalized modular-symbol formula (Proposition 14.15) on the full arbitrary-vector test domain at the locally irreducible classical points. The completion test is the actual normalized local-class identity at these points, compatible with the finite-dual specialization square, or a precisely identified failed source hypothesis.

Sources: [Bellaïche–Dimitrov §5](https://arxiv.org/abs/1301.0712), [Howe Theorem 1 and §2](https://arxiv.org/abs/2111.15576), [Berger Theorem A, pp.602, 613–614](https://www.numdam.org/item/BSMF_2005__133_4_601_0.pdf), [Colmez–Wang Remark 2.4, §7.2.1, §14.3](https://webusers.imj-prg.fr/~pierre.colmez/KE.pdf). Exact source identities and proof debt appear in the [protected CURVE-26–28 package](https://github.com/grandchallenge/MATHSOLVE/blob/3c78886ab02f9453b22b8dd56ec3901ab90abf4a/work_packages/BSD_R5_CW_P2_CURVE/08_CLASSICAL_POINTS_AND_RECIPROCITY_UNIQUENESS.md). Continue via [issue #1396](https://github.com/grandchallenge/MATHSOLVE/issues/1396).
