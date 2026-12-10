# CSM-G2-WP58 — Transport decision: dilute material bounds and consolidated theorem spine

Internal analytical candidate. Protected starting revision 6d008d8b0d35b49cd39eb7c03093513462eedb66. This is a continuation of WP58, not a new work package. It supplies a direct material result, a precise limitation of that result, and a dependency-ordered guide to the existing proofs. The fixed-A thermodynamic decision remains OPEN.

## 1. Material and observable

Use the periodic square bilayer, even side n >= 8, m=n^2, total physical particle count m, aligned bond weight A >= 1024, actual rate-one heat-bath exchanges on intralayer edges and rungs. Transform the lower physical layer by complement; transformed layers have equal up counts. Their joint unnormalized Gibbs weight is the product of the one-layer weights $w(\sigma)=A^{-\ell(\sigma)}$, where the integer $\ell$ counts disagreeing intralayer bonds. Constant ground-state factors cancel. Let $b_{r,c}=\sqrt{2}\cos(2\pi c/n)/n$, $F=\sum_i b_i(u_i-v_i)$, $Z=F/\sqrt{\mathbb E_\pi F^2}$, $H$ the positive microscopic generator and $L=n^2H$. All expectations use the actual count-conditioned Gibbs law $\pi$. For $z>0$ let $\widehat c(z)=\langle Z,(L+z)^{-1}Z\rangle$ and $D_n(z)=1/\widehat c(z)-z$.

The equilibrium ground configurations have F=0. Thus their enormous equilibrium probability does not imply that they dominate the normalized density correlation. Instead we bound the contribution of rare sectors to its equilibrium squared norm.

## 2. Theorem A: exact one-pair mode and full-generator resolvent bracketing

Let E consist of the configurations with one minority bit in each transformed layer, in either common orientation. Thus each layer has count 1, or each has count m-1. On either sector the two minority positions can move independently by intralayer exchanges at rate 1/2, because moving an isolated defect preserves its alignment energy. On E, F is the signed difference of the two Fourier weights. If we suppress transitions between E and its complement, the resulting positive generator on E has $F|_E$ as an exact eigenfunction with diffusive eigenvalue

$$
d_n^0=n^2(1-\cos(2\pi/n)).
$$

No rung is internal to E: active rungs flip both transformed bits. When the minority positions coincide, annihilation is possible, but F=0 there. At sites with two majority bits a rung creates another minority bit in both layers. Its alignment change is -8+2(a+b), where a,b in {0,1} indicate whether the site neighbors the respective existing minority bit. At most eight sites neighbor at least one existing minority. Thus the total diffusive rate of these creation exits from E is at most

$$
\kappa=n^2(m A^{-8}+8 A^{-4}).
$$

Use $Z_E=Z\mathbf 1_E$, $p=\|Z_E\|^2$, $q=1-p$. Removing only the edges between E and its complement defines a reversible nonnegative operator $L_0\le L$ in quadratic form order. On E, $L_0 Z_E=d_n^0 Z_E$; outside, its resolvent is bounded by 1/z. Inverse operator order gives the full resolvent upper bound. For the lower bound, use the variational formula for $\widehat c(z)$ with a scalar multiple of $Z_E$ as trial. The full Dirichlet energy of $Z_E$ is bounded above by $(d_n^0+\kappa)p$ by detailed balance: each exit to the complement contributes its one-direction equilibrium rate times $Z_E^2$, and the annihilation exits have zero contribution. Optimizing the scalar trial gives

$$
\boxed{
\frac{1-q}{z+d_n^0+\kappa}
\le\widehat c(z)
\le\frac{1-q}{z+d_n^0}+\frac qz.
}
$$

This is a two-sided bound for the FULL physical generator; no assertion that the process stays inside E or is Markovian after reduction. It uses positivity of the full Dirichlet form, not a neglected-exit approximation.

## 3. Theorem B: explicit observable-weighted tail bound

Define, for t=1,2,

$$
s_4(t)=m(t/A)^4,\quad
s_+(t)=2m(t/A)^6+\frac{4m}{3}\frac{(3t/A)^8}{1-3t/A},
\quad s(t)=s_4(t)+s_+(t).
$$

When $s(2)<1$, put

$$
B(t)=\frac{2[s_+(t)+s_4(t)^2/2]}{1-s(t)},
\qquad
Q_*=\frac{2A^8 B(1)B(2)}{m^2}.
$$

We show $q\le Q_*$.

A one-layer spin configuration determines an even edge subgraph of the dual square torus, with at most two preimages per edge set (global complement). Its connected nonempty components are even edge sets. For n>=8, a connected four-edge component is an elementary square (m choices); a six-edge component is the perimeter of a 1-by-2 rectangle (2m choices). To justify the latter, a connected even graph of six edges cannot contain two cycles, since each has length at least four; a simple length-six square-lattice cycle is a rectangle and cannot wind when n>=8. A connected even component with j>=8 edges has an Euler tour; encode it with a fixed deterministic start vertex and tour order. Its first step has at most four choices and each subsequent step at most three, because an edge cannot be immediately retraced. Thus there are at most $4m3^{j-1}$ such components. Summing with fugacity t/A gives s(t) as an upper bound on the single-component weighted sum. Ignoring mutual exclusion and winding consistency only increases the sum over component collections; it is bounded by exp(s(t)).

Let bad be all one-layer states with minority count k>=2. Their components contain either a component of length at least six or at least two distinct elementary squares. Marking such a component or unordered pair and summing the remaining unrestricted collections shows

$$
\sum_{\sigma\ {\rm bad}}(t/A)^{\ell(\sigma)}
\le 2 e^{s(t)}[s_+(t)+s_4(t)^2/2]\le B(t).
$$

The final bound uses $e^s\le(1-s)^{-1}$ for 0<=s<1. This argument may overcount and permits nonphysical collections, always in the upper-bound direction.

For a one-layer state with k<=m/2 minority bits, $k\le\ell^2/8$. Here is an elementary torus argument. If no row or column is full of minority bits, let r,c be their numbers of nonempty rows and columns. Every such row or column contains at least two boundary edges along its direction, so $\ell\ge2(r+c)\ge4\sqrt k$. If a full row and an empty row exist, each column has at least two vertical boundary edges and $\ell\ge2n$; the column version is identical. Otherwise, if a full row exists, all columns are nonempty and there are no empty rows. At least n/2 rows and n/2 columns must be partial because at least m/2 sites are not minority bits. Again $\ell\ge2n$. The remaining full-column case follows by exchanging axes. In these cases $k\le m/2\le\ell^2/8$. For integer $\ell\ge0$, $\ell^4/64\le2^\ell$ (verify 0 through 6, after 6 the ratio of successive fourth powers is at most (7/6)^4<2). It follows that the unnormalized weighted second moment of k over bad states is at most B(2).

The canonical matching of counts means both layers are ground, both are in E, or both are bad. On a bad pair of matched count, $|F|^2\le8 k^2/m$ by the maximum Fourier weight and the identical minority count k. Thus the unnormalized squared observable mass of bad pairs is bounded by $(8/m)B(1)B(2)$. In E the unnormalized squared observable mass is exactly $4mA^{-8}$: for each orientation, the sum of squared differences of all ordered positions is $2m$ by the zero mean and unit Euclidean norm of b. Ground pairs have zero observable mass. Dividing bad mass by the E mass (which is at most the full squared observable mass) proves $q\le Q_*$. No lower bound on the full canonical partition function or susceptibility is needed.

## 4. Corollary: a direct transport decision in a controlled joint limit

When $Q_*<1$, use the response definition of Section 1 and Theorem A. With d=d_n^0 and z>0,

$$
d-\frac{Q_* d(z+d)}{z+Q_*d}
\le D_n(z)\le
d+\frac{\kappa+Q_*(z+d)}{1-Q_*}.
$$

In particular, for fixed $0<z_1<z_2$, the exact WP55 compressed spectral identity implies

$$
0\le D_n(z_2)-D_n(z_1)
\le \frac{\kappa+Q_*(z_2+20)}{1-Q_*}
+\frac{20 Q_*(z_1+20)}{z_1}.
$$

We use $0\le d_n^0\le2\pi^2<20$ to obtain a fully rational upper bound. For each compact finite-positive compressed-rate interval, the kernel in the response difference has a strictly positive minimum there. The same inequality therefore bounds the inverse-energy current mass on that interval.

In the joint limit n->infinity, A->infinity with $n^2 A^{-4}\to0$, we have $s(2)\to0$, $B(t)=O(m A^{-6}+m^2 A^{-8})$ at t=1,2, $Q_*=O((A^{-2}+m A^{-4})^2)\to0$ and $\kappa\to0$. Thus for every fixed z>0,

$$
D_n(z)\longrightarrow 2\pi^2.
$$

The compressed finite-positive-rate current mass vanishes on every compact interval contained in (0,infinity). This is a direct transport decision in a specified joint dilute limit, with microscopic diffusion coefficient 1/2. It does not use a uniform fixed-A susceptibility floor along the joint limit. The normalized density spectral probability of L also tends weakly to the point mass at $2\pi^2$: on the one-point compactification [0,infinity], every subsequential weak limit has Stieltjes transform $(z+2\pi^2)^{-1}$ for all z>0. These transforms, together with the constant, generate a uniformly dense algebra by the resolvent identity and difference quotients, separating points including infinity. Hence the limit is uniquely that point mass. This implies bounded-time uniform equilibrium-norm linear evolution (split the spectral integral into a small neighborhood of $2\pi^2$ and its complement). No Gaussian path law is asserted: the joint limit is exceptionally dilute and the equilibrium fluctuations need not obey the fixed-A static CLT.

**Fixed-A boundary:** at any fixed finite A, $m A^{-4}$ eventually grows without bound, so the observable-tail estimate no longer establishes one-pair dominance. This is not a resolution of WP58's fixed-A thermodynamic limit, and the finite-size bounds cannot be extrapolated to it. Indeed, the previous fixed-A positive fast-current lower bound may shrink with A in the joint limit. There is no contradiction.

## 5. Consolidated theorem sequence and precise open junction

The following ordering is a reading guide and a claim ledger, not a replacement for the proofs or a new certification. All references are to the existing WP57 and WP58 files at the starting revision. Read the main [WP58 technical record](G2_FAST_CURRENT_RENORMALIZATION_20261207.md) in this order:

| Step | Result | Proof source | Scope |
| --- | --- | --- | --- |
| 1 | Uniform susceptibility and fourth-moment bounds for the specified density band | [WP57](G2_CANONICAL_STATIC_MEMORY_20261207.md) | Fixed A>=1024; no global gap |
| 2 | Reversible current compression and inverse-energy spectral mass | WP58 section 1; inherited WP54-55 | Exact finite identity; retained linear band |
| 3 | Reflected defect motif forces nonzero fast mass | WP58 sections 2-5 | Fixed A; strictly positive bound but not useful magnitude |
| 4 | Physical integrated corrector and filtered residual | WP58 sections 6-8, 11 | Growing microscopic window, vanishing diffusive window |
| 5 | Local conservation rigidity; fixed-mode canonical Gaussian CLT and weak nonlinear current exclusion | WP58 sections 9-10 | Fixed-support / fixed smooth tests; not full dual control |
| 6 | Uniform microscopic conditional replacement | WP58 section 11 | Smoothed residual; arbitrary frozen boundary and count; retains strips and block counts |
| 7 | Energy-controlled physical lift | WP58 section 12 | Complete regularized coarse variational comparison; no coarse Markov assumption |
| 8 | Physical slope-response certificate and conditional law preservation | WP58 section 13 | Scalar linear mode; residual convergence sufficient |
| 9 | Direct full-generator dilute-sector bracketing | This note, Theorems A-B | Finite dilute domain, and joint limit A->infinity, n^2/A^4->0 |

The unresolved fixed-A junction is **not** a further representation identity. At a fixed A>=1024, show that the response difference tends to zero for fixed positive probes, or that its limsup is positive. For an actual fixed-A limit, the latter proves survival of finite-positive-rate memory (a positive gap on a subsequence is sufficient for a nonvanishing witness on a compact interval, using the inherited uniform mass bound and the kernel's endpoint decay). The former, together with bounded mass, excludes compact finite-positive-rate mass, but a prescribed microscopic corrector window can still miss diverging intermediate rates, as WP58 section 13 demonstrates. A unique limiting transport coefficient and nonlinear/path closure are separate further obligations.

The practical onset problem is now quantified rather than merely suspected: the one-pair regime can make the full material response appear very close to single-rate diffusion even over very large finite sides. A fixed-A numerical decision needs a controlled many-defect regime, not simply larger dilute samples. The analytical next target is an observable-weighted multidefect replacement with uniform control of contributions beyond the one-pair sector at fixed A; the simple global count truncation here cannot provide it. No additional abstract coarse-graining framework is required.

## 6. Evidence and novelty

This result is an application of elementary contour counting and reversible resolvent order to the actual canonical bilayer. The literature comparison in [SOURCES.md](SOURCES.md) identifies the classical status of nongradient replacement and the missing hypotheses for importing stronger transport results. No originality, independent review or G2 certification is claimed. Exact rational arithmetic verifies the finite-size bound; separate finite physical fixtures must not be interpreted as thermodynamic experiments.


### Exact numerical enclosures at A=1024

The following bounds were evaluated in rational arithmetic. Display values are rounded upward. The response probes are z1=1 and z2=5. These are upper bounds on the actual full-generator response difference, NOT measured rates, and not a growing-size simulation.

| Side n | Upper bound on squared observable mass outside E | Upper bound on response difference |
| ---: | ---: | ---: |
| 8 | 1.903e-9 | 8.469e-7 |
| 64 | 1.912e-9 | 8.803e-7 |
| 256 | 2.051e-9 | 1.390e-6 |
| 1024 | 4.712e-9 | 9.727e-6 |
| 4096 | 1.587e-7 | 1.927e-4 |
| 16384 | 3.125e-5 | 0.01586 |
| 65536 | 0.008377 | 3.761 |

The exact physical oracle enumerates the 64 relative one-pair positions at side 8, computes physical swap and rung rates from alignment changes, checks the Fourier eigenfunction identity as rational shift polynomials and checks the creation-exit bound. The sector probability proof is analytical rather than a finite enumeration of the full Gibbs state space. Existing 17 WP58 regressions and both new tests passed on candidate 40c748acebbf5f40c741cf26d96bfa2c14f57343 (CHAD capture fa8f5436999c4c91be27b0b5cec307c5). The initial documentation math-gate failure was repaired before this successful run. These tests verify algebra and certificate evaluation, not independent review of the asymptotic proof.
