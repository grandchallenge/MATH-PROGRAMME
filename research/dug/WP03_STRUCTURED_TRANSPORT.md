# DUG-WP03 — Structured perturbations, persistent coordinates and signed leakage

Status: exploratory source-grounded discriminator, not protected admission, independent mathematical certification or a real operational benchmark. Parent [WP03 #3992](https://github.com/grandchallenge/MATH-PROGRAMME/issues/3992), [initial discriminator](WP03_DISCRIMINATOR.md). This extends the geometry-first programme without reopening WP00.

## 1. A structured certificate

Let H0 have a leading rank-r singular representation U S V^T, with orthogonal projectors P,Q and residual R0. Its spectral tail is tau. In particular R0=(I-P)R0(I-Q). Assume a known, complete, versioned event model E=A D B^T, where D is a real diagonal matrix of accumulated signed weights and A,B are public factors. Let A0=U^T A, B0=V^T B, A1=(I-P)A, B1=(I-Q)B. The exact current core is C=S+A0 D B0^T. For proposed actions u,v, write u0=U^T u, v0=V^T v, u1=(I-P)u, v1=(I-Q)v. Expanding H=H0+E gives

$$
\begin{aligned}
|u^\top H v-u_0^\top C v_0|
\leq{}&
\|A_1 D B_0^\top\|_2\|u_1\|_2\|v_0\|_2\\
&+\|A_0 D B_1^\top\|_2\|u_0\|_2\|v_1\|_2\\
&+(\tau+\|A_1 D B_1^\top\|_2)\|u_1\|_2\|v_1\|_2.
\end{aligned}
$$

Proof: use the two-sided support of the reference residual and the three omitted blocks of the event correction. Apply Cauchy–Schwarz separately. The signed matrix products retain cancellation; bounding their norms by the sums of norms of individual outer products gives a weaker triangle certificate. For any factors F,G, reduced QR gives F=Q_F R_F and G=Q_G R_G, with orthonormal columns in Q_F,Q_G. Thus the spectral norm of F G^T equals that of R_F R_G^T. With q active event factors, the small matrix has dimensions at most q by q (and may be smaller). This is elementary factor algebra, not a new perturbation theorem. For complete event streams no fresh current full-operator observation is needed. Reference acquisition, public factor storage and authenticated event completeness are required.

A second option is exact augmentation: Hhat=U S V^T+E. It has rank at most r+q, and exact error is R0, independently of the sizes of the event weights. The directional bound is tau ||u1|| ||v1||. A third option transports the basis: use the small factor SVD to truncate Hhat to rank k, with left/right bases W,Z and discarded singular value delta. Its error relative to H is bounded by

$$
\tau\|(I-P)u\|_2\|(I-Q)v\|_2+
\delta\|(I-WW^\top)u\|_2\|(I-ZZ^\top)v\|_2.
$$

This uses the two-sided support of both tails. There is no cumulative truncation debt because the exact signed event dictionary is retained and the approximation is reconstructed from it, not recursively truncated. Keeping the dictionary is a resource cost. For finite nonlinear interactions add the WP01 rectangle remainder and any uncertainty in events, core and signatures. A missing, uncertain or stale event is not silently treated as zero.

## 2. Experimental contract and replay

Reuse the source-pinned PGLib 118/300 quadratic sensitivities and reference normalization from the initial discriminator. Import its model() and norm() from spectral_discriminator.py. Three seeds, three constructed event paths, 25 epochs (initial plus 24 updates), 128 fixed unit-vector pairs per path, half near the reference retained spaces. Rank eight reference. Each event changes one line weight by plus/minus .15; six repeated lines, six lines with alternating six-step signs, or expanding distinct-line support. Signed integer tick counts ensure exact event cancellation in the ledger; numerical matrices use float64. All methods see the same complete event stream. Fixed score offset is constructed once from the reference true interaction to give margins -.05,.01,.05,.2; current scores are not method-dependent. The offline evaluator computes the full current matrix; the dense direct comparator is allowed to compute its three exact residual norms numerically from the same supplied model. No AC power-flow, topology outage, learned model, or live load data is tested.

Methods: fixed dense three-block norm comparator; fixed bases with triangle event bounds; fixed bases with signed small-factor norms; exact event augmentation; rank 8/12/16 transported bases via QR and small SVD. Maximum factor decomposition dimension 32. Compare sufficient admission at zero margin on the same score. For every proposal verify absolute interaction error within the bound to 1e-10 numerical tolerance and zero observed false admissions. These are exact-real conditional identities evaluated numerically, not rigorous floating-point intervals. No per-method runtime or wall-clock network claim.

Initial successful run dffe263d86b94dba87e20f6b9bff6e52. Refined signed-factor comparison b99ca655bcc5423dbf8ed53b36de5cc8; payload accounting 20f23a85b2594faea175ecd15fa26eee. Earlier oversized command rejected before execution; staged in two pieces without dropping code. Preserve first successful version and full reports, compressed losslessly. Source and uncompressed report SHA-256: v1 d7d23bfccbda1c803ca53aa6f3b82f2fd7f9d411e3c2442a6ddb7f3d54063f5c / 96b86731af2b401a83925c22cbbb7c192440aede99c091b65897cbe5f8a4a1f6; refined 5bb51726dc6139f8f373cc6b346f15e2b83ebea8522ad5d9f210abb6518bf7b0 / d6dad38127215a9bd51bf9952a4d20aa1d984e4b783cb0604f5619bbc45884c1.

```bash
OPENBLAS_NUM_THREADS=1 python3 structured_transport.py /path/to/pinned/cases > result.json
python3 structured_transport_costs.py result.json
gzip -dc evidence/structured_transport.json.gz | sha256sum
```

## 3. Results and resource accounting

450 cells, 57,600 proposal-epochs, 43,125 truly beneficial; zero observed false admissions and zero observed bound violations across all methods. Initial 1,440 admissions across 18 paths, same for all methods. Continuous admission counts require the proposal to pass every epoch; this is not a measured physical lifetime or proof of necessity of refresh.

| Method | Admitted | Continuous admissions | Cached signature + event bytes (replicated model) | Cached payload with central basis distribution |
| --- | ---: | ---: | ---: | ---: |
| Fixed dense | 35,847 | 1,424 | 335,880 | 335,880 |
| Fixed event triangle | 34,815 | 1,322 | 335,880 | 335,880 |
| Fixed signed | 35,825 | 1,420 | 335,880 | 335,880 |
| Exact augmentation | 35,918 | 1,433 | 778,248 | 778,248 |
| Transport rank 8 | 35,917 | 1,433 | 8,335,368 | 14,113,800 |
| Transport rank 12 | 35,917 | 1,433 | 11,333,640 | 19,559,880 |
| Transport rank 16 | 35,918 | 1,433 | 12,820,488 | 22,260,600 |

All methods use the same 4,104 event bytes (one FP64 weight and minimally sized byte-aligned line index per update). Count two FP64 signatures and complement-norm scalars; unit action norms are supplied. Fixed signatures cached once per path; exact augmentation caches newly relevant public line projections, even if removed/reintroduced. Transport counts fresh projected coordinates and current complement norms each epoch, caches reference complement norms, and under central distribution also charges current left/right bases and singular values. No additional initial basis distribution counted; even initial recomputation assumes agreed reference orientation. Replicated reconstruction avoids basis transmissions only if model/version/arithmetic/basis conventions agree, at extra local work. Dense comparator norm publication not separately charged; supplied shared model permits local recomputation. No framing, synchronization, output/offset messages, public dictionary setup, cache memory, core construction or per-method computation cost included. Event count is logical payload, not multiplied by recipients. Full raw-vector disclosure with caching costs 3,833,856 bytes before common events; it resolves all beneficial decisions under the supplied model, so payload comparisons to it are not coverage-matched efficiency claims. Fresh-input scenario also recorded: fixed signed 8,298,504 bytes, exact augmentation 14,454,792, central rank-8 transport 14,998,536. These count each proposal anew while retaining event information, and do not characterize an actual deployed workload.

Fixed signed recovers 35,825/35,847 dense-comparator admissions (99.94% by count; not a subset claim), with 22 fewer aggregate admissions, and transport rank eight gains only 92 additional admissions at substantially more modeled traffic. Fixed signed improves on triangle by 1,010 admissions, and continuous admissions from 1,322 to 1,420. Transport is a viable refinement for difficult proposals, not justified as default in these paths. No global spectral gap was required. This is a useful negative result for unconditional basis refresh and a positive result for model-native signed geometry.

## 4. Research decision

Retain fixed coordinates and a versioned signed correction core as the default in the known structured-event regime. Escalate ambiguous proposals to exact augmentation or direct interaction queries; do not refresh all bases merely because the operator drifts. Next test a bounded partially observed event model: quantify known dictionary acquisition and uncertainty on omitted/incorrect event weights, calibrate valid directional residual certificates against direct probes, and test independent changing proposals and escalation at matched coverage. Compare replicated model cost, setup, query and cache costs. Only revisit Tran–Vu if its structured information is genuinely cheaper or improves coverage or lifetime beyond this stronger direct comparator. Preserve non-admission, the small conditional scope and the unresolved unknown-coupling hypothesis. No new certification or general economy claim.

