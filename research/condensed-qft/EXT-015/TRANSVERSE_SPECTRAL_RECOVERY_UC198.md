# EXT-015 follow-on / UC198 — a transverse record determines the tangency probes

**Candidate theorem.** For the marked quadratic Gaussian/Wick crossing with a fixed compact frequency stage, one unaveraged transverse coefficient recovers the entire source spectrum. It therefore determines the full coefficient at a prescribed real regulator power for every positive integer tangency order of the second edge and every prescribed finite derivative of its normal test. In the higher-tangency regime the coefficient includes a range of logarithmic scales and two endpoint contributions. The endpoint terms can survive when the leading logarithmic window vanishes. These are strong joint comparisons on the stated actual histories.

## 1. Fixed input and normal tests

Use $t=\log(1/\epsilon)\ge1$ and the fixed analytic crossing, labelled slopes and separated embedding of [UC195](MIXED_SPECTRAL_READOUT_AND_SHARED_CONTRACTIONS_UC195.md), blob b1a4bf56c06c19660c1846973c613c50edc12d82. Fix the ordinary real variables $a,v$, compact cutoffs $\eta(a),h(v)$ equal to one near zero, and the independent hidden distribution $T_0(z)$, if present, in the same separated one-dimensional chart. The source is $h(v)f(\log(1/|v|))$ with $f=\widehat\mu$ for a compact frequency distribution of fixed derivative order $m$ on a fixed compact support. Reflection followed by conjugation gives the real form. For a fixed stage,

$$
|f(s)|\le C\|\mu\|(1+|s|)^m
\qquad(s\in\mathbb R).
$$

This follows by testing the distribution against the Fourier exponential and its first $m$ frequency derivatives. The actual sourced histories without normal-test replacement belong to [UC186](SIMULTANEOUS_SPECTRAL_COLLISION_COMPOSITION_UC186.md), blob 214332dd651a15c023defb63ca19761a7b7bc9b0. The two designated differences are $a^2-v^2$ and $v^q$ for an integer $q\ge1$. The physical pair centers are separated, so differences between the pairs are units. The ordinary clean arrangement consists of $a=v$, $a=-v$ and $v=0$.

For a Schwartz normal test $\chi$ and integer $k\ge0$, replace the second positive-regulator kernel by

$$
\epsilon^{-1-k/q}\chi^{(k)}(v/\epsilon^{1/q}).
$$

This is the derivative of order $k$ in the original $v$ coordinate of $\epsilon^{-1}\chi(v/\epsilon^{1/q})$. At $k=0$, $\chi(y)=\kappa_1(y^q)$ gives the actual Gaussian second edge. The normalized tests with other $\chi$ express the chart comparison, and need no assertion that every such test is itself a Wick operator. Let $I_{q,k}^{\chi,\varphi}(\epsilon)$ denote the unsigned ordinary joint pairing of the first crossing kernel with this test, the source and cutoffs, and the fixed smooth pulled-back test $\varphi(a,v,z)$. Restore the actual slope signs on the marked Wick terms. The test bounds will be proved before pairing with $T_0$. The tested output point factor is $\varphi_0(z)=\varphi(0,0,z)$.

Use the profile

$$
H(r)=\int_{\mathbb R}\kappa_1(x^2-r^2)\,dx,
\qquad
G(r)=H(r)-\frac{{\bf1}_{[1,\infty)}(r)}r
\quad(r>0).
$$

It is bounded and $G(r)=O(r^{-5})$ at infinity by [UC171](RELATIVE_NONLINEAR_COLLISION_COMPOSITION_UC171.md), blob 87d0ac7ced97a98dcaf36ba5d77afd22984bbc78. In addition $|H(r)-H(0)|\le C r^2$ for $r\ge0$. Near zero this is differentiation of the quartic Gaussian integral in $r^2$. Outside a neighborhood of zero it follows from boundedness. The test replacement estimate uses $\int|x|\kappa_1(x^2-r^2)dx\le1$, by the substitution $x^2-r^2$.

## 2. The two single-scale regimes and exact spectral recovery

For $q=1,2$ define $C_1(y)=H(0)$ and $C_2(y)=H(|y|)$, and let

$$
B_{q,k}^{\chi}(\tau)=\int_{\mathbb R}\chi^{(k)}(y)C_q(y)|y|^{i\tau}\,dy .
$$

These multipliers are smooth in real frequency, with bounds for every fixed derivative order on compact frequency tests by the logarithmic moments of the Schwartz function. There is the strong expansion

$$
\epsilon^{3/2+(k-1)/q}I_{q,k}^{\chi,\varphi}(\epsilon)
=\varphi_0(z)\widehat{B_{q,k}^{\chi}\mu}(t/q)
 +O\!\left(\epsilon^{1/2}(1+t)^m\right).
$$

Indeed set $a=\epsilon^{1/2}x$, $v=\epsilon^{1/q}y$. The first kernel becomes $\epsilon^{-1}\kappa_1(x^2-\epsilon^{2/q-1}y^2)$. The volume and normal test give the displayed normalization. Replacing $\varphi$ and cutoffs by their point values uses differences bounded by the test seminorm times $\sqrt\epsilon |x|+\epsilon^{1/q}|y|$. This estimate holds globally after harmless bounded smooth extension of the compact tests since the exterior cutoff errors are dominated by these same weights. Integrate the $|x|$ term by the uniform moment estimate and the other term by boundedness of $H$. The growth bound on $f(t/q-\log|y|)$ costs at most $C(1+t)^m(1+|\log|y||)^m$, which is integrable against the needed Schwartz moments. For $q=2$ the remaining $x$ integral is exactly $H(|y|)$. For $q=1$ replacing $H(\sqrt\epsilon |y|)$ by $H(0)$ costs $O(\epsilon |y|^2)$ and thus decreases the stated bound. The same estimates in each fixed hidden derivative order are uniform on its compact stage.

The actual transverse second contraction uses $q=1,k=0,\chi=\kappa_1$. Then $B_{1,0}^{\kappa_1}=H(0)M$, with the nowhere zero Gaussian Mellin multiplier $M$ of UC195. On the scalar tests with $\varphi_0=1$, the whole coefficient at real regulator power zero of the normalized transverse output is the compact distribution $H(0)M\mu$. The exponential gap in the remainder exhibits it as that coefficient, and the one-sided uniqueness of [UC183](COMPACT_SPECTRAL_COLLISION_RECORDS_UC183.md), blob c78a4d532523ff6fbb6be960960e93404021efcb, gives its intrinsic identification. Thus division by the smooth nonzero factor recovers $\mu$ on every fixed support and finite-order stage. For the optional independent hidden block the coefficient measured in all tests is the corresponding joint tensor after its separated embedding. In that case divide on the frequency variable without requiring a recovery of the two factors individually. Ordinary cutoff functions and geometry are fixed throughout the comparison.

A derivative-rapid perturbation in the actual admitted families is also rapid after the physical transverse trace and the actual Gaussian operations at each stated tangency. The physical multipliers and compact slot tests lose only fixed powers. An additional Schwartz normal test in the transverse branch is a test of the actual retained physical difference $v$, with the same finite seminorm losses. For a higher tangency the physical difference is $v^q$. An arbitrary test in the hidden coordinate $v$ may fail to descend to that physical difference. The downstream formulas for arbitrary normal chart tests are maps of the spectrum recovered on the fixed transverse source branch. They require the common source stage and make no descent claim through arbitrary equivalent evaluated higher-tangency histories. Scalar symbols taken after a separate extra average need not have this recovery property.

## 3. Higher tangencies: a range of scales and the endpoint data

Suppose $q>2$ and set $c=1/2-1/q>0$. Put $K(y)=\chi^{(k)}(y)+\chi^{(k)}(-y)$ and

$$
D_K(u)=K(e^{-u})-K(0){\bf1}_{[0,\infty)}(u),\qquad
d_K(\tau)=\int_{\mathbb R}D_K(u)e^{-i\tau u}\,du,\qquad
b_G(\tau)=\int_0^\infty G(r)r^{i\tau}\,dr .
$$

The two multiplier integrals have logarithmic moments of all fixed orders where needed. In the first use Schwartz decay at negative $u$ and a Taylor bound at positive $u$. In the second use boundedness of $G$ near zero and its integrable tail. With $\delta=\min(1/q,c)>0$, the full coefficient at the displayed normalized real power is given by

$$
\begin{aligned}
\epsilon^{1+k/q} I_{q,k}^{\chi,\varphi}(\epsilon)
={}&\varphi_0(z)\left[
K(0)\int_{t/q}^{t/2} f(s)\,ds
+K(0)\widehat{b_G\mu}(t/2)
+\widehat{d_K\mu}(t/q)\right]\\
&+O\!\left(\epsilon^\delta(1+t)^m\right).
\end{aligned}
$$

First replace the joint test and cutoffs by their values. Integrating the $|a|$ replacement error against $\kappa_\epsilon(a^2-v^2)$ costs at most one for each $v$. The $|v|$ error uses $|v|\epsilon^{-1/2}H(|v|/\sqrt\epsilon)\le C$. Both then integrate against $|\chi^{(k)}(v/\epsilon^{1/q})f(\log(1/|v|))|$, giving $O(\epsilon^{1/q}(1+t)^m)$. The same bounds justify omission of $\eta,h$ over the full line since $|1-\eta(a)|\le C|a|$ and $|1-h(v)|\le C|v|$. Test replacement and bounds are taken in each fixed $z$ derivative order before pairing. At this point the explicit normalization cancels the test prefactor, and integrating $a$ and setting $v=\sqrt\epsilon r$ gives the half-line integral of $H(r)K(\epsilon^c r)f(t/2-\log r)$.

In its $G$ term replace $K(\epsilon^c r)$ by $K(0)$. The error uses $\int_0^\infty r|G(r)|(1+|\log r|)^m dr<\infty$ and costs $O(\epsilon^c(1+t)^m)$. The contribution is $K(0)\widehat{b_G\mu}(t/2)$. In the subtracted $1/r$ tail, put $s=t/2-\log r$, then $u=s-t/q$. The term with constant $K(0)$ integrates precisely from $t/q$ to $t/2$. For the residual $D_K(u)$ extend its upper limit from $ct$ to infinity. Its exponentially decaying positive tail costs $O(\epsilon^c(1+t)^m)$, giving the displayed term at $t/q$.

The cumulative term is itself a compact-spectrum coefficient. Indeed it is $t\int_{1/q}^{1/2}\widehat\mu(t\lambda)d\lambda$. Pair the compact test of $\lambda\tau$ against the tensor of $\mu$ and the finite interval measure. The pushforward to a single compact frequency has the asserted finite test order, and multiplication by $t$ is a frequency derivative times a fixed scalar. Thus the whole bracket lies in the UC183 coefficient category and depends continuously on fixed stages, including at zero frequency. This retains more than the leading logarithmic average, because the two endpoint terms are at the same real regulator power.

## 4. Consequences and exact controls

Every displayed chart coefficient is a linear map of the same compact source spectrum. Since the transverse probe recovers that spectrum, composing its inverse on each fixed stage with these coefficient maps gives every subsequent $q,k,\chi$ output claimed here. This is a factorization through one unaveraged chart trace for all the stated tested tangencies. The once-contracted normalized cumulative boundary of UC195 is insufficient, as its cosine-square-root control shows. The exact composition uses the full retained family before extracting the calibrated normal trace. The fixed spectra and finite test operators have the same complete underlined stages and actual rapid relation as their indicated constructions.

For a positive zero-frequency control, take $\mu=\delta_0$, $k=0$, and $\chi(y)=\kappa_1(y^q)$ with $q>2$. Then the normalized leading coefficient grows with $t$ with nonzero coefficient $2\kappa_1(0)(1/2-1/q)$. For a nonzero finite normal term take the same $\chi$ and $k=2$. Now $K(0)=0$, since the Taylor expansion of $\kappa_1(y^q)$ is constant up to order $2q$. The logarithmic interval and first endpoint vanish, but the second endpoint is nonzero. In fact

$$
d_K(0)=2\int_0^\infty \frac{\chi''(y)}y\,dy
=2\int_0^\infty \frac{\chi'(y)}{y^2}\,dy
=-2\int_0^\infty x^{1-2/q}\kappa_1(x)\,dx<0 .
$$

Here the integration-by-parts boundary terms vanish at both ends by $q>2$ and Gaussian decay, and the last substitution is $x=y^q$. This is a finite leading coefficient in a derivative chart control where the classical logarithmic window sees zero. No multiplication of overlapping singular counterterms is involved.

The theorem concerns the fixed quadratic crossing with a compact spectral input and the stated downstream normal tests. It keeps each full coefficient at its prescribed real power for this family. That coefficient may vanish, in which case later real powers can contribute. Further comparison work includes variable source coefficients and cutoffs, simultaneous recovery over several radial and tangential charts, and stability under longer overlapping histories. Good control of the single trace in this geometry does not establish those general assertions.
