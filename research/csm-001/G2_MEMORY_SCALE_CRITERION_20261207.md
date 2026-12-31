# CSM-G2-WP55 — spectral scale criterion for coefficient renormalization and persistent memory

Internal analytical candidate. WP54 research #4159 and public #4160 merged at f26d51d969803a6fecff5e85ba47517568e56710 and 6896646aaa34a4b35b06f86dc1a48d3f7cd4728d; live heading and illustration verified capture 32727256703e414b80981d1839541567. Protected base 43c6adff5ce4d72550c312223b04de3128d8df27. The objective is to determine when eliminating unresolved microscopic dynamics merely changes a coefficient and when it changes the form of the reduced law. The result is a necessary and sufficient criterion for the normalized scalar equilibrium covariance to have an exponential limit, not a theorem of Markovianity for all observables or a proved interacting bilayer hydrodynamic limit.

## 1. Exact weighted spectrum of the eliminated current

Retain WP53–54's canonical conservative bilayer and a fixed nonzero Fourier wavevector k, normalized real density mode Z_n of variance one. In the finite equilibrium mean-zero layer-even Hilbert space, L_n=n^2(-G_n) is the positive diffusive generator. Put P_n=|Z_n><Z_n|, Q_n=I-P_n,

$$
a_n=\langle Z_n,L_nZ_n\rangle,\qquad
R_n=Q_nL_nZ_n,\qquad B_n=Q_nL_nQ_n|_{Q_n}.
$$

B_n is strictly positive on this finite space (a zero-dimensional complement just gives zero memory). Write E_n for its spectral projections. WP54 gives the memory transform and corrected decay coefficient

$$
\widehat K_n(z)=\langle R_n,(z+B_n)^{-1}R_n\rangle,\qquad
d_n(z)=a_n-\widehat K_n(z),\qquad
\widehat C_n(z)=(z+d_n(z))^{-1}.
$$

Here z>0 is a real Laplace parameter in diffusive units, C_n(t)=<Z_n,exp(-t L_n)Z_n>. Define the **inverse-energy weighted current spectral measure**

$$
\eta_n(d\lambda)=\lambda^{-1}
\langle R_n,E_n(d\lambda)R_n\rangle.
$$

Its total mass is <R_n,B_n^-1 R_n>. The Schur variational formula implies

$$
0\le \eta_n((0,\infty))\le a_n,\qquad
d_n(z)=a_n-\int\frac{\lambda}{z+\lambda}\,\eta_n(d\lambda).
$$

The first inequality follows by positivity of the full generator, not by assuming a spectral gap for the compressed generator uniform in n. Unlike the unweighted residual norm ||R_n||^2, this measure has bounded mass at the diffusive scale: WP53's variance floor v_beta>0 and physical bond Dirichlet estimate give

$$
0<a_n\le 2\pi^2|k|^2/v_\beta=:A_\beta(k).
$$

Thus the criterion applies directly to the actual interacting canonical bilayer, without assuming convergence of the susceptibility or bounding the unweighted current variance. The phase-conditioned density covariance agrees exactly with the unconditional covariance by layer exchange, as in WP53. This does not identify any distinct diffusion coefficient between the two symmetric phases.

## 2. A sharp scale-separation criterion

Fix 0<z_1<z_2. The difference of the corrected rates is exactly

$$
d_n(z_2)-d_n(z_1)=
\int\frac{(z_2-z_1)\lambda}{(z_1+\lambda)(z_2+\lambda)}
\,\eta_n(d\lambda).
$$

The integrand is strictly positive at every finite positive rate and vanishes at both endpoints of the compactified positive half-line [0,infty]. For M>1, let m_n(M)=eta_n([1/M,M]). Its contribution is at least m_n(M) times the minimum of the integrand at the two endpoints (the derivative changes sign once, at sqrt(z_1 z_2)). The contribution of all remaining rates is at most

$$
(z_2-z_1)\left[
\frac{\eta_n((0,1/M))}{M z_1 z_2}
+\frac{\eta_n((M,\infty))}{M}\right].
$$

The middle contribution is at most m_n(M), since the integrand is the difference of two numbers in [0,1]. These inequalities give an exact, finite upper and lower certificate for the rate gap. In particular the following are equivalent:

- For every fixed M>1, m_n(M) tends to zero.
- For one fixed pair 0<z_1<z_2, d_n(z_2)-d_n(z_1) tends to zero.
- For every fixed positive pair, the difference tends to zero.
- For one (equivalently every) fixed z>0, the exact regularized current corrector h_n(z)=-(B_n+z)^-1 R_n has norm tending to zero.

For the last equivalence, differentiate under the finite spectral sum:

$$
d_n'(z)=\|h_n(z)\|^2=
\int \frac{\lambda}{(z+\lambda)^2}\,\eta_n(d\lambda).
$$

This integrand has the same positivity and endpoint vanishing. Alternatively d_n is increasing and concave, so the difference quotient between two parameters is bounded between the corresponding derivative values. The uniform mass bound allows the preceding middle-window argument verbatim for the derivative. This is a coupling-weighted criterion: the number of unresolved eigenvalues in a band, or even their individual relaxation times, is not sufficient to decide whether memory survives.

## 3. The three limiting fates of eliminated information

By compactness, along any sequence one can extract a subsequence with a_n convergent to a and eta_n weakly convergent on [0,infty] to a finite positive measure eta. Its total mass is at most a. The function lambda/(z+lambda) extends continuously to this compactification, taking values zero and one at the two endpoints. Therefore for every z>0,

$$
d(z)=a-\eta(\{\infty\})-
\int_{(0,\infty)}\frac{\lambda}{z+\lambda}\,\eta(d\lambda).
$$

The decomposition has three distinct physical meanings:

- Mass escaping to infinite diffusive rate contributes a constant subtraction eta({infty}) from the bare rate. This is coefficient renormalization, equivalently an instantaneous contribution in the limiting memory transform.
- Mass remaining at finite positive diffusive rates contributes a nonconstant transform and changes the form of the reduced covariance law. The limiting time-domain kernel for this part is the positive function integral lambda exp(-lambda t) eta(d lambda), t>0. It is locally integrable because its integral over [0,T] is at most the total mass. The exact limiting convolution equation follows from Laplace transforms or variation of constants, with bare rate replaced by a-eta({infty}).
- Mass escaping to zero diffusive rate contributes nothing at any fixed positive z. It is not necessarily irrelevant at longer physical times. The finite zero-parameter rate d_n(0)=a_n-eta_n((0,infty)) tends along this subsequence to a-eta([0,infty]), whereas lim_{z downarrow 0} d(z)=a-eta({infty})-eta((0,infty)). Their difference is eta({0}). Thus the infinite-volume and zero-frequency limits need not commute.

In all cases d(z)>=0. If there is positive mass at finite positive rates, it is strictly increasing in z. If that mass vanishes, d(z) is the constant d=a-eta({infty})>=0. A positive d produces exponential diffusive covariance; d=0 produces a frozen limit on this scale. Neither case alone identifies the behavior at a longer observation scale. Slow spectral mass may require a different retained description there.

To justify the time-domain statement rigorously, write C_n(t) as the Laplace transform in time of the probability spectral measure of L_n at Z_n. Its first moment is a_n, uniformly bounded, so the probability measures are tight on [0,infty). Their weak subsequential limits have mass one. The exact Schur identity identifies each limiting Stieltjes transform as 1/(z+d(z)); uniqueness of the Stieltjes transform then identifies the limiting covariance. Uniform convergence on bounded time intervals follows from the uniform first-moment Lipschitz bound. In particular, without extracting subsequences, if d_n(z_0) tends to d_* for one z_0>0, then the normalized covariance tends uniformly on compact time intervals to exp(-d_* t) if and only if the middle-window mass vanishes. Conversely exponential convergence implies convergence of the bounded Laplace transforms by dominated convergence and then vanishing rate gaps. This is a necessary and sufficient criterion at the covariance level. An exponential covariance is not sufficient to conclude nonlinear Markov closure, Gaussianity, or conditional prediction equivalence without further hypotheses.

For a fixed k, n^2 lambda_k tends to 4 pi^2 |k|^2; divide a positive d_* by that factor to obtain the candidate effective diffusion coefficient for this covariance. To assert a spatial diffusion law, the coefficients from different wavevectors must agree after this normalization. To assert a Gaussian fluctuation law, higher-order estimates are required.

## 4. Constructive certificates for vanishing memory or persistent memory

At fixed z>0, let g_n be any proposed corrector in the orthogonal complement, and let r_n=R_n+(B_n+z)g_n be its residual. Since h_n-g_n=-(B_n+z)^-1 r_n,

$$
\|h_n(z)\|\le \|g_n\|+\|r_n\|/z.
$$

A vanishing-norm, vanishing-residual approximate corrector therefore certifies that unresolved current memory changes only a coefficient at the diffusive covariance scale. This gives a stronger objective than computing the finite zero-frequency variational value alone. A candidate g_n gives a certified upper coefficient by WP54; the residual squared divided by z bounds its variational error. These statements allow a finite sequence of corrector constructions to produce quantitative convergence evidence, if the scale-uniform norm and residual estimates can be established.

There is also a direct time-domain error. With h=h_n(z) and d=d_n(z), the block equations give

$$
(L_n-d)(Z_n+h)=-(z+d)h.
$$

By the contraction semigroup Duhamel identity, for t>=0,

$$
|C_n(t)-e^{-dt}|\le [1+(z+d)t]\,\|h_n(z)\|.
$$

Indeed the evolved corrected observable differs from exp(-dt)(Z_n+h) by at most (z+d)t||h||; projecting onto Z_n removes its initial correction, and removing the evolved h costs at most ||h||. This certificate is finite and does not use a uniform gap.

In the opposite direction, any witness w_n in Q_n satisfies

$$
\|h_n(z)\|\ge
\frac{|\langle R_n,w_n\rangle|}{\|(B_n+z)w_n\|}
$$

when the denominator is nonzero, by the defining corrector equation and Cauchy-Schwarz. A uniformly positive witness ratio rules out vanishing middle-window mass. Thus a bounded-energy slow current direction with demonstrable coupling to density is a constructive obstruction to the proposed autonomous law. The witness need not itself be an exact eigenvector. This gives the next bilayer research a precise positive and negative target.

## 5. Reduce the remaining static susceptibility problem to one-layer estimates

Use WP54's exact formula with one-layer count law p_j and Y_b=sum_i b_i u_i for a normalized zero-mean Fourier weight b:

$$
\chi_n(k)=2\frac{\sum_j p_j^2\,\mathbb E(Y_b^2|j)}
{\sum_j p_j^2}.
$$

It follows that chi_n(k)<=2 (max_j p_j/c_n) E Y_b^2, with c_n=sum_j p_j^2. The first factor has a useful scale-uniform sufficient bound. In the periodic unconstrained one-layer ferromagnet, condition on the opposite checkerboard class. The remaining m/2 bits are independent with probabilities in [c,1-c], c=(1+A^4)^-1. The conditional characteristic function of their sum has modulus at most exp(-m c(1-c) sin^2(t/2)). Fourier inversion and sin(|t|/2)>=|t|/pi for |t|<=pi give

$$
\max_j p_j\le \min\left(1,\frac{\sqrt{\pi}}{2n\sqrt{c(1-c)}}\right).
$$

If one establishes the additional one-layer estimate Var(|M|)<=V m, Chebyshev implies at least one half of the count mass is in the union of two intervals of total cardinality at most 4 sqrt(2 V m)+6 (a deliberately loose integer bound). Cauchy-Schwarz then gives c_n >=1/[4(4 sqrt(2 V m)+6)]. Therefore max p_j/c_n is bounded uniformly at fixed temperature under this magnitude-variance estimate. A uniform one-layer bound E Y_b^2<=U (for instance from a uniform summable truncated-correlation bound after subtracting the constant ordered contribution, which cancels for zero-mean b) would then give a uniform upper canonical susceptibility, complementing WP53's lower bound. These two additional equilibrium estimates are **not established here**; local phase convergence alone cannot be substituted for them. Nor would the upper bound alone establish convergence of chi_n(k).

By WP51's already established phase-conditioned local convergence, the mean accepted intralayer bond activity mu_n, a bounded local observable, converges to the corresponding pure-phase activity in the sufficiently-low-temperature regime. Its two phase values agree by layer exchange. Positive finite-temperature Gibbs conditional probabilities and rates make the limiting activity positive. Thus susceptibility and the scale-uniform current corrector are the remaining static and dynamic inputs, respectively, in D_bare=mu_n/chi_n(k).

## 6. Exact finite canonical transfer beyond the 4 by 4 reference

To investigate these static inputs without full canonical-sector enumeration, use the one-layer periodic row transfer. Each row r of n binary occupations has horizontal weight A^(number of equal adjacent bits); the vertical transfer from row r to s is A^(n-Hamming(r,s)). The vertical matrix is the tensor product of n copies of [[A,1],[1,A]]. Apply it by n butterfly stages instead of summing over every pair of rows. Fix the first row, propagate, then close the last row back to the first; sum all first rows.

Track three count polynomials for the partition weight, shifted weighted row sum and its square. If a new row has count j and nonnegative shifted marker y, the marked coefficients update by (W,U,V)->(W,U+yW,V+2yU+y^2W), in addition to multiplying by its Boltzmann factor and shifting the count index. Encode all polynomial coefficients in one integer with a bit width exceeding the total possible configuration weight times the largest squared marker and activity denominator. Addition, integer shifts and multiplication give exact coefficients; nonnegative shifted markers avoid cancellation carries. At count j subtract the known uniform marker shift to recover the centered moments. The exact translation identity for the first moment is checked. The canonical collision weighting is then a dot product of count-resolved one-layer coefficients, not a bilayer enumeration.

For the mean accepted horizontal swap activity, fix an active bond in the first row. Group the two bits above it in the second row into four cases; the last row supplies the other two vertical neighbors. The energy change of swapping the bond is determined by the six neighboring bits other than the common bond. Weight the closed count polynomial by its exact acceptance A^d/(1+A^d) with a common integer denominator. Collision weighting with the other layer yields mu_n exactly. For n=4 the susceptibility and mu_n match WP53's independent enumeration identically, not just to floating precision.

For n=4 and n=6 the integer first cosine row markers are (1,0,-1,0) and (2,1,-1,-2,-1,1). Normalize by the cell squared norm n times the row marker squared norm. For n=8 write the cosine as u+v/sqrt(2) with u=(1,0,0,0,-1,0,0,0) and v=(0,1,0,-1,0,-1,0,1). The relation v=(T+T^-1)u and translation covariance imply Var(F_v)=2 Var(F_u), since u has only odd wavevectors in the length-eight direction and (T+T^-1)^2=2 on that support. Thus compute the two exact rational quadratic forms for u and u+v, recover the cross term, and enclose the cosine variance with rational square-root bounds. The activity is independent of this marker. This is a rigorous algebraic enclosure, not an approximate trigonometric weight.

Selected finite results (rounded for readability; the n=8 susceptibility intervals have widths below 5e-19):

| A | n | susceptibility chi_n(1) | activity mu_n | bare mu_n/chi_n(1) |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 4 | 0.5161290323 | 0.2580645161 | 0.5000000000 |
| 1 | 6 | 0.5070422535 | 0.2535211268 | 0.5000000000 |
| 1 | 8 | 0.5039370079 | 0.2519685039 | 0.5000000000 |
| 2 | 4 | 0.3339442230 | 0.0666253322 | 0.1995103602 |
| 2 | 6 | 0.9385307852 | 0.0830907706 | 0.0885328131 |
| 2 | 8 | 1.6606074242 | 0.0857806572 | 0.0516561927 |
| 4 | 4 | 0.0005174849 | 0.0002460237 | 0.4754219618 |
| 4 | 6 | 0.0011959277 | 0.0005544787 | 0.4636389834 |
| 4 | 8 | 0.0021704059 | 0.0009779424 | 0.4505804253 |
| 16 | 4 | 7.4519666e-9 | 3.7252990e-9 | 0.4999081795 |
| 16 | 6 | 1.6767547e-8 | 8.3819418e-9 | 0.4998907446 |
| 16 | 8 | 2.9809633e-8 | 1.4901275e-8 | 0.4998811857 |

At A=2 susceptibility increases by almost a factor of five between side four and eight, while the bare coefficient falls by nearly fourfold. At strong ordering the exact finite susceptibility remains small but changes with side. These are finite static values; none is a corrected diffusion coefficient, and three sizes do not prove a thermodynamic trend or a limiting exponent. The exact 4 and 6 sweep and independent 4 cross-check passed capture 7ef83e93fc394c4ebcbf2899c4d0f7b1. The 8 sweep completed A=1,2,4 before its time limit during A=16 (capture 52d472ff47a542238f3ea7c8fe7bad35); separate A=16 completed successfully capture 03d5a5a58cbc4d06a510bdc2a18a3721. There is no unresolved failed reference case. The scope of the bounded transfer implementation is even sides 4,6,8 and positive integer A; it is not a scale-uniform algorithmic complexity or equilibrium theorem.

## 7. Scientific boundary

The central advance is a necessary and sufficient spectral criterion for the form of a limiting scalar covariance law. It separates fast coefficient renormalization, finite-rate memory and the noncommuting longer-time limit of very slow modes. It supplies constructive corrector and witness certificates and extends the actual canonical static reference to sides 4,6,8. It does NOT decide which spectral alternative holds for the growing interacting bilayer. In particular no finite transfer computation estimates its middle-window current spectral mass; no macroscopic coefficient, nonzero limiting susceptibility, or limiting Gaussian process is established.

Next concentrate on the two one-layer static estimates in Section 5 at fixed sufficiently low positive temperature (with exact source verification if importing a contour estimate), and the positive-parameter corrector construction of Section 4. Use a genuinely growing-system bound or a nonvanishing witness ratio to decide the spectral alternative; do not infer it from a 4 by 4 resolvent. The general spectral projection and resolvent ingredients are classical; the scoped criterion and canonical transfer synthesis remain subject to source-semantic and non-author specialist review. No originality or independent certification assertion.
