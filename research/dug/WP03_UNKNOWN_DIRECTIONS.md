# DUG-WP03 — Discovery of unidentified relational directions

Status: exploratory author-derived conditional mathematics and numerical evidence. Parent [WP03 #3992](https://github.com/grandchallenge/MATH-PROGRAMME/issues/3992), [partial events](WP03_PARTIAL_EVENTS.md). Not an independent certification, protected admission, deployment benchmark or novelty finding. Scientific question: can consequential changes outside the supplied relational dictionary be discovered without full reconstruction?

## 1. Innovation isolation and assurance

Let H=H0+E+Z at one fixed version, with known E and unknown Z. Distinguish two access models. In the compact-center model only M=U S V^T+E is supplied, where U,S,V are a leading rank-r reference SVD. The queried residual R=H-M contains both the unchanged reference tail and new Z. In the exact-reference model the query service can also evaluate H0 g and H0^T h; subtract those and E to obtain Z g and Z^T h. Exact reference evaluation is a substantive access, storage and computation requirement. It must not be assumed free or confused with access to the compact center alone.

For a fixed real m-by-n matrix Z of rank s, draw a standard Gaussian n-by-k matrix G, k>=s. Then ZG has range equal to range Z with probability one in exact arithmetic. Proof: a thin SVD Z=L Sigma R^T yields R^T G a standard s-by-k Gaussian matrix, of full row rank almost surely. If W is an orthonormal basis of the observed range, F=Z^T W, then W F^T=W W^T Z=Z. Forward and adjoint observations number k+s, without observing the full matrix. Rank choice by numerical threshold is not a proof of low rank. This is established randomized range finding, not a new recovery theorem; see Halko, Martinsson and Tropp (2011), DOI 10.1137/090771806, arXiv:0909.4061v2, algorithm 4.1 and a posteriori estimation; Martinsson and Tropp (2020), DOI 10.1017/S0962492920000021, section 12.

For any constructed W with orthonormal columns and F=Z^T W, let D=Z-WF^T. Independently draw l Gaussian probes g_j after fixing W. For a top right singular vector v of D, ||Dg_j|| >= ||D|| |v^T g_j|. Consequently the upper bound rho=max_j ||Dg_j||/c, with c=Phi^{-1}((1+delta^{1/l})/2), has failure probability at most delta for fixed D. Handle D=0 trivially. Since W^T D=0,

$$
|u^\top Dv|\leq \rho\|(I-WW^\top)u\|_2\|v\|_2.
$$

If H0 is represented by its rank-r leading SVD, its separate reference tail contributes

$$
\tau\|(I-UU^\top)u\|_2\|(I-VV^\top)v\|_2.
$$

Add these two bounds in the exact-reference model. Do not add the reference tail twice when fitting R=H-M directly. The bounds are conditional on frozen operator version and accurate queried observations; numerical arithmetic, reference mismatch, noisy observations, adaptive stopping and between-version drift require further error terms or calibrated confidence allocation. For finite nonlinear interactions, also include the WP01 rectangle and higher-order remainder; a scalar interaction decision is not independent hard feasibility.

### Deterministic information obstruction

For a deterministic adaptive algorithm with forward queries Zg_i and adjoint queries Z^T h_j, follow its all-zero transcript. If the forward inputs span a proper subspace of the right space and adjoint inputs span a proper subspace of the left space, choose nonzero b and a orthogonal to those respective spans. Then the nonzero rank-one operator Z=a b^T gives exactly the same transcript, inductively including the adaptive query choices. Its action on u=a,v=b is nonzero and can have arbitrarily large magnitude by scaling. Therefore deterministic uniform detection of every unseen rank-one change is impossible under these incomplete spans without further assumptions. For a prescribed action pair whose two projections into the unseen complements are both nonzero, the indistinguishable operator can be chosen to change that decision. This is not a lower bound for randomized probing of a fixed independent operator, nor for cases where the action itself lies in an already interrogated span. It prevents interpreting empirical probe success as a universal deterministic guarantee.

## 2. Executed experiment

Reuse source-pinned PGLib 118/300 DC flow sensitivity operators from WP03_DISCRIMINATOR.md. Reference H0 normalized to unit spectral norm; rank eight; known correction of three line-weight events. Unknown constructed Z: null, rank-one, rank-four (singular magnitudes proportional to 1,.75,.5,.25), or dense Gaussian normalized by spectral norm; amplitudes .05,.25,.8. Low-rank injections have random orthonormal left/right directions in the complements of the original retained spaces. All methods see the same known center and model version. Three seeds, 72 cells, 512 fresh proposed unit action pairs each (36,864 total). Quarter near reference, quarter stress-aligned to the injected candidate directions, remaining half isotropic. Stress construction is evaluator-only, not available to the learner; in null/diffuse cases those candidate directions are arbitrary. Score offsets constructed from known center to set signed initial margins [-.2,-.05,-.01,-.005,.005,.01,.05,.2]. This is a controlled mechanism experiment on standardized network-derived reference matrices, not observed grid innovation or operational decisions.

Offline Frobenius projection onto the span of the original line-weight dictionary uses its Gram pseudoinverse, cutoff 1e-12. Minimum estimated fraction of injected Frobenius norm outside the dictionary is .9841 for rank one, .9842 for rank four, .9705 diffuse. This diagnostic is numerical, not a verified subspace-membership proof. A true zero perturbation needs no such fraction. Current full H and reference truth serve oracle/evaluator only; learned candidate computed using query outputs, not SVD of current truth. Exact-reference arm supplies local reference evaluations to query service as additional access, with full reference storage/evaluation excluded from modeled payload. Dense arrays implement the simulated query service; wall time is not an oracle cost measurement.

Compact-center methods: 8 forward fitting probes, 8 adjoint factor queries, 16 independent forward validation probes. Direct comparator uses 24 forward probes and 8 random adjoint probes, same counts, min of global norm and left/right projected block bounds. Combined method charges extra eight adjoint calls. Exact-reference method: 8 forward probes, SVD of sample matrix and numerical rank selection threshold 1e-10, adjoint calls equal sampled rank, 16 independent validation probes. Direct exact-reference competitor receives same number of forward queries (additional random probes in place of adjoint calls). Full reconstruction comparator receives min(m,n) basis matvecs and computes optimal rank-eight SVD of R with its exact spectral tail (in exact-real model); in implementation dense SVD models this already-paid acquisition. Charge full matrix acquisition, correction distribution, signatures and exact scalar fallback. All-direct comparator transmits full two action vectors and receives one scalar per proposal. Exact query replies assumed available, no measured privacy or latency.

Final experiment allocates union failure budget .01 across 576 norm events (eight per cell). Gaussian samples used to certify fitted patch are independent of its fit, conditional on operator and reference version; proposals may depend on operator, not on validation success. Union bound includes all declared norm events, no claim about future cells. All 576 norm checks pass, zero observed wrong decisions and zero bound violations across methods with numerical tolerance 1e-10. Zero observed violations is not deterministic numerical certification. Direct scalar fallback resolves all remaining cases under the exact-real oracle; final resolution matched only under that assumption.

## 3. Results and scope

| Method | Resolved before fallback | Total modeled payload (bytes) |
| --- | ---: | ---: |
| Compact-center direct probes | 5253 | 63789360 |
| Compact-center learned patch | 7558 | 65443632 |
| Combined compact-center intervals | 8766 | 64495888 |
| Full reconstruction then rank-eight patch | 19469 | 56712672 |
| Exact-reference direct probes | 7199 | 60013152 |
| Exact-reference innovation patch | 18160 | 44070432 |
| All-direct scalar queries | 36864 via exact queries | 61636608 |

The compact-center sketch improves early resolution over its direct counterpart but loses in aggregate modeled payload against both full raw-vector querying and full reconstruction + compressed fallback. Negative result preserved. Exact-reference subtraction changes the outcome: the unchanged reference tail no longer competes with the novel directions in the range finder. Sampled ranks 0,1,4,8 respectively in null/rank-one/rank-four/diffuse modes; this is numerical rank of sample, not proof of true rank for diffuse. Reference patch vs all-direct payload by regime (9,216 proposals each):

| Regime | Reference patch resolved | Reference patch bytes | Full reconstruction patch bytes | All-direct bytes |
| --- | ---: | ---: | ---: | ---: |
| Null | 5759 | 8269152 | 11888808 | 15409152 |
| Rank one | 6096 | 7948192 | 12841848 | 15409152 |
| Rank four | 6305 | 8223008 | 12531096 | 15409152 |
| Diffuse | 0 | 19630080 | 19450920 | 15409152 |

Exact-reference rank-one and rank-four discovery uses 25 and 28 operator observations including independent validation, vs min(m,n)=58 or149 for full reconstruction. Rank-one/rank-four payload roughly 1.94x/1.87x lower than all-direct. Diffuse fails to resolve any proposals under this conservative certificate and should not trigger unconditional patch distribution. Full reconstruction gives stronger early resolution overall, not always cheaper. Exact-reference patch aggregate payload 44.07 MB vs 61.64 MB raw-vector scalar queries, 56.71 MB full reconstruction+patch. No comparison to a co-located direct scalar oracle that already has both action vectors at no marginal vector transfer; that would be cheaper. Acquisition-only full reconstruction across all cells 14,785,056 bytes, which is not an end-to-end comparator without action transfer or signatures.

Payload model: each matvec input+output costs 8(m+n) bytes; initial reference and known event dictionary supplied, known center signatures r+3 per side plus two norm scalars; each learned factor column adds two action signature scalars and one extra complement norm per pair (when nonzero rank), basis/factor distribution costs 8(m+n) per column, exact fallback 8(m+n+1) bytes per unresolved pair. Full reconstruction uses two complement scalars for patch tail. Count logical FP64 bytes, not multicast or actual wire traffic. No initial reference/dictionary/known-event distribution, reference evaluation, computation, rounding, framing, authentication, decision output, offsets, cache memory, synchronization or latency included. Costs from a more efficient direct oracle or factor-delivery scheme can reverse conclusions. Repeated dense acquisition amortization across other workloads not evaluated. This is a post-hoc strengthened comparator experiment, not preregistered held-out confirmation.

## 4. Reproducibility and provenance

Python 3, NumPy 1.26.4, SciPy 1.15.3, OPENBLAS_NUM_THREADS=1. Reuse spectral_discriminator.py and source-pinned cases case118_ieee.m/case300_ieee.m as before.

```bash
OPENBLAS_NUM_THREADS=1 python3 unknown_directions.py /path/to/pinned/cases > report.json
gzip -dc evidence/unknown_directions.json.gz | sha256sum
sha256sum report.json
```

First run (compact-center methods) receipt 9a00aed9d836434283d695a7a0731d82, final strengthened run c7f2f447960a48c1a8f606fe48488ea7. Original source and report preserved under evidence, final script and both lossless reports committed. Final uncompressed report SHA-256 901afaf769150b1b7623fe52bd1af089aa73d23e3910b96761d5e8413d547cba; v1 b81859994897e83a286b28927facada251b1f7c11ccf48b4b88312e84005d24c. Final script cea3211bfd204f6b18f4e78fd214ba98f91fcd925d2823c215cc3b3c5f4de7a2. Summary receipt f7de12d4896e4c68a853470eaf62fe0c. No independent execution attestation. Exact-head replay pending at authoring.

## 5. Disposition

Conditional answer to the scientific question: low-dimensional unexplained change can be acquired without full geometry reconstruction when accurate reference subtraction and two-sided queries are affordable, and independently validated directional error is below the action margins. Neither low-rank current operator, known event dictionary nor global spectral gap is necessary for this restricted mechanism. It fails economically with only the compressed reference in this experiment, and fails for diffuse innovations. The demonstrated rank-finding algorithm is imported, not a novelty claim. The next decisive boundary is reference quality/access economics, noise and drift, and whether cheap independent validation can gate distribution or trigger direct fallback before sunk costs erase the benefit. Test imperfect reference subtraction and independent real-derived changes, not further easy rank-one injection alone. Need a held-out protocol and actual cost accounting before asserting general DUG economic benefit. Protected admission, mathematical adjudication and formal certification remain outstanding.

