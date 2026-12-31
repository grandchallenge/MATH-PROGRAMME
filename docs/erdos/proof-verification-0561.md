# Erdős problem 561: the cost of forcing a pattern

*Bounded verification record, 1 December 2026; Grand Challenge Labs.*

**Original conjecture: open in the locked source.** GCL has reconstructed a conditional graph-factor argument from a 2026 preprint, and kernel-checked eleven supporting arithmetic lemmas. The earlier structural reductions and full graph theorem have not been independently proved. No MATHCERT certification is claimed.

[Original problem](https://www.erdosproblems.com/561) · [Compendium entry](https://grandchallenge.ai/MATH-PROGRAMME/erdos/problems/0561/) · [Verification programme](../ERDOS_PROOF_VERIFICATION.md)

## Counting edges rather than vertices

A star consists of a center joined to a number of leaves. A star forest is a disjoint collection of stars. Suppose we want to force either one particular red star forest or another blue star forest, irrespective of how the edges of a host graph are coloured. How few host edges suffice? This is the *size Ramsey number*, not the ordinary Ramsey number, which counts vertices in a complete host graph. The target copies need not be induced subgraphs.

Let the red and blue forests have positive, nonincreasing leaf counts $n_1,\ldots,n_s$ and $m_1,\ldots,m_t$. The conjectured minimum is the sum of anti-diagonal maxima:

$$
\widehat r(F,H)=\sum_{k=2}^{s+t}\max_{i+j=k}(n_i+m_j-1).
$$

For example, leaf counts (4,2) and (3,1) give a conjectured sum of 6+4+2=12. The formula predicts the edge budget, not the number of vertices. Chunlin You's October 2026 preprint claims the general formula when one forest has two components. Our reconstruction addresses only its final conditional step, not that entire special-case theorem.

## A local budget becomes a global obstruction

The final argument studies a graph G with a degree ceiling $D=\alpha+\beta$. Can we divide its edges into two sets, one giving each vertex at most $\alpha$ incident edges, the other giving at most $\beta$? Locally this sounds plausible, but edge choices at neighbouring vertices cannot be made independently.

Consider a triangle with both budgets equal to one. Each vertex has degree two, so each must have exactly one edge of each colour. That would require two matchings covering all three edges, which is impossible. Walking around the triangle forces the colours to alternate, and the odd cycle prevents the alternation from closing. A local degree ceiling is therefore not a global decomposition theorem.

The classical Lovász factor theorem converts the decomposition question to inequalities over disjoint vertex sets S and T. Write Y for the vertices left over, and let $d(v)$ be the ambient degree of a vertex. The available cut budget is

$$
A(S,T)=\alpha|S|+\sum_{v\in T}\min\{d(v),\beta\}-e(S,T).
$$

Here e denotes the number of edges crossing the specified sets. The obstruction $q_D(S,T)$ counts connected components C of the induced graph on Y whose vertices all have ambient degree D and for which

$$
\alpha|C|+e(C,T)
$$

is odd. A decomposition exists exactly when $A(S,T)\geq q_D(S,T)$ for every disjoint S and T. The parity contribution from edges going to T matters: adding one such edge changes the parity. Ignoring it changes the criterion. GCL reconstructed this specialization of the classical theorem, not a proof of Lovász's theorem itself.

## The conditional factor gate

Assume $\alpha\geq2$, $\beta\geq2(\alpha+1)$, and the following structure: the edges partition into alpha matchings, a forest of vertex-disjoint nonempty stars, and a residual graph R with at most $\beta-1$ edges. Every vertex of maximum allowed degree D is a center of one of these stars. These structural conditions are essential hypotheses, not consequences of the degree ceiling.

If decomposition were impossible, some cut would have $A<r=q_D(S,T)$. Write B for the number of edges between Y and its complement. Degree counting yields

$$
B\leq \frac D\alpha(r-1).
$$

If all r counted components have at most D vertices, simplicity forces at least D boundary edges per component, giving $B\geq rD$, a contradiction. Otherwise the counted components contain at least $D+r$ saturated vertices. Each is a star center. Its leaves must lie outside Y, because a leaf inside its counted component would also have to be a center of a disjoint star. Each center contributes at least beta minus its residual degree to the cut. The residual graph has at most $\beta-1$ edges; its total degree is at most twice that number. Consequently

$$
B\geq\beta(D+r-2)+2>\beta(r-1)\geq \frac D\alpha(r-1).
$$

This contradicts the first upper bound. Thus no obstructing cut exists, and the cited factor theorem supplies the edge partition. This ordinary proof is conditional on the stated structural premises. Establishing that a hypothetical counterexample to the preprint's Ramsey theorem really satisfies them is the remaining work.

A useful larger counterexample to the degree-ceiling-only claim is the complete graph on 13 vertices with budgets 3 and 9. Every vertex has degree 12, forcing degree exactly 3 in the first colour. The sum of those degrees would be 39, which is odd; every graph has even degree sum. The maximum-degree condition holds, but no partition exists. In particular, one must not delete the star-center hypothesis and infer the conclusion from the numerical budgets alone.

## What the evidence establishes

| Evidence | Scope |
| --- | --- |
| [2026 preprint v1](https://arxiv.org/html/2610.25958v1) | Author's two-component theorem claim; Claims 3.2–3.8 not independently replayed here |
| [Protected Phase B](https://github.com/grandchallenge/MATH-PROGRAMME/pull/3458) | Ordinary conditional factor gate and 1,004 finite graph/budget comparisons; 46,935 exhaustive small-graph cut certificates |
| [Protected Phase C](https://github.com/grandchallenge/MATH-PROGRAMME/pull/3469) | Eleven Lean 4.33.0 arithmetic lemmas, Init-only; five false compiler targets rejected |
| [Exact Lean source](https://github.com/grandchallenge/MATH-PROGRAMME/blob/aa25c2f9332ed4e6140843872e4f0a323bc24524/experiments/erdos_proof_verification/0561/Erdos561Core.lean) | Numerical degree budgets, parity, and the two numerical cut contradictions; graph hypotheses remain assumptions |

The finite regressions corroborate the proof interface; they do not establish a theorem for arbitrary graphs. The actual Lean declarations use only permitted standard axioms. The source does not define or prove the full Lovász graph-factor theorem. At the frozen formal-provider revision, the problem file was absent. The reproducibility entrypoints are `python3 ci/test_erdos_pv_0561_factor_gate.py` and `python3 ci/erdos_pv_0561_formal_replay.py --execute` (with the pinned compiler installed). The latter checks exact source/type/axiom identity and the false targets. The former compares cut tests to direct edge-colouring search. [Protected evidence](https://github.com/grandchallenge/MATH-PROGRAMME/tree/main/governance/erdos_proof_verification/evidence/0561) retains both.

**Next mathematical obligation:** reconstruct Claims 3.2–3.8 from the actual extremal counterexample hypotheses, especially the matching/star/residual decomposition and maximum-degree center localization; formalize the graph cut-component counting and the Lovász factor criterion in a pinned graph library. The bounded verification record is not a claim that the full 2026 theorem, the original conjecture, or a MATHCERT certificate has been established. The critical review is role-scoped under one accountable operator, not an independent human referee.
