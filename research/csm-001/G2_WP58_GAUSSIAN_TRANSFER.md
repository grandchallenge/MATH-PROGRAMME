# WP58 Section 29. Can charge prediction escape into higher Gaussian degrees?

Internal analytical candidate continuing [the transport decision, Sections 15–28](G2_WP58_TRANSPORT_DECISION_20261210.md). Fixed $A\ge1024$. Volume precedes resolution. We study prediction of the normalized first complex wave Z from the initial macroscopic charge field. The result gives a finite witness criterion and a tail estimate. It does not decide whether any witness has nonzero amplitude in this material.

## 29.1 What the Gaussian field sees

Fix a positive time t and take the Section 25 residual $R_n=S_n(t)Z-C_n(t)Z$. Its fourth moments and physical energies are bounded. Along a common subsequence take a joint limit of R and all dyadic patch charges normalized by $n\sqrt{\chi_n}$. This exists after extraction by tightness and countability. Section 28 identifies the charge coordinates with the integrals of mean-zero spatial Gaussian white noise W on the unit torus (the constant spatial mode is removed). Let r be the conditional mean of the limiting residual given W.

For any fixed dyadic grid J, with $T_J$ as in Section 28 and $\mathcal F_J$ the corresponding Gaussian data, we claim

$$
\lim_n\|T_JR_n\|^2=\|\mathbb E[r\mid\mathcal F_J]\|^2 .
$$

Weak convergence alone would permit a predictive signal oscillating from one integer count to the next. We need a physical estimate.

Use integer charge coordinates k omitting the last square, whose charge follows by conservation. For i one of the remaining squares, consider transfers from the last square to i, between sites of one fixed checkerboard color in both layers. Use Section 20.1 rates, divided here by $n^4$ per pair. The total outgoing rate for this direction is

$$
a_+=n^{-4}\Big(\sum_{\rm last}h_a\Big)\Big(\sum_i j_b\Big)
$$

and the reverse rate interchanges h and j. Both differ in L2 by $O_{A,J}(1/n)$ from the same deterministic positive number $a_n$ bounded below at fixed J. Indeed replace each sum by its number of sites times the common finite short-gas mean averaged over the two physical layers. This mean is the same for h and j by complement and layer exchange, and tends to $b_*>0$. The centered sums have second moments $O(n^2)$ by the support covariance bound in either matching phase and regional transfer as in Section 23.3. Include both layers at every selected cell so the centering is orientation independent. Exceptional orientations contribute negligibly by the estimates there. Products use boundedness after division by $n^2$.

Write $m_n(k)=\mathbb E[R_n 1_{\{k(X)=k\}}]$. For any bounded test g of the counts with modulus at most one, detailed balance gives

$$
\left|\mathbb E[R_n(a_+g(k+e_i)-a_-g(k))]\right|
\le \left(\mathbb E\sum_{a,b}n^{-4}h_a j_b|\Delta_{ab} R_n|^2\right)^{1/2}
\le C_A/n .
$$

Here the sum uses the indicated ordered sets and the total rate is at most one. The last estimate is Section 20.1 with an additional $n^{-2}$ in the squared bound. Replacing both rates by $a_n$ costs $O_{A,J}(1/n)$ by Cauchy-Schwarz. Taking the dual supremum gives

$$
\sum_k|m_n(k-e_i)-m_n(k)|\le C_{A,J}/n .
$$

Spread masses uniformly over cells of side $1/(n\sqrt{\chi_n})$. The resulting complex densities have bounded total variation in the derivative sense, since each face contributes its jump times area. They are tight in absolute integral by Cauchy-Schwarz and tightness of patch charges. Thus they are precompact in L1: translation by h costs at most a constant times its length by summing coordinate jumps, so averaging on a fine fixed mesh approximates them uniformly in L1, then truncate to a finite box. Their only possible limit is the Gaussian density multiplied by the limiting conditional prediction, by joint convergence and uniform integrability.

The ordinary spread probabilities converge likewise (use the same argument with 1). Divide the two densities on a further almost-everywhere convergent subsequence. The limiting denominator is strictly positive in free coordinates. For the squared ratio clipped at any fixed height, expectations converge by L1 convergence of the probability densities and bounded convergence against the limiting density. Remove the clipping by conditional Jensen and the uniform fourth moment. This proves the claim, including the full subsequence by uniqueness. For J equal to one the assertion follows by centering.

Consequently

$$
\lim_{J\to\infty}\lim_n\|T_JR_n\|^2=\|r\|^2,\qquad
V(t)=\|r\|^2+\mathbb E|R_\infty-r|^2 .
$$

The first equality follows by density of dyadic steps and increasing conditional projections. The second uses the Section 25 variance and fourth moments. The second summand includes any prediction inaccessible to the limiting spatial charge field.

## 29.2 A bound on spatial frequencies and Gaussian degrees together

Use the real orthonormal sine and cosine basis of nonconstant torus modes. Let $\psi_\alpha$ be the corresponding orthonormal products of normalized probabilists' Hermite polynomials, with finitely supported multi-index $\alpha$. Denote the integer frequency of coordinate j by $p_j$. We prove

$$
\sum_\alpha \left(\sum_j\alpha_j |p_j|^2\right)
|\langle\psi_\alpha,r\rangle|^2
\le C_A\liminf_n\langle R_n,L_nR_n\rangle .
$$

Take a further subsequence attaining the lower limit. The same argument works for any bounded-energy sequence with bounded fourth moments and the specified joint limit. Finite smooth spatial coordinates have the same joint convergence by dyadic approximation: split errors into four strips, use the summable covariance bound for centered charge and Section 23.1 to bound the squared error by a constant times the mean squared weight error. The mean charge vanishes in each matching orientation.

Multiply the pair rates of M in Section 20 by a fixed nonnegative even trigonometric polynomial K of the displacement divided by n, of integral one. Call the resulting operator $M_K$. Put $d(x)$ equal to periodic Euclidean distance from zero. Then

$$
\langle f,M_K f\rangle\le C_A
\left(n^{-2}\sum_{z\ {\rm cells}}K(z/n)(d(z/n)+1/n)^2\right)
\langle f,L_nf\rangle .
$$

For each displacement separately, translate one shortest coordinate path, adding a rung if needed. A bond occurs at most a constant times the path length plus one among the translates. Section 15.2 costs another length plus one. Divide by the pair normalization and by the acceleration in the physical form. This gives the displayed bound with constant independent of K.

On any fixed list of normalized real charge coordinates X of frequencies $p_j$ write

$$
\lambda_j=\beta_*(1-\widehat K(p_j)),\qquad
\mathcal A_K G=\sum_j\lambda_j(x_j\partial_jG-\partial_{jj}G).
$$

For smooth bounded G with bounded derivatives through order three we have

$$
\langle R_n,M_K G(X)\rangle\to\langle r,\mathcal A_K G\rangle,\qquad
\langle G(X),M_K G(X)\rangle\to\sum_j\lambda_j\|\partial_j G\|^2 .
$$

Here are details of the replacement. For a single coordinate expand K into its finite Fourier series in the factorized drift of Section 20.2. For clarity take a complex character p first. In the ordered sum of $h_a j_b(w_a-w_b)$ the term of index l in $K((a-b)/n)$ gives products of empirical sums at frequencies $(p+l,-l)$ and $(l,p-l)$ respectively, multiplied by $n/\sqrt{\chi_n}$ when sums are normalized by $n^2$. A nonzero fixed frequency empirical average has fourth norm $O(1/n)$ by Section 20.2 (the checkerboard shift is also nonzero). Products with neither frequency zero therefore disappear in L2. Replace every zero frequency by $b_*$ by the L4 law there. The zero index yields the usual innovation, while indices $-p,p$ subtract $\widehat K(p)$ times it. Summing colors removes the checkerboard restriction. The Section 19.3 replacement applies equally to each fixed nonzero p: block weight variation is bounded by a fixed multiple of block side divided by n and the same covariance estimates apply. Hence $M_KX_j-\lambda_j X_j$ tends to zero against bounded-energy, bounded-norm tests. This includes R times a first derivative of G by the product difference rule, since each coordinate has uniformly bounded pointwise accelerated squared jump sum.

For the quadratic term the half rate-weighted sum of products of coordinate jumps converges in L2 to $\lambda_j 1_{j=k}$ for coordinates j,k. Indeed expand K and the two weight differences as before, now with no prefactor n. Only pairs of zero frequencies survive, replacing h and j by $b_*$. Equivalently the resulting matrix is $b_*^2/\chi$ times the double integral of K times the two spatial basis differences multiplied together (two colors cancel the half). Orthogonality gives the assertion since $\chi=2s$. Pair jumps are $O(1/n)$ and total rate is $O_K(n^2)$, so the third-order Taylor remainder vanishes uniformly. This proves the two limits by Gaussian integration by parts.

Take K proportional to the product over the two axes of $\cos^{2m}(\pi x_i)$, normalized to integral one. Write $u_m=\int d(x)^2 K(x)\,dx$. Then $(1-\widehat K(p))/u_m\to\pi^2|p|^2$ for fixed p: symmetry gives equal diagonal second moments and zero mixed moment. Outside each fixed neighborhood the mass decays exponentially while $u_m$ is of order $1/m$ by rescaling by $\sqrt m$ and Gaussian domination. Taylor expansion proves the ratio.

Apply energy Cauchy-Schwarz to the two limits, divide the squared inequality by $u_m^2$, then let m grow. With $\mathcal A$ the same Gaussian operator with weights $|p_j|^2$, this yields

$$
|\langle r,\mathcal A G\rangle|^2\le
C_A\liminf_n\langle R_n,L_nR_n\rangle\ \langle G,\mathcal A G\rangle .
$$

Smooth truncation after the Gaussian limit allows every finite Hermite polynomial by Gaussian tail decay. Test with any finite Hermite projection of r and use the Hermite eigenvalues to obtain the asserted sum.

## 29.3 A finite witness and the remaining physical decision

Complement symmetry makes r odd. Its linear projection is zero since translation symmetry allows only the original wave and the regression subtracts exactly that coefficient. In complex Fourier coordinates translation further requires the signed frequencies in a Wick product to sum to the original wave vector. This follows by approximating each torus translation by lattice translations in the joint limit. Thus a nonzero r requires some odd degree at least three. For instance a Wick product of the first wave and the centered squared magnitude of an independent transverse wave is allowed by these selection rules. No nonzero physical coefficient is inferred from symmetry.

Let $r_{\le B}$ retain weights $\sum_j\alpha_j |p_j|^2\le B$. There are finitely many such indices. Apply Section 29.2 to $S_n(t)Z$ itself. Its Gaussian projection differs from r only in degree one. Since $x e^{-2tx}$ is bounded and continuous on nonnegative rates for positive t, Section 25 gives

$$
\|r-r_{\le B}\|^2\le
\frac{C_A}{B}\int x e^{-2tx}\,d\nu(x)
\le\frac{C_A}{2etB}.
$$

This is a theoretical tail bound. No small numerical value of the comparison constant is assumed. In particular if the limiting prediction visible through totals has squared size at least delta, any B above $C_A/(et\,\delta)$ captures at least half that size. A witness coefficient can be evaluated as a two-time correlation of a fixed initial Wick polynomial with the future wave, truncating the polynomial smoothly before taking the volume limit and removing the truncation afterwards. This order needs no uniform high moments of the lattice field.

There are two distinct tests. A finite nonzero odd coefficient would disprove linear prediction on the macroscopic field. Vanishing of all such coefficients would prove linear prediction from that field at the specified lag. It would still allow the second term of Section 29.1 to be positive. For example a normalized sum of two independent stationary Gaussian Ornstein-Uhlenbeck processes with distinct rates has exactly linear conditional prediction given the present sum, but its correlation is the average of two exponentials and its Section 25 variance is strictly positive. This example illustrates the logical distinction only. Neither the actual higher coefficients nor the hidden variance are decided by the estimates above.
