# CSM-G2-WP58 — microscopic defect currents force a fast transport correction

Internal analytical candidate, not independent certification. WP57 research #4188 and public #4190 merged at 5d8a2ab87938df6f24d12c62901fb3260cf49266 and e235243e6d7b905e0069866bd28bbe3f35a534d5; live heading and figure verified capture 7d480a6856f24079bd05c28585e7ae34. Protected starting revision e5efa34bd42433360fdc189e72676d81ae6dd8ff. The Steward authorized the direct physical current-replacement investigation, not further abstract closure development. We prove that a nonzero part of the eliminated-current influence is necessarily at diverging diffusive rates in the actual growing interacting bilayer. This proves a strict renormalization contribution but does not settle whether additional finite-rate memory survives.

## 1. Physical variables and admissible projection

Use the conservative periodic square bilayer of WP53–57, even side n, m=n^2, 2m physical bits with total count m, fixed finite aligned bond weight A=exp(2 beta)>=1024. Each intralayer nearest-neighbor edge and rung has its own rate-one heat-bath clock. Write H=-G for the positive microscopic generator, L=n^2 H, and q_i=x_i+y_i-1 for centered cell count. For the first axial cosine use

$$
b_{r,c}=\frac{\sqrt2}{n}\cos(2\pi c/n),
\quad F=\sum_i b_iq_i,\quad
\chi_n=\mathbb E_\pi F^2,\quad Z=F/\sqrt{\chi_n}.
$$

WP53 and WP57 give 0<v<=chi_n<=U<infty, uniformly in sufficiently large n in this band, with v,U depending only on the fixed A. The prior source uses a very conservative explicit temperature range; no claim near criticality follows. Define a=<Z,LZ>. The physical Dirichlet gradient bound gives a<=20/chi_n, using 2 pi^2<20. Equilibrium is reversible, and layer exchange reverses the phase while leaving the entire density path unchanged. Thus the density covariance conclusions apply conditional on either initial fair phase sign as in WP53.

The retained space may contain any fixed finite low Fourier band containing the first cosine and sine, as well as the constant and the odd collective phase function. Here this is a LINEAR observable space, not the algebra of every nonlinear function of these modes. By translation invariance, LZ has zero inner product with all other wavevectors; reflection c->-c makes it orthogonal to the first sine. Layer exchange makes it orthogonal to the phase function. Consequently the orthogonal current residual is exactly

$$
R=QLZ=LZ-aZ,\qquad B=QLQ|_Q,
$$

whether we retain only Z or the full specified linear band (and phase). For a fixed band this applies once n is sufficiently large to distinguish all its Fourier labels. The finite chain is irreducible; remove the constant from the Hilbert space for inverse-energy expressions. The same moment argument below is valid in the full band's compressed complement, not only the scalar one. Its diagonal weighted memory mass at Z is eta_n(d lambda)=lambda^-1 <R,E_B(d lambda)R>, with eta_n total <=a by WP54–56.

## 2. Exact local current mechanism: reflected L defects

Let j_ij=c_ij(eta)(eta_i-eta_j) on oriented intralayer bonds, with c_ij=0 for equal bits and otherwise the heat-bath probability of swapping. For active swaps let d be the change in number of aligned intralayer bonds; c=A^d/(1+A^d). On a 6 by 6 upper-layer square with local coordinates 0,...,5 choose the two patterns

- X: occupied sites (2,2),(2,3),(3,2); all other sites zero.
- X': occupied sites (2,2),(2,3),(3,3); all other sites zero.

Each has three particles and the same energy: its boundary with the surrounding zero bits consists of eight disagreeing bonds. The block boundaries are identical. The lower layer is untouched. Define p_2=1/(1+A^2), p_4=1/(1+A^4). Sum horizontal oriented currents over rows at each of the three edge columns (1,2,3). Exact bond evaluation gives the vectors

$$
J_X=(-p_4-p_2,\tfrac12,p_2),\quad
J_{X'}=(-p_2,-\tfrac12,p_4+p_2).
$$

For example the bond to the left of (2,2) in X has aligned-count change -4; the bond to the right of (2,3) has change -2. The isolated row-three right/left pair has change zero on its central edge. The common bond of a swap does not change its alignment; the six other adjacent bonds give the stated increments. Reflection reverses the total horizontal current. Their difference is

$$
\Delta J=(-p_4,1,-p_4),\qquad
\sum_c\Delta J_c=1-2p_4=\frac{A^4-1}{A^4+1}.
$$

At A=1 the total difference vanishes. At A>1 it is nonzero: the microscopic total horizontal current is not a telescoping spatial gradient identity on configurations. This is not an assertion that the non-gradient current has no generator corrector.

For a block translated by column s, write d_j=b_{r,j}-b_{r,j+1}, independent of row. The exact continuity equation HF=sum of weight differences times the oriented currents involves horizontal bonds only. Rungs cancel and vertical weight differences vanish. The difference of HF on these two patterns, with all other bits fixed, is EXACTLY

$$
d_{s+2}-p_4(d_{s+1}+d_{s+3})
=(1-2p_4\cos(2\pi/n))d_{s+2}.
$$

The second equality uses the discrete Fourier recurrence. There are no hidden boundary terms: a changed current must have an endpoint or neighboring spin in the changed motif, and the two-cell empty halo makes every such active horizontal bond one of the enumerated bonds. The formula does not assume the exterior is empty.

## 3. Repeat the motif comparison at positive spatial density

Pack 6 by 6 upper-layer blocks at row and column starts that are multiples of 10 from 0 through 10(floor(n/10)-1). Retain the columns with n/8<=s<=n/4. For n>=160 the number of selected blocks is at least n^2/3200: there are at least n/20 rows and n/160 selected columns. Four unused cells separate neighboring blocks, including across the periodic wrap. A horizontal current depends on its two endpoints and their nearest neighbors, a set of graph diameter at most three; thus each summand can depend on at most one selected block.

For selected columns s, the angle 2 pi (s+2.5)/n is between pi/4 and 2 pi/3, so its sine is at least 1/2. The Fourier difference is

$$
d_{s+2}=\frac{2\sqrt2}{n}\sin(\pi/n)\sin(2\pi(s+2.5)/n).
$$

Using n sin(pi/n)>=2, n^2 d_{s+2}>=2. Since A>=2, 1-2p_4 cos(2 pi/n)>=1/2. Hence the difference of LZ on each selected block between X and X' has absolute value at least 1/sqrt(chi_n).

Now condition on every bit outside these upper blocks and on a tag in each block: if its pattern is X or X', record only that fact; otherwise record its entire pattern. Given this information the unresolved blocks have independent FAIR alternatives X and X'. Both choices have exactly the same count and Gibbs weight including boundary bonds. Every combination is admissible under the canonical constraint, so that global constraint introduces no coupling on these fibers. The current sum is additive in the remaining choices because its local support cannot meet two blocks. The variance on each ambiguous block is one quarter of the squared difference of LZ. Taking expectation and using the law of total variance gives

$$
\mathbb E_\pi (LZ)^2
\ge \frac{p_n n^2}{6400\chi_n},
$$

where p_n is the probability of the exact upper-layer block pattern X; translation invariance and the equal-weight switch give Pr(X or X')=2p_n. This argument is about the actual canonical equilibrium and physical generator, not independent approximated defect trajectories.

A uniform lower bound on p_n follows from finite energy alone. Under a transposition of any two physical bits the weight ratio is in [A^-8,A^8], since at most eight interaction bonds can change alignment. Conditional on at most 35 previously specified bits, the remaining count of either bit value is at least m-35. Exchange comparison of any two still unspecified sites then gives the conditional probability of either prescribed bit at one site at least 1/(4A^8) for m>=72. Explicitly, sum the individual transposition comparisons over all unspecified sites and use the exact remaining count. Successively specifying the 36 bits proves

$$
p_n\ge p_*=(4A^8)^{-36}.
$$

This is extremely pessimistic, but independent of n. In the intersection with WP51's inherited pure-phase local convergence regime there is a stronger asymptotic option. In the pure minus upper layer each zero bit has probability at least 1/2; ferromagnetic association gives probability at least 2^-36 of the entire block being zero. The DLR conditional weight ratio of X to the all-zero block is exactly A^-8, for every exterior (only eight interior bonds change). Thus the pure minus pattern probability is at least 2^-36 A^-8. The limiting fair phase mixture assigns at least half that probability, so for sufficiently large n one may use p_*=2^-38 A^-8. The onset size of this improvement is NOT explicit; the finite-energy bound above needs no local convergence hypothesis or association estimate. All results below hold with either stated valid p_*.

Put c_*=p_*/6400 and a_*=20. Since ||R||^2=||LZ||^2-a^2, for n>=160 and n^2 c_* v>=2 a_*^2 (also n large enough for the chosen Fourier band),

$$
\|R\|^2\ge u_* n^2/\chi_n,\qquad u_*=c_*/2>0.
$$

The local defect mechanism has therefore produced a scale-uniform lower coefficient for the current residual's quadratic growth. The conclusion is much stronger than the finite non-lumpability example of WP56, whose probability estimate deteriorated with n.

## 4. Physical locality bounds the next spectral moment

A single physical swap changes at most two bits. A changed bit can affect at most ten horizontal currents in its own layer: their endpoints must meet the site or one of its four nearest neighbors, with at most two horizontal edges per such endpoint. Each current changes by at most two. Since n^2 |d_j|<=2 sqrt(2) pi<9, every physical swap, including a rung, changes LZ by at most 360/sqrt(chi_n).

The full microscopic Dirichlet form has 5m physical bonds and rates at most one. Using its jump-square identity for LZ and scaling by n^2 gives

$$
\langle LZ,L(LZ)\rangle\le C_* n^4/\chi_n,
\qquad C_*=324000.
$$

The rungs must be included here even though their immediate action on density is zero. Subtraction of the retained component cannot increase this moment:

$$
\langle R,BR\rangle
=\langle LZ,L(LZ)\rangle-2a\|LZ\|^2+a^3
\le C_*n^4/\chi_n.
$$

The last inequality uses ||LZ||^2>=a^2. Also spectral Cauchy-Schwarz gives ||R||^2<=||LZ||^2<=sqrt(a <LZ,L(LZ)>)<=C_* n^2/chi_n. The last coarse numerical bound uses C_*>=a_*. No independent equilibrium clustering of the current is assumed.

## 5. Nonzero fast inverse-energy mass: coefficient renormalization is unavoidable

Write eta_n for the scalar diagonal inverse-energy spectral measure in Section 1, formed with the compressed generator after the chosen full linear density band is retained. Its total mass is at most a<=a_*/chi_n; its first and second moments are ||R||^2 and <R,BR>. Sections 3–4 give

$$
\int\lambda\,\eta_n(d\lambda)\ge u_*n^2/\chi_n,\qquad
\int\lambda^2\,\eta_n(d\lambda)\le C_*n^4/\chi_n.
$$

Set theta=u_*/(2a_*)>0. Rates below theta n^2 contribute at most u_* n^2/(2 chi_n) to the first moment. By Cauchy-Schwarz on the remaining spectrum,

$$
\boxed{\eta_n([\theta n^2,\infty))
\ge \frac{u_*^2}{4C_*\chi_n}
\ge\delta_*:=\frac{u_*^2}{4C_* U}>0.}
$$

This is a uniform lower bound on inverse-energy weighted current mass at diffusive rates diverging at least quadratically. In particular it is at least the fixed fraction u_*^2/(4 C_* a_*) of a, since a<=a_*/chi_n. At every fixed real z>0 the scalar diagonal memory transform receives at least

$$
\frac{u_*^2}{4C_*\chi_n}
\frac{\theta n^2}{z+\theta n^2}
$$

from this fast spectrum alone. Thus the bare rate cannot be the limiting corrected rate if their limits exist. In every compactified spectral subsequence as in WP55, eta({infty})>=delta_*: for any fixed cutoff M, the closed compactified interval [M,infty] contains the moving high-rate window for all sufficiently large n, and weak convergence gives the bound on its limiting mass; then increase M. This contribution subtracts a positive constant from the limiting bare rate. A genuine physical coefficient correction survives reduction. Neither convergence of the corrected rate nor disappearance of finite-positive-rate mass is proved.

With the full linear band, the same bound is on the specified diagonal of the positive matrix measure; its trace is at least as large. Translation/reflection symmetries make the first cosine's transport separate from the other fixed Fourier labels in the linear compressed dynamics. This does not prove autonomous evolution of the whole nonlinear density algebra.

## 6. Construct an explicit small-norm current corrector

The direct WP55 constructive route is to approximate h_n(z)=-(B+z)^-1 R with a small-norm correction whose residual is controlled in inverse energy. The physical witness above already yields a nontrivial trial corrector

$$
g_n=-\frac{u_*}{2C_*}\frac{R}{n^2}.
$$

This is a spatial sum of local microscopic bond currents plus a known retained Fourier subtraction, with coefficient of each local current of order n^-2; it is not an uncomputed inverse of the macroscopic generator. Put t_*=u_*/(2C_*). From Section 4,

$$
\|g_n\|^2\le \frac{t_*^2 C_*}{v n^2}.
$$

The exact variational gain over the bare energy at positive parameter z is -2<R,g_n>-<g_n,(B+z)g_n>. Using Sections 3–4 it is bounded below by

$$
\frac{1}{\chi_n}
[2t_*u_*-t_*^2 C_*(1+z/n^2)]
\ge \frac{u_*^2}{2 C_*\chi_n},
\qquad n^2\ge z.
$$

The same result follows by evaluating the variational functional in WP54; a candidate yields a lower bound on the memory transform and an upper bound on the corrected decay coefficient. The important point is that ||g_n|| tends to zero while its energy gain does NOT vanish. A small correction in physical observable norm can change a transport coefficient by an order independent of system size.

This does NOT prove ||h_n(z)|| tends to zero. To do that, the residual r_n=R+(B+z)g_n must be small in the inverse-energy sense <r_n,(B+z)^-1 r_n>->0 (or find a better trial sequence). The variational error is exactly this residual form. A fixed local trial may capture only part of the fast correction, and the remaining error may contain fast or finite-rate weight. No estimate of this residual's limiting value is claimed.

## 7. Exact local checks and physical significance

The local motif calculation uses exact rational heat-bath rates. For illustration, the net current separation is 0 at A=1, 15/17 at A=2, 255/257 at A=4, 65535/65537 at A=16, and (2^40-1)/(2^40+1) at A=1024. These are instantaneous current differences between exact configurations, not average material currents. The theorem of uniform fast mass uses the certified static regime A>=1024; the smaller A values are local arithmetic checks only.

The regression suite verifies the column-resolved current formula and weighted Fourier recurrence algebra, block packing, susceptibility-scaled constants, spectral tail moment inequalities, exact quadratic trial gain and invalid contracts. The spectral fixtures test the inequality independently of the bilayer; they do not simulate its spectrum. The explicit constants and onset size are extremely conservative, and no practically sized correction or measured effective diffusion coefficient is claimed. The stronger pure-phase probability bound is optional and requires the inherited WP51 regime and a sufficiently large n without explicit threshold.

We have established a physical instance of WP55's fast-rate alternative in the interacting growing bilayer, while retaining the relevant linear density band. It is not merely a general criterion: the L-defect current, its independent conditional switches and locality moment bounds force nonzero fast inverse-energy mass. The construction also supplies a vanishing-norm trial correction with nonvanishing energy gain. The remaining decisive current-replacement problem is to control the unresolved inverse-energy residual after improving the local current corrector (or find a coupled finite-rate witness). Neither the fast contribution nor the omitted sine obstruction of WP57 decides that alternative. Limiting susceptibility, complete effective coefficient and stochastic/predictive density-algebra closure remain open. No originality claim or independent certification; source-semantic and non-author specialist review required.


## 8. WP58 continuation: microscopic time-integrated current replacement

Internal analytical candidate; exact starting protected revision 364c46ea20ff0eca1319b98a84c05e69da71475e. This is the same physical current-replacement investigation, not a new work package. Keep the complete physical heat-bath generator including rungs and the same fixed retained linear Fourier band. Set $a_0=20/v$. We construct a quasi-local, vanishing-norm corrector which exhausts the current contribution above an explicit mesoscopic cutoff. We do not assert that the remaining spectrum is negligible.

### Physical corrector and exact compressed comparison

For a microscopic time window $T>0$, put $\tau=T/n^2$ and define

$$
g(T)=-Q\int_0^T e^{-tH}HZ\,dt=Qe^{-\tau L}Z.
$$

The continuity identity in Section 2 expresses this as the negative time integral of actual horizontal bond currents evolved by the full microscopic generator. The rung exchanges affect their evolution. This is a forward physical evolution, not an inverse of the macroscopic compressed operator. In the first-cosine symmetry sector the retained projection is scalar: $Pe^{-sL}Z=c(s)Z$, where $c(s)=\langle Z,e^{-sL}Z\rangle$. The other retained Fourier modes, sine and odd phase remain orthogonal by the WP58 symmetries. Positivity and the first moment give $0\le 1-c(s)\le as$, with $a\le a_0$.

In diffusive time the projected evolution equation yields exactly

$$
g(T)=-\int_0^\tau e^{-(\tau-s)B}R\,c(s)\,ds.
$$

Compare with the compressed time integral

$$
g^0=-\frac{1-e^{-\tau B}}{B}R.
$$

Let $\eta_n(d\lambda)=\lambda^{-1}\langle R,E_B(d\lambda)R\rangle$ as above, of mass at most $a$. The nonnegative multiplier of $-R$ in $g(T)$ is bounded pointwise by $(1-e^{-\tau\lambda})/\lambda$. The multiplier for $g(T)-g^0$ is nonnegative and at most $a\tau$ times that same function. Since $(1-e^{-x})^2\le\min(1,x)$ for $x\ge0$, these inequalities imply

$$
\|g(T)\|^2,\ \|g^0\|^2\le a\tau,\qquad
\|(B+z)^{1/2}(g(T)-g^0)\|\le a\tau\sqrt{a(1+z\tau)}.
$$

Define the unresolved current $r(T)=R+(B+z)g(T)$, with $z>0$ fixed. For the compressed trial, $R+(B+z)g^0=e^{-\tau B}R+zg^0$. Thus the reverse triangle inequality gives the following quantitative estimate directly for the physical trial:

$$
\left|\sqrt{\langle r(T),(B+z)^{-1}r(T)\rangle}
-\sqrt{\int e^{-2\tau\lambda}\frac{\lambda}{\lambda+z}\eta_n(d\lambda)}\right|
\le \sqrt{za\tau}+a\tau\sqrt{a(1+z\tau)}.
$$

No spectral gap or approximation of the equilibrium material by independent defects is used. In particular, take $T_n=\sqrt n$, $\tau_n=n^{-3/2}$, and $\Lambda_n=n^{3/2}\log n$. The correction has squared norm at most $a_0 n^{-3/2}$. The integral on the right is at most

$$
\int_{(0,\Lambda_n)}\frac{\lambda}{\lambda+z}\eta_n(d\lambda)+a_0/n^2.
$$

For the original WP58 fast window $[\theta n^2,\infty)$ the contribution to that integral is at most $a_0 e^{-2\theta\sqrt n}$. Hence the trial captures all the originally certified fast current mass in the inverse-energy variational sense, not just the positive fraction captured by the original one-step trial. It also exhausts the inverse-energy residual above $\Lambda_n$. This latter assertion follows in norm from the displayed comparison, which holds equally after an orthogonal spectral projection of the residual. Rates diverging more slowly than $\Lambda_n$ are not excluded.

### Physical locality of the corrector

The heat bath can be realized by independent rate-one Poisson clocks on the physical edges, each with independent uniform update marks. An update reads the endpoints and the interaction neighbors of the endpoints, at most ten physical sites, and changes only its endpoints. All supports have bounded diameter (at most three in the physical bilayer graph including rungs). A horizontal current is a bounded function of the same kind of support. For each such current, truncate its forward evolution to the ball of radius $\ell_n=\lceil n^{3/4}\rceil$ about its support, retaining clocks whose entire read support lies in the ball and fixing the exterior. Use the same clocks and marks for the full and restricted process.

A disagreement in the observed current by time $T_n$ requires a backward time-ordered chain of overlapping clock supports from the observation to the boundary. Such a chain has length at least $\lfloor\ell_n/3\rfloor$; the number of choices of the next edge is bounded by a constant $D$ independent of $n$ (for example $D=1000$ suffices from degree at most five and read support size at most ten). For a fixed chain of $k$ edges, even with repeated edges, the expected number of ordered distinct clock events in a time interval of length $T_n$ is $T_n^k/k!$ by the Poisson factorial moment formula. The union bound is consequently at most

$$
10\sum_{k\ge\lfloor\ell_n/3\rfloor}\frac{(DT_n)^k}{k!}.
$$

This is exponentially small in $\ell_n$ for sufficiently large $n$, because $\ell_n/T_n$ tends to infinity. The same estimate holds uniformly in the initial canonical configuration and for every time up to $T_n$. Truncation changes each expected current by at most twice this probability, since currents lie in $[-1,1]$.

Use these truncated expectations in the continuity-current integral, with the same Fourier differences and projection $Q$, to define $\widetilde g_n$. There are $2n^2$ horizontal physical bonds and $n^2|b_i-b_j|\le9$; hence the unprojected difference is bounded in supremum norm by $36T_n/\sqrt v$ times the displayed probability bound. Projection contracts equilibrium norm. Each bond contribution to $H$ has operator norm at most two (indeed it is a conditional heat-bath projection complement), so $\|B\|\le\|L\|\le10n^4$. Multiplication by $(B+z)^{1/2}$ still leaves an error tending to zero. Consequently

$$
\|(B+z)^{1/2}(\widetilde g_n-g(T_n))\|\longrightarrow0.
$$

The localized corrector is thus an explicit sum of physically evolved local currents, with submacroscopic support radius and a known finite retained projection subtraction. It preserves the same residual estimate up to an error tending to zero. This is a constructive analytical localization, not a claim of efficient exact enumeration of these growing balls.

### The remaining material question

For any fixed $0<\epsilon<M<\infty$, the spectral integral in the estimate retains asymptotically all its weight on $[\epsilon,M]$ since $\tau_n\to0$. A positive lower bound on the inverse-energy mass in such a window therefore obstructs this vanishing-norm current replacement. More generally any sequence of test observables $f_n\in Q$ satisfying $\|f_n\|=1$, $\sup_n\langle f_n,Bf_n\rangle<\infty$, and $|\langle f_n,r(T_n)\rangle|\ge c>0$ gives a nonvanishing residual by energy Cauchy-Schwarz. To show a finite-positive-rate spectral channel rather than only an obstruction to the particular trial, one must in addition control the current's coupling on a bounded spectral interval away from zero. A witness supported in such an interval suffices. No such witness has yet been established in the physical first-cosine sector.

The remaining upper bound is a physical intermediate/slow current replacement estimate: control the weighted mass below $\Lambda_n$ (including any finite-rate component), or use further physical correctors to remove the mesoscopic contribution and isolate bounded-rate mass. It is not justified to infer a finite-rate channel simply from failure of this particular upper bound. The original fast renormalization theorem is preserved, and the full residual convergence, effective diffusivity and nonlinear density closure remain unproved. No external certification or novelty claim.


## 9. WP58 continuation: physical local conservation rigidity and cell correctors

Internal analytical candidate, based on protected revision d4a8a2266ba428c3050301180fe6c7e417b92182, with Section 8 admitted via PR #4201. Work remains on current replacement, not a new work package. Fix the microscopic support independently of $n$ throughout the following argument. We exclude a whole class of possible finite-rate witnesses and derive a local equilibrium cell problem for the physical corrector. The exclusion concerns Rayleigh energy of the additive observable itself, not its spectral projection onto a collective low-rate mode.

### Canonical static bound for general local Fourier sums

Use complex first axial Fourier weights, $k=2\pi/n$, and define

$$
T_k\phi=\frac1n\sum_{u\in\mathbb Z_n^2} e^{iku_c}\phi(\tau_u\eta).
$$

Here $\phi$ is any cylinder function on a fixed finite set of physical bits, and the translation convention places its support at $u$. Work in the corresponding complex translation sector, with conjugate-first inner product. The retained direction is $Z_k=T_k q/\sqrt{\chi_n}$; the other Fourier labels, constant and collective phase have different translation characters. For sufficiently large $n$, cosine and sine have equal susceptibility and zero cross covariance, so this is the unit-normalized complex version of Section 1. Reflection identifies the two real diagonal current problems.

For each fixed support there is a uniform constant $C$ such that

$$
\mathbb E_\pi |T_k\phi|^2\le C n\|\phi\|_\infty^2.
$$

To prove it, first use the unconditioned product of the two transformed periodic Ising layers. WP57 Sections 2–4 give an exponentially small probability of a long contour in either layer. Conditional on both short gases and the two global orientation signs, translation invariance makes the mean of the Fourier sum zero. WP57's two-copy covariance estimate also applies to functions depending on both layers: condition on the second layer, apply the one-layer bound to the first conditional covariance, and apply the second-layer bound to the covariance of the first-layer conditional means. Both terms are bounded by a support-dependent constant times the same geometric distance envelope, uniformly in the fixed signs. For complex functions split real and imaginary parts or use the conjugate covariance bound. Summing the covariance row over translations therefore gives an unconditioned second moment bounded independently of $n$ on the short event. The long-event contribution is at most $n^2\|\phi\|_\infty^2$ times the exponentially small probability. Finally the exact canonical law conditions the two independent layers on equal transformed count; WP57 Section 5 gives collision probability bounded below by a constant times $1/n$. Dividing the unconditioned second moment by that probability proves the displayed bound. This is a deliberately weaker bound than a canonical mixing theorem, which is not needed here.

### Local conservation rigidity, including rung exchange

Expand cylinder functions in square-free monomials of occupation bits, with a layer label on each site. In a Fourier sum, translation of a monomial changes its coefficient only by a unit-modulus phase. Choose one representative of each nonempty translation orbit of monomials in the fixed support. Discard constants (the Fourier sum vanishes), and discard the total singleton density direction, which $Q$ annihilates. Use the difference of upper and lower singleton monomials and all degree at least two orbit representatives as a basis of a finite-dimensional coefficient space $W$. Enlarge the support to include both singletons if necessary. This represents the whole projected fixed-support additive space without imposing any a priori bound on its coefficients.

For a physical bond $e$ at the origin, let $\eta^e$ denote the swap of its two endpoint bits, and set

$$
D_{k,e}\phi=\sum_u e^{iku_c}[\phi(\tau_u\eta^e)-\phi(\tau_u\eta)].
$$

Only finitely many terms are nonzero, on a fixed enlarged set of sites. There are five bond types: two axial directions in each layer and the rung. At $k=0$, the joint map $D_0$ over these five types is injective on $W$. Indeed if all local derivatives vanish identically, the unweighted translation sum of the polynomial on any sufficiently large torus is invariant under every adjacent physical transposition. Such transpositions generate all permutations of its physical bits, including across layers because rungs are present. Thus the polynomial is a function only of total count on the entire Boolean cube. Uniqueness of the multilinear expansion implies that coefficients of monomials of each degree are equal under arbitrary permutations. For every fixed degree at least two occurring in the polynomial, choose a subset of that size with two arbitrarily distant sites: its coefficient is zero because the original support is bounded. Hence the coefficient of every monomial of that degree is zero. On a sufficiently large torus distinct translation orbits of the bounded shapes remain distinct; the coefficient for a representative equals its orbit coefficient (or a common positive multiplicity). So every degree at least two coefficient in $W$ vanishes. The degree-one coefficients in the two layers must be equal by the rung transposition, whereas $W$ has only their difference. This proves injectivity.

The proof uses the whole Boolean cube only to classify polynomial identities, not as the physical equilibrium ensemble. The identities are tested by local patterns, all of which have positive probability bounded uniformly below in the actual half-filled canonical ensemble: the finite-energy transposition argument of Section 3 gives at least $(4A^8)^{-K}$ for each prescribed pattern on a fixed set of $K$ bits, when $n^2$ is sufficiently large relative to $K$. For an active bond the rate is at least $1/(1+A^8)$; inactive swaps have zero difference. Finite-dimensional injectivity therefore gives, for a fixed coefficient norm on $W$ and a constant $d>0$ independent of $n$,

$$
\frac12\sum_e \mathbb E_\pi c_e |D_{0,e}\phi|^2\ge d\|\phi\|_W^2.
$$

In particular this bound uses all five physical bond types. It would be false on the stated quotient with rungs omitted because each layer would have its own conserved singleton count.

### Quantitative exclusion of fixed-range additive slow witnesses

Write $f=QT_k\phi=T_k\phi-\gamma Z_k$, with $\gamma=\langle Z_k,T_k\phi\rangle$. The preceding static bound and equivalence of norms in the fixed coefficient space give $|\gamma|\le C\sqrt n\|\phi\|_W$. Put

$$
D^Q_{k,e}\phi=D_{k,e}\phi-\gamma D_{k,e}q/\sqrt{\chi_n}.
$$

The zero-wavevector difference of the density is exactly zero for every bond. For horizontal bonds $|D_{k,e}q|\le |1-e^{ik}|$, and the vertical and rung differences are zero. Also $D_{k,e}\phi-D_{0,e}\phi$ is bounded pointwise by $C |k|\|\phi\|_W$, since only a fixed finite set of translated local summands contributes. Using the uniform susceptibility floor, the projected differences consequently satisfy

$$
\max_e\|D^Q_{k,e}\phi-D_{0,e}\phi\|_\infty
\le C n^{-1/2}\|\phi\|_W.
$$

The physical Dirichlet form and translation invariance give exactly

$$
\langle f,Bf\rangle=\frac{n^2}{2}\sum_e\mathbb E_\pi c_e|D^Q_{k,e}\phi|^2.
$$

The factor follows because each type has $n^2$ bonds, each jump of $T_k\phi$ has the factor $1/n$, and $L=n^2H$. The lower bound on $D_0$ survives the vanishing perturbation by the triangle inequality in the weighted jump norm. For all sufficiently large $n$,

$$
\langle f,Bf\rangle\ge c n^2\|\phi\|_W^2,\qquad
\|f\|^2\le C n\|\phi\|_W^2.
$$

Thus on the projected fixed-support additive subspace $V_{n,\ell}$,

$$
\boxed{\langle f,Bf\rangle\ge c_{A,\ell}n\|f\|^2.}
$$

The constants and onset may depend very badly on fixed support. The result holds even for coefficients depending on $n$, since both estimates are homogeneous in the full coefficient vector. It excludes normalized bounded-energy additive witnesses of any fixed microscopic support, including defect and energy Fourier sums, after the conserved mode is retained. It also excludes energy-norm approximation of a normalized bounded-energy witness by this subspace with a bounded energy error and vanishing norm error. It does not imply a spectral gap of $B$ on its whole space, nor that spectral projections of local observables onto bounded rates vanish. A slow spectral projection can be collective even when the observable from which it is projected has large Rayleigh energy.

### The physical local cell problem

This rigidity gives an improved, optimizable local corrector whose coefficients require only local equilibrium marginals. For $g=QT_k\phi/n$ set

$$
U_{n,e}=n D_{k,e}q/\sqrt{\chi_n}.
$$

The variational objective from WP54 is exactly

$$
\mathcal J_n(\phi,z)=\frac12\sum_e\mathbb E_\pi c_e |U_{n,e}+D^Q_{k,e}\phi|^2+z\|g\|^2.
$$

Instead of solving the macroscopic inverse, compute the minimizer on $W$ of the finite local quadratic

$$
J_{n,\ell}(\phi)=\frac12\sum_e\mathbb E_\pi c_e |U_{n,e}+D_{0,e}\phi|^2.
$$

Every matrix entry is a local pattern probability times explicitly known heat-bath rates and swap derivatives. The susceptibility is the previously retained normalization. This is the actual bilayer cell problem, with the rung rows included despite $U_{n,e}=0$ on rungs. Strict convexity follows from the uniform lower bound on $D_0$. The forcing is bounded by the susceptibility floor and $n|1-e^{ik}|\le2\pi$. Both the local minimizer and the minimizer of $\mathcal J_n$ are bounded in $W$ by comparing to the zero trial and using the lower jump bounds. On this bounded coefficient set the two objectives differ uniformly by $O(n^{-1/2})$ for fixed $z>0$, using the projected-difference estimate and $z\|g\|^2=O(n^{-1})$. Hence the explicit local minimizer produces a vanishing-norm physical corrector, with squared norm $O(n^{-1})$, whose variational error relative to the *best correction in this fixed-support subspace* tends to zero. The exact Galerkin minimizer has residual orthogonal to the subspace in the ordinary Hilbert inner product; the local minimizer has the same variational gain up to $o(1)$.

There is also a physical lower bound on the local objective, distinct from rigidity. For a horizontal upper bond prescribe a finite pattern with one isolated occupied endpoint and all other sites in the swap derivative support and rate neighborhood empty. Every unweighted translated polynomial has the same sum before and after moving this isolated particle by one cell in that pattern: degree at least two monomial differences vanish, and the upper singleton count is unchanged. Thus $D_{0,e}\phi=0$ on this event for every $\phi$. The heat-bath active rate there is $1/2$ (the aligned bond count is unchanged). Since $n|1-e^{ik}|\ge4$ and $\chi_n\le U$, this single pattern gives

$$
\inf_{\phi\in W}J_{n,\ell}(\phi)\ge 4p_{A,\ell}/U>0,
$$

where $p_{A,\ell}$ is its uniform finite-energy lower probability. This is a physical isolated-defect transport contribution which no fixed-range cell correction can cancel. It is not uniform in support size and does not prove positive full limiting diffusivity.

### Remaining obligation

The fixed-range cell problem is a concrete means of improving trial correctors, not a proof of density closure. The optimized energies form nested upper bounds when the exact projected local spaces increase, and the original local current trial is contained once support includes its bond neighborhoods (after its retained subtraction). What remains is to show uniform approximation of the true inverse-energy minimizer by these local cell correctors as support grows, or produce a bounded-rate collective witness beyond the additive rigidity class. The constants above are not uniform in support, and no interchange of growing support and thermodynamic limit is justified. In particular failure of a fixed-range cell fit is not evidence of finite-rate memory. No independent specialist certification, susceptibility limit, or full residual convergence is asserted.



### Exact finite canonical chirality cell calculation

As a concrete first cell fit, take the reflection-odd, particle-hole-odd translation sum in one physical layer

$$
\Phi(\eta)=\sum_{r,c}\sum_{d\in\{-1,1\}}
\eta_{r,c}\eta_{r,c+1}(\eta_{r+d,c}-\eta_{r+d,c+1}).
$$

Use the sum of this observable over the two physical layers, with scalar coefficient $t$. Complementing all bits negates this translation sum: the linear and quadratic terms in the complement expansion cancel by translations and the paired row offsets. Consequently in the two transformed layers it is the difference of their respective chirality sums. This corrector is layer-even and has the relevant longitudinal current symmetry.

The density force in the cell problem is a common factor $n(1-e^{ik})/\sqrt{\chi_n}$ times the real horizontal occupation difference, and zero for other bonds. Remove that common factor and fit the scalar real coefficient. The exact per-cell objective on the canonical 4 by 4 bilayer is $j_0+2tc+t^2(M_{\rm intra}+M_{\rm rung})$. Its minimizer is $t=-c/(M_{\rm intra}+M_{\rm rung})$ and its gain is $c^2/(M_{\rm intra}+M_{\rm rung})$.

The oracle enumerates the 65536 configurations of one transformed layer, with integer weights and common rational rate denominator. For an intralayer representative horizontal and vertical edge the one-layer weight is multiplied by the total weight of the other layer at its count. The two intralayer copies cancel the Dirichlet factor one half. For the representative rung, group one-layer configurations by count, bit at the rung, and aligned bond increment of its flip. Store weight, weighted chirality change and weighted squared chirality change. The physical rung is active on equal transformed bits; the rate depends on the sum of their flip increments. The grouped squared difference of the chirality changes is evaluated exactly as in WP54. Translation invariance permits a single representative of each edge type. The partition is the exact count-collision weighted product partition. The rational output is not Monte Carlo data.

| Aligned weight A | Optimal t (approx.) | Relative reduction of the bare cell objective | Rung share of chirality energy |
| --- | ---: | ---: | ---: |
| 4 | -0.265930 | 1.28356e-4 | 32.3583% |
| 16 | -0.316561 | 1.79474e-9 | 35.6955% |
| 1024 | -0.319999 | 6.35275e-24 | 35.9999% |

At A=1 the exact cross term is zero, as required for the gradient exclusion process; at A=2 and A=1024 the exact gain is strictly positive. The gain at A=1024 is too small for subtraction of rounded floating-point energies, but the exact rational calculation resolves it. The isolated ordered 4 by 4 sample is not representative of the asymptotic defect population at fixed A. These are zero-wavevector finite cell objective fits, not finite-volume exact resolvent improvements or estimates of the limiting diffusion coefficient.

The first local replay found one inline mathematical delimiter spacing defect, repaired without changing mathematical content. Corrected ten-test replay, source gate and exact finite sweep capture e3c5af621f7a4ad1b3b0443282b64960. The symbolic rank fixture uses every monomial shape on a two-cell bilayer support: omitting rungs leaves two independent singleton count directions, adding rungs leaves exactly one; the isolated-particle derivatives vanish exactly. These fixtures check the local algebra, not independent certification of the general asymptotic argument.

