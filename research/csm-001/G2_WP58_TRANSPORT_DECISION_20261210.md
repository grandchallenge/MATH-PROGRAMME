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


## 7. Fixed-temperature many-defect current: local collision hierarchy

Internal analytical candidate, protected starting revision 1d509edd73843b5183997e0ca1b7e4a0ad0adaae; previous dilute result admitted in PR #4259 at 3a7013b765cb43d9f39e6eb3728c4a5e0f734203. In this section the order of quantifiers is fixed: first fix any $A\ge1024$, then let $n\to\infty$. Constants denoted $C$ below are independent of $A,n$ (they may depend on the fixed stencil or spectral window); their numerical values are not optimized. No bound requiring $n^2/A^4$ small is used. We derive a model-specific separation of density-gradient, binary-interaction and higher-order current sources, and a uniform inverse-energy bound on direct collision currents. The fixed-A memory decision is still open.

### 7.1 Exact local current algebra for arbitrarily many defects

Work in one transformed layer. Choose the minority variables $t_i$ relative to the orientation of the short-contour gas in WP57, sections 2–3. More precisely, for a configuration with all wall components short, the oriented short-gas field has plus exterior by the fill construction, and $t_i$ is its minority bit. There is a translation-invariant sign $\sigma\in\{-1,1\}$ such that the actual transformed bit is $u_i=(1-\sigma)/2+\sigma t_i$. For configurations with a long component, set $t_i=u_i$, $\sigma=1$. This exceptional convention is translation-covariant and makes the following algebra exact for every configuration, not an assumption about the evolving phase.

For a horizontal bond from $i$ to $j=i+e_1$ write $x=t_i,y=t_j$, and let $a_i$ be the sum of the three neighbors of $i$ other than $j$, and $b_i$ the corresponding sum at $j$. Its eight-site stencil consists of both endpoints and the six other neighbors. Define $\alpha=(A^2-1)/(2(A^2+1))$. The current in minority variables is

$$
J_i=\frac{x-y}{2}
+\frac{\mathbf1_{\{x\ne y\}}}{2}
\frac{A^{2(b_i-a_i)}-1}{A^{2(b_i-a_i)}+1}.
$$

For active bonds the alignment change is $2(x-y)(b_i-a_i)$, so this follows exactly from the physical heat-bath probability. The actual transformed-bit current is $\sigma J_i$, since global spin complement preserves rates. Set

$$
P_i=(x+y)(b_i-a_i),\qquad
\psi_i=J_i-\frac{x-y}{2}-\alpha P_i .
$$

If at most two stencil bits are minority, then $\psi_i=0$: for no active endpoints the polynomial vanishes, and for one active endpoint the difference of the neighbor sums belongs to $\{-1,0,1\}$, where the rational factor is exactly linear with coefficient $\alpha$. Both endpoints occupied is also covered, since all six other bits are then zero. For general configurations $|\psi_i|\le5$. This is an exact local truncation in occupation degree, not a dilute approximation to the generator.

The entire binary polynomial has a gradient identity after summing across rows. Define

$$
V_i=t_{i-e_1}t_{i+e_1}+t_{i-e_1}t_i+t_it_{i+e_1}
+t_i(t_{i+e_2}+t_{i-e_2}).
$$

Expanding the horizontal part of $P_i$ gives the difference of the first three terms of $V_{i+e_1}$ and $V_i$. In its vertical part the two same-column products give the difference of the last terms of $V_{i+e_1}$ and $V_i$; the remaining diagonal products cancel exactly under summation across the periodic transverse rows (shift the row index by one). Thus for each column $c$,

$$
\sum_r P_{r,c}=\sum_r (V_{r,c+1}-V_{r,c}).
$$

In particular, summing across all horizontal bonds, the density-gradient and binary-interaction terms have zero net current in every configuration. The surviving total spatial current is the sum of $\psi_i$, which is supported on local stencils with at least three minority bits. WP58's reflected L-defect supplies an actual nonzero contribution in precisely this class. No statement that interactions involving two defects are dynamically irrelevant follows from the gradient identity.

For the complex first axial mode write $k=2\pi/n$, $T_k f=n^{-1}\sum_i e^{ik i_c} f_i$, and $F_k=T_k(u-v)$ in the two transformed layers. Use the signed differences $\Phi_i=\sigma_u V_i^u-\sigma_v V_i^v$ and $\Psi_i=\sigma_u\psi_i^u-\sigma_v\psi_i^v$. The physical continuity equation and the preceding exact row identity give

$$
L F_k=d_n^0 F_k-2\alpha d_n^0 T_k\Phi
+n^2(1-e^{ik})T_k\Psi ,
\qquad d_n^0=n^2(1-\cos k).
$$

This is an identity for the physical generator acting on $F_k$, not an application of a generator to the nonlocal orientation sign. Rungs leave physical cell charge unchanged and do not occur in this equation. They remain part of the full generator and all inverse-energy norms. The row cancellation also implies the corresponding real cosine identity by taking the real part with its normalization.

### 7.2 Rare local observables: a uniform covariance refinement

We record the temperature dependence of a static estimate needed for the current hierarchy. Write $A_0=1024$. In the oriented short gas of WP57, for a fixed finite stencil $I$ and a bounded real local function $f$ supported on $I$, suppose $f$ vanishes unless at least $r$ distinct minority sites occur in $I$, for $r=1,2,3$. Set $l_1=4,l_2=6,l_3=8$. Then, uniformly for sufficiently large even tori,

$$
\Pr_o(\text{at least }r\text{ minority sites in }I)\le C_I A^{-l_r},
\qquad
\sum_h|\mathrm{Cov}_o(f,f_h)|\le
C_I\|f\|_\infty^2 A^{-l_r}.
$$

Here $f_h$ is its translate. The proof refines the existing WP57 polymer counting and two-copy switching, as follows.

Each minority site lies in a fill of at least one short polymer. Choose one covering occurrence for each of $r$ distinct sites, retaining the at most $r$ distinct occurrences selected. Their total length is at least $l_r$. Indeed all components have length at least four, a single length-four square fills one site and a single length-six rectangle fills two sites; for sufficiently large even tori a length-six connected even graph is such a rectangle, by the argument of Theorem B. Thus a collection of total length less than the stated minimum cannot cover $r$ distinct sites. Nesting or parity cancellations only reduce the set of minority sites, and do not invalidate this necessary covering condition. The number of polymers of length $\ell$ with fill meeting a specified site is at most $81(\ell+1)^2 16^\ell$ by WP57 section 3. For a prescribed compatible family its inclusion probability is at most the product of $A^{-\ell}$ by deletion. Union bound over at most $r$ anchored polymers, all lengths with sum at least $l_r$, and the finitely many sites in $I$. The sum is bounded by $C_I A^{-l_r}$ by factoring $A^{-l_r}$ and bounding the remaining series at $A_0$. For instance $(\ell+1)^2\le4^\ell$ bounds each anchored count by a constant times $64^\ell$; the length compositions for at most three terms give only a polynomial factor.

For the covariance, use exactly WP57's independent two-copy color-switching argument. The covariance identity cancels on the event of no connecting polymer path from fills meeting $I$ to fills meeting $I+h$. On the connection event a nonzero integrand also requires $f$ to be nonzero in at least one copy. Consequently there is a simple connecting path of colored polymer occurrences of total length $L\ge4$, together with at most $r$ additional occurrences anchored by fills at sites of $I$, distinct from the path, such that the union of the occurrences covers the $r$ minority sites in that copy. Additional occurrences are obtained by removing from the chosen covering family those already on the path. The union has total length $J\ge l_r$. The path can be counted by $81|I|512^L$, as in WP57. For the additional distinct occurrences include a factor two for each color, allow every anchor in $I$, and use the anchored count above. The inclusion probability for each union of distinct occurrences is at most $A^{-J}$ by deletion in each independent copy (incompatible same-copy choices have probability zero). We have overcounted candidates, not multiplied probabilities for overlapping occurrences. For fixed $J$ the length choices of at most three additional occurrences and the path length contribute at most a polynomial in $J$ times $C_I512^J$. The endpoint separation is at most $10L$, so the number of shifts $h$ for which such a path can connect the two stencils is bounded by $C_I(1+J)^2$. Equivalently, sum the union bounds for each shift with this distance restriction; no count of torus translations beyond this ball is needed. Bound the independent-copy integrand in magnitude by $4\|f\|_\infty^2$. Summing first over shifts and then over $J\ge l_r$ gives a constant times

$$
\|f\|_\infty^2\sum_{J\ge l_r}(1+J)^{r+4}(512/A)^J
\le C_I\|f\|_\infty^2 A^{-l_r}.
$$

The last inequality follows by factoring $A^{-l_r}$ and bounding the remaining series at $A_0=1024$. This proves the claimed covariance row bound, without any requirement that the total number of defects be small. The exponent is a local perimeter cost, not an independent-site density power; adjacent dimers cost six bonds rather than eight.

### 7.3 Canonical transfer with a temperature-uniform asymptotic constant

The one-layer marginal of the physical canonical measure is the one-layer Gibbs law $\mu_n$ reweighted by $p_N/c_n$, with $p_j=\mu_n(N=j)$ and $c_n=\sum p_j^2$. We improve WP57's crude temperature dependence of this ratio. Apply section 7.2 with $r=1$ to the minority bit. It gives variance of the oriented magnetization at most $C n^2 A^{-4}$. The absolute magnetization has no larger variance, by the independent-copy variance identity. Restoring the physical long-component event by WP57's estimate $3n^2 2^{-n}$ contributes at most $C n^6 2^{-n}$ to that variance bound. Therefore for each fixed A,

$$
\limsup_{n\to\infty}\frac{A^4}{n^2}\mathrm{Var}_{\mu_n}|M|\le C.
$$

For all sufficiently large n (onset may depend on A), Chebyshev puts at least half the count probability in two integer intervals of total cardinality at most $C(n/A^2+1)$. Cauchy-Schwarz then gives $c_n\ge[C(n/A^2+1)]^{-1}$. WP57's checkerboard atom bound is $\max p_j\le C A^2/n$ for $A\ge A_0$. Thus

$$
\limsup_{n\to\infty}\frac{\max_j p_j}{c_n}\le C
$$

with a constant independent of A. This order of limits does not claim a uniform finite-volume estimate in the globally dilute regime.

For any one-layer local function as in section 7.2, extended to the actual transformed layer by the orientation convention of section 7.1 and multiplied by $\sigma$ if desired, translation invariance makes its nonzero Fourier sum mean zero in the short gas conditional on each orientation. The covariance row bound controls its Fourier second moment by $C_I\|f\|_\infty^2 A^{-l_r}$. On the long event the Fourier magnitude is at most $n\|f\|_\infty$, so the contribution is negligible for each fixed A as n grows. The improved marginal transfer ratio gives the same limsup bound in the actual canonical layer. Taking a difference of the two layers costs at most a factor four by Cauchy-Schwarz. In particular,

$$
\limsup_n \|T_k\Phi\|^2\le C A^{-6},
\qquad
\limsup_n \|T_k\Psi\|^2\le C A^{-8}.
$$

This uses one-layer marginal transfer, not an unproved uniform mixing assertion for arbitrary joint two-layer observables.

The susceptibility also has a stronger temperature dependence than the crude finite WP53 lower bound, asymptotically. Under the one-layer full Gibbs law, condition on the opposite checkerboard. The remaining independent bits have probabilities in $[c,1-c]$, $c=(1+A^4)^{-1}$. For the first normalized real cosine weights, their squared sum on that checkerboard is one half (for sufficiently large even n). The conditional variance of its Fourier observable is at least $c(1-c)/2$. The one-layer oriented short-gas Fourier variance differs from the full value by $o(1)$ at fixed A, since the global sign only changes the sign of the zero-mean Fourier sum and the long event is exponentially rare. In WP58 section 10 this oriented Fourier variance equals $s_n+o(1)$, where $s_n$ is the oriented constant-weight covariance sum. On every subsequence with convergent $s_n$, the canonical susceptibility tends to $2\lim s_n$ by the established count-conditioned CLT and uniform fourth moment. Consequently

$$
\liminf_{n\to\infty}\chi_n\ge c(1-c)\ge \tfrac14 A^{-4}.
$$

This does not prove a unique susceptibility limit; the uniform upper scale $O(A^{-4})$ also follows from the minority covariance estimate and marginal transfer. Both are fixed-A asymptotic bounds.

### 7.4 What the extensive-defect estimates establish about the physical source

In the complex Fourier sector let $Z_k=F_k/\sqrt{\chi_n}$ and retain the same fixed linear band as WP58. With $Q$ its complementary projection, write the exact residual source as $R=R_2+R_3$, where

$$
R_2=-2\alpha d_n^0 Q T_k\Phi/\sqrt{\chi_n},
\qquad
R_3=n^2(1-e^{ik})Q T_k\Psi/\sqrt{\chi_n}.
$$

Here the subscript 3 means at least three minority bits, not exactly three. The estimates above and $d_n^0\le20$, $n|1-e^{ik}|\le2\pi$ prove

$$
\limsup_n \|R_2\|^2\le C A^{-2},\qquad
\limsup_n n^{-2}\|R_3\|^2\le C A^{-4}.
$$

In particular the fixed-A microscopic-scale first spectral moment is bounded above by $C A^{-4}$ after division by $n^2$. With the WP58 spectral measure $\eta_n(d\lambda)=\lambda^{-1}\langle R,E_B(d\lambda)R\rangle$, for every fixed $\theta>0$,

$$
\limsup_n\eta_n([\theta n^2,\infty))
\le C A^{-4}/\theta.
$$

The binary-gradient contribution alone has vanishing mass on that microscopic window because its ordinary norm is bounded. Together with WP58's strict positive lower bound (at its own fixed-A threshold), this localizes the nonzero microscopic-scale current mass to the higher-order source. It is not a claim of a sharp fast-mass asymptotic or an upper bound for all intermediate rates. For a fixed compressed spectral window $I_\lambda=[\epsilon,M]$ with $\epsilon>0$, the difference between the square root of its full weighted mass and that of $R_3$ is at most $\|R_2\|/\sqrt\epsilon$. These assertions follow from spectral calculus and the triangle inequality, without attributing positive additive spectral mass to two nonorthogonal sources.

### 7.5 Direct collision flux is small in inverse energy, uniformly in volume

There is a stronger norm estimate for the actual direct exchange currents, which must be distinguished from the polynomial source decomposition. For each horizontal bond let $N_e$ count the eight transformed stencil up bits. The quantity $m_e=\min(N_e,8-N_e)$ is invariant under endpoint swap and global complement. Define $L^{(r)}$ by keeping only actual horizontal exchanges with $m_e\ge r$, for $r=2,3$, including both layers. Invariance of the mask and detailed balance make it positive self-adjoint with $0\le L^{(r)}\le L$ as quadratic forms. This mask does not change the equilibrium weights, introduce artificial moves or assume an orientation is conserved. On the short-gas event $m_e\ge r$ entails at least r minority bits in the oriented stencil, regardless of global sign. The marginal transfer and section 7.2 bound its probability asymptotically by $C A^{-l_r}$; the long event contributes negligibly.

Set $a^{(r)}=\langle Z,L^{(r)}Z\rangle$ for the normalized real cosine. Its squared bond changes are the squared Fourier gradients times the active-swap indicator, divided by $\chi_n$. The total horizontal squared weight gradient per layer is $2(1-\cos k)$; the microscopic rates are at most one. Thus

$$
\limsup_n a^{(2)}\le C A^{-2},
\qquad
\limsup_n a^{(3)}\le C A^{-4}.
$$

Let $U_r=QL^{(r)}Z$. For any $f\in Q$, Dirichlet-form Cauchy-Schwarz gives

$$
|\langle U_r,f\rangle|
\le\sqrt{a^{(r)}}\sqrt{\langle f,L^{(r)} f\rangle}
\le\sqrt{a^{(r)}}\sqrt{\langle f,B f\rangle}.
$$

The full chain is irreducible on the fixed-count sector; after removal of the constant the compressed generator is strictly positive at each finite n. Taking the exact energy-dual supremum yields

$$
\boxed{
\limsup_n\|B^{-1/2}U_2\|^2\le C A^{-2},\qquad
\limsup_n\|B^{-1/2}U_3\|^2\le C A^{-4}.
}
$$

Unlike the ordinary source moment estimate, this controls the direct collision-current contribution over the ENTIRE compressed spectrum, including arbitrarily slow collective modes, uniformly in growing volume. The same inequality holds at any positive resolvent parameter. For a finite interval of rates or any response-difference seminorm from WP55, replacing the source $R$ by $R-U_r$ changes the square root of the corresponding quadratic by at most $\sqrt{a^{(r)}}$: the multiplier of the response difference relative to $B^{-1}$ is $(z_2-z_1)\lambda/[(\lambda+z_1)(\lambda+z_2)]\le1$. The inverse and spectral projections here are always those of the FULL compressed generator. No comparison of the inverse of a collision-deleted process to the physical inverse is claimed.

The two decompositions are distinct. $R_3$ is an algebraic remainder after subtracting an exact pair gradient; $U_3$ is the current from actual three-or-more-minority bond exchanges with a reversible mask. The difference includes the gradient subtractions on the masked stencils and is not known to have small inverse energy at fixed A. In particular, even though direct collision flux is small at large A uniformly in n, interactions can affect the availability, connectivity and long-time propagation of the isolated-exchange current. A small direct source does not prove a small change in a generator's inverse. The bound does not imply absence of finite-rate memory at fixed A; all constants are existence bounds, potentially very large at A=1024. The decisive next estimate must control the propagation of the remaining source with the full interacting generator, not just the probability of a local collision.

No new globally dilute assumption, simulated spectrum, or independent certification. The local perimeter estimate and the exact binary gradient cancellation advance the physical many-defect problem, and identify which current source requires a genuinely collective argument.


### 7.6 Exact regression evidence

The local oracle computes the true heat-bath current from the before/after alignment counts, for all 256 stencil patterns at A=1,2,1024. It checks the closed current formula, vanishing remainder for at most two minority bits, and invariance of the direct collision mask under both exchange and complement. The remainder is nonzero on 72 patterns at A=2 and A=1024 (zero at A=1); this is an algebraic count, not an equilibrium probability. The row-polynomial identity is independently checked on every configuration with at most two occupied sites on a 6 by 6 torus: the two expressions have degree at most two, so these values determine their coefficients. Additional dense patterns are checked.

The finite physical collision oracle enumerates a frozen-boundary 2 by 2 bilayer with two physical particles (28 states), computes actual reversible rates, projects away the constant and a normalized left-right density contrast, and solves the FULL compressed inverse exactly in rational arithmetic. It verifies the energy-dual comparison for thresholds two and three. Illustrative microscopic-clock values, rounded for display:

| A | Collision threshold | Masked energy | Full compressed inverse energy of masked source |
| ---: | ---: | ---: | ---: |
| 1 | 2 | 1 | 0 |
| 1 | 3 | 0.666667 | 0.0798611 |
| 2 | 2 | 0.392789 | 0.149593 |
| 2 | 3 | 0.339026 | 0.111382 |
| 1024 | 2 | 9.53678e-7 | 4.76839e-7 |
| 1024 | 3 | 9.53677e-7 | 4.76838e-7 |

These are local algebra checks with fixed halo and count, not measurements of the growing canonical material or of its finite-rate memory. In particular a reversible mask may create a residual even in a gradient process; the separate masked-source bound must not be interpreted as an additive positive decomposition of the full spectral weight.

All 21 targeted tests, both mathematical Markdown source gates and the exact finite sweep passed at candidate e652b05e09e0664f6b52e78f12e3e10b4e22769a, CHAD capture bede5825b55e4f4e855bc4c1243519b8. An initial source-gate rejection for unsupported covariance/variance typesetting was corrected before this replay (capture 7c58cb1964ef448eaec6725446699b01). The new analytical proof and the pedagogical section are candidates for protected admission and independent mathematical review.


## 8. Fixed-temperature propagation: excluding large-contour and phase excursions over the physical path

Internal analytical candidate, protected starting revision 4c5ff7cbffd6579917d598cc13dab6c6ce7b8b91. Section 7 admitted via #4269 at 6776030840bff200f024a7bcd2f6d387c070ec19. This is a direct physical-path estimate, not a further static current decomposition. Fix A>=1024, then take even n to infinity. All physical rates, including rungs, are retained except transitions into an explicitly specified rare set. We show that removing those transitions changes the entire equilibrium density relaxation and its finite-rate memory test by a superpolynomially small amount. This rules out an explanation of persistent memory that requires excursions through macroscopic domain walls or phase changes. It does NOT rule out collective memory generated by the many small contours that remain, nor prove a fixed-A diffusion limit.

### 8.1 A path-suitable rare set with no global dilute assumption

Let m=n^2. Choose an integer contour cutoff b>=4 with b<n/4. For each transformed Ising layer, define a good event E_b: every dual connected even wall component has length at most b, and the sum of the sizes of the planar fills of these components is at most m/4. Use precisely the WP57 connected-component convention, not an arbitrary decomposition into simple contours. The fills may overlap; the sum is an upper bound on the number of minority sites in the oriented short-gas field. All quantities are invariant under global complement and translations. Every component is homologically trivial in this cutoff, so all compatible families of these components define physical spin cuts.

First, ignoring exclusion against the small components and among the large ones, the WP57 partition comparison bounds the one-layer probability of a component longer than b by

$$
\mu_n(\exists\,\ell>b)\le
\min\{1,2m(16/A)^{b+1}/(1-16/A)\}.
$$

Here the activity sum is bounded by m times the geometric series using the anchored walk count in WP57; the same comparison applies with the new cutoff because the cutoff gas is a subset of physical cuts.

Next condition on every component having length at most b. The exact law of the wall family is the hard-core polymer gas with activities $A^{-\ell}$, with an independent fair spin sign. If $s_\gamma$ is the fill area of polymer gamma and $\ell_\gamma$ its length, then $s_\gamma\le4\ell_\gamma^2$ by the bounding rectangle of the planar lift (the one-cell margin is included). Let $S=\sum_{\gamma\ {\rm present}}s_\gamma$ and $t=1/(4b)$. Thus $t s_\gamma\le\ell_\gamma$. For any prescribed compatible family, the probability that all its members are present is at most the product of their activities by deletion. Expand the product of $1+(e^{t s_\gamma}-1)\mathbf 1_{\{\gamma\ {\rm present}\}}$; all coefficients are nonnegative. Ignoring incompatible terms yields the exact exponential-moment bound

$$
\mathbb E e^{t S}
\le\prod_\gamma[1+A^{-\ell_\gamma}(e^{t s_\gamma}-1)]
\le\exp\left(t\sum_\gamma A^{-\ell_\gamma}s_\gamma e^{t s_\gamma}\right).
$$

We use $e^x-1\le x e^x$ for nonnegative x. The anchored count $m16^\ell$, the area bound, and $e<3$ give

$$
\sum_\gamma A^{-\ell_\gamma}s_\gamma e^{t s_\gamma}
\le4m\sum_{\ell\ge4}\ell^2(48/A)^\ell
\le4m\frac{(96/A)^4}{1-96/A}
\le m/8.
$$

The middle inequality follows from $\ell^2\le2^\ell$ for integer $\ell\ge4$ (induct from equality at 4). The last follows already at A=1024. Markov's exponential inequality at threshold m/4 proves

$$
\Pr(S>m/4\mid\text{all components have length at most }b)
\le e^{-m/(32b)}.
$$

Consequently

$$
\boxed{
\mu_n(E_b^c)\le u_{n,A,b}:=
\min\{1,2m(16/A)^{b+1}/(1-16/A)+e^{-m/(32b)}\}.
}
$$

This is a concentration estimate for the total fill area even with an extensive population of polymers. It does not require the total number of defects or total perimeter to be small.

Let G be the event that E_b holds in both transformed layers, and write $p=\pi_n(G^c)$. The exact canonical marginal transfer from WP57 and section 7.3 gives

$$
p\le\min\{1,2\mathcal R_{n,A}u_{n,A,b}\},
\qquad
\mathcal R_{n,A}=\max_j p_j/c_n.
$$

For finite n one can use the explicit WP57 bound $\mathcal R_A$; for sufficiently large n at each fixed A section 7.3 gives a bound independent of A. Set $b_n=\lceil(\log n)^2\rceil$ for all sufficiently large n, where the log is natural. Then eventually $4\le b_n<n/4$ and $p=O_{A,K}(n^{-K})$ for every fixed K>0. This follows since the first exponential decays faster than every power of n, and the second has exponent of order $-n^2/(\log n)^2$. Alternatively a cutoff proportional to log n suffices for any specified polynomial time horizon and polynomial accuracy, by increasing its proportionality constant.

On G each layer has at most m/4 bits differing from its short-gas exterior orientation. Since the transformed up counts agree, the two layers have the SAME exterior orientation: their common count N is either at most m/4 or at least 3m/4. Thus G is partitioned into disjoint orientation events G_- and G_+. Neither a physical intralayer exchange (which preserves each transformed count) nor a physical rung exchange (which changes the common count by at most one) can jump directly between these events for n>=8. A path from one to the other must hit G^c. This uses only the actual elementary moves and the good-state count separation.

### 8.2 Dynamic comparison by exact physical path coupling

Let L be the full positive generator on diffusive time, and define L_G by deleting precisely those physical transitions for which at least one endpoint is outside G. Thus bad states are frozen, and inside G all original physical rates between good states remain unchanged. In particular, local defect collisions, cluster rearrangements, creation and annihilation by rungs, and motion of arbitrarily many defects are not replaced by independent walks. Detailed balance holds with the original $\pi_n$; in particular both processes are stationary when initialized by $\pi_n$. Conditional on either G orientation, the restricted process is reversible for the corresponding conditional equilibrium. No irreducibility or gap claim is made for the restricted chain.

Couple both processes from a common equilibrium initial state using the same physical Poisson clocks and heat-bath random numbers, rejecting the forbidden transitions only in the restricted process. They agree until the full process first enters G^c (including time zero). The total full diffusive transition rate is at most $5m n^2=5n^4$ because there are 5m physical bonds with rates at most one. Stationarity and reversibility give an expected entry count into the bad set over [0,T] equal to

$$
T n^2\sum_{\eta\in G,\eta'\notin G}\pi_n(\eta)c(\eta,\eta')
=T n^2\sum_{\eta'\notin G,\eta\in G}\pi_n(\eta')c(\eta',\eta)
\le5 T n^4 p.
$$

Here c denotes the summed microscopic transition rate (equivalently sum over physical bonds). Add the initial bad-state probability and use the union bound, obtaining the path estimate

$$
\boxed{
\Pr_{\pi_n}(\text{full path hits }G^c\text{ by }T)
\le \min\{1,(1+5Tn^4)p\}.
}
$$

This bounds the total variation distance of the entire coupled path laws by the same expression. In particular the full path preserves its initial exterior orientation and never encounters a contour longer than $b_n$ throughout every fixed polynomial diffusive time horizon, with a failure probability smaller than any inverse power of n. This does not concern a process initialized in a deliberately atypical interface state, and does not claim exponential mixing or control on arbitrarily large exponential horizons.

### 8.3 Strong propagation control of the density observable

Write $S(t)=e^{-tL}$, $S_G(t)=e^{-tL_G}$. For the normalized density wave Z of WP58, $\|Z\|_\infty\le n/\sqrt{\chi_n}$ by Cauchy-Schwarz applied to the unit Fourier weights and cell charges in [-1,1]. Put $M_n=\|Z\|_\infty$ and $H_A=\sup_n\mathbb E_{\pi_n}|Z|^4<\infty$ (WP57, in its sufficiently large n regime). The coupling gives the following strong operator action estimate:

$$
\|(S(t)-S_G(t))Z\|^2
\le\mathbb E|Z(X_t)-Z(Y_t)|^2
\le4 H_A^{1/2}\min\{1,(1+5tn^4)p\}^{1/2}.
$$

The first step is conditional Jensen given the common initial configuration; the second uses that the difference is supported on the coupling failure and uses Cauchy-Schwarz and $(a-b)^4\le8(a^4+b^4)$ with both equilibrium marginals. Hence the norm of the difference is at most $2H_A^{1/4}[(1+5tn^4)p]^{1/4}$, uniformly over polynomial observation horizons. This is not a claim of operator-norm closeness on arbitrary rare-event normalized observables.

There is also an explicit all-time integrated bound on the actual covariance. Put $c(t)=\langle Z,S(t)Z\rangle$ and $c_G(t)=\langle Z,S_G(t)Z\rangle$. The common initial value and the pointwise bound on the endpoint difference yield

$$
|c(t)-c_G(t)|\le2M_n^2(1+5tn^4)p.
$$

Thus for fixed positive Laplace probe z,

$$
|\widehat c(z)-\widehat c_G(z)|
\le 2M_n^2p(1/z+5n^4/z^2).
$$

The bound is valid even when the linear probability upper bound exceeds one; the integration is exact and does not require truncating a long-time tail. Since $M_n^2\le n^2/v_A$ at fixed A and $p$ is superpolynomially small, it follows that the physical covariance response is insensitive, to superpolynomial accuracy, to all excursions through the forbidden rare set.

### 8.4 The finite-rate decision is identical within a single ordered phase

A further exact simplification follows from the bilayer's symmetry. Physical layer exchange sends the transformed pair $(u,v)$ to $(1-v,1-u)$, preserving the physical cell density $u-v$ and swapping the two good orientations. It preserves G and the full rates, hence also the restricted dynamics. Conditional means of F are zero in each orientation by translation invariance of its conditioned measure and the zero-sum Fourier weights. Let

$$
\chi_+=\mathbb E_{\pi_n(\cdot\mid G_+)} F^2,\qquad
Z_+=F/\sqrt{\chi_+},\qquad
q=\mathbb E_{\pi_n}Z^2\mathbf1_{G^c}\le M_n^2p .
$$

For sufficiently large n, q<1, so $\chi_+>0$ by symmetry. Both good orientation probabilities equal $(1-p)/2$, and $(1-p)\chi_+/\chi_n=1-q$. Denote the physical restricted covariance normalized within G_+ by $c_+(t)$. The good-phase equality and freezing of the bad states imply exactly

$$
c_G(t)=(1-q)c_+(t)+q.
$$

Consequently $|\widehat c_G(z)-\widehat c_+(z)|\le q/z$ since $0\le c_+(t)\le1$ by self-adjoint positivity and contraction. Combine this with section 8.3 to obtain

$$
|\widehat c(z)-\widehat c_+(z)|
\le M_n^2p(3/z+10n^4/z^2).
$$

For the physical bare rate $a=\langle Z,LZ\rangle\le a_0$ (fixed A) and the corresponding normalized rate $a_+$ inside G_+, we have $(1-q)a_+=\langle Z,L_GZ\rangle\le a$ by quadratic form order. When q<=1/2, $a_+\le2a_0$. Jensen's inequality applied to the two normalized spectral probabilities bounds their Laplace transforms below by $1/(z+a_0)$ and $1/(z+2a_0)$, respectively. Inverting the transforms therefore gives the central response comparison

$$
\boxed{
|D_n(z)-D_{n,+}(z)|
\le(z+a_0)(z+2a_0)M_n^2p(3/z+10n^4/z^2)
=O_{A,z,K}(n^{-K})
}
$$

for every fixed K>0 and fixed z>0. Here $D_{n,+}$ uses the exact retained physical rates inside G_+, not an imposed generator for the defect count. The response difference at any two positive probes therefore agrees between the full material and a SINGLE ordered phase with error smaller than every inverse power of system size. The WP55 finite-positive-rate mass criterion is unaffected; for a restricted generator with extra kernel directions, the compression is nonnegative and its source is orthogonal to its kernel by positivity of the full quadratic form, so the finite-positive-rate weighted spectral identity still holds on the positive spectrum. No assumption about the ergodicity of the restricted phase is necessary.

The material conclusion is that a persistent density-memory witness, if one exists, cannot require paths that actually enter large-contour configurations or switch the global ordered phase. It must also survive in the phase-confined reversible process with contour length at most order log(n)^2. This is a statement about the observable and finite-rate response, NOT a claim that large interfaces are absent from all eigenvectors of the full generator, or that small contours cannot organize into a collective macroscopic mode.

### 8.5 Remaining material boundary

The previous section bounded the direct collision source in inverse energy. The present result goes beyond that: it bounds the INDIRECT effect of allowing entire trajectories to visit the rare large-contour and phase-transition configurations. In particular exponentially slow switching between globally ordered phases is not an explanation of a nonzero diffusive finite-rate gap for this density observable. Nor can an isolated rare large droplet be invoked as a necessary intermediary for that gap.

The remaining generator is still an interacting conservative system. Its invariant law is exactly the count-conditioned two-polymer gas restricted to G_+ (with the extra fill-area cap); the probability of the cap failing is superpolynomially small. The number of short contours is extensive at fixed A and their local motion and interactions are all present. A uniform estimate on the remaining finite-rate coupling inside this phase is still missing. In particular this path theorem does not prove arbitrary-boundary mixing, a two-block estimate for the conservative charge, an effective constitutive law, or vanishing fixed-A memory. The next analytical obligation is a single-phase nongradient replacement uniform for that extensive short-contour gas. The standard nongradient literature identified in SOURCES.md does not supply such a result under the hypotheses currently proved here. No new work package, originality or independent certification claim.


### 8.6 Exact replay and finite-volume path certificate

The finite-volume enclosure uses the explicit WP57 canonical transfer bound, rounding its square root upward in rational arithmetic. At A=1024 its upper bound is less than 2.108e11. In the exponential area tail replace exp(-n^2/(32b)) by the rational upper bound 2^(-floor(n^2/(32b))). With the cutoff b=ceil(log(n)^2), the following are rounded-up certificate values for T=1 in diffusive time:

| Side n | Cutoff b | Upper bound on bad-set probability | Upper bound on physical path-hit probability |
| ---: | ---: | ---: | ---: |
| 1024 | 49 | 4.408e-73 | 2.424e-60 |
| 4096 | 70 | 8.290e-110 | 1.167e-94 |
| 16384 | 95 | 9.293e-154 | 3.349e-136 |

These are rigorous probability upper bounds from the analytical candidate, not measured frequencies or evidence that ordinary collisions are absent.

The finite physical oracle uses the existing frozen 2 by 2 bilayer with two particles and symmetric empty halo (28 states). For the separate algebraic fixture the good configurations place both particles in the same layer, so one actual exchange cannot cross the two good components. All rates and conditional weights are exact rational numbers. Uniformization of the full and reflected generators verifies stationary hitting probability by eight steps and the strong action bound; exact continuous-time resolvent solves verify the integrated path estimate, inverse form order and good-phase mixture identity at A=1,2,1024. The fixture is not the large-volume contour gas. Its excluded probability is not claimed small at A=1 or A=2.

All 23 targeted tests, both mathematical Markdown gates and the exact finite sweep passed at candidate 925e3786284002837c5fe30fe85af4d510ad80c1, CHAD capture a64b7df55e2f4a49a16e7ea2b1d89861. No independent specialist attestation is supplied by the local replay.
