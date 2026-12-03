# EXT-015 follow-on / UC192 — slow Gaussian collision records and averaging

**Candidate theorem.** A fixed compact frequency interval and first-order frequency distributions already suffice for the actual Gaussian narrow-edge model to realize every bounded slowly oscillating function of the logarithmic regulator, modulo an error tending to zero. The resulting boundary classes compose under actual disjoint multiplication. For every prescribed sequence of probability averages escaping toward zero regulator there is a bounded actual narrow-edge record on this same stage for which the averages fail to converge. In particular boundedness alone does not extend the old finite-average rule.

## 1. Domain and fixed-stage realization

Set $t=\log(1/\epsilon)\ge1$. Let $SO_+$ be the real bounded continuous functions $g$ on $[1,\infty)$ such that, for every $c<\infty$,

$$
\sup_{|s|\le c}|g(t-s)-g(t)|\longrightarrow0
\quad (t\longrightarrow+\infty).
$$

Only values of $t$ with $t-c\ge1$ are relevant. This is the restricted slowly oscillating function algebra. The translation condition is preserved by sums, products and sup-norm limits. The functions tending to zero form a closed ideal. Use the positive half-line version of the usual slowly oscillating functions. [Gröchenig–Klotz, Section 2.4.2](https://msp.org/apde/2024/17-2/apde-v17-n2-p06-s.pdf#page=6)

Use the scalar narrow-edge sector of [UC183](COMPACT_SPECTRAL_COLLISION_RECORDS_UC183.md), exact blob c78a4d532523ff6fbb6be960960e93404021efcb, and the bounded-function boundary target of [UC189](FILTERED_SPECTRAL_BOUNDARY_UC189.md), exact blob cf0bc97c466bda4a584a67d7c64960c795d2d014. Choose one compact frequency interval $I$ with zero in its interior. Take a nonzero real even smooth function $\eta$ supported in a sufficiently short interval about zero. Let $\chi=(\eta*\eta)/\|\eta\|_2^2$, so that $\chi$ is real, even, smooth, supported in the interior of $I$ and equal to one at zero. With Fourier convention $\widehat f(t)=\int e^{-it\tau}f(\tau)\,d\tau$, put $k=\widehat\chi/(2\pi)$. Then $k$ is a nonnegative Schwartz kernel of integral one by Fourier inversion, since $\widehat\eta$ is real.

Extend $g$ to a bounded real function $\widetilde g$ on the whole line by its constant value at one on the left. Define a compact frequency distribution $\mu_g$ on $I$ by

$$
\langle\mu_g,\varphi\rangle=\frac{1}{2\pi}\int_{\mathbb R}\widetilde g(u)\,\widehat{\chi\varphi}(-u)\,du .
$$

Cauchy–Schwarz with the integrable factor $(1+u^2)^{-1}$ and Plancherel control the $L^1$ Fourier norm by a constant times the $H^1$ norm of $\chi\varphi$ on the full line, bounded by the $C^1(I)$ norm of $\varphi$. This proves a linear continuous map into the same first-order stage for every $g$, with a bound by its sup norm. The support is contained in the support of $\chi$ and reflection followed by conjugation fixes $\mu_g$. Testing against an exponential gives exactly

$$
\widehat\mu_g(t)=(k*\widetilde g)(t).
$$

Thus the transform is smooth and bounded, with bounded derivatives of all fixed orders by the Schwartz kernel estimates. If $0\le g\le1$, the same inequalities hold for this transform.

Take the actual compact hidden primitive $h(v)\widehat\mu_g(\log(1/|v|))$ for the marked narrow-edge difference $v$, with one fixed smooth even cutoff $0\le h\le1$ equal to one near zero. Its bounded representative makes the ordinary pairing well defined. For the unsigned Gaussian pairing, $v=\epsilon u$ gives the actual $F_g(t)$ in the form

$$
\int_{\mathbb R}\kappa_1(u)h(\epsilon u)(k*\widetilde g)(t-\log|u|)\,du .
$$

The fixed slope sign gives the corresponding Wick pairing, or can be absorbed by a fixed real source coefficient. Removing $h(\epsilon u)$ costs an error rapid in $\epsilon$ in all fixed regulator derivatives, by the UC183 tail estimate on a fixed frequency stage. Directly, differentiating the rescaled pairing only gives fixed inverse powers of the regulator, polynomial factors of the rescaled variable, and bounded derivatives of the smoothed coefficient, all on the omitted Gaussian tail. Thus

$$
F_g(t)=(K*\widetilde g)(t)+O(\epsilon^\infty),\qquad
K=k*\mathrm{law}_{\kappa_1(u)du}(\log|u|),
$$

where $K$ is a nonnegative $L^1$ kernel of mass one. For $0\le g\le1$ the actual unsigned edge has values between zero and one already before omitting the cutoff.

For any such $K$, $K*\widetilde g-g$ tends to zero as $t$ tends to infinity. Bounded translations are uniformly small by the defining condition. Translations outside a fixed compact interval contribute at most $2\|g\|_\infty$ times the arbitrarily small tail of $K$. This proves the realization using only one compact frequency support, one derivative order, and the actual narrow edge. Keeping $h$ fixed also preserves a linear sup-norm bound on the actual amplitudes.

## 2. Boundary multiplication and scale

In the quotient $Q=C_b([1,\infty))/C_0([1,\infty))$ one has $[F_g]=[g]$. This identifies the slowly oscillating quotient isometrically with a subalgebra of the bounded boundary classes realized by actual records. Independence of the chosen smoothing kernel and the left extension holds in this quotient. For two disjoint edges with shared regulator the actual composition is scalar multiplication. The class of $F_gF_j$ in $Q$ is $[gj]$ and hence agrees with the class of the realized single-edge $F_{gj}$. Products are actual records by the UC183 construction. This comparison uses a weaker relation than the derivative-rapid relation in the full records. There is no assertion that replacing one full record by a boundary-equivalent one preserves later operations. The linear norm bounds give continuous maps on the complete scalar stages and hence on their underlined liquid realizations, in the same sense as UC189.

Fixed rescaling of the regulator translates $t$ by a constant. Translation acts trivially on this slowly oscillating quotient because its differences belong to $C_0$. The whole boundary class retains more than the common scale invariance of scalar means on it.

## 3. One escaping averaging scheme at a time

Let $P_n$ be any sequence of Borel probability measures on $[1,\infty)$ with $P_n([1,L])\to0$ for every finite $L$. This includes normalized interval averages in $t$, averaging with weight $dt/t$, and evaluation at any prescribed sequence of regulator scales tending to zero. Choose indices $n_j$ increasing and compact intervals $[a_j,b_j]$ as follows. Take $a_j>b_{j-1}+j^2+1$. By escape, choose $n_j$ so that $P_{n_j}([1,a_j))<2^{-j-1}$. Choose a finite $b_j>a_j$ with $P_{n_j}((b_j,\infty))<2^{-j-1}$. Thus $P_{n_j}$ places mass greater than $1-2^{-j}$ in the interval at index $j$.

Take $g$ equal to zero on the even intervals and one on the odd intervals. Interpolate with a fixed smooth step rescaled to each intervening gap, and extend over the initial bounded segment with the prescribed endpoint value. The result is bounded between zero and one, with derivative bounded in the gap at index $j$ by a constant divided by $j^2$. In particular it is slowly oscillating. Its averages along the even and odd selected subsequences tend to zero and one, respectively. Since $F_g-g\in C_0$ and the measures escape, the same is true for the actual edge $F_g$. The entire construction uses the same small frequency support, order bound and cutoff as before. The chosen $g$ can depend on the averaging scheme. This rules out a universal limit by any one such scheme, rather than all possible state selections on the boundary.

For explicit controls independent of the plateau choice, take $g(t)=\cos(\log t)$ on $t\ge1$. A fixed bounded translation changes it by a quantity tending uniformly to zero, and its uniform average on $[1,R]$ has leading real part of $R^{i}/(1+i)$, so it oscillates. For logarithmic-scale averaging use $g(t)=\cos(\log(1+\log t))$. With $s=1+\log t$, the $dt/t$ average becomes an ordinary average of $\cos(\log s)$ and fails for the same reason. The realization gives actual bounded Gaussian records for both examples. When their nonconvergent averages are ordinary interval averages in $t$, the corresponding effective spectral coefficient cannot be a finite measure by the atom formula of UC189. Its first-order normalized symbol vanishes because its amplitude is bounded.

As another test, for the plateau control the evaluations at the two sequences of plateaus have weak-star cluster states in the dual of the bounded boundary algebra. Compactness of the unit ball in the weak-star topology gives the cluster states by subnets. Evaluation limits along points tending to infinity kill $C_0$, remain positive and unital, and give different values on $[g]$. Their restrictions are invariant under the fixed regulator rescaling on the slowly oscillating algebra because its action is the identity there. Thus scale invariance, positivity and the unit do not fix a scalar value on this subalgebra. This construction makes no uniqueness or existence assertion for invariant extensions to additional operator structures.

## 4. Consequence for the programme

The normalized graded boundary of UC189 and the full compact-spectrum records of UC186 remain valid. The result identifies a whole bounded algebra present in actual collision histories for which a universal one-window averaging mechanism cannot give finite scalars. It does not obstruct the earlier physical readout on its controlled domain. The additional comparison needed for the larger class is to retain this boundary algebra as a physical output and characterize which specified quantities admit a canonical scalar extraction compatible with the operations. A single classical limit or a fixed choice of logarithmic averaging scale cannot provide the universal comparison.
