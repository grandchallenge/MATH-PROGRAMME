# BSD-001 Accessible Research Guide

!!! info "Research surface authority"
    **LIVE:** [BSD-001 canonical tracker #66](https://github.com/grandchallenge/MATH-PROGRAMME/issues/66).  
    **AUTHORITY:** `DOMAIN_04_BIRCH_SWINNERTON_DYER_MASTER_PLAN.md`.  
    **EXPOSITION:** this guide explains current protected state; it does not promote a BSD theorem.


!!! warning "Material correction — 8 December 2026"
    The inherited finite R5-LIFT determinant-to-Stark proof incorrectly inferred vanishing of integral local second cohomology from vanishing of integral local invariants. This premise is false on 53a1. The finite proof and its dependent R5-PRIM comparison must not be used unconditionally. See [Section 26](#26-a-material-correction-to-the-finite-determinant-proof) and [the exact adverse finding](https://github.com/grandchallenge/MATHSOLVE/issues/262#issuecomment-7535953727). The independent fixed-curve ordinary height-one cohomology result remains valid within its stated hypotheses. No actual Kato source admission or BSD conclusion follows.

## 1. Status

For the current arithmetic research frontier, read [Section 9: approaching 53a1 along a critical refinement](#9-current-research-approaching-53a1-along-a-critical-refinement) followed by [Section 10: specialization through finite duality](#10-specialization-through-finite-duality) and [Section 11: classical points and uniqueness of the measured class](#11-classical-points-and-uniqueness-of-the-measured-class), then [Section 12: canonical periods, the local class and the tame multiplier](#12-canonical-periods-the-local-class-and-the-tame-multiplier) and [Section 13: the ordinary center and the integral saturation test](#13-the-ordinary-center-and-the-integral-saturation-test), then [Section 14: residual localization for 53a1](#14-residual-localization-an-exact-cubic-field-proof-for-53a1) and [Section 15: direct integral Kato normalization and the primitive sign input](#15-direct-integral-kato-normalization-and-the-primitive-sign-input), then [Section 16: a finite-character residual witness](#16-a-finite-character-residual-witness-at-the-first-real-quadratic-layer) and [Section 17: auditing the actual integral comparison and Euler-system input](#17-auditing-the-actual-integral-comparison-and-euler-system-input), then [Section 18: a degree-four witness by a finite norm identity](#18-a-degree-four-witness-by-a-finite-norm-identity) and [Section 19: the degree-four witness on the original Euler-system tower](#19-the-degree-four-witness-on-the-original-euler-system-tower), then [Section 20: the actual integral period and local logarithm](#20-the-actual-integral-period-and-local-logarithm) and [Section 21: independent vanishing of the localized second cohomology](#21-independent-vanishing-of-the-localized-second-cohomology). Sections 1–8 preserve the original introductory on-ramp and selection-stage context.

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
\mathrm{Tr}(z)=2a,\qquad
\mathrm{Tr}(iz)=-2b.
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

**Previous executable step (advanced conditionally in Section 12):** bind the actual reduced Hecke quotient and canonical classical period embedding to Colmez–Wang Corollary 13.10, then verify the normalized modular-symbol formula (Proposition 14.15) on the full arbitrary-vector test domain at the locally irreducible classical points. The completion test is the actual normalized local-class identity at these points, compatible with the finite-dual specialization square, or a precisely identified failed source hypothesis.

Sources: [Bellaïche–Dimitrov §5](https://arxiv.org/abs/1301.0712), [Howe Theorem 1 and §2](https://arxiv.org/abs/2111.15576), [Berger Theorem A, pp.602, 613–614](https://www.numdam.org/item/BSMF_2005__133_4_601_0.pdf), [Colmez–Wang Remark 2.4, §7.2.1, §14.3](https://webusers.imj-prg.fr/~pierre.colmez/KE.pdf). Exact source identities and proof debt appear in the [protected CURVE-26–28 package](https://github.com/grandchallenge/MATHSOLVE/blob/3c78886ab02f9453b22b8dd56ec3901ab90abf4a/work_packages/BSD_R5_CW_P2_CURVE/08_CLASSICAL_POINTS_AND_RECIPROCITY_UNIQUENESS.md). Continue via [issue #1396](https://github.com/grandchallenge/MATHSOLVE/issues/1396).

## 12. Canonical periods, the local class and the tame multiplier

!!! info "Result status — 4 December 2026"
    **Conditional source-level comparison; exact tame arithmetic.** [CURVE-29–32](https://github.com/grandchallenge/MATHSOLVE/blob/788e7162c2ee16f99a8e042848967176edaf7ab2/work_packages/BSD_R5_CW_P2_CURVE/09_CANONICAL_PERIOD_AND_NORMALIZED_CLASS.md) assembles the previous transport and uniqueness results into a normalized interpolation formula under named eigencurve, finite-family and reciprocity interfaces. It also proves that the tame Euler multiplier for 53a1 is a nonzero divisor modulo 2. Source realization and the ordinary-center comparison remain open; no residual witness or BSD-R2-A1 proof is claimed.

### Why the period identification must be canonical

The arithmetic class is defined by a pairing of a modular symbol with a local representation and its global Galois factor. A choice of basis in one of these spaces is not itself a mathematical obstruction. If a vector is multiplied by a nonzero scalar and the corresponding dual vector by its inverse, their pairing is unchanged. But if the functional alone is rescaled, the arithmetic class changes. Multiplication by 2 would be particularly damaging: a primitive integral class can then become zero modulo 2.

The aim is to establish compatibility of the actual maps, rather than compare isomorphism classes of the representations up to a freely chosen scalar at every classical point.

### Constructing the coefficient quotient without a large deformation-space theorem

The selected normalized critical branch gives a continuous analytic Galois trace. The natural residual representation of 53a1 is absolutely irreducible with image the group of invertible two-by-two matrices over the field with two elements. Four suitable residual matrices form a basis of the full matrix algebra.

At the family level, the trace pairing on that basis has an invertible Gram matrix. Therefore the traces of products of three basis elements determine the multiplication table, and the traces against the four basis elements determine the matrix coordinates of each Galois element. All the required algebra identities hold at the accumulating classical evaluations. Since their kernels intersect in zero, the identities also hold in the coefficient ring. Lifting a rank-one idempotent and its matrix units realizes the algebra as a full matrix algebra over the complete local coefficient ring. This constructs the representation from the trace without dividing by 2.

To obtain the completed Hecke map, use the universal ring representing residual Galois deformations. On the selected residual lane its traces generate the ring topologically: the preceding matrix construction can be carried out over the closed trace subalgebra, and uniqueness of the universal deformation implies that this subalgebra is the whole ring. The fixed-level completed Hecke ring is a quotient of this universal ring by the source's trace and determinant generators. No equality between these two rings is needed. The analytic family and the Hecke quotient have the same traces at the dense classical points, so the analytic deformation factors through the Hecke quotient. This is a source-level construction under the named standard representability and fixed-level inputs; it is not a computed presentation of the coefficient ring.

### Comparing the actual classical periods

Colmez–Wang first construct their period inclusion and prove the classical Kirillov comparison (Theorem 13.7 and Corollary 13.10). Only later do they invoke ambient density to establish the full factorization (Theorem 13.11). Our restricted argument uses the first comparison, not the latter theorem.

The pointwise identification of the Galois representation is unique up to a scalar, but its dual identification has the inverse scalar, so the tensor comparison is canonical. At finite coefficient level the period inclusion is characterized by its restriction to a canonical period submodule: two equivariant extensions agreeing there have a difference that factors through a unipotent-trivial quotient, and the target has no such invariant vectors. Under the finite sharp-quotient and relative period interfaces of the source, this gives coefficient naturality. The resulting common Kirillov functions have the same canonical classical periods. The source factor is $(-1)^{k-j}$ in cohomological weight $(k+2,j+1)$. Fix $j=0$ and even $k$, so the factor is one throughout the selected branch. The closed-image argument of Section 9 then extends the forward map on the fixed tame slice. No density of the ambient deformation space is invoked.

### One normalization must be made explicit

The source's Proposition 2.2 defines the Iwasawa image using the affine restriction $y$ of the modular-symbol functional. Proposition 2.10, which computes its normalized reciprocity measurements, instead uses the affine restriction after the involution corresponding to the cyclotomic element -1. Its proof cancels that involution against the one in the residue pairing. We make the convention explicit:

$$
\mathrm{Exp}^{*}(z_{\mathrm{rec}})=\sigma_{-1}y.
$$

The correction is multiplication by the group-ring element corresponding to -1, not multiplication by the scalar -1. The group element is a unit with square one. Over characteristic zero it acts by opposite signs on the two cyclotomic factors; integrally no division by 2 or sign projector is required. It commutes with specialization and with cyclotomic Euler multipliers. This is our explicit normalization for applying the source's reciprocity formula, not a claim of a published erratum.

At an irreducible classical point, the canonical reference functional using the classical newvector has the normalized measurements of Kato's class by the source's reciprocity identities and the full-test uniqueness theorem of Section 11. Replacing that reference vector by the actual tame unit indicator introduces precisely the Euler multiplier, through the diagonal-action formula for the modular symbol. The fixed Tate twist is removed using the source's moment-shift formula, with the twist carried on both classes. In this way the conditional family identity is

$$
(z^S_{\mathcal Q})_x =
P_{53,x}([\sigma_{53}^{-1}])
\,\mathrm{loc}_2(z_{\mathrm{Kato},x}).
$$

The notation includes the Betti-dual factor. No pointwise scalar has been selected to force the identity. The remaining hypotheses are the literal-2 finite-family sheaf, canonical period and reciprocity interfaces; this is not yet an unconditional arithmetic construction. The rational classical reciprocity statement of Kato Theorem 12.5(1) must not be confused with the integral theorem in part (4), which explicitly excludes 2.

### An exact calculation at the tame prime

At the bad prime 53, count points of the singular reduction of the Weierstrass model in Section 9. There are 54 affine points and one point at infinity. Thus $a_{53}=-1$, corresponding to nonsplit multiplicative reduction. In the dual convention of the cohomological representation the Euler polynomial is

$$
P_{53}(X)=1+\frac{X}{53}.
$$

The unit group at 2 is the product of its order-two sign group and the procyclic group generated topologically by 5. Write $1+U=[5]$ and $53=5^m$. Since 53 is 5 modulo 8, $m$ is odd. Therefore the tame multiplier modulo 2 is

$$
1+(1+U)^{-m}=U\,u(U),\qquad u(0)=1.
$$

This power series is nonzero and is a nonzero divisor in the full integral group ring modulo 2, because that ring is free of rank two over the formal power series ring in $U$ over the field of two elements. In particular it is a unit after localization at the prime ideal generated by 2. It need not be a unit before localization; at $U=0$ it vanishes modulo 2.

This removes one concrete possible source of a missing factor of 2. It does not remove the period, lattice, or global-lifting denominators, and it does not prove that the residual Kato class is nonzero.

### Replayable arithmetic fixture

~~~wolfram
p = 53;
pts = Select[Tuples[Range[0, p - 1], 2],
  Mod[#[[2]]^2 + #[[1]] #[[2]] + #[[2]] -
    #[[1]]^3 + #[[1]]^2, p] == 0 &];
a53 = p + 1 - (Length[pts] + 1);
checks = {
  Length[pts] == 54,
  a53 == -1,
  PowerMod[297, (p - 1)/2, p] == p - 1,
  Mod[p, 8] == 5,
  IntegerExponent[p - 1, 2] == 2,
  And @@ Table[OddQ[Binomial[m, 1]], {m, 1, 31, 2}]
};
If[And @@ checks, "PASS", "FAIL"]
~~~

Expected: PASS. The fixture is an exact finite illustration of the point count, nonsplit sign and odd-exponent linear coefficient. It is not a proof of the entire family comparison or a uniform denominator bound. The universal nonzero-divisor argument is the power-series proof above, not the finite enumeration. Resource budget: 2809 affine pairs and sixteen odd exponents.

### Current dependency spine

| Node | Supported result | Remaining boundary |
| --- | --- | --- |
| CURVE-29 | Trace-coordinate construction and conditional Hecke quotient descent | Named standard eigencurve and fixed-level inputs |
| CURVE-30 | Canonical restricted period comparison | Finite-family source interfaces |
| CURVE-31 | Conditional normalized local interpolation formula | Literal-2 reciprocity and actual relative-family realization |
| CURVE-32 | Exact tame multiplier nonzero divisor modulo 2 | Other integral factors not controlled |
| CURVE-01–08 | Global obstruction lift | Apply to the actual family class on both rational cyclotomic factors |
| Ordinary center | Desired normalized local comparison at weight two | Rank-one global uniqueness and specialized localization |
| R5-RES / R5-PRIM | Residual witness and integral primitivity | Remaining denominator at the prime ideal generated by 2 |
| BSD-R2-A1 | Restricted leading-term equality | Unproved |

**Proved:** the trace algebra construction under stated trace hypotheses, the normalization correction and the concrete tame arithmetic. **Checked:** source identities, their rational scope and the point count. **Open:** literal-2 family source realization, actual ordinary-center comparison, integral denominator removal and BSD-R2-A1. **External verification:** independent source-semantic and mathematical scrutiny. The foundational setting is classical arithmetic, continuous Galois representations, complete local rings and nonarchimedean duality, not a kernel-checked proof.

**Previous executable step (advanced conditionally in Section 13):** bind the remaining finite-family source interfaces and carry the normalized local class through the Poitou–Tate obstruction calculation of CURVE-01–08 on both rational cyclotomic factors. At the ordinary weight-two center verify the classical period inclusion and specialized localization injectivity, then compare the two classes within the rank-one global image. The completion test is an actual rational normalized center identity or a specific failed hypothesis. Integral primitivity is a separate subsequent test.

Sources: [Colmez–Wang, §3.3, Corollary 13.10, Propositions 2.2 and 2.10, Corollary 14.4 and §14.3](https://webusers.imj-prg.fr/~pierre.colmez/KE.pdf); [Kato Theorem 12.5](https://www.numdam.org/article/AST_2004__295__117_0.pdf). Exact source hashes and all conditional interfaces are recorded in [CURVE-29–32](https://github.com/grandchallenge/MATHSOLVE/blob/788e7162c2ee16f99a8e042848967176edaf7ab2/work_packages/BSD_R5_CW_P2_CURVE/09_CANONICAL_PERIOD_AND_NORMALIZED_CLASS.md). Continue through [issue #1396](https://github.com/grandchallenge/MATHSOLVE/issues/1396).

## 13. The ordinary center and the integral saturation test

!!! info "Result status — 4 December 2026"
    **Conditional rational center comparison; proved bounded local control and saturation criterion.** [CURVE-33–36](https://github.com/grandchallenge/MATHSOLVE/blob/f3d1d2b17db3cb90f70d75baa22b2cb0ccccba2a/work_packages/BSD_R5_CW_P2_CURVE/10_ORDINARY_CENTER_AND_INTEGRAL_SATURATION.md) establishes the ordinary-root and local torsion calculation, global rank-one detection with classical character measurements, and the conditional central comparison assembled from the previous sections. The actual family-source and central period interfaces remain open. The residual localization test and integral period lattice have not been discharged. BSD-R2-A1 remains unproved.

### Why rank one does not immediately imply equality

Our nearby classical points have locally irreducible representations. The weight-two center has an ordinary, reducible local representation, so the earlier uniqueness argument cannot be applied there unchanged. Instead we use global rigidity.

Two vectors in a one-dimensional vector space are proportional, but they need not be equal. The proportionality between two global Iwasawa classes can be a function of the cyclotomic parameter, not just a number. One measurement is not enough to determine this function.

The remedy is to compare all finite-character measurements, on both rational cyclotomic sign factors, and use nonvanishing of the reference class. This is where the global rank theorem of Kato and the classical nonvanishing theorem of Rohrlich enter. Neither asserts integral primitivity at 2.

### Concrete control at the ordinary point

For 53a1, the unit root of the Hecke polynomial at 2 satisfies

$$
\alpha^2+\alpha+2=0,\qquad
(\alpha-1)(\alpha+2)=-4.
$$

Since the second factor is a unit, the valuation of the first is exactly 2. In particular the unit root is not 1 or -1.

The standard good-ordinary Tate module exact sequence has a connected character and an unramified quotient character. On the kernel of the cyclotomic character their values on an unramified Frobenius lift are the unit root and its inverse. The determinant of the difference between this Frobenius action and the identity is therefore

$$
(\alpha-1)(\alpha^{-1}-1)\ne0.
$$

Its valuation is 4. The same calculation applies to the dual cohomological representation and its fixed Tate twist. It does not require the ordinary extension to be nonsplit. It also excludes the source's exceptional characteristic-zero shape in which the two characters have cyclotomic ratio.

This elementary arithmetic gives a useful cohomological consequence: on each rational sign branch the local Iwasawa module has no torsion. If a class were annihilated by a nonzero power series, the exact coefficient sequence would make it arise from an invariant vector in the quotient coefficient module. The Frobenius difference just computed is invertible after inverting 2, and thus that invariant vector vanishes rationally.

There is a separate integral check for 2-torsion: take a local Galois element with cyclotomic image 5 and a positive power of it acting trivially on the finite residual representation. Its difference from the identity acts on the residual coefficient module by a nonzero power series in the procyclic variable. Multiplication by that series is injective even in the full residual sign algebra. Hence residual invariants of the coefficient module vanish, and the integral local Iwasawa cohomology has no 2-torsion. This is not the assertion that the residual representation by itself has no fixed vectors.

### Global rigidity from character measurements

Kato's rational rank theorem applies to the full cyclotomic algebra, including the two sign components at 2. The open-S global cohomology has rank one on each rational sign branch, since the additional away-prime localization terms are torsion by the earlier calculation. Its global residual order-three element ensures torsion-freeness. We need these two properties rather than an integral rank-one basis.

For every sufficiently ramified character of 2-power conductor, Kato's normalized critical reciprocity measurement is nonzero on an appropriate Betti sign vector: the twisted central L-value is nonzero outside a finite set by Rohrlich, and the relevant period and Gauss sum are nonzero. There are infinitely many such characters on each sign branch.

Suppose a global class has zero measurements at all these characters. On a fixed rational sign branch, the rank-one property lets us clear a fraction-field relation to write

$$
a d=c z_{\mathrm{Kato}},\qquad a\ne0.
$$

Evaluation at a character for which the Kato measurement is nonzero forces the corresponding evaluation of the power series $c$ to be zero. There are infinitely many distinct such evaluations. Weierstrass preparation says a nonzero element of the bounded-denominator Iwasawa power series ring has only finitely many zeros in the open unit disc. Thus $c=0$, and torsion-freeness gives $d=0$.

This establishes injectivity of localization and of the normalized measurements on its global image. It is not injectivity of the measurement map on arbitrary local classes at the reducible ordinary point. For the Betti-dual tensor, perform the argument separately on each Betti vector.

### The conditional central equality

Assume the actual family-source and canonical period interfaces in Section 12. Its normalized local class then specializes at the nearby irreducible classical points to the specified Euler multiples of Kato. The restricted Poitou–Tate obstruction criterion gives a global lift after multiplication by a nonzero two-variable power series, separately on the two rational sign branches.

If the denominator vanishes identically at the ordinary center, divide out the finite power of the curve parameter. Global localization injectivity at the center and local torsion-freeness justify these divisions. The resulting multiplier at the center is nonzero. Compare the resulting global class with that multiplier times the Kato class, using the actual central period formulas. The global rigidity argument identifies them. Local torsion-freeness cancels the remaining multiplier rationally.

The resulting conditional identity is

$$
z_0=P_{53,0}([\sigma_{53}^{-1}])
\,\mathrm{loc}_2(z_{\mathrm{Kato},0}).
$$

The ordinary-center rank ambiguity and cancellation are now resolved under the stated hypotheses. We still need the actual relative family construction and its literal-2 source compatibility, including the full central normalized measurements. No powers of 2 have been removed integrally by this argument.

### The integral sign algebra: a precise correction

In the full cyclotomic group ring, write $s$ for the sign generator of order two and $U$ for the procyclic variable. The coefficient ring is

$$
\Lambda=\mathbb Z_2[[U]][s]/(s^2-1).
$$

After inverting 2 it is a product of two sign factors. Before inverting 2 it is not that product. Reduction modulo 2 gives

$$
\Lambda/2=\mathbb F_2[[U]][\epsilon]/(\epsilon^2),
\qquad \epsilon=s-1.
$$

In particular the ideal generated by 2 is not prime in the full integral ring. The unique height-one prime above 2 is $(2,s-1)$. References in earlier sections to comparison at $(2)$ refer to this localization in the full ring, or to the prime generated by 2 in the procyclic subring. It is not legitimate to apply a discrete valuation ring argument directly to the full sign algebra.

At this height-one prime, the residue algebra before quotienting by its maximal ideal is the two-dimensional algebra over $\mathbb F_2((U))$ with a square-zero generator. For example, $1+s$ evaluates to 2 and 0 on the two rational sign factors. Its reduction modulo 2 is nonzero and square-zero. Neither the two independent rational sign projections nor just the residue field captures this integral direction.

### A sufficient residual localization test for saturation

The full residual coefficient module is an extension of two copies of the single procyclic residual coefficient module. The submodule is multiplication by the square-zero sign generator, and the quotient is reduction by that generator. The action on both subquotients is the same, since the sign character becomes trivial in characteristic 2.

For global and local degree-one cohomology the resulting sequences have an injective first arrow and are exact in the middle, because the degree-zero coefficient invariants vanish as above. Extension to the fraction field of the residual procyclic power series ring preserves that exactness. If localization is injective on the single procyclic residual module over this fraction field, a kernel element on the full sign module projects to zero in the quotient and then must vanish in the submodule as well.

This is a sufficient condition for 2-saturation of the integral global localization image at the height-one prime. To see why, let an integral global class have localization divisible by 2. Its reduction is zero locally; injectivity of residual localization and the exact coefficient sequence make its global reduction zero. Thus the global class itself is divisible by 2. Iterate this argument, using absence of 2-torsion, to remove any power-of-two denominator of a rational global lift whose localization is integral.

The remaining test is consequently concrete: determine the kernel of residual procyclic localization for the actual representation of 53a1. The test is not yet passed. Independently, the local normalized symbol must belong to the required integral lattice. Even saturation at the height-one prime would not establish that the base-field class at augmentation is nonzero.

### Replayable arithmetic illustration

~~~wolfram
roots = Table[
  Select[Range[0, 2^n - 1],
    OddQ[#] && Mod[#^2 + # + 2, 2^n] == 0 &],
  {n, 4, 10}];
signElement = 1 + s;
checks = {
  And @@ (Length[#] == 1 & /@ roots),
  And @@ (Mod[First[#] - 1, 8] == 4 & /@ roots),
  Expand[signElement /. s -> 1] == 2,
  Expand[signElement /. s -> -1] == 0,
  PolynomialRemainder[signElement, s^2 - 1, s,
    Modulus -> 2] != 0,
  PolynomialRemainder[signElement^2, s^2 - 1, s,
    Modulus -> 2] == 0
};
If[And @@ checks, "PASS", "FAIL"]
~~~

Expected: PASS. The finite root residues illustrate the unit-root valuation calculation, and the sign calculation illustrates why reduction and rational sign decomposition are different. The proofs of torsion-freeness and saturation are the cohomological arguments above, not the finite fixture. The resource budget is fewer than 2048 residue tests and two polynomial reductions.

### Current dependency spine

| Node | Supported result | Remaining boundary |
| --- | --- | --- |
| CURVE-33 | Ordinary-center nonpathology and local torsion control | Standard ordinary Tate module interface |
| CURVE-34 | Global rank-one rigidity at 2 | Classical rank and reciprocity theorem inputs |
| CURVE-35 | Conditional rational central equality | Actual finite-family source realization and canonical central moments |
| CURVE-36 | Full-sign saturation criterion | Residual procyclic localization injectivity |
| Integral normalized symbol | Required integral local class | Period and lattice normalization at the height-one prime |
| R5-RES / R5-PRIM | Actual base residual witness and primitivity | Not implied by rational comparison or saturation alone |
| BSD-R2-A1 | Restricted leading-term equality | Unproved |

**Proved:** bounded ordinary-root control, rank-one detection under the stated Kato/Rohrlich inputs, conditional center comparison, and the sufficient full-sign saturation criterion. **Checked:** Kato's literal-2 coefficient algebra and rational theorem scope; the earlier Section 12 deployment. **Open:** actual relative source realization, residual localization, integral period lattice and base witness. **External verification:** source-semantic and independent mathematical scrutiny. The foundational setting remains classical arithmetic and continuous Galois cohomology, not a kernel-checked proof.

**Previous executable step (residual kernel resolved in Section 14):** verify the actual finite-family source and period realization, then determine the residual procyclic localization kernel for 53a1 over the fraction field of the characteristic-two Iwasawa power series ring. Use its residual S3 field and finite cyclotomic cohomology with exact control. A bounded finite-level computation without a theorem connecting it to the tower is not a completion test. In parallel, identify the exact integral period lattice; a nonzero localized residual class is not yet a base-field witness.

Sources: [Colmez–Wang, Remark 14.19 and Proposition 15.28](https://webusers.imj-prg.fr/~pierre.colmez/KE.pdf), [Kato, §§12.1, 12.4–5, 13.5–7, 13.12](https://www.numdam.org/article/AST_2004__295__117_0.pdf). Exact source identities and detailed proof debt are in the [protected CURVE-33–36 package](https://github.com/grandchallenge/MATHSOLVE/blob/f3d1d2b17db3cb90f70d75baa22b2cb0ccccba2a/work_packages/BSD_R5_CW_P2_CURVE/10_ORDINARY_CENTER_AND_INTEGRAL_SATURATION.md). Continue via [issue #1396](https://github.com/grandchallenge/MATHSOLVE/issues/1396).

## 14. Residual localization: an exact cubic-field proof for 53a1

!!! info "Result status — 4 December 2026"
    **Proved for the selected residual representation, internally reviewed.** [CURVE-37–39](https://github.com/grandchallenge/MATHSOLVE/blob/43c71c007de013cf2153bd872a876402c8541e4a/work_packages/BSD_R5_CW_P2_CURVE/11_53A1_RESIDUAL_LOCALIZATION_TOWER.md) proves residual localization injectivity at every layer of the real cyclotomic tower, and on procyclic Iwasawa cohomology over the entire characteristic-two coefficient ring. The full-sign integral Iwasawa localization image is consequently 2-saturated. The actual normalized integral local symbol, its relative family-source realization, and the residual base-field witness remain open. No BSD-R2-A1 theorem or independent certification is claimed.

### The object and what we need to detect

The obstruction from Section 13 was a possible class in global cohomology with coefficients in the two-torsion representation of the elliptic curve which becomes zero upon restriction to the field of 2-adic numbers. Such a class could conceal a factor of 2 in a global lift.

The three nonzero two-torsion points form a Galois set. Over the field with two elements, the permutation representation on three letters is the direct sum of the constant line and the two-dimensional sum-zero plane. The latter is the natural representation on the two-torsion points. This splitting is legitimate in characteristic two: the sum of three copies of a constant is that constant. It does not use the invalid integral separation of the two cyclotomic sign components.

Shapiro's lemma identifies the cohomology of the permutation module with that of the cubic field obtained by adjoining one nonzero two-torsion point. Kummer theory converts its degree-one cohomology into square classes. Passing to the nontrivial summand amounts to quotienting by the rational square classes. This replaces an abstract question about residual Galois cohomology by exact arithmetic in a small field.

### An explicit cubic field and its global square classes

The curve has equation $y^2+xy+y=x^3-x^2$. Its nonzero two-torsion points satisfy $2y+x+1=0$. Substitution gives

$$
4x^3-3x^2+2x+1=0.
$$

Put $X=4x$ and $\theta=(X^2+X+4)/8$. Polynomial reduction shows that the same cubic field has the simpler integral generator

$$
\theta^3-\theta^2+4\theta-2=0.
$$

The discriminant is -212. The order is maximal: at 2 there is a simple linear factor and an Eisenstein quadratic factor, and at 53 the discriminant exponent is one. No other prime can divide the index.

The field has one real embedding and one complex-conjugate pair. Minkowski's bound is less than 5, so only primes of norms 2, 3 and 4 need be checked to determine the class group. The two primes over 2 are principal, generated by $\theta$ and $\theta-1$ with norms 2 and -2. The polynomial is irreducible modulo 3 and there is no prime of norm 4. It follows that the class number is one.

At 53 the polynomial factors as $(Y-19)(Y+9)^2$ modulo 53. The element $\pi=\theta^2+3\theta-1$ has norm 53 and generates the ramified prime. The unit $u=2\theta-1$ has norm one and is nonsquare: in the rational 2-adic factor it is 5 modulo 8. Together with -1 it generates the unit square-class group by Dirichlet's unit theorem.

With ramification allowed only at 2, 53 and infinity, the four finite prime valuations and the two unit directions therefore describe all global square classes. Quotient by the rational classes -1, 2 and 53. The resulting residual cohomology has a complete three-element basis:

$$
\theta,\qquad u=2\theta-1,\qquad
\pi=\theta^2+3\theta-1.
$$

The class-number-one argument proves completeness. A search for a few small elements alone would not establish it.

### Exact local detection, including the direction lost in the tower

At 2 the cubic field decomposes into a rational factor and a ramified quadratic field $K$. Let $r$ be the odd root of the polynomial in the rational factor and $b$ the root in the quadratic factor. Hensel lifting gives $r=7$ modulo 32, and the quadratic relation is

$$
b^2=(1-r)b-\frac{2}{r}.
$$

The quadratic root is a uniformizer. The local counterpart of quotienting by rational square classes takes the ratio of the quadratic and rational values. The first basis element gives $b/r$, of odd valuation. The other two ratios are units. The rational square class of 2 is represented by the unit $b^2/2$.

Why test the class of 2 as well? It becomes a square at the first real cyclotomic quadratic layer. Base injectivity would not be sufficient if a global class were to land in exactly this direction.

Modulo $8\mathcal O_K$, use coordinates in the basis $(1,b)$, with $b^2=2b-6$. The representatives of $u$, $\pi$ and the rational class of 2 are $(3,2),(5,1),(1,5)$. Every integral unit has odd constant coordinate. Their squares modulo 8 form exactly the set

$$
\{(1,0),(1,4),(3,0),(3,4)\}.
$$

| Exponents of the three representatives | Product coordinates | Square residue? |
| --- | --- | --- |
| 000 | (1,0) | Yes |
| 001 | (1,5) | No |
| 010 | (5,1) | No |
| 011 | (7,4) | No |
| 100 | (3,2) | No |
| 101 | (7,5) | No |
| 110 | (3,1) | No |
| 111 | (5,2) | No |

The seven nonidentity products are not squares even modulo 8. A square root of a local unit would have to be an integral unit, so this suffices for nonsquareness; no converse lifting assertion is required. Including the first basis element, whose valuation is odd, cannot produce a square. Thus the three global classes remain independent even after quotienting by the class of 2.

### From one exact calculation to all cyclotomic layers

Let $\mathbb Q_\infty$ be the real cyclotomic extension with Galois group isomorphic to $\mathbb Z_2$, with Galois group $\Gamma$. The residual splitting field has group $S_3$ and unique quadratic subfield $\mathbb Q(\sqrt{-53})$, which is imaginary. Consequently the residual representation remains globally irreducible over the real cyclotomic tower; in particular there are no global fixed vectors.

Locally the quadratic field $K$ is not the first quadratic extension $\mathbb Q_2(\sqrt2)$. Thus the local quadratic field is disjoint from the real tower. Its square-class kernel upon restriction to the tower is exactly the line represented by 2: a nonsquare can become square only if the corresponding quadratic extension lies inside the tower, which has just one quadratic subextension.

Suppose the localization kernel at the infinite layer were nonzero. Take a nonzero class and span its orbit under $\Gamma$. Continuous cohomology with finite discrete coefficients means the class comes from a finite layer, so this orbit is finite. Its span is a nonzero representation of a finite 2-group over the field with two elements. Every such representation contains a nonzero fixed vector: a 2-group acting in characteristic two cannot have a nontrivial irreducible representation other than the trivial one.

Inflation-restriction, using the vanishing global fixed vectors, identifies invariant cohomology at infinity with cohomology at the base. The fixed vector in the hypothetical kernel would therefore arise from a base class whose local value lies in the square-class line of 2. The explicit calculation above excludes this. Hence the infinite-layer kernel is zero.

Restriction from any finite layer to infinity is also injective, again by vanishing global fixed vectors. It follows that every finite layer has zero localization kernel. Taking the inverse limit with corestriction and using finite-level Shapiro gives the procyclic Iwasawa result over the entire characteristic-two power series ring. There is no assumption about stabilization of a finite sample or the vanishing of a general Iwasawa invariant.

### What this establishes for the integral denominator

Section 13 proved that injectivity on the procyclic residual branch suffices for full-sign saturation. The proof uses the extension of two copies of the procyclic module by the square-zero sign direction. Now the required injectivity has been proved over the complete coefficient ring itself, rather than only over its fraction field. The same exact-sequence argument therefore works before localization at the height-one prime.

Let $G$ and $L$ be the global and local integral Iwasawa degree-one cohomology modules for the actual central lattice. If an integral global class localizes into $2L$, then the residual injection and the exact mod-2 coefficient sequences force the global class to lie in $2G$. The absence of local Iwasawa 2-torsion justifies cancellation, and iteration removes any constant power-of-two denominator.

Consequently, for 53a1, a rational global Iwasawa class whose local value belongs to the actual integral local lattice must itself be integral. This is a statement about saturation, not about whether the local symbol is already integral or whether the resulting global class is nonzero modulo 2. It also does not assert torsion-freeness of the local degree-one cohomology at the base field: the base field has local rational two-torsion on the elliptic curve. The residual base localization injection is a separate result.

### Replayable arithmetic fixture

~~~wolfram
f[x_] := x^3 - x^2 + 4 x - 2;
mul[v_, w_] := Module[{p},
  p = PolynomialRemainder[
    (v[[1]] + v[[2]] b) (w[[1]] + w[[2]] b),
    b^2 - 2 b + 6, b];
  Mod[{Coefficient[p, b, 0], Coefficient[p, b, 1]}, 8]
];
squares = DeleteDuplicates[
  mul[#, #] & /@ Tuples[{Range[1, 7, 2], Range[0, 7]}]];
units = {{3, 2}, {5, 1}, {1, 5}};
products = (Fold[mul, {1, 0}, Pick[units, #, 1]] & /@
  Tuples[{0, 1}, 3]);
checks = {
  Discriminant[f[x], x] == -212,
  Mod[f[7], 32] == 0,
  Sort[squares] == Sort[{{1, 0}, {1, 4}, {3, 0}, {3, 4}}],
  Intersection[products, squares] == {{1, 0}}
};
If[And @@ checks, "PASS", "FAIL"]
~~~

Expected: PASS. This illustrates the finite arithmetic portion of the proof, not the tower argument or the class number theorem. The [protected standard-library Python replay](https://github.com/grandchallenge/MATHSOLVE/blob/43c71c007de013cf2153bd872a876402c8541e4a/work_packages/BSD_R5_CW_P2_CURVE/11_53A1_RESIDUAL_LOCALIZATION_REPLAY.py) additionally checks the polynomial transformation, norms and factorizations. Its exact candidate replay passed. Resource budget: 32 unit squares and eight products, plus small integer polynomial operations.

### Current dependency spine

| Node | Supported result | Remaining boundary |
| --- | --- | --- |
| CURVE-37 | Complete cubic-field global square-class basis | Standard classical number-field inputs |
| CURVE-38 | Base injection even modulo the cyclotomic square class | Exact finite arithmetic replay |
| CURVE-39 | Residual tower injection and full-sign integral Iwasawa saturation | Fixed 53a1 lane only |
| CURVE-35 | Conditional rational ordinary-center identity | Actual finite-family source and canonical period realization |
| Integral normalized symbol | Required integral local class | Exact lattice and normalization at 2 |
| R5-RES / R5-PRIM | Actual residual base witness and primitivity | Not implied by saturation |
| BSD-R2-A1 | Restricted leading-term equality | Unproved |

**Proved:** the residual localization and saturation results for 53a1, using standard classical number-field and cohomology theorems. **Checked:** polynomial identities, norms, discriminant and local square classes by exact replay. **Open:** actual relative family realization, integral local symbol and base residual witness. **External verification:** independent mathematical scrutiny, not implied by internal logical review. The proof is not kernel-formalized.

**Previous executable step (central Kato integrality resolved directly in Section 15):** bind the actual normalized modular-symbol functional to the integral local Iwasawa lattice at 2, without assuming that rational averaging or a period is an integral unit. The saturation theorem then eliminates constant powers-of-two denominators from a global lift on this curve. Next determine the actual residual base specialization using the proved base detection map. Extending this result to the other control curves requires separate arithmetic.

The full proof and replay are recorded in [CURVE-37–39](https://github.com/grandchallenge/MATHSOLVE/blob/43c71c007de013cf2153bd872a876402c8541e4a/work_packages/BSD_R5_CW_P2_CURVE/11_53A1_RESIDUAL_LOCALIZATION_TOWER.md). Continue via [issue #1396](https://github.com/grandchallenge/MATHSOLVE/issues/1396).

## 15. Direct integral Kato normalization and the primitive sign input

!!! info "Result status — 5 December 2026"
    **Bounded central integrality theorem, internally reviewed.** [CURVE-40–42](https://github.com/grandchallenge/MATHSOLVE/blob/1fe15d531b166f02dfd3a13c34880515c8891b1f/work_packages/BSD_R5_CW_P2_CURVE/12_INTEGRAL_KATO_AND_SIGN_LATTICE.md) establishes the integral normalized Kato map for 53a1 directly from the named original Kato theorem and residual cohomology. It does not require the outstanding relative family realization. The exact normalization bridge to the protected R5 Euler system and an actual nonzero residual image remain open. No independent certification or BSD-R2-A1 proof is claimed.

### The object and the new route

The previous section proved that the integral global Iwasawa localization image is 2-saturated. This means a global rational class cannot hide a denominator which disappears upon integral localization. The question of whether the actual normalized class is integral remains logically distinct.

Kato constructs auxiliary zeta elements with smoothing parameters using integral modular-curve classes. His normalized zeta map is a rational linear map from the two-dimensional representation into global Iwasawa cohomology. One must not simply divide the auxiliary elements by their smoothing factors at 2. Kato's Theorem 12.5(4) explicitly excludes the prime 2. But a different result in his original paper, Theorem 12.6, gives a finite quotient between the normalized zeta submodule and the submodule generated by integral auxiliary classes. Its statement and its proof in §13.12 do not impose that odd-prime restriction.

The essential new idea is to use this finite quotient in conjunction with the residual representation. A denominator of 2 cannot be concealed by a multiplier that acts injectively after reduction modulo 2. This is an elementary cancellation principle, but it must be proved for the actual cohomology rather than assumed from an integral basis theorem.

### Regularity of the global cohomology modulo 2

Use the full cyclotomic coefficient ring

$$
D=\mathbb Z_2[[U]],\qquad
\Lambda=D[s]/(s^2-1),
$$

where $1+U$ corresponds to 5 and $s$ to the group element -1. Let $T$ be the actual stable cohomological lattice of 53a1, or its fixed Tate twist, and write $G$ for its integral global Iwasawa degree-one cohomology. Its coefficient module is the tensor product of the lattice with the full group ring, with the usual inverse cyclotomic action.

The residual splitting field has Galois group $S_3$. Since the cyclotomic extension is abelian, the cyclotomic kernel contains an element whose residual image has order three. On the natural two-dimensional representation over the field with two elements, such an element has characteristic polynomial $X^2+X+1$. In particular it has no fixed vector, and its difference from the identity is invertible.

This element acts trivially on the Iwasawa coefficient variable. Its difference from the identity therefore stays invertible on the coefficient module and all the coefficient quotients used below. Their degree-zero global invariants vanish.

The exact coefficient sequence for multiplication by 2 shows that $G$ has no 2-torsion and that its reduction $G/2G$ injects into the actual residual Iwasawa cohomology. For any nonzero power series $a$ over the field with two elements, multiplication by $a$ is injective on the residual coefficient module: the full residual sign ring is free over its procyclic power series subring. The quotient again has no global invariants. The associated exact cohomology sequence proves that multiplication by $a$ is injective on residual degree-one cohomology, hence on $G/2G$.

This is stronger than rational rank-one freeness. It accounts for the nilpotent sign direction in characteristic two and requires no division by 2.

### Cancelling a denominator by means of a finite quotient

For a rational Iwasawa class $z$, suppose $az$ is integral, where $a$ has nonzero reduction modulo 2 in the procyclic coefficient ring. Write $z=g/2^m$ with an integral numerator and a minimal nonnegative denominator exponent. If $m$ is positive, then $ag$ belongs to $2G$. The regularity just proved implies that $g$ belongs to $2G$, a contradiction. Thus $z$ is integral.

Kato's §8.3 specifies his modular cohomology lattice, and §§8.1 and 8.11 place the auxiliary classes in its integral cohomology. His Theorem 12.6 compares their span with the module generated by the normalized zeta map on that lattice. The quotient is finite. The proof in §13.12 explicitly uses the integral auxiliary submodule, independently of the odd-prime integrality conclusion of 12.5(4).

Restrict both modules to open-S cohomology, where S allows ramification at 2, 53 and infinity. Their image quotient remains finite; no integral isomorphism between the original and open-S cohomology is needed. The cyclotomic element 5 acts invertibly on the finite quotient, so a positive power acts as the identity. For some positive integer $d$, therefore,

$$
((1+U)^d-1)z\in G.
$$

The multiplier is nonzero modulo 2 even when $d$ is even. Indeed, writing $d=2^r e$ with odd $e$, the first nonzero term of its reduction has degree $2^r$. Apply the cancellation argument. The normalized Kato class is integral.

There is also no arbitrary period multiple concealed in the change of stable lattice. The rational weight-two modularity identification carries Kato's lattice to a stable lattice in the actual cohomological representation. Residual irreducibility of the actual lattice implies stable lattices are homothetic: rescale the transported lattice to be contained in the actual lattice but not in twice it, reduce modulo 2, use irreducibility to obtain surjectivity, and apply Nakayama's lemma. The normalized map is linear, so scaling the input and coefficient lattice together transfers the integral assertion with no extra factor of 2. The fixed Tate twist is implemented using the same integral cyclotomic character action.

This proves central normalized Kato integrality from the named original source inputs, without first constructing the relative family period map. If the conditional ordinary-center comparison of Section 13 is realized, its normalized local value is consequently integral too, including the integral tame Euler multiplier. The actual relative family construction remains a separate research obligation.

### A hidden factor of two in the sign lattice

There is a further integral normalization issue. Because the residual cubic has negative discriminant, complex conjugation $c$ acts as a transposition on the three nonzero two-torsion points. Choose an integral vector $\gamma$ whose reduction is not fixed by conjugation. Then $\gamma$ and $c\gamma$ reduce to distinct nonzero vectors and therefore form a basis of the actual integral lattice.

Conjugation interchanges these basis vectors. Its integral sign eigenvectors are

$$
\gamma_+=\gamma+c\gamma,\qquad
\gamma_-=\gamma-c\gamma.
$$

The change-of-basis determinant is -2. Each eigenvector is primitive in its own eigenlattice, but their sum has index two in the original lattice. Rational sign diagonalization does not preserve the integral input lattice.

Kato's Theorem 12.5(1) gives the normalized map's sign relation

$$
z(c\gamma)=-s z(\gamma).
$$

Consequently the whole normalized image module is generated by the single element $z(\gamma)$, without claiming that this element generates the entire global Iwasawa module. The two eigenvector outputs are

$$
z(\gamma_+)=(1-s)z(\gamma),\qquad
z(\gamma_-)=(1+s)z(\gamma).
$$

At untwisted cyclotomic augmentation these become zero and twice the primitive-input class respectively. The appropriate integral input is the free rank-one coinvariant lattice obtained by quotienting by the image of $c+1$, not the surviving integral sign eigensublattice. The latter maps to twice the primitive coinvariant generator. A fixed Tate twist may interchange which sign survives, but the index-two fact is unchanged when both sides are transported consistently.

A test of only the surviving sign eigenvector modulo 2 therefore vanishes even if the normalized primitive-input class is nonzero. In the full residual sign algebra the factor $1+s$ is nonzero but square-zero; it is not an invertible normalization. A forced zero from this factor is not evidence for vanishing of the unsmoothed class.

### Exact finite illustration

~~~wolfram
c = {{0, 1}, {1, 0}};
h = {{0, 1}, {1, 1}};
v = {1, 0};
p = Transpose[{v + c.v, v - c.v}];
checks = {
  c.c == IdentityMatrix[2],
  Mod[h.h.h, 2] == IdentityMatrix[2],
  Mod[Det[h - IdentityMatrix[2]], 2] == 1,
  Abs[Det[p]] == 2,
  {1, -1}.p == {0, 2},
  And @@ Table[
    PolynomialRemainder[(1 + u)^d - 1, u^(d + 1), u,
      Modulus -> 2] != 0, {d, 1, 16}]
};
If[And @@ checks, "PASS", "FAIL"]
~~~

Expected: PASS. The two matrices illustrate the residual order-three element and conjugation lattice, the index-two determinant, and the nonzero procyclic multipliers. The general cancellation argument is cohomological; the finite fixture neither computes a Kato class nor proves nonvanishing.

### The precise remaining arithmetic test

The exact cubic-field computation of Section 14 gives a three-dimensional residual global cohomology with a complete square-class basis, and proves its localization is injective. We now have an integral unsmoothed map and the primitive coinvariant input on which a base residual test must be performed. For that map, a nonzero base-field residual class is equivalent to a nonzero coordinate in the three-element basis, or a nonsquare local quadratic ratio.

But the actual three coordinates are not yet known. Moreover, the protected R5 Euler-system normalization must be matched to the unsmoothed map, including its input vector, smoothing factors, Tate twist, tame Euler factors and sign convention. In particular a tame multiplier divisible by the procyclic variable modulo 2 can annihilate augmentation even when it is a unit at the relevant height-one prime. Neither the integral normalization theorem nor the sign calculation permits cancelling such a multiplier at augmentation without an exact identity.

| Node | Supported result | Remaining boundary |
| --- | --- | --- |
| CURVE-40 | Global reduction modulo 2 regular over the procyclic ring | Actual residual order-three action |
| CURVE-41 | Direct integral normalized Kato map | Named Kato finite auxiliary quotient and lattice transport |
| CURVE-42 | Primitive conjugation input and exact index-two sign factor | Match the protected R5 input and normalization |
| CURVE-37–39 | Residual detection and integral saturation for 53a1 | Actual residual Kato coordinates not evaluated |
| Relative family | Conditional central comparison | Outstanding literal-2 relative source interfaces |
| R5-RES / R5-PRIM | Nonzero legitimate finite residual witness | Unproved |
| BSD-R2-A1 | Restricted leading-term equality | Unproved |

**Proved:** cohomological regularity and cancellation, central Kato integrality under the named original theorem, and the integral sign-lattice identity. **Checked:** the exact locked primary-source text and residual arithmetic dependencies. **Open:** the protected R5 normalization bridge, actual residual finite image, relative family realization and remaining BSD theorem. **External verification:** independent source-semantic and mathematical review; internal admission is not certification.

**Previous executable step (advanced in Section 16):** identify the exact input and smoothing convention of the protected Kato Euler system and bind it to the primitive conjugation-coinvariant class. Then evaluate a legitimate finite residual image, using the cubic square-class detector or another exact admitted bridge. Do not interpret an eigenvector-only zero or a tame-multiplied augmentation zero as vanishing of the unsmoothed generator.

Sources: [Kato, Astérisque 295 (2004), §§8.1–3, 8.11, 12.5–6, 13.12](https://www.numdam.org/item/AST_2004__295__117_0.pdf); exact source identity, proof and scope in [CURVE-40–42](https://github.com/grandchallenge/MATHSOLVE/blob/1fe15d531b166f02dfd3a13c34880515c8891b1f/work_packages/BSD_R5_CW_P2_CURVE/12_INTEGRAL_KATO_AND_SIGN_LATTICE.md). Continue via [issue #1396](https://github.com/grandchallenge/MATHSOLVE/issues/1396).

## 16. A finite-character residual witness at the first real quadratic layer

!!! info "Result status — 5 December 2026"
    **Exact arithmetic; source-dependent nonvanishing candidate.** [CURVE-43–45](https://github.com/grandchallenge/MATHSOLVE/blob/dae3ce8f3768cd70997f6fb9f0ee06ceb9248414/work_packages/BSD_R5_CW_P2_CURVE/13_53A1_FINITE_CHARACTER_WITNESS.md) proves the finite modular-symbol calculation and develops an odd local Tate pairing under the precise Kato period and lattice interfaces. The smoothing and tame factors are retained, giving a finite detection bound for the specified auxiliary input. Independent source-semantic adjudication and the governed R5 input/replay remain outstanding. Neither historical R5-RES nor BSD-R2-A1 is promoted.

### Why a quadratic character is useful

At analytic rank one the trivial-character special value is zero. Thus its dual-exponential value cannot directly detect whether the actual base class is divisible by 2. The protected residual criterion does not require a witness at the base: one nonzero legitimate finite-layer residual image suffices.

The first real quadratic layer is obtained by adjoining the square root of 2. Its nontrivial character has conductor 8. We will use its special value to construct an integral local pairing rather than attempt to reduce a rational dual exponential modulo 2. An integral class divisible by 2 has an even pairing with every integral dual class. Finding an odd pairing rules out divisibility.

### Exact modular symbols instead of approximate special values

For the curve 53a1 the weight-two form has level 53 and Hecke eigenvalue at 2 equal to -1. The standard Manin presentation uses 54 symbols, indexed by the projective bottom row of a determinant-one matrix modulo 53. Orient each path from the image of 0 to the image of infinity.

The order-two and order-three relations express that reversing a path negates it and that the oriented boundary of a triangle is zero. For plus symbols impose invariance under complex conjugation. At 2 the Hecke correspondence acts on path endpoints by the three maps

$$
r\longmapsto r/2,\quad (r+1)/2,\quad 2r.
$$

Continued-fraction convergents decompose each path into determinant-one paths. These operations give integer linear equations for the 54 symbol values. Imposing the eigenvalue -1 produces a matrix with rank 53 modulo the prime 101, and an exact primitive integer null vector. These two facts prove that its rational nullspace has dimension one.

The actual newform supplies a nonzero solution of these equations. The protected relative-period saturation and odd differential transport of Section 12 and R5-RECIP identify the primitive plus functional with twice the real part of the modular integral divided by the least positive Néron period, up to an odd unit. Because the real curve is connected, an exchanged pair of homology generators has real coordinates equal to half the real period. This is the same integral index-two effect discussed in Section 15, now applied to the actual relative modular symbols.

| Cusp | Primitive symbol | Character of conductor 8 | Product |
| --- | ---: | ---: | ---: |
| 1/8 | 1 | 1 | 1 |
| 3/8 | -1 | -1 | 1 |
| 5/8 | -1 | -1 | 1 |
| 7/8 | 1 | 1 | 1 |

The sum is exactly 4. The finite Fourier identity relating modular symbols to the twisted central value uses the quadratic Gauss sum of magnitude $2\sqrt2$. If $\Omega$ is the least positive real period and $u$ an odd unit, the resulting exact value is

$$
L(E,\chi_8,1)/\Omega=u/\sqrt2.
$$

The sign and odd-unit ambiguity do not affect the parity test. An extra power of 2 would affect it; that is why the primitive relative-period normalization is indispensable. The character is ramified at 2, so there is no additional Euler factor there. The tame factor at 53 in Kato's auxiliary formula will be inserted later, not silently omitted from the auxiliary class.

The [standard-library replay](https://github.com/grandchallenge/MATHSOLVE/blob/dae3ce8f3768cd70997f6fb9f0ee06ceb9248414/work_packages/BSD_R5_CW_P2_CURVE/13_53A1_FINITE_CHARACTER_REPLAY.py) constructs the integer matrix, checks the null vector, certifies its rank by reduction modulo 101, and evaluates the four paths. It requires no L-function database, floating-point approximation or class group software.

### Turning a character value into an odd integral measurement

Use the integral normalized map of Section 15 on a primitive exchanged-basis input. Its rational plus projection is half a primitive sign eigenvector; the plus period of the differential is also half a primitive real period in that basis. Their ratio is the inverse real period up to an odd unit, not half that inverse period. This is the exact Betti/de Rham source correspondence that must be adjudicated.

Twist the output by the fixed Tate twist to the elliptic Tate module, and project the full cyclotomic tower to its real tower by corestriction. No division by the size of the sign group is used. For the local field $K=\mathbb Q_2(\sqrt2)$, write $x$ for the dual-exponential scalar of the resulting integral class. The trivial character gives trace zero, and Kato's conductor-8 character test, with the above period interface, gives

$$
x-\sigma(x)=u/\sqrt2,\qquad
x+\sigma(x)=0.
$$

Thus $x=u/(2\sqrt2)$. Here $\sigma$ is the nontrivial automorphism of the quadratic field. The trace rather than the average is the appropriate operation for corestriction.

At good reduction take a formal-group point $P$ whose formal parameter is $\sqrt2$. This is a legitimate point because its parameter has positive local valuation. The invariant-differential logarithm is

$$
\log(P)=\sum_{j\geq1} b_j(\sqrt2)^j/j,
\qquad b_j\in\mathbb Z_2,\quad b_1=1.
$$

The series converges. Its odd part is $B\sqrt2$ with $B$ odd: the linear term contributes one to $B$, while each higher odd term contributes an even integer. Write the even part as $A$. Local Tate duality and the exponential/logarithm adjunction yield the pairing with the integral Kummer class of $P$:

$$
\mathrm{Tr}_{K/\mathbb Q_2}
\left(\frac{u}{2\sqrt2}(A+B\sqrt2)\right)=uB.
$$

This is an odd 2-adic integer. If the original integral Kato class were divisible by 2, the exact coefficient sequence and bilinearity of the integral Tate pairing would force this number to be even. Therefore under the named Kato period and local-duality interfaces the first real quadratic layer has a nonzero residual localization.

The calculation uses one actual integral local point, not an assumed formula for the whole logarithm lattice over a ramified field. The local pairing proves nonvanishing of the finite residual class, rather than computing every coordinate of it.

### Preserve the actual auxiliary Euler-system factors

The normalized unsmoothed map is not automatically the historically selected R5 Euler-system generator. The admitted integral auxiliary families of Kato's Theorem 12.6 allow a particular choice of smoothing parameters and relative path. The relative path $0\to1/8$ has odd primitive plus symbol. Its integral Poincare-dual image is a candidate primitive exchanged-basis input; the exact source quotient and actual stable lattice correspondence must be checked.

Choose smoothing parameters 107 and 637. Both are 1 modulo 53, coprime to 6 times 53, and coprime to each other. The primes 7 and 107 are 3 modulo 4, hence excluded from the protected selected auxiliary-prime set, which splits the square root of -1. The prime 13 has irreducible residual cubic, so its Frobenius has order three rather than the required rank-one residual quotient. The factorization of 637 is $7^2\cdot13$. These are exact checks on the candidate choice, not a change to the historic selected generator.

Kato's Lemma 13.10(2) relates the smoothed auxiliary class to the unsmoothed map by two smoothing factors and the tame factor at 53. After the fixed Tate twist and real projection, the reductions of the three factors are each of the form one plus the group element of an odd unit. Since 107, 637 and 53 are each 3 or 5 modulo 8, their images modulo sign are odd powers of the procyclic generator 5. Each factor is consequently the variable $U$ times a power-series unit modulo 2. The combined multiplier is

$$
U^3 v(U),\qquad v(0)=1.
$$

Do not cancel these factors at augmentation: they can annihilate a nonzero class there. Instead consider the exact real residual Iwasawa cohomology. Its procyclic variable acts injectively by the order-three argument of Section 15. At real layer $n$ the residual group ring is the quotient by $U^{2^n}$, and the exact coefficient sequence identifies the kernel of specialization of degree-one cohomology with $U^{2^n}$ times the module.

The first quadratic layer witness means the unsmoothed residual class is not divisible by $U^2$. Its product with the three smoothing factors cannot be divisible by $U^8$: cancellation would force the original class to be divisible by $U^5$, hence by $U^2$. Consequently the specified auxiliary sequence has a nonzero finite residual image by the real layer of degree eight, provided the source and input comparison is verified. No explicit computation of a class at degree eight is asserted; the bound follows from exact cohomology and the first-layer pairing.

### Replay and theorem boundaries

Run the protected Python replay above. Expected output includes rank 53 modulo 101, symbol values 1, -1, -1, 1, quadratic sum 4, three smoothing factors of initial degree one, and PASS. The calculation uses a 54-column integer matrix and small polynomial and congruence tests. It does not certify the source period comparison or local Tate pairing theorem.

| Node | Supported result | Remaining boundary |
| --- | --- | --- |
| CURVE-43 | Exact Manin-symbol and character calculation | Actual relative period normalization |
| CURVE-44 | Odd local pairing, conditional finite residual witness | Independent Kato Betti/de Rham, twist and trace verification |
| CURVE-45 | Exact smoothing reduction and conditional degree-eight bound | Actual auxiliary generator and protected R5 correspondence |
| R5-RES | Required legitimate finite residual nonvanishing | Governed replay and adjudication |
| R5-PRIM | Determinant primitivity | Separate downstream replay |
| BSD-R2-A1 | Restricted leading-term equality | Unproved |

**Proved:** the finite integer arithmetic, the odd logarithm coefficient, the trace calculation and the finite-layer bound under the stated interfaces. **Checked:** the exact locked Kato source, previous protected normalization, and arithmetic replay. **Open:** independent source-semantic scrutiny of the exact factor of two in the period comparison, auxiliary lattice and selected R5 identity, followed by the governed finite witness replay. **External verification:** independent mathematical review, not supplied by internal role-separated scrutiny or CI.

**First executable step:** independently verify Kato's Theorem 12.5(1) and the source quotient/lattice correspondence for this exact path and smoothing pair, then adopt or reject this actual auxiliary input under the protected R5 operation. If verified, the odd pairing and degree-eight bound give a finite residual witness without a relative Colmez–Wang family construction. Do not infer determinant primitivity or a BSD equality before the separate governed replays.

Sources: [Kato, Astérisque 295 (2004), §§4.7, 4.10, 6.3, 8.1–4, 8.11, 9.3–4, 12.5–6, 13.10–12](https://www.numdam.org/item/AST_2004__295__117_0.pdf); exact source identity and proof details in [CURVE-43–45](https://github.com/grandchallenge/MATHSOLVE/blob/dae3ce8f3768cd70997f6fb9f0ee06ceb9248414/work_packages/BSD_R5_CW_P2_CURVE/13_53A1_FINITE_CHARACTER_WITNESS.md). Continue via [issue #1396](https://github.com/grandchallenge/MATHSOLVE/issues/1396).

## 17. Auditing the actual integral comparison and Euler-system input

!!! info "Result status — 5 December 2026"
    **Qualified source reconstruction, not independent source admission.** [MATHFORGE #695](https://github.com/grandchallenge/MATHFORGE/pull/695) preserves the exact [source comparison packet](https://github.com/grandchallenge/MATHFORGE/blob/fffc7b2e7ad2dca671dbf3b5f599a97714133ab6/sources/BSD-001/R5_RES_P2_53A1_FINITE_CHARACTER_SOURCE_RECONSTRUCTION.md). The original printed Kato formulas were visually inspected. The integral comparison map, exact auxiliary input and tower correction are now explicit. Independent source-semantic scrutiny is requested through [the existing alternative-witness assignment #239](https://github.com/grandchallenge/MATHFORGE/issues/239). Historical R5-RES and BSD claims are not promoted.

### The comparison must be a map, not an assumed unit

A modular parametrization can have even degree. Simply assuming the degree contributes no factor of 2 would invalidate a parity argument. Instead let $q:X_1(53)\to E$ be the composition through the optimal curve at level 53 and the selected odd isogeny. Translate the image of infinity to the origin. The cusps of $X_0(53)$ are rational, their images are torsion, and irreducibility of $E[2]$ implies that rational torsion has odd order.

Choose an odd integer $m$ killing those images. The map $b=[m]q$ is a genuine map of pairs from the modular curve with its cusp set to the elliptic curve with its origin. Poincare duality converts the pushforward on relative paths into a cohomological trace. More explicitly, restrict to the preimage of the punctured elliptic curve and take the finite trace. The cohomology of an elliptic curve punctured at just its origin in degree one equals that of the complete curve. Hence

$$
P=m^{-1}b_*
$$

is a comparison map integral at 2. Every Manin path on the curve $X_0$ lifts to the curve $X_1$ with the same upper-half-plane endpoints. Optimality and the odd isogeny then give surjectivity onto the actual integral elliptic lattice. The rational Hecke quotient isolates the newform, so the same map identifies the source lattice with the actual elliptic lattice. This is the reconstructed literal-2 comparison, not an invocation of Wuthrich's odd-prime integrality theorem.

If $q^*\omega=a\omega_f$, the de Rham trace sends $\omega_f$ to $(\deg q)/a$ times $\omega$ under $P$. That scalar can be even. It is retained in the map on both sides of the Betti/de Rham period identity, rather than inserted a second time as an arbitrary normalization of the input. For the actual connected real elliptic curve, the projected period has two equal coordinates $\Omega/2$ in the dual exchanged basis. A primitive input with odd coordinate sum has projected coordinates $v/2$ with $v$ odd. Their ratio is therefore $v/\Omega$. The explicit source path is the image of the path from zero to infinity under the matrix with rows $(1,0)$ and $(8,1)$. Its primitive plus-symbol value is odd, as checked in Section 16.

### What the printed source actually measures

Kato's Theorem 12.5(1), printed page 221, uses an unaveraged character sum. At weight two and critical index one the displayed complex-period factor is one. The source removes the prime 2 from the L-function, not the tame factor at 53. The fixed Tate twist is product with the compatible system of roots of unity, followed by corestriction to the real cyclotomic tower. It is not a rational sign projection.

For the finite quadratic character of conductor 8 this gives the period ratio and character trace of Section 16. The local dual exponential is paired against the logarithm using the field trace, not its average. The formal point with parameter $\sqrt2$ has an odd logarithm coefficient in the anti-invariant direction, giving the proposed odd integral Tate pairing. The primary source formulas and the comparison mechanism now have exact review targets; the independent specialist must still adjudicate their compatibility.

Kato's printed equation (13.10.1), page 230, also fixes the precise multiplier. Before the Tate twist the factors are

$$
c^2(1-\sigma_c)(d^2-d^2\sigma_d)
(1+53^{-2}\sigma_{53}^{-1}).
$$

The twist sends the action of $\sigma_a$ on the original class to that of $a^{-1}\sigma_a$ on the twisted class. Thus the post-twist factor is exactly

$$
B_{c,d}=(c^2-c\sigma_c)(d^2-d\sigma_d)
(1+53^{-1}\sigma_{53}^{-1}).
$$

For $c=107$ and $d=637$, the three residual factors each have initial procyclic degree one. Their product has degree three. The degree-eight finite-layer detection bound of Section 16 consequently retains every actual auxiliary factor. The Frobenius formula in Example 13.3, printed page 225, was also visually checked: its polynomial on the Tate-twisted representation uses arithmetic Frobenius, while the preceding polynomial on the untwisted representation uses inverse Frobenius. The good-prime norm factor is $1-a_\ell\ell^{-1}\sigma_\ell^{-1}+\ell^{-1}\sigma_\ell^{-2}$.

### Correcting the tower before replaying the derivative

The chosen smoothing parameters have prime divisors 7, 13 and 107. Kato Example 13.3 defines the auxiliary Euler system at conductors avoiding these primes, apart from its required powers of 2. Excluding them merely from the derivative-prime set does not itself establish the full tower hypothesis. Construct the auxiliary tower with $S'=S\cup\{7,13,107\}$ instead.

All three primes were already excluded by the protected derivative-prime conditions: 7 and 107 do not split in the required quadratic field $\mathbb Q(i)$, and the residual Frobenius at 13 has order three rather than the selected rank-one quotient. Thus no new derivative-prime subset is needed. The source auxiliary classes are unramified at those additional good primes, and the selected derivative fields are also unramified there. The inertia group is unchanged under such an extension; restriction of a descended derivative class to inertia is zero if its restriction upstairs is zero. This supplies the mechanism for retaining the original unramified local Selmer conditions. The exact descent and determinant-system correspondence must still be replayed in the historical operation, rather than silently changing its input.

### The acceptance test

The source packet fixes the original paper, formula locations, relative comparison map, path, smoothing pair, finite-layer bound and precise tower correction. It requests an independent specialist to confirm the Betti and de Rham factor, local adjunction, source auxiliary identity and original Selmer-condition descent, or identify a concrete counterexample.

**Proved within the reconstruction:** exact algebraic twist factors and the odd cusp-annihilator map, with the stated standard Hecke and Poincare duality interfaces. **Checked:** printed original formulas, protected arithmetic replay and source identities. **Open:** independent source-semantic adjudication and governed replay with the exact historical R5 input. **External verification:** the specialist return, not internal logical review or green CI.

**First executable step:** resolve the exact review packet in [MATHFORGE #239](https://github.com/grandchallenge/MATHFORGE/issues/239). Only a valid source decision followed by the governed finite Kolyvagin-system replay can reopen R5-RES. The subsequent determinant primitivity and BSD conclusions require their own proof obligations.

## 18. A degree-four witness by a finite norm identity

!!! info "Result status — 5 December 2026"
    **Exact finite arithmetic and conditional auxiliary witness.** [CURVE-46–48](https://github.com/grandchallenge/MATHSOLVE/blob/162c0df682a7b7e0ab5be3fbfa1e5a06576e3a99/work_packages/BSD_R5_CW_P2_CURVE/14_53A1_DEGREE4_NORM_WITNESS.md) uses the other auxiliary family in Kato's Lemma 13.10. The complete residual smoothing multiplier becomes an actual relative norm operator in the degree-four real cyclotomic layer. This verifies the smoothing transport by a different method from the earlier power-series bound. The inherited source period and pairing interfaces and the exact R5 instance replay remain subject to material scrutiny. No uniform R5-RES result or BSD theorem is claimed.

### Choosing the input rather than dividing out a factor

Section 16 used a source family with an additional Euler factor at 53, of initial procyclic degree one modulo 2. Kato's original paper has two auxiliary families. We can use the family indexed by a rational cusp instead of the family indexed by a determinant-one integral matrix. Its extra Euler polynomial comes from the denominator of the rational cusp, not automatically from the conductor of the elliptic curve.

The exact Manin vector gives the path from infinity to $2/13$ by the three Farey edges through 0 and $1/6$. Consecutive fractions have determinant of absolute value one. The three primitive symbol values are 0, 0 and 1. Kato §5.5, printed page 156, identifies the weight-two input of this family with the integral relative path from $2/13$ to infinity, with the reverse orientation irrelevant to parity. Thus it is another primitive input under the actual integral comparison of Section 17.

After the Tate twist and real corestriction, the normalized zeta map factors through the free rank-one conjugation coinvariant lattice of Section 15. All primitive inputs therefore differ on the real normalized class by an odd scalar, by linearity. The conditional first quadratic layer witness of Section 16 transfers to the new primitive input. This does not mean that an arbitrary smoothed Kato class, for example twice a class, is primitive.

Choose the denominator 13 and smoothing primes 131 and 443. Both are 1 modulo 13 and 3 modulo 8, and satisfy the coprimality conditions in the printed Kato Lemma 13.10(1). The four paths in its formula coincide because the smoothing primes are 1 modulo 13. Direct point enumeration gives 17 points on the reduction of 53a1 over the field with 13 elements, so $a_{13}=-3$.

After the fixed Tate twist the actual multiplier is

$$
B=(c^2-c\sigma_c)(d^2-d\sigma_d)
(1-a_{13}\sigma_{13}^{-1}/13+\sigma_{13}^{-2}/13),
\qquad c=131,\quad d=443.
$$

The third factor reduces to a unit in the characteristic-two procyclic power series ring because its augmentation is one. It is not necessary to cancel or omit a tame factor. The correct factor is different because the source family is different. The two smoothing factors have initial degree one each.

### At the degree-four layer the product is exactly a norm

Let $Q_n$ be the number field of degree $2^n$ in the real cyclotomic tower, and let $g$ denote the group element associated with 5. At $Q_2$ the Galois group has order four. Its group ring over the field with two elements has the relation $g^4=1$.

The sign-free exponents of 131, 443 and 13 modulo 16 are 3, 1 and 3 respectively. Thus the exact finite residual multiplier is

$$
\overline B=(1+g^3)(1+g)(1+g+g^2)
=1+g^2.
$$

To check the equality, the first two factors multiply to $g+g^3$; multiplication by the third and reduction using $g^4=1$ gives $1+g^2$. This is precisely the sum over the two automorphisms of $Q_2$ fixing $Q_1$. In other words it is the relative norm operator.

Let $z_n$ be the integral normalized real class for this primitive input and $a_n$ its actual auxiliary sequence. Under the exact source identity, reducing modulo 2 at the degree-four layer gives

$$
\overline a_2=(1+g^2)\overline z_2
=\mathrm{res}_{Q_2/Q_1}
 \mathrm{cor}_{Q_2/Q_1}(\overline z_2)
=\mathrm{res}_{Q_2/Q_1}(\overline z_1).
$$

The middle equality is the restriction-corestriction identity for Galois cohomology; the last equality uses the actual norm compatibility of the normalized real class. This is a direct formula for the residual auxiliary class at a specific layer.

The global restriction map here is injective. The residual splitting field of the elliptic curve has group $S_3$ and an imaginary quadratic subfield, whereas the real cyclotomic extension is abelian and totally real. The residual image thus remains $S_3$, with no fixed vectors. Inflation-restriction proves the claimed injection. A nonzero global residual class at $Q_1$ remains nonzero in $Q_2$. Consequently the source-dependent odd pairing at the first quadratic layer implies a nonzero residual auxiliary class at degree four. No extrapolation to a sampled tower level is needed.

The previous power-series criterion gives the same bound: the smoothing multiplier has initial degree two, while the normalized class is not divisible by $U^2$. Their product cannot belong to $U^4$ times the torsion-free residual module. The finite norm identity is a separate proof of this transport step. It does not independently verify the inherited source period and local pairing normalization.

### Exact replay and negative control

Run the [protected standard-library replay](https://github.com/grandchallenge/MATHSOLVE/blob/162c0df682a7b7e0ab5be3fbfa1e5a06576e3a99/work_packages/BSD_R5_CW_P2_CURVE/14_53A1_DEGREE4_NORM_REPLAY.py) beside the Section 16 Manin replay. It verifies the three Farey edges, point count at 13, primality and congruences, and multiplies the three factors as bit masks in the four-element group algebra. Conversion to the basis $U=g-1$ independently gives $U^2$ modulo $U^4$. Expected output: PASS, path 1, Hecke coefficient -3 and multiplier $1+g^2$. Multiplication by a scalar 2 gives the zero residual class, a negative control against arbitrary-input primitivity. The computation is small and exact.

### The precise scope of an R5 replay

The protected WP60T theorem applies to every **admitted** rank-one Euler system; R5-LIFT identifies its first Kolyvagin component with the original Euler-system class. The current construction chooses an explicit instance. It does not require a new Human Steward approval just to instantiate that theorem within its admitted scope. It does require the source and derivative interfaces to be checked for the exact choice.

For this family the extra excluded primes are 13, 131 and 443. The first has residual Frobenius of order three, and the other two are 3 modulo 4, so all three are already absent from the selected derivative-prime set. As in Section 17, define the auxiliary construction with the enlarged set of excluded primes, then verify descent to the original unramified Selmer conditions. The enlarged construction set cannot silently replace the protected determinant complex.

At the height-one prime generated by 2, every nonzero residual procyclic series is a unit. Both the degree-eight candidate of Section 16 and the new degree-four candidate have smoothing multipliers of this kind, so under their actual source identities and compatible derivative preimages they describe the same normalized height-one cyclic cohomology submodule. An arbitrary integral multiple by 2 does not. A single fixed-curve witness also cannot prove a uniform assertion over the selected BSD class.

### Review and evidence status

The current effective GCL staffing standard allows the same authoring system to perform distinct read-only logical audit passes. The exact candidate, role, system, pass identifier, review criteria, evidence, disposition and open obligations are recorded. Routine protected integration requires neither a fresh human signoff nor a second account. Source-semantic adjudication nevertheless requires material specialist scrutiny where the governing source contract demands it. A different system identity is not itself evidence of independence. The new norm proof is a genuinely different verification method for the finite smoothing transport, not a self-issued independent source verdict.

**Proved within the reconstruction:** primitive-coinvariant invariance, the exact finite norm identity and residual restriction injectivity, and the degree-four witness under the stated source identity. **Checked:** original Kato formula, integral path definition and exact arithmetic. **Open:** actual period/adjunction and auxiliary source adjudication, original Selmer-condition replay and the governed selected-curve R5 instance. **External verification:** independent evidence where materially required, not multiplication of accounts or review labels.

Continue the exact source review in [MATHFORGE #239](https://github.com/grandchallenge/MATHFORGE/issues/239), and the research in [MATHSOLVE #1396](https://github.com/grandchallenge/MATHSOLVE/issues/1396). Historical R5-RES remains closed until the governed witness replay; no downstream determinant or BSD promotion follows automatically.

## 19. The degree-four witness on the original Euler-system tower

!!! info "Result status — 6 December 2026"
    **Exact finite arithmetic and reconstructed original-tower compatibility.** [CURVE-49–51](https://github.com/grandchallenge/MATHSOLVE/blob/7d8f04e1bb87de4097b1a9f8950346d7019ab0c4/work_packages/BSD_R5_CW_P2_CURVE/15_53A1_ORIGINAL_TOWER_WITNESS.md) replaces the previous auxiliary choice with a rational cusp of denominator 8 and smoothing primes 11 and 59. This preserves the degree-four norm identity without enlarging the protected ramification set or changing the Selmer structure. The inherited period, integral lattice and local pairing interfaces remain subject to material source-semantic scrutiny. No historical R5-RES reopening, uniform theorem or BSD certification is claimed.

### Why the choice of smoothing primes matters

An Euler system is not just a sequence of classes along a single cyclotomic extension. It assigns compatible integral classes to a family of finite abelian fields, with specific norm relations whenever one field is enlarged. The determinant and Kolyvagin constructions depend on those relations. Finding a nonzero class in one field does not suffice if that class cannot be embedded in the required family.

Section 18 used denominator 13 and smoothing primes 131 and 443. The rational-cusp construction in Kato's paper excluded these primes from its allowable conductors, so we needed a separate enlarged ramification set and a subsequent descent argument.

We can avoid this entirely. In the protected WP60T tower, a prime $q$ outside the original ramification set contributes the maximal 2-primary subextension of the ray class field of finite modulus $q$. For the rational field the ray class group has order $(q-1)/2$, since the units identify opposite residue classes. At primes 11 and 59 these orders are 5 and 29. Both are odd, so the corresponding 2-primary fields are trivial. The original tower never ramifies at either smoothing prime.

This is stronger than showing that the smoothing primes are absent from the selected derivative-prime set. It covers the entire field family required in the Euler-system definition, including finite subfields that are not individual derivative fields.

### Four paths and an exact relative norm

Take Kato's rational-cusp family with $A=8$, $a=1$, $c=11$, $d=59$, and weight two. The four relative path inputs in Lemma 13.10(1) are indexed by

$$
a,\quad ac,\quad a/d,\quad ac/d
\pmod 8.
$$

They are respectively 1, 3, 3 and 1. Their primitive plus-symbol values, using the exact arithmetic of Section 16, are 1, -1, -1 and 1, with an irrelevant common orientation sign. Each gives a primitive conjugation-coinvariant input. Once the normalized map is twisted and corestricted to the real tower, its values on these inputs reduce to the same residual class. This uses equality modulo 2 on the free rank-one coinvariant lattice, not equality of the four integral Betti vectors.

There are no primes other than 2 dividing the denominator 8. Consequently the extra Euler polynomial product in this source family is empty. All four scalar coefficients in the source formula are odd and stay odd after the Tate twist. At the degree-four layer, both smoothing primes have cyclotomic exponent one: 11 and 59 are congruent to minus 5 modulo 16.

Writing $g$ for the real cyclotomic group generator, the entire residual multiplier is therefore

$$
1+g+g+g^2=(1+g)^2=1+g^2.
$$

This is the same relative norm as in Section 18, but requires only two smoothing factors, no auxiliary odd denominator prime, and no separate tower modification. With $z_n$ the normalized integral real class and $C_{Q_n}$ the specified auxiliary class, the exact residual relation is

$$
\overline C_{Q_2}=\mathrm{res}_{Q_2/Q_1}(\overline z_1).
$$

Here $Q_n$ denotes the number field of degree $2^n$. By the residual $S_3$ restriction argument of Section 18, the restriction is injective. The conditional odd local pairing of Section 16 thus supplies a conditional nonzero class at degree four for this exact auxiliary family.

The [protected arithmetic replay](https://github.com/grandchallenge/MATHSOLVE/blob/7d8f04e1bb87de4097b1a9f8950346d7019ab0c4/work_packages/BSD_R5_CW_P2_CURVE/15_53A1_ORIGINAL_TOWER_REPLAY.py) checks the four paths, coprimality, the odd ray class group orders and the finite group-ring product. Prime 13 serves as a negative control: its real ray group has order 6, with a nontrivial 2-primary part, so one cannot apply the same tower argument to it.

### Construct the class at every finite field

Let $S$ be the original protected ramification set, containing the infinite place, 2 and 53. Denote by $\mathcal K$ the original WP60T compositum of the real cyclotomic tower and the 2-primary ray fields at primes outside $S$. This tower is unramified at 11 and 59 because their own 2-primary ray fields are trivial, and at 53 because that prime was already excluded.

For each finite field $F$ in $\mathcal K$, let $f_F$ be its minimal abelian conductor and set

$$
m_F=\mathrm{lcm}(8,f_F).
$$

Kronecker-Weber gives the inclusion $F\subset\mathbb Q(\zeta_{m_F})$, and conductors are divisible along nested fields. Every chosen cyclotomic conductor avoids the forbidden smoothing primes and 53. The floor 8 keeps the source denominator and prime 2 present, without introducing an additional odd prime. In particular this rule works even for a subfield of a compositum whose minimal conductor is smaller than the ambient conductor.

Write $a(m)$ for the actual integral Kato auxiliary class at the allowed cyclotomic conductor $m$, transported through the integral lattice comparison of Section 17. Define

$$
C_F=\mathrm{cor}_{\mathbb Q(\zeta_{m_F})/F}a(m_F).
$$

The source class is unramified outside the allowed places after passage to cohomology over the open set defined by $S$; corestriction preserves this property. For nested fields $F\subset F'$ transitivity of corestriction reduces the compatibility of $C_F$ and $C_{F'}$ to Kato's original norm relation at the two cyclotomic conductors. The new odd prime divisors of the larger conductor are exactly the newly ramified primes in the BSS set $S(F')\setminus S(F)$.

At each such good prime, the source factor equals

$$
1-a_\ell\ell^{-1}\sigma_\ell^{-1}
+\ell^{-1}\sigma_\ell^{-2},
$$

which is the BSS inverse-Frobenius polynomial using the actual self-duality of the elliptic Tate module. Equivariance of corestriction carries it to the corresponding polynomial on the smaller field. Hence the resulting family satisfies BSS Definition 6.4 at rank one on the original tower under the stated source lattice identity. The original canonical Selmer condition follows through the already protected WP60T replay and BSS Lemma 6.6. We do not introduce a different condition at the bad prime 53 or require a separate descent argument for an enlarged set $S$.

For the first two real cyclotomic layers, the minimal conductors are exactly 8 and 16. The family therefore specializes to the exact finite classes used in the norm identity above.

### From the actual auxiliary class to the selected determinant coordinate

The protected equivariant R5-LIFT construction identifies the first component of the Kolyvagin system of an admitted Euler system with the original Euler-system class. For this exact family, the conditional degree-four nonzero residual class is consequently the nonzero first component at coefficient modulus 2 and cyclotomic layer 2. It follows that the finite Kolyvagin system is nonzero.

R5-PRIM identifies such finite detection with generator status of the corresponding compatible determinant preimage at the height-one prime generated by 2. Thus the conditional chain for 53a1 is now explicit without modifying the tower or local Selmer groups:

1. Adjudicate the integral source period and local pairing interfaces.
2. Apply the explicit original-tower Euler-system construction.
3. Detect its first Kolyvagin component at the degree-four layer.
4. Apply the protected finite-detection theorem to the matching determinant preimage.

The conclusion concerns this exact chosen family on this curve. A different historical scalar normalization must be compared rather than assumed to be an odd unit; one curve also cannot establish uniform nonvanishing over the whole selected BSD class.

### Evidence status and next action

**Proved within the reconstruction:** the exact four-path calculation, residual relative norm identity, original-tower conductor construction and corestriction compatibility, and conditional selected-instance implication. **Checked:** Kato's printed original formula, the rank-one BSS definition and canonical Selmer/tower hypotheses, and the exact arithmetic replay. **Open:** material source adjudication of the actual period, integral lattice and local adjunction, then the governed selected 53a1 disposition. **External verification:** actual specialist evidence, not multiplication of reviewer identities. Current GCL staffing permits same-system role-separated read-only logical passes; those passes do not certify mathematical truth.

Sources: [Kato (2004), §§5.5, 8.1–12, 12.5, 13.3, 13.10](https://www.numdam.org/item/AST_2004__295__117_0.pdf); [Burns–Sakamoto–Sano II, arXiv:1805.08448v1, pp36–38](https://arxiv.org/pdf/1805.08448v1); [protected reconstruction and replay](https://github.com/grandchallenge/MATHSOLVE/pull/1470). Continue the exact source review through [MATHFORGE #239](https://github.com/grandchallenge/MATHFORGE/issues/239) and research through [MATHSOLVE #1396](https://github.com/grandchallenge/MATHSOLVE/issues/1396).

## 20. The actual integral period and local logarithm

!!! info "Result status — 6 December 2026"
    **Qualified source reconstruction, not independent source adjudication.** [MATHFORGE #703](https://github.com/grandchallenge/MATHFORGE/pull/703) preserves the [exact comparison](https://github.com/grandchallenge/MATHFORGE/blob/91a2a26ddedb755acfdf98b45afc2ffe21cb6c55/sources/BSD-001/R5_RES_P2_53A1_EXACT_PERIOD_ADJUNCTION.md) and executable formal-logarithm calculation. The period ratio and the local pairing are now explicit, including the differential scalar and the possibly even modular degree. Material specialist source-semantic adjudication and the selected R5 instance remain outstanding.

### Keep the two modular scalars separate

Let $q:X_1(53)\to E$ be the parametrization through the optimal curve at level 53, followed by the odd isogeny of protected WP58A. The pullback of the minimal Néron differential is

$$
q^*\omega_E=C\omega_f,\qquad D=\deg(q),
\qquad \omega_f=2\pi i f(z)\,dz.
$$

The differential scalar $C$ is odd by WP58A, which uses the semistable Manin theorem and the odd-degree isogeny argument. The modular degree $D$ may be even. They are not interchangeable.

As in Section 17, choose an odd integer $m$ annihilating all cusp images and let $b=[m]q$. This is a genuine map of pairs to the elliptic curve with its origin. The map on relative homology, transported by Poincare duality and divided by the odd integer $m$, defines the integral comparison $P=m^{-1}b_*$ on cohomology. Manin path lifting and optimality give the entire actual elliptic lattice as its image.

There is a more direct way to see why this comparison factors through Kato's rational newform quotient. Pair the image of any relative path with the elliptic holomorphic differential and its conjugate. Both functionals are integrations of the pullback eigenform or its conjugate. Hecke correspondences act on these integrals by the eigenvalues of the newform. Under Poincare duality this is precisely the defining Hecke relation of Kato's quotient. Since the two functionals separate elliptic homology, the comparison kills the required relations. This avoids assuming that a rational boundary splitting is annihilated merely because the cusp images coincide.

On differential classes, trace composed with pullback is multiplication by the degree. Therefore

$$
P\omega_f=(D/C)\omega_E.
$$

The same comparison transports the Betti period and the actual de Rham class; the factor $D/C$ is not assumed to be a unit and is not inserted a second time as a normalization of the input.

### Compute the conjugation lattice directly

The complex period lattice of the actual elliptic curve is stable under conjugation. Let $\Omega$ generate its positive real sublattice, and complete it to an integral basis $(\Omega,v)$ with $v$ in the upper half-plane. Then the conjugate of $v$ has the form $k\Omega-v$ for an integer $k$.

Complex conjugation acts nontrivially on the residual two-torsion representation, so $k$ is odd. Shifting $v$ by an integral multiple of $\Omega$ makes $k=1$. The two periods $v,\overline v$ now form an integral basis and both have real part $\Omega/2$. The dual cohomology basis is also exchanged by conjugation.

The rational plus projection of the Néron period has coordinates $(\Omega/2,\Omega/2)$. A nonfixed residual input $\gamma$ with coordinates $(x,y)$ has rational plus projection $((x+y)/2,(x+y)/2)$. Its coordinate sum is odd, and the exact ratio is $(x+y)/\Omega$. These are rational Betti projections; no division by 2 of an integral Galois cohomology class is used.

The actual real path functional obtained by integrating the differential and dividing by $\Omega/2$ is a rational multiple $\eta$ of the exact primitive Manin vector of Section 16. Its values span the full 2-adic integer lattice because the relative comparison is surjective and the real functional is primitive. The Manin vector has integer gcd one. Thus $\eta$ is a 2-adic unit.

The conductor-8 character sum of the four Manin values equals 4, and the Gauss sum is $2\sqrt2$. The exact Fourier identity, using the pullback differential scalar, gives

$$
\frac{L(E,\chi_8,1)}{\Omega}
=\pm\frac{\eta}{C\sqrt2}.
$$

This is why the differential scalar must be retained until its oddness is justified. The modular degree disappears through the common comparison, whereas the differential scalar remains in this Fourier identity.

### The unaveraged finite character measurement

Kato's Theorem 12.5(1), transported through $P$ and twisted by the compatible roots of unity, gives the unaveraged character sum. Write $K=\mathbb Q_2(\sqrt2)$ and $x\omega_E$ for the resulting dual-exponential value after corestriction to the first real layer. The trivial character gives trace zero. The nontrivial quadratic character gives the value above multiplied by the odd input coordinate sum. Consequently

$$
x+\sigma(x)=0,\qquad
x-\sigma(x)=\frac{u}{\sqrt2},
\qquad x=\frac{u}{2\sqrt2},\quad u\in\mathbb Z_2^\times.
$$

The trace here is not the average. Berger's Proposition II.5 identifies Kato's ordinary cyclotomic-logarithm definition with the Bloch-Kato dual exponential over any finite local field for a de Rham representation. The projection formula makes corestriction compatible with this logarithm-cup definition. On the de Rham invariant space the operation is field trace.

The actual Weil pairing uses the principal polarization of the elliptic curve. The de Rham pairing is evaluation of the invariant differential on the tangent vector. In local coordinates this follows from the residue pairing: the first-order displacement of the origin by tangent vector $v$ has a principal part $\pm v/t$, whose residue against $\omega=h(t)\,dt$ is $\pm v h(0)$. This is evaluation, not twice evaluation. The only sign ambiguity is cup-product orientation, which cannot change parity.

### Compute the logarithm of an actual point

For the model $y^2+xy+y=x^3-x^2$, introduce the formal coordinates $t=-x/y$ and $w=-1/y$. The equation becomes

$$
w=t^3+(t-t^2)w+w^2.
$$

It determines a unique formal series beginning in degree three. Implicit differentiation gives the invariant differential exactly:

$$
\omega_E=\frac{dt}{1-t+t^2-2w(t)}.
$$

Expand the inverse denominator as $\sum_{n\geq0} b_n t^n$ with integral coefficients and $b_0=1$. The local point with $t=\sqrt2$ lies in the formal group, and its logarithm converges. Write it as $A+B\sqrt2$. Integrating term by term gives its anti-invariant coefficient

$$
B=\sum_{i\geq0}\frac{2^i b_{2i}}{2i+1}.
$$

All denominators are odd. Only the first $k$ terms are required modulo $2^k$, and the leading term is one. The [exact replay](https://github.com/grandchallenge/MATHFORGE/blob/91a2a26ddedb755acfdf98b45afc2ffe21cb6c55/sources/BSD-001/R5_RES_P2_53A1_FORMAL_LOG_REPLAY.py) verifies the implicit and differentiated equations and independently computes each residue using rational and modular arithmetic.

| Modulus | Residue of B |
| --- | ---: |
| 2 | 1 |
| 4 | 1 |
| 8 | 5 |
| 16 | 13 |
| 32 | 13 |
| 64 | 45 |
| 128 | 45 |
| 256 | 173 |
| 512 | 429 |

Under the source interfaces just described, the local Tate pairing with the integral Kummer class of this point is

$$
\mathrm{Tr}_{K/\mathbb Q_2}\left(\frac{u}{2\sqrt2}(A+B\sqrt2)\right)
=uB.
$$

It is odd. An integral cohomology class divisible by 2 cannot have an odd integral pairing. The exact coefficient sequence therefore detects the nonzero residual normalized class, conditional on the actual source comparison. Section 19 transfers this witness to the explicit auxiliary input with denominator 8 and smoothing primes 11 and 59, on the original Euler-system tower.

### Evidence and remaining boundary

**Proved within the reconstruction:** the exchanged real lattice, primitive period ratio, common degree transport, formal differential and anti-invariant logarithm parity, and the pairing implication under the stated classical source interfaces. **Checked:** exact locked Kato definitions, Berger's dual-exponential comparison, protected WP58A and the executable arithmetic replay. **Open:** material specialist adjudication of the source quotient, period and adjunction, followed by the exact selected R5 disposition. **External verification:** actual nonauthor source evidence; role-separated logical passes by the authoring system are not independent source adjudication.

The source packet does not prove the uniform R5 statement, certify the witness, or promote the historical operation. Continue via [MATHFORGE #239](https://github.com/grandchallenge/MATHFORGE/issues/239) and [MATHSOLVE #1396](https://github.com/grandchallenge/MATHSOLVE/issues/1396).

Sources: [Kato (2004), §§4.7, 4.10, 5.5, 6.3, 8.3, 9.3, 12.5](https://www.numdam.org/item/AST_2004__295__117_0.pdf); [Berger (2003), pp100–101 and Proposition II.5](https://www.maths.tcd.ie/EMIS/journals/DMJDMV/vol-kato/berger.dm.pdf); [WP58A differential theorem](https://github.com/grandchallenge/MATHSOLVE/blob/bbeb4438da8ab82aefba94e3705d54b3f9677e0a/work_packages/BSD_R2_A1_WP58A_MODULAR_DIFFERENTIAL_2UNIT/01_MODULAR_DIFFERENTIAL_THEOREM.md).

## 21. Independent vanishing of the localized second cohomology

!!! info "Result status — 7 December 2026"
    **Bounded internal theorem for 53a1.** [CURVE-52–54](https://github.com/grandchallenge/MATHSOLVE/pull/1502) proves that the ordinary global second Iwasawa cohomology of the elliptic Tate module vanishes at the height-one prime generated by 2. It uses the finite-layer residual localization theorem of Section 14 and standard Poitou–Tate duality, not the proposed Kato period or finite-character witness of Sections 16–20. The matching determinant lattice is consequently the entire localized first cohomology lattice. Actual nonvanishing of the specified analytic class and the broader BSD theorem remain separate.

### A different route to the obstruction

The preceding sections have sought a specific nonzero residual Kato class. If such a class is primitive in the ordinary first cohomology and belongs to the determinant image, the second cohomology must vanish at the relevant prime. But can we prove that vanishing without knowing the Kato class at all?

For 53a1 the answer is yes. Section 14 established, by exact arithmetic in the residual cubic field, that localization at 2 is injective for every finite real cyclotomic layer. Poitou–Tate duality gives a way to turn this degree-one result into a degree-two result.

Let $Q_n$ denote the degree $2^n$ number field layer, $V=E[2]$, and $S_n$ the places over 2, 53 and infinity. The Weil pairing identifies the residual representation with its Tate dual. Its global invariants are zero: the residual splitting field has group $S_3$, its only quadratic subfield is imaginary, and hence it is disjoint from the real abelian cyclotomic tower.

Poitou–Tate identifies the kernel of degree-two localization with the dual of the kernel of degree-one localization for the Tate dual. The latter kernel is zero by Section 14. The last term of the finite-module Poitou–Tate sequence is the dual of global invariants, also zero. Thus localization is an isomorphism from global degree-two cohomology to the direct sum of its local degree-two groups.

At real places complex conjugation acts as a transposition on the three nonzero two-torsion points. Its action on the two-dimensional residual module is the regular action of the group of order two. The real Tate cohomology is therefore zero in every degree. This is an explicit check at the prime 2, not a blanket assumption that real number fields have cohomological dimension two for all 2-primary representations.

### The two local terms

At each finite prime local Tate duality identifies degree-two cohomology with the dual of the invariant subspace of the Tate dual. Here the two relevant invariant spaces both have dimension one.

At 2 the residual splitting extension is the quadratic field with square class -53. It is different from the first real cyclotomic quadratic extension, whose square class is 2. The procyclic tower has only one quadratic subextension, so these local fields remain disjoint. The residual local image is always the group of order two, with a one-dimensional fixed line.

At 53 the residual inertia acts by a transposition, because the multiplicative reduction has minimal discriminant valuation one. Its subgroup of order two is normal in the local decomposition group. In $S_3$ the normalizer of a transposition subgroup is the subgroup itself, so the whole local image is again the group of order two. The cyclotomic tower is unramified at 53 and preserves this inertia image. Moreover 53 is 5 modulo 8, so its cyclotomic image generates the real procyclic group. There is exactly one prime above 53 at every layer.

Consequently the two local groups and the global group have the following sizes at *every* layer.

| Group | Dimension over the field with two elements |
| --- | ---: |
| Local degree two at 2 | 1 |
| Local degree two at 53 | 1 |
| Real Tate degree two | 0 |
| Global degree two | 2 |

More is true than a bound on dimensions. Corestriction on local degree-two cohomology is dual to restriction on local invariant vectors. Since the invariant lines do not change, the transition maps are isomorphisms. The single place above each prime is preserved by the cyclotomic action, which acts trivially on the one-dimensional spaces over the field with two elements.

### From a finite calculation to the height-one theorem

Let $\Lambda=\mathbb Z_2[[U]]$, where $U=[5]-1$. Its reduction modulo 2 is the formal power series ring $A=\mathbb F_2[[U]]$. Finite-layer Shapiro and the exact inverse limit identify residual degree-two Iwasawa cohomology with the compatible finite groups just computed. The possible derived-limit obstruction vanishes because the finite-layer degree-one groups are finite.

The result is

$$
H^2_{\mathrm{Iw}}(V)\cong (A/(U))^2.
$$

Now use the exact sequence of coefficient modules obtained by multiplication by 2 on the actual integral Tate module. It gives an injection

$$
H^2_{\mathrm{Iw}}(T_2(E))/2H^2_{\mathrm{Iw}}(T_2(E))
\hookrightarrow H^2_{\mathrm{Iw}}(V).
$$

Only injectivity is needed. Since $U$ annihilates the right hand side, it also annihilates the reduction of the integral second cohomology.

Localize the Iwasawa ring at the height-one prime generated by 2. In this local ring $U$ is a unit, and the uniformizer is 2. The reduction of the localized second cohomology must be zero. Finite generation and Nakayama's lemma now give

$$
H^2_{\mathrm{Iw}}(T_2(E))_{(2)}=0.
$$

There is no assumption about a special value or a Kato class in this deduction. It is a fixed-curve algebraic theorem.

### What this changes for the determinant problem

Over the localized discrete valuation ring, protected WP60A-A1 identifies the ordinary determinant lattice with the zeroth Fitting ideal of second cohomology times the rank-one first cohomology lattice. The Fitting ideal of the zero module is the unit ideal. Thus the determinant lattice is the entire first cohomology lattice for the matching complex.

The protected real-place determinant comparison contributes a unit factor, and its finite strict/Kummer control terms vanish after this localization. These comparisons remain explicit; the result does not identify the individual cohomology groups of every possible Selmer complex.

The analytic question is now concentrated on whether the particular integral Kato class generates this free rank-one localized lattice. The order-three residual invariant argument of Section 15 proves that the reduction of ordinary first cohomology is torsion-free over $A$. Consequently the generator test is exactly nonvanishing modulo 2, detectable at a finite real cyclotomic layer. No separate positive second-cohomology length needs to be computed for this curve.

This does not make an arbitrary integral class primitive. The finite-character witness of Sections 16–20 still needs the correct source normalization. Nor does the theorem establish a uniform statement for other curves or vanishing of every conventional Selmer Iwasawa invariant.

### Evidence and next action

The [exact arithmetic replay](https://github.com/grandchallenge/MATHSOLVE/blob/61d78540df7bf4942d0bf7bb9d6cda69fd09f731/work_packages/BSD_R5_CW_P2_CURVE/16_53A1_HEIGHT_ONE_H2_REPLAY.py) repeats the protected cubic-field localization certificate, checks the finite permutation action, normalizer and real Tate cohomology, and verifies the cyclotomic generator at layers through degree 4096. The all-layer statement follows from the valuation formula, not extrapolation from that finite check.

**Proved:** localized ordinary second-cohomology vanishing and the matching determinant-lattice consequence. **Checked:** exact residual arithmetic and finite duality interfaces. **Open:** the actual normalized Kato class and broader BSD leading-term question. **External verification:** the applicable source and certification decisions; the internal theorem does not need a new reviewer identity to be developed or integrated.

**First executable step:** investigate whether the residual localization criterion can be established for the other selected curves, while testing the actual Kato normalization for 53a1. Do not infer the other curves' local arithmetic from this one example.

Sources: [Sharifi, Iwasawa Theory, Appendix A, Theorems A.0.3, A.0.6 and A.0.8](https://math.ucla.edu/~sharifi/notes/iwasawa-app-a.html); [protected CURVE-37–39 residual localization proof](https://github.com/grandchallenge/MATHSOLVE/blob/f49ea2a00c469d0c62c69fbe593c87f97cea09e4/work_packages/BSD_R5_CW_P2_CURVE/11_53A1_RESIDUAL_LOCALIZATION_TOWER.md); [CURVE-52–54 proof and replay](https://github.com/grandchallenge/MATHSOLVE/pull/1502). Continue through [MATHSOLVE #1396](https://github.com/grandchallenge/MATHSOLVE/issues/1396).

## 22. Finding the exact residual direction and testing it directly

!!! info "Result status — 8 December 2026"
    **Protected bounded research:** [CURVE-55–57](https://github.com/grandchallenge/MATHSOLVE/pull/1513) identifies the residual universal norm direction and the precise integral reduction defect on 53a1. **Protected bounded internal research:** [CURVE-58](https://github.com/grandchallenge/MATHSOLVE/pull/1519) proves a direct local pairing test for that direction, with exact arithmetic replay and role-separated internal scrutiny. Neither result assumes the proposed analytic period normalization. The actual normalized Kato class, uniform BSD and certification remain open.

### Everyone: a detector with two possible readings

Imagine a signal that has to remain compatible as it passes through a sequence of increasingly fine measurements. At the starting level, all signals of the kind we seek have the same invisible reading. At the next level only one nonzero pattern is possible. We have found that pattern and constructed a detector that responds to it and not to zero. What remains is to establish that the signal produced by Kato's analytic construction actually triggers the detector.

### Educated layperson: why the first layer matters

The earlier result established that there is no second-cohomology obstruction at the relevant localized prime. It did not identify the particular element produced by the analytic construction. At the prime two, reducing integral information to binary information at the rational base field can obscure the entire compatible tower.

For this curve the residual tower has a single generator over a formal power series ring. Its base direction is represented by a root of an explicit cubic polynomial. The integral rational-point direction is different. Compatibility with both forces the base reduction to vanish, but it leaves one possible nonzero reduction in the first quadratic extension.

This is an exact restriction, not a numerical search for a likely class. A direct calculation using the norm of an actual formal elliptic-curve point shows that the remaining possible class has a nonzero local pairing. Crucially, the calculation needs neither a special value nor a comparison of analytic periods.

### Technical: the exact image of integral reduction

Continue with the ordinary open-S complex of Section 21. Write $G=H^1_{\mathrm{Iw}}(T_2(E))$, $J=H^1_{\mathrm{Iw}}(E[2])$, $H=H^2_{\mathrm{Iw}}(T_2(E))$, $A=\mathbb F_2[[U]]$ and $\Lambda=\mathbb Z_2[[U]]$.

The exact coefficient sequence at $U$ identifies the base residual connecting map with cup product by the character of $\mathbb Q(\sqrt2)/\mathbb Q$. On the protected cubic-field basis $\theta$, $u=2\theta-1$ and $\pi=\theta^2+3\theta-1$, its coordinates at 2 and 53 are

$$
\begin{pmatrix}
0&1&0\\
0&0&1
\end{pmatrix}.
$$

The residual module is free of rank one over $A$, with base direction $\theta$. The rational point $(0,0)$ on the actual minimal Weierstrass equation has Kummer direction $u$. Global reciprocity and local Tate duality identify the full integral base reduction with that rational-point line, using the protected rank-one and finite Tate–Shafarevich hypotheses.

The coefficient sequence for multiplication by 2 gives an injection of $G/2G$ into $J$ with cokernel $H[2]$. By Section 21, $H/2H$ embeds into $(A/(U))^2$. Completeness makes $H$ a finite module over $\mathbb Z_2$ with at most two generators. The unramified local tower at 53 and Tate uniformization give positive rank over $\mathbb Z_2$, so the dimension of $H[2]$ is at most one. The base reduction must belong to both distinct lines just described and is therefore zero. These two facts determine the entire ideal:

$$
J\cong A,\qquad G\cong\Lambda,\qquad
\mathrm{im}(G/2G\longrightarrow J)=UJ.
$$

At the first real quadratic layer the sole possible nonzero integral residual value is the restriction of $\theta$. The explicit arithmetic and its module-theoretic proof are in [the protected CURVE-55–57 record](https://github.com/grandchallenge/MATHSOLVE/blob/bb6cd4020167b2325918fa29e81f29a5a003a106/work_packages/BSD_R5_CW_P2_CURVE/17_53A1_EXACT_RESIDUAL_NORM_DIRECTION.md), with [companion replay](https://github.com/grandchallenge/MATHSOLVE/blob/bb6cd4020167b2325918fa29e81f29a5a003a106/work_packages/BSD_R5_CW_P2_CURVE/17_53A1_EXACT_RESIDUAL_NORM_REPLAY.py).

### Technical: the direct local pairing

The new bounded result CURVE-58 computes the local mod-2 Tate pairing with the very same formal point used in Section 20, but by a different method. Let $K=\mathbb Q_2(\sqrt2)$ and take the actual formal coordinate $t=\sqrt2$. The equation for $w=-1/y$ gives $w=w_0+w_1t$ with $(w_0,w_1)=(4,2)$ modulo 8. This follows from an exact fixed-point calculation in the ring of integers.

The residual representation is the sum-zero plane of the three-dimensional permutation module of the cubic roots. Its Weil pairing is the restriction of the dot product. The norm-kernel representative of the base class is $2\theta$. By corestriction and Shapiro, the local pairing is the product of two ordinary Hilbert symbols, one over the rational factor and one over the ramified quadratic factor $L$ of the cubic algebra.

With $X=4x$ and $X_\theta=-2+2\theta-\theta^2$, the norm of the formal-point Kummer square class is

$$
q=(6-X_\theta-2w_0)^2-8(1+w_1)^2.
$$

At the rational root $r$, which is 7 modulo 32, this is 1 modulo 8 and thus a square. In the quadratic factor $X_\theta/2$ is $6+4\theta$ modulo 8. Hence $q/4$ is 7 modulo 8 and has square class -1, by Hensel's lemma. The norm projection formula reduces the nontrivial local symbol to a rational one:

$$
(2\theta,-1)_L=(8/r,-1)_2=(2r,-1)_2=-1.
$$

The rational-factor symbol is +1. Their product is -1, so the actual local invariant of the mod-2 cup product is

$$
\mathrm{inv}_K(\mathrm{res}\theta\cup\delta P_t)=1/2.
$$

The [protected proof](https://github.com/grandchallenge/MATHSOLVE/blob/748223a5e263d983ed980fd84422d38f730447f3/work_packages/BSD_R5_CW_P2_CURVE/18_53A1_DIRECT_LOCAL_PAIRING.md) and [exact arithmetic replay](https://github.com/grandchallenge/MATHSOLVE/blob/748223a5e263d983ed980fd84422d38f730447f3/work_packages/BSD_R5_CW_P2_CURVE/18_53A1_DIRECT_LOCAL_PAIRING_REPLAY.py) record the full derivation and finite checks. The analytic pairing calculation and the direct residual calculation are consistent; this does not establish that the analytic class is nonzero.

**Trust quartet:** protected bounded theorem for the residual direction and integral defect; further internally reviewed direct Hilbert-symbol calculation with passing exact replay; open actual Kato quotient/period/adjunction source-semantic decision and selected-instance R5 adjudication; independent certification not claimed. Continue through [MATHSOLVE #1396](https://github.com/grandchallenge/MATHSOLVE/issues/1396), [MATHFORGE #239](https://github.com/grandchallenge/MATHFORGE/issues/239) and the [supporting source-review assignment](https://github.com/grandchallenge/MATH-PROGRAMME/issues/4151).

## 23. An exact generator test and a shorter route to the actual source class

!!! info "Result status — 8 December 2026"
    **Protected bounded research:** [CURVE-59–61](https://github.com/grandchallenge/MATHSOLVE/pull/1520) proves an exact integral character detector. It also gives a shorter source-dependent reconstruction of normalized Kato generation and the specific auxiliary witness. The latter implications retain their material source-semantic review and selected-instance admission obligations. Neither independent certification nor the BSD conjecture follows from internal integration.

### Everyone: from detecting a pattern to measuring its strength

Section 22 found the only possible nonzero binary pattern at the first quadratic layer and verified that a particular point detects it. We now show that the same detector can tell whether a compatible integral class generates the whole ordinary real cyclotomic module. A measurement that is odd is sufficient: it cannot come from a nongenerating multiple.

The reconstruction of Kato's class can also be shortened. Rather than reconstructing an entire integral map between the cusp-path lattice of a modular curve and the elliptic curve, we choose the input directly in the elliptic curve's cohomology. For the particular auxiliary cusp path, only its primitive coordinate is needed. Kato's own path pairing supplies that coordinate.

### Educated layperson: use the same scale on input and output

The normalized zeta construction is linear. If the rational representation is identified with the elliptic-curve representation by a map multiplied by a scalar, applying the inverse map to the output cancels that scalar. One must scale the entire coefficient lattice consistently, not an individual Euler-system class.

This observation removes an unnecessary integral relative-homology comparison from the normalized-map argument. The exact primitive modular-symbol calculation separately shows that the desired cusp path is primitive in the relevant one-dimensional coordinate of the source lattice. Together these observations sharply reduce what has to be checked against the original paper.

### Technical: an integral character detector

Let $G=\Lambda b$ denote the rank-one integral module of Section 22, with $\Lambda=\mathbb Z_2[[U]]$. Define $D(z)$ to be the integral Tate pairing of the layer-one localization of $z$ with the formal-point Kummer class of Section 22. Its target is $\mathbb Z_2$, with reduction modulo 2 equal to the finite invariant bit.

At the first quadratic layer the norm identity is $1+[5]=\mathrm{res}\,\mathrm{cor}$. The projection formula for cup products shows that $D((1+[5])z)$ equals the base pairing of the base class with the Kummer class of the norm of the formal point. The base rational localization is in the Kummer line, which is isotropic. The integral invariant is torsion-free, so the pairing vanishes integrally. Consequently

$$
D([5]z)=-D(z).
$$

This proof does not use an exponential comparison. Section 22 proves $D(b)$ odd. The character $U\mapsto-2$ thus gives an isomorphism

$$
G/(U+2)G \cong \mathbb Z_2.
$$

For $z=f(U)b$, the value is $D(z)=f(-2)D(b)$. Its parity is exactly that of $f(0)$, so $D(z)$ odd is equivalent to generation of the entire rank-one module, not only generation after localization at the prime generated by 2.

The ordinary dual-exponential description is equally precise under the standard local adjunction. The base value vanishes; the layer-one value has trace zero and is $a/(2\sqrt2)$ times the actual invariant differential. The logarithm of the formal point has anti-invariant coefficient $B$ odd. The integral pairing is $\pm aB$, using the unaveraged trace. Therefore the exact coefficient lattice of these dual-exponential values is

$$
\frac{1}{2\sqrt2}\mathbb Z_2.
$$

This lattice belongs to the integral global norm-compatible classes, not to every local cohomology class.

### Technical: normalized generator without the integral pair map

Kato's Theorem 12.5(1) takes arbitrary rational vectors as inputs. The rational compact modular comparison can use the actual pullback through the modular parametrization and the rational Hecke quotient. At trivial diamond character the open boundary at level 53 has Hecke eigenvalue 3 at 2, not the eigenvalue -1 of this elliptic curve. The compact simultaneous eigenspace is the elliptic summand. The comparison uses the same rational map in Betti, de Rham and etale realizations.

Write this rational map as $j$. The transported normalized map is

$$
Z_E(\gamma)=j^{-1}_*z_{j(\gamma)}.
$$

Its definition is unchanged by a common nonzero scalar multiple of $j$. Residual irreducibility makes the transported stable source lattice homothetic to the actual elliptic lattice; the finite-discrepancy argument of Section 15 and linearity give integrality on the latter. No integral averaging over the cover is required.

Choose a primitive exchanged-basis vector directly in the elliptic cohomology. The projected period ratio is $1/\Omega$. The conductor-8 modular-symbol sum on the compact parametrization gives $L(E,\chi_8,1)/\Omega=\pm\eta/(C\sqrt2)$ with both $\eta$ and the differential factor $C$ odd. Under the actual common comparison and ordinary local adjunction, Kato's character formula and unaveraged real corestriction give

$$
D(Z_E(\gamma))=\pm\eta B/C.
$$

This is a unit. The resulting generator implication uses the named source interfaces; it requires no explicit integral identification of a particular relative path.

### Technical: the specified auxiliary family

Kato §5.5 identifies the weight-two input with the integral relative path from $a/A$ to infinity. His canonical quotient pairing in §13.11(2), using §7.13.1, evaluates the corresponding period by path integration. Normalize its real part by the primitive Manin vector on level 53. Integral paths on $X_1(53)$ project to Manin paths on $X_0(53)$, and the paths generate relative homology. The four conductor-8 paths have values $1,-1,-1,1$ up to orientation, so each is primitive for that integral functional. Poincare duality reverses the conjugation sign; in an exchanged cohomology basis an odd anti-invariant coordinate still implies an odd plus coinvariant. Only this parity, rather than an explicit integral trace map of the whole lattice, is required.

Transport all source classes by one lattice isomorphism obtained from the common homothety. In the original-tower family of Section 19, with input denominator 8 and smoothing primes 11 and 59, the residual multiplier at degree four is $U^2$. The normalized generator has image $U$ times a unit in the residual module. Thus the auxiliary image is $U^3e$ modulo $U^4$, the nonzero full norm direction. Equivalently it is the restriction of the explicit class $\theta$ to the degree-four field. The earlier original-tower and determinant comparisons yield the selected-instance implication under their named interfaces.

The [protected research proof](https://github.com/grandchallenge/MATHSOLVE/blob/f48c0c071486a4ce99bdc1278dec924036391bcc/work_packages/BSD_R5_CW_P2_CURVE/19_53A1_PATH_FREE_NORMALIZED_GENERATOR.md) and [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/f48c0c071486a4ce99bdc1278dec924036391bcc/work_packages/BSD_R5_CW_P2_CURVE/19_53A1_PATH_FREE_NORMALIZED_REPLAY.py) record the argument and arithmetic. The replays cover the finite modular symbols, original-tower smoothing, direct Hilbert pairing, unaveraged quadratic trace and 1024 coefficient controls. They are not an independent source verdict.

**Trust quartet:** proved exact integral character detector from protected algebraic arithmetic; internally reconstructed normalized generator and auxiliary witness under stated source interfaces; open material source adjudication and governed selected-instance R5 admission; independent certification not claimed. The reduced review packet is linked from [MATHFORGE #239](https://github.com/grandchallenge/MATHFORGE/issues/239#issuecomment-7512585366), with nonauthor evidence assignment [#4151](https://github.com/grandchallenge/MATH-PROGRAMME/issues/4151). Continue through [MATHSOLVE #1396](https://github.com/grandchallenge/MATHSOLVE/issues/1396).

## 24. Exact integral cohomology and the base-field index

!!! info "Result status — 8 December 2026"
    **Bounded internal theorem for 53a1.** [CURVE-62–64](https://github.com/grandchallenge/MATHSOLVE/blob/74e765a44ffbb86394d8dd5a19ba7c40c535248a/work_packages/BSD_R5_CW_P2_CURVE/20_53A1_EXACT_INTEGRAL_BASE_INDEX.md) identifies the full ordinary integral second Iwasawa cohomology by its two local terms. The image of the rank-one first cohomology at the base field is exactly twice the integral Mordell–Weil Kummer line. No analytic source normalization enters this result.

### Educated layperson: one factor of two is unavoidable

The earlier results established that an integral norm-compatible generator has zero binary reduction at the base field. That does not make its integral base value zero. The present calculation determines exactly how much divisibility is unavoidable: one factor of two, and no more. Thus a generator produces twice an odd multiple of the Kummer class of the rational point.

The reason is an actual finite torsion obstruction in the global second cohomology. We can measure its precise size through the local two-torsion point of the original curve.

### Technical: determine the integral second cohomology

At 2 the unique nonzero local two-torsion point has monic-cubic coordinate $X_r=-2+2r-r^2$, with $r=7$ modulo 32. On the ramified quadratic factor, with uniformizer $b$, the other root coordinate is $X_b=-2+2b-b^2$. The quadratic component of the extended Kummer map at that point is $X_r-X_b=7$ modulo 8. Its square class is minus one, by Hensel's lemma. The real cyclotomic tower cannot make it a square: the unique quadratic extension after adjoining the ramified cubic factor is obtained by adjoining the square root of 2, and the resulting biquadratic field does not contain the square root of minus one. Therefore the local two-torsion point never admits a half; the entire local 2-primary torsion along the tower has order two.

At 53 the unramified tower splits the multiplicative reduction. The Tate parameter has valuation one. A torsion class represented in the Tate quotient must therefore come from a root of unity, and every 2-power root of unity occurs in the unramified tower. Local duality and the compatible inverse limits identify the two local second cohomology groups with $\mathbb Z/2$ and $\mathbb Z_2$, respectively. The former has trivial cyclotomic action; the latter has no cyclotomic invariants.

Global localization onto these two groups is surjective by finite-module Poitou–Tate and exact inverse limits. Section 22 had already bounded the global second cohomology as a rank-one integral module with a single nonzero cyclic finite torsion summand. Its order-two element is the image of the explicit residual norm direction under the multiplication-by-two connecting map. Local duality identifies its evaluation on the local two-torsion point with the Kummer pairing. The quadratic factor is the Hilbert symbol $(b/r,-1)$, which by the norm projection formula is $(2/r^3,-1)_2=-1$. Hence the order-two element maps nontrivially to the local group of order two. A cyclic torsion summand of larger order would send its order-two element to zero, because that element would be divisible by two.

Thus localization is an isomorphism and

$$
H^2_{\mathrm{Iw}}(T_2(E))\cong \mathbb Z_2\oplus\mathbb Z/2
$$

as an integral 2-adic module. Its invariants under the cyclotomic generator form exactly the finite summand. Specialization gives the exact sequence

$$
0\longrightarrow G/UG\longrightarrow H^1(\mathbb Q,T_2(E))
\longrightarrow H^2_{\mathrm{Iw}}(T_2(E))[U]\longrightarrow0.
$$

The middle group is the rank-one integral Kummer lattice generated by the point $P=(0,0)$. The final group has order two. Consequently the specialization image is exactly

$$
2\mathbb Z_2\,\kappa(P).
$$

The following three tests for an integral class in the free rank-one Iwasawa module are equivalent: it generates the whole module; its quadratic-character detector of Section 23 is odd; its base-field Kummer coefficient has valuation one.

The [exact arithmetic replay](https://github.com/grandchallenge/MATHSOLVE/blob/74e765a44ffbb86394d8dd5a19ba7c40c535248a/work_packages/BSD_R5_CW_P2_CURVE/20_53A1_EXACT_INTEGRAL_BASE_INDEX_REPLAY.py) verifies the square-class and Hilbert-symbol inputs, including an exhaustive 4096-pair norm exclusion. The cohomology and specialization conclusions use the mathematical proof, not a simulation. This concerns the ordinary global complex, not an arbitrary Selmer complex.

## 25. Exact signed reciprocity and the target Kato congruence

!!! info "Result status — 8 December 2026"
    **Bounded author-system source reconstruction.** [CURVE-65–67](https://github.com/grandchallenge/MATHSOLVE/pull/1531) identifies exact signed input coefficients, computes the finite reciprocity measurement of the specified auxiliary family, and deduces the requested base congruence for Kato's primitive-coinvariant normalized class under the explicit common comparison and local adjunction. The material source decision and governed selected-instance admission remain separate. No leading-term BSD formula or independent certification is claimed.

### Educated layperson: the signs matter beyond binary arithmetic

Earlier we knew that the four source path inputs were all odd. That is enough for a binary witness, but not for an integral base value. A plus sign and a minus sign agree modulo two, yet the integer smoothing factors they produce can have different divisibility. We now compute the actual signs and distinguish the normalized class from the smoothed Euler-system class. This is why we do not infer the normalization from a binary calculation alone.

### Technical: the imaginary Manin vector fixes the signed source coefficients

The real Manin functional in Section 16 had values $1,-1,-1,1$ on the four conductor-8 paths. Replacing the conjugation relation by its negative, and retaining the Manin and Hecke relations, gives the primitive imaginary functional with values $1,-1,1,-1$. The rank-modulo-101 certificate is again 53, and the full two primitive integer vectors agree modulo two.

The imaginary path functional is anti-invariant on homology. Poincare duality reverses the conjugation sign, so this functional is invariant on the cohomological source quotient. By the same canonical path pairing, integral path generation and common lattice transport as in Section 23, the functional gives the exact primitive plus-coinvariant coordinate. For the chosen source parameters $a=1$, $A=8$, $c=11$, $d=59$, the four input paths are $1,3,3,1$ modulo 8, with coordinates $1,-1,-1,1$ up to common sign.

Let $z$ denote the normalized Kato map on the actual primitive input, transported by the common homothety, twisted and corestricted to the real tower. After the twist the real normalized map factors through the conjugation coinvariant. The four actual outputs are therefore exactly $z,-z,-z,z$. A primitive integral plus-eigenvector of the exchanged basis would instead give twice a primitive coinvariant output. This is a genuinely different convention at 2.

Kato's printed Lemma 13.10(1) has the four alternating coefficients, and the auxiliary Euler-factor product is empty since the denominator is a power of 2. After the Tate twist the smoothing exponents are one in the mixed terms. The exact signed identity for the transported auxiliary class is consequently

$$
C=M z,\qquad M=(c^2+c[c])(d^2+d[d]).
$$

The plus signs are essential integrally. The earlier modulo-two norm identity is unchanged. At the trivial character and the quadratic character of conductor 8 the multiplier has the two exact evaluations

$$
M(1)=467280,\qquad M(\chi_8)=376420.
$$

Their valuations are four and two, respectively.

### Technical: directly measure the auxiliary class

Kato's Theorems 6.6 and 9.7 give a finite reciprocity formula for the actual auxiliary class, not just for the normalized map. At conductor 8 the exponents of the smoothing scalars in the finite formula are both one, by §4.2.4. The signed input vector in the character-weighted sum gives precisely $376420$ times the primitive plus projection. The Gauss sum is $2\sqrt2$, the real modular-symbol sum is four, and the differential scalar from WP58A is odd. With the actual common period comparison and ordinary local adjunction, the unaveraged real trace gives

$$
D(C)=\pm376420\,v_\gamma\eta B/C_{\mathrm{Neron}},
$$

where each of $v_\gamma,\eta,B,C_{\mathrm{Neron}}$ is a 2-adic unit (the input coordinate, Manin period scale, anti-invariant formal logarithm coefficient and differential scalar respectively). Thus $D(C)=4$ modulo 8. On the other hand the exact integral detector satisfies

$$
D(C)=376420D(z).
$$

Cancellation of this specified scalar in the 2-adic integers makes $D(z)$ odd. This is a second route through the primary finite reciprocity formula to the normalized-generator implication; it is not an independent verification of the common comparison and local adjunction used in both routes.

Section 24 now gives the precise base-field arithmetic target

$$
z_0=2v\,\kappa(P),\qquad v\in\mathbb Z_2^\times,
\qquad z_0\equiv2\kappa(P)\pmod4.
$$

The actual smoothed auxiliary class has augmentation multiplier 467280, and hence

$$
C_0\equiv32\kappa(P)\pmod{64}.
$$

These are distinct congruences for distinct normalization contracts. Replacing the primitive coinvariant input by the integral plus eigenvector would give valuation two rather than one. The auxiliary class has valuation five. None of these factors may be silently removed.

The [exact replay](https://github.com/grandchallenge/MATHSOLVE/blob/015ceb5c3b7b29e3436a74a2cd42f7e85e1dda1f/work_packages/BSD_R5_CW_P2_CURVE/21_53A1_SIGNED_SOURCE_BASE_REPLAY.py) verifies the signed Manin vector, all four source coefficients, both evaluations, the unchanged residual degree-four norm, and 1024 odd-unit controls including the incorrect unsigned and integral-plus-eigenvector negative controls.

**Evidence boundary:** the algebraic base index is proved independently of the analytic class; the signed primary-source argument obtains the precise base congruence under the named comparison and adjunction interfaces. The material source decision on those interfaces and the actual chosen Euler-system class remains with [MATHFORGE #239](https://github.com/grandchallenge/MATHFORGE/issues/239), supported by [#4151](https://github.com/grandchallenge/MATH-PROGRAMME/issues/4151). No direct computation of the original étale Siegel-unit cocycle or independent source verdict has been asserted. The rank-one leading-term formula is a further obligation, not an automatic consequence of this congruence.

Sources: [Kato (2004), §4.2.4, Theorems 6.6, 9.7 and 12.5, Lemma 13.10(1)](https://www.numdam.org/item/AST_2004__295__117_0.pdf), printed pp143,163,189,221,230; [Berger, Proposition II.5](https://www.maths.tcd.ie/EMIS/journals/DMJDMV/vol-kato/berger.dm.pdf). The source formula of Burns–Kurihara–Sano, arXiv:1910.07404v2, §2.1, was consulted for comparison, not applied as an odd-prime theorem at 2. Continue through [MATHSOLVE #1396](https://github.com/grandchallenge/MATHSOLVE/issues/1396).

## 26. A material correction to the finite determinant proof

!!! warning "Adverse mathematical finding — 8 December 2026"
    [R5-LIFT correction #1536](https://github.com/grandchallenge/MATHSOLVE/pull/1536) records the false premise, exact source pages and a direct fixed-curve height-one replacement. It does not refute the source authors' theorem, whose hypothesis was not satisfied in our application. The old finite determinant-to-Stark argument and dependent Kolyvagin equivalence need correction. The ordinary direct replay below remains conditional on the actual Kato source identity when asserting analytic primitivity.

### Everyone: two different meanings of no torsion

There is a difference between a point that can be repeatedly divided forever and a point of order two. A group may contain a point of order two without containing a sequence of points of arbitrarily high order. Our earlier argument correctly excluded the latter at a finite local field, but mistakenly concluded there were no points of finite power-of-two order. This was a consequential error in the determinant comparison.

### Educated layperson: retain the missing local information

The earlier finite-level argument used a published theorem with a local cohomology vanishing assumption. For 53a1, two finite places violate that assumption. Both contributions must remain in the calculation. We can nevertheless take a shorter route for this particular curve: the later independent calculation proves that these terms vanish after the specific height-one localization that the determinant question actually needs. Finite-level vanishing and localized vanishing are different assertions.

### Technical: the exact failure

Kataoka and Sano, *On Euler systems for motives and Heegner points*, J.A.M.R. 2(2), 154–208 (2024), [published PDF](https://jamathr.org/index.php/jamr/article/download/Vol-2Issue-2Paper-1/Vol-2Issue-2Paper-1/38199), explicitly define the vee in Hypothesis 3.12 (printed p176) to be the Pontryagin dual. Their Proposition 3.23 proof (printed p182, equation 3.4.3) uses this hypothesis to remove the degree-two local terms at the original finite places. Both printed pages were checked visually.

For $T=T_2(E)$, local Tate duality and the finite coefficient inverse limit give

$$
H^2(F,T)\cong E(F)[2^\infty]^\vee.
$$

The vanishing of $H^0(F,T)$ does not imply this group is zero. Sections 21 and 24 establish actual nonzero local groups for 53a1. At residual coefficient level the local degree-two groups at 2 and 53 both have dimension one. The end of the finite Poitou–Tate sequence surjects onto all the local degree-two terms because global dual invariants vanish. For an auxiliary square-free product $a$, this gives

$$
\dim_{\mathbb F_2}H^2(\mathcal O_{\mathbb Q,S(a)},E[2])
\geq 2+\nu(a).
$$

The claimed rank $\nu(a)$ presentation therefore cannot follow from that argument. The real-place correction does not erase the finite-place terms. The affected finite determinant-to-Stark/basicness and dependent Kolyvagin comparisons require corrective review. Historical records remain available, with warnings on the affected proof entry points.

### Technical: direct replay at the height-one prime

Keep the ordinary open-S real cyclotomic complex for the actual curve, with $\Lambda=\mathbb Z_2[[U]]$ and $R=\Lambda_{(2)}$. Sections 21–22 prove independently that $H^2_{\mathrm{Iw}}(T)_R=0$ and that $G=H^1_{\mathrm{Iw}}(T)$ is free of rank one over $\Lambda$. The ordinary localized complex therefore has only its free first cohomology, and its inverse determinant lattice is $G_R$. This is also the direct WP60A-A1 determinant-lattice calculation with zero second-cohomology length.

If the actual source comparison establishes the nonzero residual value of the specified auxiliary class $C$, it follows directly that $C$ generates $G_R$; no finite determinant-to-Stark or Kolyvagin-system isomorphism is needed. In the signed auxiliary identity of Section 25, the smoothing multiplier is a unit at the prime $(2)$, even though it is divisible by 16 at augmentation. In the ordinary localized determinant calculation the desired equality is then

$$
\mathrm{length}_R H^2_{\mathrm{Iw}}(T)_R
=
\mathrm{length}_R(G_R/RC_R)
=0.
$$

The first equality to zero is independent of the actual Kato source identity. The second is conditional on the actual source-confirmed residual witness. The ordinary open-S determinant line must not be identified by name alone with the historic primitive Kummer Selmer square presentation of WP35. Its exact comparison morphism, cone and analytic input must be matched. The real-place and strict/Kummer local corrections already computed in WP32 and WP46A respectively have zero localized determinant effect, but finite augmentation control alone is not the required global comparison.

**Evidence and remaining obligations:** [adverse source audit and direct conditional replay](https://github.com/grandchallenge/MATHSOLVE/blob/a902d3cec6d3d769a62bdde4517ef478413d6526/work_packages/BSD_R5_CW_P2_CURVE/22_53A1_DIRECT_HEIGHT_ONE_REPLAY_AND_R5_LIFT_CORRECTION.md), [historical R5-LIFT notice](https://github.com/grandchallenge/MATHSOLVE/issues/262#issuecomment-7535953727), [source decision #239](https://github.com/grandchallenge/MATHFORGE/issues/239). The actual Kato material source decision is outstanding; the finite comparison requires repair if used, and the historic primitive determinant identity must be independently matched. No uniform theorem, BSD proof or certification is claimed.

## 27. Directly connecting global cohomology to the primitive Selmer determinant

!!! info "Bounded research — 8 December 2026"
    [CURVE-68–70, MATHSOLVE #1545](https://github.com/grandchallenge/MATHSOLVE/pull/1545), is the fixed-curve theorem package for the primitive classical Kummer Selmer module. It uses the already protected finite residual and Hilbert-pairing arithmetic and the admitted classical duality and infinite ordinary Kummer comparison. Its result is independent of the Kato source normalization. The actual analytic-class and augmentation/Bockstein identifications remain distinct. Consult the linked package for its protected admission status.

### Everyone: the local detector measures the correct obstruction

The earlier calculation found a point whose pairing with the residual global class is nonzero. A nonzero measurement at a finite layer might nevertheless be explained by a small torsion subgroup that disappears in the height-one problem. Here the global class has an extra divisibility property that rules out precisely that explanation. The same detector therefore proves that the global class reaches the free part of the local quotient.

### Educated layperson: a map instead of an assumed equality

The global cohomology module is rank one. The primitive Selmer dual is a torsion module, not another name for that rank-one module. The right comparison is a global-to-local map. Its cokernel, with the remaining global cohomology accounted for, controls the primitive Selmer obstruction. At the required height-one prime the map is an isomorphism, and the primitive Selmer dual vanishes there. This is not the assertion that the Selmer group vanishes at every finite layer.

### Technical: eliminate the residual local torsion explanation

Use the good-ordinary filtration at 2,

$$
0\longrightarrow T^+\longrightarrow T\longrightarrow T^-\longrightarrow0.
$$

Both residual rank-one constituents are trivial over the binary field. Write $A=\mathbb F_2[[U]]$ and $N=H^1_{\mathrm{Iw}}(V^-)$ for the local residual quotient. The invariants of $A/U^d$ under inverse cyclotomic action have dimension one for every positive integer $d$, while the invariants of $A$ are zero. The coefficient exact sequence therefore gives $N[U^d]$ of dimension one for every $d$. Local duality gives residual second cohomology $A/U$, and the finite-layer local Euler characteristic then gives $\dim_{\mathbb F_2}N/U^{2^n}N=2^n+1$. Consequently

$$
N\cong A\oplus A/U.
$$

The torsion is precisely killed by $U$. This term must not be ignored. At $R=\Lambda_{(2)}$, reduction and Nakayama show the integral local quotient $L_R=H^1_{\mathrm{Iw}}(T^-)_R$ is free of rank one. The higher local cohomology of each ordinary constituent vanishes after localization, not at finite layers.

Sections 22–23 identify the global residual image of an integral basis $b$ as $U$ times a unit times the residual generator $e$. The actual formal-point Kummer class belongs to the image of the connected residual cohomology. Hence the nonzero pairing of $b$ with that formal point proves its projection to the residual minus quotient is nonzero. If the projected generator $e$ were torsion, multiplication by $U$ would kill it. It follows that the projection remains nonzero after inverting $U$. Thus the integral map

$$
\rho_R:G_R\longrightarrow L_R
$$

is an isomorphism: its matrix entry between rank-one bases is a unit.

### Technical: the primitive Selmer conclusion

Take the finite classical Kummer Poitou–Tate sequence with its actual self-orthogonal local conditions, and pass to the inverse limit of the finite coefficient groups and cyclotomic layers. With $X_\infty$ the precise WP35 primitive classical Selmer dual, the compact sequence is

$$
G\longrightarrow L_{\mathrm{Kum}}
\longrightarrow X_\infty
\longrightarrow H^2_{\mathrm{Iw}}(T).
$$

At 2 the already admitted Greenberg Proposition 2.4 identifies the infinite discrete Kummer image with the connected ordinary image. Its transpose under local Tate duality is the actual quotient projection to the integral minus module. Consequently the localized classical compact quotient is $L_R$. This uses the infinite-level theorem, not an equality of finite Kummer and ordinary conditions. At 53 the finite residual local first-cohomology dimensions are bounded, so the local quotient vanishes after height-one localization. The real conjugation representation is induced, with zero positive-degree and Tate cohomology.

By the isomorphism above and the independently established global second-cohomology vanishing, localization of the exact sequence gives

$$
(X_\infty)_{(2)}=0.
$$

This is the algebraic cyclotomic $\mu_2$ vanishing for the actual primitive classical Selmer dual of 53a1. It is not merely vanishing of ordinary global second cohomology. It does not depend on the disputed source value of a Kato class.

The localized ordinary global determinant maps by the local regulator to the localized rank-one local determinant. Their fibre is acyclic, and the WP35 primitive square presentation is acyclic at the same prime because its cokernel is zero there. The primitive determinant ideal is therefore the unit ideal. If the actual Kato source decision establishes the normalized and specified auxiliary generators, their local regulator coordinates are units, and the direct selected-instance determinant valuation equality follows. The historic analytic insertion still needs agreement with its actual analytic normalization; localization inverts $U$, so an equality of localized unit ideals is not an equality of augmentation values or first Bockstein coefficients.

[Exact proof candidate](https://github.com/grandchallenge/MATHSOLVE/blob/ddb18ebda16345411f416c2fd2a3247287c41e9f/work_packages/BSD_R5_CW_P2_CURVE/23_53A1_PRIMITIVE_LOCAL_QUOTIENT_AND_SELMER_HEIGHT_ONE.md). The prior finite residual and Hilbert-pairing replays passed at the exact protected dependencies. No new search, independent source verdict, general BSD claim or certification. The source decision remains [MATHFORGE #239](https://github.com/grandchallenge/MATHFORGE/issues/239).

## 28. The exact local lattice and primitive cyclotomic leading ideal

!!! info "Fixed-curve research — 9 December 2026"
    [CURVE-71–74](https://github.com/grandchallenge/MATHSOLVE/pull/1558) is protected and establishes the full primitive classical Selmer dual of 53a1, not only its height-one localization. [CURVE-75–76](https://github.com/grandchallenge/MATHSOLVE/pull/1559) constructs the primitive ordinary analytic function directly from stabilized modular symbols and compares its ideal with that algebraic module. Consult the latter pull request for admission status. Neither result is a uniform theorem or an independently certified classical BSD leading-term identity.

### Everyone: recovering the whole algebraic obstruction

The previous section showed that one particular prime of the power-series ring carries no excess Selmer obstruction. We can now recover the whole module for this curve. The local quotient contains an order-two specialization defect; keeping it rather than rounding it away determines the local lattice. The global classes generate exactly one of its two ideal generators. The remaining classical Selmer module is a copy of the 2-adic integers with trivial cyclotomic action. Under the earlier rank-one and finite Tate–Shafarevich group hypotheses, the base 2-primary Tate–Shafarevich group is zero.

### Educated layperson: compare the actual functions before taking derivatives

The algebraic determinant vanishes to exactly first order in the cyclotomic variable. To compare the analytic leading ideal we can construct the ordinary p-adic L-function directly from the modular form. An exact finite-character evaluation and integrality force the same first-order zero. This avoids requiring a Kato-class normalization verdict for the ideal comparison itself. It does not identify the real regulator with the p-adic regulator.

### Technical: the integral local lattice and augmentation

Let $\Lambda=\mathbb Z_2[[U]]$ and $L=H^1_{\mathrm{Iw}}(T^-)$ for the ordinary unramified quotient at 2. The unit root $\alpha$ satisfies $\alpha^2+\alpha+2=0$, and the valuation of $\alpha-1$ is two. The discrete Tate dual retains the sign action in the real local tower, giving $H^2_{\mathrm{Iw}}(T^-)\cong\mathbb F_2$. In the augmentation sequence

$$
0\longrightarrow L/UL\longrightarrow H^1(\mathbb Q_2,T^-)
\longrightarrow\mathbb F_2\longrightarrow0
$$

the base torsion group has order four. Its generator maps nontrivially to the final term: reduction of the connecting map is cup product with the real quadratic character of conductor 8, and the unramified quadratic character has nonzero pairing with it. The torsion in $L/UL$ therefore has order two. The reduction of the actual global Mordell–Weil generator has order four on the special fibre, and the base specialization of a global cyclotomic basis is twice that generator up to odd unit. Its image in $L/UL$ is precisely the nonzero torsion element.

The local perfect cohomology complex has a minimal free model with ranks $1,3,1$, obtained by residual base change. The first differential has entry ideal $(4,U)$, determined by the actual rank-one coefficient character; the last has entry ideal $(2,U)$, determined by its cokernel. Changing the middle basis makes the last differential $(2,U,0)$. The first is then a combination of its two free kernel generators. The exact augmentation torsion just computed forces the two combination coefficients to generate $(2,U)$. Consequently

$$
L\cong(2,U),\qquad \rho(G)=U\Lambda.
$$

The latter equality retains the order-two specialization defect: division of $\rho(b)$ by $U$ is not an operation inside the integral local lattice.

The exact global second-cohomology localization is an isomorphism by Section 24. Classical Kummer Poitou–Tate thus identifies the primitive Selmer dual with the cokernel of the global-to-local Kummer quotient. At 53 the discrete Kummer image is zero after the coefficient direct limit (not necessarily at finite modulus); at 2 it is dual to the actual ordinary quotient image, a finite-index submodule of $L$ containing $U\Lambda$. Hence the Selmer dual is isomorphic to a finite-index subgroup of $(2,U)/U\Lambda\cong2\mathbb Z_2$, with trivial cyclotomic action. In particular,

$$
X_\infty\cong\Lambda/(U).
$$

Its algebraic invariants are $\mu=0,\lambda=1$. The finite augmentation control kernel injects into the torsion-free coinvariant module and is zero. The base primitive dual is $\mathbb Z_2$; with the established rank and finiteness hypotheses the 2-primary Tate–Shafarevich group vanishes. The WP35 square determinant has leading ideal $\mathbb Z_2$, as does the intrinsic WP20 square-presentation Bockstein ideal.

### Technical: direct analytic leading-ideal comparison

Normalize the real modular-symbol integral by the actual whole-real-locus Neron period $\Omega$, writing $q(x)$ for the resulting even periodic function of rational cusps. The protected primitive period lattice places these values in $\tfrac12\mathbb Z_{(2)}$. Put

$$
m_n(a)=\alpha^{-n}\left(q(a/2^n)-\alpha^{-1}q(a/2^{n-1})\right).
$$

The weight-two Hecke identity and the unit-root equation give exact distribution under reduction of the residue classes. Push forward the full sum to the real quotient by identifying the group elements for $a$ and $-a$. Their coefficients add to $2m_n(a)$, which is integral. No sign average is taken. This yields an integral ordinary analytic function $F_E$ in $\Lambda$. At a primitive even character its interpolation is the Gauss-sum twisted central value with the ordinary unit-root factor. At the trivial character its value is the central value divided by the actual period, times $(1-\alpha^{-1})^2$, hence zero.

The exact conductor-eight modular-symbol computation of Section 16 gives

$$
v_2(F_E(-2))=1
$$

in the coordinate $U=[5]-1$. The lower-conductor term in the stabilized sum cancels by character orthogonality. Writing $F_E=UH$ with integral $H$ gives $H(0)$ odd, so $H$ is a unit. In these primitive ordinary real interpolation conventions the resulting fixed-curve ideal equality is

$$
\mathrm{char}_\Lambda X_\infty
=\mathrm{Fitt}^0_\Lambda X_\infty
=(F_E)=(U).
$$

Both augmentation leading ideals are the unit ideal, rather than merely having matching height-one valuations. This comparison does not assert that a particular normalized Kato class maps to $F_E$ under the actual Coleman map. Nor does it identify the intrinsic square Bockstein with the real regulator. In the coordinate $U=5^{s-1}-1$ the derivative has an extra factor $\log 5$, of valuation two, and the ordinary Euler factor above has valuation four. These cannot be discarded from a specified height or leading-term normalization.

**Research evidence:** [exact local lattice and algebraic augmentation](https://github.com/grandchallenge/MATHSOLVE/blob/cc3cfa5952ffdd0c299db734aa33033a7f299075/work_packages/BSD_R5_CW_P2_CURVE/24_53A1_EXACT_LOCAL_LATTICE_AND_AUGMENTATION.md), [direct analytic measure proof](https://github.com/grandchallenge/MATHSOLVE/blob/c3c54f3e1e5c1e7bb013cba082b01f059de50504/work_packages/BSD_R5_CW_P2_CURVE/25_53A1_DIRECT_ANALYTIC_MEASURE_AND_LEADING_IDEAL.md). The actual Kato/Coleman source decision and the classical complex BSD leading-term comparison remain separate. No novelty, general BSD proof or certification is claimed.


## 29. Exact classical leading quotient for 53a1

**Plain language.** For this particular curve, we can avoid equating two different height functions. A classical theorem makes the real leading quotient the square of an integer. Rigorous bounds then show that the integer has absolute value one. This determines the real quotient exactly, rather than approximately.

**Arithmetic mechanism.** Choose the auxiliary field $K=\mathbb Q(\sqrt{-7})$. Both bad/ordinary primes of interest, 53 and 2, split. The actual degree-two Fricke quotient of $X_0(53)$ is the curve $E:y^2+xy+y=x^3-x^2$. Its optimality follows from the absence of a rational 2-isogeny, and the semistable Manin theorem gives differential scalar one. The primitive imaginary period projections have step $b/2$, where $b$ is the primitive imaginary eigenperiod. The exact minus modular-symbol values at the six nonzero residues modulo seven are $(-1,-1,0,0,1,1)$ up to simultaneous sign. Their quadratic sum has absolute value four, so the primitive twist central value has absolute value $2b/\sqrt7$. The twist has one real component and minimal-model correction one, hence its whole-real period is $b/\sqrt7$.

The rank-zero theorem for the nonvanishing twist, and the odd torsion descent over $K$, show that the free Mordell-Weil lattice over $K$ is the same as over $\mathbb Q$. The companion proof establishes that $P=(0,0)$ generates the rational free lattice globally. Write the conductor-one Heegner trace as $mP+T$ with $T$ torsion. In the classical Gross-Zagier formula, the height over $K$ is $2m^2\mathrm{Reg}_E$. Retaining the area identity $A_E=\Omega_E b/2$, the exact Manin scalar, the modular degree and the primitive twist factor yields

$$
\frac{L'(E,1)}{\Omega_E\mathrm{Reg}_E}=m^2.
$$

The positive derivative also fixes the sign of the twist value.

**Proof certificate.** Exact duplication and Bezout identities bound the canonical height; finite enumeration excludes a proper division of $P$. A real integral gives the period lower bound, and the split Mellin integral with a rigorous exponential tail bounds the derivative. The resulting rational inequalities are

$$
\mathrm{Reg}_E>\frac{31}{384},\qquad
\Omega_E>\frac{15}{4},\qquad
0<L'(E,1)<\frac{6274508443}{6056250000}.
$$

Consequently the normalized quotient lies strictly between zero and four. The nonzero integer square is therefore one, proving $L'(E,1)=\Omega_E\mathrm{Reg}_E$. Combined with Section 28 and the previously established vanishing of the 2-primary Tate-Shafarevich group, trivial rational torsion and $c_{53}=1$, this supplies the fixed-curve classical 2-primary BSD equality.

The exact comparison of leading ideals in the primitive coordinate $U=[5]-1$ is

$$
(F'_E(0))\mathbb Z_2
=\left(\frac{L'(E,1)}{\Omega_E\mathrm{Reg}_E}\right)\mathbb Z_2
=\mathbb Z_2.
$$

Changing to $U=5^{s-1}-1$ adds the derivative factor $\log 5$, of valuation two. The ordinary Euler factor $(1-\alpha^{-1})^2$ has valuation four. Removing it from the derivative in the latter coordinate gives valuation minus two, not zero. Thus this result compares the correctly normalized ideals without asserting equality of real and 2-adic heights.

**Scope and evidence.** [CURVE-77–80 proof and replay](https://github.com/grandchallenge/MATHSOLVE/pull/1560) give the precise source dependencies, the exact finite certificate and the fixed-curve admission record. The arithmetic replay passed. This is a direct real bridge for 53a1, not a uniform bridge theorem, a resolution of odd-primary Tate-Shafarevich groups, an actual Kato/Coleman source verdict, or independent certification. The broader BSD campaign remains open.


## 30. A second curve: the Heegner index need not be odd

**Everyone.** The classical proof has now been tested on a second actual curve, 61a1. The earlier curve had a primitive auxiliary Heegner point. Here the auxiliary point is twice a primitive generator, but a different twist central value cancels precisely the additional factor in its squared height. The exact normalized classical leading quotient is still one. We have not inferred the arithmetic Selmer group of this second curve from that analytic result.

**Educated layperson.** The underlying mechanism is discreteness: once the normalized leading term is known to be a specified rational number times an integer square, certified bounds can isolate the square. The method can also determine a prime-specific valuation without isolating the entire square, provided all remaining possible indices have the same valuation. For a fixed instance with the exact twist coefficient, rigorous arbitrarily refinable bounds eventually isolate the square. This is not a uniform theorem providing the required generators or twists.

**Technical.** For an optimal semistable rank-one curve with irreducible residual representation and a Heegner-compatible negative fundamental discriminant $D$ having nonzero twist central value, the classical source-normalized identity of WP57A gives

$$
B=\frac{L'(E,1)}{\Omega_E\mathrm{Reg}_E}
=\frac{2m_K^2}{c_\infty(E^D)\lambda_D}.
$$

For 61a1 the actual equation is $y^2+xy=x^3-2x+1$. The degree-two Fricke quotient, exhibited in Michaud-Jacobs, *Fermat's Last Theorem and modular curves over real quadratic fields*, [§4.4, p22](https://arxiv.org/pdf/2102.11699), is optimal because there is no rational 2-isogeny. Semistable Manin scalar one and the primitive period projections give exact integral plus and minus Manin vectors. The companion replay builds the relation systems with Hecke operators at 2, 3 and 5, certifies rank 61 modulo 101 for both signs, and computes the odd quadratic character sum for $D=-47$ with absolute value 16. Both 2 and 61 split. The twist has one real component and period $b/\sqrt{47}$ for the primitive imaginary eigenperiod $b$, hence the normalized central value is exactly 8 after fixing its sign by the classical formula. No twist BSD formula is assumed.

Rational duplication and saturation bounds establish that $(1,0)$ is a primitive generator, and rigorous interval sums for the real integral and Mellin derivative prove

$$
\frac{3}{40}<\mathrm{Reg}_E<\frac{81}{1000},\qquad
6<\Omega_E<\frac{63}{10},\qquad
\frac25<L'(E,1)<\frac35.
$$

Thus

$$
\frac14<B=\frac{m_K^2}{4}<\frac94.
$$

This forces an absolute Heegner index of two and a classical quotient of one. The combined valuation residual is minus one, just as for 53a1, although the two summands differ. The primitive plus character sum at conductor eight is again four in absolute value. Consequently the unaveraged real ordinary measure construction in Section 28 yields an ordinary analytic function equal to the cyclotomic variable times a unit. The primitive analytic leading ideal and classical leading ideal are both the unit ideal. The cyclotomic derivative and ordinary Euler-factor valuations are retained as in Section 29.

**Scope:** [CURVE-81–82, proof and exact replay](https://github.com/grandchallenge/MATHSOLVE/pull/1573). The finite certificate passed. This establishes a second exact classical and ordinary analytic leading-ideal comparison subject to the stated classical interfaces; consult the linked package for admission status. It does not establish the 61a1 primitive Selmer module, its 2-primary Tate-Shafarevich group, a 61a1 main conjecture or BSD equality, or independent certification. The next task is to test the global residual norm direction and the ordinary projection of a genuine global generator in the first quadratic cyclotomic layer, rather than assume that the 53a1 algebraic proof transfers.


## 31. Collective local detection: when exact kernel vanishing must fail

**Everyone.** The follow-up arithmetic argument for 61a1 has now been admitted in [CURVE-83–87](https://github.com/grandchallenge/MATHSOLVE/pull/1574). Unlike 53a1, one residual class becomes invisible at 2 in the first quadratic layer, but the same class remains visible at 61. Using the two observations together gives the exact Selmer module and the classical 2-primary BSD equality for 61a1 on the stated protected dependencies.

There is a further limit. Some curves retain an integral global obstruction even when all relevant local places are used. The new work identifies such an obstruction in advance. It does not contradict BSD; it tells us which additional arithmetic contribution must be measured rather than discarded.

**Educated layperson.** Local observations do not have the same power for every curve. The number of independent global possibilities can exceed the number of independent local tests. Local torsion must be taken into account before counting the available tests. In the family considered here, an even multiplicative discriminant depth necessarily removes a test. The arithmetic of the cubic division field can supply additional global possibilities through its ideal class group. These two effects give a lower bound on the undetected integral kernel.

**Technical.** Write $K$ for the integral global second-cohomology localization kernel in the real cyclotomic tower, and $D=E[2^\infty]$. Compact Poitou–Tate identifies its dual with the fine Selmer group with zero local conditions. The actual residual local comparison must quotient by the image of the coefficient connecting homomorphism from local torsion modulo twice that torsion. On the base residual cohomology, this defines a joint map $\Psi$. Inflation-restriction and the absence of global residual invariants give

$$
\ker\Psi\cong(K/(2,U)K)^\vee.
$$

There is an explicit stopping depth. Let $t=v_2(\alpha-1)$ for the ordinary unit root, let $a_\ell=v_2(v_\ell(\Delta_{\min}))$ for odd bad primes, and let $k_\ell$ denote the unramified tower decomposition delay. Then the finite local torsion boundaries and the residual joint test suffice at global depth

$$
n_*=\max\left(t+3,\max_{\ell}\{k_\ell+\max(1,a_\ell)+2\}\right).
$$

This does not imply a polynomial computational cost. For the particular dyadic type of 53a1 and 61a1 the test simplifies further: the ramified quadratic factor is disjoint from the real tower, the invariant 2-primary torsion has order two, and the extended Kummer ratio of that point has square class minus one. The independent classes of 2 and minus one span the kernel of the quadratic norm on square classes. Thus the integral dyadic test is exactly the square-class norm of the quadratic-to-simple ratio. In terms of the actual cubic norm and the simple rational branch value of a representative $z$, it is the condition that the following rational local quantity is a square:

$$
\frac{N_{C/\mathbb Q}(z)}{z_r^3}.
$$

No computation in the infinite tower is needed for this dyadic type. At an odd multiplicative prime of odd discriminant depth, the remaining row is the ramified valuation parity. At even depth, the actual Tate torsion boundary removes one independent valuation direction from the possible base data. Let $d$ count the even-depth bad primes and let $c$ be the dimension of the 2-torsion in the cubic S-ideal class group. Counting the global square classes and the remaining local rows gives

$$
\dim_{\mathbb F_2} K/(2,U)K\ge d+c.
$$

When the full cubic class group has odd order, the exact count is $d+1-e$, where $e$ is the rank, zero or one, of the final dyadic unit-norm row on the subspace remaining after the valuation rows. In particular, when there are no even-depth primes, the kernel vanishes precisely when the simple rational value of a positive-norm fundamental unit is nonsquare. The two positive controls satisfy this criterion.

**A genuine adverse control.** The explicit semistable ordinary curve

$$
E_*:y^2+xy=x^3-2x-15
$$

has minimal discriminant $-3^2\cdot10501$, irreducible residual representation and the stated dyadic type. The companion integer replay checks these data, including the actual local Kummer square class. Its even depth at 3 forces a nonzero integral localization kernel. No rank or Sha assertion for this curve is made.

**The next correction.** A nonzero kernel need not alter the characteristic ideal: it might have finite cardinality. In the rank-one finite-Sha setting, the base fine Selmer group is finite, and the infinite fine Selmer invariants differ from it by finite local inflation groups. Thus $K/UK$ is finite and the characteristic generator of $K$ has no cyclotomic zero. The exact augmentation correction is

$$
e_K=\mathrm{length}_{\mathbb Z_2}(K/UK)
-\mathrm{length}_{\mathbb Z_2}(K[U]).
$$

It is nonnegative and is zero exactly when the kernel has finite cardinality. If the actual global-to-local compact Kummer cokernel has a simple cyclotomic zero with leading exponent $e_Y$, the primitive classical Selmer leading exponent is $e_Y+e_K$. This is an exact algebraic correction, not an identification of real and 2-adic heights.

**Scope and evidence.** [CURVE-88–93, proof and exact replay](https://github.com/grandchallenge/MATHSOLVE/pull/1579). The finite certificate passed for the two positive controls and the adverse example. Consult the linked package for protected admission. The uniform finite test and the dimension formula have the explicit hypotheses above. The rank-one assumption for the augmentation correction has not been checked for the adverse curve. The next mathematical task is to determine the two lengths rather than force kernel vanishing on a family for which that statement is false. No uniform BSD theorem, Kato source verdict, novelty or independent certification is claimed.


## 32. The base arithmetic budget and the universal-norm index

**Everyone.** We can now separate the correction from the infinite tower into familiar arithmetic quantities and one remaining global compatibility question. A rational point might represent a class at the base without being the base value of a compatible sequence of cohomology classes throughout the tower. The index of the compatible values measures that difference. Local calculations determine how much of the available arithmetic budget is already forced by the component groups and the local logarithm.

**Educated layperson.** The correction can be evaluated without reconstructing the infinite fine Selmer group if we know the finite base arithmetic budget and the index of the compatible global classes. A finite computation can certify that the entire budget is consumed, in which case the nonzero kernel contributes nothing to the leading ideal. It cannot certify an arbitrary smaller norm index merely by observing that several successive computations agree.

**Technical.** Under the rank-one, finite-Sha, ordinary semistable S3 hypotheses of Section 31, let $P$ generate the completed rational Mordell-Weil lattice, let $s$ denote the index exponent of the base global cyclotomic universal norms in $\mathbb Z_2\kappa(P)$, and let $j$ denote the length of the cyclic image of this lattice in the direct sum of the actual local quotients by universal norms. Define the base arithmetic budget

$$
B=\mathrm{length}_{\mathbb Z_2}\mathrm{Ш}(E/\mathbb Q)[2^\infty]
+\delta_2+\sum_{\ell\mid N_E}v_2(c_\ell),
\qquad
\delta_2=\mathrm{length}_{\mathbb Z_2}
\left(E(\mathbb Q_2)^{\wedge}_2/\mathbb Z_2P\right).
$$

The base specialization sequence and the snake lemma on global-to-local second cohomology give the two separate finite lengths

$$
\mathrm{length}_{\mathbb Z_2}K/UK=B-j,\qquad
\mathrm{length}_{\mathbb Z_2}K[U]=s-j.
$$

The cancellation gives the exact formula

$$
e_K=B-s,\qquad j\le s\le B.
$$

The compact local index is the valuation of the formal logarithm of the generator plus $t-1$, where $2^t=\#E(\mathbb F_2)$. It is not a canonical height. The finite local torsion coinvariants give the base dyadic torsion and the actual odd-place Tamagawa factors, including nonsplit descent. The related [Wuthrich formula, Corollary 6.3](https://www.maths.nottingham.ac.uk/plp/pmzcw/download/fine.selmer.pdf), assumes an odd prime; the proof here uses the actual induced real representation and the separate compact duality argument at 2.

There is a finite stopping criterion for the budget from successive exact base second-cohomology lengths at finite coefficient moduli. There is also an explicit local depth bound for the image length $j$, using the finite dyadic invariant torsion and the signed Tate valuation quotient at odd primes. Finite global corestriction tests give monotone lower bounds on the remaining index $s$, whose supremum is the actual index. Attaining $B$ proves a zero leading correction even if the kernel is nonzero. No general effective stopping bound for a smaller index is established.

**An actual rank-one obstructed test.** The new curve

$$
E':y^2+xy=x^3-2x-159
$$

has conductor 4983 and minimal discriminant $-3^8\cdot11\cdot151$. The exact finite replay establishes the special dyadic type, root number minus one, and the strict analytic inequality

$$
2<L'(E',1)<4.
$$

The rank-one theorem therefore gives rational rank one and finite Sha. The point $(7,10)$ is 2-primitive by its reduction of order four. Exact doubling gives local compact logarithm index one, and its component at the split multiplicative prime 3 has order eight. The cyclic joint image has length three. If $w$ denotes the actual length of the 2-primary Tate-Shafarevich group, the budget and both kernel lengths are now

$$
B=4+w,\qquad
\mathrm{length}_{\mathbb Z_2}K/UK=1+w,\qquad
\mathrm{length}_{\mathbb Z_2}K[U]=s-3.
$$

Thus this is an actual rank-one finite-Sha curve with nonzero integral kernel. Its correction is $4+w-s$, between zero and $1+w$. If descent establishes zero 2-primary Sha, the two possibilities are norm index eight or sixteen, giving correction one or zero respectively. Neither the actual Sha order nor the global norm index has yet been computed; the two positive controls 53a1 and 61a1 independently check the formula with both lengths zero.

**Scope and evidence.** [CURVE-94–97 and exact replay](https://github.com/grandchallenge/MATHSOLVE/pull/1585). The finite certificate passed, including the actual rank-one nonvanishing bounds. The next substantive task is exact descent and global norm detection for conductor 4983. No main conjecture or BSD equality for this new curve, uniform theorem, actual Kato source decision or independent certification is claimed.


## 33. Certified descent and the exact residual obstruction for conductor 4983

**Everyone.** The base descent now establishes that the 2-primary Tate-Shafarevich group is zero for the curve of conductor 4983. The nonzero fine Selmer obstruction is real, but it is not caused by a hidden base-field group of that order. The arithmetic budget is exactly four, and the remaining global universal-norm index is either eight or sixteen.

**Educated layperson.** Rather than inspect the sizes of groups in progressively larger fields and guess their limiting behavior, we compute exactly which quadratic characters become locally trivial throughout the tower. At the first three layers this yields enough invariant information to determine the entire residual fine module. Retaining the local torsion boundaries changes its length from two to three. The remaining integral ambiguity is now unusually rigid: either the obstruction is finite, or it has exactly three independent 2-adic directions.

**Technical.** The actual cubic division field has discriminant minus 6644 and class number one. The companion PARI/GP replay uses full unconditional class-group and unit certification, followed by exact S-prime generators and local tests. At the two odd-depth bad primes the local Kummer condition forces zero ramified valuation parity. At the split prime 3 the simple branch must have square norm-one value, giving two further rows. At 2 the actual local Kummer generators give a necessary even ramified valuation row. These five rows are independent in the six-dimensional unrestricted residual domain. The nondivisible rational point supplies a one-dimensional Selmer subgroup, so the 2-Selmer rank is one and

$$
\mathrm{Ш}(E/\mathbb Q)[2^\infty]=0.
$$

The previous exact budget becomes

$$
B=4,\qquad j=3,\qquad K/UK\cong\mathbb Z/2,\qquad s\in\{3,4\}.
$$

The fundamental unit has square simple value at 2; its ratio in the ramified quadratic factor has square class 2. Thus the prior sufficient unit detector fails. To establish the actual residual module, we use the cubic permutation splitting and count ray-class quadratic characters over the cubic field composed with the first three real layers. Modulus (8) suffices for the strict residual group, while modulus (24) includes the possible Tate torsion boundary at 3. Both counts use split real places, exact dyadic square tests against the next real quadratic extension, and subtraction of the scalar cyclotomic component. At 2 the integral correction permits the actual square class minus one in the quadratic branch. At 3 it permits the valuation vector with even simple coordinate and equal parities on the other two branches. No further odd-prime ramification is allowed.

The certified strict cubic counts are 4, 8, 8; the integral boundary counts are 4, 8, 16; the scalar counts are 2, 2, 2. These yield invariant dimensions of the infinite fine groups, not mere finite class-group growth. Cyclicity and the invariant dimension at the degree-four layer determine

$$
R_{V,\infty}^{\vee}\cong\mathbb F_2[[U]]/(U^2),
\qquad
K/2K\cong\mathbb F_2[[U]]/(U^3).
$$

Consequently the fine-kernel mu invariant is zero even though the sufficient unit detector fails. Since the augmentation quotient has order two, the annihilator of the cyclic module contains an element of augmentation valuation one and residual order three. Weierstrass preparation gives an Eisenstein cubic, with quotient a discrete valuation ring $\mathcal O$ having uniformizer $U$. The actual kernel must be either $\mathcal O$ itself or a finite quotient by a uniformizer power of exponent at least three. The infinite alternative has lambda invariant three, leading correction one and norm-index exponent three. The finite alternative has lambda invariant zero, leading correction zero and norm-index exponent four.

**Scope and evidence.** [CURVE-98–101 and exact replay](https://github.com/grandchallenge/MATHSOLVE/pull/1598). The complete arithmetic certificate passed. The remaining finite-versus-infinite alternative has not been decided; no 4983 main conjecture, classical BSD identity, uniform theorem, novelty or independent certification is claimed. The decisive next evidence is a finite global norm obstruction at modulus sixteen, or a compatible integral class specializing to eight times the primitive generator up to a unit.


## 34. The exact fine obstruction at conductor 4983

**Everyone.** The previously unresolved finite-versus-infinite alternative is decided. The fine kernel has eight elements and contributes zero to the characteristic leading term. It is nonzero but finite.

**Educated layperson.** Rather than calculate in ever larger fields, the proof uses a test character whose Galois conjugates sum to zero. This cancels unknown local lift differences; global reciprocity cancels global corrections. One remaining explicit local symbol is nonzero, ruling out every possible lift of order four.

**Technical.** In the real quartic layer $F=\mathbb Q(t)$, where $t^4-4t^2+2=0$, the base fundamental-unit class has an unrestricted $E[4]$ lift. This follows from finite strict residual localization injectivity and the actual local lifts. The connected ordinary 4-torsion is $\mu_4$ because the unit root is 1 modulo 4; the Kummer lift of 2 restricts to the included $\mu_2$ class of $\sqrt2=t^2-2$. At odd bad places the lifts are unramified.

The full dual space for the actual fine local conditions has dimension five. In the ordered eight-character ray basis, the norm-one product of characters five and six (mask 48) annihilates all allowed local corrections. Its Galois orbit consists of masks 48, 90, 53, 95, with sum zero in characteristic two. Consequently its corestriction is zero. The additional dyadic Hilbert symbol with $\sqrt2$ is minus one. The projection formula and reciprocity prove a nonzero obstruction to any fine lift of order four.

The Eisenstein dichotomy of Section 33 therefore forces length three:

$$
K\cong\mathbb F_2[[U]]/(U^3),\qquad
\#K=8,\qquad e_K=0.
$$

Both augmentation lengths are one; the global universal-norm index is sixteen. No ordinary main-conjecture or classical BSD identity follows until the compact Kummer cokernel and the actual analytic comparison are addressed.

**Evidence.** [CURVE-102–105](https://github.com/grandchallenge/MATHSOLVE/pull/1604), merged with exact proof and replay readback. The consolidated certified arithmetic verifies the dual conditions, norm-zero witness, and nonzero local pairing in the same ray basis. No novelty, uniform theorem or independent certification is claimed.


## 35. Exact leading ideals for conductor 4983

**Everyone.** The finite fine obstruction of Section 34 is not the end of the argument. The ordinary local quotient and the real leading term must still be determined. The classical quotient for this curve is exactly eight, rather than one as in our first two examples. The separate analytic and algebraic cyclotomic leading ideals also have valuation three. The latest proof determines the missing algebraic slope without needing to evaluate a complete 2-adic height function.

**Educated layperson.** The real proof again uses a discrete constraint. A nonvanishing quadratic twist has exact normalized central value sixteen, so the classical leading quotient is an integer square divided by eight. Rigorous bounds force that integer to have absolute value eight. The classical quotient is therefore eight, matching the independently established arithmetic contribution from the component group of order eight at the bad prime three. The cyclotomic proof takes a different route: an exact local residue determines the valuation of the height, even though computing the entire height would require more information.

**Technical.** [CURVE-106–109](https://github.com/grandchallenge/MATHSOLVE/pull/1607), merged and protected, uses the Heegner discriminant minus 263, normalized twist central value sixteen, the exact primitive rational generator $(7,10)$ and rational analytic bounds to obtain

$$
\frac{L'(E,1)}{\Omega_E\mathrm{Reg}_E}=8.
$$

The previously established trivial 2-primary Tate-Shafarevich group and the Tamagawa product eight give classical BSD equality at 2 for this selected instance. The exact primitive modular-symbol measure independently gives analytic mu zero, lambda four, and its first coefficient congruent to eight modulo sixteen. The [CURVE-110–113](https://github.com/grandchallenge/MATHSOLVE/pull/1614) proof establishes the algebraic degree conservation law on the subfamily with fine-kernel mu zero. The explicit octic residual norm detector proves algebraic mu zero and lambda four for 4983. Equality of these degrees does not determine the leading coefficient.

[CURVE-114–117](https://github.com/grandchallenge/MATHSOLVE/pull/1618) addresses this remaining coefficient. Use the literal Coleman-Gross divisor height with the standard idele logarithm and the ordinary unit-root complement. It is not the half-height or the height with logarithm divided by two. Write $H_{\log}$ for this pairing, $t$ for the valuation of the order of the ordinary reduction group, and $\delta_{\mathrm{loc}}$ for the compact local index. The rational Selmer-cone Bockstein derivative, the cyclotomic coordinate factor and the actual integral local free Tate pairing give

$$
v_2(B_{\mathrm{ord}})=v_2(H_{\log}(P,P))+t-\delta_{\mathrm{loc}}-1.
$$

The source comparison uses the crystalline norm-adapted height of Nekovar and the Coleman-Gross comparison of Besser, with the rational derivative reproduced directly in the proof. The unit-root complement in the integral de Rham basis has integral slope. For the parameter $z=-x/y$ of a point $Q$ with valuation three, the logarithmic sigma expansion is

$$
\log_2(\sigma(Q)/d)\equiv\log_2(z/d)+a_1z/2\pmod {16},
$$

where $d^2$ is the reduced denominator of the rational x coordinate. The formal-series coefficient bound makes the omitted terms divisible by sixteen. The exact rational replay on $Q=8P$ for each of 53a1, 61a1 and 4983 gives the two residues eleven and twelve for $z/d$ and $z/2$. In all three cases the log sigma residue is eight, and the literal divisor height of $8P$ is sixteen modulo thirty-two. Thus

$$
v_2(H_{\log}(P,P))=-2.
$$

This proves the required valuation without computing the unit-root coefficient itself. The actual compact ordinary image for 4983 is the ideal $(8,U)$ in the reflexive hull of the local quotient. The global ordinary projection has coordinate $Uh$ with $h(0)$ of valuation three and residual order three. Consequently

$$
Y=(8,U)/(Uh),\qquad
0\longrightarrow\Lambda/(h)\longrightarrow Y\longrightarrow 8\mathbb Z_2\longrightarrow0.
$$

The compact Kummer cokernel is free of rank four over the 2-adic integers. Its augmentation quotient is the direct sum of a free rank-one lattice and a cyclic group of order eight. Since the fine kernel has finite cardinality, the characteristic ideal of the primitive Selmer dual is generated by $Uh$. The three leading ideals in the primitive cyclotomic coordinate therefore agree:

$$
(f_X'(0))=(F_E'(0))=
\left(\frac{L'(E,1)}{\Omega_E\mathrm{Reg}_E}\right)=(8).
$$

The coordinate change to the usual logarithmic cyclotomic variable adds valuation two; removing the ordinary Euler factor subtracts valuation four. The resulting height-normalized valuation is one. Neither factor is absorbed into an unspecified unit.

**Scope and evidence.** The classical and degree packages are protected. The new height and slope package has an exact standard-library arithmetic replay which passed; consult the linked pull request for protected admission. Equality of leading ideals and degrees does not identify the full distinguished cubic polynomial, so the full ordinary main conjecture for 4983 is not claimed. No uniform BSD theorem, actual Kato source adjudication, literature novelty or independent certification is asserted.


## 36. Nonunit regulator corrections and base-only residual norm detection

**Everyone.** The real and cyclotomic leading ideals need not agree. Two new rank-one examples, of conductors 1607 and 1439, have classical normalized quotient one but cyclotomic leading ideal generated by two. The difference is the canonical regulator correction, not an error in the coordinate or period normalization.

**Educated layperson.** The first three examples could have suggested that the correction was always zero. The new examples demonstrate why that assumption would be false. They have different ordinary reduction groups and different height valuations, yet the same nonzero correction. A separate improvement eliminates the need to calculate in a larger number field whenever the strict residual localization test is injective: the global residual norm line is then determined exactly by the local tests at the base.

**Technical.** The finite formal-height criterion of [CURVE-118–121](https://github.com/grandchallenge/MATHSOLVE/pull/1622) extends Section 35. For a suitable multiple $Q=2^kP$ with formal parameter valuation $m\ge3$, write $R=\log_2(-a/b)+a_1z/2$, using reduced rational coordinates as above. If the valuation of $R$ is strictly below $2m-2$, the exact canonical logarithmic height valuation is $1+v_2(R)-2k$. The omitted formal terms cannot affect this valuation. An odd multiplier to remove odd component factors does not change the formula. If the residue vanishes at the cutoff, no height conclusion is inferred.

The 1607 curve is $y^2+xy=x^3-7x-8$ with primitive generator $(3,-2)$. Its reduction group has order four; the formal residue at eight times the generator proves height valuation minus one. Exact quadratic twist arithmetic and real bounds give classical quotient one. Certified descent proves vanishing of the 2-primary Tate-Shafarevich group. The algebraic and independent analytic degrees are both two, and their leading ideals are both generated by two.

[CURVE-122–125](https://github.com/grandchallenge/MATHSOLVE/pull/1626) extends the test to the other ordinary type. The curve $y^2+xy=x^3+x^2+2x-1$ has conductor 1439 and primitive generator $(2,3)$. Its reduction group has order two. Exact doubling gives $(25/64,-191/512)$, with formal parameter of valuation three and truncated log sigma residue four modulo sixteen. This gives canonical height valuation one. In both new cases the actual correction

$$
\eta_{\mathrm{ord}}=2t-2+v_2(H_{\log}(P,P))
$$

is one. For 1439, the exact real bounds and the twist with discriminant minus seven force classical quotient one. Certified cubic-field and local Kummer arithmetic give vanishing 2-primary Tate-Shafarevich group. The exact modular-symbol leading coefficient is two modulo four, and the residual polynomial at real quotient degree four is $U^2+U^3$.

There is also a new exact base-only test. If the strict residual fine group over the real tower is zero, Poitou–Tate identifies the global residual second Iwasawa cohomology with the entire local sum. Naturality of the augmentation sequences then identifies the image of the base global universal residual norms with the intersection of the actual local universal-norm conditions. Finite Tate duality identifies each local norm condition as the annihilator of the kernel of restriction to infinity. When residual torsion splits at two, these tests are precisely the Hilbert symbols against two on the three cubic branches. At odd-depth multiplicative primes the test is even ramified valuation. This includes decomposition delays via the induced local modules.

For 1439 the certified square-class rows give a single global norm line whose connected ordinary projection has square class minus one. It is outside the cyclotomic torsion line generated by two. Thus the residual ordinary projection is primitive and the degree conservation law gives algebraic mu zero and lambda two. The same base-only calculation recovers the 1607 norm direction without its prior quartic-field witness. The hypothesis is essential: for 4983 the strict residual fine group is nonzero, and the intersection test gives only necessary conditions.

**Scope and evidence.** The 1607 package is protected, and both exact arithmetic replays for the 1439 package passed. Consult the linked packages for their admission state. These are fixed-instance classical 2-primary equalities and cyclotomic leading-ideal comparisons under the named theorem dependencies. The exact integral fine kernel for 1439 is not determined, nor are the full characteristic polynomials, the actual source-normalized Kato transport factor, a uniform BSD theorem or independent certification.


## 37. Intrinsic height precision and a correction of valuation three

**Everyone.** A further rank-one curve, of conductor 431, has classical leading quotient one and cyclotomic leading ideal generated by eight. The regulator correction can therefore be substantially larger than in the two preceding examples. There is also a precise limit to what can be learned from the first-order formal height calculation. Doubling the rational point farther into the formal group does not, by itself, increase the relative precision of that calculation.

**Educated layperson.** The preceding examples admitted a base-field test for a nonzero ordinary residual direction. The new curve has actual local points of order four. The base norm line survives globally, but its local projection belongs to the cyclotomic torsion line instead of detecting the free direction. The height valuation and leading ideal can nevertheless be determined. A separate higher-layer test is necessary to establish the full cyclotomic characteristic ideal.

**Technical.** In the notation of Section 36, put $l=v_2(\log_E(P))$ and $\delta_{\mathrm{loc}}=l+t-1$. Choose a suitable formal multiple $Q=2^kuP$ with odd $u$ and formal parameter valuation $m=l+k\ge3$. For the first-order residue $R$ defined there, the logarithmic sigma tail and height quadraticity give the exact congruence in the rational 2-adic field

$$
2^{2t-1-2k}u^{-2}R
\equiv-2^{2t-2}H_{\log}(P,P)
\pmod {2^{2\delta_{\mathrm{loc}}-1}\mathbb Z_2}.
$$

The error ideal is independent of the depth of doubling. Thus the first-order detector determines the exact correction whenever its valuation is strictly below $2\delta_{\mathrm{loc}}-1$. If the residue is zero at that precision, it supplies only a lower bound on the correction, or allows zero height. This is a limit of the detector and not a bound on the actual regulator correction.

The new curve in [CURVE-130–133](https://github.com/grandchallenge/MATHSOLVE/pull/1638) is

$$
E:y^2+xy=x^3-1,\qquad P=(1,0).
$$

Its minimal discriminant is minus 431. Exact rational Mellin and period bounds establish analytic rank one; the Heegner discriminant minus 31 has normalized twist value two, and the real quotient is forced to be one. Exact duplication and rational height bounds establish primitivity of the generator. At the dyadic place the cubic splits, but a nonzero rational 2-torsion point is divisible by two. The resulting actual local torsion group has order eight and is the direct product of cyclic groups of orders four and two. The half-point and the independent order-two point have even cubic valuation parities; the formal subgroup also has even parities. Keeping this actual local torsion, the certified cubic class group and Kummer rows prove that the 2-primary Tate-Shafarevich group vanishes. The classical 2-primary BSD equality follows.

Strict residual joint detection holds. The exact base universal norm line projects to square class two in the ordinary quotient, which is the cyclotomic torsion line, so this test does not establish a nonzero free ordinary projection. Nevertheless the global free Iwasawa lattice and the augmentation comparison apply. The formal parameter of $4P$ has valuation six, and the truncated log sigma residue is 336 modulo 1024. This yields

$$
v_2(H_{\log}(P,P))=1,\qquad \eta_{\mathrm{ord}}=3.
$$

The independent primitive ordinary measure has mu invariant zero, distinguished degree six, and derivative eight modulo sixteen. The actual algebraic and analytic leading ideals are both generated by eight, while the real leading ideal is the unit ideal.

**Full characteristic equality for the earlier five curves.** The intervening protected [CURVE-126–129](https://github.com/grandchallenge/MATHSOLVE/pull/1635) uses Kato's rational divisibility away from primes over two, not the excluded integral assertion at two. Independent equality of the integral Iwasawa degrees and zero mu invariants saturates that divisibility for 53a1, 61a1, 4983, 1607 and 1439. For 431, the same rational divisibility and exact leading coefficient would suffice for full equality if a higher-layer nonzero free ordinary projection were established. This last condition has not been verified.

**Scope and evidence.** Both exact arithmetic certificates for conductor 431 passed; consult the linked package for its admission status. The exact integral fine kernel and algebraic Iwasawa degree of 431 are not claimed. No unboundedness result, uniform BSD theorem, historical source-packet verdict or independent certification is asserted.


## 38. Finite source derivatives and a geometric cup-product evaluator

**Everyone.** The outstanding ordinary projection for conductor 431 has been resolved. The quartic layer has no free residual ordinary projection, while an explicit unit in the octic layer does have one. The algebraic degree is consequently six, matching the analytic degree. The protected [CURVE-134–137](https://github.com/grandchallenge/MATHSOLVE/pull/1644) establishes full characteristic-ideal equality for this sixth example. The next question is whether a small, actual arithmetic source computation can establish the comparison without reconstructing the entire characteristic ideal.

**Educated layperson.** The source class has to pass a specific nonzero test in a finite cyclotomic layer. For the first two source examples, the test can be settled using finite explicit reciprocity, independently of their already-known characteristic equalities. A different method would compute the underlying geometric source directly. The latest work reduces its cup-product evaluation to a norm equation and a finite list of ordinary quadratic-residue tests. Boundary conditions matter: even changing one chosen cusp sheet can reverse the answer.

**Technical.** Let $J$ be the residual global norm module, $B=b+z$ its lower source divisibility budget, and $Z$ the period-normalized actual Kato source. If $C$ is the smoothed integral source, [CURVE-141–143](https://github.com/grandchallenge/MATHSOLVE/pull/1657) constructs a primitive odd-prime cusp with unit extra Euler factor and smoothers giving residual order exactly two. The uniform construction uses the non-Eisenstein residual representation, integral path periods and Chebotarev; it does not assume analytic mu zero. Thus $C$ modulo two is $U^2$ times a unit times the residual normalized source.

For $L=2^n>B+2$, the desired finite identity is

$$
U^{L-1-B-2}\overline C_n=\operatorname{res}(e_0),
$$

where $e_0$ is the specified nonzero base universal-norm class. This is a sufficient test for characteristic saturation under the established source comparison and arithmetic hypotheses. The right-hand side is known independently; it must not be substituted for the actual source computation.

The protected [CURVE-138–140](https://github.com/grandchallenge/MATHSOLVE/pull/1650) measures the actual 431 source by finite explicit reciprocity. The new [CURVE-144–147](https://github.com/grandchallenge/MATHSOLVE/pull/1661) obtains the contrasting 1439 result. The primitive cusp $3/19$ has normalized signed coordinate one and $a_{19}=-1$. The smoothers 77 and 229 give order two. The primitive conductor-64 finite character calculation gives raw residual order two and smoothed order four. Since the independent arithmetic ordinary projection defect is zero, this establishes

$$
\operatorname{ord}_U(\overline C)=4,\qquad
\operatorname{ord}_U(\overline Z)=2,\qquad
U\overline Z_2=\operatorname{res}(e_0).
$$

These two finite reciprocity proofs do not use the prior characteristic equalities as evidence for the source identity. They are not direct computations of an etale Chern cocycle.

**A direct geometric arithmetic formula.** Let $X$ be a smooth proper geometrically connected curve over a finite field $k$ of odd characteristic, $D$ its reduced cusp boundary and $Y=X\setminus D$. Take a quadratic etale cover $X'\to X$ with chosen split sheets at $D$, representing a compact-support class $t$. Let $a,b$ be units on $Y$. Solve the norm equation $\operatorname{Norm}(f)=a$ and normalize $f$ to have square local class on each chosen boundary sheet. Such normalization is possible by weak approximation without changing the norm. For every split interior closed point $x$, choose one point $x^+$ above it. The relative cup is the cycle class of the interior divisor with coefficients $\operatorname{ord}_{x^+}(f)$ modulo two. In particular,

$$
(-1)^{\operatorname{Tr}(t\cup[a]\cup[b])}
=
\chi_k\left(
\prod_{x\ \mathrm{split\ in}\ Y}
\operatorname{Norm}_{k(x)/k}(b(x))^{\operatorname{ord}_{x^+}(f)}
\right).
$$

Here $\chi_k$ is the quadratic character of the finite field. The proof uses an explicit quadratic trivializing cochain, relative localization and purity, followed by the projection formula. The chosen boundary sheets are retained throughout; one must not multiply both conjugate branches or replace residue norms by residue degrees. Exact split and connected finite-field controls agree with independent boundary Hilbert symbols, including examples in which changing one cusp sheet changes the answer from zero to one.

**Remaining task and scope.** The formula gives a direct finite arithmetic evaluator without reconstructing a relative Picard group. The actual modular function field, the two smoothed Siegel-unit functions and the normalized elliptic torsor pullback still have to be presented and the corresponding norm equation solved. The predicted source test at 17 or 479 for 431 and at 449 for 1439 is not an observed Chern-cocycle bit. Consult the linked research packages for protected admission. No uniform source nonvanishing, historical source-packet adjudication or independent certification is claimed.
