# DUG-WP03 — Reference uncertainty and actual compositional improvement

Status: exploratory author-derived mathematical candidate and numerical discriminator, not independent certification, protected admission or operational validation. Parent [WP03 #3992](https://github.com/grandchallenge/MATH-PROGRAMME/issues/3992), [unknown directions](WP03_UNKNOWN_DIRECTIONS.md), [WP01 contracts](https://github.com/grandchallenge/MATH-PROGRAMME/pull/3991). Human Steward direction: keep the end-goal in view. The end-goal is economical, assured composition of independent transformations, not optimal spectral approximation or discovery for its own sake. This tranche tests actual quadratic joint gain, model-derived changes and imperfect reference subtraction; it also strengthens simple local and direct residual comparators.

## 1. Relational innovations from a model rather than arbitrary matrix injection

Let A be a reduced line-by-bus incidence matrix with slack column removed, D the diagonal line susceptance/tap coefficients, B=A^T D A invertible and L=D A B^{-1} the lossless linear flow sensitivity. For a removed line e, let a_e^T be its incidence row, d_e its coefficient, and e_e the corresponding coordinate vector in the line space. Assume the updated reduced B' remains invertible and retain the removed row as zero. The Sherman–Morrison identity gives

$$
L'-L=\frac{d_e}{1-d_e a_e^\top B^{-1}a_e}
(L a_e-e_e)a_e^\top B^{-1}.
$$

Proof: B'=B-d_e a_e a_e^T, and the new left factor is D A-d_e e_e a_e^T. Substitute the rank-one inverse formula and collect terms. Invertibility makes the denominator nonzero. Thus one removal gives a rank-at-most-one flow change. For L'=L+ab^T the Hessian of the quadratic flow penalty changes by

$$
L'^\top L'-L^\top L=L^\top ab^\top+ba^\top L+\|a\|_2^2bb^\top.
$$

Its range lies in span{L^T a,b}; rank at most two. The off-diagonal cross-block Hessian inherits the rank bound. Summing the consecutive changes from q non-islanding removals bounds the final difference rank by 2q. No generic dense reactance modification rank bound follows. This elementary model-specific deduction is not a novel power-system theorem. Linear flow sensitivities do not establish AC feasibility, transient stability, grid safety, or the physical effect of actual outages. If the line identities and model are known cheaply, the explicit update formula is itself a strong direct comparator; hidden-event discovery is unnecessary. In this experiment line identities are evaluator metadata, not supplied to the learner.

## 2. Imperfect reference subtraction: discovery and decision assurance

Let H=H0+Z, shared compact M be an exact rank-r leading SVD of H0, with tail tau and left/right projectors P,Q. The richer local reference evaluator uses Href=H0+Delta with certified ||Delta||_2<=eps. The observed residual is D=H-Href=Z-Delta. Fit W from independent forward Gaussian range probes, obtain F=D^T W by adjoint queries, and define Dhat=W F^T. Independent validation gives rho>=||(I-WW^T)D||_2 at the stated probability, using the Gaussian argument in WP03_UNKNOWN_DIRECTIONS.md. Then the actual interaction error satisfies

$$
\begin{aligned}
|u^\top(H-M-\widehat D)v|
\leq{}&\tau\|(I-P)u\|_2\|(I-Q)v\|_2\\
&+\epsilon\|u\|_2\|v\|_2\\
&+\rho\|(I-WW^\top)u\|_2\|v\|_2.
\end{aligned}
$$

Proof: decompose H-M-Dhat=(H0-M)+Delta+(D-Dhat) and use two-sided support of the reference tail and left-sided support of the fitted residual. Independently valid upper bound rho_actual on ||H-M-Dhat|| gives a second certificate; use the minimum of the two. Compute its validation responses from the same held-out actual H matvecs, subtract known M and fitted patch. This second bound needs no numerical claim that Delta was separated from Z. If the declared eps is not trustworthy, discard the first certificate; the second remains valid under accurate frozen-version actual residual query access. Query noise and floating-point errors require additional accounting. Multiple validation uses are covered by a union bound; no anytime risk claim.

Identifiability is distinct: Weyl gives |sigma_j(D)-sigma_j(Z)|<=eps. If sigma_j(D)>eps then rank(Z)>=j. If Z has rank s and sigma_s(Z)>2eps, all first s singular values of D exceed eps, all later ones are at most eps. This is a statement about exact D singular values, not the sampled matrix. The experiment's sample-rank heuristic counts singular values of DG greater than max(1e-10,eps||G||_2); this does not guarantee recovery of all consequential directions. Even when true innovation is not identifiable, the actual decision residual can remain certifiable. No direction attribution or change detection claim follows from a sound decision interval alone.

## 3. The objective, and a simpler baseline

Use a common state (x,y) and J(x,y)=-one-half ||L_A x+L_B y||_2^2, where the two sets of columns are disjoint and L is scaled by the reference cross-norm. For separately proposed u,v, exact unilateral improvements g,h and cross Hessian H=L_A^T L_B yield

$$
\Delta J=g+h-u^\top Hv.
$$

The final objective is calculated independently from before/after flow vectors and checked against this identity. The evaluator supplies exact local gains and local flow-change norms. Those are substantive access assumptions, not yet a decentralized computation protocol; the proposal generation uses local gradient and self-curvature from the common state, not independent knowledge of the other proposal. Cauchy–Schwarz gives a useful no-geometry baseline:

$$
|u^\top Hv|\leq\|L_Au\|_2\|L_Bv\|_2.
$$

If g+h exceeds this product, composition can be admitted without learning an operator or sharing action directions. This bound is tied to a positive-semidefinite quadratic penalty and is not a generic interaction bound for arbitrary J. If unresolved, use compact interface residual certificate and only then patch signatures; intersect sound score intervals at the same version. Empty intersection is invalid evidence. Retain exact scalar fallback for remaining ambiguity. For a cost advantage, require extra acquisition, distribution and signature costs to be less than the avoided exact-query cost; no rank-only criterion suffices.

## 4. Experiment

Reuse source-pinned PGLib IEEE 118/300 cases and parsing from spectral_discriminator.py. The final executable builds L from network incidence and branch coefficients; verifies nodal-balance identity. Two network cases, seeds 401/402/403 (different from previous fixture), four modes null/single non-islanding removal/triple consecutive non-islanding removals/diffuse independent reactance-coefficient rescaling uniform [.75,1.25]. Removal candidates have nonzero weight and |1-d_e a_e^T B^{-1}a_e|>.1, and the resulting solve/balance is checked. Diffuse means distributed coefficient changes in the model; no operational interpretation. Reference H0 normalized by its cross spectral norm. Rank eight compact interface; reference evaluator mismatch eps=0,.005,.025,.1 times a fixed seeded dense perturbation normalized in spectral norm per topology. Its exact bound is supplied. Topology/proposal/probe cohort fixed across mismatch levels, so repeated levels are paired evaluations, not independent samples. 96 cells, 1,024 test pairs and 128 calibration pairs per cell.

Common x,y sampled as Gaussian vectors. Each agent proposes along negative own block gradient plus isotropic perturbation of relative magnitude .25; move length equals its own exact quadratic directional minimizer times a randomly selected multiplier .5,1,1.6,1.95. All unilateral gains strictly positive (asserted for every case); aggressive steps intentionally stress simultaneous composition. Thus 98,304 test pair evaluations (24,576 distinct pairs across mismatch levels), 25,084 beneficial, 73,220 harmful, 12,288 calibration evaluations. Counts are not real-world failure probabilities. All test labels from exact formula checked against independent before/after objective in float64; no AC or grid safety conclusions.

Methods use shared known compact reference, exact local gains and frozen H snapshot. Compact global residual monitoring uses 24 Gaussian forward matvecs of H-M. Stronger directional monitor uses the same probes for norms of P(H-M) and (I-P)(H-M), min with global norm. Learned patch uses eight forward and up to eight adjoint queries on H-Href, plus 16 held-out forward queries; actual residual validation uses same held-out H probes. Full reconstruction comparator pays min(m,n) basis queries and optimal rank-eight approximation of H-M with exact SVD tail (numerical evaluator models this paid reconstruction). Exact scalar baseline sends raw u,v and returns one scalar. Exact-query fallback for all unresolved cases is accounted using the simulated exact oracle (offline actual labels, no network RPC measured). Final decision resolution is equal by construction under exact-real fallback. Local CS and cascades added after first run, with original source/evidence retained; this is exploratory, not held-out algorithm selection.

Validation: five Gaussian norm events per cell (compact full, projected inside/outside, approximate-reference patch residual, actual interface patch residual). Union failure allocation .01/480, conditional on fixed operators, learned W fixed before J; independence across norm events not required. All oracle norm checks and asserted decision/error comparisons passed. Float64 tolerance 1e-9 for norm checks and 1e-8 for interaction comparisons. No rigorous floating-point interval or independent certification. No uncertainty in local gains modeled.

A pre-distribution gate in first run compares estimated expected future payload for compact monitor and patch using 128 independent representative calibration proposals (conditional on state and fitted/validated candidate). Charge full raw calibration payload plus all fitting observations to every gate decision, including direct fallback. Use Hoeffding lower bound on coverage fraction with simultaneous failure allocation .05/(2*96); compares expected future costs under the same proposal distribution, not a guarantee of realized finite workload cost. Gate does not consult test labels. It chooses patch 53 cells, monitor 42, direct one in final run. Calibration overhead and conservatism make this gate economically inferior here; do not recommend it as deployed default.

## 5. Result at the intended decision boundary

| Method | Early admits | Early rejects | Resolved before fallback | Total modeled payload bytes |
| --- | ---: | ---: | ---: | ---: |
| Local CS only | 24704 | 0 | 24704 | 124795136 |
| Compact global monitor | 18100 | 56272 | 74372 | 53545664 |
| Compact directional monitor | 18144 | 60432 | 78576 | 46769920 |
| Innovation patch | 19937 | 63647 | 83584 | 44463360 |
| Calibration gate | 19971 | 65153 | 85124 | 61553952 |
| Full reconstruction + rank 8 | 21988 | 73100 | 95088 | 54283648 |
| Local then directional monitor | 24816 | 60432 | 85248 | 34113216 |
| Local then monitor then patch | 24893 | 67453 | 92346 | 25881440 |
| All direct | via exact query | via exact query | 0 before query | 164364288 |

All methods: zero observed false decisions or bound violations. Best cascade resolves 93.94% early, admits 99.24% of beneficial cases and rejects 92.12% of harmful cases early, remaining 5,958 exact fallbacks. It uses 6.35x less modeled payload than all-direct raw-vector transfer and 2.10x less than full reconstruction plus compression. Crucial attribution: simple local CS resolves 24,704 of 25,084 beneficial compositions on its own. The largest marginal role for geometry in this stress cohort is early **rejection of harmful compositions**, not invention of beneficial proposals. Local then monitor is the strongest non-patch cascade; patch reduces its payload from 34.11 MB to 25.88 MB (1.32x ratio, 24.1% reduction), resolves 7,098 more decisions. Do not credit the full 6.35x ratio to learned geometry. Both beneficial and harmful decisions count. No abstention counted as a successful final decision.

| Reference mismatch eps | Patch cascade early resolved | Patch cascade payload bytes | Monitor cascade payload bytes |
| --- | ---: | ---: | ---: |
| 0 | 24540 | 4672960 | 8528304 |
| .005 | 24065 | 5167664 | 8528304 |
| .025 | 22345 | 7591808 | 8528304 |
| .1 | 21396 | 8449008 | 8528304 |

Each row has 24,576 test evaluations, shared across mismatch levels. At eps=.1 all sample ranks are zero; the small remaining advantage arises from intersecting direct actual residual validation and the other interval, not learning new directions. At eps=0 single/triple outages have sampled rank 2/6; diffuse sample rank 8 (true numerical rank 54 or117); no-change rank zero. Diffuse topology-derived changes do not defeat this specific cascade as completely as earlier arbitrary diffuse injection, because proposal distribution and objective differ and local/monitor baselines are strong. This is not evidence that diffuse innovation is low rank.

Cost model: FP64 logical payload, raw query 8(m+n+1), matvec 8(m+n), base signature 8(2r+2) (two projections plus full norms; complement norms inferred), patch adds 16k per pair, distribution 8(m+n) per column. Local CS two flow-change norm scalars (16 bytes/pair). In cascades charge base signatures only if local interval unresolved, extra patch signatures only if intersection of local and monitor intervals unresolved; all fitted patch acquisition and distribution paid per cell even if unnecessary, exact fallback only unresolved. All policies exclude common local gains, decision labels, framing/authentication, model/dictionary setup/storage, reference evaluation cost (counts in rows), latency and synchronization; query primitives have distinct access requirements. Co-located cheap scalar oracle or cheap explicit known-line update can reverse the ordering. No actual total cost, wall-clock speed or measured networking result. No real-world data beyond pinned model topology; constructed proposal and event distributions.

## 6. Provenance and disposition

Python 3, NumPy 1.26.4, SciPy 1.15.3, OPENBLAS_NUM_THREADS=1. Use pinned case files as in WP03_DISCRIMINATOR.md. Replay:

```bash
OPENBLAS_NUM_THREADS=1 python3 reference_gate.py /path/to/pinned/cases > report.json
gzip -dc evidence/reference_gate.json.gz | sha256sum
sha256sum report.json
```

Initial run 7c20eaed462a4331ad89d81a11040505; final stronger baselines and cascade 44bf022a1d7447cd8f6f93f55906b5e1; summary 35c2001dd12849908dee0fe746f915f4. Initial source 042b28538ffa68ea546aafe9f3bca67b8c6a710b4d32fe934ec9ba3de6f8b33a, uncompressed report 14d22e42b6c88f57c18ac7a3f1bc4a83da52620c6086a44e6b253decc41f42f1. Final source dcbc598bf0a7fd12db05bdc03121cdc7c1b6ce8833b497bf0f9fb8739eb78d1d, uncompressed report 11251f6270d9093539624925e3c5ec07a12af4a8293430c2c853b9ea967cf446. Preserve both full compressed reports. No independent execution attestation.

The end-goal demands composition beyond a pair of quadratic blocks. Stop treating operator recovery as the research end. Retain discovery as one optional refinement in a hierarchy: local sufficient certificate, shared geometry, learned correction, exact query or defer. WP03 has bounded positive and negative mechanism evidence but no measured economy or independent certification. Next scientific phase should transfer this hierarchy to versioned multi-agent composition under changing state, with WP01 higher-order remainder, actual local observation/gain contracts and hard feasibility, using a frozen held-out nonquadratic cooperative benchmark. Assess joint objective improvement, safe coverage, missed opportunity, all acquisition/refresh and communication costs, and meaningful sequential/centralized comparators. Do not claim global improvement based only on pairwise checks or turn the next phase into another open-ended spectral sweep. WP00/01/03 protected admission remains outstanding; any WP04 research start is bounded and not protected closure.

