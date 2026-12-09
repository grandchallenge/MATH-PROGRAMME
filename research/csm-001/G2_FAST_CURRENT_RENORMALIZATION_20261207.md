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


## 10. WP58 continuation: canonical density fluctuation law and collective current decoupling

Internal analytical candidate at protected starting revision 64e8950c2f8b3f649160d73e7d4c0fc6743e0ae3, with Section 9 admitted via PR #4214. Remain in the actual physical current-replacement problem. We prove joint static Gaussian limits of standardized fixed nonzero density waves and use the microscopic jump form to exclude a new class of collective residual witnesses. This is not a dynamical CLT, a proof of a Gaussian process, or completeness of the local correctors.

### Exact canonical conditioning in Fourier space

Use the physical model and fixed $A\ge1024$ of Sections 1 and 9. Let $\mu_n$ be the unconditioned one-layer periodic transformed Ising law, $N=\sum_i u_i$ its up count, and let $Y_n$ be the vector of one-layer Fourier sums with any fixed finite set of orthonormal real nonzero sine/cosine weights. The wavevectors are fixed integers as $n$ grows, and the modes are distinct for sufficiently large $n$. Each weight is bounded in absolute value by $C/n$. Let $b_0=1/n$ be the normalized constant weight.

The canonical law of the two transformed layers is the product law conditioned on equal counts. The physical cell density vector is $F_n=Y_n^{(1)}-Y_n^{(2)}$. The collision probability is $c_n=\sum_j\mu_n(N=j)^2$; WP57 gives $nc_n\ge c_*>0$ (here $c_*$ denotes the collision lower constant, not the motif constant of Section 3). Define the one-layer characteristic function

$$
\varphi_n(t,\theta)=\mathbb E_{\mu_n}\exp(i tN+i\theta\cdot Y_n).
$$

The integer count indicator is exactly its Fourier integral on $[-\pi,\pi]$. Independence of the two layers before conditioning gives

$$
\mathbb E_{\pi_n}e^{i\theta\cdot F_n}
=\frac{\int_{-\pi}^{\pi}|\varphi_n(t,\theta)|^2dt}
{\int_{-\pi}^{\pi}|\varphi_n(t,0)|^2dt}.
$$

Both numerator and denominator use the actual one-layer Gibbs law, not independent sites. The squared modulus is crucial: the same real Fourier test is applied with opposite signs to the two transformed layers.

### Joint low-wavevector CLT in the short gas

Use precisely WP57 Sections 2–4: the probability of a long contour under $\mu_n$ is at most $3n^2 2^{-n}$; conditional on no long contour the law is the oriented short-gas spin field multiplied by an independent fair sign. In the oriented field let $p_n=\mathbb E u_i^o$, $X_i=u_i^o-p_n$, and $C_n(h)=\mathbb E X_0X_h$. The stated two-copy bound gives uniform exponential summability of $C_n(h)$ and its first distance moment on the torus. Define

$$
s_n=\sum_h C_n(h)=\mathrm{Var}\left(\frac{1}{n}\sum_i X_i\right).
$$

This is nonnegative and uniformly bounded. Along any subsequence on which $s_n\to s$, the covariance matrix of the centered constant weight and the fixed nonzero orthonormal Fourier weights tends to $sI$. Indeed for weights $b_j,b_l$ its entry is $\sum_h C_n(h)\sum_i b_j(i)b_l(i+h)$. The difference of the inner sum from $\delta_{jl}$ is bounded by $C\,\mathrm{dist}(0,h)/n$ using the fixed-wavevector translation difference in Euclidean norm; summability gives error $O(1/n)$.

Here is an explicit CLT argument, so that summable two-point correlations alone are not being assumed sufficient. For fixed real $u,\theta$, form the centered sum $S_n=\sum_i [u b_0(i)+\sum_j\theta_j b_j(i)]X_i$. Partition the torus into disjoint square interiors of side $\lfloor n^{1/3}\rfloor$, with intervening gaps of width $\lceil K\log n\rceil$ and a gap across the periodic seam. The omitted area fraction tends to zero, so the omitted sum has variance tending to zero by the uniform covariance row bound and the $C/n$ weights. For each interior, its centered sum is bounded in absolute value by $C n^{-1/3}$. The characteristic function of all interiors differs from the product of their individual characteristic functions by at most $C n^2 q^{\lceil K\log n\rceil}$ with $q=19/20$: telescope one interior at a time and apply WP57's covariance estimate to the exponential of that interior sum and the product of exponentials of the preceding interiors, each bounded by one (split into real and imaginary parts). Choose fixed $K$ large enough that this tends to zero. The difference between the variance of the total interior sum and the sum of interior variances tends to zero by the summable covariance tail at the gap distance and the normalized weights (each pair in different interiors is separated by the gap). The independent-interior product converges to the Gaussian characteristic function: use the centered Taylor expansion of each exponential, with summed third-order remainder bounded by the maximum absolute interior sum times the bounded sum of interior variances; the sum of squared individual variances also tends to zero. This proves, including the case $s=0$,

$$
\mathbb E_o\exp\left(i\frac{u}{n}(N^o-p_n n^2)+i\theta\cdot Y_n^o\right)
\longrightarrow \exp[-s(u^2+|\theta|^2)/2].
$$

The proof uses the arbitrary-separated-set WP57 covariance bound, not only its two-point specialization. No limit of $p_n$ or $s_n$ is presumed.

### The exact count constraint does not destroy the nonzero-wavevector limit

For fixed $u,\theta$, write $t=u/n$ and restore the two short-gas orientations and the long-event error. The complemented short field has count $n^2-N^o$ and Fourier vector $-Y_n^o$. The preceding CLT yields, along the chosen subsequence,

$$
\varphi_n(u/n,\theta)
=e^{i u n/2}\cos[u n(p_n-1/2)]e^{-s(u^2+|\theta|^2)/2}+o(1).
$$

The phases can oscillate with $n$; no convergence of the phase factor is asserted. Comparing with the same expansion at $\theta=0$, we get pointwise convergence to zero of the difference

$$
|\varphi_n(u/n,\theta)|^2-e^{-s|\theta|^2}|\varphi_n(u/n,0)|^2.
$$

To integrate this difference over the expanding domain, use the FULL periodic Gibbs law rather than the short-gas conditioning. Given one checkerboard class, the other consists of independent bits with success probabilities in $[c,1-c]$, $c=(1+A^4)^{-1}$. Each independent factor has argument $t+\sum_j\theta_j b_j(i)$, whose perturbation of $t$ is at most $C_\theta/n$. For $|u|\ge 2C_\theta$ and $|u|\le\pi n$, its distance to $2\pi\mathbb Z$ is at least $|u|/(2n)$ by the circle triangle inequality. The Bernoulli characteristic modulus bound used in WP57 and $\sin(d/2)\ge d/\pi$ for circle distance $d\le\pi$ give a uniform integrable Gaussian tail $|\varphi_n(u/n,\theta)|\le\exp(-\kappa_A u^2)$ for such $u$, with some $\kappa_A>0$. On the remaining bounded interval use modulus at most one. This argument does not condition the checkerboard law on phase orientation. Extend both squared moduli by zero outside $[-\pi n,\pi n]$. Dominated convergence of their difference, together with $\int_{-\pi n}^{\pi n}|\varphi_n(u/n,0)|^2du=2\pi n c_n\ge 2\pi c_*$, gives

$$
F_n\ \Rightarrow\ \mathcal N(0,2s I)
$$

along the subsequence. WP57 supplies a uniform fourth moment and a positive lower variance for every fixed nonzero Fourier weight (WP53's checkerboard cancellation holds for the fixed low-wavevector band at sufficiently large $n$). Thus the physical susceptibility $\chi_{n,j}=\mathbb E F_{n,j}^2$ converges to $2s$ on that subsequence and $2s\ge v>0$. The fourth moment justifies passing the second moment through weak convergence. Define $Z_{n,j}=F_{n,j}/\sqrt{\chi_{n,j}}$. Since every subsequence admits a further subsequence with convergent $s_n$, the standardized vector obeys the full-sequence limit

$$
\boxed{(Z_{n,1},\ldots,Z_{n,d})\Rightarrow\mathcal N(0,I_d).}
$$

The proof gives common subsequential susceptibility limits but not uniqueness of the unstandardized susceptibility limit. It is a static canonical equilibrium result, with no path Gaussianity or dynamical closure assumed.

### Local physical jump averages concentrate despite the canonical constraint

We need one additional estimate to relate the Gaussian equilibrium law to the actual generator. A local observable below is allowed to depend on both physical layers. Consider an average of at most $C n^2$ uniformly bounded translates of fixed-support cylinder functions, with deterministic coefficients of size at most $C/n^2$; functions and coefficients may depend on $n$ and position subject to these uniform bounds. Require each local function to be invariant under simultaneous physical particle-hole reversal. Such averages $V_n$ satisfy

$$
\mathbb E_{\pi_n}|V_n-\mathbb E_{\pi_n}V_n|^2=O(n^{-1}).
$$

Proof: in the unconditioned product measure the two-layer long-event probability is exponentially small. The short-gas plus orientation has $p_n\ge3/4$: a site reversed relative to the all-plus field requires at least one polymer fill covering it, and WP57's count of such polymers bounds the probability by $81\sum_{\ell\ge4}(\ell+1)^2(16/A)^\ell<1/4$. For the last inequality one may use $(\ell+1)^2\le4^\ell$ and sum a geometric series at $64/A\le1/16$; nonempty even connected polymers have at least four edges. In opposite orientations the two layer counts have means separated by at least $n^2/2$ and variance of their difference $O(n^2)$ by WP57's oriented covariance row estimate. Chebyshev bounds the unconditioned probability of count collision in opposite short orientations by $O(n^{-2})$. Division by the canonical collision probability makes the probability of these opposite orientations $O(n^{-1})$, and the conditional long-event probability remains exponentially small. The two same-orientation short product laws have identical means of every simultaneous physical particle-hole invariant function, since physical reversal complements both transformed layers. In each such product law the covariance of two fixed-support local functions has an exponential distance envelope, by conditioning on one layer and applying WP57's two-copy bound in each layer as in Section 9. Summing over pairs with the indicated deterministic coefficient bounds gives variance $O(n^{-2})$ about the common same-orientation product mean. The canonical expectation of its nonnegative squared deviation restricted to these good orientations is at most this unconditioned expectation divided by $c_n$, hence $O(n^{-1})$. The other events contribute at most a uniform constant times their $O(n^{-1})$ probability. Minimizing squared deviation at the actual canonical mean proves the assertion. This is a concentration estimate for local jump averages, not canonical mixing of arbitrary observables.

### Collective density functions cannot witness a remaining fixed-rate current

Work in the real first-cosine sector and retain the fixed linear band and optional odd phase of Section 1. Include all its density waves, and any further fixed finite set of nonzero Fourier waves, in the standardized vector $\mathbf Z_n$. Let $Z=Z_{n,1}$ be the target. Take any fixed bounded real $C^2$ function $h$ of this vector with bounded first and second derivatives, and put $f_n=Qh(\mathbf Z_n)$.

For a fixed support take a physical cell correction $g_n$ of Section 9, with bounded local coefficients, in the real cosine target symmetry sector (layer-even, particle-hole odd, and reflection-even in the target coordinate). This includes the fixed-support exact Galerkin minimizer on a symmetry-invariant stencil space: symmetry projection cannot worsen the strictly convex objective, because the target has these symmetries and the generator, equilibrium and retained projection commute with them. A local representative can be symmetrized under particle-hole and layer exchange before its spatial sum; reflected translated representatives remain fixed-support after enlarging that support by a fixed amount. Also allow $g_n=0$. Let $W_n=Z+g_n$ and $r_n=Q L W_n+zg_n$. Section 9 gives $\|g_n\|\to0$ and bounded energy. Its unprojected spatial-sum form has coefficients of order $1/n^2$; each physical swap changes that sum by at most $C/n^2$. The subtracted retained density component has coefficient $O(n^{-1/2})$ by Section 9's static bound (only the target cosine survives the symmetries), so its jump is also $O(n^{-2})$. The same jump bound holds for every standardized fixed density wave by its Fourier derivative and susceptibility floor.

The exact reversible Dirichlet form and Taylor expansion give

$$
\langle LW_n,h(\mathbf Z_n)\rangle
=\sum_j\mathbb E_{\pi_n}[\Gamma_{n,j}\,\partial_j h(\mathbf Z_n)]+O(n^{-2}),
\quad
\Gamma_{n,j}=\frac{n^2}{2}\sum_e c_e\,\Delta_e W_n\,\Delta_e Z_{n,j}.
$$

There are $5n^2$ bonds, and the Taylor remainder in a jump of $h$ is $O(n^{-4})$, so its product with the jump of $W_n$ gives the stated error after scaling. Each bracket $\Gamma_{n,j}$ is a local physical jump average of the preceding type: its summands have coefficients of size $O(n^{-2})$, fixed support and bounded local factors, and are particle-hole even (both jumps reverse sign, the rate is invariant). The preceding concentration estimate and bounded derivatives permit replacing $\Gamma_{n,j}$ in this expectation by its mean with error $O(n^{-1/2})$. Its mean is exactly $\langle LW_n,Z_{n,j}\rangle$. Translation and reflection symmetries force this mean to vanish except at the target cosine. Set $d_n=\langle LW_n,Z\rangle$, bounded by the energy bounds (no limit or positivity of this cross coefficient required). Thus

$$
\langle LW_n,h(\mathbf Z_n)\rangle
=d_n\,\mathbb E_{\pi_n}\partial_1h(\mathbf Z_n)+o(1).
$$

The projection onto the retained space subtracts precisely $d_n\,\mathbb E_{\pi_n} Z h(\mathbf Z_n)$ in this pairing; the constant, other waves and odd phase have zero coupling by symmetry. The mass term $z\langle g_n,f_n\rangle$ vanishes since $\|g_n\|\to0$. Combining the results,

$$
\langle r_n,f_n\rangle
=d_n\left(\mathbb E_{\pi_n}\partial_1h(\mathbf Z_n)-
\mathbb E_{\pi_n} Z h(\mathbf Z_n)\right)+o(1)\longrightarrow0.
$$

The final convergence follows from the joint static Gaussian limit: the derivative is bounded continuous, and the second expectation converges by uniform integrability from the bounded second moment of $Z$ and bounded $h$. Gaussian integration by parts equates their limits. The test has bounded norm and bounded diffusive energy: its jump is $O(n^{-2})$ by the Lipschitz bound, and the subtracted fixed linear modes have bounded energy. The odd phase projection vanishes because the density vector is layer-even. For any fixed $h$ whose projected Gaussian variance is positive, $\|f_n\|$ is bounded away from zero (joint convergence and second-moment uniform integrability give convergence of all fixed retained projection coefficients); normalization therefore preserves the vanishing pairing.

This proves a genuine collective exclusion beyond Section 9: smooth bounded nonlinear functions of any fixed finite density-wave collection, projected off the retained linear band, cannot give a nonvanishing bounded-energy dual pairing with the bare residual or the residual of a bounded-coefficient fixed-support symmetry-compatible cell correction. For example a nondegenerate density-cubic-type witness can be tested with a smooth bounded truncation, but unbounded polynomial observables are not automatically covered without additional uniform jump and moment estimates.

### Boundary of the result

The proof concerns pairings with a specified family of physical observables, not spectral projections of these observables under $B$. It does not rule out a collective eigenfunction involving growing wavevector bands, phase geometry or other microscopic information, nor an observable obtained by evolving a density function for a macroscopic time. It also does not assert the result uniformly over support growing with $n$ or for the growing-time corrector of Section 8. In particular weak decoupling against fixed smooth density tests cannot be used to infer the inverse-energy norm convergence. The missing step remains a dynamical approximation of the full bounded-energy current-coupled test class by an adequately controlled family, or a constructive witness outside these exclusions. The new static CLT and jump concentration are derived here from the existing WP57 contour and canonical bounds; no novelty or independent certification claim.



### Exact finite-volume checks and finite-size boundary

The oracle enumerates the 65536 states of one transformed 4 by 4 layer, with integer Gibbs weights, grouping the first integer cosine sum $Y$ and its exact microscopic generator action by count. The physical integer density sum is $F=Y_1-Y_2$. Count collision gives its exact second and fourth moments and the pairings $\mathbb E HF\,F$ and $\mathbb E HF\,F^3$. Independent jump-form evaluation uses

$$
\mathbb E HF\,F^3
=3\mathbb E[\Gamma F^2]-\frac14\mathbb E\sum_e c_e(\Delta_e F)^4,
\qquad
\Gamma=\frac12\sum_e c_e(\Delta_e F)^2.
$$

This follows by the cubic difference identity and exchange reversibility. Rungs do not jump $F$ and thus contribute zero to this particular pairing; their influence on evolved currents is not omitted. The code also checks the count-weighted squared characteristic at the integer-density argument $\pi$ against direct even/odd count-collision pairing. These checks are exact rational arithmetic and test the microscopic algebra, not the thermodynamic CLT.

| Aligned weight A | Finite standardized fourth moment | Finite diffusive cubic residual pairing |
| --- | ---: | ---: |
| 1 | 2.872845 | 0 |
| 2 | 5.216859 | -7.817099 |
| 4 | 676.953887 | -920.302729 |
| 1024 | 1.18059e22 | -4.12317e12 |

The last column is the pairing $\langle R,Z^3\rangle$ with the standardized first cosine and diffusive generator; subtracting the retained linear component from the cubic leaves this pairing unchanged. Its nonzero finite value is not a finite-rate spectral witness. The tiny 4 by 4 ordered ensemble has very rare defects and correspondingly huge standardized high moments. In particular these numbers cannot be extrapolated to growing $n$. The theorem above applies to bounded smooth tests, not this unbounded cubic family; the finite computation explicitly shows why a finite-volume exact Gaussian closure must not be substituted for the asymptotic proof.

The source gate, all eleven scoped regressions and the exact finite sweep passed at candidate revision 364cd127b45466f25302cb05ae588ec3555402a4, CHAD capture 5e5bfa1ddc544e9b8683c24a9d263253. The subsequent document-only addition of these results requires its own final exact-head source and test readback.


## 11. WP58 continuation: uniform block equilibration of the smoothed physical residual

Internal analytical candidate at protected starting revision 8b5310c07e7ffae1f77cf2a06f2336a75b5524ef. Section 10 admitted via PR #4215 at d0d056abf7ef63832213e9c8e12b92c507dcd780. No new work package. The previous exclusions tested particular local or collective observables; here the estimate is uniform over the entire diffusive energy unit ball. We construct a time-integrated corrector and reduce its remaining inverse-energy residual to an exact coarse interface flux on mesoscopic block counts and a sparse retained set of boundary bits. We do not assert that the coarse flux vanishes.

### Extend the physical time window and obtain an ordinary residual norm bound

Keep the full physical generator, projection, normalization and scalar spectral measure of Sections 1 and 8. Put $a_0=20/v$. For $T>0$, $\tau=T/n^2$, take the actual time-integrated current corrector $g(T)=Qe^{-\tau L}Z$ and $r(T)=R+(B+z)g(T)$ with fixed $z>0$. Section 8 proves $\|g(T)\|^2\le a_0\tau$ and the exponentially filtered inverse-energy comparison. We also need a bound in ordinary equilibrium norm, not merely inverse energy.

With $c(s)=\langle Z,e^{-sL}Z\rangle$, positivity of the spectral measure gives $|c'(s)|\le a\le a_0$ and $|1-c(s)|\le a_0s$. Integration by parts in the exact projected Duhamel equation of Section 8 gives

$$
r(T)=e^{-\tau B}R+(1-c(\tau))R
+\int_0^\tau e^{-(\tau-s)B}R\,c'(s)\,ds+zg(T).
$$

Because the inverse-energy measure has mass at most $a_0$, for $u>0$ we have

$$
\|e^{-uB}R\|^2
=\int\lambda e^{-2u\lambda}\eta_n(d\lambda)
\le\frac{a_0}{2eu}.
$$

Section 4 gives $\|R\|\le C_A n$, using the susceptibility floor. The semigroup integral is bounded by integrating the preceding square-root estimate; its singularity at zero is integrable. Consequently, with constants depending only on fixed $A,z$ and the retained normalization,

$$
\|r(T)\|
\le \sqrt{\frac{a_0}{2e\tau}}
+a_0 C_A n\tau+2a_0\sqrt{\frac{a_0\tau}{2e}}
+z\sqrt{a_0\tau}.
$$

Choose $T_n=n/(\log n)^2$ and $\tau_n=1/[n(\log n)^2]$ for sufficiently large even $n$. Then the residual satisfies

$$
\|r(T_n)\|\le C_{A,z}\sqrt n\log n,
\qquad \|g(T_n)\|^2\le\frac{a_0}{n(\log n)^2}.
$$

This improves the spectral cutoff of Section 8: taking $\Lambda_n=n(\log n)^3$ gives $\tau_n\Lambda_n=\log n$, so the contribution above $\Lambda_n$ to the filtered squared integral is at most $a_0/n^2$. The projected inverse-energy comparison of Section 8 still applies. The correction remains physically quasi-local: in the Poisson localization proof take radius $d_n=\lceil n/\log n\rceil$ and the new $T_n$. The lower bound on the necessary chain length may safely be reduced to $\lfloor d_n/3\rfloor-1$; its ratio to $T_n$ tends to infinity. The same factorial tail is smaller than every inverse power of $n$. The integrated-current supremum error is bounded by a constant times $T_n$ times that tail. Applying $Q$ and then $B+z$, whose norm is at most $10n^4+z$, preserves a superpolynomially small error. Thus all conclusions below are valid also for the explicit localized corrector and its residual; we write the exact forward-evolved versions for simplicity.

### Conditional equilibration with arbitrary frozen boundary and block count

For a square cell block of side $b$ containing both physical layers, let $V=2b^2$ be its number of bits. Freeze every exterior bit and the total physical particle count in the block. Allow all intralayer nearest-neighbor and rung exchanges whose endpoints are inside the block, with their actual rates including interactions with the frozen exterior. The resulting law is the conditional canonical Gibbs law. It includes the zero and full count sectors, which are singletons. No restriction to a pure phase or typical block count is necessary.

For any nontrivial count sector compare this conditional Gibbs law $\rho$ to the uniform law $\nu$ on that sector. The ratio of maximum to minimum of $d\rho/d\nu$ is at most $A^{4V}$: at most $4V$ intralayer alignment terms touch the block, and every term is either zero or one. Each active heat-bath exchange has rate at least $1/(1+A^8)$, since the two changed bits meet at most eight interaction bonds. The block exchange graph on sites is connected, including the rungs.

For completeness an elementary comparison for the uniform law requires no sharp exclusion-process gap theorem. Apply an independent uniform permutation of the $V$ bits to a uniform count-sector configuration; the resulting configuration is independent of the first and uniform on the same sector. Any permutation decomposes into at most $V$ arbitrary transpositions. Each transposition can be implemented by going forward along a simple graph path between its endpoints and backward along all but the last edge, at most $2V$ adjacent transpositions. Use a deterministic path for each permutation, independent of the initial configuration. Every intermediate permutation preserves the uniform count-sector law. Telescoping the observable difference and applying Cauchy-Schwarz therefore gives

$$
\mathrm{Var}_\nu f\le (2V^2)^2\frac12\sum_{e\ {\rm internal}}\mathbb E_\nu|\Delta_e f|^2.
$$

Indeed the independent-copy variance has a factor one half, the path has length at most $2V^2$, and each step expectation is one of the edge difference squares under $\nu$. The bound remains valid for complex observables by the squared modulus. Comparing variance using its minimum-over-constants characterization and comparing each jump expectation with the conditional Gibbs law yields

$$
\mathrm{Var}_\rho f
\le C_b\,\frac12\sum_{e\ {\rm internal}}\mathbb E_\rho c_e|\Delta_e f|^2,
\qquad
C_b=4V^4(1+A^8)A^{4V}.
$$

The comparison uses the ratio of the largest and smallest density, not its square. The constants are very conservative but uniform over all frozen boundaries and block counts. This is a conditional microscopic equilibration estimate for the interacting material, not a global spectral-gap claim.

### Uniform coarse replacement in inverse energy

Tile the periodic torus by disjoint $b$ by $b$ cell blocks separated by one-cell-wide frozen strips. For example along each axis use $\lfloor n/(b+1)\rfloor$ intervals of length $b$ starting at multiples of $b+1$; the remaining cells, including the intervening strips and any end remainder, are exterior. The gap across the periodic seam also separates the last and first blocks. Denote the exterior cell set by $S$ and the blocks by $\mathcal B$. Let $\mathscr C$ be the sigma-field of all physical bits in $S$ and the total physical particle count in each block. Its conditional expectation operator is $K_{\mathscr C}$.

Given $\mathscr C$ the interiors are independent conditional canonical Gibbs blocks: no intralayer interaction joins distinct blocks, and the global count constraint is already exhausted by the specified block counts and exterior bits. The full physical rung does not cross a cell boundary. Tensorize the preceding conditional variance inequality (by successive conditional variances or the independent-coordinate Efron-Stein inequality) and average over $\mathscr C$. The sum of internal block Dirichlet energies is a subset of the full microscopic energy. For every observable $f$,

$$
\|(I-K_{\mathscr C})f\|^2
\le C_b\langle f,Hf\rangle
=\frac{C_b}{n^2}\langle f,Lf\rangle.
$$

There is no smoothness, support, symmetry or spectral restriction on this observable. Choose for sufficiently large $n$

$$
b_n=\left\lfloor\sqrt{\frac{\log n}{64\log A}}\right\rfloor
$$

(or side one until this is positive). Then $b_n\to\infty$ at fixed $A$, $C_{b_n}\le C_A(1+\log n)^4 n^{1/8}$, and the retained exterior cell fraction is $O(1/b_n+b_n/n)$, tending to zero. This asymptotic side is deliberately slow; no claim that the rigorous bound yields sizable blocks at practical low-temperature sizes.

Define $\|u\|_{-1,z}^2=\langle u,(B+z)^{-1}u\rangle$ on the eliminated space $Q$. For $f\in Q$, $\langle f,Bf\rangle=\langle f,Lf\rangle$. Self-adjointness of conditional expectation and Cauchy-Schwarz imply, with $r_n=r(T_n)$,

$$
|\langle r_n-QK_{\mathscr C}r_n,f\rangle|
=|\langle r_n,(I-K_{\mathscr C})f\rangle|
\le \|r_n\|\frac{\sqrt{C_{b_n}}}{n}\sqrt{\langle f,Bf\rangle}.
$$

Taking the exact energy-dual supremum from WP54 proves the uniform norm result

$$
\boxed{\|r_n-QK_{\mathscr C}r_n\|_{-1,z}
\le C_{A,z}(1+\log n)^3 n^{-7/16}\longrightarrow0.}
$$

The estimate is valid uniformly for every translated tiling of the same side, and for the quasi-local time-integrated replacement. In particular no within-block fluctuation orthogonal to the conditional block equilibrium can supply the unresolved inverse-energy residual after this smoothing. For any normalized test with bounded diffusive energy, its conditional expectation on the block counts and exterior bits approximates it in norm, and replacing the test in the residual pairing incurs a uniformly vanishing error. This latter assertion concerns the pairing; the conditional expectation is not asserted to preserve the diffusive energy of the test.

The triangle inequality gives an equivalence, not just a weak necessary condition,

$$
\left|\|r_n\|_{-1,z}-\|QK_{\mathscr C}r_n\|_{-1,z}\right|\longrightarrow0.
$$

Both norms are bounded by the Section 8 estimate and the new difference bound, so the squared inverse-energy residuals differ by $o(1)$ as well. One can also average the coarse projections over all translations of the tiling, since the bound is uniform and the inverse-energy norm is convex. This preserves the target translation symmetry. It does not prove that the retained exterior bits are irrelevant.

### Exact physical interface flux after conditional equilibration

There is an exact representation of the remaining coarse residual. Write $W=Z+g(T_n)$, let $\xi$ denote a coarse state (the values defining $\mathscr C$), and $\bar\pi(\xi)$ its equilibrium probability. For distinct coarse states $\xi,\xi'$ define the directed equilibrium-weighted current

$$
I_W(\xi,\xi')=
\sum_{\eta:\mathscr C(\eta)=\xi}\sum_e
\pi(\eta)c_e(\eta)\,[W(\eta^e)-W(\eta)]\,
\mathbf1_{\{\mathscr C(\eta^e)=\xi'\}}.
$$

Detailed balance and exchange reversal give $I_W(\xi',\xi)=-I_W(\xi,\xi')$. Every exchange internal to a block preserves its coarse state, so it is absent from this sum. Contributions from transitions within any single coarse state cancel exactly by the same detailed balance. Therefore

$$
(K_{\mathscr C} L W)(\xi)
=-\frac{n^2}{\bar\pi(\xi)}
\sum_{\xi'\ne\xi}I_W(\xi,\xi').
$$

The remaining exchanges are those crossing a block boundary or acting on retained exterior bits. Their number is at most a constant times $|S|$ (each exterior physical bit has bounded degree, and each noninternal bond has an exterior endpoint). The equilibrium-weighted interface current is in principle determined by conditional block Gibbs sums, with the full physical swap rates. For the localized $W$, these sums involve only blocks touching the support of its local jump terms and the rate neighborhood; block interiors are conditionally independent. This is not a claim of computational efficiency for those growing supports.

In the first-cosine sector, put $d=\langle Z,LW\rangle$; the retained projection is $PLW=dZ$ by symmetry. The mass term is $zg(T_n)$. The exact expression is thus

$$
K_{\mathscr C}r_n
=K_{\mathscr C}LW-dK_{\mathscr C}Z+zK_{\mathscr C}g(T_n).
$$

The last term is negligible even in ordinary norm by conditional contraction. The first two terms give a coarse interface divergence minus the retained density drift. The new theorem reduces the original question to this explicit object in the SAME full compressed inverse-energy norm. No Markovian approximation of the coarse process is being made. In particular, although conditional jump rates of the coarse variables can be computed, the coarse process need not be Markovian and its generator cannot simply be substituted for $B$ in the inverse.

It is not sufficient to count the small fraction of remaining bonds. Conditional block-constant tests can have much larger gradients at the interfaces than the original smooth observable. The unresolved estimate is a uniform constitutive replacement for the conditional interface flux (or a nonvanishing collective coupling to it). A sufficient stronger bound would be

$$
\|K_{\mathscr C}LW-dK_{\mathscr C}Z\|\longrightarrow0,
$$

but the proved reduction only requires convergence in the inverse-energy norm after $Q$, and no such bound is yet established. In particular this work does not prove the full residual convergence or the absence of persistent finite-rate current. It does advance from fixed-test exclusions to a uniform mesoscopic equilibration theorem, without assuming a canonical global gap, uniqueness of phase, or a dynamical CLT. No independent certification or novelty claim.



### Exact finite checks of the conditional comparison and interface identity

The small-block oracle enumerates the eight physical bits of a 2 by 2 bilayer block with prescribed one-cell halo, conditions on an exact physical count, and constructs all internal intralayer and rung exchanges using their rational Gibbs heat-bath rates. For every ordered pair of distinct count-sector states it finds an internal swap path, and uses the independent-copy variance identity and Cauchy-Schwarz to form an exact canonical-path congestion upper bound on the inverse microscopic spectral gap. The implementation sums over each unordered state pair once. Detailed balance is checked before the path certificate. The tests cover empty, layer-ordered and alternating frozen boundaries, counts 0, 1, 4, 7 and 8, and aligned weights 1, 2 and 1024. For the half-count sector of 70 states, illustrative exact-certificate values rounded for display are:

| A | Empty halo | Layer-ordered halo | Alternating halo |
| --- | ---: | ---: | ---: |
| 1 | 8.17143 | 8.17143 | 8.17143 |
| 2 | 54.6699 | 54.1561 | 2499.05 |
| 1024 | 6.04732e12 | 9.43720e6 | 9.66711e35 |

These are upper bounds on inverse gap from one chosen path family, NOT measured relaxation times or lower bounds on inverse gap. They illustrate the weakness and boundary dependence of arbitrary-boundary comparison certificates at strong ordering. No inference about typical large-block equilibration is warranted from these finite values.

The interface oracle retains one column's total physical count and the other column's bits in the same conditional 2 by 2 domain, and independently evaluates both the microscopic drift conditioned on these data and the antisymmetric equilibrium-weighted interface flux divergence. Exact equality and a nonlinear coarse-observable jump pairing are checked for A=1,2,1024. This verifies the local detailed-balance algebra, not closure of the coarse dynamics. The independent two-mode full-generator fixture also checks the ordinary residual norm bound in both bounded and diverging compressed-rate cases; it is not a physical bilayer spectral calculation.

The source gate and all fourteen targeted tests passed at revision de5500b4bbd5c56ff861484041569e6827cc2058, along with the exact path-certificate sweep, CHAD capture e9bfb955c6664f9398482a480f6a48ec. The document-only addition of these results is subject to final exact-head replay. The remaining interface replacement is not certified.


## 12. WP58 continuation: energy-controlled lifting of collective interface tests

Internal analytical candidate, protected base b605a57c4ee503c943dabbf4e8d393c95b793b30. Section 11 admitted via PR #4225 at 700880d337b5fb0a5fae8b3f5c8f1c5e422a4739. Continue the collective transport problem, with no new work package. The conditional block replacement is uniform in the inverse-energy pairing, but the conditional expectation of a slow test need not itself have small physical energy. We expose the interface gradient cost explicitly and construct a physical, short-time lift of coarse tests which preserves the full energy-dual optimization asymptotically. This yields a conditional two-time correlation test for the remaining current without postulating Markovian coarse dynamics.

### Why a small omitted spatial fraction is not an energy estimate

Here is a concrete physical diagnostic using the same density wave and block geometry as Section 11. Use complex weights $w_{r,c}=e^{ikc}/n$, $k=2\pi/n$, and compatible periodic tilings with $n$ a multiple of $b+1$, $b\to\infty$, $b/n\to0$. This restriction is only for the diagnostic, not the lifting theorem below. Each block is a square of side $b$ separated from its neighbors by a one-cell strip. Replace $w$ by its spatial mean on each block, leaving the exact weights on the exterior strips, and denote the result by $\bar w$. The density proxy $\bar Z=T(\bar w)/\sqrt{\chi_n}$, where $T(w)=\sum_i w_i q_i$, is measurable in the coarse information of Section 11. Both weights have zero sum. WP57's uniform static variance estimate for arbitrary zero-sum unit weights, applied to real and imaginary parts, gives

$$
\|\bar Z-Z_k\|\le C_A b/n.
$$

Indeed the Euclidean norm of the weight difference is at most $C b/n$, by the Fourier derivative. The two proxies agree increasingly well in ordinary equilibrium norm.

But the energy tells a different story. Let $a_b(k)=b^{-1}\sum_{j=0}^{b-1}e^{ikj}$. The difference in weights at a left horizontal block boundary has modulus $|a_b(k)-e^{-ik}|/n$; at the right boundary its modulus is the same by reflection and conjugation. The microscopic heat-bath accepted exchange activity for an intralayer horizontal bond is the same at each translated bond and in each layer. It is positive by finite energy, so it cancels in the ratio of energies. There are $2b(n/(b+1))^2$ such horizontal boundary bonds per layer, whereas the smooth wave has $n^2$ horizontal bonds per layer and no vertical or rung gradients. Consequently

$$
\frac{\langle\bar Z,L\bar Z\rangle}{\langle Z_k,LZ_k\rangle}
\ge \frac{2b}{(b+1)^2}
\frac{|a_b(k)-e^{-ik}|^2}{|1-e^{ik}|^2}
=\frac b2(1+o(1)).
$$

For the last equality expand each phase to first order, with error $O(k^2(b+1)^2)$; the leading difference is $ik(b+1)/2$. No assumptions on mixing, dynamics or Gaussianity are used in this energy ratio. With at least three periods, averaging over block translations gives the same horizontal-energy calculation for the normalized real cosine. The energy of the smooth wave is bounded below as well as above for fixed $A$, by the uniform active-bond probability, its Fourier gradient and the susceptibility bounds. Thus a coarse density proxy can converge to a slow density observable in norm while its diffusive energy diverges. This does not prove that the exact conditional expectation $KZ_k$ has this divergence, and it is not a counterexample to eventual density closure. It shows why ordinary-norm agreement or counting interface bonds alone cannot justify substituting the coarse instantaneous-rate Dirichlet form for the physical energy of a lifted observable.

### A physical lift with controlled energy

Write $K$ for conditional expectation onto the block counts and exterior bits from Section 11, with the same $b_n,T_n,\tau_n$ there. Work on the real, layer-exchange-even, mean-zero subspace. The actual residual is in this subspace, and the optimizer of its inverse-energy pairing is also in it, since the physical generator and retained projection commute with layer exchange and preserve mean. The tiling retains both layers and total physical block count, so $K$ preserves this subspace as well. The odd collective phase, if retained, is orthogonal to it. The remaining retained projection $P$ is onto finitely many normalized density waves of bounded diffusive energy; hence $\|P L P\|\le C_P$ there uniformly in $n$ (use the sum of the finitely many diagonal energies as an upper bound). Put $Q=I-P$ on this subspace.

Use $S(t)=e^{-tL}$, the **full** physical equilibrium semigroup, including rung exchanges; for $z>0$ let $\|f\|_{1,z}^2=\langle f,(L+z)f\rangle$. On $Q$ this equals the compressed energy norm. Choose a second time window

$$
\delta_n=n^{-3/2},\qquad n^2\delta_n=\sqrt n.
$$

It is short compared with $\tau_n$, and long enough to regularize the gradients introduced by conditional averaging. For a coarse function $h=Kh$, define its lift $J_n h=QS(\delta_n)h$. This is the expected coarse observable after a short **physical** evolution from the given microscopic configuration, followed by the retained projection subtraction. In particular it is not the instantaneous generator of an assumed coarse Markov process.

For any $f\in Q$ with $\|f\|_{1,z}\le1$, take $h=Kf$. Section 11 gives

$$
\|h-f\|\le\gamma_n:=\sqrt{C_{b_n}}/n
=O((1+\log n)^2n^{-15/16}),\qquad \|h\|\le z^{-1/2}.
$$

The full semigroup satisfies $\|(I-S(\delta))f\|\le\sqrt\delta\sqrt{\langle f,Lf\rangle}$ by spectral calculus and $(1-e^{-x})^2\le x$. Contraction of $S$ and $Q$ gives

$$
\|J_nKf-f\|\le\sqrt{\delta_n}+\gamma_n.
$$

For the energy estimate, $\|S(\delta)f\|_{1,z}\le1$ by commutation with $L$. Its retained part is $PS(\delta)f=P(S(\delta)-I)f$, of ordinary norm at most $\sqrt\delta$. The retained energy bound gives $\|PS(\delta)f\|_{1,z}\le\sqrt{C_P+z}\sqrt\delta$. For any ordinary-norm input $u$ the spectral inequality $\lambda e^{-2\delta\lambda}\le1/(2e\delta)$ gives

$$
\|QS(\delta)u\|_{1,z}
\le [\sqrt{z+1/(2e\delta)}+\sqrt{C_P+z}]\|u\|.
$$

Apply this to $u=Kf-f$ and combine the estimates to obtain

$$
\|J_nKf\|_{1,z}\le1+\alpha_n,
\quad
\alpha_n=\sqrt{C_P+z}\sqrt{\delta_n}
+[\sqrt{z+1/(2e\delta_n)}+\sqrt{C_P+z}]\gamma_n
=O((1+\log n)^2 n^{-3/16}).
$$

All these bounds are uniform over the full energy unit ball. We have not assumed $K$ preserves physical energy; the extra physical semigroup is what restores this estimate. We do not assert that $J_nKf-f$ tends to zero in energy norm.

Section 11's ordinary residual norm bound now gives a uniform pairing error,

$$
|\langle r_n,J_nKf-f\rangle|
\le\beta_n:=\|r_n\|(\sqrt{\delta_n}+\gamma_n)
=O(n^{-1/4}\log n+(1+\log n)^3n^{-7/16}).
$$

This vanishes. The proof holds for each translated tiling with identical constants, and also for the localized residual with the superpolynomial ordinary-norm error established in Section 11.

### A complete regularized coarse variational test

Let $\mathcal H_{\mathscr C}$ be the finite-dimensional space of layer-even, mean-zero coarse observables. With $\epsilon_n=n^{-1/4}$, define the coarse quantity

$$
\mathcal V_n(z)=\sup_{0\ne h\in\mathcal H_{\mathscr C}}
\frac{|\langle r_n,J_n h\rangle|^2}
{\|J_n h\|_{1,z}^2+\epsilon_n\|h\|^2}.
$$

The small ordinary-norm penalty ensures a strictly positive coarse quadratic form; it is not a change to the physical microscopic generator. Every lifted test is in $Q$, so the full inverse-energy variational identity gives $\mathcal V_n(z)\le\|r_n\|_{-1,z}^2$. Conversely take a full energy-unit maximizing test $f$, which exists in the finite system unless the residual is zero (then both values are zero). Choose its sign to make the pairing nonnegative, and set $h=Kf$. If $h=0$ the pairing bound already gives $\|r_n\|_{-1,z}\le\beta_n$; otherwise use it in the coarse supremum. We obtain

$$
\frac{(\|r_n\|_{-1,z}-\beta_n)_+^2}
{(1+\alpha_n)^2+\epsilon_n/z}
\le \mathcal V_n(z)\le\|r_n\|_{-1,z}^2.
$$

Here $(x)_+=\max(x,0)$. Since the full inverse-energy norm is uniformly bounded by Section 8, this proves

$$
\boxed{\|r_n\|_{-1,z}^2=\mathcal V_n(z)+o(1).}
$$

Unlike a restriction to exactly coarse functions with their unmodified interface energy, this optimization captures the full inverse-energy residual asymptotically. No gap estimate for the macroscopic collective variables is needed.

### Evaluate the coarse test from physical short-time correlations

The following is an exact finite-volume expression for the regularized coarse quadratic, not a coarse Markov closure. Put

$$
C(t)=KS(t)K,\qquad D_j(t)=KS(t)p_j,
$$

where $p_j$ are an orthonormal basis of the retained mean-zero layer-even density waves. These kernels are equilibrium conditional expectations and two-time correlations of the original physical process; in general $C(t+s)\ne C(t)C(s)$. Derivatives below exist since the original physical chain is finite. With $u=S(\delta_n)h$ and $p=Pu$, define the finite retained coefficient vectors and matrix

$$
v_j=\langle D_j(\delta_n),h\rangle,\quad
w_j=\langle -D'_j(\delta_n)+zD_j(\delta_n),h\rangle,\quad
M_{ij}=\langle p_i,(L+z)p_j\rangle.
$$

The denominator is the explicit quadratic

$$
\|J_n h\|_{1,z}^2+\epsilon_n\|h\|^2
=\langle h,[-C'(2\delta_n)+zC(2\delta_n)]h\rangle
-2v^\mathsf{T}w+v^\mathsf{T}Mv+\epsilon_n\|h\|^2.
$$

This follows by expanding $\|u-p\|_{1,z}^2$ and using self-adjointness and commutation of the physical generator with its semigroup. Omitting the retained cross term would generally be incorrect.

The source is also an actual density correlation. For the target $Z=p_1$ put $D(t)=KS(t)Z$, $c(t)=\langle Z,S(t)Z\rangle$ and $d=\langle Z,LW\rangle=-c'(\tau_n)+(1-c(\tau_n))a$. In the first-cosine sector $W=S(\tau_n)Z+(1-c(\tau_n))Z$, and $r_n=LW-dZ+z[S(\tau_n)Z-c(\tau_n)Z]$. Consequently

$$
\begin{split}
j_n:=KS(\delta_n)r_n={}&-D'(\delta_n+\tau_n)
-(1-c(\tau_n))D'(\delta_n)-dD(\delta_n)\\
&+z[D(\delta_n+\tau_n)-c(\tau_n)D(\delta_n)].
\end{split}
$$

The numerator is $|\langle j_n,h\rangle|^2$ because $r_n\in Q$. Let $G_n$ denote the strictly positive coarse Gram operator of the displayed denominator, relative to the actual coarse equilibrium probability measure. Thus the remaining norm can be obtained as

$$
\boxed{\mathcal V_n(z)=\langle j_n,G_n^{-1}j_n\rangle.}
$$

Only physical correlations at zero and positive times of order $\delta_n,\tau_n$ enter this coarse test, not an assumed coarse transition semigroup or a compressed macroscopic inverse. The coarse dimension is still enormous and the kernel derivatives still require accurate physical information. No efficient numerical reconstruction or vanishing bound on this quadratic is proved here. In particular the formula is a uniform comparison and a well-defined collective transport diagnostic, not a proof of a constitutive law. The unresolved scientific obligation is to bound this regularized coarse quadratic (or produce a nonzero lower witness), using the actual conditional interface flux and spatial correlation structure. The static Gaussian limit alone does not provide that bound.



### Finite physical algebra checks and claim boundary

The exact oracle uses the one-particle sector of a frozen-boundary 2 by 2 physical bilayer (eight states), with a deliberately asymmetric halo, and retains one column count and the other column's individual bits. It uses powers of a rational lazy physical transition $I-H/8$ in place of the exponential, with one step for the test lift and three for the current correction. The source and Gram identities use self-adjointness and commutation with $H$, which hold for both powers and exponentials. Independent exact rational solves evaluate the full compressed inverse-energy norm squared and the regularized coarse Gram lower bound. This is a finite physical algebra check, not a continuous-time scaling experiment. In particular the full and coarse values need not agree at these finite parameters.

| A | Full inverse-energy value | Coarse lower bound | Fraction captured |
| --- | ---: | ---: | ---: |
| 1 | 0 | 0 | undefined |
| 2 | 0.0169922 | 0.00347522 | 0.204519 |
| 4 | 0.0229545 | 0.00364001 | 0.158575 |
| 16 | 0.00267824 | 0.000398117 | 0.148649 |
| 1024 | 6.83763e-7 | 1.01200e-7 | 0.148004 |

The exact Gram and source identities agree, and the lower bound never exceeds the full norm. The vanishing current at A=1 is consistent with gradient exchange for this fixture. A separate Fourier diagnostic checks the seam energy ratio for block sides 4, 16 and 64. These checks do not establish the thermodynamic convergence of the regularized coarse value; that remains the scientific target of this work.

The mathematical Markdown gate for the research and pedagogical sources, all 16 scoped tests and the exact finite sweep passed at revision 1425dbf172d77cf6f2e91c0f9e8c877b06a4c581, capture 33daee09733b472db31ee1e6b58f4efa. An initial public Markdown delimiter failure was repaired (capture bfa135b4afcc4ff9bba44bc61d7e27ca) without changing the mathematical proof. The public campaign source now explains conditional equilibration and the distinction between ordinary-norm replacement and physical energy. No independent certification is claimed.


## 13. WP58 continuation: scalar relaxation certificate for preservation of the physical law

Internal analytical candidate, protected base a4f84c2fe31f8de25a0a7eda697f13ff42629e79. Section 12 and the microscopic-equilibration pedagogy were admitted via PR #4235 at c5abb0578ee4fe3d2f340db12b03eba0a4f75db5. Keep the actual WP58 bilayer and the same time-integrated physical corrector. This section eliminates the need to construct the enormous coarse Gram inverse merely to evaluate its scalar asymptotic value. It also quantifies what passing the current-replacement test would establish about preservation of the dynamical law.

### Exact scalar certificate from the physical relaxation curve

Use the first real cosine sector of Sections 1 and 8. Write $S(t)=e^{-tL}$, $c(t)=\langle Z,S(t)Z\rangle$, $a=-c'(0)\le a_0$, and $\widehat c(z)=\int_0^\infty e^{-zt}c(t)\,dt$ for $z>0$. Positivity and spectral calculus give $\widehat c(z)=\langle Z,(L+z)^{-1}Z\rangle>0$. Work in the mean-zero symmetry sector so that the only retained direction coupled to $Z$ is $Z$ itself. The full retained band can remain in place; by translation, reflection and layer symmetry all other retained directions decouple in this calculation. The corrected physical density is

$$
W=Z+g=S(\tau)Z+(1-c(\tau))Z,\qquad g=QS(\tau)Z.
$$

It satisfies $\langle Z,W\rangle=1$. Put $r=R+(B+z)g$. In the affine space $Z+Q$ the minimizer of the positive quadratic $\langle U,(L+z)U\rangle$ is $W_*=(L+z)^{-1}Z/\widehat c(z)$. To see this, its retained projection is $Z$ by symmetry and normalization, and $(L+z)W_*$ is parallel to $Z$. Thus the energy cross term between $W_*$ and any difference in $Q$ vanishes. The error vector $g-(W_*-Z)$ solves the compressed equation with source $r$. Consequently,

$$
\|r\|_{-1,z}^2
=\langle W,(L+z)W\rangle-\frac{1}{\widehat c(z)}.
$$

Expanding the physical semigroup expression for $W$ yields the exact scalar identity

$$
\begin{split}
\|r\|_{-1,z}^2={}&-c'(2\tau)-2(1-c(\tau))c'(\tau)
+(1-c(\tau))^2a\\
&+z[1+c(2\tau)-c(\tau)^2]-\frac1{\widehat c(z)}.
\end{split}
$$

All quantities on the right concern the physical equilibrium two-time correlation of the target density, not an assumed coarse generator. The expression in square brackets is $\|W\|^2=1+\|g\|^2$.

Since $0\le1-c(\tau)\le a_0\tau$, $0\le-c'(\tau)\le a_0$, and $\|g\|^2\le a_0\tau$ by Section 8, put

$$
D_n^{\rm slope}=-c_n'(2\tau_n),\qquad
D_n^{\rm resp}(z)=\frac1{\widehat c_n(z)}-z.
$$

The exact identity gives

$$
0\le\|r_n\|_{-1,z}^2-
[D_n^{\rm slope}-D_n^{\rm resp}(z)]
\le (2a_0^2+za_0)\tau_n+a_0^3\tau_n^2.
$$

Both scalar rates are nonnegative and at most $a_0$: for the response rate, use $\widehat c(z)\le1/z$ and Jensen's inequality for the convex function $(z+\lambda)^{-1}$ against the normalized full-generator spectral probability of $Z$. In particular, for the concrete Section 11 time window $\tau_n=1/[n(\log n)^2]$, Section 12 gives

$$
\boxed{\mathcal V_n(z)=D_n^{\rm slope}-D_n^{\rm resp}(z)+o(1).}
$$

The full residual therefore vanishes exactly when these two operationally distinct scalar decay-rate measurements agree asymptotically. The slope samples the physical relaxation after a growing microscopic but vanishing diffusive time; the response rate samples the entire physical relaxation through a Laplace transform. This is not a fit of an exponential to a static Gaussian. It reduces the scalar WP58 decision to an actual transport measurement. Neither scalar rate is claimed to have a unique limit or their difference to vanish.

There is a derivative-free enclosure if only time correlations are available. Complete monotonicity of $c$ implies that for $0<h<2\tau$,

$$
\frac{c(2\tau)-c(2\tau+h)}{h}
\le -c'(2\tau)\le
\frac{c(2\tau-h)-c(2\tau)}{h}.
$$

The missing Laplace tail beyond $T$ is bounded by $e^{-zT}/z$. Jensen supplies $\widehat c(z)\ge1/(z+a_0)$ so inversion is uniformly conditioned at fixed $z$. Numerical or statistical use still requires controlled correlation errors, in particular at the shrinking slope window; a bounded sampling error in $c$ is not automatically a bounded slope error. No new growing-system simulation or asymptotic rate determination is asserted.

### From current replacement to preservation of the linear dynamical law

A current-replacement proof implies more than agreement of a scalar equilibrium covariance. Let $d=\langle Z,LW\rangle=-c'(\tau)+(1-c(\tau))a\ge0$, with $d\le2a_0$, and let $u=LW-dW$. Since the retained projection of $LW$ is $dZ$, we have $u=r-(d+z)g\in Q$. Use the full positive energy norm with $L+z$ and its dual, denoting the latter by $\|\cdot\|_{-1,z,L}$. On the relevant layer-even sector the retained space has uniformly bounded energy $\|PLP\|\le C_P$ as in Section 12. For any full test $f$, its retained part satisfies $\|Pf\|_{1,z,L}\le\sqrt{(C_P+z)/z}\|f\|_{1,z,L}$. By the triangle inequality the projected test $Qf$ costs at most $C_z\|f\|_{1,z,L}$, where $C_z=1+\sqrt{(C_P+z)/z}$. Duality therefore gives

$$
\|u\|_{-1,z,L}
\le C_z[\|r\|_{-1,z}+(d+z)\|g\|/\sqrt z].
$$

The exact Duhamel identity for the corrected observable is

$$
S(t)W-e^{-dt}W
=-\int_0^t e^{-ds}S(t-s)u\,ds.
$$

In the spectral variable $\lambda$ of the full $L$, the multiplier in this integral is bounded by $\min(t,1/\lambda)$, with the value $t$ as an upper bound at zero. Multiplying by $\sqrt{\lambda+z}$ bounds the operator from full dual energy to ordinary norm by $\sqrt{t+zt^2}$, since $\lambda\min(t,1/\lambda)^2\le t$. Contraction of the full semigroup and $d\ge0$ then give

$$
\boxed{
\sup_{0\le t\le T}\|S(t)Z-e^{-dt}Z\|
\le 2\|g\|+\sqrt{T+zT^2}\,C_z
[\|r\|_{-1,z}+(d+z)\|g\|/\sqrt z].
}
$$

An unconditional comparison between $d$ and $D_n^{\rm slope}$ is not available from the first moment alone: the spectral multiplier $\lambda(e^{-\tau\lambda}-e^{-2\tau\lambda})$ need not vanish uniformly against the full spectral probability with bounded first moment, so this latter comparison is NOT inferred merely from the first moment. Instead, if the residual tends to zero, the exact affine variational identity and the identity $\langle W,LW\rangle=d+\langle g,LW\rangle$ give $|d-D_n^{\rm resp}(z)|\to0$: $\langle g,LW\rangle=\langle g,r\rangle-z\|g\|^2$, and $|\langle g,r\rangle|\le\|r\|_{-1,z}\|g\|_{1,z}$, with $\|g\|_{1,z}$ uniformly bounded by Section 8 and the mass bound. The slope-response criterion then gives $|d-D_n^{\rm slope}|\to0$ under the same hypothesis. No unconditional agreement of these two short-time slopes is asserted.

If the residual criterion passes, the boxed evolution estimate gives a uniform-in-bounded-time approximate intertwining of the physical semigroup with scalar multiplication by $e^{-d_n t}$ on the retained linear mode. Along subsequences where $d_n\to D$, this is a strong equilibrium-norm dynamical law for that mode. It does not imply that nonlinear functions of the density evolve autonomously, or that the density process is an Ornstein-Uhlenbeck process. Those require additional algebra and path-level arguments. For this same corrector, passing at one fixed $z>0$ implies passing at any other fixed $z'>0$: the norms for $B+z$ and $B+z'$ are uniformly equivalent and the residual changes only by $(z'-z)g$, which tends to zero in norm.

### The converse requires care: a correct law need not certify a particular time window

A simple spectral boundary example prevents confusing a failed slope-response test with persistent finite-rate memory. Consider a normalized spectral probability with mass $1-w/\lambda_n$ at a fixed $D>0$ and mass $w/\lambda_n$ at $\lambda_n\to\infty$, where $w>0$ is fixed and $\tau_n\lambda_n\to0$. Its first moment is bounded, and its physical relaxation converges uniformly on bounded times to $e^{-Dt}$. The spectral representation also gives $\|S(t)Z-e^{-Dt}Z\|^2\le w/\lambda_n$ uniformly in $t\ge0$. Yet the slope at $2\tau_n$ tends to $D+w$, while the Laplace response rate tends to $D$. The current corrector at this particular shrinking time window misses a finite integrated effect of a diverging rate. This is a general positive spectral fixture, NOT a claim that such a spectrum is realized by the WP58 bilayer.

Thus the slope-response gap has a precise meaning: it detects failure of the chosen physical corrector to complete current replacement. A nonzero gap does not alone prove finite-rate memory. To establish that alternative still requires a bounded-positive-rate witness or an equivalent nonconstant limiting response rate as a function of $z$. The original WP58 scientific objective remains to decide the behavior of the actual interacting material.

The pedagogical distinction is now explicit. Microscopic equilibration controls discarded information in the energy-dual test; renormalization accounts for its accumulated effect; the evolution estimate specifies what successful replacement would preserve of the physical transformation law. The scalar diagnostic reduces the numerical burden of the next experiment, without replacing or simplifying the microscopic dynamics themselves. No independent certification, novelty claim or full nonlinear dynamical closure is made.

