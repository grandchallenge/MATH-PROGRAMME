---
hide:
  - navigation
---

# Beyond the critical line: from exclusion to spectral realization

<p class="page-deck">Two routes to the Riemann Hypothesis reveal two different kinds of mathematical explanation. Grand Challenge Labs now has an opportunity to study their relationship without confusing the achievement of one with the unfinished obligations of the other.</p>

!!! info "Result status · 4 December 2026"
    This is a comparative research exposition and proposed continuation roadmap, not a new proof, certification, or activation of a theorem work package. The November 2026 Alpöge–Claude submission reports RH and Dirichlet GRH; the [21 November formal-verification statement](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) and [MIT verification dossier](https://math.mit.edu/~drew/grh/) are external evidence. GCL's [independent reconstruction](rh_a26_audit_explained.md) is unfinished. The original RH-001 spectral programme retains its bounded operator results and open CCM limit obligations. The five legacy worker returns have been adjudicated and closed through [MATHSOLVE #1440](https://github.com/grandchallenge/MATHSOLVE/pull/1440); this did not resolve those mathematical obligations.

The broader methodological significance of this comparison is developed in [The Architecture of Impossibility](../research/architecture_of_impossibility.md), a foundational GCL essay on necessary structure, constrained capacity and discovery.

## 1. Two questions that look like one

The Riemann zeta function encodes the prime numbers in an analytic function. Its nontrivial zeros are located in a strip of the complex plane. The Riemann Hypothesis asserts that every one of them belongs to its middle line.

Write the completed zeta function as

$$
\xi(s)=\frac12s(s-1)\pi^{-s/2}\Gamma(s/2)\zeta(s),
\qquad
\Xi(z)=\xi(1/2+iz).
$$

The functional equation gives $\Xi(-z)=\Xi(z)$. Conjugation gives reality on the real axis. Neither symmetry alone forces the zeros to be real: $z^2+1$ is an even real entire function with nonreal zeros. RH is the stronger assertion that every zero of $\Xi$ is real.

There are two ways to try to explain this.

**Exclusion:** show that a zero away from the line would require an impossible arithmetic consequence.

**Realization:** produce an arithmetic object whose intrinsic spectral law makes the zero locations inevitable, and identify its spectral data with those of $\Xi$.

These are not logically interchangeable research tasks. A successful exclusion argument need not construct an operator. A real spectrum alone does not establish correspondence with zeta zeros.

![The critical strip and its middle line, the locus of nontrivial zeros asserted by RH.](../assets/rh-a26-critical-line.svg)

*The location question concerns every nontrivial zero. The realization question asks for the independently defined mathematical object that generates the spectral data. The diagram is schematic.*

## 2. What our spectral investigation achieved

Our original [RH-001 research programme](RH_001_RESEARCH_GUIDE.md) followed the Hilbert–Pólya philosophy, first testing candidate operator classes and then concentrating on the Connes–Consani–Moscovici (CCM) [Zeta Spectral Triples](https://arxiv.org/abs/2511.22755).

The attraction is immediate. A self-adjoint operator has real spectrum. If an independently specified arithmetic operator had discrete spectral values matching the entire zero multiset of $\Xi$, with multiplicities and no spurious values, RH would follow.

But the word *matching* carries most of the difficulty.

A bounded operator cannot contain arbitrarily large zero ordinates. The canonical half-line dilation generator is unbounded but has continuous spectrum, not the required discrete point spectrum. Compactifying the dilation coordinate to a fixed finite interval gives discrete eigenvalues but the wrong leading counting law. Our [protected spectral lineage](https://github.com/grandchallenge/MATHSOLVE/blob/178a5ed6563b04157c914e0a2acab53c80f06c56/handoffs/RH-001/README.md) records these negative results as well as positive controls. Matching the smooth $T\log T$ count does not identify the oscillatory prime contribution or individual eigenvalues.

CCM supplies a much more promising object: finite prime-built self-adjoint approximants and a regularized determinant formula under the specified simple-even ground-state hypothesis. Our three routes isolated different mathematical mechanisms:

| Route | Retained contribution | Unfinished obligation |
| --- | --- | --- |
| A: variational geometry | Full localized Weil-operator simple-even theorem for $0<a=\log\lambda\le9/50$ in [R054](https://github.com/grandchallenge/MATHSOLVE/blob/178a5ed6563b04157c914e0a2acab53c80f06c56/work_packages/RH_R054_COMPLETE_LOG_QUARTIC_EXTENSION.md) | A structural extension, not a sequence of negligible endpoint increments |
| B: analytic continuation | Quantitative Herglotz and sector-bottom variation in [R055](https://github.com/grandchallenge/MATHSOLVE/blob/178a5ed6563b04157c914e0a2acab53c80f06c56/work_packages/RH_R055_NO_PRIME_HERGLOTZ_VARIATION.md) | Margins beyond the protected local regime |
| C: determinant identification | Canonical normalization, corrected projective non-escape and signed normality in [R077](https://github.com/grandchallenge/MATHSOLVE/blob/178a5ed6563b04157c914e0a2acab53c80f06c56/work_packages/RH_R077_PROJECTIVE_MEASURE_REPAIR.md) and [R080](https://github.com/grandchallenge/MATHSOLVE/blob/178a5ed6563b04157c914e0a2acab53c80f06c56/work_packages/RH_R080_SIGNED_PROJECTIVE_NORMALITY.md) | An actual admissible cofinal family, uniform bounds, and nonzero limit identity |

The parity theorem concerns the localized operator: its lowest even eigenvalue is simple and lies below the lowest odd eigenvalue. It is not a bound on the real parts of zeta zeros. R057 reconnaissance established exact finite trial comparisons and a limitation of one sufficient rank-one coercivity method; it did not rule out higher-degree trials or stronger coercivity. See the [legacy adjudication](https://github.com/grandchallenge/MATHSOLVE/blob/178a5ed6563b04157c914e0a2acab53c80f06c56/contributions/RH-001/R057_RECON_001/RH-R057-BOUNDED-ADJUDICATION-2026-12-04.md).

### The smallest failure case

Suppose we have a sequence of analytic functions with real zeros, all normalized at a common point. Surely its limit must describe a meaningful real-zero function?

Consider

$$
E_n(z)=\frac{\cos(nz)}{2\cosh(n/2)}.
$$

Each $E_n$ has only real zeros and $E_n(i/2)=1/2$. Yet for every strict interior substrip $|\Im z|\le\delta<1/2$,

$$
|E_n(z)|\le e^{-n(1/2-\delta)}\longrightarrow 0.
$$

The anchor lies on the boundary, outside the open strip where compact convergence is being asserted. All normalized interior information can disappear. This exact counterexample is one reason R077 withdrew the earlier boundary-anchor noncollapse inference.

R080 then separated normality from the unnecessarily strong demand for pointwise positivity. In the source normalization, for an even integrable real state $f$ on $[-a,a]$ with nonzero denominator, let

$$
\kappa_\delta(f)=
\frac{\int_0^a |f(x)|\cosh(\delta x)\,dx}
{\left|\int_0^a f(x)\cosh(x/2)\,dx\right|}.
$$

The corresponding normalized transform obeys

$$
\sup_{|\Im z|\le\delta}|F_f(z)|
\le \frac12\kappa_\delta(f).
$$

Uniform control for every strict substrip yields a normal family. Non-escape and identification are separate. A single nonzero locally uniform limit $c\Xi$ of admissible real-zero approximants would be enough for the localized Hurwitz/Rouché argument. Such a limit has not been established for the actual CCM family.

This is the retained intellectual asset: the precise map of what must be controlled, what fails, and what weaker conditions suffice.

## 3. How the submitted proof changes the problem

The [RH-A26 proof architecture](rh_a26_why_the_proof_works.md) proceeds differently. It builds arithmetic restrictions on possible growth and then converts a hypothetical zero into a contradiction with those restrictions.

For a Dirichlet character $\chi$, the ramp sum

$$
S_\chi(y)=\sum_{n\le y}\Lambda(n)\chi(n)(y/n-1)
$$

collects prime-power information, weighted by the character and the von Mangoldt function $\Lambda$. For $\Re s>1$, absolute convergence gives

$$
\int_1^\infty S_\chi(y)y^{-s-1}\,dy
=-\frac{L'(s,\chi)}{s(s-1)L(s,\chi)}.
$$

A zero of multiplicity $m$ produces a pole with residue $-m/[\rho(\rho-1)]$, away from the exceptional points $0,1$. The actual source uses explicit corrections and positively weighted character families; a generic signed sum of meromorphic functions need not preserve poles.

The arithmetic work is formidable. BOdd bounds the surviving free-rank directions of a filtered homological family, not the entire homology or its torsion. Lemma K bounds a relevant finite cohomology group's size uniformly in field and twist parameters, including torsion, local and global duality inputs. Representation theory, local-to-global mass normalization and slope estimates then supply simultaneous windows for the required character families.

![Three exceptional ranges leave an illustrative simultaneous interval on a logarithmic scale.](../assets/rh-a26-why-3.svg)

*An exact illustrative interval selection from the existing RH-A26 guide. The actual theorem constructs arbitrarily large windows under its specified arithmetic hypotheses, not merely a single favorable scale.*

On those windows the source obtains a one-sided arithmetic bound. If a zero has real part $\beta>1/2$, choose $1/2<\theta<\beta$. The normalized derivatives of the Mellin transform can be expressed using a weight proportional to $u^j e^{-\sigma u}$ with $u=\log y$. Its maximum is near $j/\sigma$; the source's choice of derivative order and center localizes the relevant integral, with quantitative tail control. A hypothetical nearer pole at distance $d<\sigma-\theta$ forces derivatives with relative rate exceeding the window-based ceiling:

$$
\left(\frac{\sigma-\theta}{d}\right)^j.
$$

The full argument also controls analytic remainders and uses a one-sided combination of real and complex derivatives. It is not enough simply to compare two heuristic prime-counting curves. The pole cannot survive the proved window estimates; the functional equation excludes the reflected off-line zeros. The classical zeta function is the modulus-one case.

**Insight:** the proof does not need a global determinant limit or a pointwise arithmetic bound at every sufficiently large scale. It needs a correctly quantified family of windows strong enough for the final analytic detector. Our conventional reconstruction of that final conditional implication is recorded in [MATHFORGE #649](https://github.com/grandchallenge/MATHFORGE/pull/649) and [#650](https://github.com/grandchallenge/MATHFORGE/pull/650); production of the genuine families and all their hypotheses remains an audit obligation.

## 4. A common language: geometry, coverage, and capacity

There is a real mathematical affinity between the two programmes, but not a theorem that one implies the other.

Both must control which directions carry information, the relation of local calculations to global objects, and the fate of errors as dimensions or arithmetic scales increase.

Consider maps $A_i$ into a Hilbert space of dimension $D$, and the positive frame operator

$$
Q=\sum_i A_iA_i^*,\qquad
\bar q=\mathrm{tr}(Q)/D>0.
$$

The RH-A26 frame argument measures a normalized defect from uniform coverage:

$$
\eta_Q=\frac{D\mathrm{tr}(Q^2)}{(\mathrm{tr}Q)^2}-1
=\frac{\|Q-\bar qI\|_{\rm HS}^2}{D\bar q^2}.
$$

This quantity distinguishes having many inputs from having many independent directions. If $Q$ has rank $r$, Cauchy–Schwarz applied to its nonzero eigenvalues gives

$$
(\mathrm{tr}Q)^2\le r\mathrm{tr}(Q^2),
\qquad
\frac{D-r}{D}\le\frac{\eta_Q}{1+\eta_Q}.
$$

This elementary finite-dimensional inequality is an explanatory special case, not the submitted proof's full selected-family theorem, which must handle restrictions, normalization and arithmetic estimates.

For example, take two four-dimensional diagonal matrices with equal trace $4$:

$$
Q_{\rm redundant}=\mathrm{diag}(2,2,0,0),
\qquad
Q_{\rm balanced}=I_4.
$$

The first has $\eta_Q=1$ and misses half the directions; the second has $\eta_Q=0$ and misses none. The rank bound is exact in both examples. If $Q=\mathrm{diag}(4-3t,t,t,t)$ with $0<t<1$, rank is always four but the smallest eigenvalue tends to zero as $t$ tends to zero. Rank alone cannot measure robust coverage.

![Separated source labels and frame energy across target directions.](../assets/rh-a26-bridge-a.svg)

*The actual RH-A26 coverage construction uses separated arithmetic labels and quantified overlap estimates. The diagonal example above demonstrates only the elementary trace-rank mechanism.*

There is a useful contrast with Davis–Kahan perturbation theory. A spectral gap and a suitable operator-norm bound can control the rotation of a selected invariant subspace. The trace defect instead controls missing dimensions collectively. A small average defect need not control the worst eigenvalue. For example, $Q=\mathrm{diag}(0,D/(D-1),\ldots,D/(D-1))$ has one missing direction but $\eta_Q=1/(D-1)$, which vanishes as $D$ grows. Neither result replaces the other.

The submitted arithmetic argument requires the right normalization and errors scaled by the quantity they multiply. An estimate tending to zero without a rate can be useless if the scale grows more rapidly.

The transferable research pattern is precise:

$$
\text{hypothetical object}
\ \Longrightarrow\
\text{necessary observable}
\ \Longrightarrow\
\text{quantitative demand}
\ >\
\text{independent capacity ceiling}.
$$

For RH-A26 the observable is a pole and the demand is derivative growth. For a future computational lower bound it must be an independently defined logical obligation under an explicit computational model. The [Structural Capacity Calculus programme](../scc.md) already investigates the difference between the size of an expression and its irreducible computational structure. This is a methodological precedent, not an implication from number theory to P versus NP.

## 5. A proposed programme of continuation

Three tracks share the evidence but have distinct claim contracts. This roadmap is a research proposal under the current user-authorized exposition scope; it does not start jobs, establish new premises, or supersede the protected campaign policy.

### Track I: finish independent reconstruction before importing the theorem

Continue [RH-A26 #577](https://github.com/grandchallenge/MATHFORGE/issues/577) from the latest actual local Bessel and packet evidence, rather than replaying completed BOdd or Lemma K foundations. The [audit guide](rh_a26_audit_explained.md) is the dependency authority for this reading; use its current source-linked frontier, not a stale checklist.

| Stage | Output and completion test |
| --- | --- |
| I.1 Local-to-global bridge | Source-matched actual weighted Bessel, row and mass estimates, with normalizations and parameter domains checked; distinguish already reconstructed packet inputs from remaining uniform estimates |
| I.2 Selected family | Generic/nongeneric overlap, diagonal count, coverage, scaled errors and simultaneous-window hypotheses traced to the actual family; every consumed premise discharged or explicitly conditional |
| I.3 Final theorem | Conventional theta/Green and window chain joined to the already reconstructed derivative exclusion; exact headline semantic correspondence and downstream formal replay evidence assessed |
| I.4 Admission | Separate MATHCERT consideration under its reserved authority; no certification merely from an expositional or reconstruction merge |

The immediate research target is I.1. Close one exact source lemma at a time and update the public proof-spine explanation as each bridge becomes justified.

### Track II: ask for intrinsic spectral realization

Preserve the unconditional CCM question and introduce a clearly separate, proposed RH-conditional investigation. An external theorem is not automatically an admitted premise in GCL; specify the source, exact statement and intended dependency before any conditional theorem package is authorized.

The aim is not to manufacture a diagonal operator from a list of zeros. Under RH that would be easy but circular as an arithmetic explanation. Instead require a zero-list-independent construction from primes, explicit-formula data, a specified measure or arithmetic symmetry, with a well-defined domain and spectral normalization.

| Stage | Input and acceptance criterion |
| --- | --- |
| II.1 Information firewall | Freeze the candidate construction, admissibility and comparison contract before using reference zero data; distinguish evaluation data from construction inputs |
| II.2 Conditional interface | Inventory exactly what RH supplies (real zeros, and any separately justified consequences); identify the surviving CCM C1/C3/C4/C5 obligations. No inference from reality of zeros to determinant convergence |
| II.3 Minimal meaningful limit | Test whether a source-pinned arithmetic estimate, an explicit non-escape witness or a structural remainder bound controls the normalized CCM transforms on a cofinal family. Require a theorem, counterexample, or precise residual, not a numerically attractive curve |
| II.4 Spectral identification | If the necessary conditions are proved, establish the exact zero/determinant correspondence including multiplicities, domain and normalization; separately assess whether a canonical limiting operator exists |

Start II.1–II.2 only as bounded design work after the reconstruction priority is secured and a Solve-owned target is authorized. Do not reopen legacy returns, assume global simple-evenness, or restart endpoint micro-tuning. The [Route C tracker](https://github.com/grandchallenge/MATHSOLVE/issues/414) remains the place to resolve current unconditional limit obligations.

### Track III: extract transferable proof mechanisms

Use the RH-A26 reconstruction as a controlled case study for the SCC and operator-geometry programmes. The transferable object is the proof architecture, not a number-theoretic result claimed to solve computational complexity.

First classify the exact invariant, the operation that changes it, its bound, the lower demand, and the comparison theorem. Then test on known tractable and hard finite instances, including counterexamples to term counting and reuse-blind dimension measures. A successful bounded transfer must explicitly preserve the computational model and resource contract under composition; it must not simply rename a rank bound as a complexity bound.

The immediate proposed fixture is the trace-rank inequality above and its failure as a smallest-eigenvalue guarantee. Compare it with the existing SCC quotient and syzygy accounting, which concerns algebraic information acquired by a charged gate. Establish a nontrivial bridge or demonstrate why no such bridge follows from the chosen assumptions. Do not activate a new SCC task by this exposition.

**Continuation readback, 5 December 2026:** [Three tests of necessity](../research/three_tests_of_necessity.md) records the three protected research advances: rank-zero flag-minor integrability under source Haar inputs, the spectral interior-anchor equivalence and coefficient-sign necessity, and a robust common-isotropic multi-output capacity bound. The roadmap remains distinct from a theorem claim. The spectral argument also qualifies the premise of the earlier R065 divergence result; no actual cofinal family or single-output complexity bound is claimed.

## 6. A reproducible reading exercise

The exact finite examples can be checked in Wolfram Language without accessing zeros, training a model, or allocating a large computation. They illustrate the distinction between rank, average defect and worst-case direction. The companion below is a self-checking symbolic exhibit, not a verification of either RH proof.

Copy the following self-checking Wolfram Language exhibit into a notebook or script. The expected output is eight `True` values followed by the PASS message.

```wolfram
(* Exact pedagogical examples only. No RH verification. *)
ClearAll[defect, missing, bound, t, dim];
defect[q_] := Length[q] Tr[q.q]/Tr[q]^2 - 1;
missing[q_] := 1 - MatrixRank[q]/Length[q];
bound[q_] := defect[q]/(1+defect[q]);
redundant = DiagonalMatrix[{2,2,0,0}];
balanced = IdentityMatrix[4];
checks = {
  defect[redundant] == 1,
  missing[redundant] == 1/2,
  missing[redundant] == bound[redundant],
  defect[balanced] == 0,
  missing[balanced] == bound[balanced] == 0,
  And @@ Table[With[{q=DiagonalMatrix[Join[{0},ConstantArray[n/(n-1),n-1]]]},
    defect[q] == 1/(n-1) && missing[q] == 1/n && missing[q] == bound[q]],
    {n,2,32}],
  FullSimplify[Min[4-3t,t] == t, 0<t<1],
  FullSimplify[Det[DiagonalMatrix[{4-3t,t,t,t}]] > 0, 0<t<1]
};
Print[checks];
If[And @@ checks, Print["PASS: exact finite coverage examples"], Exit[1]];
(* Expected: eight True values. Finite regression is not an asymptotic proof. *)
```

For a first independent calculation, derive the trace-rank bound using the nonzero eigenvalues of a positive matrix. Next construct $E_n$ and prove the strict-substrip estimate. Finally locate where the actual RH-A26 frame transfer needs more than the finite bound, using [MATHFORGE #652](https://github.com/grandchallenge/MATHFORGE/pull/652) and the [mass-normalization reconstruction](https://github.com/grandchallenge/MATHFORGE/pull/655).

These are classical finite-dimensional linear algebra and complex-analysis exercises. The general source proof uses substantially richer arithmetic, representation-theoretic and formal foundations. The complete source audit, not these examples, governs external theorem imports. The roadmap requires no new large compute allocation; any subsequent numerical or formal run must be separately scoped, source-bound and replayable.

## 7. What success would mean

A rigorous explanation of the Alpöge–Claude proof is valuable even without another RH proof. A zero-list-independent spectral realization is valuable even if RH is accepted as a premise. A transferable quantitative obstruction is valuable even if its first application is a small exact example.

The three outcomes have different evidentiary thresholds. Conflating them would obscure where the mathematics actually advances.

Our next executable step is to continue the genuine local-to-global arithmetic bridge of RH-A26 using the protected [audit tracker](https://github.com/grandchallenge/MATHFORGE/issues/577). Record the exact source statement, hypotheses and reconstruction or obstruction, then update the reader-facing guide. The spectral and capacity proposals are preserved here for later scoped work; their mathematical outcomes are not assumed.

The deeper question survives the zero-location theorem: what independently defined arithmetic geometry carries the zeta function's spectral information, and what can its study teach us about the structures that force impossibility?

[Original spectral programme](RH_001_RESEARCH_GUIDE.md) · [Proof architecture](rh_a26_why_the_proof_works.md) · [Technical audit](rh_a26_audit_explained.md) · [RH campaign tracker](https://github.com/grandchallenge/MATH-PROGRAMME/issues/163) · [Structural Capacity Calculus](../scc.md)
