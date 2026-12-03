---
hide:
  - navigation
---

# Distributed Update Geometry

<p class="page-deck">How much must intelligent systems know about one another to work together?</p>

!!! note "Research edition 01 · December 2026"
    Executive exposition for educated laypersons. Exploratory research; exact illustrative arithmetic and conditional mathematics, not certified novel results. No measured DUG savings or deployment. [Council agenda](https://github.com/grandchallenge/gcl-standards/issues/129).

## I. The burden of knowing

A thousand specialists do not become more intelligent by each reading everything the others know. Coordination can consume the capacity for discovery.

An electrical engineer need not know how every appliance is built to account for its current, voltage and power demand. A compact interface captures relevant consequences without reproducing the machinery that generates them. DUG asks when intelligent agents can learn such interfaces and keep them reliable.

## II. When good decisions collide

Two agents share a resource. An exclusive claim yields one unit of work; a collision or no claim yields zero. For independent claim probabilities $p,q$, expected output is

$$
J(p,q)=p+q-2pq.
$$

Both initially use probability 0.10; both propose 0.95.

| Configuration | Expected output |
| --- | ---: |
| Original | 0.180 |
| A alone | 0.860 |
| B alone | 0.860 |
| Both | 0.095 |

Each unilateral gain is 0.680. Their sum is 1.360, yet interference is minus 1.445, leaving a loss of 0.085. Exact illustrative arithmetic, not GPU throughput. The failure is one of composition.

For disjoint changes $u,v$ at state $x$, define interaction as

$$
R=J(x+u+v)-J(x+u)-J(x+v)+J(x).
$$

Positive means synergy, negative interference. Individual gains plus interaction equal joint gain. For the independent objective $J(p,q)=p+q$, each change adds 0.85 with zero interaction. With many agents, pairwise terms alone suffice only for pairwise-decomposable objectives.

## III. The geometry of a relationship

For small changes in a smooth objective, the mixed Hessian $H$ describes how one agent's change alters the marginal effect of another's.

$$
R\approx u^\top H v.
$$

Singular value decomposition identifies independent interaction directions. Suppose each agent has 4,096 directions of change, but only 32 matter at the desired precision. Each can exchange 32 coordinates instead of 4,096 once the shared representation exists.

| Object | Illustrative FP32 payload |
| --- | ---: |
| Full interaction matrix | 64 MiB |
| Two reference bases | 1 MiB |
| Current 32-by-32 core | 4 KiB |
| Two action signatures | 256 bytes |
| Two full actions | 32 KiB |

These are payload sizes, not measured savings.

## IV. Small is not necessarily durable

A map must be smaller than the terrain and remain useful long enough to justify making it. Singular values measure interaction strengths. The largest discarded value is the approximation tail; separation at the cutoff is the spectral gap.

| Constructed spectrum, retain first three | Tail | Gap |
| --- | ---: |
| 1, .90, .80; .10, .08, .06 | .10 | .70 |
| 1, .50, .11; .10, .08, .06 | .10 | .01 |

Both have equal truncation error. Under appropriate separation and perturbation conditions, Davis–Kahan or Wedin theory gives the first a stronger worst-case stability margin.

DUG proposes retaining shared coordinates while refreshing a smaller core.

$$
H_t\approx U_0 C_t V_0^\top.
$$

The bases describe geometry; the core describes current interaction strengths. Multiplication by a changing positive scalar preserves subspaces but changes magnitudes. Alignment alone is not an accuracy certificate. Direct residual estimation may be cheaper than spectral monitoring.

## V. From predictions to certificates

If combined unilateral benefit is 0.30, predicted interference 0.12 and error at most 0.08, the worst permitted gain is 0.10.

For twice continuously differentiable objectives on the rectangle of disjoint block updates, the finite interaction is a double integral of the mixed Hessian. If an approximate matrix has uniform operator residual at most $\rho$ throughout the rectangle,

$$
|R-u^\top\widehat H v|\leq \rho\|u\|_2\|v\|_2.
$$

Apply the fundamental theorem of calculus twice and the operator norm inequality under the integral. This conditional result does not establish that obtaining the bound is cheap. Higher-order effects and stale information require separate bounds.

## VI. The economics

One MiB of initial basis transfer and 256 bytes per decision break even against 32 KiB per decision after 33 decisions, ignoring all other costs. Core refresh, rotation, probes and latency can postpone or eliminate that advantage. Direct scalar queries may beat any learned representation.

Compare acquisition-inclusive costs at matched decision quality, coverage and risk.

AETHER provides coordination infrastructure; EXACT motivates executable counterfactuals; nGPT/RUNT and MODULUS motivate intrinsic geometry and asynchronous flows. COEXIST asks whether distinct agents can cultivate one another's agency. Compression does not guarantee privacy, consent or moral standing.

[Sokota et al., Update-Equivalence](https://arxiv.org/abs/2304.13138) motivates local policy refinement, not DUG's proposed economics. Earlier GCL spectral work awaits exact source recovery.

## VII. Research spine and boundaries

| Stage | Obligation |
| --- | --- |
| WP00–01 | Source lock and exact composition bounds |
| WP02–03 | Identification, impossibility and spectral persistence |
| WP04–05 | Uncertainty, asynchronous updates and intrinsic geometry |
| WP06–07 | Hanabi/OpenSpiel, PGLib-OPF and measured costs |
| WP08–09 | Agency, exposition and certification |

Composition identity → identification and persistence → error bounds → matched-risk cost comparison.

Foundation: finite-dimensional real block spaces and smooth objectives. The arithmetic is exact; the conditional bound is real analysis, not Lean replay. Source audit, excitation, non-oracle residual estimation, higher-order interactions and privacy remain open. [Council docket and debt](https://github.com/grandchallenge/gcl-standards/issues/129).

## VIII. Entering the research

Probability suffices for the first example; linear algebra and calculus help with the bound. Recompute both examples, then replay this Wolfram Language fixture:

```wolfram
j[p_,q_] := p+q-2 p q;
a=1/10; b=19/20;
v={j[a,a],j[b,a],j[a,b],j[b,b]};
r=v[[4]]-v[[2]]-v[[3]]+v[[1]];
If[v=={9/50,43/50,43/50,19/200} && r==-289/200 &&
 2 b-(a+b)-(b+a)+2 a==0,Print["PASS"],Print["FAIL"];Exit[1]]
```

Save as a script and run with wolframscript -file. Expected PASS; Wolfram execution not asserted. Next prove the conditional bound, independently review or formalize it in Lean, then construct a changing operator with fixed subspaces. The external paper is a learning reference pending audit.

## IX. First executable experiment

Freeze controlled operators with equal rank and tail but varied gap, rotation and core drift. Compare direct residual, Davis–Kahan/Wedin and applicable directional coupling refresh against full refactorization and direct queries. Count every probe and byte; report failures and abstentions. Small smoke tests precede governed Colab runs. Deliver a replayable matched-risk cost frontier that can defeat the spectral hypothesis. Public benchmarks precede operational claims.

The purpose is to discover where coordination is genuinely less complex than the entities being coordinated.
