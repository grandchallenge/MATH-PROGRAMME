# DUG-WP03 — Partial events and robust directional interaction certificates

Status: exploratory author-derived conditional mathematics and source-grounded numerical discriminator. Parent [WP03 #3992](https://github.com/grandchallenge/MATH-PROGRAMME/issues/3992), [structured transport](WP03_STRUCTURED_TRANSPORT.md). No certification, protected admission, general unknown-operator guarantee or real deployment evidence.

## 1. Conditional mathematics

Reuse exact reference leading SVD H0=U S V^T+R0, P=UU^T,Q=VV^T, ||R0||_2=tau and R0=(I-P)R0(I-Q). Current H=H0+A D B^T+E; known signed D, E=A_Omega diag(z) B_Omega^T with public candidate indices Omega and independently bounded |z_l|<=beta_l. The exact box support function in the bilinear direction is

$$
\sup_{|z_l|\leq\beta_l}|u^\top E v|
=\sum_{l\in\Omega}\beta_l|a_l^\top u|\,|b_l^\top v|.
$$

Proof: triangle inequality and choose signs of coefficients to align all summands; zero terms arbitrary. For additional constraints on z, the expression remains an upper bound but equality may fail. Exact augmentation of the known part plus this error and tau ||(I-P)u|| ||(I-Q)v|| gives a robust interval. The reference residual bound need not be attained jointly with the uncertainty bound, so the entire interval is sufficient, not necessarily tight.

A cheaper alternative uses the existing signatures. Write A0=U^T A, A1=(I-P)A and analogously B0,B1; use subscript Omega for uncertain columns. For any block indices i,j in {0,1}, an upper bound e_ij on the uncertain block norm is the minimum of

$$
\sum_{l\in\Omega}\beta_l\|a_{i,l}\|_2\|b_{j,l}\|_2
\quad\text{and}\quad
\|A_{i,\Omega}\mathrm{diag}(\sqrt{\beta})\|_2
\|B_{j,\Omega}\mathrm{diag}(\sqrt{\beta})\|_2.
$$

The second follows by factoring out sqrt(beta) and a diagonal contraction, with zero beta handled by a zero column. Reduced QR / small factor decompositions can compute these norms. Sum the four block bounds multiplied by the relevant projected-action norms; take the minimum with the analogous full uncertain norm times ||u|| ||v||. Add to the three-block signed known-event bound from structured transport. The core remains C=S+A0 D B0^T. This deterministic exact-real certificate requires correct public support and coefficient envelopes. An exact weight observation transfers one term from Omega to D. Fixed-basis intervals recomputed after a query need not be nested; intersection of valid intervals at the same state is valid. Empty intersection is inconsistent evidence, never an admission.

For unstructured omitted residual Z outside the public dictionary, a valid additional spectral bound rho contributes rho||u||||v|| (or a sharper direction-specific bound). Without such a bound, the deterministic event certificate is not valid for Z. The present experiment does not evaluate unknown support or misspecified envelopes. A direct residual probe of the actual H is an alternative under its own stated oracle model; a finite number of probes does not establish deterministic uniform absence of omitted perturbations. State/version and event completeness are substantive assumptions, not a guarantee conferred by rank.

Given score offset g, certify admit when lower endpoint >=0 and reject when upper endpoint <0. Otherwise query or defer. No hard feasibility, safety or authority predicates are proven here. For a nonlinear finite update add the WP01 remainder and independent hard constraints. Direct scalar escalation in this experiment is exact-real by model, not a real service guarantee.

## 2. Experiment and access model

Reuse PGLib 118/300 source identities from WP03_DISCRIMINATOR.md; all network sensitivities and reference SVD/factor dictionary are supplied and same for each method. Known signed line-weight changes accumulate three per epoch. Hidden residual is a new snapshot within a public candidate window of q=4,16,48 lines, not cumulative missing-event history. Each hidden coefficient independently drawn from {-beta,0,+beta} with probabilities .125,.75,.125; beta=.03,.15,.6. Three seeds 301,302,303, four epochs, two network cases, 216 cells. All 128 action pairs per cell fresh; half biased toward retained subspaces; offsets constructed from reference truth only to produce initial margins [-.05,-.01,.01,.05,.2,-.2,.005,-.005]. The reference truth used to create this test distribution is not claimed free in a real workload. Actual current operator and gains evaluated offline. Constructed objective, no AC/dispatch, field data, independently sampled operational workload or formal floating-point proof.

Compare fixed signed block certificate with budget 0,2,4,8 exact weight queries (cap at q), importance order by public ||a_l||||b_l|| versus seeded random order. Exact weight replies and public support/box are assumed available, not learned. Additional factor-signature box certificate and post-hoc selective cascade (box refinement only for ambiguous fixed decisions). Full weight query and combined interval comparator added after initial results; all use identical inputs, preserved versions show the exploratory design changes. Full query policy has no claim of optimality. Direct randomized residual comparator uses H V and H G for rank eight and 16 Gaussian probes. First cross-block norm and core computed from HV; estimate other two omitted blocks by Gaussian upper bounds on U^T H(I-Q) and (I-P)H(I-Q), using shared HG and HV. The exact-real Gaussian argument from initial WP03, with 432 events and union failure budget .01, yields threshold .6953991741136505. Matrices are fixed before their probes; no independence of norm estimates required. Hybrid combines eight importance queries and probe intervals by intersection. Numerical comparisons use tolerance 1e-10; no interval arithmetic, anytime guarantee or statistical claim based on repeated correlated proposals. No observed incorrect decisions or bound violations; 432/432 oracle norm checks pass.

Logical FP64 payload: shared r signatures and two complement norms (144 bytes/action pair); extra factor signatures 16 bytes per selected dictionary factor, charged only for ambiguous cases in cascade. Weight request index plus 8-byte reply (9/10 bytes per query), matvec full input and output (8(m+n) bytes), exact scalar fallback full private action vectors plus one reply (8(m+n+1) bytes), same oracle for direct baseline. Public event/specified support/box payload 15,228 bytes separately for all methods; actual recipients, model/dictionary distribution, initial acquisition, authentication, framing, timing, extra signature request identifiers, computation, cache/storage and decision labels excluded. Offset and unit norms supplied. These are **not interchangeable oracle costs**; a service with co-located vectors or cheap direct scalar evaluation changes the comparison. No measured latency or end-to-end advantage. After exact scalar fallback each policy resolves every case by construction under the model; the table compares modeled logical payload at that matched final resolution. All-direct baseline can be much cheaper when its action vectors are already available; see cost sensitivity below. No free claim of privacy.

## 3. Results

| Method | Resolved before exact fallback | Fallbacks | Modeled payload with fallback (bytes) | Weight queries | Matvecs |
| --- | ---: | ---: | ---: | ---: | ---: |
| Fixed, no queries | 15560 | 12088 | 22854384 | 0 | 0 |
| Fixed, random 8 | 16856 | 10792 | 21038944 | 1440 | 0 |
| Fixed, targeted 2 | 18026 | 9622 | 19086232 | 432 | 0 |
| Fixed, targeted 4 | 18719 | 8929 | 18085248 | 864 | 0 |
| Fixed, targeted 8 | 19307 | 8341 | 17269200 | 1440 | 0 |
| Fixed, all weights | 20481 | 7167 | 15922960 | 4896 | 0 |
| Exact box, all weights | 20681 | 6967 | 21327856 | 4896 | 0 |
| Selective cascade, all weights | 20681 | 6967 | 17153424 | 4896 | 0 |
| Direct randomized residual | 14720 | 12928 | 34707952 | 0 | 5184 |
| Hybrid targeted 8 + probes | 19695 | 7953 | 25502896 | 1440 | 5184 |
| All-direct scalar queries | 27648 (via exact query) | 27648 exact queries | 46227456 | 0 | 0 |

There are 13,822 truly beneficial proposals. Both positive and negative decisions count as resolved. Full query uses 3,456 more weight observations than targeted eight and avoids 1,174 exact fallbacks. Under the modeled raw-vector fallback payload this saves 1,379,072 fallback bytes. If every additional weight observation has equal effective cost, and other payload costs unchanged, full query wins over targeted eight up to roughly 399 byte-equivalents per additional weight observation (1,379,072 / 3,456). This is a sensitivity computation, not observed service cost. With uniform hypothetical exact scalar query cost f, the crossover is 1174 f / 3456, ignoring other unchanged costs. For full fixed basis versus all-direct, fixed signatures and weight observations cost 4,027,824 bytes before fallback. Full query wins when f > 4,027,824 / 20,481, about 197 byte-equivalents per exact query; if the direct oracle already holds both action vectors and returns just an eight-byte scalar, the direct baseline wins. These cost conditions are model-specific.

Full query + cascade resolves 200 extra cases before fallback at larger modeled total payload than fixed all query. Selective factor signatures do improve over unconditional box augmentation, not over the best fixed certificate here. With cheap weight observations, partial observability of a small public event dictionary is not itself a hard acquisition problem. Do not replace that cheap direct interface with spectral machinery. Remaining ambiguity includes reference tail, conservative block norms and actual margins; not all ambiguous cases are harmful. Best tested modeled payload is fixed all-query plus exact fallback; about 2.90 times less than all-direct raw-vector payload under stated assumptions, not a universal reduction or preregistered real benchmark win.

## 4. Replay and provenance

Use Python 3, NumPy 1.26.4, SciPy 1.15.3, OPENBLAS_NUM_THREADS=1. Import model/norm from spectral_discriminator.py and smallnorm from structured_transport.py. Replay command:

```bash
OPENBLAS_NUM_THREADS=1 python3 partial_events.py /path/to/pinned/cases > report.json
gzip -dc evidence/partial_events.json.gz | sha256sum
sha256sum report.json
```

Initial run f2f502eaa9a04464b4aac19f9ec09f8f, added full query and hybrid 3e57e0af5edb4199b2fe3ff6fd4c2d27, added cascade fd16308179bf4018ac3fa3bb1d5ef274. Preserve code and lossless gzip reports for all three versions. SHA-256 uncompressed: v1 69f224422a45afaa3fc7d70eef27533d8eff6ff0fd980f21ba2a9e4a72eda006; v2 4998625d20d83a1b27fd0e93731cf80b302ce5b9a615ec6248e1741552403630; final fa3b57b8289f03cc5b99b1ee3737c26d4982a345233a8f28fce9dc59d4af4579. Final script ad80ee2d8cd5ba468c2f7ec2b45ce3534bbfa75e2105b59675a105a97f329f3f. Full summary in evidence/partial_summary.json. Exact-head replay pending at authoring. No independent execution attestation.

## 5. Research disposition

Known public factor dictionary with bounded missing weights: preserve reference coordinates and obtain inexpensive native coefficients before probing or transporting the operator. Maintain uncertain-block bounds and selective exact queries; compare total costs, not compression ratios. This is conditional evidence against routine spectral transport and arbitrary probe expenditure in this model. It does not answer the original harder hypothesis where the relevant relational dictionary is unknown or cannot be shared cheaply. Next discriminator should bound unidentified residual directions, with matched-access dictionary acquisition versus operator queries, support/model mismatch and reference refresh triggered by decision margins; use the existing geometry, avoid a general acquisition theory detour. WP01 proof adjudication, WP03 source-specific directional perturbation comparison, actual end-to-end costs, and protected admission remain outstanding.

