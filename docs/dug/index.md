---
hide:
  - navigation
---

# Distributed Update Geometry

<p class="page-deck">How much must intelligent systems know about one another in order to work together?</p>

!!! note "Research edition 01 · December 2026"
    Executive research exposition for educated laypersons. Exploratory programme: exact illustrative arithmetic and elementary conditional mathematical arguments, not certified novel results. No DUG performance improvement, production deployment or privacy guarantee is established. The [Grand Council docket](https://github.com/grandchallenge/gcl-standards/issues/129) records the agenda and remaining research obligations.

## I. The burden of knowing

Imagine an organization of a thousand highly capable specialists. Each possesses extensive knowledge, pursues different tasks and makes decisions based upon information unavailable to others. The organization does not become more intelligent simply by requiring every specialist to read everything everyone else knows.

Beyond a certain point, the burden of coordination begins to consume the capacity for productive work.

This is a fundamental engineering problem for autonomous AI systems. As their populations and capabilities grow, communication, synchronization and the reconstruction of shared context may become disproportionately expensive. Central coordination can itself become a bottleneck.

DUG investigates a different possibility: **the information necessary to coordinate an action may be substantially smaller than the information necessary to conceive it.**

<figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 650 225" role="img" aria-labelledby="dug-topology-title dug-topology-desc" style="width:100%;max-width:750px;font-family:inherit">
<title id="dug-topology-title">Two illustrative communication arrangements</title>
<desc id="dug-topology-desc">Seven nodes with twenty-one pairwise connections on the left; seven nodes with seven connections to a shared interface on the right.</desc>
<g fill="none" stroke="currentColor" opacity=".28"><path d="M150 35 L215 67 231 132 186 179 114 179 69 132 85 67 Z M150 35 L231 132 114 179 85 67 215 67 186 179 69 132 150 35 186 179 85 67 231 132 69 132 215 67 114 179 150 35 M231 132 L186 179 M114 179 L69 132"/></g>
<g fill="#9099a1"><circle cx="150" cy="35" r="10"/><circle cx="215" cy="67" r="10"/><circle cx="231" cy="132" r="10"/><circle cx="186" cy="179" r="10"/><circle cx="114" cy="179" r="10"/><circle cx="69" cy="132" r="10"/><circle cx="85" cy="67" r="10"/></g>
<g stroke="#477e75" stroke-width="2"><path d="M475 107 L475 35 M475 107 L540 67 M475 107 L556 132 M475 107 L511 179 M475 107 L439 179 M475 107 L394 132 M475 107 L410 67"/></g>
<g fill="#9099a1"><circle cx="475" cy="35" r="10"/><circle cx="540" cy="67" r="10"/><circle cx="556" cy="132" r="10"/><circle cx="511" cy="179" r="10"/><circle cx="439" cy="179" r="10"/><circle cx="394" cy="132" r="10"/><circle cx="410" cy="67" r="10"/></g>
<circle cx="475" cy="107" r="28" fill="#477e75"/><text x="475" y="104" text-anchor="middle" fill="white" font-size="11">Shared</text><text x="475" y="118" text-anchor="middle" fill="white" font-size="11">interface</text>
<g fill="currentColor" text-anchor="middle" font-size="14"><text x="150" y="211">Pairwise exchange</text><text x="475" y="211">Interface exchange</text></g>
</svg>
<figcaption><strong>Plate I.</strong> Schematic communication topologies. Seven agents have 21 possible pairwise channels, or seven links to a shared interface. DUG does not require a central coordinator or promise fewer channels: the question is the amount of information and work required for reliable coordination.</figcaption>
</figure>

An electrical engineer need not know the internal construction of every appliance connected to the grid. For many coordination purposes, what matters is how appliances affect voltage, current and power demand. The relevant interface is smaller than the machinery behind it.

DUG asks whether analogous interfaces can be discovered, learned and maintained for much more general forms of distributed intelligence. The answer may differ by environment.

## II. Why individually intelligent decisions can collectively fail

Consider two research agents sharing a GPU. Each concludes that increasing its utilization will increase productive work. But simultaneous increases might exhaust the memory and interrupt both tasks. Neither individual assessment need be wrong; the error may lie in the interaction between the proposed changes.

Here is a deliberately simple, inspectable model. An exclusive claim on a resource yields one unit of work. Simultaneous claims or no claims yield zero. With independent claim probabilities $p,q$, expected output is

$$
J(p,q)=p+q-2pq.
$$

Both agents initially claim with probability 0.10; each proposes 0.95.

| Configuration | Expected output |
| --- | ---: |
| Neither changes | 0.180 |
| Only A changes | 0.860 |
| Only B changes | 0.860 |
| Both change | 0.095 |

<figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 650 216" role="img" aria-labelledby="dug-collision-title dug-collision-desc" style="width:100%;max-width:750px;font-family:inherit">
<title id="dug-collision-title">Individual gains and collective loss</title><desc id="dug-collision-desc">Bars proportional to expected outputs 0.180, 0.860, 0.860 and 0.095.</desc>
<g fill="currentColor" font-size="15"><text x="6" y="33">Original</text><text x="6" y="78">A alone</text><text x="6" y="123">B alone</text><text x="6" y="168">Both</text></g>
<g fill="#9099a1" opacity=".16"><rect x="120" y="15" width="450" height="24"/><rect x="120" y="60" width="450" height="24"/><rect x="120" y="105" width="450" height="24"/><rect x="120" y="150" width="450" height="24"/></g>
<rect x="120" y="15" width="81" height="24" fill="#9099a1"/><rect x="120" y="60" width="387" height="24" fill="#477e75"/><rect x="120" y="105" width="387" height="24" fill="#477e75"/><rect x="120" y="150" width="42.75" height="24" fill="#ad7352"/>
<g fill="currentColor" text-anchor="end" font-size="15"><text x="642" y="33">0.180</text><text x="642" y="78">0.860</text><text x="642" y="123">0.860</text><text x="642" y="168">0.095</text></g>
<path d="M120 188 H570" stroke="currentColor" opacity=".4"/><g fill="currentColor" font-size="12"><text x="120" y="205">0</text><text x="345" y="205" text-anchor="middle">0.5</text><text x="570" y="205" text-anchor="end">1</text></g></svg>
<figcaption><strong>Plate II.</strong> Exact expected output for the illustrative resource model. These are calculated probabilities, not measured GPU throughput.</figcaption>
</figure>

Each unilateral gain is 0.680. Their sum is 1.360. Yet their interaction contributes minus 1.445; the net result is a loss of 0.085.

This is a failure of composition. The fundamental object of DUG is the consequence that arises specifically because transformations occur together.

For an objective $J$, current state $x$, and disjoint block changes $u,v$, define

$$
R=J(x+u+v)-J(x+u)-J(x+v)+J(x).
$$

A positive value means synergy; a negative value means interference, relative to that objective. The two individual gains plus this interaction equal the joint gain exactly. In contrast, for the independent objective $J(p,q)=p+q$, the same changes each add 0.85 and the interaction is zero. For more than two agents, pairwise terms suffice for pairwise-decomposable objectives; higher-order effects generally require their own terms or bounds.

## III. The geometry of a relationship

Suppose each agent has thousands of directions in which it can change its behaviour. The interaction between their changes might be concentrated in relatively few independent directions.

For sufficiently small changes in a smooth objective, the interaction is approximately

$$
R\approx u^\top H v.
$$

The mixed Hessian $H$ measures how a change by one agent alters the marginal effect of a change by the other. Its coefficients describe relationships between directions of change, not the complete private knowledge of either agent. Singular value decomposition finds independent directions of interaction and their strengths. Retaining the important directions creates a lower-dimensional representation; the largest discarded singular value is its worst-case operator-norm approximation error.

<figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 650 245" role="img" aria-labelledby="dug-interface-title dug-interface-desc" style="width:100%;max-width:750px;font-family:inherit">
<title id="dug-interface-title">High-dimensional agents and a compact interaction interface</title><desc id="dug-interface-desc">Two private state blocks connected by four schematic relational channels.</desc>
<g fill="none" stroke="currentColor" opacity=".4"><rect x="15" y="15" width="205" height="150" rx="7"/><rect x="430" y="15" width="205" height="150" rx="7"/></g>
<g fill="currentColor" text-anchor="middle" font-size="16"><text x="117" y="39">Agent A</text><text x="532" y="39">Agent B</text></g>
<defs><pattern id="dug-dots" width="17" height="17" patternUnits="userSpaceOnUse"><circle cx="8" cy="8" r="3.2" fill="#9099a1"/></pattern></defs><rect x="32" y="48" width="170" height="102" fill="url(#dug-dots)"/><rect x="447" y="48" width="170" height="102" fill="url(#dug-dots)"/>
<g stroke="#477e75" stroke-width="3"><path d="M220 57 H430 M220 87 H430 M220 117 H430 M220 147 H430"/></g>
<g fill="#477e75"><circle cx="325" cy="57" r="5"/><circle cx="325" cy="87" r="5"/><circle cx="325" cy="117" r="5"/><circle cx="325" cy="147" r="5"/></g>
<g fill="currentColor" font-size="14" text-anchor="middle"><text x="117" y="188">Private state</text><text x="532" y="188">Private state</text><text x="325" y="216">Relational interface</text><text x="325" y="235">Few independent channels</text></g></svg>
<figcaption><strong>Plate III.</strong> Hypothesis, not observation. Complex agents may interact through a comparatively simple mathematical interface. The number of channels need not remain small as the system scales.</figcaption>
</figure>

Suppose each agent has 4,096 possible directions of change. Their interaction matrix could have 16,777,216 coefficients. If only 32 directions matter at the required precision, each can transmit 32 action coordinates rather than 4,096, once a suitable shared representation has been established.

| Object | Illustrative FP32 payload |
| --- | ---: |
| Full interaction matrix | 64 MiB |
| Two 4,096-by-32 reference bases | 1 MiB |
| Current 32-by-32 interaction core | 4 KiB |
| Two 32-coordinate signatures | 256 bytes |
| Two full 4,096-coordinate actions | 32 KiB |

**128 times smaller per-decision payload** in this example, but not 128 times cheaper coordination. Discovery, distribution, refresh and error certification must be included. The ratio is arithmetic, not an empirical DUG result.

A physical interface may be even more useful than a local matrix. If each agent affects a shared environment only through a small set of quantities such as load, bandwidth or resource demand, the change in those quantities may suffice to evaluate a finite interaction exactly. DUG will compare exact interfaces, sparse and low-rank operators, learned nonlinear interfaces and direct queries. No low-rank assumption is imposed universally.

## IV. Why spectral stability matters

A map is useful for two reasons: it is smaller than the territory, and it remains accurate long enough to justify making it.

A representation may compress beautifully yet require constant replacement. DUG distinguishes the approximation tail from the spectral gap. The tail measures what was discarded; the gap measures the separation between retained and discarded directions.

<figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 650 242" role="img" aria-labelledby="dug-gap-title dug-gap-desc" style="width:100%;max-width:750px;font-family:inherit">
<title id="dug-gap-title">Equal tails but different spectral gaps</title><desc id="dug-gap-desc">Left singular values 1, .90, .80, .10, .08, .06. Right 1, .50, .11, .10, .08, .06. Retain the first three; gaps .70 and .01.</desc>
<g fill="currentColor" font-size="16"><text x="24" y="22">Well-separated modes</text><text x="344" y="22">Nearly tied modes</text></g>
<g stroke="currentColor" opacity=".4"><path d="M24 37 V181 H290 M344 37 V181 H610"/></g>
<g fill="#477e75"><rect x="39" y="41" width="30" height="140"/><rect x="79" y="55" width="30" height="126"/><rect x="119" y="69" width="30" height="112"/><rect x="359" y="41" width="30" height="140"/><rect x="399" y="111" width="30" height="70"/><rect x="439" y="165.6" width="30" height="15.4"/></g>
<g fill="#9099a1"><rect x="159" y="167" width="30" height="14"/><rect x="199" y="169.8" width="30" height="11.2"/><rect x="239" y="172.6" width="30" height="8.4"/><rect x="479" y="167" width="30" height="14"/><rect x="519" y="169.8" width="30" height="11.2"/><rect x="559" y="172.6" width="30" height="8.4"/></g>
<g stroke="#ad7352" stroke-dasharray="3 3"><path d="M154 35 V185 M474 35 V185"/></g>
<g fill="currentColor" font-size="14"><text x="24" y="205">Tail 0.10 · gap 0.70</text><text x="344" y="205">Tail 0.10 · gap 0.01</text><text x="24" y="226">Three retained modes</text><text x="344" y="226">Three retained modes</text></g></svg>
<figcaption><strong>Plate IV.</strong> Constructed spectra, not measurements. Both rank-three approximations have the same operator-norm truncation error, but very different stability margins.</figcaption>
</figure>

The Davis–Kahan and Wedin perturbation theories make this distinction precise: with suitable spectral separation and sufficiently small perturbations, rotation of the relevant subspaces is bounded by a quantity proportional to perturbation size divided by the gap. The earlier GCL work on spectral alignment has now been recovered at the exact [merged CPS revision](https://github.com/fyremael/CPS/pull/20). Seven pinned core tests passed, as did all ten acceptance gates of the reduced-sweep characterization. The implementation is a useful offline research instrument, not yet an economical distributed certificate: it reads complete matrices and calculates their singular decompositions.

The intended benefit is not simply a smaller representation. It is the ability to retain a shared coordinate system while changing the interaction strengths within it.

$$
H_t\approx U_0 C_t V_0^\top.
$$

The two bases describe comparatively persistent geometry, the small core describes evolving dynamics. The residual is what the representation misses.

A caution: multiplying an operator by a changing positive scalar leaves its singular subspaces unchanged while changing its interaction magnitudes. Alignment alone is not an accuracy certificate. A direct residual bound may be cheaper and stronger than a spectral monitor. Directional coupling bounds, including applicable Tran–Vu results, may help when changes occur primarily inside an already identified subspace rather than mixing it with discarded directions.

A spectral gap is potentially an economic resource because it can extend the useful life of the coordinate system. It is not evidence of actual savings until we know the cost of obtaining a valid perturbation estimate and the remaining accuracy of the representation.

## V. From predictions to assurance

A prediction that a joint action is beneficial is not equivalent to evidence that it is beneficial.

Suppose the two unilateral gains together total 0.30, predicted interference is 0.12 and a defensible maximum prediction error is 0.08. Even in the worst permitted case the collective gain is 0.10.

<figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 650 156" role="img" aria-labelledby="dug-cert-title dug-cert-desc" style="width:100%;max-width:750px;font-family:inherit">
<title id="dug-cert-title">From predicted benefit to a conservative interval</title><desc id="dug-cert-desc">Predicted collective benefit .18 with error plus or minus .08 gives lower .10 and upper .26, entirely above zero.</desc>
<rect x="45" y="30" width="180" height="45" fill="#ad7352" opacity=".10"/><rect x="225" y="30" width="360" height="45" fill="#477e75" opacity=".10"/><path d="M45 75 H585 M225 25 V85" stroke="currentColor" opacity=".5"/>
<path d="M315 52 H459 M315 42 V62 M459 42 V62" stroke="#477e75" stroke-width="4"/><circle cx="387" cy="52" r="6" fill="#477e75"/>
<g fill="currentColor" text-anchor="middle" font-size="13"><text x="225" y="101">0</text><text x="315" y="101">0.10</text><text x="387" y="101">0.18</text><text x="459" y="101">0.26</text><text x="135" y="20">Harmful</text><text x="405" y="20">Beneficial</text><text x="315" y="122">Lower bound</text><text x="459" y="122">Upper bound</text><text x="387" y="146">Predicted gain ± 0.08</text></g></svg>
<figcaption><strong>Plate V.</strong> Conditional assurance for the illustrative example. The entire interval lies above zero. If a valid interval straddles zero, the evidence does not establish improvement; refine the estimate or defer the action.</figcaption>
</figure>

| Combined benefit | Predicted interference | Maximum error | Lower bound | Decision under supplied assumptions |
| ---: | ---: | ---: | ---: | --- |
| .30 | .12 | .08 | .10 | Admit |
| .30 | .12 | .20 | -.02 | Refine or defer |
| .10 | .12 | .03 | -.05 | Refine or defer |

The guarantee is only as reliable as its premises. For twice continuously differentiable objectives on the rectangle of disjoint block updates, the finite interaction is the double integral of the mixed Hessian. If a fixed approximate matrix has a uniform residual bound $\rho$ in operator norm throughout that rectangle,

$$
|R-u^\top\widehat H v|\leq \rho\|u\|_2\|v\|_2.
$$

The argument is elementary: apply the fundamental theorem of calculus twice and use the operator-norm inequality under the integral. It identifies a concrete quantity we must bound. It does not establish that obtaining the bound is economical.

A further obstruction is identification. If we have never probed a particular direction, an interaction supported entirely in that direction may be invisible even when it has rank one. A compact representation is not necessarily learnable. Unexplored directions, uncertainty, stale information and higher-order effects must be accounted for.

DUG will distinguish deterministic certificates (valid everywhere in a stated region), probabilistic certificates (with explicit failure probabilities), and empirically calibrated estimates (limited to their tested population and assumptions). None is automatically a moral or safety guarantee.

## VI. The economics of coordination

An economical protocol is not merely one that sends a short message. It must account for the cost of obtaining the representation, sharing it, maintaining it and applying it.

Use the example from Section III. Suppose basis distribution costs one MiB, full-action messages cost 32 KiB per decision, and compact signatures cost 256 bytes per decision. Ignoring core refresh and all other expenses, the compressed protocol first becomes cheaper at 33 decisions.

<figure>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 650 226" role="img" aria-labelledby="dug-cost-title dug-cost-desc" style="width:100%;max-width:750px;font-family:inherit">
<title id="dug-cost-title">Illustrative amortized communication</title><desc id="dug-cost-desc">Over 128 decisions, full exchange grows linearly to 4 MiB; compact exchange starts at 1 MiB and reaches 1.03125 MiB. Curves intersect between decisions 32 and 33.</desc>
<path d="M72 12 V183 H602" stroke="currentColor" fill="none" opacity=".5"/><g stroke="currentColor" opacity=".12"><path d="M72 140.25 H602 M72 97.5 H602 M72 54.75 H602 M72 12 H602"/></g>
<path d="M72 183 L602 12" stroke="#9099a1" stroke-width="3" fill="none"/><path d="M72 140.25 L602 138.914" stroke="#477e75" stroke-width="3" fill="none"/><circle cx="205.54" cy="139.91" r="5" fill="#ad7352"/><path d="M205.54 145 V183" stroke="#ad7352" stroke-dasharray="3 3"/>
<g fill="currentColor" font-size="13"><text x="64" y="187" text-anchor="end">0</text><text x="64" y="144" text-anchor="end">1</text><text x="64" y="101" text-anchor="end">2</text><text x="64" y="58" text-anchor="end">3</text><text x="64" y="16" text-anchor="end">4</text><text x="72" y="201">0</text><text x="205.54" y="201" text-anchor="middle">33</text><text x="602" y="201" text-anchor="end">128</text><text x="337" y="221" text-anchor="middle">Decisions</text><text x="16" y="98" transform="rotate(-90 16 98)" text-anchor="middle">MiB exchanged</text><text x="405" y="52">Full exchange</text><text x="405" y="131">Compact exchange</text></g></svg>
<figcaption><strong>Plate VI.</strong> Arithmetic comparison under explicit illustrative assumptions; not measured results. Acquisition probes, core refresh, computation, synchronization and transport overhead are excluded. The labelled integer is the first cheaper decision count.</figcaption>
</figure>

The actual break-even may be much later or never occur. A direct scalar interaction query might be cheaper than learning a reusable representation. The experiments must compare strong alternatives at equivalent decision quality, coverage and risk. Measure bytes, probes, memory, computation, latency, synchronization and energy separately before choosing a combined economic metric.

## VII. Strategic relevance to Grand Challenge Labs

| Programme | Possible contribution |
| --- | --- |
| AETHER | A coordination substrate for exchanging and validating interaction signatures |
| EXACT | Executable counterfactual models to evaluate proposed joint actions |
| nGPT / RUNT | Intrinsic geometry and normalized state transformations |
| MODULUS | Composition of asynchronous local flows |
| COEXIST | Coordination among agents retaining distinct objectives |
| HCQG | The study of persistent relationships, patterns and processes |

The implications, if substantiated, could extend to distributed AI infrastructure, robotics, industrial control and resource allocation. No commercial advantage is yet demonstrated.

COEXIST poses a distinct question: can agents with differing objectives cultivate one another's agency? A common mathematical interface may allow coordination without identical internal representations or compulsory consensus over objectives. Compression and payoff optimization do not by themselves guarantee privacy, consent, meaningful freedom or moral standing.

The initiating [Update-Equivalence paper by Sokota et al.](https://arxiv.org/abs/2304.13138) motivates local policy refinement; it does not establish the proposed communication economics. WP00 initially acquired and checksummed fourteen versioned research PDFs and replayed the recovered CPS implementation; the expanded investigation substantially broadens this intake. The [WP00 source and evidence docket](https://github.com/grandchallenge/MATH-PROGRAMME/issues/3969) distinguishes imported mathematics, bounded regression evidence and open research claims. Original classical paper byte identities and deeper source concordance remain outstanding.

### What we inherit from earlier research

The expanded WP00 investigation changes how we should understand DUG. A local action's consequences can be decomposed into individual and collective contributions using established mathematics, including [anchored decomposition](https://doi.org/10.1090/S0025-5718-09-02319-9). Black-box optimization already uses differences of function evaluations to detect coupling. Federated learning already learns and communicates compressed curvature information; [SHED](https://arxiv.org/abs/2202.05800) even shares Hessian eigenvectors incrementally. Control engineers already use [assume-guarantee contracts](https://arxiv.org/abs/2208.01701) to infer system-level guarantees from local obligations. Information theorists study how to communicate the information needed to evaluate a function rather than reproduce its inputs.

These are not incidental analogies. They are mechanisms that DUG should inherit or compete against. The more precise question is whether an independently proposed action can carry an economical, decision-relevant description of its consequences that remains reliable as the surrounding system changes. In a particular environment, the correct answer might simply be an existing interface, an exact scalar query, a sequential update scheme or no coordination at all.

The expanded acquisition has recorded 49 PDF identities covering 48 distinct works. The [WP00 research docket](https://github.com/grandchallenge/MATH-PROGRAMME/issues/3969) tracks comparative extraction of the closest existing results. The source inventory is not a proof audit or a determination of novelty. The next mathematical phase will follow that comparison rather than presume the problem is new.

### From compressed interactions to sufficient decisions

The deeper source investigation has revealed a distinction that changes the way we approach coordination. An interaction can be complex while the decision based upon it is simple. Conversely, a simple interaction can demand precise communication.

Consider two extreme examples. A publicly known full-rank matrix may assign positive interaction to every admissible pair of actions. If only the sign is consequential, no private input-dependent message is needed: the shared model already settles the decision. Now consider an agent holding an eight-bit number and another agent holding a private threshold. The decision is whether the number meets that threshold. The underlying interaction may be scalar, yet a deterministic one-way fixed-length code must distinguish all 256 possible numbers if it must answer every threshold exactly.

There is another option. The first agent sends the most significant bit, then the next, and so on. The receiving agent stops the exchange as soon as the answer is known. For independent uniform eight-bit inputs, this protocol takes on average 1.9921875 forward bits. With one stop/continue bit returned for every bit received, the total is 3.984375 bits on average, against eight fixed-length one-way bits. Its worst case is sixteen bits. These are exact finite results for a deliberately constructed example; they omit framing, setup and latency and are not measurements of a real agent system.

The [WP00 research record](https://github.com/grandchallenge/MATH-PROGRAMME/issues/3969) preserves an exact Python fixture across 87,380 threshold input pairs and tests the elementary refinement mechanism. Classical functional coding and comparison protocols already provide foundations for these observations.

**The proposed research thread: Certified Relational Interfaces.** Seek the least costly evidence sufficient to establish a decision, not the most compressed numerical description irrespective of its use. When all states consistent with the available evidence are safe and beneficial under the declared objective and constraints, act. When their consequences differ in ways that matter, refine the evidence or defer. A model that is wrong outside the admitted domain must not be treated as a certificate inside it without a justified bound.

### Persistence of decisions, not just coordinates

Our spectral work can bound how much a relational coordinate system changes. But the more direct question is whether that change can reverse a consequential decision.

An action with certified benefit 0.20 and possible error 0.05 remains beneficial despite that error. Another action with benefit 0.01 and the same error does not. Identical approximation quality can therefore warrant different levels of communication. We can exploit a large margin without refining an already sufficient approximation. This is an important reason to compare spectral monitoring against simpler direct error bounds and task-oriented communication.

Today's decision is also not the whole story. Imagine three states of a shared service: two are presently safe, the third unsafe. If a particular transformation leaves one safe state unchanged but sends the other to the unsafe state, grouping the two safe states together is adequate for the current observation but fails for the subsequent action. The representation must preserve distinctions relevant to the intended continuation.

This is the connection to established automata minimization and [approximate simulation and bisimulation](https://doi.org/10.1109/TAC.2007.895849). Girard and Pappas establish compositional approximation bounds under a specified synchronous composition rule. That antecedent helps us articulate a stronger DUG objective: acquire and maintain reliable information about the distinctions that matter for a specified horizon of transformations, under explicit constraints on observation, uncertainty, communication and total cost. There is no claim that these distinctions can always be learned cheaply.

The literature intake now includes 52 PDF identities representing 51 distinct works. It is an expanding, auditable source base rather than a novelty verdict. The first substantive source comparison has located exact theorem statements from federated Hessian learning, event-triggered optimization, multi-agent trust regions, graph entropy, invariant confluence and control-contract synthesis. The remaining source-concordance obligations are still open.

### A first encounter with a standardized engineering model

We have now examined the actual IEEE 14-bus data from the [PGLib-OPF benchmark](https://github.com/power-grid-lib/pglib-opf/blob/dc6be4b2f85ca0e776952ec22cbd4c22396ea5a3/pglib_opf_case14_ieee.m). Two hypothetical agents hold private integer demand increments at different buses. Using a restricted, exact rational DC active-power model, a receiver must decide whether their combined values respect specified line and slack-generation bounds. This is an exploratory experiment on standardized network data with constructed inputs, not a live grid, AC power-flow or operational safety result.

Every one of 16,384 input pairs was checked at each scenario horizon. Sending all seven bits of a private value solves the problem. Alternatively, the receiver can use public network inequalities to determine whether all values consistent with a partially disclosed binary prefix lead to the same decision. If so, it stops asking for more information. This interval computation does not require the exhaustive evaluation table used to check its answers.

| Required decision vector | Distinct private-state classes | Mean adaptive payload, both directions |
| --- | ---: | ---: |
| Current condition | 112 | 4.37 bits |
| Three upward-load scenarios | 112 | 4.82 bits |
| Six upward-load scenarios | 112 | 5.23 bits |
| Five signed-load scenarios | 117 | 5.08 bits |
| Thirteen signed-load scenarios | 122 | 5.80 bits |

The seven-bit fixed-length disclosure remains necessary in every case, because more than 64 distinct classes remain. The adaptive method resolves all requested labels exactly, but its worst-case payload is 15 bits. Its average advantage assumes independent uniform private inputs and excludes model setup, message framing, latency and computational cost. In fact a per-message overhead equivalent to one bit, under a separate-message cost model, would erase the payload advantage.

The first upward-only scenario family did not split the current decision classes. A follow-up signed-load family did, demonstrating why the contemplated future transformations matter. These results are not a claim that a horizon of scenarios establishes a viable control policy. They are a precise example of consequential distinctions changing as decision requirements expand.

Our next obligation is considerably harder: discover and certify the relevant inequalities when the interaction model is not already available, and compete against established cost-aware active learning, task-oriented communication and exact query methods. [WP00 research docket](https://github.com/grandchallenge/MATH-PROGRAMME/issues/3969).

## VIII. Research spine, evidence and decision criteria

| Work package | Research obligation |
| --- | --- |
| WP00 | Literature audit and exact source recovery |
| WP01 | Compositional improvement and finite-difference bounds |
| WP02 | Relational compression, identification and impossibility |
| WP03 | Persistent spectral subspaces and maintenance economics |
| WP04 | Uncertainty-aware and asynchronous composition |
| WP05 | Fisher–Rao and hyperspherical geometry |
| WP06 | Public Hanabi/OpenSpiel and PGLib-OPF benchmarks |
| WP07 | Amortized economics and authorized AETHER trace replay |
| WP08 | Heterogeneous agency and COEXIST |
| WP09 | Public explanation, reproducibility and certification |

Composition identity → identification and persistence → error certificate → matched-risk economic comparison. Intrinsic geometry runs in parallel. The Council's proposed targets are tenfold representational compression in two benchmark families, fivefold amortized communication reduction, 99% retained normalized cooperative utility at meaningful coverage and matched risk, and three-seed replay. These are preregistration targets, not attained results; exact coverage, risk and normalization must be fixed before held-out testing.

**Trust boundary.** The collision example, spectrum comparison and payload calculations are exact finite arithmetic. The conditional bound is a real-analysis argument under the stated hypotheses. No Lean proof, independent mathematical certification, benchmark replication or deployment evidence is claimed. Foundation: finite-dimensional Euclidean block spaces and smooth real-valued objectives on update rectangles; other geometries and heterogeneous objectives require separate assumptions. Non-oracle residual estimation, remaining primary-source locking and concordance, identifiability, higher-order interactions, staleness and privacy remain open. The [Council docket](https://github.com/grandchallenge/gcl-standards/issues/129) records the debt and research direction.

## IX. An entrance to the research

Required: elementary arithmetic and probability. Helpful: matrices, singular values and calculus. Deferred: perturbation theory, randomized operator estimation and formal proof. Recompute the friendly and collision examples by hand; then save the following exact Wolfram Language companion as a script and run with wolframscript -file.

```wolfram
j[p_, q_] := p+q-2 p q;
a=1/10; b=19/20;
v={j[a,a],j[b,a],j[a,b],j[b,b]};
g=v[[2]]-v[[1]];
r=v[[4]]-v[[2]]-v[[3]]+v[[1]];
checks={v=={9/50,43/50,43/50,19/200},
 2 g+r==-17/200,r==-289/200,
 2 b-(a+b)-(b+a)+2 a==0,
 Floor[(2*4096*32*4)/(2*4096*4-2*32*4)]+1==33};
If[And@@checks,Print["PASS"],Print["FAIL"];Exit[1]]
```

Expected PASS. This is a finite exact regression fixture; Wolfram execution is not asserted. A separate replay and independent proof review or Lean formalization can check the restricted claims.

Challenge ladder: vary claim probabilities to locate harmful simultaneous updates; replay the fixture; prove the mixed-difference bound under its hypotheses; construct a changing operator with fixed subspaces and changing coefficients; then investigate refresh strategies under spectral crossings. Each step produces a checkable example or proof obligation, not a universal conclusion. The linked paper is a learning source pending audit.

## X. First executable experiment

Freeze controlled operator sequences with equal rank and tail but independently varied gap, rotation and core drift. Compare direct residual, Davis–Kahan/Wedin and applicable directional coupling refresh against full refactorization and direct scalar queries. Use the same information-access model, count every probe and transferred byte, and report failures and abstentions alongside cost. Small smoke tests precede substantial governed Colab work. Deliver a replayable matched-risk cost frontier capable of defeating the spectral hypothesis. Follow with real benchmark evidence before operational claims.

If the simplest method wins, publish that result. The purpose of DUG is to discover where the complexity of coordination is genuinely smaller than the complexity of the entities being coordinated.
