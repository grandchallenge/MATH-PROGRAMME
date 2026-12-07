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
