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


## 9. Neutral-state descent through replica disagreement components

Internal analytical candidate; protected base 168ccb38bfcd50d0c0867aabe7740124583f838c. Section 8 has merged via PR #4279 (619ab90e2ccf674116955f2ec4f2d9952172af51). The SPS instrument is structural decomposition followed by enrichment, transformation and descent: enrich the conditional neutral Ising law by a second replica; identify its exact component-swap symmetry; descend the resulting variance bound to the physical rung energy. The new result controls every dependence on small replica disagreement components without a factor proportional to their number. It also exposes the precise missing large-component control. No new work package or certification.

### 9.1 Conditional neutral model and block elimination

For physical bits x,y define q=x+y-1 and h=x-y on each cell. Exactly one of q,h is nonzero, with magnitude one. The sum of aligned bonds in the two layers for adjacent cells i,j is $1+q_iq_j+h_ih_j$. Thus conditional on the entire charge field q, the neutral graph has vertex set $\{i:q_i=0\}$, the induced nearest-neighbor edges, and Ising weight proportional to $A^{\sum h_i h_j}$. The charge constraint is already satisfied; no further constraint on h is present. Rung exchanges flip a neutral sign, at actual heat-bath rates at least $1/(1+A^8)$. Global layer exchange negates h, leaving q and the target density Z unchanged. In particular the full physical resolvent of Z is even in h.

For any square of side b, fix q and all neutral signs outside the square. For the conditional neutral law inside it, the inverse gap of the actual rung-flip generator is at most

$$
C_b=b^2(1+A^8)A^{4(b+1)}.
$$

Proof: connect each ordered pair of internal sign configurations by lexicographically flipping their differing sites, with at most b^2 steps. At a directed path edge, encode the ordered endpoint pair by the complementary hybrid of the processed and unprocessed signs. This encoding is injective for a fixed directed edge, since that edge identifies the cut position. Relative to the product of the two hybrid weights, the endpoint product differs only on internal edges crossing the lexicographic cut. Each costs at most a factor $A^4$, and there are at most b+1 crossing edges (holes only remove edges). Exterior field terms cancel in the product ratio. Summing the complementary hybrid probability, applying telescoping Cauchy-Schwarz along the path, and dividing by the rung rate lower bound gives the stated Poincare constant, in the convention with one half times the sum over directed jumps. This argument does not assume a uniform phase-restricted Gibbs gap.

Tile disjoint b by b interiors separated by one-cell frozen strips, allowing an end remainder. Let K retain all q and the exterior h. Conditional Gibbs laws on interiors factorize. Tensorization and the block bound give, for every f,

$$
\|(1-K)f\|^2\le (C_b/n^2)\langle f,L f\rangle .
$$

Write $\gamma=n^2/C_b$. Define a quadratic effective energy on the range of K by $\mathcal E_K(u)=\min_{Kg=0}\langle u+g,L(u+g)\rangle$. The minimizing g exists uniquely because L is bounded below by gamma on the discarded space. In fact the preceding inequality applied to u+g gives $\gamma\|g\|^2\le\mathcal E_K(u)$. Use the variational characterization of the reciprocal normalized Laplace response as the minimum of $\mathcal E(w)+z\|w\|^2$ over $\langle Z,w\rangle=1$. The charge observable belongs to the range of K. The exact comparison, obtained by first dropping the discarded mass term for a lower bound and then lifting an effective minimizing u by its energy-minimizing g for an upper bound, is

$$
0\le D_n(z)-D_{K,n}(z)\le (z/\gamma)D_{K,n}(z)\le (z/\gamma)a_0 .
$$

Here the effective response uses the z-independent quadratic energy and the ordinary retained Hilbert norm, not the generator obtained by averaging instantaneous rates. Positivity and the trial u=Z bound its response by the bare rate a0. Choosing $b=\lfloor\log(n)/(16\log A)\rfloor$ for sufficiently large n proves vanishing error at fixed A, while the retained exterior occupies a vanishing fraction. This records and strengthens the previous unrecorded neutral-block argument. It does NOT permit discarding those exterior variables merely because their fraction vanishes.

### 9.2 Exact enrichment: two conditional replicas

For each q draw two independent neutral configurations h,h' with its conditional law. Keep the agreement sites and the connected components of the disagreement set in the neutral graph. On each disagreement component the two configurations are opposite pointwise. Exchanging their labels on a whole component preserves the product Gibbs weight: internal edge terms are exchanged, and on every edge from that component to an agreement site the pair contribution is zero both before and after. There are no edges between distinct disagreement components. The orbit under these exchanges consists of independent fair component labels, conditional on the orbit. This remains true for an induced graph with arbitrary holes and arbitrary q.

Use global layer symmetry to align the second replica's total neutral magnetization sign with the first's (leave ties unchanged). The law of the aligned pair has density at most two relative to the original pair law. For any layer-even f, both f values and their difference are unchanged by this alignment. Define E to be the orbit-invariant event that more than half of the neutral sites are common agreement sites with one common sign. On E, every label configuration in the orbit has that same nonzero magnetization sign in both replicas. The aligned law restricted to E is exactly twice the unaligned pair law restricted to E: the two preimages differ by global negation of the second replica. Thus component labels are fair and independent even after this restriction. A pair with no neutral sites is treated separately; its conditional variance is zero.

Here and below expectations include drawing q from the actual equilibrium. Let $p_*$ be the one-bilayer bad probability from section 8 with the stronger per-layer fill-area cap m/16, rather than m/4. The same exponential-moment proof applies: its bound on the coefficient of t is less than m/32 already at A=1024, so the conditional tail is at most $\exp[-m/(128b_{\rm contour})]$. Use contour cutoff $\lceil(\log n)^2\rceil$, yielding superpolynomially small $p_*$. On two such good bilayers, after alignment at most m/16 neutral signs in either replica oppose the common orientation, and at least 7m/8 cells are neutral (the charge sites are in the union of the two transformed minority sets). The agreement majority is then strictly larger than half the neutral count. Hence $\Pr_{\rm aligned}(E^c)\le2p_*$. This argument does not condition the entire pair on a non-orbit-invariant contour event.

### 9.3 Compositional reconstruction: small-component control without volume loss

Fix a block side b with $8\le b<n/4$. Call a disagreement component small if its torus graph diameter is at most $\lfloor b/4\rfloor$. Such a component fits inside a periodic coordinate rectangle of side lengths at most $2\lfloor b/4\rfloor+1$, by anchoring at any of its sites. For a uniformly translated tiling by disjoint b by b interiors with one-cell strips and end remainder, the probability that this rectangle fits wholly in one interior is at least 1/16 for all sufficiently large n with b=o(n). Indeed in each coordinate there are $\lfloor n/(b+1)\rfloor$ intervals and at least $b-2\lfloor b/4\rfloor$ allowed shifts per interval, giving probability at least 1/4 in each coordinate. All translations are modulo n. No independence of different components' containment is required.

On each orbit expand the real function of fair component labels in the orthonormal Walsh characters, writing coefficients $\widehat f_S$ indexed by subsets S of component labels. Complementing all labels produces h'. The conditional half mean square difference between f(h) and f(h') is exactly $2\sum_{|S|\ {\rm odd}}\widehat f_S^2$. Partition these terms according to whether S touches at least one small component. For a tile B, let $V_B$ be the mean conditional variance over all labels of components wholly contained in B, keeping other labels fixed. By orthogonality this is the sum of squared Walsh coefficients whose subsets touch at least one such component. Averaging over translated tilings and summing over their interiors covers each coefficient involving a small component with weight at least 1/16 (select any one small member of S). Thus the sum of these coefficients is at most $16\mathbb E_{\rm shift}\sum_B V_B$ on every orbit. There is no multiplier equal to the total number of components or sites.

For the original unaligned Gibbs pair, resampling the contained labels in B uniformly preserves both replica marginals and leaves the first replica unchanged outside B. Consequently

$$
\mathbb E V_B=\tfrac12\mathbb E(f(h)-f(\widetilde h))^2
\le 2\mathbb E\,\mathrm{Var}(f\mid q,h_{B^c}).
$$

The inequality follows by subtracting the common conditional mean from both values and using the equal marginals; no independence of h and its updated value is required. On E the aligned pair law is twice the original, so the integrated small-coefficient sum is bounded by $64 C_b\langle f,Lf\rangle/n^2$, after the block Poincare inequalities and summation over disjoint rung sets. Define the explicit nonnegative residual

$$
\mathcal W_b(f)=
2\mathbb E_{\rm aligned}\left[
\mathbf1_E\sum_{\substack{|S|\ {\rm odd}\\S\ {\rm contains\ only\ large\ components}}}
\widehat f_S^2\right].
$$

The conditional variance identity for independent replicas, alignment invariance of f, and Cauchy-Schwarz on the bad E event now prove

$$
\boxed{
0\le \mathbb E\,\mathrm{Var}(f\mid q)-\mathcal W_b(f)
\le 128 C_b\,\langle f,L f\rangle/n^2
+2\|f\|_4^2\sqrt{2p_*}.
}
$$

The fourth-moment factor uses $(a-b)^4\le8(a^4+b^4)$ and the unchanged marginal f values after alignment. This comparison is for the actual physical equilibrium, not for a product of charge fields or a model with its interactions suppressed.

For the full normalized density resolvent $f=(L+z)^{-1}Z$, its energy is at most $1/z$, and $\|f\|_4\le\|Z\|_4/z$ by Markov semigroup contraction and the Laplace representation. It is layer-even. With the preceding logarithmic b, the right side tends to zero. Thus all nonvanishing hidden-neutral conditional variance of the actual transport resolvent is carried by odd Walsh dependencies involving only large replica disagreement components. This is a necessary witness localization, not a bound for the remaining W or a proof that a witness exists.

### 9.4 Physical disagreement geometry and a quantitative obstruction to the crude proof

The probability of a large disagreement component can also be bounded without assuming independence between replicas after integrating out q. Work on two good bilayers of section 9.2 after alignment. At every neutral disagreement site exactly one replica has a minority neutral sign; in that replica the site belongs to a minority fill of its first transformed layer (both transformed bits are minority there). A path in a disagreement component is therefore covered by a chain of short fills in the two replicas, successive fills intersecting or having nearest-neighbor sites. Choose a simple chain of distinct colored polymer occurrences connecting its endpoints.

For a prescribed collection of polymers of total length L_1 in replica one and L_2 in replica two, the probability of the joint event with the short-contour condition is at most $C_A A^{-(L_1+L_2)/2}$ in the original pair law, using the minimum of the two marginal bounds, then their geometric mean. Each marginal bound is the WP57 canonical transfer constant times the hard-core deletion bound for a compatible family. In the aligned law multiply by at most two. This is not a product independence claim for the conditional replicas.

Here are explicit chain counts that avoid the much looser path constant of WP57. For a planar short polymer of length l its fill area is at most $a_l=l^2/16$ and diameter at most l/2-2: each nonempty row or column of the planar fill contributes at least two boundary edges in its direction. At length 4 there is one polymer covering a specified site, with area one; at length 6 there are four, with area two. For l>=8 there are at most $N_l=a_l\,4\,3^{l-1}$ polymers whose fill covers a specified site. Indeed encode each translation class by its Euler tour starting at a canonical extremal vertex in the planar lift (at most four first and three subsequent choices); translate a filled site of that representative to the specified site. The fill and the edge set determine each other, and the count can overcount. Each next chain member can be anchored at one of at most five times the preceding fill area sites and chosen in either replica. Define $N_4=1,N_6=4,a_4=1,a_6=2$ and

$$
W=10\sum_{l\ge4}N_l a_l\,8^{-l}<1/4
$$

with zero terms for l=5,7 (and overcounting odd l>=8 is harmless). For l>=8 the summand before the factor ten is $l^4(3/8)^l/192$; the successive ratio is at most $(9/8)^4(3/8)< 0.601$. Bounding this tail by its first term divided by one minus that ratio, and adding lengths 4,6, gives the claimed inequality. The sum of the tilted chain weights $8^{-L}$ over all simple colored chains rooted at a specified site is at most $(W/5)/(1-W)$: each subsequent member costs at most W after retaining an area factor for the preceding member, and the first costs at most W/5. No probability estimate is applied to repeated occurrences.

If endpoint distance is at least d, the total chain length L is at least 2d: the sum of fill diameters plus at most one nearest-neighbor step between successive fills is at most L/2. In the actual inclusion bound replace $A^{-L/2}$ by $8^{-L}(8/\sqrt A)^L$. Union bound over at most n^2 possible root sites and the chain sum, and add the probability of a bad bilayer. Thus for each fixed A>=1024,

$$
\Pr_{\rm aligned}(\exists\text{ disagreement component of diameter }\ge d)
\le \min\{1,2p_*+C_A n^2(64/A)^d\}.
$$

This controls conditional-replica geometry under the true joint physical distribution. In particular diameters are logarithmic with high probability (at a sufficiently large proportionality constant). It does not imply a uniform conditional-in-q estimate; q is sampled from its actual equilibrium.

On the event that there is no large component, W is zero. On other orbits it is at most twice the orbit mean of f^2, by orthogonality. Therefore, with $d=\lfloor b/4\rfloor+1$,

$$
\mathcal W_b(f)\le2\|f\|_4^2
\min\{1,2p_*+C_A n^2(64/A)^d\}^{1/2}.
$$

The combination exposes a real scale incompatibility in the elementary proof. To make the first energy error vanish using the lexicographic block estimate requires roughly $4b\log A<2\log n$. To make this union-bound tail vanish requires roughly $(b/4)\log(A/64)>2\log n$. No choice of b satisfies both sufficient inequalities, even for very large fixed A. This is a failure of this crude comparison route, NOT a counterexample to charge-only reduction. One cannot compose block equilibrations merely from the local gap and the small fraction of retained boundary sites. The precise next target is to bound the large-component Walsh residual in section 9.3 using physical rung paths or weighted component conductances, without paying a worst-block energy barrier AND a global union bound. Alternatively exhibit a bounded-energy physical resolvent witness with nonvanishing residual. Even a successful neutral elimination would still leave collective charge transport to analyze.

The SPS contribution is the exact compatibility relation revealed by replica enrichment, the uniform small-component descent, and the quantitatively localized failure of the present large-component estimate. No claim of complete neutral-state elimination, fixed-A diffusion, Markov charge closure or independent certification.


### 9.5 Exact replay

The oracle independently enumerates conditional neutral Ising configurations on a 2 by 3 rectangle, with and without a pair of charge holes splitting the neutral graph. It checks uniform orbit weights, the Walsh complement identity, the aligned-pair variance split and the local resampling descent against the actual heat-bath rung energy, at A=1,2,1024. It also evaluates the rational tilted-chain envelope (less than 0.212). The disconnected fixture is an important adverse test: strong neutral ordering does not itself preclude independent orientation information on disconnected pieces. The finite fixture tests the algebra, not the equilibrium frequency of such pieces or their coupling to macroscopic charge. All 24 scoped tests and both math Markdown gates passed at candidate befd843ccd87476a981e75a1601f67c67cffa873, capture d884bcd052d649b4866cd5af7bffcb5c. No independent certification.


## 10. Geometry-sensitive descent: charge suffices for density prediction at sufficiently strong fixed ordering

Continuation of the exact Section 9 candidate a623fa1282b2232ca23a53964da73cb7ab50c43a. We replace the diameter-based block bound by the cutwidth of the actual disagreement graph. Using both physical layers, a local canonical contour inclusion estimate, and a union-of-rectangles cutwidth inequality, we close the neutral-state elimination for the explicit stronger fixed threshold $A\ge2^{320}$. This very conservative threshold is not a result at the original endpoint A=1024. Temperature is held fixed throughout the limit, so the result does not use global dilution. The remaining charge-field transport decision is open.

### 10.1 A direct component path comparison without square blocks

For a connected disagreement component C in the conditional pair of Section 9, let w(C) be the minimum, over vertex orderings, of the maximum number of internal graph edges joining a prefix to its complement (edge cutwidth). Choose a minimizing ordering deterministically from the geometry, independent of the replica signs. For given positive integers s,w call C admissible when its size is at most s and its cutwidth at most w. Write $P_{\rm bad}$ for the aligned-pair probability of at least one inadmissible component.

On the component-swap orbit, flipping its label changes the first replica's f value from f(h) to f(h^C). The sum over admissible components of the mean half squared differences dominates the odd Walsh coefficient sum involving any admissible component, since each character involving a given component contributes twice its squared coefficient to that component's half squared difference. In particular on E with all components admissible it controls the entire half squared difference of f(h),f(h'). The alignment argument of Section 9.2 and Cauchy-Schwarz on the exceptional event give

$$
\mathbb E\,\mathrm{Var}(f\mid q)
\le \mathbb E_{\rm pair}\sum_{C\ {\rm admissible}}
(f(h)-f(h^C))^2
+2\|f\|_4^2\sqrt{2p_*+P_{\rm bad}}.
$$

Here pair denotes the original, unaligned joint law; the factor two in the aligned law on E cancels the factor one half. The geometry condition is orbit invariant. Alignment leaves both f values unchanged for layer-even f, so their marginal fourth moments are those of the actual material.

For each admissible C, exchange the two replica labels one site at a time in its chosen ordering. The intermediate pair after a prefix P has both signs flipped at each site of P. The disagreement set D remains exactly unchanged. On an edge from C to an agreement site, the joint interaction energy cancels before and after every prefix. Only the internal cut edges can affect the ratio of pair weights; the product Gibbs exponent across any cut edge changes by at most four. Thus the original pair weight divided by the intermediate pair weight is at most $A^{4w}$.

For a fixed site i of C, mapping the original pair to the intermediate pair just before processing i is injective: D is unchanged, i identifies its unique component, and the deterministic prefix is recoverable from that geometry. Inverting the paired flips recovers the original pair. Telescoping Cauchy-Schwarz costs at most s; summing over all admissible components and steps then costs no multiplicity factor, because each site belongs to at most one component. The change in f at the step is precisely the change from a physical rung flip in the first replica, regardless of the second replica flip. The actual microscopic rung heat-bath rate at a neutral site is at least $1/(1+A^8)$. Consequently

$$
\boxed{
\mathbb E\,\mathrm{Var}(f\mid q)
\le \frac{2s(1+A^8)A^{4w}}{n^2}\langle f,Lf\rangle
+2\|f\|_4^2\sqrt{2p_*+P_{\rm bad}}.
}
$$

This is a descent from a pair path to the full actual physical Dirichlet form, not a proposal to replace physical rung dynamics by simultaneous two-replica updates. The pair path is only a comparison device. In particular arbitrarily long thin paths have cutwidth one. The bound no longer pays for unused sites of an enclosing square.

### 10.2 Local canonical inclusion in both transformed layers

We need a stronger probability bound than the one-layer marginal bound in Section 9.4. Specify exact short connected dual wall components in each transformed layer of one physical replica, with total length T across the two layers. Components have length below n/4, hence individually trivial torus homology. In an unconditioned periodic layer, deleting a prescribed compatible family of such exact components is injective into admissible physical wall families, since deletion preserves homology and the deleted components are fixed. The Gibbs weight ratio is exactly the product of their activities. Thus the unconditioned product probability of the specified two-layer occurrence is at most $A^{-T}$; an incompatible prescription has probability zero.

The event specifying a connected wall component is local: require its edges present and every other dual edge incident to its vertices absent. These predicates involve at most 16 times its length primal spin sites, since a connected graph of length l has at most 2l vertices, at most four incident edges at each, and two primal endpoints per edge. The specified families therefore impose conditions on at most 16T sites in either layer. For T<=n and sufficiently large n, condition in the unconditioned product on all spins of the second layer, one checkerboard class of the first, and the first-layer local support. The specified occurrence event is now measurable, and at least n^2/4 first-layer bits remain conditionally independent Bernoulli bits with probabilities in $[c,1-c]$, $c=(1+A^4)^{-1}$. The probability that their sum equals any specified integer is at most $C_A/n$, by the checkerboard Fourier atom bound of WP57 with this number of bits. This bounds the conditional probability of the count collision, on the specified occurrence event. Dividing by the unconditional collision probability, bounded below by $c_A/n$ in WP57, cancels the factor n. We obtain

$$
\pi_n(\text{specified components in both layers})
\le C_A A^{-T}\quad(T\le n).
$$

For all T the direct collision division gives the weaker upper bound $C_A n A^{-T}$. The constants here can depend on fixed A but not on n or the specified family. This is a local conditioning argument, not independence of the two layers after canonical conditioning.

For prescribed colored component families in both conditional replicas, with union lengths $T_1,T_2$ in the two bilayers, respectively, their joint probability under the original pair is bounded by the minimum of the two single-replica marginal bounds, hence by $C_A A^{-\max(T_1,T_2)}$ if $T_1+T_2\le n$ and by $C_A n A^{-\max(T_1,T_2)}$ always. Alignment changes the pair probability by at most a factor two. This uses the actual shared charge constraint, not independent canonical bilayers.

### 10.3 A planar union cutwidth inequality

For a finite planar set S of square-lattice vertices let p(S) be its edge perimeter (all lattice edges with one endpoint in S). For connected S a column sweep, ordering vertices within each column by rows, cuts at most the number of rows in the bounding box plus one edges at each prefix. Each row contributes at most one horizontal crossing, and the partially processed column at most one vertical crossing. The row sweep gives the corresponding column bound. Each nonempty row and column contributes at least two perimeter edges; connectedness ensures the bounding-box spans have no missing row or column. Therefore the induced graph has cutwidth at most $p(S)/4+1$. The same bound holds for disconnected S by concatenating the orderings of connected components, and cutwidth cannot increase by deleting vertices or edges from a graph.

Suppose S1,S2 are two finite vertex sets with connected union U, and let $P=\max\{p(S_1),p(S_2)\}$. Let e1 count the edges between S1 and $S_2\setminus S_1$, and e2 the edges between S2 and $S_1\setminus S_2$. Write e=min(e1,e2). Process the cheaper set first and then the remaining vertices of the other set. This gives cutwidth at most $P/4+1+e$, using monotonicity under vertex deletion. Independently, $p(U)\le p(S_1)+p(S_2)-e_1-e_2\le2P-2e$: decomposing the sites into S1 only, S2 only, their intersection and the exterior, the difference of the sum of individual perimeters and the union perimeter equals e1+e2 plus the number of edges from the intersection to the exterior. The direct perimeter bound on U therefore gives cutwidth at most $P/2+1-e/2$. Taking the smaller of these two bounds for all e>=0 yields

$$
\boxed{w(U)\le 5P/12+1.}
$$

Indeed the two affine expressions intersect at e=P/6. The argument includes overlap of the two sets; disjoint ownership is not assumed.

Each short dual component of length l has a planar fill enclosed by a lattice cell rectangle with perimeter at most l. In a lifted closed Euler tour the number of steps in each coordinate direction is at least twice the span in that coordinate; the rectangle of primal cells bounded by the dual coordinate extrema has side lengths equal to these spans. This also bounds its area by $l^2/16$. Use such rectangles to cover C: on the event of two good aligned bilayers in Section 9.2, each neutral disagreement site is a minority site in BOTH transformed layers of exactly one of the two replicas. For each of those two layers select a short component whose fill covers the site. Collect the distinct occurrences, tagged by replica and transformed layer. For each mixed choice of one transformed layer in replica one and one in replica two, the chosen rectangles cover all of C. Discard any rectangle contained in another (keep one representative of equal rectangles). The remaining rectangles still cover C, all meet C, and their union is connected. On the event of component diameter at most d and original contour cutoff b with $d+b=o(n)$, they all lift together to a planar box around a chosen site of C, without any wraparound edge identification.

For a mixed cover let $P_i$ be the total contour length of its retained rectangles tagged by replica i. The perimeter of the union of rectangles of replica i is at most $P_i$. By the union cutwidth inequality and monotonicity for the covered component C,

$$
w(C)\le (5/12)\max(P_1,P_2)+1.
$$

Suppose $w(C)>w$. Every mixed cover must have some replica total length greater than $12(w-1)/5$. Call a replica-layer choice high if it attains such a length in at least one mixed cover using that layer. If each replica had a non-high layer, the mixed cover choosing those two layers would contradict the displayed inequality. Thus some one replica has BOTH its layers high. There exist two mixed covers whose union contains a specified family of contour occurrences in that replica of total length greater than $24(w-1)/5$, summing the distinct layer tags. This is the reason to use both physical layers rather than a one-layer defect bound.

### 10.4 Count the necessary rectangle certificates

We supply an explicit, deliberately conservative entropy bound. A family of distinct tagged short wall components, whose cell rectangles form a connected nearest-neighbor union and no rectangle is contained in another, is rooted at a specified primal site lying in some rectangle. Write L for the sum of their lengths, r for the number of members. We count at most $256^L$ such families, including all four possible replica-layer tags. Here is a coding proof. Choose a spanning tree of the rectangle adjacency graph, rooted at a rectangle covering the specified site. Adjacent incomparable rectangles have boundary sites either coincident or nearest neighbors: for intersecting axis-aligned integer rectangles neither containing the other, their boundary lines intersect on lattice sites; for disjoint nearest-neighbor rectangles use facing boundary sites. Degenerate one-cell widths are covered by declaring all their sites boundary. This gives attachment sites on the parent boundary and an offset with at most five possibilities to the child boundary. Each parent of length l has at most l boundary sites. Order children by these attachment indices, breaking ties deterministically. The number of nondecreasing sequences of k indices is at most $2^{l+k}$. The product over parents is at most $2^{L+r}$.

For a short component of length l, the number of planar translation classes is at most $4\,3^{l-1}$ by a deterministic Euler tour starting at a canonical extremal vertex. Given the class, root placements containing the specified site are at most $l^2$, and child placements with the specified boundary site are at most l. Thus either type of placement has at most $8^l$ choices, since l>=4 and $l^2\le2^l$. On the torus all these counts remain upper bounds by projecting the lifted rectangle. There are at most $4^r$ ordered rooted tree shapes, at most $2^L$ length compositions summed over r, at most $4^r$ tag assignments, and at most $5^r$ offsets. Multiplying gives an upper bound $32^L160^r\le128^L$ since $r\le L/4$; the stated $256^L$ leaves room for harmless encoding choices. The code determines every component and its placement, even if different codes represent the same family. No factor exponential in a rectangle's area is used. Removing contained rectangles is essential to boundary rather than area anchoring.

For two such mixed cover families rooted at the same site, of summed lengths S (counting occurrences in both covers), there are at most $512^S$ codes by summing over the two length allocations. Their distinct tagged union has total length at least S/2. Hence the larger of the two replica union lengths is at least S/4. If the two covers witness cutwidth greater than w as above, that larger length M also exceeds $24(w-1)/5$. In the joint inclusion bound of section 10.2 use

$$
A^{-M}\le A^{-(21/5)(w-1)}A^{-S/32},
$$

splitting off 1/8 of the exponent for counting and using $(7/8)(24/5)=21/5$. For $A\ge2^{320}$, $512 A^{-1/32}\le1/2$. Sum the geometric code bound over S<=n using the local canonical transfer, and over S>n using the weaker transfer factor n; the latter contributes an extra factor at most $n2^{-n}$. Union over the n^2 possible roots proves

$$
\Pr_{\rm aligned}(\exists C:w(C)>w,\ 
\text{both bilayers good},\ \max_C\mathrm{diam}(C)\le d)
\le C_A n^2 A^{-(21/5)(w-1)}(1+n2^{-n}).
$$

This bound does not assume independence of replica contours. All families counted in the bound are necessary finite occurrence certificates, not hypothetical configurations drawn from an independent gas. The stronger ordering threshold is used solely to dominate our very coarse combinatorial code count.

### 10.5 Close the neutral-state descent at fixed stronger ordering

Take $d_n=\lceil(\log n)^2\rceil$, $s_n=(2d_n+1)^2$, and $w_n=\lfloor(49/100)\log n/\log A\rfloor$, for all sufficiently large n at each fixed $A\ge2^{320}$. The diameter tail in Section 9.4 at d_n and the exceptional good-bilayer estimate give superpolynomially small probabilities; on the diameter event every component has size at most s_n. The stronger cutwidth bound gives $P_{\rm bad}=O_A(n^{-29/500})$, because $(21/5)(49/100)=1029/500$. The energy prefactor in Section 10.1 is at most $C_A(1+\log n)^4 n^{-1/25}$. Consequently for any sequence of layer-even real observables with bounded diffusive Dirichlet energy and bounded fourth moment,

$$
\boxed{
\mathbb E\,\mathrm{Var}(f_n\mid q)
\le C_A(1+\log n)^4 n^{-1/25}\langle f_n,L_nf_n\rangle
+C_A n^{-29/1000}\|f_n\|_4^2 \longrightarrow0 .
}
$$

This closes the large-component obstruction in the stronger explicit fixed-temperature regime. The bound applies to the full physical generator, with arbitrary numbers of interacting defects and all rungs. It is not a uniform Poincare bound for arbitrary normalized rare-event observables; the fourth moment condition is material. The exponent margin comes from using the union geometry and both physical layers, and removing the collision conditioning penalty for small contour certificates. Merely increasing the earlier block size would not have produced it.

For the actual normalized density wave Z, let $K_q$ denote conditional expectation given the entire conserved charge field (no neutral boundary variables). For each fixed z>0 the full physical resolvent $f_n=(L_n+z)^{-1}Z_n$ is layer-even, has energy at most $1/z$, and has fourth norm at most $\|Z_n\|_4/z$ by Markov contraction. WP57 bounds the latter uniformly at fixed A. The new result thus proves $\|(1-K_q)f_n\|\to0$. More directly the density prediction at any bounded diffusive time satisfies

$$
\boxed{
\sup_{0\le t\le T}\|(1-K_q)e^{-tL_n}Z_n\|\longrightarrow0 .
}
$$

For t>0 the function $e^{-t\lambda}$ on the nonnegative spectral half-line vanishes at infinity and can be uniformly approximated by finite linear combinations of $(z+\lambda)^{-1}$ with z>0. To see this, these functions separate points of the one-point compactification together with constants, and their products lie in the uniform closed linear span by the resolvent difference identity and the coincident-parameter limit. Stone-Weierstrass and the vanishing at infinity give the assertion. The norm of Z is one and the projection is a contraction, so this proves convergence at each t>0. At t=0 the observable is already charge measurable. The spectral bound $\|(e^{-tL_n}-e^{-sL_n})Z_n\|^2\le a_0|t-s|$ from the uniform bare energy gives equicontinuity and hence uniform convergence on bounded time intervals. Alternatively, for each fixed time the bounded-energy and fourth-moment hypotheses apply directly to $e^{-tL_n}Z_n$, by energy and Markov contraction; their uniform bounds actually give the same polynomial conditional variance estimate for all t>=0. This direct argument is sufficient and does not require the resolvent approximation.

In particular the charge-compressed physical propagators compose on this density orbit up to an error tending to zero:

$$
\|K_q e^{-(t+s)L_n}Z_n-K_q e^{-tL_n}K_q e^{-sL_n}Z_n\|
\le \|(1-K_q)e^{-sL_n}Z_n\|\to0 .
$$

This is a concrete observable-specific dynamical descent: the entire initial neutral configuration, including its boundary signs, can be forgotten when predicting the linear density observable. It does not establish a charge-only Markov generator on arbitrary charge functions, a zero-probe effective Schur complement, a scalar autonomous density mode, or a Gaussian dynamical limit. In particular a nonzero fixed-positive-probe response gap can still arise from the collective charge field itself. The original A>=1024 range below the stronger threshold remains open for full neutral elimination. The threshold is enormous and is an existence bound of this elementary counting proof, not a proposed physically realistic operating temperature. The result is an internal analytical candidate, not independently certified.


## 11. Collective charge descent: cluster polarization and the conservation bridge

Internal analytical candidate. Protected base 5ca327f09a8a3256287fd37619339fb4f074380a; Section 10 admitted by PR #4290, merge abc04e683f245a1f36cc52acac452a211a80674c. The SPS instrument is the exact support/sign factorization and the conservation constraint on replica exchanges. We isolate a class of charge correlations that cannot generate finite-rate memory independently of the reduced charge variables, and identify the balance relation which prevents the neutral component-flip argument from closing collective transport. All bounds in Sections 11.1–11.4 hold for each fixed A>=1024, with no assumption of global dilution. Joint elimination of neutral signs uses the stronger Section 10 threshold.

### 11.1 Exact conditional charge graph

Write the physical bits as x,y and set q=x+y-1, h=x-y. The map is a bijection between the four cell states and the four possibilities (q,h)=(1,0),(-1,0),(0,1),(0,-1). The aligned-bond exponent is exactly $1+q_iq_j+h_ih_j$ on each cell edge. The physical count constraint is $\sum_i q_i=0$. If S is the support of q, the equilibrium law conditional on S is a product of the charge Ising law on the induced graph S with total sign sum zero, and the unrestricted neutral Ising law on the complementary induced graph. Indeed the interactions across the cut between S and its complement vanish, and the count constraint depends only on q. This is an exact conditional factorization, not independence of S and the signs.

Let C range over the connected components of S, and define the component charge $Q_C=\sum_{i\in C}q_i$. Conditional on S and all Q_C, the charge sign laws on the different components are independent; each has weight proportional to $A^{\sum_{\{i,j\}\subset C}q_iq_j}$ in the sector with its prescribed sign sum. The remaining condition on their totals is $\sum_C Q_C=0$; feasible individual totals have the parity of |C| and magnitude at most |C|.

For an integer b>=1, let $\mathcal B_b$ retain S, all component charges, and the exact charge signs of components with more than b sites. Let $\mathcal H_b$ also retain the entire neutral field h. Write $K_b,K_b^h,K_q$ for conditional expectations onto these respective information spaces (the last onto the full q). Then the exact conditional factorization gives

$$
K_qK_b^h=K_b^hK_q=K_b.
$$

For fixed S and retained component data, averaging h and the remaining charge sign arrangements are integrations in two independent variables. In particular, for every f,

$$
\|(1-K_b)f\|^2\le \|(1-K_q)f\|^2+\|(1-K_b^h)f\|^2.
$$

This commutation supplies the compatibility needed for joint descent. Neither the fraction of the discarded sites nor separate approximation estimates alone would imply it for arbitrary information spaces.

### 11.2 Physical elimination of small-cluster charge polarization

On a connected charge component with k sites, the variance in its fixed-sign-count uniform measure is bounded by $2k^4$ times the sum of the expected squared differences under adjacent sign exchanges. For proof, apply an independent uniform random permutation to the configuration. The initial and permuted configurations are independent uniform sign arrangements. Resolve each permutation deterministically into at most k transpositions, and each transposition into at most $2k-3$ adjacent transpositions on a fixed tree path (the trivial k=1 sector has zero variance). The total path length is at most $2k^2$. For a fixed permutation each intermediate arrangement is uniform. Telescoping Cauchy-Schwarz in the half mean-square difference of the independent endpoints gives the stated bound. The ratio of the maximal and minimal Gibbs densities relative to this uniform measure is at most $A^{2|E(C)|}\le A^{4k}$, since the induced square-lattice graph has degree at most four. Comparing both the variance (minimize over constants) and the exchange energy yields a conditional Gibbs variance bound with coefficient $2k^4 A^{4k}$. Singleton sign sectors and sectors with all signs equal contribute zero.

A sign exchange across an edge with two opposite charges is implemented by exactly two actual physical exchanges on that cell edge: first swap the upper bits, then the lower bits. The intermediate cells are neutral with opposite h signs; the endpoint has the two charge signs interchanged and the original support and neutral field restored. Each physical step preserves total particle count and changes at most six alignment bonds; its active heat-bath rate is at least $1/(1+A^6)$, and the initial-to-intermediate Gibbs probability ratio is at most $A^6$. For a specified edge the intermediate map (upper swap) is an involution, so it is injective on the selected initial configurations.

Let $J_b(f)$ be the sum over unoriented cell edges of the equilibrium squared endpoint differences of these two-exchange paths, restricted to opposite-charge edges of components of size at most b. Cauchy-Schwarz on the two steps, the rate lower bound, and the injective first-step map imply

$$
J_b(f)\le
\frac{4A^6(1+A^6)}{n^2}\langle f,Lf\rangle .
$$

Indeed the first steps use only upper bonds, the second only lower bonds. After the probability comparison, both sums are bounded by the full physical Dirichlet form with its factor one half over configurations and unoriented physical bonds. Dropping the other restrictions can only increase the bound. No condition on h is imposed on the intermediate configuration. The two-exchange path is a comparison device, not an extra physical clock.

Tensorize the conditional variance on the independent small charge components, holding $\mathcal H_b$ fixed, then integrate. The preceding bounds give the uniform estimate

$$
\boxed{
\|(1-K_b^h)f\|^2\le
\epsilon_{n,b}\langle f,Lf\rangle,\qquad
\epsilon_{n,b}=\frac{8b^4 A^{4b+6}(1+A^6)}{n^2}.
}
$$

This applies to every real observable, without a fourth-moment restriction, any number of components, and all charge/neutral configurations. Set $b_n=\max(1,\lfloor\log n/(4\log A)\rfloor)$ for fixed A>=1024. Then b_n tends to infinity and $\epsilon_{n,b_n}=O_A((1+\log n)^4/n)$. In particular the actual density prediction $e^{-tL}Z$ has bounded energy at all t>=0, so its dependence on small-component internal charge arrangements, given the retained support, charges and h, tends to zero uniformly in time. The estimate does not eliminate exact signs on the larger components, and does not suppress collisions, pair creation or annihilation in the actual dynamics.

### 11.3 Rooted charge-component moments and the initial density

The preceding theorem retains exact signs on large components without demanding a high-probability absence of every large component in the material. Here we control their expected occupied fraction and the initial density's sensitivity to internal polarization, using the actual canonical contour probabilities.

For a charged site i let $R_i=\max_{j\in C_i}\mathrm{dist}(i,j)$, where dist is ambient periodic lattice distance and C_i its charge component; set R_i=0 for neutral sites. On the good-bilayer event of Section 9.2 (complement probability p_*), the transformed layers have the same exterior orientation. Each charged site is a minority site in exactly one transformed layer. A nearest-neighbor path in S from i to a site at distance at least d can therefore be covered by a chain of short contour fills tagged by the two transformed layers. Take a simple chain of distinct tagged occurrences from a fill covering i to a fill covering the endpoint, consecutive fills intersecting or being adjacent. Its total length T is at least 2d, by the fill diameter bound of Section 9.4. The rooted tilted count in that section, with the two tags now the two physical transformed layers rather than replicas, bounds the sum of $8^{-T}$ over all such chains by the same finite constant. No union over all root sites is necessary.

The local canonical inclusion bound in Section 10.2 gives probability at most $C_A A^{-T}$ for each specified tagged family with T<=n, and $C_A n A^{-T}$ for larger T. These estimates apply without independence of the two transformed layers after conditioning. Thus for integers d>=1,

$$
\Pr(R_i\ge d)\le
p_*+C_A(8/A)^{2d}+C_A n(8/A)^n.
$$

The last term uses the same tilted count and T>n. The ambient radius is at most n, and p_* decays faster than every inverse power of n. Summing tails proves $\sup_{n,i}\mathbb E(1+R_i)^k<\infty$ for every fixed finite k (absorb the finite initial sizes into the constant). Since $|C_i|\le(2R_i+1)^2$, the expected fraction of all cells lying in components with size greater than b_n tends to zero; explicitly it is bounded by $C_A e^{-c_A\sqrt{b_n}}+p_*+C_A n(8/A)^n$ with adjusted constants. At fixed A, this does not assert that no such components occur anywhere.

Let $\mathcal B_\infty$ retain just S and all Q_C, without any exact individual sign data, and denote its conditional expectation by $K_\infty$. The initial density Z itself admits a stronger static bound

$$
\|(1-K_\infty)Z\|^2\le C_A/n^2.
$$

To prove it, use conditional independence of the component sign laws. On C subtract the constant Fourier weight at any deterministic site of C times Q_C from its weighted charge sum. The remaining absolute value is bounded by $C|C|d_C/n^2$, where d_C is the ambient diameter, because the Fourier weights in Section 1 have nearest-neighbor difference bounded by $C/n^2$. The conditional variance is at most its squared bound. Sum over C and average, using $d_C\le 2R_i$ and $|C|\le(2R_i+1)^2$ for every i in C. The sum of $|C|^2d_C^2$ is bounded by $C\sum_i(1+R_i)^4$, with expectation $O_A(n^2)$. Divide by the WP57 positive susceptibility floor. This proves the static claim even for the large clusters; it does not prove the analogous bound after applying the physical semigroup. In particular the vanishing fraction of sites in large clusters cannot simply be discarded from a dynamical sufficiency argument.

### 11.4 A probe-independent energy for polarization elimination

There is also a direct variational descent for the physical Laplace response, without a general Markov closure. Let K=$K_b^h$, $\epsilon=\epsilon_{n,b}$, and define the effective nonnegative quadratic form on its retained range by

$$
\mathcal E_K(u)=\min_{Kg=0}\langle u+g,L(u+g)\rangle.
$$

The minimum exists uniquely since Section 11.2 bounds L below by $1/\epsilon$ on the discarded range. Its minimizing lift satisfies $\|g\|^2\le\epsilon\mathcal E_K(u)$. Let $T_K$ be the self-adjoint operator of this quadratic form in the retained Hilbert space. Write $Z_K=KZ$. For z>0 define $c_K(z)=\langle Z_K,(T_K+z)^{-1}Z_K\rangle$ and $c_L^K(z)=\langle Z_K,(L+z)^{-1}Z_K\rangle$. The variational formula for the inverse quadratic form, orthogonality of the retained and discarded vectors, and the bound on the minimizing lift show

$$
\frac{c_K(z)}{1+z\epsilon}\le c_L^K(z)\le c_K(z).
$$

The upper bound drops the discarded mass term; for the lower bound restrict to the minimizing lift of u and bound its energy-plus-mass by $(1+z\epsilon)(\mathcal E_K(u)+z\|u\|^2)$, then optimize over u. In particular $0\le c_K-c_L^K\le\epsilon\|Z_K\|^2$. The source difference satisfies $|\widehat c-c_L^K|\le 2\|(1-K)Z\|/z\le 2\sqrt{\epsilon a_0}/z$, where $a_0$ bounds the bare density energy. With b=b_n, the effective response after normalizing its projected source (when nonzero) thus agrees with D_n(z) up to $O_{A,z}(\sqrt{\epsilon_{n,b_n}}+\epsilon_{n,b_n})$. This follows by the lower bound $\widehat c\ge1/(a_0+z)$, $\|Z_K\|^2\to1$, and inversion on a fixed compact positive probe interval. The effective quadratic form does not depend on z. Thus small-cluster internal polarization can be eliminated at this level with vanishing frequency-dependent error at every fixed A>=1024. The remaining effective response can still depend on z, and $T_K$ is not asserted to generate a charge-cluster Markov process.

### 11.5 Collective memory is carried by the remaining charge variables

For fixed $A\ge2^{320}$ combine Sections 10.5 and 11.2 using the commuting projection relation of Section 11.1. For any sequence of layer-even observables of bounded diffusive energy and bounded fourth moment,

$$
\|(1-K_{b_n})f_n\|^2\le
C_A\big[(1+\log n)^4(n^{-1/25}+n^{-1})\langle f_n,Lf_n\rangle
+n^{-29/1000}\|f_n\|_4^2\big].
$$

For the actual density orbit this tends to zero uniformly over t>=0 by energy and Markov contraction. All neutral signs and the internal sign arrangements of the small charged components may be omitted jointly for this prediction; support, component net charges, and the exact signs of large components remain.

There is an exact observable-specific memory identity that makes this reduction actionable. Define the normalized variational optimizer $v_n(z)=(L+z)^{-1}Z/\widehat c(z)$ and $g_n(z)=v_n(z)-Z$. Differentiating the full physical Laplace response and using $\langle v_n,Z\rangle=1$ gives

$$
D_n'(z)=\|v_n(z)\|^2-1=\|g_n(z)\|^2.
$$

No limit or derivative interchange is needed. The energy and fourth norm of g_n are bounded uniformly on any compact positive probe interval: the optimizer has $(L+z)$ energy $1/\widehat c(z)\le a_0+z$, and its fourth norm is at most $(a_0+z)\|Z\|_4/z$ by Markov contraction and the susceptibility and moment bounds. It is layer-even, as are Z and the full physical generator. Therefore

$$
\boxed{
D_n(z_2)-D_n(z_1)=
\int_{z_1}^{z_2}\|K_{b_n}g_n(z)\|^2\,dz+o(1)
\qquad (0<z_1<z_2,\ A\ge2^{320}).
}
$$

The error is bounded by the integrated squared norm of the discarded correction, hence tends to zero by the preceding quantitative estimate. At every fixed A>=1024 the same identity with vanishing error holds with $K_{b_n}^h$ instead, by Section 11.2 alone. Thus a surviving finite-rate memory witness in the stronger ordered regime must be realized by a function of the retained charge-cluster variables, not by independent microscopic neutral or small-cluster polarization information. Equivalently the remaining integral must vanish to close that memory criterion. This is a reduction of the *actual full response*, not a claim that the remaining integral vanishes.

### 11.6 The collective obstruction: replica component labels are constrained by charge balance

Fix a support S of positive equilibrium probability and draw two independent charge configurations q,q' from the conditional canonical charge law on S. Let D be their disagreement set, decomposed into connected components on S. On each such component the two signs are opposite. The same product-Gibbs edge cancellation as in Section 9.2 shows that exchanging whole disagreement components preserves the unconstrained pair weight. However the pair has to remain in the canonical sector. Because both initial totals are zero, the sum of signs on agreement sites is zero and the sum of q signs over D is zero.

Choose one reference sign assignment on each disagreement component and let $a_C$ be its sum on C. In the component-swap orbit the possible first-replica disagreement signs have labels $\ell_C$ in {-1,1}. The canonical pair law, conditional on the orbit, is exactly uniform on the feasible labels

$$
\boxed{\sum_C a_C\ell_C=0.}
$$

The second replica automatically satisfies the same charge constraint. If the component totals Q_C of the original support are also fixed identically in both replicas, the condition holds separately inside every original support component. The edge cancellation is unchanged. A disagreement component of zero imbalance can be flipped independently; a nonzero imbalance in general cannot. For an explicit adverse case, take two nonadjacent charged sites with q=(1,-1), q'=(-1,1). The two singleton disagreement components have reference imbalances 1,1; exactly the two opposite label assignments are feasible. Their label covariance is -1, not zero, irrespective of A. This configuration illustrates the conservation constraint, not a macroscopic finite-rate witness.

This is the precise structural difference from the neutral-state descent: geometric disconnectedness does not imply independent component transformations. The allowed exchanges form a weighted balance slice of the component-label cube, rather than the full product cube. A physical implementation of a simultaneous compensating flip between distant components must transport conserved charge, and its conductance is not controlled by the local two-exchange polarization paths. The remaining collective target is to bound those compensating transfers, including support changes, splitting and merging of clusters, in the full physical generator. The net charge is the necessary jointly conserved information; neither a local-gap argument nor a product-orbit variance argument can simply discard it. The example does not establish slow propagation; it identifies exactly where a new transport estimate is required.

No scalar autonomous density law, arbitrary charge-cluster Markov closure, fixed-A memory decision or independent certification is claimed. The stronger ordering threshold for joint neutral elimination has not been improved. The present advance proves a uniform physical polarization replacement on the entire original ordered range, a probe-independent energy comparison, and a charge-cluster localization of the remaining memory witness in the stronger regime.


## 12. Compensating charge transport: bounded-disturbance relays and mesoscopic reservoirs

Internal analytical candidate. Protected starting revision 88e1841cc97faf6ef5c5c9d73884b17f6dbdb98f. Section 11 admitted by #4319, merge 2aebdfa570c726a06ae2c806baf92782d211884e. All limits below fix A>=1024 first. SPS instrument: replace a distant compensating transformation by a relay that transports a discrepancy while restoring the intervening material. A bounded physical energy barrier, by itself, does not establish conductance; the proof also controls the multiplicity of the relay encoding. The resulting estimate eliminates the relative signs of isolated charges within almost-macroscopic blocks, conditional on their block net charges and the remaining data. It does not decide transport between the blocks.

### 12.1 Binary relay lemma

Consider a simple nearest-neighbor cell path with vertices indexed 0 through l, with distinct endpoint bits in one physical layer. Orient the path so the initial bit at 0 is 1 and that at l is 0. List all initial zero positions in increasing order, ending at l. Start with p=0. For each next zero position r, apply adjacent exchanges in the order r-1,r-2,...,p, where index j exchanges vertices j and j+1. Set p=r and continue.

At the beginning of a segment, the current word agrees with the original word except that the endpoint 0 and the previously reached zero p have interchanged their bits (no change if p=0). The segment moves a vacancy left through an interval of ones and finally transfers the excess from p to r. Each step is an active exchange 10 to 01. Thus each path edge is used exactly once, the final word interchanges just its endpoint bits, and all intermediate words differ from the original at at most four sites. More explicitly, immediately before processing j in [p,r-1], the disagreement set with the original word is the symmetric difference of the pairs {0,p} and {r,j+1}, treating a coincident pair as empty. This proves the assertion also at the segment boundaries. Equal endpoints require no operation.

In particular the map from an original word to its intermediate word, at a fixed directed edge and fixed indices p,r, is injective: invert the indicated bit flips. It is important to retain this encoding; bounded disturbance alone does not bound the number of paths through a physical transition.

### 12.2 Physical compensating exchange of distant opposite charges

Use the binary relay first in the upper layer, then in the lower layer, between two cells a,b with opposite charges. Both layers initially have the same endpoint bits, so their relay orientation agrees. The endpoint configuration has the two whole cell states interchanged, all other bits restored, and the neutral field unchanged. Every intermediate state is in the actual physical count sector. There are exactly 2l active exchanges. At any stage at most six physical bits differ from the initial configuration (two from the completed upper relay and at most four in the lower relay). Consequently the initial-to-intermediate equilibrium weight ratio is at most A^24, since each changed bit meets at most four intralayer bonds. The actual heat-bath exchange rate is at least 1/(1+A^6).

For any fixed simple cell path of length l, let T_ab be the interchange of the two whole endpoint cell states. At a fixed path edge, layer and orientation, the initial configuration is determined by the intermediate configuration and p,r, by Section 12.1 and the known completed upper interchange in the lower stage. Thus the multiplicity is at most 2(l+1)^2 including both orientations. Telescoping Cauchy-Schwarz and this injection give, for every real f,

$$
\mathbb E[\mathbf1_{\{q_aq_b=-1\}}(f(T_{ab}X)-f(X))^2]
\le 4l(l+1)^2 A^{24}(1+A^6)
\sum_{e\in\mathrm{path},\,s=1,2}\mathbb E[c_{e,s}(\Delta_{e,s}f)^2].
$$

The terms on the right are physical rates and physical exchanges in the full equilibrium, not a new effective dynamics. In particular the energy factor is independent of separation. This comparison by itself has a cubic path-length overhead; it is not a sharp diffusive moving-particle bound.

### 12.3 Equilibrium anchors reduce relay congestion

Fix R and define G_R to be the event that every cyclic straight interval of R cells in either coordinate direction contains a neutral cell with h=+1 and a neutral cell with h=-1. Take R<=n. The event depends only on the full neutral field h and is invariant under exchanges of the signs of charged endpoints. On this event every straight segment of R cells contains both bit values in both physical layers.

Let c=(1+A^4)^(-1). In the unconditioned physical product of the two Ising layers each physical bit, conditional on all other bits, has each value with probability at least c. Specifying any two bits at one cell therefore has conditional probability at least c^2 given the rest of the cells. Sequential conditioning along an interval bounds the probability of missing a specified neutral orientation by (1-c^2)^R. A union bound over the two orientations and the 2n^2 cyclic intervals, followed by division by the count-collision probability (at least c_A/n by WP57), gives

$$
\pi_n(G_R^c)\le C_A n^3 e^{-c^2 R}.
$$

This proof is in the unconditioned product before count conditioning; it does not assume uniform canonical single-cell conditional probabilities.

For a Manhattan path with one turn and no repeated vertices, on G_R a run of identical initial bits in either layer has length at most 2R (split the run at the turn). For every relay segment above, r-p<=2R+1. Thus the p,r possibilities at a fixed edge are bounded by (2R+2)^2. Restricting only the initial configurations to G_R, and using the same injection into unrestricted physical intermediate states, improves the preceding estimate to

$$
\mathbb E[\mathbf1_{G_R}\mathbf1_{\{q_aq_b=-1\}}(f(T_{ab}X)-f(X))^2]
\le 4l(2R+2)^2 A^{24}(1+A^6)
\sum_{e\in\mathrm{path},\,s=1,2}\mathbb E[c_{e,s}(\Delta_{e,s}f)^2].
$$

The upper relay changes only upper-layer bits, so the original lower-layer anchor pattern remains valid at the beginning of the lower relay. No anchor condition is imposed on intermediate states. This is the equilibrium-weighted congestion improvement: the path length still appears through Cauchy-Schwarz, but its possible reconstruction indices are controlled by R rather than by the full separation.

### 12.4 Isolated charge reservoirs

Partition the torus into disjoint rectangles with both side lengths between b and 2b, for b<=n/2. For example partition each cyclic coordinate into floor(n/b) intervals, distributing the remainder among them. Let I_B be the charged cells in block B whose four neighbors are neutral (global singleton charge components). Their positions are determined by charge support S. Let M_B=|I_B|, and retain their signed net charge J_B=sum_{i in I_B} q_i. Define information H_iso to consist of S, h, every nonisolated charge sign, and all J_B. Let K_iso be its conditional expectation.

By the exact conditional factorization in Section 11.1, given H_iso the signs on I_B are independent between blocks, and in each block are uniform on the binary slice with that prescribed sign sum. This holds even if an isolated site is near a block boundary because it has no charge interaction edges anywhere. It does not assume an independently sampled charge support.

For a uniform binary slice on M sites (M>=1), the following elementary complete-graph inequality suffices:

$$
\mathrm{Var}(F)\le M^{-1}\sum_{i<j}\mathbb E[(F\circ T_{ij}-F)^2].
$$

Here T_ij exchanges two bits. For M=1 or a constant-count singleton sector the variance is zero. For induction average the conditional variance decomposition over a uniformly chosen site i. The conditional variance contribution, using the (M-1)-site inequality, is bounded by (M-2)/(M(M-1)) times the full pair sum. If the fraction of ones is p=k/M with 0<k<M, couple the two conditional laws at i by taking a uniform configuration with bit i equal to one and swapping i with a uniformly chosen zero. The result is uniform conditional on bit i equal to zero, by counting preimages. Jensen gives the variance of the two conditional means bounded by p(1-p) times the coupled squared difference, or (1/(2M)) times the sum of the unconditional squared swap differences over partners j. The factor one half follows by exchange symmetry of the uniform law. Averaging over i bounds this second contribution by 1/M^2 times the full pair sum. The sum of the two coefficients is at most 1/M. This proves the claimed inequality, without a spectral-gap assumption.

We also need a lower bound on M_B holding simultaneously in all blocks with high equilibrium probability. In the interior of each block choose disjoint crosses of five cells, centered on sites spaced three apart in each coordinate. For all sufficiently large b the number N_B of crosses is at least b^2/100. Prescribe on a cross one positively charged central cell and neutral h=+1 on all four neighbors. Under the unconditioned product, every such event has conditional probability at least p_A=c^10 given all exterior bits, by finite energy applied to its ten specified physical bits. The success indicators need not be independent: iterating the conditional exponential-moment bound gives

$$
\Pr\left(\sum_{j=1}^{N_B}Y_j<p_A N_B/2\right)
\le e^{-p_A N_B/8}.
$$

Indeed use Markov on the exponential with parameter -1, and 1-e^(-1)-1/2>1/8. Each success certifies a distinct isolated charged cell. Applying the canonical count division and the union bound over blocks gives

$$
\pi_n(G_{\rm res}^c)\le C_A n^3\exp(-p_A b^2/800),\qquad
G_{\rm res}=\{\text{all }M_B\ge p_A b^2/200\}.
$$

Both G_res and G_R are H_iso measurable. These extraordinarily conservative finite-energy constants suffice asymptotically at each fixed A; they are not useful onset estimates for practical sample sizes.

### 12.5 Mesoscopic compensation theorem

Write G=G_R intersect G_res and delta=pi_n(G^c). On G, apply the slice inequality and tensorize over blocks conditionally on H_iso. Only opposite-charge endpoint swaps matter. For an ordered pair of cells in a block, route horizontally in the start row and then vertically in the destination column. Choose an arbitrary deterministic ordering of endpoints for unordered pairs. Paths stay in the block, have length <=4b, and any fixed horizontal or vertical edge occurs in at most (2b)^3 of these paths: for a horizontal edge the start row is fixed and the two columns and destination row vary, and the vertical case has fixed destination column. This counts all ordered cell pairs, hence bounds the restricted pairs as well.

Integrate the conditional variance inequality on G, use M_B>=p_A b^2/200, drop the reservoir and isolated-endpoint restrictions after applying the relay comparison, and sum over disjoint blocks. On G^c the integrated conditional variance is at most E[1_{G^c}f^2] because G is retained. The full physical Dirichlet energy is n^2/2 times the sum of rate-weighted squared physical jumps, including rungs. We conclude that for all real f,

$$
\boxed{
\|(1-K_{\rm iso})f\|^2
\le C_A\frac{b^2(R+1)^2}{n^2}\langle f,Lf\rangle
+\|f\|_4^2\sqrt{\delta},
}
$$

where delta is bounded by the sum of the two preceding exceptional probabilities. The constant is independent of n,b,R at fixed A. This controls compensating rearrangements between disconnected singleton components using actual physical exchanges that may transiently change charge support and neutral signs. It is not a restriction of the full material to configurations with isolated defects only.

Take R_n=ceil((log n)^2) and b_n=floor(n/(log n)^3) for sufficiently large n. Then R_n<=n, b_n grows, and delta decays faster than every inverse power of n. The energy coefficient is O_A((log n)^(-2)). Thus every bounded-energy, bounded-fourth-moment family has vanishing discarded variance, and in particular the actual density semigroup orbit and each compact-positive-probe normalized resolvent correction have this property, uniformly over the indicated times or probes. The block count is O((log n)^6), although the remaining support and nonisolated signs are still extensive. The initial signs of isolated charges within each block, even when separated by distances of order n/(log n)^3, need not be retained individually for this prediction.

### 12.6 Compatibility and remaining material boundary

Combine K_iso with Section 11's polarization projection retaining S,h, all component net charges and exact signs in larger components. They commute: conditional on S,h, the nonisolated component signs given their totals are independent of isolated signs given their block totals. Their joint projection retains S,h, nonisolated component totals, larger nonisolated component signs, and isolated block totals. At the stronger fixed A>=2^320, K_q also commutes with both, by the neutral/charge conditional factorization. Let P_res be the joint projection without h in this stronger regime. The squared error for commuting projections is at most the sum of their squared errors. Applying the estimates to g_n(z) of Section 11.5 gives

$$
D_n(z_2)-D_n(z_1)
=\int_{z_1}^{z_2}\|P_{\rm res}g_n(z)\|^2\,dz+o(1)
$$

for fixed positive probes. At every fixed A>=1024 the analogous conclusion retains h. These reductions concern the full material and do not assert a Markov process on the retained variables.

The new bound establishes that disconnected isolated charges can realize their required compensations with no distance-growing activation barrier, and can equilibrate relative signs throughout almost-macroscopic reservoirs on a vanishing diffusive timescale in the bounded-energy/variance sense. It does not establish scale-sharp conductance on macroscopic blocks: for b proportional to n the factor (R+1)^2 does not vanish, nor should the conserved density itself be eliminated by a fast-relaxation estimate at that scale. More importantly, the estimate holds conditional on the support and other charge information. It does not establish the replacement of charge-support motion, nonisolated component totals, or transfer between reservoir totals by a single constitutive coefficient. To decide finite-rate memory, the next step must control the current that changes those retained data, rather than further count isolated signs. No fixed-A transport closure, quantitative physically accessible onset, novelty adjudication or independent certification is claimed.


## 13. Support-changing two-reservoir transport by weighted checkerboard slices

Internal analytical candidate. Section 12 admitted via #4336, merge 8ac5a4b6ebdc109dd29e7af58527329198fac7be; protected starting revision 4a0a75c7c0ee3fded5106992a99cac74e3b4b76a. Fix A>=1024 before n tends to infinity. The SPS enrichment is to retain one entire checkerboard class temporarily, rather than freeze the charge support. The complementary class then has an exact weighted binary-slice law. We obtain a physical two-reservoir comparison that includes support-changing reactions and relative charge transfers, not just isolated-sign compensation. The new conditional estimates do not yet constitute the constitutive law for the full charge field.

### 13.1 Conditional weighted slice and a uniform comparison

For either checkerboard color iota on the even torus, freeze all bits on the other color. There are no intralayer interactions between sites of the free color and no vertical Gibbs interaction. Conditional on the frozen bits and the total number of particles on the free color, the free physical bits have law proportional to

$$
\prod_{j=1}^{N} w_j^{x_j}\ \mathbf1_{\{\sum_j x_j=k\}},
\qquad A^{-4}\le w_j\le A^4.
$$

Here w_j is A raised to the difference in aligned neighbor bonds for bit values one and zero. The same formula applies on any selected region of the free color when its exterior bits are fixed. The particle count k fixes the total charge on the selected cells but does not fix their support, number of charged cells, or neutral states.

Consider a comparison chain on the k-slice that at rate one for each unordered pair of distinct indices refreshes their occupations conditional on their sum. For active pairs the probability to transfer from occupied j to empty l is w_l/(w_j+w_l). Let r=(1+A^8)^(-1). This chain has spectral gap at least Nr in microscopic time, uniformly in the weight vector and k (singleton sectors require no gap).

Proof: for two configurations at exchange distance one, let a,b be the two discrepant indices. Match pair clocks by the permutation interchanging a,b. Common pairs outside a,b update identically. For a common empty index j, match the possible transfers from a to j and from b to j; for a common occupied index j, match transfers from j into the respective vacant discrepant index. The other matched pair clocks are inactive in both chains. At each of the N-2 active matched clocks use the same uniform random number to decide the two transfers, so both succeed with probability at least r, making the configurations coincide. A single success leaves distance one. For the pair a,b couple its conditional heat baths identically, yielding equality at rate one. The instantaneous coupling of adjacent states therefore never increases distance and coalesces at rate at least 1+(N-2)r. To infer the gap directly, take a nonconstant eigenfunction of the positive generator, and select adjacent states whose signed difference equals its maximum absolute adjacent difference d>0. Each coupled jump leaves the difference at most d, or zero at coalescence. The eigenvalue equation for this difference gives eigenvalue times d at least [1+(N-2)r]d. All nonconstant eigenfunctions are covered since the slice graph is connected, and 1+(N-2)r>=Nr. Reversibility with the displayed weighted law follows by the pair heat bath. Consequently

$$
\mathrm{Var}(f)\le\frac{1}{2Nr}\sum_{j<l}\mathbb E[(f(T_{jl}X)-f(X))^2].
$$

T_jl is an ordinary bit transposition. We used the upper bound one on the active comparison rates. In contrast to Section 12.4 this slice can move individual bits between cells and between layers. No isolated charge assumption, reservoir density lower bound or contour rarity is used here.

### 13.2 Physical realizations of cross-layer transfers

For two physical bits on distinct free cells a,b in the same layer, Section 12.1 gives a relay along a Manhattan path between them. Equal bits require no move. For different layers, use the conjugation identity: first interchange the two bits at cell b by a physical rung; then relay the endpoint transposition in the layer of a; finally interchange the two bits at b by a rung again. As a permutation this exchanges exactly the requested bits and restores every other bit, including the other bit at b. All operations preserve the full count, and an inactive exchange is omitted. If a=b use a single rung. For path length l there are at most l+2 active exchanges, and at most six bits differ from the initial configuration throughout: at most two from the first rung and four from the relay. The Gibbs comparison factor is at most A^24, as in Section 12.2. Each elementary active exchange has heat-bath probability at least r. Before a rung step the current state is a fixed permutation of the initial state, so reconstruction has no ambiguity. Before a relay step the initial state is recovered from the current state, the direction and p,r indices of Section 12.1 (where r in that section denotes an index, not the rate bound), and the fixed first rung permutation if present.

Define G_iota(R) by requiring that every cyclic straight interval of R cells contains among its frozen-color sites both bit values in each of the two layers. This condition is measurable in the frozen data. For the unconditioned physical two-layer product, finite energy gives probability at least c=(1+A^4)^(-1) of each value at a bit given all other bits. Iteration over the at least floor(R/2) frozen sites of an interval, a union bound over intervals, layers and values, and the canonical collision division of WP57 yield

$$
\pi_n(G_\iota(R)^c)\le C_A n^3\exp[-c\lfloor R/2\rfloor].
$$

The optional first rung only modifies the free endpoint b and hence never changes any anchor. On G_iota(R) the initial word for the relay has runs of identical bits of length at most 2R (the path has at most one turn). Its reconstruction indices have at most (2R+2)^2 possibilities per orientation at each path edge. As in Section 12.3 we restrict the initial configuration only; no condition is imposed on intermediate states. The path comparison, including the two possible endpoint rung steps, gives

$$
\mathbb E[\mathbf1_{G_\iota(R)}(f(T_{jl}X)-f(X))^2]
\le C_A(l+2)(R+1)^2
\sum_{e\in\mathcal P(j,l)}\mathbb E[c_e(\Delta_e f)^2].
$$

In this formula the path length l in the prefactor is the number of cell edges, independent of the bit-index notation. The set of physical bonds in the sum consists of the path in the layer of j and, for different layers, the rung at the destination cell. The bound uses telescoping Cauchy-Schwarz, the injective reconstruction just proved and the rate lower bound; at the destination rung count both possible visits. It also covers a same-cell transposition. Constants absorb the two orientations, two rung visits and the fixed A^24/r. No instantaneous rate of a fictitious distant exchange is asserted for the physical process.

### 13.3 One- and two-reservoir comparisons

Partition each cyclic coordinate into intervals of lengths between b and 2b, as in Section 12.4, with 2<=b<=n/8. A box U will be either a single block or the union of two adjacent blocks. These are rectangles of side lengths between b and 4b in periodic coordinates; choose a lift for paths within each rectangle. Write F_iota,U for the information consisting of every physical bit outside the free-color sites of U and the total number of particles in those free sites. Let K_iota,U denote conditional expectation onto this information. This retains the full total charge in U but not the separate totals on its constituent blocks, nor the local charge support on its free color.

The number N of free physical bits in U is at least b^2-1. Apply the weighted-slice inequality to its conditional law. Integrate over the anchor event (which is retained by this projection). Compare each transposition by the relay estimate. Use a deterministic horizontal-then-vertical path for an ordered pair of endpoint cells, so length is at most 8b. Each cell edge in U occurs in O(b^3) of these ordered paths: one endpoint's row or column is fixed and at most three coordinates vary. Each rung can be used in O(b^2) paths, since its destination cell is fixed. Including the two layer labels at each endpoint changes these counts by at most a factor four. The factor 1/N of the slice inequality and these path counts give

$$
\mathbb E[\mathbf1_{G_\iota(R)}\mathrm{Var}(f\mid F_{\iota,U})]
\le C_A b^2(R+1)^2
\sum_{e\ \mathrm{inside}\ U}\mathbb E[c_e(\Delta_e f)^2].
$$

The sum includes physical rungs. On the bad event, retained measurability bounds the integrated conditional variance by E[1_bad f^2], at most the fourth norm squared times the square root of its probability. Adjacent-box unions in the partition overlap with bounded multiplicity: each block belongs to at most four adjacent pairs. Therefore with the full diffusive Dirichlet form,

$$
\boxed{
\sum_{B\sim B'}\|(1-K_{\iota,B\cup B'})f\|^2
\le C_A\frac{b^2(R+1)^2}{n^2}\langle f,Lf\rangle
+C(n/b)^2\|f\|_4^2\sqrt{\pi_n(G_\iota(R)^c)}.
}
$$

The sum is over unordered adjacent block pairs. The same estimate holds with single blocks in place of pairs. For a single color, given its frozen complement and each block's free count, the conditional laws on different blocks are independent. Tensorization of the single-box estimate proves the corresponding bound for the squared error of the joint one-color projection, without requiring that adjacent-box projections commute.

Take R=ceil(24 c^(-1) log n), b=floor(n/(log n)^2), for all sufficiently large n at fixed A. The bad probability is O_A(n^(-9)), and the energy coefficient is O_A((log n)^(-2)); the block count is O((log n)^4). The total error on the right tends to zero for bounded diffusive energy and fourth moment. More generally b=floor(n/(log n)^(1+alpha)) for any fixed alpha>0 gives an energy coefficient O_A((log n)^(-2alpha)). These are asymptotic existence scales, not practical onset estimates; the constant in R can be extremely large.

This is a two-reservoir transport estimate rather than just independent sign compensation. It changes the charge support on the free checkerboard, including creating and annihilating charged cells and transferring their net charge between neighboring reservoirs. For example a bit transferred from a neutral cell to another neutral cell changes their charges to -1,+1; the conjugated relay realizes this by physical moves even when the two bits lie in different layers. The comparison does not freeze the intervening material along a path; it restores it only at the endpoint. It preserves the combined reservoir count, not each separate count.

### 13.4 Exact conditional thermodynamic force and the remaining transport problem

For two adjacent boxes, conditional on their exterior and frozen bits, let

$$
Z_B(j)=[t^j]\prod_{a\in B\ {\rm free}}(1+w_a t)
$$

where the product is over physical bits. Conditional on the combined free count k, the split count j has probability proportional to Z_B(j) Z_B'(k-j), where the prime on the block name denotes the neighboring block, not a derivative. These coefficient sequences are strictly positive on their feasible ranges. For the comparison complete-graph exchange process in the union, define the cross-box transition rates on the split count by conditional averaging of its actual pair heat-bath rates at each j. Call the rates u(j) for j to j+1 and d(j+1) for the reverse transfer. They obey exactly

$$
\frac{u(j)}{d(j+1)}
=\frac{Z_B(j+1)Z_{B'}(k-j-1)}{Z_B(j)Z_{B'}(k-j)}
$$

on every feasible neighboring pair, by detailed balance. This identifies the discrete chemical-potential difference for the comparison transfer. Moreover u(j) is at least r times the number of occupied bits in B' times the number of vacant bits in B, since these counts are fixed on the split sector. Analogously the reverse rate is bounded below by r times the corresponding reverse count product. These are explicit conditional conductances of the comparison chain; the physical energy controls this chain through Section 13.3. We have not identified these rates with the actual averaged physical interface flux or asserted that the physical dynamics is Markov on the split count.

The two-reservoir estimate applies uniformly to the full physical density semigroup orbit and normalized resolvent correction g_n(z) of Section 11.5 for z in a fixed compact positive interval. Their bounded energy and fourth moment are already established. Thus each such predictor is asymptotically insensitive, in aggregate squared conditional variance over adjacent pairs, to all support/sign/neutral rearrangements on either single checkerboard color of each adjacent union at fixed combined free count. This is a constraint on possible collective memory witnesses, now covering changes of support and exchanges of reservoir counts, not just isolated signs. It holds throughout A>=1024 and does not require Section 10's stronger neutral threshold.

The projections for the two complementary colors do not in general commute. The weighted law is a product only conditional on the frozen color, and even after fixing the full combined reservoir charge the two sets of frozen bits can carry shared information. Separate vanishing conditional errors do not imply vanishing error for their intersection uniformly in n. Also the diffusive constitutive coefficient requires an energy-controlled constitutive replacement, not just the conditional variance estimates for the predictor. At macroscopic b the comparison has a logarithmic loss, and the retained block charge itself must not be discarded by an instantaneous mixing assumption. The next concrete obligation is a quantitative overlap comparison on the two colors, restricted to the phase-even charge sector, or a direct two-color constitutive replacement for the actual interface current with no such assumption. No complete collective transport decision, independent certification, or identification of the physical coefficient is claimed.


## 14. Physical thermodynamic force and nondegenerate diffusive response without logarithmic loss

Internal analytical candidate. Section 13 admitted by #4348 (eed437a0c3e89cae7ce35a6f05398cb0c55e3ed5); protected starting revision b0797efafa9e6e8aae8d182a4a354289ee081f63. Fix A>=1024 before n tends to infinity. This section targets the actual physical response, not a new comparison-process constitutive coefficient. The SPS move is to descend a conditional Poisson solution as a flow, rather than transfer a worst-case Poincare inequality. This removes the logarithmic relay-congestion loss for a density source and proves strictly positive physical response at every fixed positive probe, and nonvanishing density spectral probability in a compact interval of finite positive diffusive rates. It does NOT prove that the physical response is independent of probe frequency.

### 14.1 Exact physical force under a spatial chemical-potential tilt

Write x_a for the physical bit at site a (including its layer). On an oriented physical bond a to b, let T_e be its exchange, c_e(X) the actual heat-bath exchange probability (take the active rate only), and J_e(X)=c_e(X)(x_a-x_b) the physical current. Set arbitrary positive fugacities t_a and tilt the equilibrium by the factor $\prod_a t_a^{x_a}$. Denote tilted expectations by E_t. Detailed balance of the original equilibrium pairs X and T_e X. For an active pair the ratio of their tilt factors, in the direction with x_a=1 and x_b=0, is exactly t_a/t_b. The equilibrium weights times their physical rates agree. Pairing their contributions therefore gives

$$
\boxed{
\mathbb E_t J_e
=\frac{t_a-t_b}{t_a+t_b}
\mathbb E_t[c_e\mathbf1_{\{x_a\ne x_b\}}].
}
$$

This is an exact instantaneous identity for the full physical generator in a tilted equilibrium initial distribution, including every defect interaction. It does not alter the physical transition rates. For t_a=exp(theta v_a), differentiation at theta=0 gives

$$
\left.\frac{d}{d\theta}\mathbb E_t J_e\right|_{\theta=0}
=\tfrac12(v_a-v_b)\mathbb E_\pi[c_e\mathbf1_{\{x_a\ne x_b\}}].
$$

For a cell chemical potential, v is the same on both layers, so rungs carry no mean charge force. The identity establishes the actual instantaneous force-mobility relation, not merely the comparison-chain detailed balance of Section 13.4. It gives neither the renormalized transport coefficient nor its persistence after the state evolves away from the tilted family. In particular its initial mobility is the bare jump activity; the previously proved positive microscopic current spectral mass shows why it cannot automatically be substituted for the relaxed mobility.

### 14.2 A conditional source of macroscopic density variance

Let K_iota now be the conditional expectation given the entire frozen checkerboard color (the free count is determined by the global physical count). This projection is global, not mesoscopic. Write

$$
U_n=(1-K_\iota)Z_n,\qquad \sigma_n=\|U_n\|^2 .
$$

We have $\langle U_n,Z_n\rangle=\sigma_n$ and $\sigma_n\le1$. Moreover $\sigma_n\ge s_A>0$ uniformly for sufficiently large even n. Here is a direct proof not using a conditional susceptibility limit. In one free layer, choose disjoint pairs of free cells with columns in the first twelfth of the period and their translates by an even integer nearest n/2. For sufficiently large n there are at least a constant times n^2 pairs, and their normalized cosine weights differ by at least c_A/n (use the WP57 upper susceptibility bound). Condition on the frozen data, all other free bits, and the sum of the bits of each chosen pair. The weighted slice then factors into independent two-bit conditional laws. On an active pair its variance contribution to Z is at least $r(1-r)$ times the squared weight difference, where $r=(1+A^8)^{-1}$.

For completeness the unconditional canonical probability of activity of any specified physical pair is at least $A^{-16}/2$. For any other ordered distinct pair of physical sites, a permutation using at most two transpositions maps that pair to the specified one. It changes at most four bits and at most sixteen aligned-bond indicators, is bijective on the exact physical count sector, and changes the Gibbs weight by at most A^16. Averaging the comparison over all ordered distinct pairs uses the deterministic half-count fraction of active pairs, $m/(2m-1)\ge1/2$. The conditional total variance inequality over the independent pair updates now proves the uniform lower bound on sigma. No conditional independence of the original unfrozen charge field is claimed.

### 14.3 Conditional Poisson solution with a uniform exchange-gradient bound

Given the frozen color, consider the weighted-slice complete-graph heat bath of Section 13.1 with rate one per unordered pair. Let M be its positive microscopic generator. The number of free physical bits is N=n^2. Its conditional equilibrium is the actual physical conditional law. On each slice solve the centered Poisson equation

$$
M\phi=U_n .
$$

For a singleton slice set phi=0. For all other slices the gap and irreducibility in Section 13.1 give a unique centered solution. The key estimate is not just its L2 norm. At two adjacent slice states, the absolute difference of U is at most C_A/n, since the conditional mean is constant on the slice and only two weights of Z change. The maximum-gradient argument from the explicit adjacent-state coupling of Section 13.1 applies also to this Poisson equation: choose adjacent states attaining the maximum signed difference d of phi. Matched jumps never increase the difference beyond d and coalesce at rate at least Nr. Subtract the two Poisson equations. The right side is at least Nrd, while the left side is at most C_A/n. Thus uniformly over all frozen data, counts and free endpoint swaps,

$$
|\phi(T_{ab}X)-\phi(X)|\le C_A/(nN).
$$

The constant absorbs 1/r and the susceptibility floor. In the actual full equilibrium the conditional integration by parts gives, for every real test f,

$$
\langle U_n,f\rangle
=\tfrac12\sum_{a<b}\mathbb E_\pi[c^*_{ab}(X)\Delta_{ab}\phi(X)\Delta_{ab}f(X)] ,
$$

where the pair ranges over free physical bits and c* is the weighted-slice heat-bath rate, at most one. This is a representation of a density source as the divergence of a comparison flow with uniformly small edge coefficients.

### 14.4 Equilibrium-averaged relay multiplicity

Route each active comparison swap along the actual physical path of Section 13.2: a deterministic shortest horizontal-then-vertical cell path (length at most n), reversed if required to orient the occupied endpoint first, with the two endpoint rungs for distinct layers. Equal cell endpoints use one rung. No global anchor event is needed in the present proof.

For fixed endpoint pair and a fixed physical bond e on its route, let m_e(X) be the number of possible starting configurations and relay step visits whose pre-step configuration is X. For a rung this is at most two, since the pre-step configuration is a fixed permutation of the original for each visit. For an intralayer bond, fix one of the two orientations and its position j in the path. A reconstruction is uniquely specified by the relay indices p<=j<r as in Section 12.1, including inversion of the optional first rung. The relay base word has all ones on the strictly intermediate positions p+1 through r-1. The pre-step word differs from that base word at no more than four positions. In particular, if a given reconstruction with r-p=t exists, the pre-step configuration has at most six zeros on a specified set of t-1 distinct bits of that physical layer. Using six rather than four only weakens the bound.

We record the local canonical transfer needed for this event. For any event depending on at most 2n+10 specified physical bits, its canonical probability is at most C_A times its unconditioned two-layer probability, uniformly for sufficiently large n. Condition in the unconditioned product on the whole second transformed layer, one checkerboard class of the first, and the specified bits of the first. The event is measurable and at least n^2/4 first-layer free bits remain independent with probabilities in the interval [c,1-c], c=(1+A^4)^(-1). The WP57 checkerboard Fourier atom bound gives conditional count collision probability at most C_A/n, whereas its unconditional probability is at least c_A/n. Division proves the assertion. This extends Section 10.2's local inclusion argument to arbitrary events on the specified bits, without requiring a contour description.

In the unconditioned product the probability of at most six zeros among t-1 prescribed bits is at most

$$
7(t+1)^6(1-c)^{\max(0,t-7)} .
$$

Indeed select the exceptional zeros and bound the probability that the rest are ones by sequential finite-energy conditioning. Thus the same estimate times C_A holds for the reconstruction event in the actual canonical law. At fixed j there are at most t index pairs of separation t. By the triangle inequality in L2,

$$
\|m_e\|_2\le
C_A\sum_{t\ge1}t(t+1)^3(1-c)^{\max(0,t-7)/2}
\le C'_A<\infty .
$$

This uniform bound is for each fixed endpoint pair and bond, not a pointwise bound on all relay paths. Rare long runs are paid for by equilibrium probability. This is the source of the removal of the logarithmic loss; it cannot be used to remove that loss from an arbitrary quadratic Dirichlet comparison where the test gradient is itself correlated with the reconstruction multiplicity.

### 14.5 Descent of the conditional density flow

Telescope each endpoint difference of f in the conditional Poisson identity along its physical route. Collect the pre-step terms into coefficients H_e(X) with the physical jump difference $\Delta_e f=f(T_eX)-f(X)$. More precisely each initial pair contribution to H is its coefficient $\tfrac12 c^*_{ab}\Delta_{ab}\phi$ times the original-to-pre-step Gibbs probability ratio. The latter is bounded by A^24 by Section 13.2, since every intermediate differs at at most six bits. Inactive physical moves are omitted. The exact finite identity is

$$
\langle U_n,f\rangle=\sum_e\mathbb E_\pi[H_e\Delta_e f].
$$

An intralayer bond lies on at most C n^3 deterministic endpoint-pair routes, by the same row/column count as in Section 13.3, including both possible layer labels and reversal of the route. A rung is on at most C n^2 such routes because the destination cell is fixed. The gradient bound of Section 14.3, the bounded Gibbs ratio and the mean-square multiplicity bound of Section 14.4, followed by the triangle inequality in L2 over pairs, imply

$$
\sup_e\|H_e\|_2\le C_A n^3/(nN)=C_A .
$$

On active physical exchanges c_e>=r, and H vanishes when the move is inactive. There are 5n^2 physical bonds. Cauchy-Schwarz with the actual reversible Dirichlet form therefore yields

$$
\boxed{
|\langle U_n,f\rangle|
\le C_A\langle f,L_nf\rangle^{1/2}
}
$$

for every real test f, with a constant independent of n. Equivalently $\|L_n^{-1/2}U_n\|\le C_A$ on the positive spectrum; the inequality itself implies orthogonality to the kernel. This is a full physical inverse-energy estimate, at diffusive scaling, not an estimate for a collision-deleted generator. The construction accounts for support-changing paths and rungs. It needs no strong-temperature threshold beyond the existing A>=1024 setting. The bounds can be very pessimistic in A.

### 14.6 Consequence: nonzero physical response and genuine finite diffusive-rate density activity

Let $v_n(z)=(L_n+z)^{-1}Z_n/\widehat c_n(z)$ be the normalized variational optimizer for a fixed z>0. It satisfies $\langle Z_n,v_n\rangle=1$, and its actual energy identity is

$$
D_n(z)=\langle v_n,L_nv_n\rangle+z\|v_n-Z_n\|^2 .
$$

By the descended flow inequality and the definition of sigma,

$$
\sigma_n=\langle U_n,Z_n\rangle
\le C_A\langle v_n,L_nv_n\rangle^{1/2}
+\sqrt{\sigma_n}\|v_n-Z_n\| .
$$

A two-term weighted Cauchy-Schwarz estimate gives

$$
\boxed{
D_n(z)\ge\frac{\sigma_n^2}{C_A^2+\sigma_n/z}
\ge\frac{s_A^2}{C_A^2+1/z}>0 .
}
$$

The upper bound $D_n(z)\le a_0$ is the bare-energy trial bound. Thus for every fixed positive probe the physical response remains nondegenerate as n grows. This conclusion is stronger than a positive initial jump activity: microscopic fast spectral mass alone could provide that activity while the normalized density became frozen on diffusive time.

To express the stronger content directly, let $\nu_n(I)=\|E_{L_n}(I)Z_n\|^2$ be the spectral probability of the normalized physical density. This is NOT the compressed inverse-energy current measure eta used in the memory criterion. The density has first moment at most a_0. For fixed 0<delta<M, the two endpoint parts of its pairing with U satisfy

$$
|\langle U_n,E_{L_n}([0,\delta])Z_n\rangle|\le C_A\sqrt{\delta},
\qquad
|\langle U_n,E_{L_n}([M,\infty))Z_n\rangle|
\le\sqrt{a_0/M}.
$$

The first uses the full inverse-energy estimate (including kernel orthogonality); the second uses $\|U_n\|\le1$ and the bare-energy tail. Choose delta small and M large, independently of n at fixed A, so both bounds are at most s_A/4. Then Cauchy-Schwarz on the remaining interval proves

$$
\boxed{\nu_n((\delta,M))\ge s_A^2/4.}
$$

There is therefore a uniform nonzero amount of actual normalized density variance evolving at finite positive diffusive rates. Neither a completely frozen density nor a density response carried only by arbitrarily fast modes can explain the material. Any autonomous limiting single-rate density law, if established, must have a strictly positive rate.

### 14.7 What remains for the autonomous constitutive law

The instantaneous physical thermodynamic-force identity in Section 14.1 and the nondegenerate response theorem in Section 14.6 are complementary. The former identifies the physical force and bare activity exactly, and the latter proves that the full interacting dynamics realizes nonzero transport on diffusive time. They do not identify the frequency dependence of the renormalized response. In particular the existence of a positive compact interval of density spectral probability is compatible with a single rate OR a distribution of finite rates. The remaining objective is still

$$
D_n(z_2)-D_n(z_1)\longrightarrow0
$$

for fixed positive probes, or an actual surviving finite-rate compressed-current witness. A uniform zero-probe lower bound is not proved here; the displayed lower bound degenerates as z tends to zero. The conditional density source U is not the whole Z, so no full density inverse-energy bound follows simply by dropping its conditional mean.

There is also a structural distinction in composing the preceding checkerboard updates. For a region with exterior fixed, the two ranges in Section 13 intersect in the information consisting of the exterior and BOTH checkerboard counts: at fixed counts each pair of color configurations has positive weight, and any function simultaneously measurable in each complementary color and the other count is constant on this product fiber. In particular the two update families preserve these two counts separately, even though a physical intralayer exchange transfers particles between colors. A uniform overlap-angle estimate alone would therefore not yield the full combined-count projection. The missing channel must be accounted for by cross-color physical transfers. The present Poisson-flow descent avoids an unjustified angle assumption and captures a nontrivial physical transport source, but does not prove that this source spans the entire charge-coupled slow sector. This is the precise residual boundary. No fixed-temperature scalar autonomy, unique limiting coefficient, hydrodynamic process limit, novelty or independent certification is claimed.


## 15. Sharp physical moving-particle comparison and the joint two-block replacement

Internal analytical candidate. Section 14 admitted by #4356 (254cb5b38d4673a7bff3768aed93584ef27d39a9), protected base 2b50a6dbb069cd25bcf01417881e171d10da5b85. Fix A>=1024, independently of n. The preceding relay argument has a logarithmic loss for arbitrary tests and a sharp diffusive estimate only for its particular Poisson source. Here we remove the loss for arbitrary tests and explicitly bridge the two checkerboard counts. The SPS move is to group the free-color sites by their finitely many conditional energy types. This adapts the finite-type moving-particle proof of Varadhan and Yau, *Diffusive limit of lattice gas with mixing conditions*, Asian J. Math. 1 (1997), section 6 (https://www.intlpress.com/site/pub/files/_fulltext/journals/ajm/1997/0001/0004/AJM-1997-0001-0004-a001.pdf). Their moving-particle construction, not their hydrodynamic theorem or its mixing assumptions, is used here. The original low-temperature canonical phase problem does not satisfy their arbitrary-boundary uniform mixing hypotheses by anything established in WP57–58.

### 15.1 Finite energy types, not rare anchors

Let a line of N+1 binary sites have probability proportional to the product of positive weights to the occupation bits, conditional on a specified total count. Let R be the ratio of maximal to minimal weight. Suppose there are at most r distinct weights among the interior sites (endpoints can have arbitrary weights in the same range). For any function f of the bits, write T_ij for a transposition. We establish

$$
\mathbb E[(f\circ T_{0N}-f)^2]
\le (4R^2)^r N \sum_{j=0}^{N-1}
\mathbb E[(f\circ T_{j,j+1}-f)^2].
$$

The r=0 case has N=1. For the induction select one interior weight type, and form the subsequence consisting of the endpoints and every interior site of that type. Exchange its endpoints by the usual sequence of consecutive subsequence transpositions, moving forward along the subsequence and back excluding the final edge. Each interval between consecutive subsequence sites has length d_i and is traversed at most twice. At each intermediate permutation of the subsequence the probability ratio relative to the initial state is at most R^2: only the two endpoint weights differ from the common interior weight and the total occupation on the subsequence is preserved. The permutations are fixed by the weights, not by the bit values, and are bijective on the slice. Apply weighted Cauchy-Schwarz along the sequence, using each interval length d_i as its weight. The sum of those lengths, with multiplicities, is at most 2N. After changing measure by the preceding ratio, apply the induction hypothesis to each interval, conditional on all its exterior bits. Its interior has at most r-1 distinct types. The interval-length factor in the induction bound cancels the inverse d_i in weighted Cauchy-Schwarz, and each original neighboring edge is used at most twice across the intervals. This gives the displayed coefficient by induction. There is no probability estimate on the occurrence or maximum spacing of any weight type, and no restriction to typical configurations.

### 15.2 Real physical paths, including cross-color and cross-layer exchange

Take a deterministic simple horizontal-then-vertical shortest cell path of length d on the even torus. For two endpoints in the same checkerboard class and the same physical layer, retain every other site of this path (including both endpoints). Freeze every other physical bit. Conditional on the count on these retained path sites, their weights are in the five-element set

$$
\{A^{-4},A^{-2},1,A^2,A^4\}.
$$

They do not interact directly because they are all of the same color. Apply section 15.1 and integrate the conditional estimate. A consecutive transposition on this subsequence exchanges sites at physical path distance two. Realize it by the three adjacent transpositions on the corresponding two-edge segment (forward, next, first). Each intermediate is a fixed permutation supported on at most three physical bits; the equilibrium weight ratio is at most A^12 and its map is bijective. Each active physical exchange has rate at least r_A=(1+A^8)^(-1). Cauchy-Schwarz over three steps and change of measure therefore bound the subsequence transposition by 6A^12/r_A times the sum of actual rate-weighted squared jumps on its two-edge segment. The segments are disjoint in edges. Thus the endpoint inequality has a constant depending only on A times d, not d times a logarithm.

If the endpoints have opposite colors and d>1, conjugate the same-color transposition from the start to the penultimate cell by the last adjacent physical transposition. The first and last conjugating swaps, and the change of measure in the middle term, cost only a fixed constant: the first permutation involves two bits and the prefix before the last swap is a permutation of at most three bits. For d=1 use the physical exchange directly. If the endpoints lie in different layers, conjugate by the destination rung, as in section 13.2. For the final rung's change of measure the prefix again permutes at most three bits. A same-cell cross-layer transposition uses just its rung. Each application of the conjugation bound uses the inequality for a *fixed transposition of endpoint bits*, not the probability ratio of an arbitrarily long sequence. All changes of measure preserve the full physical count.

Consequently there is a finite C_A independent of n, of the endpoints, and of f such that

$$
\boxed{
\mathbb E_\pi[(f\circ T_{ab}-f)^2]
\le C_A(d+1)\sum_{e\in\mathcal P(a,b)}
\mathbb E_\pi[c_e(\Delta_e f)^2].
}
$$

The set of physical bonds on the right is the chosen cell path in the starting layer and, when needed, the destination rung. This applies to *all* physical bit transpositions, regardless of support, color or charge signs, and to every square-integrable test. The proof works at any fixed A>=1; the ordered-regime hypotheses are needed for the earlier WP58 asymptotic statements, not this comparison. There is no exceptional event, fourth-moment assumption, or comparison with an independent physical process. This is a scale-sharp diffusive moving-particle estimate, in the sense of its path-length dependence. It is not a sharp numerical bound on the temperature-dependent transport coefficient.

### 15.3 A full joint exchange energy, without a checkerboard conservation defect

For a rectangle U of side lengths between b and 4b, define an auxiliary complete-graph heat bath on its N_U=2|U| physical bits at fixed exterior and total particle count. Each unordered pair has clock rate 1/N_U and is refreshed at its exact conditional Gibbs heat-bath probability c*_ab in the full interacting law. Its averaged microscopic energy is

$$
\mathcal D_U^*(f)=\frac{1}{2N_U}
\sum_{a<b\ \mathrm{in}\ U}
\mathbb E_\pi[c^*_{ab}(\Delta_{ab}f)^2].
$$

This is a reversible comparison form on the actual conditional interacting ensemble, NOT a weighted product slice. It includes all cross-color and cross-layer transfers. The only common invariant of its pair exchanges inside U is the total count (and exterior), because any two configurations with that count are related by transpositions. Thus the separate checkerboard counts identified in section 14.7 are no longer an artificial invariant.

Choose horizontal-then-vertical paths inside U. A horizontal cell edge has fixed start row, a vertical edge fixed destination column, so at most Cb^3 endpoint-pair routes use it. A destination rung has at most Cb^2 routes. The path-length factor is O(b); N_U is at least 2b^2. Summing the preceding bound with c*<=1 gives

$$
\boxed{
\mathcal D_U^*(f)
\le C_A b^2\sum_{e\ \mathrm{inside}\ U}
\mathbb E_\pi[c_e(\Delta_e f)^2].
}
$$

For a collection of single boxes or adjacent unions in a partition with bounded overlap this proves

$$
\sum_U\mathcal D_U^*(f)
\le C_A(b/n)^2\langle f,L_nf\rangle.
$$

This comparison holds for arbitrary f without the anchor logarithm or exceptional term of section 13.3. In particular for the normalized physical resolvent correction g_n(z), with z in any compact positive interval, the total joint comparison energy tends to zero for *any* b_n=o(n). Unlike the separate-color comparison, the comparison energy measures actual changes in both counts, charge support, and internal neutral information simultaneously.

It would be invalid to infer a uniform conditional variance bound on this joint interacting chain merely from the uniform weighted-slice gap of section 13.1. Its equilibrium is not a product, and ordered phases with rare interfaces can give small eigenvalues. The above comparison by itself establishes no uniform gap for the full complete-graph interacting heat bath.

### 15.4 A true two-block estimate at fixed local volume and growing separation

We can nevertheless obtain a combined-count variance estimate, without any overlap-angle or phase-gap assumption, for two fixed-size boxes separated by a growing distance. Let Q be an l by l square, with l fixed. At a translation x, use the union U_x=(x+Q) union (x+y+Q), with disjoint boxes, and let K_x be conditional expectation given every exterior physical bit and the combined count in U_x. Write d for the shortest torus graph distance of y from zero. There are N_U=4l^2 bits in U_x. At fixed exterior and count, the probability ratio of maximal to minimal Gibbs weight on this union is at most A^{4N_U}: at most four intralayer bond indicators per included bit can depend on it. Compare the conditional variance and squared transposition energy to those of the uniform binary slice using this ratio and section 12.4's slice inequality. Integrate the result:

$$
\|(1-K_x)f\|^2\le
\frac{A^{4N_U}}{N_U}
\sum_{a<b\ \mathrm{in}\ U_x}\mathbb E_\pi[(\Delta_{ab}f)^2].
$$

Apply section 15.2 to deterministic translated routes, now allowing their middle portions to cross the intervening material. For each fixed pair of endpoint offsets there are at most C(d+l+1) bonds on the base route. Sum over every x on the torus. Each fixed bond type appears with multiplicity at most C(d+l+1) under these translations. The factor from path length is also at most C(d+l+1); the number of offset pairs is at most N_U^2. Thus

$$
\boxed{
\sum_x\|(1-K_x)f\|^2
\le C_{A,l}\frac{(d+l+1)^2}{n^2}\langle f,L_nf\rangle.
}
$$

This is an aggregate two-block conditional variance comparison for the full interacting material. It retains only the combined count of the two boxes, not their separate counts or their checkerboard occupations. It covers growing separation d=o(n) at fixed l with vanishing aggregate error, and separation at most epsilon n with aggregate error O_{A,l}(epsilon^2) in the iterated limit n to infinity then epsilon to zero. It imposes no arbitrary-boundary uniform mixing assumption. The constant is not uniform in l, which must be fixed before taking these limits. The estimate is distinct from assuming the two separated boxes statistically independent after conditioning.

### 15.5 A direct inverse-energy current-replacement consequence, with its scaling boundary

For bounded translated cylinder functions F_x supported on one of the boxes or their union, define the centered local source Y_x=F_x-K_x F_x. Let a_x be deterministic weights bounded by C/n (the normalization of a two-dimensional density fluctuation wave). By conditional centering, Cauchy-Schwarz over x and the preceding aggregate variance inequality,

$$
\begin{aligned}
|\langle \sum_x a_xY_x,f\rangle|
&=|\sum_x a_x\langle Y_x,(1-K_x)f\rangle|\\
&\le C_{A,l,F}\frac{d+l+1}{n}\langle f,L_nf\rangle^{1/2}.
\end{aligned}
$$

The constant uses the uniform bound on F_x and sum_x |a_x|^2<=C^2. This is a direct physical inverse-energy bound for these two-block-centered sources, not merely a variance estimate on test functions. It applies to projections off the retained density modes as well when testing in their orthogonal complement. In particular it controls such centered pieces of density-normalized local gradient potentials in the binary-interaction current of section 7, at fixed local size and submacroscopic separation. No assertion is made that the remaining conditional expectation of the binary potential is a linear function of the charge.

The scale distinction for the nongradient source is essential. The actual continuity equation in section 7 multiplies the higher-order current Fourier sum by a coefficient of order n. The displayed bound alone cannot make that entire current vanish: its error is multiplied by n, so even at fixed d,l it is only O(1). That is exactly the scale at which the local microscopic renormalization is known to occur. One still needs a cancellation from the physical local corrector, and a uniform large-block or current-closure argument to control its remaining collective part. Merely transferring the density-normalized estimate to the current-normalized source would be an incorrect proof of autonomy.

### 15.6 Implication for the autonomy decision

The no-log moving-particle comparison closes the mechanical conductance bottleneck across both colors, and the fixed-local-volume two-block inequality gives a direct physical inverse-energy replacement, on its stated source class. The unresolved obligation is not the possibility of a conserved transformation or the separate checkerboard counts. It is the phase-appropriate joint conditional current replacement at current normalization, after subtracting the optimized microscopic corrector. In particular we have not shown that the conditional slow components of the corrected current are exhausted by the conserved density gradient, with an inverse-energy error tending to zero. Neither the comparison form bound nor the iterated two-block estimate proves that fact.

The classical Varadhan–Yau hydrodynamic theorem assumes a stronger mixing condition uniformly in boundary conditions and chemical potential (section 2, Assumption A) and uses finite-volume diffusive gap estimates in its current replacement and closed-form argument. The fixed ordered bilayer has two orientations; its existing phase-conditioned static decay is not that uniform hypothesis. We therefore do not invoke the theorem to conclude closure. The desired frequency-independence at fixed A, unique limiting coefficient, and independent certification remain open. No new WP or artificial phase-conditioned rate has been introduced.


## 16. Corrected-current cancellation at diffusive normalization and closed-form localization of the remaining memory

Internal analytical candidate. Section 15 admitted via #4364 (f73e95e4a0af768e0f773fb35dda65dc253ab7d1), protected starting revision 2ba390dee4db524bc292c1bafa9331060c721473. Continue the current replacement itself, not another mechanical transport comparison. Fix A>=1024 first. The SPS enrichment is to work in the physical jump-field Hilbert space, rather than try to approximate arbitrary slow observables by local functions. We prove uniform current-level annihilation of local potential gradients against the actual finite-rate spectral sector, including slowly modulated potentials, and show that a surviving memory gap requires a closed, locally coclosed limiting physical jump field. We obtain a sharper cell-energy upper bound on the possible memory derivative. The final charge calibration of the harmonic component is not proved.

### 16.1 Physical scaled jump fields and uniform cancellation

Work in the complex first axial translation sector of WP58 Section 9, conjugate-first inner product, $k=2\pi/n$, $Z=T_kq/\sqrt{\chi_n}$. The cosine and sine problems have the same scalar response by translation and reflection. For a function f in this sector and a representative physical bond e of each of the five types (including the rung), define

$$
\mathcal F_{n,e}(f)=n^2(f(X^e)-f(X)).
$$

Define the representative-bond norm and inner product by

$$
\|F\|_{\mathrm{edge},n}^2=\frac12\sum_e\mathbb E_{\pi_n}[c_e|F_e|^2].
$$

All fields below are set to zero on inactive bonds. Translation covariance gives the EXACT identity

$$
\langle f,L_ng\rangle=\langle\mathcal F_n(f),\mathcal F_n(g)\rangle_{\mathrm{edge},n}.
$$

Here the n^2 from diffusive time and the n^2 translates of each bond cancel the two factors n^-2 in the jump differences. For a fixed cylinder function phi let

$$
h_{n,\phi}=T_k\phi/n,\qquad
\mathcal F_n(h_{n,\phi})=D_k\phi ,
$$

with the finite derivative sum $D_k$ of WP58 Section 9. That section proves $\|h_{n,\phi}\|\le C_{A,\phi}n^{-1/2}$; no bounded-energy approximation of f by h is assumed. Consequently, for every f in this sector with $\|L_nf\|\le C$,

$$
\boxed{
|\langle D_k\phi,\mathcal F_n(f)\rangle_{\mathrm{edge},n}|
=|\langle h_{n,\phi},L_nf\rangle|
\le C_{A,\phi} C n^{-1/2}.
}
$$

This estimate is at current normalization (the scaled jump field), not density normalization. In particular let f range over the norm-unit spectral subspace of the compressed B with spectrum in [0,M] in the axial sector. Since $P$ is the projection onto Z there,

$$
L_nf=Bf+Z\langle R,f\rangle,\qquad
|\langle R,f\rangle|=|\langle L_n^{1/2}Z,L_n^{1/2}f\rangle|
\le\sqrt{a_0 M}.
$$

Thus $\|L_nf\|\le M+\sqrt{a_0M}$ uniformly over the full spectral subspace, however nonlocal f is. Also $D_k\phi-D_0\phi=O_\phi(n^{-1})$ pointwise. The cancellation therefore holds uniformly for all these finite-rate tests and for the local zero-wavevector potential gradients themselves. This is stronger than exclusion of fixed-range additive observables as witnesses: the tests here need not be additive or local. It does not say that the whole corrected displacement field lies in the annihilated space.

The same bound holds for the actual normalized optimizer $v_n(z)=(L_n+z)^{-1}Z/\widehat c_n(z)$, uniformly for z in any compact positive interval. Its defining equation implies $\|L_nv_n(z)\|\le a_0+z+z\|v_n(z)\|$, and $\|v_n(z)\|\le(a_0+z)/z$. These follow from $\widehat c_n(z)\ge1/(a_0+z)$ and the resolvent norm. The difference of two such optimizers also has bounded generator image. We do not apply this ordinary-generator-norm bound to $g_n(z)=v_n(z)-Z$ individually; $L_nZ$ has a growing microscopic contribution.

### 16.2 Cancellation even with slowly varying collective coefficients

There is a useful extension that rules out a class of nonlinear mixed microscopic/collective potential contributions. Let H_n be any bounded function of the full physical configuration with $\|H_n\|_\infty\le C_H$ and $\sup_{X,e}n^2|\Delta_eH_n(X)|\le C_H$ for all physical bonds. For example any fixed bounded smooth function with bounded derivatives of a fixed finite collection of normalized macroscopic density waves has this property, by their susceptibility floors and Fourier jump bounds. There is no assumption that H_n and the local field are independent.

Use the all-bond norm $\|F\|_{\mathrm{all},n}^2=(2n^2)^{-1}\sum_{x,e}\mathbb E_{\pi_n}c_{e+x}|F_{e+x}|^2$, which gives the same energy identity for arbitrary functions with scaled jumps. The product difference has the exact decomposition

$$
n^2\Delta(h_{n,\phi}H_n)
=H_n n^2\Delta h_{n,\phi}
+h_{n,\phi}(X^e)n^2\Delta H_n .
$$

Detailed balance implies $\mathbb E c_e|h_{n,\phi}(X^e)|^2=\mathbb E c_e|h_{n,\phi}(X)|^2\le\|h_{n,\phi}\|^2$. The second field in the decomposition has all-bond norm at most $\sqrt{5/2}C_H\|h_{n,\phi}\|$. The first field therefore satisfies, for any f,

$$
\boxed{
|\langle H_n n^2\Delta h_{n,\phi},n^2\Delta f\rangle_{\mathrm{all},n}|
\le C_H\|h_{n,\phi}\|
\big(\|L_nf\|+\sqrt{5/2}\langle f,L_nf\rangle^{1/2}\big).
}
$$

In particular it tends to zero uniformly for the finite-rate tests of Section 16.1, including normalized resolvent optimizers, and for all H_n with the stated common bounds. This is a direct cancellation of local-potential jump fields with macroscopic state-dependent coefficients. It is not a closure assumption for all nonlinear slow functions or all possible current fields.

### 16.3 A surviving finite-rate witness yields an actual closed limiting jump field

Take any subsequence with local equilibrium convergence $\pi_n\to\pi_*$ and $\chi_n\to\chi_*>0$, obtainable by compactness and the susceptibility bounds. No uniqueness of either limit is assumed. The finite-pattern probability bound of WP58 Section 3, applied to an arbitrary fixed set of bits, gives full cylinder support of $\pi_*$. Under any fixed finite permutation of physical bits the exact finite Gibbs probability ratio is a bounded positive cylinder function independent of n once the support lifts without wrap. Passing the change-of-measure identity on cylinders to the limit shows that the same ratio is the Radon-Nikodym derivative for the corresponding permutation of $\pi_*$. This is sufficient for all local change-of-variable operations below.

Take arbitrary axial-sector f_n with bounded diffusive energy. The edge norm of $\mathcal F_n(f_n)$ is bounded; the rates are bounded below by $r_A=(1+A^8)^{-1}$ on active bonds. On a further subsequence the pairings of these five fields with every cylinder test converge (take a countable dense system of rational cylinder tests). By Cauchy-Schwarz, local equilibrium convergence, and the Riesz representation theorem, the limit is represented by an edge field F in the rate-weighted L2 space of $\pi_*$, with

$$
\|F\|_{\mathrm{edge},*}^2\le\liminf_n\langle f_n,L_nf_n\rangle .
$$

To attain the stated liminf choose a subsequence along it before taking the diagonal extraction, or use the finite-test dual norm formula directly along the convergent pairing subsequence. The field vanishes on inactive bonds. Extend it to all bonds by lattice translation. This is justified by the exact translation law $\mathcal F_{n,e+x}(f_n)(X)=e^{ikx_1}\mathcal F_{n,e}(f_n)(\tau_xX)$; the phase tends to one for fixed x. Antisymmetry under reversal of a physical exchange follows from the exact involution identity for each finite jump and the local change-of-measure identity.

The limiting field is closed: for every finite sequence of actual allowed exchanges which returns the configuration to itself, the sum of its edge values evaluated at successive configurations is zero almost surely on that loop event. Indeed the finite scaled jump sum telescopes to zero pointwise. Multiply by a cylinder test and the indicator of the local loop event, change variables in each term by the preceding finite permutation, then pass to the pairing limits. All change-of-measure factors are bounded cylinder functions, and an unweighted active-field test can be represented as a weighted one using $1/c_e\le1/r_A$ on active bonds. Density of cylinder tests gives the loop identity almost surely. There are only countably many finite exchange sequences, so all these identities hold on a common full-measure set. This is genuine physical configuration-space closedness, not the assumption that the weak limit has finite support.

Let $\mathscr G_*$ be the closed edge-norm span of all $D_0\phi$ with phi a cylinder potential. The preceding cancellation proves that if f_n also has bounded generator image, then $F\perp\mathscr G_*$. In particular every finite-rate compressed spectral witness yields a closed limiting field locally orthogonal to all potential gradients. The displacement field for the normalized density has the explicit local limit

$$
\xi_e=\lim_n\mathcal F_{n,e}(Z)
=\begin{cases}
(2\pi i/\sqrt{\chi_*})(x_a-x_b), & e=(a,b)\text{ in the positive first axis in either layer},\\
0, & \text{transverse bonds and rungs}.
\end{cases}
$$

The sign follows by expanding $n(1-e^{ik})(x_b-x_a)/\sqrt{\chi_n}$. If a compact compressed spectral interval [epsilon,M] has inverse-energy current mass at least delta>0 along a subsequence, choose $f_n=E_B([\epsilon,M])R/\|E_B([\epsilon,M])R\|$. Then f_n has norm one, energy at most M, and bounded generator image as above. The exact current pairing and local limit give

$$
\boxed{
\langle \xi,F\rangle_{\mathrm{edge},*}
=\lim_n\langle R,f_n\rangle\ge\sqrt{\epsilon\delta}>0 .
}
$$

The scalar pairing is real nonnegative by this choice of f. This proves that a surviving memory contribution cannot be an exact local-potential component, even when arising from a collective or nonlocal observable. It must have a nonzero displacement pairing in the locally coclosed closed-form sector.

### 16.4 Uniformly local cohomology of the physical bilayer

For the purely geometric finite-range subclass, we can characterize the closed forms exactly. Use Bannai, Kametani and Sasada, *Topological structures of large-scale interacting systems via uniform functions and forms*, Forum of Mathematics, Sigma 12 (2024), e107, Theorem 5.17 and Corollary 5.19 (https://doi.org/10.1017/fms.2024.61). Their uniform cohomology theorem identifies the quotient of translation-invariant closed uniform forms by gradients of translation-invariant uniform potentials with the group of homomorphisms from translations into the vector space of conserved quantities. We use this algebraic theorem only, not an L2 closed-form theorem for a Gibbs equilibrium.

Its hypotheses apply to the physical infinite graph $\mathbb Z^2\times\{0,1\}$ with horizontal, vertical and rung edges. The binary swap interaction has exactly one conserved singleton direction, the total bit count. On any finite connected induced graph adjacent swaps generate all permutations and hence connect every equal-count fiber. The graph has one infinite connected complement of every graph ball: in each layer the removed vertices form a lattice diamond (radii differing by one, with the empty layer allowed for radius zero), each planar complement is connected, and outside the larger diamond the two complements join by rungs. Thus it is strongly transferable and hence transferable in the sense of the theorem. The spatial translation group $\mathbb Z^2$ acts freely, with two vertices in its fundamental domain.

If a limiting F from Section 16.3 is uniformly local (each representative depends on a fixed finite set of bits), its almost-sure closed identities extend to all configurations, because every finite cylinder pattern has positive $\pi_*$ probability. It therefore defines a uniform closed form on finite-support configurations. The theorem gives, after complexification,

$$
F=D_0\phi+\alpha_1\zeta_1+\alpha_2\zeta_2 ,
$$

where $\zeta_j$ is the exchange derivative of the formal total particle position in axis j: the signed occupation difference on positive bonds of that axis, zero on other bonds. The exact uniform potential is representable by one cylinder translation sum: its bounded-diameter square-free monomial coefficients are translation invariant, with finitely many support shapes up to spatial translation. Choosing one representative per shape expresses its exchange derivative as $D_0\phi$. The layer labels remain part of the support shapes. The transverse reflection symmetry of the first axial sector, inherited by the spectral witness and the actual optimizer, excludes the transverse coefficient. Rungs do not introduce a third independent displacement, since the layer coordinate has only two values and its difference is a local potential gradient. Equivalently the quotient is two-dimensional before selecting an axis and one-dimensional in the longitudinal reflection sector.

Thus there is no independent finite-range cohomology class of microscopic rearrangements beyond spatial transport of the one conserved count. In the longitudinal sector, if F is uniformly local and $F\perp\mathscr G_*$, it must be a scalar multiple of the orthogonal projection of $\xi$ onto $\mathscr G_*^\perp$. More generally this conclusion holds if F lies in the edge-norm closure of the uniformly local closed forms in that symmetry sector: the sum of a closed subspace and a finite-dimensional space is closed.

This statement does NOT establish that every rate-weighted L2 closed form in the actual low-temperature Gibbs law is such a limit of uniform forms. The L2 decomposition literature includes Bannai and Sasada, arXiv:2111.08934, where product equilibrium and an appropriate mean-field gap are assumptions; the physical bilayer equilibrium here is not product. Neither the uniform theorem nor the sharp moving-particle comparison of Section 15 justifies importing the L2 conclusion. Moreover, even an L2 decomposition would leave a longitudinal harmonic amplitude to be calibrated by the macroscopic density. A single allowed cohomology direction can still carry a frequency-dependent amplitude.

### 16.5 Optimized local current and a sharper bound on the memory derivative

Along the local-equilibrium subsequence of Section 16.3 define the actual equilibrium cell value

$$
\kappa_*=\inf_{\phi\ \mathrm{cylinder}}\|\xi+D_0\phi\|_{\mathrm{edge},*}^2
=\|\Pi_{\mathscr G_*^\perp}\xi\|_{\mathrm{edge},*}^2.
$$

This includes horizontal, transverse and rung energy. It is not the bare rate and is not yet identified as the limiting diffusion rate. A fixed local cell trial $Z+Qh_{n,\phi}$ has energy tending to the displayed cell objective: the scaled jumps converge locally and the retained subtraction is negligible by the norm bound on h and the bare energy bound. Its mass correction tends to zero. Consequently any limit d(z) of $D_n(z)$ satisfies $0<d(z)\le\kappa_*\le a_0$, where strict positivity at fixed z follows from Section 14.6. In particular $\kappa_*>0$.

A new quantitative relation follows from the uniform cancellation of Section 16.1, without assuming any L2 closed-form classification. Extract limits along a subsequence where $D_n(z)\to d(z)$ and $\|v_n(z)-Z\|^2\to m(z)$. The normalized physical optimizer has energy

$$
\langle v_n(z),L_nv_n(z)\rangle=D_n(z)-z\|v_n(z)-Z\|^2 .
$$

Its full physical current pairing is $\langle L_nZ,v_n(z)\rangle=D_n(z)$, by its defining equation. Adding any fixed local potential $h_{n,\phi}$ to Z changes this pairing by o(1), by Section 16.1. Cauchy-Schwarz in the physical energy, followed by the local convergence and the infimum over phi, now gives

$$
d(z)^2\le\kappa_*[d(z)-zm(z)].
$$

Since $D_n'(z)=\|v_n(z)-Z\|^2$, the conclusion is the strengthened defect bound

$$
\boxed{
0\le z m(z)\le d(z)\big(1-d(z)/\kappa_*\big).
}
$$

Compared with the usual energy trial error bound $\kappa_*-d(z)$, this gains the factor $d(z)/\kappa_*$. It directly constrains the finite-rate memory derivative by how close the full response is to the optimized local cell value. No assertion that the right side vanishes is made.

In particular equality $d(z_0)=\kappa_*$ at ONE fixed positive probe on such a subsequence would imply $D_n'(z_0)\to0$ there. The exact compressed spectral formula $D_n'(z)=\int \lambda/(\lambda+z)^2\,\eta_n(d\lambda)$ then proves that the inverse-energy mass on every compact positive rate interval vanishes on that subsequence. Since the total mass of eta is uniformly bounded, the exact response-gap kernel (which vanishes at zero and infinity) proves frequency independence at all fixed positive probes on the subsequence. This is a one-probe sufficient criterion, not an assertion of equality or uniqueness of the cell limit.

### 16.6 The precise current-level debt

The proof has canceled every fixed local potential gradient, even with uniformly slowly varying collective coefficients, against the entire physical finite-rate spectral test class. A surviving current is represented by an actual closed limiting L2 jump field with nonzero longitudinal displacement pairing and orthogonality to local exact gradients. The uniform finite-range cohomology has no additional charge-transport direction. But two analytic obligations remain: establish the appropriate L2 closure for the phase-even Gibbs jump fields, or bypass it by a direct estimate of their displacement pairing; and prove that the longitudinal transport amplitude for the density-orthogonal bounded-rate witnesses is zero (charge calibration). Cohomological uniqueness alone does not imply this amplitude is zero. An alternative sufficient target is equality between the actual response and the optimized local cell value at a fixed positive probe. Neither has been established here.

The current cancellation is at diffusive jump normalization and is a statement about the full actual generator including rungs; it is not another comparison of transport paths. No complete fixed-A memoryless law, unique coefficient, or independent certification is claimed.


## 17. Microscopic cell completeness and an exact separation of the remaining memory

Internal analytical candidate extending the Section 16 PR #4367, exact previous candidate 20dee004361ddd9fc91b6fe360dca919961cf32d. Its pre-queue routing check failed on a protected-base identity race (run 49536174818, job 152512920636); scientific replay and policy checks passed. Current protected base b0beda1d869693f8c50bbc0bf614ff0e94f542de. The following is a substantive extension, not a synchronization-only commit. Fix A>=1024 independently of n. The objective is to calibrate the optimized local cell energy against the entire actual microscopic-rate spectral correction. We establish equality at that scale, without invoking a Gibbs L2 closed-form theorem. This separates the unresolved longitudinal amplitude into genuinely finite-rate memory and a possible additional frequency-independent intermediate-scale renormalization. It does not prove the former vanishes.

### 17.1 Uniform canonical Fourier moments for local potentials

Let m=n^2, let p_j be the one-layer periodic transformed Ising count probabilities, c_n=sum_j p_j^2, and write E_j for expectation under that layer conditioned on count j. The exact bilayer law draws j with probability p_j^2/c_n, then draws its two transformed layers independently with that conditional count. WP57 and Section 7.3 give a uniform-in-n bound on max_j p_j/c_n at fixed A. Use the full discrete torus Fourier transform $T_p a=n^{-1}\sum_x e^{ip\cdot x}a_x$.

For any fixed bounded one-layer cylinder observable a and every nonzero torus character p, uniformly in n,p,

$$
\mathbb E_{\mu_n}|T_p a|^4\le C_{A,a}.
$$

Here is the extension of WP57 Sections 3–4 from single bits to a fixed support. In the short contour gas conditional on either exterior sign, center a by its sign-conditioned mean; the Fourier sum is unchanged because p is nonzero. In the fourth-moment expansion choose the position with largest nearest-neighbor distance r among the four labelled translates (repeats allowed). Its fixed support is separated from the union of the three other supports by at least r minus a fixed support diameter constant. Apply WP57 Section 3's covariance bound to this centered factor and the product of the other three (conjugate factors are allowed). The absolute expectation is at most C_a q^r for q=19/20, with the constant absorbing overlapping supports and their diameter. The number of quadruples with largest nearest-neighbor distance at most r is at most 19 m^2(2r+1)^6 by the pair-or-spanning-tree argument of WP57 Section 4. The four Fourier weights have product m^-2, so summation gives a finite constant. On the exponentially rare long-contour event bound the fourth power by m^2 times the fourth power of the cylinder supremum. This proves the estimate for the original one-layer mixture and all nonzero characters; it makes no claim of decay of uncentered zero-wavevector phase fluctuations.

Define the conditional centered structure factors

$$
s_{a,j}(p)=\mathbb E_j|T_p(a-\mathbb E_j a)|^2 .
$$

At nonzero p, Jensen and the preceding fourth moment show $\sum_j p_j s_{a,j}(p)^2\le C_{A,a}$. At zero p use the deterministic bound $s_{a,j}(0)\le4m\|a\|_\infty^2$. In particular for the bilayer count weight we have

$$
\sum_j\frac{p_j^2}{c_n}s_{a,j}(p)^2\le C_{A,a}\qquad(p\ne0).
$$

Now take a product cylinder $a_x(u)b_x(v)$ of observables from the two transformed layers. Any bounded bilayer cylinder is a finite linear combination of such products, by expansion on its finite Boolean support. Given j, write both factors as their conditional means plus centered functions. The constant term vanishes at nonzero k, and the two linear terms have uniformly bounded averaged second moments by the preceding estimates. The remaining centered product has the exact conditional identity

$$
\mathbb E\!\left[|T_k((a-\mathbb E_j a)(b-\mathbb E_j b))|^2\mid j\right]
=\frac1m\sum_p s_{a,j}(p)s_{b,j}(k-p).
$$

This is Parseval applied to the product of the two conditional covariance functions, using conditional independence, not independence of the canonical bilayer without conditioning. For p different from 0 and k, Cauchy-Schwarz in the count weights and the fourth-moment estimates bound the average of each summand by a constant independent of p. The terms p=0 and p=k have one potentially large zero-mode factor, bounded by C_a m or C_b m; the other factor has bounded averaged first moment. The factor 1/m cancels that loss. Since there are m characters, we conclude

$$
\boxed{\sup_{n,\ k\ne0}\mathbb E_{\pi_n}|T_k\phi|^2\le C_{A,\phi}}
$$

for every fixed bounded physical bilayer cylinder phi. Constants depend on its support and A. This improves the earlier crude O(n) bound of WP58 Section 9, without assuming canonical uniform spatial mixing. In particular the local cell lift $h_{n,\phi}=T_k\phi/n$ has norm O(1/n). All cancellation estimates of Section 16.1–2 for fixed potentials consequently improve to O(1/n), uniformly over the stated bounded-generator-image tests and slowly varying bounded multipliers.

### 17.2 Two rate scales and the actual cell energy

Use the scalar axial sector and exact current measure of WP58, with $a_n=\langle Z,L_nZ\rangle$, $R=QL_nZ$, $B=QL_nQ$, and $\eta_n(d\lambda)=\lambda^{-1}\langle R,E_B(d\lambda)R\rangle$. Its mass is at most a_0. Its microscopic rescaling is the pushforward measure $\mu_n^{\rm mic}$ under $s=\lambda/n^2$. Along any subsequence with local equilibrium limit, positive susceptibility limit and weak compactified microscopic measure limit $\mu^{\rm mic}$, write a_* for the bare energy limit (which exists on this subsequence by the representative local jump formula), xi for the normalized displacement field and $\kappa_*=\inf_\phi\|\xi+D_0\phi\|_{\mathrm{edge},*}^2$ as in Section 16.5.

The moment bound $\|R\|^2/n^2\le C_A$ from WP58 Sections 3–4 shows there is no atom of $\mu^{\rm mic}$ at infinity. We establish the exact sum rule

$$
\boxed{
a_*-\kappa_*=\mu^{\rm mic}((0,\infty)).
}
$$

It is an equality for the actual compressed physical generator. In particular no local-potential cell gain remains unaccounted for at rates small relative to n^2, and no inverse-energy current mass at strictly positive microscopic rates is missed by the optimized local cell problem.

### 17.3 Local trials cannot extract a hidden submicroscopic gain

For a fixed cylinder take g=Qh_{n,\phi}. Section 17.1 and contraction imply $\|g\|\le C_\phi/n$. Its zero-probe variational gain is

$$
J_n(g)=-2\mathrm{Re}\langle R,g\rangle-\langle g,Bg\rangle .
$$

Split at $\lambda=\delta n^2$. The gain from the lower spectral range is bounded above by $2\|g\|\|E_B([0,\delta n^2))R\|\le2C_\phi\sqrt{\delta a_0}$, since $\|E_B([0,\delta n^2))R\|^2\le\delta n^2 a_0$. On the upper range completing the square gives the upper bound $\eta_n([\delta n^2,\infty))$. This argument does not require a uniform spectral gap. Hence

$$
J_n(g)\le 2C_\phi\sqrt{\delta a_0}+\mu_n^{\rm mic}([\delta,\infty]).
$$

For fixed phi its energy limit exists by local convergence, and the retained projection subtraction is negligible by its O(1/n) norm and bounded bare energy. Pass to the limit (use the closed-set bound for [delta,infinity]) and then send delta to zero. Every fixed cell gain is at most the limiting strictly positive microscopic-rate mass. Taking the supremum over phi proves $a_*-\kappa_*\le\mu^{\rm mic}((0,\infty))$.

The improved canonical local Fourier bound is essential here: an O(n^-1/2) norm for the cell lift would not control its pairing with the spectral source at cutoff delta n^2.

### 17.4 Physical finite-time correctors are approximable in edge energy by fixed local potentials

For fixed microscopic time T, use the actual forward corrector $g_n(T)=Qe^{-TH}Z$ of WP58 Section 8. Compare it with $g_n^0(T)=-(1-e^{-TB/n^2})B^{-1}R$. The exact projected Duhamel identity there yields

$$
\|B^{1/2}(g_n(T)-g_n^0(T))\|\le a_0^{3/2}T/n^2 .
$$

Its zero-probe gain therefore differs by o(1) from the exact compressed gain

$$
J_n(g_n^0(T))=\int(1-e^{-2Ts})\mu_n^{\rm mic}(ds).
$$

For example use $J_n(g)=-2\mathrm{Re}\langle B^{-1/2}R,B^{1/2}g\rangle-\|B^{1/2}g\|^2$, the bound $\|B^{-1/2}R\|\le\sqrt{a_0}$ and the bounded energies of both trials.

We need a fixed-local-support approximation in the EDGE energy, not just a supremum error whose factor n could defeat a fixed truncation. Write the physical continuity equation in the complex axial sector as $HZ=(1-e^{ik})T_k j/\sqrt{\chi_n}$ with the appropriately oriented sum j of the two physical horizontal currents (the sign convention is fixed by this identity). Translation covariance gives

$$
g_n(T)=Q\,T_k\phi_{n,T}/n,\qquad
\phi_{n,T}=-\frac{n(1-e^{ik})}{\sqrt{\chi_n}}\int_0^T e^{-tH}j\,dt .
$$

For radius l truncate the physical clock process around the fixed support of j, retaining only clocks whose full read supports lie in the ball. Let $\phi_{n,T,l}$ use that truncated evolution. At fixed T,l its only n-dependent coefficient is the displayed bounded Fourier factor, which converges along the subsequence. Denote the corresponding limiting cylinder by $\phi_{T,l}$.

To control its edge error use the graphical backward-chain estimate of WP58 Section 8. Uniformly up to T the supremum error of truncation is bounded by a constant times

$$
u_T(l)=\sum_{r\ge\max(0,\lfloor(l-C)/3\rfloor)}(DT)^r/r!,
$$

with fixed constants C,D accounting for the read-support size. Moreover if a physical bond at distance d from the current support is swapped in the initial configuration, the resulting change in its full time-evolved expected current is bounded by C u_T(d), by coupling both initial configurations to the same physical clocks and marks. A nonzero difference requires a backward chain reaching the swapped bits. Both estimates hold uniformly in the initial configuration, and with periodic distances on the torus.

In the finite derivative sum $D_k(\phi_{n,T}-\phi_{n,T,l})$ at a fixed representative bond, the translates within distance l+C contribute at most $C_{A,T}(1+l)^2u_T(l)$ by the uniform truncation error. Farther translates have zero truncated derivative; sum their full influence bound over distance shells, at most $C_{A,T}\sum_{d>l-C}(1+d)^2u_T(d)$. Both bounds tend to zero as l tends to infinity for fixed T, by factorial tails, uniformly over sufficiently large n. The all-bond norm of the scaled field error therefore tends to zero. Removing the retained direction also costs a vanishing error: the unprojected ordinary norm error is bounded by the uniform truncation error, since $T_k/n$ is a weighted average of n^2 translates; the retained energy is bounded by a_0 times its squared norm. Replacing the limiting Fourier coefficient by its finite-n value for fixed l makes a further o(1) energy error. Thus

$$
\lim_{l\to\infty}\limsup_n
\|B^{1/2}(g_n(T)-Qh_{n,\phi_{T,l}})\|=0 .
$$

This proof works in the actual fixed-count chain, with rungs included and no artificial phase fixing. The bounded-time truncation is a proof approximation, not a modified equilibrium dynamics. In particular T is fixed before the limit in l; we do not claim the same estimate uniformly over growing T at fixed support.

The exact gain functional is Lipschitz on bounded energy balls in the energy norm, by the same inverse-energy source bound used above. For each fixed T the preceding approximation implies

$$
\int(1-e^{-2Ts})\mu^{\rm mic}(ds)\le a_*-\kappa_* .
$$

The integral limit follows from weak compactified convergence; its integrand is continuous with value one at infinity. Increase T to infinity and apply monotone convergence. Together with Section 17.3 and the absence of mass at infinity this proves the sum rule. It also gives the physically constructive equality

$$
\lim_{T\to\infty}\lim_n
\langle Z+g_n(T),L_n(Z+g_n(T))\rangle=\kappa_* .
$$

The inner limit is along the specified equilibrium/microscopic spectral subsequence. Thus physical forward evolution on microscopic time exhausts exactly the optimized cell correction, not merely a fixed fraction of it.

### 17.5 What the material can still remember: exact scale separation

Extract also the compactified diffusive spectral limit $\eta$ of $\eta_n$ along the same subsequence. Since every fixed positive microscopic cutoff corresponds to diverging diffusive rates, $\eta(\{\infty\})\ge\mu^{\rm mic}((0,\infty))$. More explicitly for continuity points delta>0 of the microscopic measure and any finite M, the closed compactified interval [M,infinity] contains the microscopic window [delta n^2,infinity] for all sufficiently large n. Pass to the limits and then increase M and decrease delta. Define

$$
\gamma_*=\eta(\{\infty\})-\mu^{\rm mic}((0,\infty))\ge0 .
$$

This is a possible additional inverse-energy mass at rates diverging on diffusive time but vanishing relative to microscopic n^2. The terminology denotes the difference of the two weak-limit masses; it does not assume a particular intermediate time scale or a separate physical mode.

For fixed z>0 the response kernel $\lambda/(\lambda+z)$ extends continuously to the compactified half-line, with values zero and one at the endpoints. The exact physical response and the microscopic sum rule give

$$
\boxed{
d(z)=\kappa_*-\gamma_*-
\int_{(0,\infty)}\frac{\lambda}{\lambda+z}\,\eta(d\lambda).
}
$$

The three terms have different meanings. The first is the calibrated, fully exhausted microscopic cell value. The second is a frequency-independent additional renormalization which could escape below every fixed positive microscopic cutoff. The third is the only possible frequency-dependent correction. In particular

$$
\lim_{z\to\infty}d(z)=\kappa_*-\gamma_*,
\qquad
d'(z)=\int_{(0,\infty)}\frac{\lambda}{(\lambda+z)^2}\,\eta(d\lambda).
$$

Differentiation is of this limiting integral on compact positive probe intervals, justified by the bounded continuous derivative kernel and finite mass. No interchange with an uncontrolled derivative at zero is needed. Consequently frequency independence is equivalent to the vanishing of the restriction of eta to (0,infinity); it is NOT equivalent to equality with the local cell value, because gamma_* might be positive even when no finite-rate memory survives. Section 16.5's one-probe equality remains sufficient but need not be necessary.

The exact remaining longitudinal calibration target can now be stated without mixing these two effects: for every finite-rate density-orthogonal compressed spectral witness of Section 16.3, its limiting displacement pairing must vanish. Equivalently the difference between the physical response at two fixed positive probes must tend to zero. Proving that the microscopic cell correction exhausts the positive microscopic-scale mass does not bound the part of the spectrum collapsing to zero on that scale. In particular our new sum rule cannot be used to assert the sought autonomy merely by sending microscopic T to infinity after n. This is the order-of-limits obstruction, not an identified surviving memory mechanism. No finite-rate witness for the actual growing material, full Gibbs L2 calibration, unique limiting coefficient or independent certification is claimed.


## 18. Physical fast-plateau corrector and exact finite-rate calibration

Internal analytical candidate continuing Section 17, admitted in PR #4367 at protected merge df5b5df4c847af74c5cff5358e1f0322cb1fc39e. Fix A>=1024 and a common subsequence as in Section 17. The objective is to remove ALL diverging diffusive-rate current contributions, without requiring them to be microscopic. No change of physical generator, new work package, or mathematical certification is made.

### 18.1 The smallest energy accessible with vanishing observable displacement

Write $K_*=\kappa_*-\gamma_*=\lim_{z\to\infty}d(z)=a_*-\eta(\{\infty\})$. Section 14.6 implies $K_*\ge d(1)>0$. For any sequence $u_n\in Q$ of ordinary norm tending to zero, the exact physical resolvent variational formula gives

$$
\langle Z+u_n,L_n(Z+u_n)\rangle\ge D_n(z)-z\|u_n\|^2 .
$$

Take the liminf at fixed z, then the supremum over z>0. Thus every such trial has limiting lower energy at least K_*, regardless of support, spatial localization or intermediate time scale.

This lower bound is attained by a forward physical corrector. For fixed diffusive time t>0 the functions $1-e^{-t\lambda}$ and $(1-e^{-t\lambda})^2$ are continuous on the compactified rate axis, with value one at infinity and zero at zero. After the thermodynamic limit, sending t down to zero leaves exactly the atom at infinity. A slow diagonal choice $\tau_n\downarrow0$ therefore gives, for j=1,2,

$$
\int(1-e^{-\tau_n\lambda})^j\,\eta_n(d\lambda)\longrightarrow\eta(\{\infty\}).
$$

Explicitly take t=1/l on successive sufficiently late subsequence intervals so that both integral errors at this fixed t are at most 1/l, and choose each onset n>=l^2. This also ensures $n^2\tau_n\to\infty$. No prescribed power of n is justified for these onset indices.

Put

$$
g_n=Qe^{-\tau_n L_n}Z,\qquad
g_n^0=-(1-e^{-\tau_n B})B^{-1}R,\qquad W_n=Z+g_n .
$$

Use the actual physical projected Duhamel estimate of WP58 Section 8 in diffusive time: $\|g_n\|^2\le a_0\tau_n$ and $\|B^{1/2}(g_n-g_n^0)\|\le a_0^{3/2}\tau_n$. The first and second filter integrals respectively equal $-\langle R,g_n^0\rangle$ and $\|B^{1/2}g_n^0\|^2$. The uniform inverse-energy source bound transfers both limits to g_n. Consequently

$$
\langle Z,L_nW_n\rangle\to K_*,
\qquad
\langle W_n,L_nW_n\rangle\to K_* .
$$

This proves the exact variational calibration

$$
\boxed{K_*=\inf_{\substack{u_n\in Q\\\|u_n\|\to0}}\liminf_n
\langle Z+u_n,L_n(Z+u_n)\rangle.}
$$

Unlike the local cell infimum, the minimizing class includes all intermediate renormalization. The recovery sequence is forward evolution by the full physical heat bath (including rungs), not an assumed coarse evolution. The diagonal window is an existence construction along the specified subsequence, not a uniform implementable stopping time or a fixed-support localization result.

### 18.2 All vanishing-norm rearrangements are calibrated

Let $h_n\in Q$ have norm tending to zero and bounded physical energy. Then

$$
\langle h_n,L_nW_n\rangle\longrightarrow0 .
$$

For proof, if the absolute pairing stays above delta along a further subsequence, multiply h_n by a unit complex phase so the real part is positive and subtract a fixed small multiple of that rotated field from W_n. The new affine correction still has norm tending to zero. Its energy is at most the energy of W_n minus twice that multiple times delta plus the squared multiple times the common energy bound. Choose the multiple small enough for a strictly positive gain. This contradicts the lower bound of Section 18.1 on that subsequence. The argument gives uniformity for any family with a common vanishing norm bound and common energy bound, by selecting a violating sequence.

In particular the locally weak jump field of W_n (Section 16.3) is closed, orthogonal to every fixed cylinder gradient, and its displacement pairing is K_*. The last statement follows from the local convergence of the displacement field and the exact energy pairing with Z. It is not asserted that the locally weak field has squared norm K_*: nonlocal energy can be lost by weak convergence. This calibration does not use an L2 closed-form classification.

### 18.3 The fast-corrected current has no escaping high-rate mass

Let $S_n=R+Bg_n=QL_nW_n$ and define its inverse-energy spectral measure

$$
\rho_n(d\lambda)=\lambda^{-1}\langle S_n,E_B(d\lambda)S_n\rangle .
$$

In the inverse-energy Hilbert space,

$$
\|B^{-1/2}S_n-e^{-\tau_n B}B^{-1/2}R\|
\le a_0^{3/2}\tau_n .
$$

For bounded vectors x,y the difference of their scalar spectral measures tested against any function bounded by one is at most $\|x-y\|(\|x\|+\|y\|)$, by expanding the two quadratic pairings. Thus rho_n differs in total variation by o(1) from $e^{-2\tau_n\lambda}\eta_n(d\lambda)$. On every compact finite-rate interval the filter tends uniformly to one. Its total mass tends to $\eta([0,\infty))$, since the integral of $1-e^{-2\tau_n\lambda}$ is twice the first filter integral minus the second. For any continuous test on the compactified half-line, subtract its value at infinity and approximate the remaining function by finite-support continuous tests; the mass bound makes the approximation uniform in n. We conclude

$$
\rho_n\ \Longrightarrow\ \eta|_{[0,\infty)} .
$$

The right side is regarded as a compactified measure with zero infinity atom. In particular this single physical corrector removes precisely the diverging-rate contribution while preserving every finite-rate current component, including possible mass at zero. It cannot conceal genuine finite-positive-rate memory by a choice of intermediate relaxation window.

### 18.4 A necessary and sufficient one-probe energy comparison

For every fixed z>0 use the actual normalized optimizer v_n(z) of Section 16.1. The exact affine energy identity gives

$$
\begin{aligned}
\|(L_n+z)^{1/2}(W_n-v_n(z))\|^2
&=\langle W_n,L_n W_n\rangle+z\|g_n\|^2-D_n(z)\\
&\longrightarrow K_*-d(z)\\
&=\int_{(0,\infty)}\frac{\lambda}{\lambda+z}\,\eta(d\lambda).
\end{aligned}
$$

Equivalently the left side is the squared compressed inverse-energy residual of $R+(B+z)g_n$. Thus matching the calibrated fast plateau at ONE fixed positive probe is now both necessary and sufficient for eliminating finite-rate memory. It no longer asks for microscopic completeness at diffusive scales. For 0<epsilon<M, the mass on [epsilon,M] is bounded by $(\epsilon+z)(K_*-d(z))/\epsilon$. The zero atom plays no role.

Cauchy-Schwarz applied to the actual physical energies gives a sharper derivative bound than Section 16.5. Indeed $L_nv_n=D_n(z)Z-z(v_n-Z)$, and the norm of g_n tends to zero, so $\langle W_n,L_nv_n\rangle\to d(z)$. Taking limits gives

$$
0\le z d'(z)\le d(z)(1-d(z)/K_*).
$$

There is also a two-endpoint refinement. Let $d_0=\lim_{z\downarrow0}d(z)\ge0$. With $p=\lambda/(\lambda+z)$ on the finite positive spectrum, the mass there is $K_*-d_0$, its p-integral is $K_*-d(z)$, and its p(1-p)-integral is $zd'(z)$. Cauchy-Schwarz proves, if K_*>d_0,

$$
zd'(z)\le\frac{(K_*-d(z))(d(z)-d_0)}{K_*-d_0}.
$$

If K_*=d_0 the finite-rate measure is already zero. No positivity of d_0 is needed or established by this refinement.

The exact remaining physical estimate is $d(z)=K_*$ at one fixed z>0 along every common subsequence, or the equivalent vanishing residual after the plateau calibration. We have constructed the minimum-energy small-norm physical lift and removed the ambiguity from its escaping current mass. We have NOT proved equality with the finite-probe optimizer: this requires a charge-calibration or equivalent physical replacement estimate for density-orthogonal finite-rate witnesses. Neither the diagonal construction nor finite algebra fixtures establish that estimate. No unique coefficient, full fixed-A autonomy, or independent certification is claimed.

## 19. Density-normalized binary-gradient replacement

Internal analytical candidate. Fix A>=1024. We now remove the binary-gradient term R_2 of Section 7.4 from every bounded positive-rate spectral window of the actual compressed generator. The proof uses averaged conditional count replacement, not a gap estimate uniform over boundary conditions or growing boxes. The higher-order nongradient term R_3 remains the current-normalized obstruction.

### 19.1 Oriented limiting Gibbs law

Along any subsequence extract a further subsequence on which the oriented minority short-gas law converges locally to a translation-invariant law nu. WP57 Section 3 gives the exponential support-mixing bound with q=19/20 for arbitrary separated finite supports; it passes to nu and extends to bounded exterior-measurable functions by cylinder approximation. Fixed local cylinder sums have variance bounded by a constant times their squared weight norm, and centered sums over B sites have fourth moment O(B^2) by the isolated-point argument of WP57 Section 4 (for cylinders subtract their fixed support diameter in the distance estimate).

The oriented plus up-bit mean is at least 3/4, by the fill counting in WP58 Section 10. Thus the probability that the actual majority count selects the wrong orientation on the short event is O_A(n^-4), by the centered fourth moment of the count. The long event has probability at most 3n^2 2^-n. The oriented plus law is consequently asymptotically equal in total variation to the full one-layer periodic Gibbs law conditioned on majority plus. For a fixed box, the majority event is measurable outside the box except when the total count is within the box volume of half filling, also an event of probability tending to zero by the same estimates. The finite periodic Gibbs conditional identity therefore passes to the local limit of the oriented plus law, by testing it against bounded exterior cylinders. Complementing gives the Gibbs conditional identity for nu (the minority law). No finite-volume uniform mixing in fixed boundary data is inferred.

For a real fixed bounded local cylinder V write t_i for the minority bit, p=E_nu t_0, and define the summable covariances

$$
s=\sum_h\mathrm{Cov}_\nu(t_0,t_h),\qquad
c=\frac{\sum_h\mathrm{Cov}_\nu(V_0,t_h)}{s}.
$$

Here s>0: the variance of the count in a square of side b, divided by b^2, tends to s by summability. Conditioning outside one checkerboard class of the square leaves independent Bernoulli variables whose probabilities are in [r,1-r], where r=(1+A^4)^-1, giving a uniform positive lower bound on that normalized variance.

### 19.2 Averaged block-count projection lemma

Set F_i=V_i-E_nu V_0-c(t_i-p), let B be a square of side b, and let B' be the anchors whose fixed supports fit within B. Let N_B be its count, H_B the sigma algebra generated by the exterior and N_B, and

$$
U_b=b^{-1}\sum_{i\in B'} F_i,\qquad X_b=b^{-1}(N_B-E_\nu N_B).
$$

We claim that

$$
\|E_\nu[U_b\mid H_B]\|_2\longrightarrow0.
$$

The covariance row bound gives uniformly bounded second moments and the fourth-moment argument above gives uniformly bounded fourth moments. The joint central limit theorem for (U_b,X_b) follows directly from the exponential support-mixing bound: partition into squares of side floor(b^(1/3)) separated by strips of width K log b for a sufficiently large constant K. The omitted fraction tends to zero, so the normalized omitted sums tend to zero in L2 by the row bound. The characteristic function of the retained block sums differs from the product of their characteristic functions by at most a polynomial in b times q^(K log b minus the fixed support margin), by successive covariance estimates between one block and the union of the preceding blocks. The variance of independent block copies tends to the covariance-sum variance of the original normalized sum (cross-block covariances vanish by separation and summability). Each normalized centered block sum is uniformly O(b^-1/3); Taylor expansion of the independent factors gives the Gaussian characteristic function for each linear combination. By the definition of c the limiting cross covariance is zero. Degenerate U variance is permitted. Uniform second moments then imply E_nu[U_b exp(i u X_b)] tends to zero for each fixed real u.

This convergence is uniform when the integrand is multiplied by any exterior-measurable G with absolute value at most one. Indeed remove a boundary strip of width K log b from both centered sums, incurring L2 errors O(sqrt(b log b)/b). Cauchy-Schwarz and the Lipschitz bound for the exponential control the error in the product at fixed u. The remaining integrand has supremum O(b), support size O(b^2), and distance at least K log b minus a fixed margin from the exterior. Its covariance with G is o(1), uniformly, by the same mixing bound.

There is also an integrable envelope, uniform in G and b large, for |u|<=pi b. Split U_b into sums with anchors in the two halves of B. For either partial sum, condition on all sites except a checkerboard subset of the opposite half, separated from its supports by the fixed cylinder diameter. This subset has at least a constant times b^2 sites. The partial sum and G are measurable under the conditioning. The Gibbs conditional law on the subset is independent Bernoulli with probabilities in [r,1-r]. The product of their characteristic-function moduli at u/b is bounded by exp(-a_A u^2), with a_A>0, using sin^2(u/(2b)) >= u^2/(pi^2 b^2) on the stated interval. The row bound controls the L1 norms of the partial sums. Hence

$$
\sup_{|G|\le1,\ G\ {\rm exterior}}
|E_\nu[U_b e^{iuX_b}G]|\le C_A e^{-a_A u^2}.
$$

For a bounded H_B-measurable test H of absolute value at most one write H=G_j(exterior) on N_B=j. Restrict first to |j-E_nu N_B|<=R b. The tail pairing costs at most C_A/R by Chebyshev and Cauchy-Schwarz. For each retained count, integer Fourier inversion and the variable u=b theta bound the absolute pairing by

$$
\frac1{2\pi b}\int_{-\pi b}^{\pi b}
\sup_{|G|\le1,\ G\ {\rm exterior}}|E_\nu[U_b e^{iu X_b}G]|\,du.
$$

There are O(R b+1) retained counts. Dominated convergence gives o(1) at fixed R, then R tends to infinity. Taking H to be the sign of the conditional expectation proves L1 convergence; Jensen gives uniform L4 bounds and interpolation gives the claimed L2 convergence. This argument is an averaged conditional projection estimate under nu, NOT a uniform equivalence of ensembles for arbitrary boundary data.

### 19.3 Physical finite-rate annihilation

Return to the canonical bilayer along the subsequence defining nu. In each layer use the count-based sign sigma and minority bits t (ties may be fixed deterministically), so that u=(1-sigma)/2+sigma t. The sign is invariant under intralayer exchanges. For a signed density-normalized Fourier sum the L2 error from replacing the contour sign and bits by these count-based versions is o(1): the squared supremum is O(n^2), the one-layer exceptional probability is O_A(n^-4)+3n^2 2^-n, and the marginal transfer ratio p_N/c_n is uniformly bounded at fixed A.

Use the centered cylinder $F_i^{(n)}=V_i-c t_i-\beta_n$, where beta_n is the oriented short-gas expectation of V_0-c t_0. This centers the observable exactly in the finite short gas and beta_n tends to E_nu V_0-c p. The signed Fourier sum of V differs from c times the transformed up-bit Fourier sum by exactly the signed Fourier sum of F^(n), because the weights sum to zero.

Tile by disjoint squares of fixed side b, with a one-cell corridor and leftover boundary strips of width at most b+1. Retain only anchors whose cylinder supports fit inside a square. Omitted anchors have fraction O(1/b+b/n), with constants depending on the fixed support. In the oriented short gas the row bound gives an L2 error at most a constant times the square root of that fraction. Replacing the weight within a block by its center weight a_B costs O(b/n) in L2 by the same row bound. The marginal transfer and exceptional-event estimate give these bounds in the actual signed canonical layer, up to o(1) at fixed b.

For each block define $G_B=\sigma\sum_{i\in B'}F_i^{(n)}$. Let K_B condition on everything outside that one-layer block (including the other layer) and its own count. The Gibbs conditional law is the one-layer finite Gibbs weight with its given boundary and count, since the global equal-count constraint is then exhausted. The count-based sign is measurable under K_B. Write $K_B G_B=\sigma h_{B,n}(t)$: h depends only on the block count and its neighboring boundary bits through this finite conditional law, and has supremum O(b^2).

For arbitrary bilayer f the fixed-box comparison gives

$$
\sum_B\|(1-K_B)f\|_2^2
\le \frac{C_{A,b}}{n^2}\langle f,L_nf\rangle .
$$

Indeed the finite count sector in one connected square is connected by nearest-neighbor exchanges, singleton sectors require no estimate, all active rates have a fixed positive lower bound, and there are only finitely many boundary configurations and counts at fixed b. Compare to the uniform count sector by finite weight ratios, or take the maximum of these finitely many inverse gaps. Sum conditional forms over disjoint intralayer bond sets and use the full physical Dirichlet form. No bound on C_{A,b} as b grows is needed. Conditional centering and Cauchy-Schwarz give

$$
|\langle\sum_B a_B(G_B-K_BG_B),f\rangle|
\le C'_{A,b}n^{-1}\langle f,L_nf\rangle^{1/2}.
$$

It remains to control the conditional means, not just the centered pieces. In the oriented short-gas law the local h_{B,n} converges at fixed b in moments to the conditional mean of the unnormalized centered block sum under nu, by local convergence and the finite Gibbs conditional identity from Section 19.1. In particular its limiting mean is zero, and its limiting variance divided by b^2 tends to zero as b tends to infinity by Section 19.2. For the centered block variables, pairs of blocks with neighboring grid indices (including periodic neighbors) have covariance bounded by their common variance. There are only boundedly many such blocks. Other pairs have support distance at least b minus a fixed constant, and the support-mixing estimate bounds their absolute covariances by C b^6 q^distance. The sum of these distant bounds in each row is at most a polynomial in b times q^b, using the two-dimensional ball count. Thus the squared norm of the weighted centered block sum is at most

$$
\frac{C}{b^2}\big(\mathrm{Var}_{\rm short}(h_{B,n})
+\mathrm{poly}(b)q^b\big).
$$

The factor b^-2 is from the number of blocks and |a_B|<=1/n. The mean contribution tends to zero for each fixed b: the center weights form a geometric sum in the axial coordinate, whose absolute sum in that coordinate before the 1/n normalization is bounded uniformly in n at fixed b (the uncovered remainder is less than b+1); multiplication by the number of transverse blocks and 1/n is bounded. The block mean itself tends to zero. Therefore the signed conditional-mean sum tends to zero in L2 in the iterated limit n then b. To transfer to the physical canonical layer use the one-layer marginal ratio and the short-gas representation with uniform global sign; on the exceptional event the entire sum has supremum O(n), giving negligible squared error as above.

Combining all these estimates first at fixed b and then increasing b proves, on this subsequence, for each finite M,

$$
\sup_{\|f\|\le1,\ \langle f,L_nf\rangle\le M}
|\langle T_k(\sigma_u V^u-\sigma_v V^v)-c T_k(u-v),f\rangle|
\longrightarrow0 .
$$

The same coefficient c applies to both layers. For V the actual polynomial in Section 7.1, the first term is T_k Phi with the original contour convention. When f is in Q the density term is zero. The bounded prefactors in R_2 and the positive susceptibility floor therefore imply

$$
\boxed{\|E_B([0,M])R_2\|\longrightarrow0.}
$$

Here E_B is the spectral projection of the compressed physical generator (B now denotes that generator, not a spatial block). Every unit vector in its indicated range has full physical energy at most M. The conclusion holds on the full sequence: otherwise a violating subsequence admits an oriented local limit and the preceding argument yields a contradiction. Uniqueness of the susceptibility, of the oriented local limit, or of c is not required for the projected statement.

For I=[epsilon,M] with epsilon>0, the reverse triangle inequality now gives

$$
\left|\sqrt{\eta_n(I)}-\|B^{-1/2}E_B(I)R_3\|\right|
\le\epsilon^{-1/2}\|E_B([0,M])R_2\|\longrightarrow0 .
$$

The remaining finite-rate memory is entirely determined by the higher-order algebraic current remainder. This is not a proof that it vanishes. In particular, the replacement lemma acts on density-normalized local sums; R_3 multiplies such a sum by a coefficient of order n. Neither the fixed-box estimate nor the iterated-limit count projection controls that multiplication. The direct reversible collision mask in Section 7.5 is also not identical to R_3. The remaining task is a current-normalized cancellation for R_3 after fast relaxation, or a persistent finite-rate witness for it. No independent certification or fixed-A autonomy is claimed.

### 19.4 Exact regression fixture and evidence boundary

An independent Bernoulli fixture tests the algebra of the count regression, not the low-temperature Gibbs replacement theorem. For N even, put V equal to the number of occupied disjoint pairs and let J be the total count of independent Bernoulli(p) sites. Then E[V|J=j]=j(j-1)/(2(N-1)), and the density regression coefficient of V on J is p. The exact binomial sum gives

$$
N^{-1}\mathrm{Var}(E[V-pJ\mid J])
=\frac{p^2(1-p)^2}{2(N-1)}.
$$

Without subtracting pJ the variance divided by N is larger by p^3(1-p), which does not vanish. The fixture tests both formulas at three densities and four sizes. The physical interacting limit rests on Sections 19.1-19.3, not on this independent fixture.


## 20. Calibrated density force and strictly positive zero-frequency response

Internal analytical candidate continuing Section 19, admitted via PR #4372 at protected merge ee566e5b488ac33ee8ec730b7a370cc7ee2f20ed. Fix A>=1024. We construct a comparison density force calibrated uniformly against the full bounded-energy physical test class. This yields a positive lower bound for the limiting zero-frequency response, rather than a bound degenerating as the probe tends to zero. It also subtracts a strictly positive density-only contribution from the energy budget available for higher-order memory. The comparison operator is a proof device; the actual L and B are unchanged.

### 20.1 Factorized reversible conditional exchanges

Use physical occupations x_a and the two cell checkerboard colors. Each color contains N=n^2 physical sites across both layers. Given the opposite color, let p_a denote the Bernoulli probability at site a determined by its four physical intralayer neighbors and the unconditioned Gibbs weight. In the lower layer this is the physical-bit probability, not the transformed-bit probability. Put r=(1+A^4)^-1. All p_a lie in [r,1-r]. Conditional on the opposite color, the remaining law is exactly the corresponding weighted independent-bit law conditioned on its total physical count. There is no vertical Gibbs interaction, including for two sites in the same cell.

Define

$$
h_a=(1-p_a)x_a,\qquad j_a=p_a(1-x_a).
$$

For each unordered same-color pair a,b, including different layers, take exchange rate $c_{ab}=h_a j_b+h_b j_a$. The auxiliary positive generator M is the sum over both colors and all such pairs of the rate-weighted transposition generators, with common prefactor 1/N. Detailed balance holds exactly: on active endpoints the forward/backward ratio is the ratio of the conditional Gibbs odds at the arriving and departing sites; the frozen color and the free count are unchanged. The rates are bounded by one. This is not a product approximation to the full equilibrium.

The sharp physical moving-particle estimate in Section 15.2 gives a constant C_A>=1, independent of n, such that

$$
\langle f,Mf\rangle\le C_A\langle f,L_nf\rangle.
$$

Indeed sum the endpoint bound along deterministic shortest horizontal-then-vertical paths with optional destination rungs. Their lengths are O(n); each physical intralayer bond is used by O(n^3) endpoint pairs, and each rung by O(n^2). The normalization 1/N cancels two powers of n. This establishes the comparison for arbitrary f on the full canonical space, not a gap assertion about the auxiliary operator. All subsequent energy estimates use the actual L_n.

### 20.2 Density regression of the complete comparison drift

Use the complex first axial sector as in Section 16. Let $w_a=e^{ik a_1}/(n\sqrt{\chi_n})$ on both physical layers. Thus $Z=\sum_a w_a x_a$ because the constant Fourier sum vanishes. For each color iota denote its average over N sites by an overbar with subscript iota. The exact factorization of the pair current is $h_a j_b-h_b j_a$. It gives

$$
MZ=\sum_{\iota}
\left[\overline j_{\iota}\sum_{a\in\iota}w_a h_a
-\overline h_{\iota}\sum_{a\in\iota}w_a j_a\right].
$$

This identity includes all same-color cross-layer moves and does not require independence between the two actual canonical layers.

Pass to any common subsequence on which the oriented minority gas converges locally to nu as in Section 19.1 and the physical susceptibility and current measures converge as in Section 17. The infinite-volume conditional probability of its minority bit at a site, given every other site, is p_t, the same local four-neighbor Gibbs function in the minority variables. Put

$$
b_*=\mathbb E_\nu[p_t(1-p_t)],\qquad
s=\sum_y\mathrm{Cov}_\nu(t_0,t_y).
$$

The bounds in Section 19.1 give s>0 and s uniformly bounded above at fixed A; also $b_*\ge r(1-r)>0$.

For either color, both empirical averages in the drift identity converge in L4 to b_*. To see this, work first in each one-layer oriented short gas. The uniform row covariance bound gives variance O_A(n^-2) of every bounded local cylinder averaged over a checkerboard. Local convergence gives its mean limit. By the Gibbs conditional identity, h and j both have limiting mean b_* in the minority phase. Their means are interchanged by complement, and therefore have the same limit in either orientation. Boundedness upgrades convergence in L2 to L4. The rare long-contour event is negligible, and the one-layer marginal transfer ratio of Section 7.3 is bounded. These arguments apply to the lower physical layer as well. Taking sums over the two layers proves the stated empirical convergence, without using unconditioned two-layer independence after canonical matching.

Each color-restricted weighted local Fourier sum of h or j has bounded L4 norm. It is half the sum or difference of two one-layer Fourier sums, with characters k and k+(pi,pi), both nonzero for sufficiently large n, followed by layer summation and the bounded susceptibility normalization. Apply Section 17.1 and the marginal ratio. Holder's inequality in the exact drift identity thus gives

$$
\left\|MZ-b_*\sum_a w_a(x_a-p_a)\right\|_2\longrightarrow0.
$$

The local conditional innovation V in minority variables is $V=t-p_t$. Its mean is zero under nu, and

$$
\mathrm{Cov}_\nu(V_0,t_y)=0\ (y\ne0),\qquad
\mathrm{Cov}_\nu(V_0,t_0)=b_*.
$$

These are exact Gibbs conditional-expectation identities; they do not neglect interactions. Hence its density regression coefficient in Section 19.2 is b_*/s. Under complement the innovation changes sign. Apply the general signed one-layer cylinder replacement of Section 19.3 to V, and divide by the physical susceptibility normalization. The result, for every fixed finite H, is

$$
\boxed{
\sup_{\|f\|\le1,\ \langle f,L_nf\rangle\le H}
|\langle MZ-\beta_* Z,f\rangle|\longrightarrow0,
\qquad \beta_*=\frac{b_*^2}{s}>0 .
}
$$

The sign convention is immaterial because the physical lower layer is the complement of its transformed layer; its innovation contributes the negative of the corresponding transformed innovation. The replacement is valid on the full stated test class, not just on observables of the comparison variables. In particular the norm of MZ is uniformly bounded and $\langle Z,MZ\rangle\to\beta_*$. No statement is made that MZ converges to beta_* Z in ordinary norm. On density-orthogonal bounded physical rates its projected coupling vanishes.

### 20.3 A uniform lower bound down to zero frequency

By positive-form Cauchy-Schwarz and the comparison estimate,

$$
|\langle MZ,f\rangle|^2\le
C_A\langle Z,MZ\rangle\langle f,L_nf\rangle .
$$

Combined with the calibrated drift, this proves, for every sequence of tests with bounded norm and bounded physical energy,

$$
\liminf_n\big[\langle f,L_nf\rangle
-\ell_*|\langle Z,f\rangle|^2\big]\ge0,\qquad
\ell_*=\beta_*/C_A>0 .
$$

The constants can be bounded away from zero uniformly over the extracted oriented limits at each fixed A: the conditional lower bound for b_* and the summable covariance upper bound for s are uniform.

Apply this inequality to the actual normalized optimizer v_n(z) at any fixed z>0. Its norm is bounded at that probe and its energy is at most a_0, with $\langle Z,v_n(z)\rangle=1$. The exact energy identity from Section 16 gives

$$
d(z)-zd'(z)\ge\ell_* .
$$

In particular

$$
\boxed{d_0=\lim_{z\downarrow0}d(z)\ge\ell_*>0.}
$$

This improves Section 14.6, whose lower bound degenerates as z tends to zero. The order of limits is essential: this is the zero-frequency limit AFTER the common thermodynamic subsequence, not a uniform finite-volume estimate of D_n(0). It requires neither a spectral gap on the full physical space nor absence of finite-positive-rate memory.

There is a further direct spectral consequence. For $f_n=E_{L_n}([0,\delta])Z$ one has $\langle Z,f_n\rangle=\|f_n\|^2$, norm at most one, and energy at most $\delta\|f_n\|^2$. The same calibrated inequality yields

$$
\limsup_n\|E_{L_n}([0,\delta])Z\|^2\le\delta/\ell_*.
$$

In particular any limiting normalized full density spectral probability has no atom at zero. More strongly its inverse first moment is at most 1/ell_* by the limit of its Stieltjes transform at positive probes, since $\widehat c(z)=1/(d(z)+z)$. This says the observed density is not diffusive-scale frozen, not that its finite positive rates are concentrated at one point. The compressed current measure eta is a different measure; we have not excluded its atom at zero by this reasoning.

### 20.4 Subtract the calibrated density-only energy from the remaining current budget

Let W_n be the full fast-plateau recovery sequence of Section 18. Both W_n and v_n(z) have bounded norm and physical energy, and their pairings with Z are one. Apply Section 20.3 to every fixed linear combination of these two vectors. Their physical energy matrix converges by Section 18.4. It follows that the matrix

$$
\begin{pmatrix}
K_*-\ell_* & d(z)-\ell_*\\
d(z)-\ell_* & d(z)-zd'(z)-\ell_*
\end{pmatrix}
$$

is positive semidefinite. In particular K_*>=ell_*. If equality holds, d(z)=K_* for all positive z and there is no finite-rate memory. Otherwise

$$
\boxed{
0\le zd'(z)\le
\frac{(d(z)-\ell_*)(K_*-d(z))}{K_*-\ell_*}.
}
$$

The positive finite-rate mass in Section 17 is at most K_*-ell_* because it equals K_*-d_0. This bound does not penalize intermediate-scale renormalization. The two-endpoint refinement in Section 18.4 is at least as sharp when d_0 itself is known; here ell_* supplies a constructive strictly positive lower endpoint.

For f density-orthogonal in a bounded compressed-rate window, the calibrated comparison coupling vanishes, so one may subtract M/C_A from L_n in the higher-order current pairing, up to o(1). The remainder is a positive quadratic form by Section 20.1; it is not a Markov generator. This identifies a density-only contribution to the physical energy budget which cannot by itself sustain finite-rate memory. It does NOT show that the remaining positive form is exhausted by fast renormalization. The next decisive task is to construct a sharp physical charge flow or prove saturation of this density calibration at K_*, or directly annul the remaining R_3 pairing. The present comparison constant is a bound, not a sharp conductivity. Fixed-A autonomy and independent certification remain open.

### 20.5 Dual physical charge-flow target, with no rate cutoff in the target

Use the all-bond Hilbert norm of Section 16.2 and write $\nabla_n f=n^2\Delta f$ for the physical jump field. Its adjoint in that weighted edge norm is denoted $\nabla_n^*$, so $\nabla_n^*\nabla_n=L_n$. The adjoint here is a finite-dimensional divergence with a fixed sign convention. Call an edge field J_n a charge flow if its physical divergence tends to the normalized density in ordinary equilibrium norm:

$$
\|\nabla_n^*J_n-Z\|\longrightarrow0.
$$

There exists such a sequence of bounded-cost flows without invoking a uniform finite-volume inverse-density bound. Indeed the complete comparison drift $M_nZ$ has a finite-volume physical inverse-energy bound $C_A\langle Z,M_nZ\rangle$ by the Cauchy-Schwarz estimate in Section 20.3. Equivalently it has a physical flow representation of squared edge norm at most that quantity, by finite-dimensional energy duality. This does not require the auxiliary comparison moves themselves to be physical edges.

Let $S_n(t)=e^{-tL_n}$. The calibrated regression in Section 20.2 implies for each fixed t>0

$$
\|S_n(t)(M_nZ-\beta_* Z)\|\to0,
$$

because S_n(t) maps the ordinary unit ball to a physical energy ball of radius squared at most 1/(2et). Take a slow diagonal $t_n\downarrow0$ along the common subsequence to preserve this convergence. Also $\|(I-S_n(t_n))Z\|^2\le a_0t_n$. A charge flow is therefore obtained by taking the minimal physical flow with source $S_n(t_n)M_n Z/\beta_*$. The source is centered and physical inverse energy is contracted by S_n(t_n). Its squared edge norm has limsup at most $C_A/\beta_*=1/\ell_*$. The use of minimal flows here is an existence argument, not an efficient algorithm for constructing them.

We can sharpen the cost target exactly. For every charge-flow sequence J_n of bounded cost, test its divergence against $u_n(z)=(L_n+z)^{-1}Z$ at fixed z>0. Its ordinary norm is uniformly bounded at fixed z. The divergence pairing tends to $1/(d(z)+z)$ and the squared jump norm of u is at most $\langle Z,u\rangle$. Cauchy-Schwarz gives

$$
\liminf_n\|J_n\|_{\mathrm{all},n}^2\ge\frac{1}{d(z)+z}.
$$

Send z down to zero. Conversely use $J_n=\nabla_n u_n(z_n)$ at a slow diagonal $z_n\downarrow0$ chosen so that $\langle Z,u_n(z_n)\rangle\to1/d_0$. The norm of its divergence error is at most $\sqrt{z_n\langle Z,u_n(z_n)\rangle}$ by spectral calculus, and its cost is at most $\langle Z,u_n(z_n)\rangle$. This proves the exact dual characterization

$$
\boxed{
\inf_{\|\nabla_n^*J_n-Z\|\to0}
\liminf_n\|J_n\|_{\mathrm{all},n}^2=\frac1{d_0}.
}
$$

It follows that the autonomy theorem is equivalent to construction of a physical charge flow with limiting cost at most $1/K_*$. Indeed $d_0\le K_*$, and equality is equivalent to zero finite-positive-rate memory by Section 17. A flow at the weaker cost $1/\ell_*$ has just been established. The unresolved sharpness gap is the difference between that cost and $1/K_*$. This provides a dual target stated solely in terms of physical charge transport and its energy, with no requirement that the microscopic or intermediate-scale renormalization vanish. The optimal resolvent flow used to prove the characterization already depends on the unknown full material response, so it is not a construction attaining $1/K_*$.

### 20.6 Exact finite checks

The factorized-density-force oracle enumerates the actual 70-state half-count frozen 2 by 2 physical bilayer, builds the same-color comparison rates, verifies detailed balance and the factorized drift independently on every state, and checks the physical energy bound using the existing exact finite path certificate. A separate 256-state unconditional Gibbs enumeration verifies the conditional-innovation covariance identity for every site pair. The latter is deliberately not evaluated as an unconditional single-site Gibbs identity in the fixed-count law. These exact rational tests cover A=1,2,1024. They check the finite algebra and evidence boundaries, not the subsequential block-count replacement or thermodynamic flow sharpness.


## 21. Constructive winding charge flows with a localizable physical cost

Internal analytical candidate. Section 20 admitted in PR #4377 at e717cec20e3e749a951fb5f9db8ba0cccdade521. Fix A>=1024. Unlike the comparison bound of Section 20, the following flows are constructed by explicit routing of charge through actual bonds, without an inverse generator solve. Their energy has a convergent local Gram representation. Sharpness at the fast plateau remains open.

### 21.1 Equal-type winding circuits

In each physical layer, row and checkerboard color, freeze the opposite color. Write p_a for the conditional Gibbs probability used in Section 20.1 and let P_A be the five distinct possible probabilities. For each type p, list the sites of that type in positive axial cyclic order. For each consecutive pair a,b in this list use the forward row interval of length d_ab, an even positive integer. Ignore empty or singleton circuits in the exchange sum. When measuring the backward gap d_a from a site to its predecessor, set d_a=n for a singleton. These conventions give sum of gaps n on every nonempty type circuit. Let theta_p be real, with theta_p=theta_(1-p), and let omega_a=exp(ik a_1), k=2pi/n.

The selected endpoint transposition preserves its conditional Gibbs weight exactly: the type list depends only on the frozen opposite color and the two endpoints have equal odds. This remains true after conditioning on the global physical count and the other layer. The source

$$
U_{n,\theta}=\sum_{a\to b}\theta_{p_a}\omega_a(x_a-x_b)
$$

therefore has the exact test pairing

$$
\langle U_{n,\theta},f\rangle
=-\frac12\mathbb E_\pi\sum_{a\to b}
\theta_{p_a}\overline{\omega_a}(x_a-x_b)(f(X^{ab})-f(X)).
$$

At k=0 the source vanishes pointwise by telescoping, although the directed transport winds around a physical row.

### 21.2 Explicit descent to actual bonds

Route each selected transposition along its forward interval (not necessarily a shortest arc). Use the recursive subsequence algorithm of Section 15.1 on the sites of its checkerboard color: choose an interior weight type, retain all its occurrences and the endpoints, exchange consecutive retained positions forward and then backward excluding the last step, and recursively implement those interval exchanges. Stop at consecutive same-color sites. Implement their exchange by the three nearest-neighbor swaps of Section 15.2. The choice depends only on the original frozen color. At each abstract same-color exchange that color is restored, and every prefix at the abstract level is a fixed permutation on its conditional weighted slice.

Let G be an arbitrary physical edge field, zero on inactive edges, and let I_ab(G) be its sum on the directed successive configurations of this path. The following extension of Section 15.1 holds for path integrals, not just gradients. On the conditional free-color slice, regard the sum of G on a three-swap implementation as an abstract consecutive-pair field H. For an interval of d/2 free-color steps, weighted Cauchy-Schwarz applied recursively to the sums of H gives

$$
\mathbb E[|I_{ab}(G)|^2\mid{\rm frozen}]
\le C_A d_{ab}\sum_{j\ {\rm in\ interval}}\mathbb E[|H_j|^2\mid{\rm frozen}].
$$

At each recursion level the prefix of subsequence transpositions has conditional probability ratio at most the square of the maximal odds ratio, and the weighted Cauchy-Schwarz factors and interval multiplicities are those of Section 15.1. The depth is at most five. These arguments do not use telescoping of H. For each type its successive intervals partition the row. Sum the inequality divided by d_ab and integrate the frozen data, including all other bits and the free count. Bound the resulting sum of consecutive-pair H norms by the full physical edge sum: in each three-swap implementation use three-term Cauchy-Schwarz, a fixed permutation of at most three sites with Gibbs weight ratio at most A^12, and the active-rate lower bound. Each physical edge belongs to at most a fixed number of such two-step segments across the two colors. Thus

$$
\mathbb E_\pi\sum_{a\to b}|I_{ab}(G)|^2/d_{ab}
\le C'_A\sum_e\mathbb E_\pi[c_e|G_e|^2].
$$

This is a path-congestion bound for arbitrary edge fields.

In the all-bond norm of Section 16.2 define J by the Riesz representation

$$
\langle J_{n,\theta},G\rangle_{\rm all,n}
=-\frac1{2n^2}\mathbb E_\pi\sum_{a\to b}
\theta_{p_a}\overline{\omega_a}(x_a-x_b)I_{ab}(G).
$$

Equivalently, push each weighted directed flow through every step of its specified path, divide by the physical edge equilibrium weight, and antisymmetrize under reversal. Use the antisymmetric edge Hilbert space throughout. By Cauchy-Schwarz with weights d_ab, the sum of d_ab over all circuits is at most 20n^2 (two layers, two colors, five types, n rows). The path bound gives a uniform finite bound on the squared norm of J depending on A and theta. For G=grad_n f, the physical path sum telescopes to n^2 times the endpoint difference. Hence the physical divergence of J is exactly U. At zero wavevector the physical field is divergence-free on every finite torus. This is a directed charge circulation, not the solution of a Poisson equation.

### 21.3 Exponential localization of the actual routed field

For every type, its mark at a free-color site is a prescribed count of the four opposite-color neighbors. Under the unconditioned one-layer Gibbs law each such count has a conditional probability bounded below by a positive constant depending only on A, given all bits outside those four neighbors: prescribe a specific pattern using four successive finite-energy lower bounds. Along a row choose sites with disjoint four-neighbor sets (spacing at least four cells). Iterated conditioning shows that the probability of seeing no given type within a preceding segment of length l is at most C_A exp(-c_A l), for l<=n, with adjusted constants for short segments and wraparound. The union over five types gives the same tail for the backward and forward gaps at any site, including singleton circuits. The bounded one-layer marginal ratio of Section 7.3 transfers this estimate to the canonical bilayer. All fixed gap moments are bounded uniformly in n.

Let J^(l) retain only paths with d_ab<=l. The omitted paths satisfy the same congestion bound, because it was proved conditionally on the frozen data and uses nonnegative squared terms. The weighted Cauchy-Schwarz first factor now has squared size at most C_A n^2 exp(-c_A l), by the gap tail (adjust constants to absorb the factor d). Consequently

$$
\sup_{n>2l}\|J_{n,\theta}-J_{n,\theta}^{(l)}\|_{\rm all,n}^2
\le C_{A,\theta}e^{-c_A l}.
$$

At fixed l every contribution to a representative physical edge comes from an interval within distance l+2. Its selection and path are finite-cylinder operations and all pushforward Gibbs ratios are local, since only a finite permutation was made. The antisymmetrization is also local by detailed balance. Translation by x multiplies the field by exp(ik x_1); the residual phase between the path origin and the representative edge tends uniformly to one at fixed l. Use a fixed ordering of the five odds types for the recursion so that the algorithm is translation-covariant. Thus on any common subsequence with local equilibrium convergence, the norm and mutual inner products of these truncated fields converge to those of their zero-wavevector local cylinder representatives. The exponential tail bound and Cauchy-Schwarz give a finite limiting Gram matrix for the full fields, computable as a limit of local equilibrium edge sums with exponentially controlled truncation error at fixed A. No practical truncation radius uniform in A is asserted.

### 21.4 Exact charge calibration of the winding flows

Reindex the source by the arriving site a. For a singleton put its predecessor at a-n in the unwrapped row. Then

$$
U_{n,\theta}=\sum_a\theta_{p_a}\omega_a
(1-e^{-ik d_a})(x_a-p_a).
$$

The subtracted p terms sum to zero exactly within each type circuit. For the unconditioned one-layer law, conditional on the opposite color, the bits of the free color are independent Bernoulli(p_a). The gap and weight coefficients are measurable under this conditioning. Therefore for either free color the squared norm of the error on replacing the phase factor by ik d_a is bounded by

$$
\frac{k^4}{4}\sum_a
\mathbb E[\theta_{p_a}^2 d_a^4 p_a(1-p_a)]
=O_A(n^{-2})
$$

by the gap moments. Sum the two color and two layer estimates using the triangle inequality and the bounded one-layer marginal ratio. This argument deliberately uses conditional independence only before canonical count matching. Consequently

$$
\|U_{n,\theta}-2\pi i T_k V_{n,\theta}\|\to0,
\qquad V_{n,\theta,a}=\theta_{p_a}d_a(x_a-p_a),
$$

where T_k here sums both physical layers with weight omega/n. The same conditional-variance argument, with squared weights n^-2 and the exponential tail moment, allows replacing d_a by d_a times the indicator of d_a<=l with squared error O_A(exp(-c_A l)), uniformly for n>2l.

The truncated cylinder, expressed in the oriented minority variables t, is V_l=theta_(p_t) d_l(t-p_t), where the gap factor uses only bits opposite to the central color. It is odd under global complement because the type weights are complement-symmetric and equality of types is unchanged by complement. Its covariance with every t_y except the central bit is zero by the Gibbs conditional identity. At the central bit the covariance is E_nu[theta_(p_t) d_l p_t(1-p_t)]. Thus its Section 19 regression coefficient tends as l increases to

$$
\beta_\theta=\frac{2\sum_{p\in P_A}\theta_p p(1-p)}{s}.
$$

To verify the factor two, for each type p sum the backward gaps over all sites of that type in a single color row; the sum is n if that type occurs and zero otherwise. By translation invariance on the color row, the expectation of the gap times its type indicator is twice the probability of occurrence. This probability tends to one by the finite-energy estimate. Truncation and local convergence pass the identity to the limiting minority law. The same type set and coefficient apply in both layers. Section 19.3 applies to each fixed l, and the uniform squared tail estimate then permits l to tend to infinity.

Define the normalized routed field and source by division by $2\pi i\sqrt{\chi_n}$. Denote them by Jhat and Uhat respectively. Combining these steps gives, for every fixed finite H,

$$
\boxed{
\sup_{\|f\|\le1,\ \langle f,L_nf\rangle\le H}
|\langle \widehat U_{n,\theta}-\beta_\theta Z,f\rangle|
\longrightarrow0.
}
$$

Their source norms are uniformly bounded, by the same unconditioned one-layer conditional variance estimate for d_a(x_a-p_a) and the marginal transfer. This is a direct density calibration of the explicitly routed physical current, not a calibration of a coarse comparison generator.

### 21.5 Optimized localizable flow cost and sharpness gap

Write $\nabla_n$ for the scaled physical gradient of Section 20.5; its adjoint satisfies $\nabla_n^*\nabla_n=L_n$. On the physical edge space use the contraction

$$
\mathcal S_n(t)=\exp(-t\nabla_n\nabla_n^*),
\qquad \nabla_n^*\mathcal S_n(t)=e^{-tL_n}\nabla_n^*.
$$

This finite-dimensional identity follows by the power series, or spectral calculus. Equivalently the action on J is J minus $\nabla_n\int_0^t e^{-uL_n}\nabla_n^*J\,du$. It uses only forward physical evolution, not a macroscopic inverse. The calibrated drift and the fixed-time smoothing argument of Section 20.5 permit a slow diagonal t_n down to zero for which

$$
\|\nabla_n^*\mathcal S_n(t_n)\widehat J_{n,\theta}-\beta_\theta Z\|\to0.
$$

For any theta with nonzero beta, divide the smoothed field by beta. This is an explicit sequence of admissible physical charge flows, up to the slow diagonal selection, with limiting upper cost

$$
\frac{\theta^{\mathsf T}G_*\theta}{\beta_\theta^2},
\qquad
\theta^{\mathsf T}G_*\theta=\lim_n\|\widehat J_{n,\theta}\|_{\rm all,n}^2.
$$

Here use the three complement-symmetric type coordinates (one coordinate for p=1/2 and two for complementary pairs), and G_* is their real Gram matrix from Section 21.3 including the common normalization. If b is the vector of coefficients of the linear functional beta_theta, then b is orthogonal to the kernel of G_*: pair the divergence against Z and use the bounded physical energy of Z. In particular b is nonzero. The finite-dimensional optimal bound is

$$
\boxed{
d_0\ge D_{\rm wind}:=b^{\mathsf T}G_*^+b>0,
\qquad
\inf_{\beta_\theta=1}\theta^{\mathsf T}G_*\theta=1/D_{\rm wind}.
}
$$

Here G_*^+ is the inverse on its range and zero on its kernel. This optimization may be evaluated from local marginals, path coefficients and the susceptibility. It need not numerically improve the comparison lower bound ell_* without actual evaluation; the two bounds may be combined by taking their maximum. We have not evaluated the infinite-volume Gram matrix numerically or proved that its optimized value equals K_*.

The same flows have a useful direct relation to the fast plateau. Since W_n-Z has vanishing norm and the routed source is bounded in ordinary norm, its pairing with W_n tends to beta_theta. Thus for any beta_theta=1,

$$
\lim_n\|\widehat J_{n,\theta}-\nabla_n W_n/K_*\|_{\rm all,n}^2
=\theta^{\mathsf T}G_*\theta-1/K_*.
$$

For an admissible smoothed flow the corresponding limsup identity uses its own limiting upper cost in place of the raw Gram cost, since its source converges to Z. In particular a sufficient next construction is a sequence of optimizations of routed physical circulations whose edge fields approximate the fast-plateau gradient divided by K_* in the full edge norm, including any intermediate-scale part. Enlarging the route class by adding fields with exactly zero physical divergence at the modulated wavevector can lower cost without changing the calibrated source. The exact zero-wavevector circulation property by itself does not show such norm approximation; local weak convergence of the plateau jump field is not enough. The remaining boundary is the sharp physical energy cost, not existence, reversible routing, locality of the trial cost, or positive charge calibration. No independence, sharpness, unique coefficient or autonomy is certified.

### 21.6 Full-bilayer detour enrichment

The basic route uses only horizontal exchanges. It is not justified to restrict the physical energy minimization to this subclass. There is an explicit cost-reducing extension preserving the source exactly. For each elementary horizontal swap (a,b) choose either its original edge, a three-edge path a,c,d,b around the neighboring transverse plaquette, or a three-edge path around the rung plaquette in the other layer. A path of three edges implements the endpoint transposition by the five swaps

$$
(a,c),(c,d),(d,b),(c,d),(a,c).
$$

The net permutation is exactly (a,b), including when some of the swaps are inactive. Replace each step of the recursive route by one of these detours, with a translation-covariant choice. The resulting path has exactly the same endpoints in configuration space. Thus the new routed fields have EXACTLY the same modulated divergence U as the original field, not merely the same zero-wavevector divergence. Their differences are genuine physical divergence-free corrections at the actual wavevector.

The norm estimates survive these bounded detours. For any physical test field G replace its evaluation on each original horizontal directed exchange by the sum along the selected detour. Five-term Cauchy-Schwarz and bounded Gibbs probability ratios under the at most four-site prefix permutations bound the resulting squared edge sum by a constant depending only on A times the full physical squared edge sum. Every physical bond is traversed by only boundedly many translated detour templates. Use this estimate in Section 21.2 for the original recursive route. The long-interval tail in Section 21.3 is unchanged up to a constant, and the fixed-cutoff path coefficients are still local. This works with deterministic choices of template and finite linear combinations of such routed fields. In particular no comparison with a generator with missing rungs or transverse bonds is used.

One can compute an enriched Gram matrix using all three symmetric type groups and four template choices (direct, positive transverse, negative transverse and rung). The coefficient functional repeats the same b for each choice, since their divergence is identical before smoothing. The inverse-on-range optimization of Section 21.5 gives the optimal upper cost within the enlarged twelve-field trial class, no greater than the original upper cost. Further finite libraries can include other bounded detours and alternative recursive paths. Optimization over coefficients is an ordinary positive quadratic problem with one linear calibration constraint; singular directions have zero calibration. It does not require inversion of the macroscopic physical generator. Numerical evaluation of the thermodynamic enriched Gram and a proof that any such hierarchy saturates K_* remain open. In particular a finite library need not contain the fast-plateau field, and its cost improvement need not be strict. No claim of completeness of these detours is made.

### 21.7 Exact finite routing checks

The finite row oracle checks the actual Gibbs weight ratios, the conditional equal-type winding circuits, explicit recursive same-color paths and their three-neighbor-swap descent, and equality of the configuration-space divergence with the independent circuit source. At zero modulation the divergence is identically zero even though the net unwrapped longitudinal displacement pairing is nonzero. This tests the winding mechanism, not the thermodynamic value of G_* or the saturation of K_*.


The second oracle uses the 70-state physical half-count frozen 2 by 2 bilayer. It checks both transverse and rung detours for every state, including inactive endpoint swaps, and equality of the physical configuration-space source for all three routes. It then applies two sequential one-dimensional energy projections along exact divergence-free route differences. The projections need not be the joint Gram optimizer. At A=1,2,1024 respectively, the final cost divided by the original cost in this fixture is 0.609375, approximately 0.9325303, and approximately 0.9999999999995453. These finite ratios demonstrate the validity of the descent operation, not a thermodynamic reduction or a useful numerical improvement at fixed A=1024. The eight-site row fixture checks a frozen vertical halo with three possible types, not all five two-dimensional types.


## 22. Rate-stencil rigidity of stationary physical currents

Internal analytical candidate continuing Section 21 (PR #4378, protected merge cfeb7e71c71fdedfb768445ccbb95c7d2bd5d9d7). We test the structural restriction of the local route class instead of merely adding selected paths. The result is an obstruction for currents supported on their own heat-bath rate stencils; it does NOT require that intermediate renormalization disappear. The actual generator and claim boundary are unchanged.

### 22.1 A finite exact stationarity system

Use physical occupations, not the complemented lower-layer bits. The two physical layers have ferromagnetic intralayer weights and no rung Gibbs interaction. Let S be the space of translation-covariant, inactive-zero, exchange-antisymmetric fields J on the five representative physical bond types, with each representative depending only on its two endpoints and the other intralayer neighbors of those endpoints. A horizontal or transverse stencil has six other bits; a rung stencil has eight. Impose just the symmetry under transverse reflection for horizontal representatives (reflection leaves the endpoints of a positive horizontal bond fixed). Vertical and rung representatives are unrestricted beyond the preceding conditions. This space contains the rate-stencil subclass in the actual longitudinal reflection-even sector, without assuming layer symmetry or complement parity.

Write q=A^2, and use $a_e=c_e J_e$ as the equilibrium-weighted current factor, NOT as the jump field itself. For a fixed environment pattern let d be the neighbor count at the arriving endpoint minus that at the departing endpoint for the endpoint pattern 10. The swap Gibbs weight ratio is q^d, both for intralayer bonds and rungs. Exchange antisymmetry and the actual heat-bath rates give exactly the parametrization

$$
a_e(10,\mathrm{env})=q^{\max(d,0)}t_{e,\mathrm{env}},
\qquad
a_e(01,\mathrm{env})=-q^{\max(-d,0)}t_{e,\mathrm{env}}.
$$

All other endpoint patterns have zero value. No variable is divided by a vanishing rate on an active bond. There are 4 times 64 plus 256, or 512, independent environment coefficients before symmetry constraints. Complex fields use the same real matrix separately for real and imaginary coefficients.

Let $a=\sum_e a_e$ at the reference cell and write its square-free monomial expansion on the finite union of the stencils. A translated spatial sum of a has coefficients given by grouping each monomial into its spatial translation orbit (layer labels are retained). For example, to form a column for a specified 10 pattern, expand the indicator as the product of occupied bits and factors (1-x) on the prescribed empty bits; subtract the analogous 01 term with the weight displayed above. Normalize every nonempty monomial's orbit by subtracting its two coordinate minima independently. The zero-wavevector exact stationarity condition is that every such orbit coefficient vanish. Conversely if those sums vanish the translated spatial sum vanishes on every sufficiently large torus. The inactive-zero property leaves no constant monomial.

Append the horizontal reflection equations equating a coefficient to the one obtained by reflecting all its other bits across the longitudinal axis. The rate ratio is unchanged under this reflection. This is precisely the matrix constructed in stationary_stencil_obstruction.py; vertical and rung equations are not imposed by reflection. At every q>1 the matrix has 1261 rows and 512 columns. A deterministic sparse rational-function elimination over the field of rational functions in q has 512 pivots. The proof certificate checks every numerator and denominator polynomial after substituting q=1+t: all its coefficients have the same weak sign and at least one is nonzero. Hence every division used in the elimination is valid for every real t>0. The rank is full at ALL real A>1, not just away from unspecified exceptional temperatures. Exact rational rank replay gives 512 at A=2,1024; at A=1 the rank is 487 and the horizontal occupation-difference field is a nonzero kernel element. Independent direct finite-pattern incidence counts verify the orbit encoding for every column.

Thus the only transverse-even horizontal, rate-stencil field satisfying the zero-wavevector pointwise stationarity equations is the zero field, even when allowing arbitrary vertical and rung coefficients of their own rate-stencil support. This is not a numerical nullspace threshold or a statement about all larger finite supports.

### 22.2 From local weak coclosedness to exact polynomial stationarity

The preceding matrix condition is also forced by local coclosedness under the actual canonical Gibbs limit. This is important: a weak limit need not have pointwise zero divergence on a finite torus. Fix A>=1024 and any common local equilibrium subsequence of Section 16.3, with limit pi_*. Suppose a field J in S is locally coclosed, meaning that its weighted edge pairing with $D_0\phi$ vanishes for every fixed cylinder potential phi. Here D_0 is the translation-summed local exchange derivative of Section 16.

By the actual swap change-of-measure identity and antisymmetry,

$$
\langle J,D_0\phi\rangle_{\mathrm{edge},*}
=-\sum_x\mathbb E_{\pi_*}[\overline{a}\,\phi_x].
$$

The sum is finite: for each e, the expectation with a translated test not meeting either endpoint of e is zero, by changing variables by that endpoint exchange. In particular each a_e has mean zero, and the covariance of a with its sufficiently distant translates is exactly zero. This argument is valid even in a mixture of phases; it is not a decay-of-correlations assumption. Take phi=a (complex tests may be split into real and imaginary parts). Thus the finite sum of covariances is zero. On the finite canonical tori define the same cylinder a and set $Y_n=\sum_x a_x$. The same finite-range covariance cancellation holds at every n sufficiently large. By local convergence,

$$
n^{-2}\mathbb E_{\pi_n}|Y_n|^2
=\sum_x\mathbb E_{\pi_n}[\overline a\,a_x]
\longrightarrow0.
$$

We now show this forces the orbit coefficients of a to vanish; merely assuming that variance zero at the thermodynamic scale implies a pointwise identity would not be sufficient.

For a finite set P of occupied physical sites in the otherwise empty infinite bilayer, let Y(P) be the finite translated sum of a on that configuration. If Y(P) depends only on the cardinality of P, then it equals alpha times that cardinality: realize any count by well-separated singletons (including either layer), and use locality and a(empty)=0. Since a also vanishes on the completely filled configuration, take P to fill both layers of a square of side b. Only translates within a fixed distance of its boundary contribute to Y(P), so Y(P)=O(b), whereas its cardinality is 2b^2. Hence alpha=0. If Y(P)=0 for all finite P then the orbit coefficient of every nonempty finite shape is zero by induction on its size: evaluate on that shape, subtract the already vanishing proper-subset terms, and note that a finite nonempty shape has no nontrivial translation stabilizer. Equivalently this is ordinary Boolean monomial independence on finite sets. Therefore, if the orbit condition fails, there are two finite patterns P,P' of equal cardinality with Y(P) different from Y(P').

Embed these patterns inside the same fixed rectangular bilayer block, leaving an empty internal collar wider than the support diameter of a. Changing the block between these two patterns changes the full translated sum by the same nonzero difference, irrespective of the configuration beyond the block. Tile a positive density of mutually separated translated copies of this block on the large torus, with separation exceeding both the interaction and the support diameters. Condition on all exterior bits and on the physical count inside EACH block. Under the actual canonical law the remaining blocks are independent: their weights have no shared interaction, and the global count constraint is exhausted by the fixed counts. Furthermore Y_n, conditional on this information, is a constant plus a sum of functions each of one block. No translated stencil intersects two of the retained blocks.

At the count shared by P,P', each prescribed block pattern has conditional probability bounded below by a positive fixed constant, uniformly in the frozen boundary: use the bounded weight ratio and the finite number of states of this fixed-size count sector. Thus the conditional variance of that block's contribution is bounded below by a fixed positive multiple of the squared nonzero difference, on the event that its count has the required value. This event has probability bounded below uniformly in n by the arbitrary-fixed-pattern finite-energy bound of G2_FAST_CURRENT_RENORMALIZATION Section 3. Sum the conditional variances of the separated blocks and use the law of total variance. It follows that

$$
\liminf_n n^{-2}\mathbb E_{\pi_n}|Y_n|^2>0,
$$

contradicting local coclosedness. This proves the required orbit condition on the actual canonical subsequence, without invoking product equilibrium, an arbitrary-boundary gap, or a Gibbs closed-form classification. The rank certificate of Section 22.1 now implies J=0. In particular there is no nonzero locally coclosed field confined to the physical rate stencils in the longitudinal sector.

### 22.3 A positive separation from the rate-stencil class

Write G for the closed span of all fixed cylinder potential derivatives in the limiting edge Hilbert space. Section 22.2 proves $S\cap G^\perp=\{0\}$. This also supplies a finite, quantitative separation test. Indeed let U be the span of the finitely many fields $D_0a_J$ for J in S, where $a_J=\sum_e c_e J_e$ is the cylinder above. The map is linear, and the conditional variance argument proves that $\langle J,D_0a_J\rangle$ is strictly negative for nonzero J in S. Thus the projection onto U has no kernel on S. Compactness of the unit sphere of S gives a number $\delta_*>0$ such that $\|P_UJ\|\ge\delta_*\|J\|$ for J in S. This number can be computed by a finite Gram problem using local Gibbs marginals; it is not evaluated here. The orthogonal projection onto U is taken in the physical rate-weighted edge norm. In particular for any F in the orthogonal complement of G,

$$
\mathrm{dist}(F,S)\ge\delta_*\|F\|.
$$

For proof, a unit vector J in S has component in the orthogonal complement of U of norm at most $\sqrt{1-\delta_*^2}$. Pair with F and take the supremum over such J to bound its projection onto S. This is stronger than saying a particular finite-stencil ansatz has failed. No locally coclosed field of nonzero norm can lie arbitrarily close to this finite-dimensional class relative to its own norm.

For the fast-plateau sequence $W_n$ of Section 18 take a local weak limit F of its physical jump fields. It is in the orthogonal complement of G, and its displacement pairing is K_* by Section 18.2. If xi is the limiting density displacement field and $a_*=\|\xi\|^2$ is the limiting bare density energy, then $\|F\|\ge K_*/\sqrt{a_*}>0$. Let S_n be the modulated finite-volume rate-stencil class, with the same horizontal transverse reflection constraint. Along the common subsequence,

$$
\liminf_n\mathrm{dist}(\nabla_n W_n,S_n)
\ge \delta_* K_*/\sqrt{a_*}.
$$

Here distances at finite n use the all-bond norm. To pass to the limit, take nearest stencil fields along a minimizing subsequence. Their bounded norms give bounded finite coefficients, by the uniform fixed-pattern probability lower bound and the active-rate lower bound. Pass to convergent coefficients and use local weak lower semicontinuity of the jump-field norm. The same argument for any bounded-cost charge-flow sequence with divergence converging to Z gives a lower bound $\delta_*/\sqrt{a_*}$ instead, after projection onto the first axial character and transverse reflection symmetry. Such projection preserves the target divergence and does not increase the norm; the local coclosedness follows by pairing its bounded source with the vanishing-norm local potential lift. The displacement pairing tends to one.

Consequently the fast plateau itself, whether or not it has persistent finite-rate memory, necessarily uses more information than the occupation variables controlling each elementary rate. The bound does NOT say this extra information is mesoscopic or slow: larger fixed microscopic stencils are not excluded, and the additional dependence might be exhausted by microscopic renormalization. In particular this is not a proof of a positive finite-rate mass.

### 22.4 Complete local cycle descent and a sharpness diagnostic

Instead of enumerating selected detour templates, allow every finite configuration-space closed walk of actual physical exchanges with bounded cylinder weights on its initial state, on the event that the walk returns to that state. The event and weight have fixed finite support. Pair a test edge field with the weighted sum of its values along the walk, translate the walk over the torus and modulate its anchor at the axial character, with the all-bond normalization. This linear functional has a finite-range physical Riesz representative: change variables by each finite prefix permutation, use the local Gibbs ratios and divide by the positive active rates. Equivalently route the signed initial equilibrium mass around the walk and use the antisymmetric physical edge representation. Its divergence at the actual modulated wavevector is exactly zero, since the sum of every physical potential difference around the walk telescopes pointwise, independently of the weight and anchor phase. Inactive steps contribute zero.

At zero limiting wavevector let C denote the closed span of these local cycle fields, projected onto the longitudinal symmetry sector. Its orthogonal complement consists exactly of fields satisfying all finite-loop closedness identities of Section 16.3: to detect a failed identity, pair its loop sum with arbitrary bounded cylinder tests on the loop event, then use their density in the finite-loop L2 space. This does not classify the resulting closed forms by local potential gradients. Each cycle is orthogonal both to G and to xi (the unwrapped displacement telescopes around every fixed finite walk in the infinite lattice). In particular the limiting winding fields from Section 21 are in the orthogonal complement of G, and projection away from C keeps them there, makes them closed and preserves their displacement calibration.

For each finite local cycle library the optimization is an ordinary weighted Gram projection, with every subtraction retaining EXACTLY the modulated physical source of the original winding fields. Exhaust the countable family of finite loop words and cylinder indicator tests, with finite support cutoffs tending to infinity AFTER the thermodynamic limit. Then the projected Gram matrix of the three normalized winding basis fields has the limit

$$
\widetilde G_{ij}
=\langle (I-P_C)\widehat J_i,(I-P_C)\widehat J_j\rangle_{\mathrm{edge},*}.
$$

Here the limiting winding fields exist in the local edge Hilbert space by the exponential localization of Section 21.3; approximation by finite cycle libraries and that same localization control their limiting Gram pairings. Since the calibration b is unchanged, the proof of Section 21.5 gives

$$
d_0\ge b^{\mathsf T}\widetilde G^+b
\ge D_{\rm wind}.
$$

For each fixed library all subtractions preserve the actual source, so the forward physical smoothing argument still applies. The infimum over finite libraries approaches the projection cost by the definition of C; a slow diagonal implements any limiting finite-cost sequence of these optimizations. There is no assertion that this bound is numerically stronger at A=1024 or sharp at K_*. This exhausts local cycle directions for the given source family, not all possible sources or all nonlocal flows.

There is also a precise limitation on any strongly localizable route hierarchy. For the same local weak plateau field F above, let J be a calibrated flow sequence of bounded cost approximable in the full edge norm by fixed cylinder fields with a uniform vanishing approximation tail (support increased after volume). Then along a further subsequence its limiting local edge representative pairs with F to give one. Indeed pairing against the physical gradient of W_n tends to one by the divergence condition and $\|W_n-Z\|\to0$, and the uniform local approximation permits passage to the weak limit of the plateau field. Cauchy-Schwarz therefore gives

$$
\liminf_n\|J_n\|^2_{\mathrm{all},n}\ge
\frac1{\|F\|^2}\ge\frac1{K_*}.
$$

The same lower bound applies to calibrated raw winding flows with uniformly bounded source norms, and to their iterated local cycle optimizations, since local cycles are orthogonal to the plateau gradient. If $\|F\|^2<K_*$, the loss of plateau energy under local weak convergence is a strictly positive sharpness gap for every such local route construction. This does not prove that such loss occurs; it explains why a local Gram hierarchy must not be presumed complete. Neither microscopic nor intermediate-scale renormalization is identified with finite-rate memory here. The next decisive investigation must either establish sufficient full-edge approximation of the plateau field, including any nonlocal energy, or construct a persistent finite-rate witness. No fixed-A autonomy, unique coefficient, or independent certification is claimed.


## 23. Joint bilayer replacement and calibration of arbitrary local stationary currents

Internal analytical candidate continuing Section 22, admitted via PR #4381 at bd6fb57e0ffd990dd829e4541f6462d60f8a2040. Fix A>=1024 and the common subsequence used in Sections 17-22. The key new estimate is regional domination of the equal-count conditioning at constant cost, rather than its global O(n) probability penalty. We use it to extend the density-normalized replacement from one-layer cylinders to genuinely joint physical bilayer cylinders. In turn this calibrates every fixed finite-support stationary physical current in the target symmetry class, not just selected winding routes.

### 23.1 Regional transfer without the global collision penalty

Let mu_n be the full unconditioned one-layer periodic transformed Gibbs law, and use mu_n tensor mu_n before count matching. Let C be the event that their counts coincide. As in Section 17, its probability c_n is at least c_*/n. Let D be a deterministic region of cells such that its complement contains at least delta n^2 sites of one checkerboard color, with delta>0 fixed. Let H>=0 be any function of the two layers restricted to D. Freeze every bit except those chosen outside sites in the first transformed layer. The remaining sites are independent Bernoulli variables with probabilities in [r,1-r], r=(1+A^4)^-1, since they do not share a bond. Given the frozen data C asks their sum to equal a specified integer. Uniformly in that integer and the frozen data its probability is at most C_(A,delta)/n: integer Fourier inversion of the independent Bernoulli product gives an upper bound by the integral of exp(-2 r(1-r) delta n^2 sin^2(t/2)) over [-pi,pi], divided by 2pi. Therefore

$$
\boxed{\mathbb E_{\pi_n}H\le C'_{A,\delta}\mathbb E_{\mu_n\otimes\mu_n}H.}
$$

This is domination for the regional marginal, not for the whole configuration. It also applies to a different region for each member of a bounded collection of tests. No assertion of conditional independence of the two canonical layers is made.

For application to centered local sums we must still remove the two-phase contribution. Use two minority configurations t,t' with the same orientation in transformed variables, so in one physical phase the bits are (t,1-t'); simultaneous physical complement gives the other. The two same-orientation short-gas product laws are each products of the one-layer oriented short gas. The exceptional event of a long contour or the short-gas sign differing from the count majority in either layer has canonical probability O_A(n^-4)+O_A(n^2 2^-n), by Section 19.1 and the one-layer marginal transfer of Section 7.3. Outside this event the two transformed orientations agree exactly, by equality of their counts. No dynamical phase conservation is required.

Partition the torus into four deterministic axial strips of width n/4 up to rounding. A sum over translates of a fixed cylinder, or of fixed block functions of side b, is split according to the anchors in these strips. Each partial sum is measurable in a strip enlarged by its fixed support margin. For all sufficiently large n this enlarged region has both area at least n^2/5 and complement containing a positive fraction of either color. Use the transformed count majority within the enlarged region as a local estimator of the phase separately for each layer. Under either short-gas orientation the probability of a wrong regional majority is O_A(n^-4), by the oriented mean separation in Section 19.1 and the fourth moment of a centered sum over the region. The same error bound for canonical layers follows from the one-layer marginal ratio; long events are negligible. When bounding a partial sum under regional domination, multiply its square by the regional event of matching estimated orientations, which is measurable in D. In the unconditioned product law this excludes opposite true orientations except for the O_A(n^-4) misclassification probability. Conversely in the canonical law it excludes only the same small exceptional probability. For all fixed supports and bounded local terms used below the whole weighted sum has supremum O_b(n), so these errors cost o(1) in its squared norm. The constants need not be uniform in b at this step.

We record the resulting transfer rule. For a fixed bounded local function or fixed block function that has zero mean in EACH same-orientation short-gas product law, and a weighted sum of its translates with coefficients bounded by C/n, its canonical squared norm is at most a fixed constant times the sum of its oriented-product partial-sum squared norms plus o(1). The constant can be chosen independent of fixed support b when n is sent to infinity first: the strip fractions and Bernoulli reservoir fraction can be held uniform. The exact symmetry-centeredness in this rule avoids any rate requirement on convergence of product means. This regional transfer avoids multiplying the squared fluctuation error by n.

### 23.2 Joint block-count projection in the ordered material

In the physical variables let $q_x=x_{x,0}+x_{x,1}-1$. Consider any fixed real or complex bounded bilayer cylinder V, even under interchange of the physical layers and odd under simultaneous physical complement. In the same-orientation product limit the physical bits can be represented as (t,1-t') with t,t' independent with law nu from Section 19.1. Denote this product law of physical bits by mu_*. Interchanging t and t' is physical layer interchange followed by complement. Thus both V and q have zero mean in this product law and in each finite same-orientation short-gas product law. The other physical phase is the simultaneous complement of this law.

The two independent nu fields have summable support-mixing covariances. The product law has the same exponential support-mixing bound up to a fixed factor, by conditioning successively on the two layers and applying the one-layer bound. Define

$$
c_V=\frac{\sum_y\mathbb E_{\mu_*}[\overline{q_y} V_0]}{2s},
\qquad F_x=V_x-c_Vq_x .
$$

The denominator is the covariance sum of the physical charge q, since q=t-t'. It is strictly positive by Section 19.1. The covariance sum of F against q is zero. The other physical phase gives the same coefficient, since both q and V change sign.

For a square B of side b in both layers put $U_b=b^{-1}\sum_{x\in B'}F_x$, retaining only anchors with full support in B, and $X_b=b^{-1}\sum_{x\in B}q_x$. Condition on both-layer exterior bits and the single total physical count inside B; equivalently condition on the exterior and b X_b. Then in mu_*,

$$
\|\mathbb E_{\mu_*}[U_b\mid{\rm exterior},X_b]\|_2\longrightarrow0 .
$$

For completeness the proof of Section 19.2 extends as follows. The separated-block characteristic-function proof applies to the joint real and imaginary parts of U_b and X_b in the product law, with limiting covariance of U_b with X_b zero by construction. Consequently $\mathbb E[U_b\exp(iu X_b)]\to0$ for each real u; the second-moment bounds and truncation of U justify taking its expectation. Removing a strip of width K log b at the boundary gives the same convergence uniformly after multiplying by any exterior-measurable G of modulus at most one. The two-layer support-mixing estimate gives the requisite uniform covariance bound on the trimmed interior. For the integrable high-frequency envelope, split U_b into sums with anchors in the two halves of B. For each partial sum condition on all sites except a checkerboard subset of one physical layer in the opposite half, outside its cylinder supports. The subset has at least a constant times b^2 sites and the remaining bits have their independent Gibbs Bernoulli probabilities in [r,1-r]. They each enter b X_b with coefficient one, or equivalently coefficient minus one in the complemented layer; either sign has the same characteristic modulus bound. Thus the expectation with G is bounded by C_A exp(-a_A u^2) on |u|<=pi b, using the bounded first moments of the partial sums. Integer Fourier inversion, restriction to O(Rb) typical counts, and the same L1-to-L2 interpolation using bounded fourth moments as in Section 19.2 prove the displayed conditional projection. This averages over exterior data in the actual pure product Gibbs law; it is not a uniform conditional gap or equivalence of ensembles.

### 23.3 Uniform replacement against all bounded-energy physical tests

Return to the finite canonical bilayer. Tile by squares of fixed side b with a one-cell corridor and a leftover strip as in Section 19.3. Use both layers in each block and its total physical count. Retain interior anchors B' and replace the Fourier weight by its block-center value a_B of modulus 1/n. The regional transfer of Section 23.1 and product covariance row bounds give squared errors O_A(1/b+b/n) for omitted anchors and O_A(b^2/n^2) for the within-block weight replacement (with constants depending on the fixed original cylinder). Here the centeredness of F in each same-orientation product law is exact, even though the coefficient c_V is a subsequential limit.

Write G_B for the sum of F over B', and K_B for actual equilibrium conditioning on the exterior and the single total physical count in B. The conditional law within B is its physical Gibbs weight on that count sector. All actual intralayer and rung exchanges within this connected block are available, so the finite fixed-boundary count-sector comparison gives

$$
\sum_B\|(1-K_B)f\|^2\le C_{A,b}n^{-2}\langle f,L_nf\rangle.
$$

All constants are finite at fixed b by the active-rate lower bound, finite weight ratios and count-sector connectivity, and no growth estimate is asserted. By conditional centering and Cauchy-Schwarz, the pairing of $\sum_B a_B(G_B-K_BG_B)$ against any f has modulus at most $C'_{A,b}n^{-1}\langle f,L_nf\rangle^{1/2}$.

The remaining h_B=K_BG_B is a fixed bounded local cylinder of the block count and its nearest exterior boundary bits, of supremum O(b^2). Its finite conditional Gibbs formula is also the one for the infinite pure physical product law: conditioning on the single count is just conditioning the Gibbs distribution further. The formula inherits the layer interchange and physical complement symmetries of G_B (complement changes the conditioning count to its complement). It therefore has mean zero in EACH finite same-orientation short-gas product law, by their invariance under layer interchange followed by complement. This is true even though the finite short-gas law is not itself the finite Gibbs conditional law. At fixed b, its second moment in that short product law converges by local convergence to its second moment under mu_*. Section 23.2 gives $\mathbb E_{\mu_*}|h_B|^2/b^2\to0$ as b increases.

To bound the norm of the sum of these block conditional means, use regional transfer at fixed b, splitting into the four strips. In the same-orientation short product laws, pairs of neighboring grid blocks have covariance bounded by their common second moment. More distant block pairs have support distance at least b minus a fixed constant and are bounded by C b^6 q^distance by support mixing. Their summed distant covariance per block is bounded by a polynomial in b times q^b. The block weights have squared sum O(b^-2). Thus the oriented partial-sum second moments are bounded by C/b^2 times the common block second moment plus a polynomial in b times q^b. Apply regional transfer with constants uniform for each fixed b as n grows. This step cannot be replaced by simply dividing a global product variance by c_n, which would introduce an uncontrolled factor n. The centered block means now have canonical norm tending to zero in the iterated limit n then b.

Combining the estimates proves the joint bilayer replacement on the common subsequence:

$$
\boxed{
\sup_{\|f\|\le1,\ \langle f,L_nf\rangle\le H}
|\langle T_k V-c_V T_kq,f\rangle|\to0
}
$$

for every fixed finite H. The statement uses physical symmetry-even-under-layer-swap, complement-odd cylinders, not only sums of separate layer functions. Both the projection lemma and the comparison use the SINGLE conserved physical count, rather than two separately conserved layer counts. It is density-normalized; applying it directly to an arbitrary current-normalized higher-order source would still lose a factor n.

### 23.4 Stationarity supplies the missing factor of the wave number

Let S_loc be the vector space of all finite-support physical representative edge fields J in the longitudinal symmetry sector, with arbitrary finite supports (not merely the rate stencils). Require zero value on inactive bonds, antisymmetry under exchange reversal, even parity under layer interchange, odd parity under simultaneous physical complement, and the first axial transverse reflection symmetry. Require local coclosedness, i.e. zero weighted pairing with all $D_0\phi$ for fixed local potentials.

The proof of Section 22.2 that local coclosedness forces the orbit condition applies verbatim to arbitrary finite support: the covariance vanishes exactly when the translated test avoids the endpoints, the fixed-pattern variance lower bound uses a collar wider than the support, and the monomial argument needs only that a vanish on empty and filled configurations. It is independent of the rank calculation in Section 22.1. Thus $a=\sum_e c_e J_e$ has zero total coefficient in each translation orbit of its finite square-free polynomial.

This orbit identity has an explicit finite-support consequence. For each orbit select one representative monomial m. Write its contribution as $\sum_v t_v(\tau_v m-m)$, using $\sum_v t_v=0$. Telescope each displacement v into unit axial and transverse steps, including negative steps. Summing over the finitely many monomials constructs local cylinders V and W with

$$
a=(\tau_{e_1}-I)V+(\tau_{e_2}-I)W.
$$

Here $\tau_v$ shifts the anchor of the observable by v. Average V and W under layer interchange and simultaneous complement with the same parities as a, which commute with translations. The resulting decomposition still holds and V is in the class of Section 23.2. All constructions are finite Boolean polynomial operations, without solving a physical Poisson equation.

On the torus modulate each representative edge field by $\omega_x=\exp(ikx_1)$ at its anchor x, with k=2pi/n, obtaining J_n. This preserves exchange antisymmetry. The weighted physical gradient is $\nabla_n=n^2\Delta$, and the all-bond norm of Section 16.2 includes the factor $1/(2n^2)$. Exact detailed balance then gives

$$
\nabla_n^*J_n=-\sum_x\omega_x a_x
=n(1-e^{-ik})T_k V.
$$

In particular the transverse divergence cancels EXACTLY at the axial character. The factor $n(1-e^{-ik})$ tends to $2\pi i$; there is no growing factor n left over. Section 17.1 bounds the source in ordinary norm for fixed J. By Section 23.3, for $Z=T_k q/\sqrt{\chi_n}$, and $\chi_n\to2s$ as in WP58 Section 10,

$$
\boxed{
\sup_{\|f\|\le1,\ \langle f,L_nf\rangle\le H}
|\langle \nabla_n^*J_n-\beta_J Z,f\rangle|\to0,
\qquad \beta_J=2\pi i c_V\sqrt{2s}.}
$$

Our convention for the Hilbert inner product is conjugate-linear in its first argument; equivalently the coefficient is $\beta_J=\langle\xi,J\rangle_{\mathrm{edge},*}$, by pairing Z against the source and using the local convergence of the displacement field $\nabla_n Z$ to xi. This also proves independence of the polynomial decomposition chosen to compute the coefficient. J may be complex; multiplying J by a scalar multiplies beta_J by that scalar. No arbitrary local higher-order source has been asserted to have the orbit identity: it was established here for locally coclosed fields. This is exactly why the joint replacement now applies at the required current normalization.

For any nonzero beta_J the forward edge contraction of Section 21.5, followed by division by beta_J, gives an admissible physical charge flow of limiting upper squared cost $\|J\|_{\mathrm{edge},*}^2/|\beta_J|^2$. The diagonal smoothing uses the actual generator; it may enlarge the support. Exact stationarity at zero wavevector alone is not the charge-flow statement: the joint regression proves the needed calibration at the nonzero diffusive character.

### 23.5 All bounded-rate witnesses are orthogonal to local stationary currents

Let H_cal be the closed complex linear span in the limiting edge Hilbert space of S_loc and the limiting three winding basis fields of Section 21, projected onto the target physical symmetry sector. The winding fields are included separately: their exponential localizability does not by itself make every finite cutoff exactly stationary. Each of these generators is in the orthogonal complement of G, the closed local potential-gradient space of Section 16. The finite local cycle library of Section 22 is contained in S_loc after symmetry projection. The winding basis fields have bounded ordinary sources with the calibration already established in Section 21; the same holds for all fixed S_loc generators by Section 23.4. Hence every finite linear combination is calibrated, and its norm and pairings converge to those of the limiting field. In particular, defining

$$
D_{\rm cal}=\|P_{H_{\rm cal}}\xi\|_{\mathrm{edge},*}^2,
$$

the Hilbert-space Rayleigh quotient and forward smoothing give

$$
0<D_{\rm wind}\le b^{\mathsf T}\widetilde G^+b
\le D_{\rm cal}\le d_0\le K_*.
$$

Indeed finite combinations provide the supremum of squared displacement pairing divided by squared norm, equal to the projection norm. The optimized cycle corrections from Section 22 are included by closure. No assertion that a finite support or a finite number of generators attains this supremum is required.

Now let f_n be any density-orthogonal sequence in the actual compressed spectral subspace $E_B([\epsilon,M])$, with uniformly bounded physical energy, norm, and generator image. Let F be a local weak limit of its scaled physical jump fields along a further subsequence. As in Section 16 it is closed and locally coclosed. For every J in S_loc,

$$
\langle J,F\rangle_{\mathrm{edge},*}
=\lim_n\langle \nabla_n^*J_n,f_n\rangle=0.
$$

The first equality uses fixed support and local weak convergence (and the representative-bond modulation convention), while the second uses the calibration against all bounded-energy tests and density orthogonality. The same equality holds for winding fields by the uniform edge-norm truncation estimate of Section 21.3. It extends by continuity to H_cal. In particular if F itself is a fixed finite-support field then its local coclosedness puts it in S_loc, so F=0. The same conclusion holds if F belongs to H_cal. Thus a nonzero displacement pairing of a bounded-rate witness is impossible even for an arbitrary uniformly local closed and locally coclosed field, not just a rate-stencil field. The algebraic cohomology statement alone in Section 16 did not give this amplitude cancellation.

A quantitative version takes, for I=[epsilon,M] with positive inverse-energy mass, $f_n=B^{-1}E_B(I)R/\sqrt{\eta_n(I)}$ in the compressed subspace. Its physical energy is one, norm is at most epsilon^(-1/2), and full generator image is uniformly bounded by the spectral window and the bare energy bound. Its pairing with the bare density gradient is $\sqrt{\eta_n(I)}$. After passage to a subsequence realizing the limsup of that mass, its local weak field F has norm at most one, belongs to the orthogonal complement of both G and H_cal, and has this limiting displacement pairing. It follows that

$$
\limsup_n\eta_n(I)\le
\|P_{(G+H_{\rm cal})^\perp}\xi\|_{\mathrm{edge},*}^2
=\kappa_*-D_{\rm cal}.
$$

Here G and H_cal are orthogonal closed spaces and the cell value of Section 17 is the squared norm of the projection of xi onto the orthogonal complement of G. Exhaust finite positive rate windows, using continuity endpoints, to get the same bound for the limiting finite-positive-rate mass. The sharper bound $K_*-D_{\rm cal}$ follows from the response lower endpoint. The witness result, unlike the scalar bound, identifies the surviving geometric direction: it must lie outside the closure of all finite stationary fields and calibrated windings, despite satisfying every finite-loop identity. The proof does not say that such directions exist.

### 23.6 Separate the two outstanding sharpness losses

For a local weak plateau field F_* from $\nabla_n W_n$, all calibrated generators pair against it exactly as against xi. Indeed their bounded ordinary sources and $\|W_n-Z\|\to0$ imply this by local convergence, with the same truncation for the windings. Therefore

$$
P_{H_{\rm cal}}F_*=P_{H_{\rm cal}}\xi,\qquad
K_*-D_{\rm cal}
=(K_*-\|F_*\|_{\mathrm{edge},*}^2)
+\|(I-P_{H_{\rm cal}})F_*\|_{\mathrm{edge},*}^2.
$$

Both terms are nonnegative. The first is loss of physical edge energy in the local weak limit; the second is the portion of its local weak field not approximable by calibrated generators. Neither is established to be positive or zero. This separates the two demands of a local route proof at the target price. More directly, it is sufficient for autonomy that every possible bounded-rate witness field has its displacement component in the calibrated space: it is already orthogonal to that space. This does not require proving absence of intermediate-scale renormalization. In particular a proof of density of stationary local fields for the relevant closed locally coclosed WITNESS fields is enough, without a strong plateau-locality theorem. No classification of Gibbs L2 closed forms, saturation of K_*, positive finite-rate counterexample, unique coefficient or independent certification is asserted.


### 23.7 Exact finite checks and evidence boundary

The regional-transfer oracle enumerates a full 256-state product Gibbs weight on the frozen 2 by 2 physical bilayer, before conditioning on half count. It freezes all except two same-color sites in one layer, checks their exact conditional independent Bernoulli weights on all 64 frozen patterns, checks the required count probability against the independent Poisson-binomial coefficient, and compares every one of the 16 regional pattern probabilities before and after count matching. Tests at A=1,2,1024 verify the exact domination by the reservoir point-probability bound divided by the count-collision probability. The finite fixture does not prove a volume-uniform bound; that is the independent Bernoulli Fourier estimate in Section 23.1.

The finite polynomial oracle accepts arbitrary zero-orbit rational coefficient polynomials on the physical bilayer, constructs both spatial potentials by signed unit-step telescoping and verifies the exact coefficient identity, rejecting a nonzero orbit sum. A mixed-layer cubic fixture with negative and positive translation offsets is projected onto the complement-odd, layer-even class. On sixteen deterministic finite torus patterns the pointwise identity, both symmetries, and the exact Fourier modulation identity at axial character i^x are checked using rational real and imaginary components. This checks the decomposition and the nonzero-character factor, not existence or completeness of all stationary currents. The analytical replacement and witness conclusions rely on Sections 23.1-23.6.

## 24. Collective cross-section winding and weak-limit saturation

Internal analytical candidate continuing the independently developed and now admitted joint bilayer replacement of Section 23 (PR #4383, protected merge 8bd11027ee6b20d0f0dc939e066dcf05e8c7031c). We retain its general stationary-flow calibration, not a parallel replacement implementation. The distinct additions are an exact fixed-cylinder canonical moment transfer, stronger averaged two-count projection, constructive collective cross-section winding and an inequality linking the two plateau sharpness losses. The physical generator is unchanged; the fixed-A sharp transport price remains open.

### 24.1 Exact canonical transfer for mixed-layer Fourier second moments

Fix A>=1024 and a common subsequence with oriented minority short-gas limit nu as in Section 19.1. Write nu_n for that finite oriented short gas, and m=n^2. For any fixed bounded one-layer cylinder a, and also for fixed bilayer cylinders under the independent product law of two oriented short gases, centered weighted sums with weights bounded by C/n have moments of every fixed even order bounded uniformly in n. Here is the extension of the WP57 fourth-moment argument. For 2r labeled translates, let d be the largest distance of any label to its nearest other label (repetitions permitted). The isolated centered factor at that distance has covariance with the product of the others bounded by C_r q^d, allowing a fixed support margin, by the arbitrary-separated-support bound of WP57. For the product law use the two-layer covariance decomposition conditioning on one layer, then on the other, which gives the same exponential bound with a changed constant. The number of tuples with all labels having another within distance d is at most C_r m^r (2d+1)^{4r}: join each to one such label, choose a root for each connected component (at most r components, each has at least two labels), then use spanning trees and the lattice ball count for the remaining positions. Summation against q^d, with weight product O(n^{-2r}), proves the moment estimate. No canonical independence is asserted.

The mean minority count of nu_n is at most m/4 by the Section 10 fill bound. The moment estimate applied to the count implies that deviations of order m have probability O_{A,r}(n^{-2r}) for arbitrary fixed r. Together with the exponentially rare long event, the full one-layer periodic Gibbs law conditioned on strict minority count (up count less than m/2) differs from nu_n in total variation by O_{A,D}(n^{-D}) for every fixed D. Denote this actual conditioned law by mu_n^- (ties omitted). Indeed the two short orientations have fair prior signs; a count selecting the wrong orientation or a tie requires the preceding large count deviation. This quantitative comparison transfers all fixed moments of normalized sums, whose supremum is O(n). The probability of a tie in the physical bilayer is also superpolynomially small by the bounded one-layer marginal ratio.

For the actual canonical law, outside the tie the two transformed layers have the same count sign. Their oriented minority pair has EXACTLY the law of two independent copies of mu_n^- conditioned on equality of their counts. To see this, both strict original count sectors j and m-j have identical weights by complement, and each contributes p_j^2 to the matching law. The normalization for the pair of minority-conditioned copies differs by only a common factor on these sectors. The overall sign is fair and independent of the oriented pair. The conditioning probability for the two minority copies is at least c_A/n, by the count collision bound or Cauchy-Schwarz on a count window of O(n) integers with positive probability from the variance estimate.

Let V be an arbitrary fixed bounded cylinder on two minority layers, and T_k its normalized spatial Fourier sum at the first nonzero axial character. Let Y_n=T_k V under the product law of the two minority copies, and let X_n=(N_1-N_2)/n. Fourier weights sum to zero, so one may center V by its product short-gas mean. Under the product short gas the joint CLT for the real and imaginary parts of Y_n and X_n follows by the separated square argument of Section 19.2 or G2_FAST_CURRENT_RENORMALIZATION Section 10: use blocks of side floor(n^(1/3)) separated by K log n, the omitted L2 norm tending to zero, uniform exponential support mixing, and the maximal centered block contribution O(n^-1/3). All linear combinations have limiting covariance; the count difference has variance tending to 2s, where s is the summable one-layer susceptibility of Section 19.1. Its covariance with either Fourier component is EXACTLY zero by translation invariance and nonzero character. The Fourier squared norm tends to

$$
S(V)=\sum_h\mathrm{Cov}_{\nu\otimes\nu}(\overline{V_0},V_h)
$$

with covariance here meaning the centered bilinear expectation of the displayed two factors. Indeed the finite product short-gas covariance has a uniform exponential envelope and the first character tends to zero. Its real-imaginary covariance matrix converges by the same formula, using the orthogonality of the sine and cosine weights. The joint Gaussian thus has the Fourier vector independent of the count difference (degenerate Fourier variance allowed). Uniform fourth moments and the total variation comparison give, for every fixed real u under the actual product of mu_n^-,

$$
E[|Y_n|^2 e^{iuX_n}]\to S(V)e^{-s u^2},
\qquad E[e^{iuX_n}]\to e^{-s u^2}.
$$

We need an integrable bound to condition on exact equality, not just this CLT. Split the Fourier sum into four row strips of comparable width, and expand its squared modulus into the sixteen partial-sum products. For each term choose a checkerboard reservoir in the interior of an unused strip in the FIRST layer, with at least c m sites and at most m/8 sites, separated by more than the fixed support margin from the two selected partial sums. Freeze every bit outside this reservoir, including the entire second layer. On the event that the outside first-layer count is less than m/2 minus the reservoir size, the strict-majority condition is automatic for every reservoir configuration. This event is measurable outside the reservoir. The conditional first-layer law there has independent Bernoulli bits with probabilities in [r,1-r] for r=(1+A^4)^-1. The partial-sum product is measurable under this conditioning. The complementary unsafe event under mu_n^- has probability O_{A,D}(n^{-D}) for every D, because it requires the actual first-layer count to be at least 3m/8. Multiplying by the O(n^2) supremum of the product still gives a superpolynomial error. On the safe event the conditional characteristic modulus of the reservoir at u/n is at most exp(-c_A u^2) for |u|<=pi n. Each partial-sum product has bounded L1 norm by the uniform second moments. The identical argument for the constant integrand gives the denominator bound. Thus both integrands are bounded in absolute value by C exp(-c_A u^2)+O_{A,D}(n^{-D}) on that whole expanding interval.

Integer Fourier inversion for N_1-N_2=0, with variable u=n times the Fourier angle, expresses the conditional second moment as the ratio of these two integrals. The superpolynomial errors have vanishing integrals, and dominated convergence for the Gaussian envelopes gives the ratio S(V), since s>0. Hence for the oriented canonical pair,

$$
\boxed{\lim_n E[|T_k V|^2\mid N_1=N_2]=S(V).}
$$

The same result holds for a fixed-support cylinder on the physical pair that is odd under particle-hole reversal: its value in either common orientation is the oriented cylinder up to the common sign, which cancels in the squared norm. The exceptional tie error is negligible even using the squared supremum O(n^2). This is an exact thermodynamic second-moment transfer for fixed cylinders, NOT a claim of uniform canonical mixing or a bound for arbitrary growing supports. Constants in the proof can depend on the fixed support.

We also have convergence of all fixed-cylinder expectations in the oriented canonical pair to their product nu tensor nu expectations. In the same inversion replace |Y_n|^2 by a bounded fixed cylinder test H. At fixed u remove a neighborhood of radius K log n of its support from the count difference (the deterministic bound on the resulting phase perturbation is O((log n)^2/n)). Then exponential support mixing makes its covariance with the remaining count characteristic vanish. The safe-reservoir bound above applies, choosing the reservoir away from the fixed support. The ratio of the two integrals tends to E[H] under nu tensor nu. Consequently the physical local equilibrium limit is the equally weighted mixture of the oriented product and its physical complement. In particular the limiting susceptibility is 2s. This identifies the product only within each common orientation and only for fixed local tests; the finite actual canonical pair is not independent.

### 24.2 A stronger averaged two-count projection

Let V be a fixed physical bilayer cylinder odd under simultaneous particle-hole reversal and even under physical layer exchange. In the orientation in which the upper physical layer is the minority bit t and the lower physical layer is the complement of the minority bit v, denote its value by V^o(t,v). Then V^o(v,t)=-V^o(t,v), by composing layer exchange and particle-hole reversal. In the other common orientation V has the opposite sign. Use the product law nu tensor nu of Section 24.1. Define

$$
c=\frac{1}{s}\sum_h\mathrm{Cov}(V^o_0,t_h),
\qquad F_i=V^o_i-c(t_i-v_i).
$$

The susceptibility s is strictly positive by Section 19.1. The sum is finite by exponential mixing. Under the product law F has mean zero by antisymmetry and has zero covariance sums with BOTH conserved layer counts. The second covariance vanishes because layer interchange changes F's sign. Real and imaginary parts may be treated separately.

Let B be a square of side b and B' its anchors whose fixed cylinder supports are internal to B. Condition on the full exterior of both layers and their separate counts in B, with sigma algebra H_B. Put U_b=b^{-1} sum over B' of F_i, and X_b=(N_{B,1}-E N_{B,1},N_{B,2}-E N_{B,2})/b. The two-count analogue of Section 19.2 gives

$$
\boxed{\|E[U_b\mid H_B]\|_2\longrightarrow0.}
$$

For completeness the joint CLT of U_b and the two counts follows by the same separated-square proof, using the product exponential mixing bound. The limiting cross covariances are zero by construction (boundary errors vanish by the summable covariance envelope). Thus E[U_b exp(i u dot X_b)] tends to zero for each fixed two-vector u. This holds uniformly with multiplication by any exterior test bounded by one: remove a boundary strip of width K log b from all centered sums, use the row covariance estimate for the L2 errors and then the arbitrary-separated-set mixing bound for the remaining integrand. Its supremum is O(b), support O(b^2), so fixed sufficiently large K suffices.

To obtain an integrable envelope uniformly in the exterior test, split U_b into two half-box sums. For each partial sum condition outside checkerboard subsets of the opposite half in BOTH layers, separated from its supports by the fixed margin. There are at least c b^2 sites of each selected checkerboard. By the product Gibbs conditional identity these bits are independent conditional Bernoulli variables with probabilities bounded in [r,1-r], and the partial sum and exterior test are measurable outside them. The characteristic modulus at u/b, for |u_1|,|u_2|<=pi b, is bounded by exp(-c_A(u_1^2+u_2^2)). The partial-sum L1 norms are uniformly bounded. Integer Fourier inversion in two dimensions gives, for each retained count pair, a bound of (2 pi b)^-2 times the integral of the supremum over exterior tests. There are O_R(b^2) pairs within R b of the mean counts. Dominated convergence shows their total pairing tends to zero. The complement costs O(1/R) by Chebyshev and Cauchy-Schwarz, using the uniform second moments. Taking the supremum over bounded H_B tests gives L1 convergence of the conditional mean. The uniform fourth moment and Jensen give L2 convergence. This is an averaged statement under the limiting product phase law, not uniform over frozen boundary data.

The admitted Section 23.3 already proves the physical bounded-energy replacement using the single total physical count. The stronger separately conditioned projection here is supplementary; the collective route construction below uses the admitted replacement directly.

### 24.3 Exact energy accounting and a weak-limit saturation theorem

Write S_* for the admitted calibrated space H_cal of Section 23.5, or for any closed enlargement generated by locally norm-approximable fields with bounded modulated sources and the same calibration against all bounded-energy physical tests. The collective construction in Section 24.4 provides such an enlargement. Denote its projection value by D_stat. All fixed finite combinations of the generators are realizable by forward physical regularization; all are locally coclosed. Their local norm convergence permits pairings with locally weak plateau fields. Thus, taking the supremum over all finite libraries,

$$
\boxed{
0<D_{\rm wind}\le D_{\rm stat}:=\|P_{S_*}\xi\|^2\le d_0\le K_* .
}
$$

For proof, the supremum of $|\langle\xi,J\rangle|^2/\|J\|^2$ over the algebraic span is the squared projection norm by Hilbert duality. Every finite combination is physically realizable by the forward regularization above. Passage to the closed span is via finite-library infima followed by a slow volume diagonal, not by substituting an abstract infinite-volume field into the finite-volume generator.

Let F be any local weak limit of the fast-plateau jump fields along the common subsequence. Section 18.2 gives $F\perp G$, $\|F\|^2\le K_*$, and displacement pairing K_*. Crucially for EVERY generator of S_* we have $\langle J,F\rangle=\langle J,\xi\rangle$: the difference is the pairing of its bounded modulated source with $W_n-Z$, whose ordinary norm tends to zero. For winding fields the exponential norm truncation permits passage to the local weak limit. Thus $P_{S_*}F=P_{S_*}\xi$. Pythagoras gives the exact nonnegative decomposition

$$
\boxed{
K_*-D_{\rm stat}
=(K_*-\|F\|^2)+\|(I-P_{S_*})F\|^2.
}
$$

The first summand is energy not retained under local weak convergence of the physical plateau. The second is failure of local stationary route completeness for the retained field. Importantly, these two gaps are NOT independent. Put $H_*=P_{G^\perp}\xi$, the microscopic cell minimizer in Section 17, with squared norm kappa_*. Since S_* is contained in the orthogonal complement of G, and F lies in that complement, we have

$$
\begin{aligned}
\langle H_*,F\rangle&=K_*,\\
\langle P_{S_*}H_*,P_{S_*}F\rangle&=D_{\rm stat},\\
K_*-D_{\rm stat}
&=\langle H_*-P_{S_*}H_*,F-P_{S_*}F\rangle .
\end{aligned}
$$

Therefore, writing $\delta=K_*-D_{\rm stat}$ and $r^2=\|(I-P_{S_*})F\|^2$,

$$
\boxed{
\delta^2\le(\kappa_*-D_{\rm stat})r^2,\qquad
r^2\le\delta .
}
$$

This is the new saturation mechanism: if even ONE locally weak limit F of the plateau belongs to S_*, then r=0 forces delta=0. It is NOT necessary to assume separately that the plateau converges strongly in the full edge norm. Saturation forces $\|F\|^2=K_*$, so any energy invisible to fixed local tests vanishes as a consequence. More quantitatively, for kappa_*>D_stat,

$$
0\le K_*-\|F\|^2
\le\frac{(K_*-D_{\rm stat})(\kappa_*-K_*)}{\kappa_*-D_{\rm stat}}.
$$

Thus the loss of plateau energy is bounded by an interaction between the route gap and the intermediate-scale renormalization, not an independent obstruction. The inequalities apply even if gamma_*=kappa_*-K_*>0. In particular no proof of gamma_*=0 is required. When kappa_*=D_stat the ordered bounds already imply autonomy. In the saturating case K_*=D_stat, take finite calibrated combinations approximating the projection $P_{S_*}\xi/K_*$ and the slow volume and smoothing diagonals to obtain the desired physical charge flow at cost 1/K_*. Section 20.5 then gives d_0=K_*.

There is also a direct witness restriction. A local weak limit U of the scaled jumps of norm-unit density-orthogonal witnesses in a fixed bounded compressed spectral window is orthogonal to S_* by the uniform calibrated pairings, as well as orthogonal to G and closed by Section 16.3. Thus the remaining possible displacement pairing is carried entirely by the part of the microscopic harmonic field outside S_*:

$$
|\langle\xi,U\rangle|\le
\sqrt{\kappa_*-D_{\rm stat}}\|U\|.
$$

This is not a proof that that complement is zero. Proving sufficient stationary approximation of the actual locally weak plateau field now suffices for the constructive route, or one may directly exclude a displacement pairing of those remaining closed witness fields. If either energy gap above is positive, the fixed-support plus winding hierarchy cannot itself saturate the plateau, but that does not prove persistent finite-rate memory: broader volume-dependent flows might attain the same energy. No fixed-A autonomy, independent certification or unique limiting coefficient is claimed.

### 24.4 Constructive collective cross-section winding flows

The finite-range stationary class need not itself contain a nonzero displacement field. We therefore construct a strictly more general trial family than individual-site winding, without assuming that a local-stationarity matrix has a transport-bearing kernel.

Use the regional domination of admitted Section 23.1 for transverse row bands of width at most n/2, with a fixed additional support margin for large n. Its proof does not depend on the direction of the band. In particular the bound holds for nonnegative tests depending on the entire axial row of both layers, with a constant uniform at fixed A and fixed band fraction.

Fix a positive integer h before the volume limit. At anchor (r,c) use the cross-section consisting of both physical layers at cells (r+2j,c), 0<=j<h. Its 2h bits have the same checkerboard color. Freeze the opposite color. Its type t is the vector of 2h conditional Gibbs probabilities p_a, with finite set of realizable types T_h (not all formal vectors need be realizable because some neighbor sets overlap). For each anchor row and column parity, the cross-sections at distinct columns are disjoint. Given the frozen color their states have product weight with single-cross-section distribution P_t, the product of the 2h Bernoulli probabilities; in the actual canonical law the free total physical count is additionally fixed. Let F_t be any bounded real function of the cross-section state, centered under P_t. Impose physical complement oddness and layer-exchange evenness by requiring F for transformed type and transformed state to transform with the corresponding sign. The centered basis is finite dimensional for each fixed h.

For each type circuit in the positive axial order swap the ENTIRE cross-sections of successive same-type anchors. This is an exact reversible conditional permutation: the two block weight functions agree and the free total count is preserved. With omega_a=exp(ik a_1), define

$$
U_n=\sum_{a\to b}\omega_a(F_t(s_a)-F_t(s_b)).
$$

Sum over every anchor row, both parities, and all nontrivial type circuits. The endpoint exchange reverses the source factor, and the source telescopes at zero wavevector. Route it into actual physical bonds by the recursive finite-type algorithm of Section 21.2, now acting on cross-section states rather than one bit. For adjacent same-color column anchors at distance two, exchange each of the 2h corresponding bits by its three physical horizontal swaps. This is a sequence of 6h elementary exchanges. All recursive abstract steps restore the frozen color. At each recursion level all retained interior cross-sections have the chosen common weight type. A prefix permutation of that subsequence therefore changes the conditional weight by at most a fixed ratio accounting for its two endpoints, uniformly in the interval length (the block state set and the type set are finite at fixed h). The weighted Cauchy-Schwarz induction of Section 21.2 applies with at most |T_h| recursion levels. The elementary 6h-step implementation has bounded support and fixed-prefix permutation ratios bounded by a constant at fixed A,h. After integration and summation, each physical bond is used in only O(h) adjacent-cross-section implementations per color and type. Consequently the path-integral congestion estimate and Riesz construction of Section 21.2 apply with constants depending on A,h. The routed field J_n has divergence exactly U_n and uniformly bounded squared physical edge norm. Inactive steps contribute zero. No actual long-range or simultaneous exchange has been added to the generator.

Every realizable type can be forced by a prescribed finite pattern on the opposite-color neighbors of a cross-section. Under the unconditioned product Gibbs law the probability of that pattern conditional on all other bits is at least a fixed positive finite-energy constant. Choose column anchors with spacing at least four so that their opposite-color neighbor sets are disjoint. Successive conditioning gives exponential tails for absence of the type, uniformly in the torus length. The strip domination estimate transfers the tail to the actual canonical material, since the events use only the rows of the cross-section and neighboring rows. Thus the backward gap d_a, with singleton convention d_a=n, has all moments uniformly bounded and exponential tail at fixed A,h. The long-path cutoff and local Gram convergence of Section 21.3 now hold for these collective routes too; each fixed-cutoff representative depends on a finite cylinder, and all physical Gibbs change-of-measure ratios are local.

The exact source reindexing now gives

$$
U_n=\sum_a\omega_a(1-e^{-ikd_a})F_{t_a}(s_a).
$$

The singleton term is zero by periodicity. To justify the linearization and long-gap truncation in ordinary norm, split anchor rows into four bands of comparable widths. Each band sum depends only on that band enlarged by the fixed cross-section height and rate neighborhood. Apply strip domination to its squared norm. In the unconditioned physical product law, condition on the frozen opposite color for each free color separately. Every F_t(s_a) is centered under the resulting product measure. Cross-sections with disjoint support are conditionally independent, and each overlaps at most O(h) others (the column must agree and the row offsets must intersect). Hence the conditional squared norm of a sum of these functions with frozen-color-measurable coefficients is at most C_h times the sum of squared coefficients, with the bound on F_t absorbed in the constant. Use the gap moment bounds under the unconditioned law, and sum the finitely many band and color estimates by Cauchy-Schwarz. It follows that

$$
\|U_n-2\pi i T_k(d_aF_{t_a}(s_a))\|\longrightarrow0,
$$

with squared error O(n^-2) from the phase Taylor inequality. Truncating the gap factor in the latter Fourier sum at d_a<=l has squared error O_{A,h}(exp(-c_{A,h} l)), uniformly for n>2l. This proof is specifically needed for cross-sections involving both layers: one cannot use the one-layer marginal transfer for their joint observables.

At each fixed gap cutoff the source cylinder is particle-hole odd and layer-exchange even by construction. Its density regression is covered by Sections 23.2-23.3. Its coefficient can also be computed without any dynamical inverse. In the limiting oriented product law, given the complement of a cross-section, its conditional law is P_t; the type and gap depend only on the frozen opposite color. Since F_t is centered, its gap-weighted value has zero covariance with every occupation outside the cross-section. The covariance sum with the upper minority bits is therefore

$$
E[d_a\mathrm{Cov}_{P_{t_a}}(F_{t_a},S_{\rm upper})],
$$

where S_upper is the sum of its upper physical bits. Within every nonempty type circuit the sum of backward gaps is n, and a given realizable type occurs with probability tending to one, even in the oriented phase (use the superpolynomial orientation error and the unconditioned absence estimate). Translation invariance along the free-color row gives E[d_a 1_(t_a=t)]=2 in the limit, with passage through the gap cutoff justified by the tail. Finally the set of types is invariant under physical layer exchange, and F has the even symmetry, so the sums of the upper and lower charge covariances over types agree. The normalized source and field obtained by dividing by $2\pi i\sqrt{\chi_n}$ thus have density calibration

$$
\boxed{
\beta_F=\frac1s\sum_{t\in T_h}
\mathrm{Cov}_{P_t}(F_t,S_{\rm total}),
}
$$

where S_total is the total physical occupation of the cross-section. This includes genuine mixed-layer state dependence. For example for h=1 one may use the centered total charge plus a multiple of $(p_0+p_1-1)(x_0-p_0)(x_1-p_1)$. The second term is particle-hole odd, layer-even, and has zero conditional covariance with total charge. It is a new coefficient direction with zero calibration, available for energy minimization, not necessarily cost-reducing. More generally the finite product-state function basis gives many calibration-zero directions, as well as positive calibration from centered total charge.

All trial fields have bounded modulated source norms and limiting local Gram pairings, and can be physically regularized and calibrated as in Section 21.5. Transverse reflection can be imposed by averaging the field with its reflected field (same calibration and no larger cost). Adjoin the complete finite-dimensional function spaces at each fixed h to the stationary route space of Section 24.3, with h increasing after the volume limit. The corresponding projection formula and both gap inequalities remain valid for this larger closed space: the proofs require only local norm approximability, local coclosedness and uniform calibrated modulated source bounds for each fixed generator, all established here. This constructs a hierarchy of genuinely collective physical exchange routes with arbitrary cross-section-state coefficients. It does not assert that this enlarged hierarchy exhausts the locally weak plateau field. Its Gram costs at fixed A=1024 and their limit in h remain unevaluated. The exact open sufficiency condition is membership of a locally weak plateau limit in this enlarged space.

### 24.5 Exact finite checks and evidence boundary

The two-count oracle uses independent Bernoulli(p) bits in two N-site layers, with N even. Over disjoint site pairs in each layer, sum the antisymmetric mixed observable t_i t_j(v_i+v_j)-v_i v_j(t_i+t_j). Conditional on counts j,l its exact mean is jl(j-l)/(N(N-1)). The density regression coefficient is p^2, and the exact binomial sum for the variance of the regressed conditional mean divided by N is

$$
\frac{4p^3(1-p)^2(Np-p+1)}{N(N-1)}.
$$

The unregressed variance divided by N is larger by $2p^5(1-p)$. This checks the need for both-count regression; it is not a substitute for the Gibbs conditional Fourier-inversion and block-projection arguments.

The collective winding oracle uses a 924-state physical half-count bilayer row of length six, with one occupied and one empty frozen vertical neighbor per site. It checks every same-type collective endpoint exchange and its actual horizontal swap route, exact configuration-space divergence for zero and nonzero Fourier-like rational modulation, and unwrapped winding displacement. A centered total charge and the nonlinear mixed-layer innovation of Section 24.4 are used as the two coefficient directions. Optimize the cost at the SAME EXACT finite winding displacement by projecting along the zero-winding linear combination of these fields; verify the optimized physical edge energy directly and its zero divergence and preserved displacement. In this finite fixture the ratio of optimized to original energy is 1 at A=1, approximately 0.9727215 at A=2, and approximately 2.88610e-10 at A=1024. These are finite row algebra results at fixed finite winding, not estimates of the thermodynamic response or evidence of a vanishing finite-rate measure. In particular the finite displacement constraint is not identical to the limiting density calibration; the latter is verified separately by exact conditional product moments and the analytical regression. The large strong-ordering improvement demonstrates why nonlinear joint coefficients are worth investigating, not why the hierarchy must saturate K_*.

Rational Hilbert-space fixtures additionally check the weak-limit energy accounting of Section 24.3, including saturation with a strictly larger microscopic cell energy. They are not physical spectral measurements.

## 25. Collective transport by forward physical histories

This construction allows all physical exchange histories, with no fixed spatial support or prescribed cross-section. It attains the optimum of Section 20.5 by forward evolution alone. It also gives a positive decomposition of the excess price into observable prediction errors. We do not evaluate those errors in the thermodynamic material.

### 25.1 Superpose first, then charge the physical edge cost

Work on the common subsequence with the normalized complex wave (equivalently the two real quadratures). Set $S_n(t)=\exp(-tL_n)$ and $C_n(t)=\langle Z,S_n(t)Z\rangle$. For a horizon T take

$$
U_n(T)=\int_0^T S_n(s)Z\,ds,\qquad J_n(T)=\nabla_n U_n(T).
$$

The value at each configuration is obtained from the expected time integral of the density for the actual accelerated heat-bath process started there. Equivalently start signed mass $\pi Z$ (separate the quadratures). By reversibility its time-s density relative to equilibrium is $S_n(s)Z$. Across $X\to Y$ the time-integrated net outgoing mass is $-\pi(X)c(X,Y)J_n(T)(X,Y)$ with the Section 20.5 jump convention and microscopic exchange rate c. Parallel bonds can be kept separate. This uses only physical exchanges. Squaring individual trajectory costs before cancellation would give a different problem.

The divergence is $Z-S_n(T)Z$. Every other flow with this divergence adds a field orthogonal to the gradient, so these routes already minimize over every circulation. Direct integration gives

$$
\|\nabla_n^*J_n(T)-Z\|^2=C_n(2T),\qquad
\|J_n(T)\|^2=\int_0^T[C_n(s)-C_n(T+s)]\,ds.
$$

The density spectral laws are tight by the bare energy bound. Their limit $\nu$ is unique on the common subsequence by the resolvent transform $1/(z+d(z))$. Thus $C_n(t)\to C(t)=\int e^{-t x}\,d\nu(x)$. Monotone convergence at zero gives $\int x^{-1}d\nu=1/d_0$, excluding a zero atom. At infinity,

$$
\int x\,d\nu=\lim_{z\to\infty}z\int\frac{x}{z+x}\,d\nu
=\lim_{z\to\infty}\frac{z d(z)}{z+d(z)}=K_*.
$$

In particular the mean here is taken AFTER the volume limit. Taking volume first and then T to infinity gives vanishing divergence error and squared cost $1/d_0$. A slow diagonal suffices. No inverse bound on the smallest finite-volume rate is used.

For any bounded-cost charge flow $B_n$ the pairing with $J_n(T)$ tends at fixed T to $\int_0^T C(s)ds$, since $\|U_n(T)\|\le T$. Consequently every asymptotically optimal sequence agrees in norm with these forward routes in the iterated limit. Against the plateau lift of Section 18, every charge flow pairs with $\nabla_n W_n$ asymptotically to one. Hence along the optimal diagonal

$$
\lim_n\|J_n(T_n)-\nabla_n W_n/K_*\|^2
=\frac1{d_0}-\frac1{K_*}
=\frac{\eta((0,\infty))}{d_0 K_*}.
$$

### 25.2 Exact price by repeated halving of the observation time

Put $R_n(t)=S_n(t)Z-C_n(t)Z$. Its squared norm tends to $V(t)=C(2t)-C(t)^2$. At each t this is the variance of $e^{-tx}$ under $\nu$. There is an exact positive accounting of the full cost. With $m_j=2^j$ and $s_j=t/(2m_j)$ it reads

$$
\boxed{
\frac1{d_0}-\frac1{K_*}
=\int_0^\infty\sum_{j\ge0}V(s_j)
\sum_{i=0}^{m_j-1} C(2s_j)^{m_j-1-i}C(s_j)^{2i}\,dt .
}
$$

Indeed the j-th term is the difference of successive powers $C(t/m_j)^{m_j}-C(t/(2m_j))^{2m_j}$. Their limit before differencing is $e^{-K_*t}$ by the first moment above. Nonnegativity permits summation under the integral. In particular the excess is at least $2\int_0^\infty V(s)ds$. Vanishing at even one fixed positive lag forces a point mass by strict injectivity, so suffices for the entire forward construction to attain the plateau. Strict positivity at one lag would refute that price. Finite-volume strict positivity alone does neither.

One lag gives a quantitative lower bound too. Variance is at most the squared error about $e^{-tK_*}$. By integrating the exponential difference, its absolute value at x is bounded by $|x-K_*|\min(t,1/x)$. Since $\min(t,1/x)^2\le t/x$,

$$
V(t)\le t\int\frac{(x-K_*)^2}{x}\,d\nu(x)
=tK_*^2\left(\frac1{d_0}-\frac1{K_*}\right).
$$

### 25.3 Two independent histories with only partial initial information shared

Tile as in Section 23.3 with side b and one-cell corridors. Share only the corridor and leftover bits and one physical count per bilayer square. Write P for conditional expectation onto this information. Given it, the interiors are conditionally independent by nearest-neighbor factorization and the fixed counts. Tensorization of conditional variance and Section 23.3 give

$$
\|(I-P)R_n(t)\|^2\le 4a_0 C_{A,b}/n^2
$$

since both summands of the residual have energy at most $a_0$. Thus one may let b grow slowly, with $b/n\to0$, keeping the bound vanishing. The shared bits outside squares have vanishing fraction, but remain in the conditioning.

Resample two independent interiors given the shared data, then run independent physical evolutions for time t. On copy a record $D_a=Z(X_t^a)-C_n(t)Z(X_0^a)$. Conditional independence gives

$$
0\le\|R_n(t)\|^2-\mathbb E[\overline{D_1}D_2]
=\|(I-P)R_n(t)\|^2.
$$

Thus the entire price formula survives this initial randomization. Moreover the remaining prediction is exactly orthogonal to every polynomial of degree at most two in the shared counts and bits. Indeed such a polynomial lifts to degree at most two in centered physical spins. Complement kills even degrees. By translation and layer symmetry the projection of any linear polynomial onto the wave and layer sector is a multiple of Z, killed by the regression. This argument uses the symmetry of the unprojected residual and then conditional expectation, so the tiling need not be translation invariant.

There is a further exclusion. For every fixed cylinder V the pairing of $R_n(t)$ with its normalized Fourier sum tends to zero by symmetry projection and Section 23.3, since the residual is density-orthogonal with bounded energy and norm. For the projected residual the same holds for cylinders with uniformly bounded Fourier norm by the displayed error estimate. These statements exclude individual fixed local tests. They give no uniform estimate over growing nonlinear families.

For a spatial accounting, start with just the shared exterior and global count, then reveal the counts by recursively bisecting groups of squares down to single squares. Write $P_0,\ldots,P_r=P$ for these nested conditional expectations. In the replica formula the correlation is exactly

$$
\|P_0 R_n(t)\|^2+\sum_{j=1}^r\|(P_j-P_{j-1})R_n(t)\|^2 .
$$

This follows by orthogonal increments. Each partial sum is obtained by sharing only the data revealed so far and sampling the remaining variables from the joint conditional law. At coarser levels counts in the same group cannot be independently sampled. The initial exterior term must also be controlled. The unresolved material estimate is vanishing of this whole nonnegative sum at one fixed positive lag on every candidate subsequence. Controlling each fixed level separately would allow energy to escape into growing levels. This leaves microscopic and intermediate relaxation unrestricted.

### 25.4 A physical finite-volume obstruction to exact linear prediction

At n=8 start with the upper layer empty and the lower full. Put two particles in upper rows 0 and 1 of column zero, and two holes in lower rows 0 and 4 of the same column. Every column has its original total, so Z vanishes. For the unnormalized cosine sum of physical charge, its image under L at this state is

$$
256(1-\cos(\pi/4))\left(\frac1{1+A^2}-\frac12\right).
$$

The four upper horizontal moves each break a neighboring pair, adding two disagreements. The four lower moves preserve disagreement count. All other moves preserve the wave. Thus Z is not an eigenvector at this volume for A greater than one, and strict injectivity gives positive residual variance at every positive lag there. The test enumerates these physical moves exactly and separately checks the halving identity with rational two-atom values. Neither check bounds the limiting variance away from zero.

## 26. Uniform exclusion of nonlinear predictions on sparse observations

Fix A at least 1024 and use the normalized complex wave of Section 25. For a deterministic set D of cells write $D^{+r}$ for its torus distance-r neighborhood in the maximum norm. Both layers may be observed. Put $r=\lceil 200\log_2 n\rceil$ and $\rho=|D^{+r}|/n^2$. We prove

$$
\boxed{\quad
\sup_{t\ge0}\|\mathbb E_\pi[R_n(t)\mid X_D]\|_2
\le C_A(\rho+n^{-6})^{1/6}.
\quad}
$$

The constant is independent of the geometry and the complexity of the predictor. This concerns the predictive information in the observed bits alone. Adding the counts of all complementary blocks changes the question.

### 26.1 Independent signs behind the unconditioned variance

First take any complex g on D bounded by M. Let $g_a$ be its translate to $D+a$. Form the average H of these translates with unit phase factors chosen so that each term pairs with the wave-sector residual exactly as g does. The average phase is zero. We claim that in the unconditioned two-layer product law of Section 23.1,

$$
\mathbb E|H|^2\le C M^2(\rho+n^{-6})
$$

for sufficiently large n at fixed A. Indeed discard long contours at exponentially small probability by the short-gas estimates. Condition on each pair of orientations, including opposite ones. Translation invariance gives mean zero separately for H. Take two independent samples with the SAME fixed orientations. Twice the second moment is the expected squared difference of H on these samples.

In each layer superpose the two short polymer families, retaining multiplicities. Join incompatible occurrences, including duplicate occurrences of the same polymer. Given the uncolored families, every connected component has two equiprobable color choices obtained by exchanging copies, independently across components. This follows because compatibility requires opposite colors on each conflict and the joint weight is unchanged. Identical duplicates can be distinguished by auxiliary fair labeling, with no effect on the spins. Treat the layers separately. At fixed geometry a difference of two copies of $g_a$ is a function of these signs with zero constant Walsh coefficient by global color exchange. It involves only components with some fill meeting $D+a$.

Except with probability $O(n^{-6})$, each component's union of fills has diameter at most r. To see this, a violation connects two cells farther than r apart by a simple path of colored occurrences in one layer. Section 7.2 bounds the number of paths of total length L anchored at a given cell by $81\,512^L$, with separation at most $10L$ and inclusion probability at most $A^{-L}$. Sum over the two layers and all cells. The resulting bound is at most $162n^2\sum_{L\ge r/10}2^{-L}$. The diameter event depends only on uncolored geometry.

On good geometry fix any nonempty Walsh index and select one of its components with nonempty fill, ignoring identically zero coefficients. Choose a cell in that fill. A translate contributing this coefficient must have that cell in $D^{+r}+a$. Thus at most $\rho n^2$ translates contribute, even for an index involving many components. With $b_{a,I}$ the coefficients of the phased differences, Cauchy-Schwarz and Parseval give

$$
\sum_{I\ne\varnothing}\left|n^{-2}\sum_a b_{a,I}\right|^2
\le \rho n^{-2}\sum_{a,I}|b_{a,I}|^2\le4\rho M^2.
$$

Bad geometry costs at most four times the squared bound times its probability. This proves the claim. The multiplicity estimate avoids summing pairwise covariances of intersecting translated grids.

### 26.2 Transfer without paying for the global count constraint

The full average can see the entire torus. To apply Section 23.1, sample m independent uniform translations with replacement and average their phased terms to obtain B. For nonempty D of size at most $n^2/4$ take $m=\lfloor n^2/(2|D|)\rfloor$. Every realized union occupies at most half the cells, leaving at least a quarter of all cells in one checkerboard color. Conditional on the configuration the sampling mean is H and the variance is at most $M^2/m$. Jensen, regional transfer for each realized sample and the preceding estimate yield

$$
\mathbb E_\pi|H|^2
\le\mathbb E_{\rm sample}\mathbb E_\pi|B|^2
\le C_A(\mathbb E_{\mu_n\otimes\mu_n}|H|^2+M^2/m)
\le C'_A M^2(\rho+n^{-6}).
$$

Empty observations give zero prediction and larger sets require only the trivial bound. Put $h=\mathbb E_\pi[R_n(t)\mid X_D]$ and take g to be h clipped radially at M. The fourth moment of h is uniformly bounded by conditional Jensen, Markov contraction and the WP57 fourth moment of Z. Hence

$$
\|h\|_2^2\le |\langle H,R_n(t)\rangle|+C_A/M^2
\le C_A M\sqrt{\rho+n^{-6}}+C_A/M^2
$$

by equality of the phased pairings, the uniform ordinary norm bound on the residual and the clipped tail estimate. Choosing $M=(\rho+n^{-6})^{-1/6}$ proves the assertion.

### 26.3 Where surviving information must reside

In Section 25.3 the initial exterior term therefore disappears for grids with spacing b satisfying $\log n=o(b)$ and $b=o(n)$, since even including the leftover strips the neighborhood fraction is $O((r+1)/b+(b+r)/n)$. The same conclusion holds for arbitrary observations of $o(n^2/(\log n)^2)$ cells or a square of side $o(n)$. It holds for any nonlinear combination of all the observed bits together.

For the fine grid justified by physical equilibration in Section 25.3 we can reveal first a coarser subgrid of its corridors, with spacing a multiple of the fine period between $\sqrt n$ and $\sqrt n$ plus one fine period (choose the fine period to grow more slowly than $\sqrt n$). Include the leftover strips. This first conditional projection now vanishes. Subsequent increments must include the omitted fine corridors as well as the counts. Equivalently one may reveal all fine counts immediately after the sparse subgrid and measure the extra information of the remaining corridors last. Neither of these last two nonnegative contributions is bounded by the sparse theorem. The energy estimate for fixed blocks does not justify equilibration for the wider spacing above. Thus an unrestricted collective residual and finite-rate memory remain open.

## 27. Equilibrating the joint allocation of charge across many blocks

Keep the one-cell corridors of Section 25. Within each larger square patch, retain only ONE total over its block interiors, together with the corridor and leftover bits. We prove that the entire allocation of this total among the blocks supplies asymptotically no additional prediction on submacroscopic patches at fixed block side. The estimate is simultaneous across patches and permits arbitrary nonlinear interactions. The retained patch totals and exterior are still available jointly.

### 27.1 A uniform variance inequality for heterogeneous blocks

Take N independent blocks of m bits each with arbitrary positive weights on their states, with largest to smallest ratio at most B within each block. Condition on a fixed total k. Use expectation under this conditioned law. For an unordered pair of bits e let $\Delta_e$ denote the transposition difference. We claim

$$
\mathrm{Var}(f)\le \frac{C_{m,B}}{N}\sum_e\mathbb E|\Delta_e f|^2 .
$$

The constant may be very large but is independent of k, N and the list of weights. This is a product of bounded interacting blocks before conditioning. No inequality for an unrestricted interacting square is assumed.

Write $X_i$ for a whole block and $Y_i$ for its count. We first prove

$$
\sum_i\mathrm{Var}(\mathbb E[f\mid X_i])
\le (1+C N^{-1/8})\mathrm{Var}(f).
$$

By adjoint duality it suffices to bound the variance of a sum of centered single-block functions $g_i$ by the same factor times the sum of their variances. Complement all bits if necessary so $k\le mN/2$ and omit k zero. Constants below depend only on m and B. Let $p=k/N$. For distinct blocks use the ratio R of their joint marginal to the product of their conditioned marginals. It depends only on the two counts u,v. In a covariance we may replace R by

$$
R(u,v)-R(u,0)-R(0,v)+R(0,0)
$$

by centering. We separate a term $-uv/D$ with one common $D\asymp k$. For $k>N^{1/4}$ the remaining difference is $O(N^{-1-1/8}/p)$ pointwise. For smaller k we bound its pairing directly. Each marginal has positive-count probability at most Cp and second moment at most Cp, as verified below.

The leading off-diagonal terms then sum to

$$
\frac{\sum_i|a_i|^2-|\sum_i a_i|^2}{D},
\qquad a_i=\mathbb E[Y_i g_i].
$$

This is at most $C N^{-1}\sum_i\|g_i\|_2^2$. In the pointwise case the remainder vanishes on both axes, so Cauchy-Schwarz on positive counts bounds each error by $C N^{-1-1/8}\|g_i\|_2\|g_j\|_2$. Summation proves the projection estimate.

### 27.2 Two uniform count estimates

For $k\le N^{1/4}$ normalize each block count polynomial to have constant term one. Let W be the sum of their linear coefficients, of order N. In the product with zero, one or two blocks omitted, the coefficient of degree h at most k is

$$
\frac{W^h}{h!}(1+O(k^2/N)).
$$

Indeed the terms using h distinct linear factors have this value by the union bound on collisions or omitted indices in h weighted draws. For the upper bound dominate each polynomial coefficientwise by the product of the exponential of its linear term and $\exp(C\sum_{j=2}^m x^j)$, choosing C to dominate all higher coefficients. After extracting degree h relative to $W^h/h!$, the higher terms contribute a factor at most $\exp(CN\sum_{j=2}^m(h/W)^j)$. This proves the estimate and the marginal bound by taking coefficient ratios. With falling factorials, R is therefore

$$
\frac{(k)_{u+v}}{(k)_u(k)_v}+O(k^2/N),
$$

using zero for impossible joint counts. The leading ratio equals $1-uv/k+O_m(k^{-2})$ by finite expansion for $k\ge 2m$, enlarging constants for smaller k. For very small k this error alone is inadequate. On $u,v\in\{0,1\}$ the formula is exact before the coefficient error. For other positive pairs at least one count is at least two, with marginal probability $O(p^2)$. Thus the $O_m(k^{-2})$ error contributes at most $C p^{3/2}/k^2$ times the two function norms, and the coefficient error at most $Cpk^2/N$. Both are $O(N^{-1-1/8})$. Here D is k. In this dilute case the remainder estimate of Section 27.1 is understood after pairing, as just proved, rather than pointwise.

For $k>N^{1/4}$ tilt the independent weights by $z^{Y_i}$ with total mean k. This preserves conditioning. The unique positive z exists by strict monotonicity and is bounded above in terms of m,B by the half-filling restriction. Since the probabilities of zero and one are respectively at least c and cz, and all positive probabilities sum to at most Cz, we have $z\asymp p$, variances comparable to p and centered absolute moments of each fixed order at least two bounded by Cp. Write D for the full independent variance, $D\asymp k$.

Delete a set I of at most two blocks. Write $D_I$ for the remaining variance and $K_{j,I}$ for its cumulant of order j. At a bounded displacement d from the remaining mean on the lattice the independent sum has probability

$$
\frac{1}{\sqrt{2\pi D_I}}\left[
1-\frac{d^2}{2D_I}-\frac{K_{3,I}d}{2D_I^2}
+\frac{K_{4,I}}{8D_I^2}-\frac{5K_{3,I}^2}{24D_I^3}
+O(k^{-3/2})\right].
$$

For detail, the zero and one atoms bound the product characteristic modulus by $\exp(-ck\sin^2(t/2))$ on the inversion interval. In $y=t\sqrt{D_I}$ truncate at $|y|\le k^{1/20}$ with exponentially small tail in a power of k. Near zero each log characteristic function has derivatives through order five bounded by Cp after centering, by bounded support and a denominator bounded away from zero. Beyond the Gaussian exponent retain
$-iyd/\sqrt{D_I}+K_{3,I}(iy)^3/(6D_I^{3/2})$
and the fourth cumulant term, plus half the square of the first two terms together in the exponential expansion. Taylor remainders are bounded by $C k^{-3/2}(1+|y|^{12})$ times the Gaussian. Odd terms integrate to zero and Gaussian moments 2, 4 and 6 give the displayed coefficients.

The one-deletion probability divided by the full probability at k is bounded, proving the conditioned marginal bound. For R multiply the two-deletion probability by the full probability and divide by the two single-deletion probabilities. Displacements are $d_i+d_j,0,d_i,d_j$ respectively with $d_i=\mathbb E_z Y_i-u$ and $d_j=\mathbb E_z Y_j-v$. The prefactors have ratio $1+O(k^{-2})$ by cancellation of the linear variance changes. Replacing remaining cumulants and variances inside the corrections by their full values costs $O(k^{-2})$ since deletions change them by bounded amounts. Constants and linear terms cancel, leaving $1-d_i d_j/D+O(k^{-3/2})$. Taking the mixed difference gives the required term and error because $k^{-1/2}\le N^{-1/8}$. This completes both regimes.

### 27.3 Induction and physical transport

For bounded N the variance inequality follows from connectedness on each count sector and bounded weight ratios. Let $C_N$ denote the best uniform constant with the normalization of Section 27.1. Condition on each block in turn. The remaining law has the same form. Each edge survives at most $N-1$ deletions, and only $N-2$ for interblock edges. To avoid losing an order $1/N$ factor from internal edges use only interblock edges in the induction, starting at a fixed sufficiently large N. These transpositions alone connect each sector since the complete multipartite graph is connected. With $C_N$ henceforth for this stronger inequality, the sum of conditional variances and the projection estimate give

$$
(N-1-CN^{-1/8})\mathrm{Var}(f)
\le C_{N-1}\frac{N-2}{N-1}\sum_{e\ \mathrm{interblock}}\mathbb E|\Delta_e f|^2.
$$

Thus $C_N\le(1+C'N^{-9/8})C_{N-1}$ for large N. The product converges. Adding internal edges proves the stated version.

Tile by b by b interiors with single corridors and group consecutive periods into square patches of side L, a multiple of $b+1$. Leave any leftover strips revealed. Let P retain all exterior bits and one total per patch over its interiors. Given P the interiors in each patch have precisely the conditioned product law above with $m=2b^2$ and weight ratios bounded at fixed A,b. Different patches are conditionally independent. Tensorize variance, then average before using the Section 15.2 paths. There are $(L/(b+1))^2$ blocks per patch. Paths may cross corridors because the comparison is now in the original equilibrium law. As in Section 15.3 each edge is used by at most $C L^3$ endpoint pairs with path factor $C_A L$. The result is

$$
\boxed{\|(I-P)f\|^2\le C_{A,b}(L/n)^2\langle f,L_n f\rangle.}
$$

Here P also denotes conditional expectation. This estimate holds for the entire physical energy ball. For Q revealing in addition every individual block count,

$$
\sup_{t\ge0}\|(Q-P)R_n(t)\|^2\le 4a_0 C_{A,b}(L/n)^2 .
$$

The left side controls the sum of all intermediate squared prediction increments along any nested order revealing the fine counts. In particular every norm-unit nonlinear predictor centered given P has vanishing pairing with the residual when $L=o(n)$ at fixed b. For instance take L near $\sqrt n$ and b growing sufficiently slowly by a diagonal. Then both the number of patches and the number of blocks per patch diverge. For fixed b one can also take L near $\epsilon n$ and then send epsilon to zero.

This removes the allocation within patches, including interactions across patches after conditional centering. It does not remove functions of the retained patch totals or of the fine exterior jointly with those totals. Section 26 cannot discard the fine exterior at the slow diagonal. The proof does not establish a uniform constant for growing b or the vanishing of the full prediction variance.

## 28. What can be predicted from patch totals alone?

The fine corridors in Section 27 could reveal information about the allocation of charge. We bound this channel uniformly in the number of macroscopic patches, with volume taken first. As a consequence we can remove the corridors from the comparison **between two resolutions of the totals**. We cannot yet remove them from prediction of the entire future wave.

Partition each axis at the integer parts of multiples of $n/J$. Let $T_J$ denote conditional expectation given all physical charge totals in the resulting squares, including their corridor cells. Use nested dyadic resolutions J dividing K. Write R for the Section 25 residual at any time, possibly depending on n. Along the common subsequence we obtain

$$
\boxed{
\lim_{J\to\infty}\ \sup_{K\ge J\ {\rm dyadic}}
\limsup_n\sup_{t\ge0}\|(T_K-T_J)R_n(t)\|_2=0 .
}
$$

Here J is dyadic too. This controls arbitrary functions of the integer counts, including functions oscillating at the single-particle scale. It places no restriction on their polynomial degrees. The order of limits matters.

### 28.1 Conditional noise in patch totals

Fix b,J,K before taking n large. Inside each K-square tile by b-square interiors separated by single corridors, retaining a boundary margin and any leftovers. Let E denote all the exterior bits, including these margins. Let P condition on E and the J-totals. Section 27.3 gives

$$
\|(I-P)R\|_2\le C_{A,b}/J .
$$

Indeed the known exterior contribution can be subtracted from each total. At fixed K and large n each J-square contains at least $c(n/J)^2/(b+1)^2$ interiors. Its side lengths differ by at most one. The same path count applies inside the J-square irrespective of the omitted margins, with constant independent of J,K.

Write X for the vector of K-square charges divided by n. In the unconditioned Gibbs specification given E the interiors are independent. Conditioning their sums to satisfy global conservation recovers the physical law. Let M be the vector of conditional means of X **before** that last constraint, including the observed charges. The corresponding independent variances converge in canonical probability to $v_b/K^2$ per square, where

$$
v_b=(b+1)^{-2}\mathbb E_*\,\mathrm{Var}_*(S_b\mid\mathrm{exterior}),
\qquad S_b=\sum_{x\in B_b}q_x .
$$

The star denotes one oriented equilibrium product phase in physical coordinates. Indeed each interior variance is a fixed bounded local function of its neighboring bits, invariant under simultaneous complement. Its spatial average concentrates by summable support covariances in either same-orientation short product phase and local convergence. Transfer to the canonical law follows by splitting into strips and using Section 23.1 on squared errors restricted to matching orientations as in Section 23.3 (or use the global order-n collision penalty on the order $n^{-2}$ variance at fixed b,K, with the matching orientations selected before conditioning). Long walls and sign errors have vanishing canonical probability.

Write $\chi$ for the limiting charge susceptibility, the spatial covariance sum in this phase. Then

$$
0<v_b\le\chi,\qquad v_b\longrightarrow\chi .
$$

For convergence, $\mathrm{Var}_* S_b/b^2\to\chi$ by summability. The exterior prediction of $S_b$ has variance $o(b^2)$: remove a strip of width $C\log b$ at squared cost $O(b\log b)$, then use support mixing against the sign of the conditional interior mean. The interior sum is bounded by $O(b^2)$, so the resulting L1 error beats any prescribed inverse power for C sufficiently large, hence also gives the required L2 bound. The Gibbs conditional expectation depends only on the adjacent boundary. Positivity follows from finite energy. The upper bound also follows by conditioning a large square on all its corridors and summing independent interior variances before dividing by area.

The canonical X converges to a centered Gaussian on the global zero-sum hyperplane with covariance $\chi/K^2$ times its orthogonal projection. One proof is the separated-square CLT of Section 24.1 before count matching, applied to piecewise constant weights. Boundary squares have negligible normalized variance and distinct macroscopic cells have limiting covariance zero by summability. In inversion for the global count at frequency $u/n$, a fixed characteristic test of X adds a bounded shift to u on each square. A checkerboard reservoir inside one square gives the same integrable Gaussian envelope outside a bounded interval, with the same negligible unsafe event. Conditioning the limiting independent Gaussians on their sum gives the stated projection. Also M is tight: the difference $X-M$ is a normalized sum of bounded local centered interior errors. In the same-orientation product phases these have bounded normalized second moments by support mixing and zero means by layer exchange followed by complement. Splitting into strips and using the regional transfer of Section 23.3 gives the same bound in the material.

### 28.2 The channel left by the exterior

Let U be the subspace of vectors summing to zero within each J-square, H its orthogonal projection, and write $Y=HX$, $W=(I-H)X$. W is equivalent to the coarse totals. Given E and W, Y has asymptotically Gaussian noise about $B=HM$ with covariance $v_b H/K^2$. The precise meaning needed here is approximation in total variation after uniform spreading over lattice cells, not just weak convergence.

Use integer coordinates consisting of all but one coarse total and all but one fine total per coarse square, divided by n. These freely parameterize the global constraint lattice. Spread each coordinate by independent uniform noise on $[0,1/n)$ so rounding recovers it. For the conditional law at fixed coarse totals use only the fine free coordinates. The conditional approximation holds in expected total variation in these coordinates with the Gaussian mapped back by the corresponding affine map at the observed coarse totals.

Indeed before constraining, each fine total is a sum of order $n^2$ independent bounded integer counts plus a known shift. At fixed b the probabilities of zero and one for each interior count are bounded below uniformly in the exterior. Fourier inversion after rescaling has modulus bounded by $\exp(-c_{b,K}u^2)$ on $|u|\le\pi n$ by these two atoms. Taylor expansion at each fixed u has centered log remainder $O_{b,K}(|u|^3/n)$. Thus n times each lattice probability differs uniformly from the Gaussian density at its lattice point by a quantity tending to zero in probability, using the variance convergence above. The same holds for each coarse sum and for the global sum. Divide products of fine probabilities by the product of coarse probabilities to impose W, or by the global probability to impose just conservation. On bounded sets of M and observed coarse totals the scaled denominators are bounded below with high probability. On compact sets of free coordinates the resulting step densities converge uniformly to the corresponding conditional Gaussian densities with those parameters. Gaussian tails uniformly small on bounded parameter sets and normalization give L1 convergence, then tightness removes the restrictions. This argument also applies to a group with one fine cell by dropping its deterministic coordinate.

Consequently any subsequential limit satisfies $Y=B+G$ where G is Gaussian of covariance $v_b H/K^2$ independent of $(B,W)$. Since X has the preceding Gaussian limit, division of characteristic functions gives B Gaussian of covariance $(\chi-v_b)H/K^2$ independent of W. For two independent conditional draws given E,W the limiting fine contrasts therefore have correlation

$$
\alpha_b=1-v_b/\chi
$$

in every orthonormal direction of U. This correlation controls nonlinear predictors as well.

To justify this last step for varying lattice tests, jointly spread the coarse coordinates once and the two sets of free fine coordinates independently. The joint law converges in total variation to the described Gaussian pair with common W. In detail, conditional on E first approximate the spread coarse law by its Gaussian given the global constraint, using the preceding inversion for coarse groups. Then use the two conditional fine approximations. Replacing the rounded coarse coordinates in their Gaussian means by the spread values costs $o(1)$ in L1 by translation continuity. This gives a Gaussian mixture in free coordinates with fixed nonsingular noise covariance and means affine in M. Along any weakly convergent subsequence of M the mixture densities converge pointwise by bounded continuity, hence in L1 by normalization. The weak identification above fixes the limit uniquely. Zero-dimensional factors may simply be omitted. The same conclusion holds with two independent fine draws given W alone: the single-copy joint law converges in total variation, and duplicating a conditional kernel costs at most a constant times the joint total variation error by disintegration and the triangle inequality. The spread coarse coordinate reveals its original lattice value exactly and its extra noise is independent.

For any test g of X bounded by D, the difference of these two replica product expectations is $\|(P-T_J)g\|^2$. Use the same rounded test in the two Gaussian limits. Given W, expand in orthonormal Hermite polynomials of the standardized contrasts. Each positive total degree d contributes its squared coefficient times $\alpha_b^d$ to the difference, by the Gaussian exponential generating function. Therefore

$$
\limsup_n\sup_{|g|\le D}\|(P-T_J)g\|^2\le D^2\alpha_b .
$$

The supremum here is over functions of the fine totals only. The right side is independent of both resolutions. In particular the bound does not pay once per patch.

### 28.3 Consequence and remaining alternatives

Pair a bounded fine test with $(T_K-T_J)R$. The part from $(I-P)R$ costs at most $DC_{A,b}/J$. The other part costs asymptotically at most $2D\sqrt{\alpha_b}$ by Section 28.2 and contraction. Choose the test to be the radial clipping of $(T_K-T_J)R$ at D. The fourth moment bound of Section 26 and Jensen give

$$
\limsup_n\sup_t\|(T_K-T_J)R\|^2
\le C_A/D^2 + DC_{A,b}/J+2D\sqrt{\alpha_b}.
$$

Choose D large, then b large, then J large. This proves Section 28's assertion. It also holds on a sufficiently slow growing diagonal of fine resolutions by finite exhaustion. It does not give a uniform local limit theorem when the number of cells grows arbitrarily with n.

Finally at fixed J dividing K the exact decomposition for the full residual is

$$
\|R\|^2=\|T_JR\|^2+\|(P-T_J)R\|^2+\|(I-P)R\|^2 .
$$

The middle term is a test of the exterior **together with** the coarse totals. The bound for g above does not apply to R itself. Thus prediction visible in progressively finer totals in the iterated limit must already be detectable at some fixed macroscopic resolution if it persists. A separate possibility is prediction requiring the exterior even given the totals. Neither possibility is excluded here. Orthogonality to the linear wave alone does not eliminate nonlinear functions of that wave.
