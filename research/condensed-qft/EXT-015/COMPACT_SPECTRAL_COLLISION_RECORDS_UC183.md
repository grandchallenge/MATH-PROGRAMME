# EXT-015 follow-on / UC183 — compact spectra through one analytic crossing

**Scope.** Same one-dimensional Gaussian/Wick free scalar and normalized Gaussian as [UC171](RELATIVE_NONLINEAR_COLLISION_COMPOSITION_UC171.md), blob 87d0ac7ced97a98dcaf36ba5d77afd22984bbc78, and [UC180](OSCILLATORY_COLLISION_RECORDS_UC180.md), blob 482ae5d0ee04c0c04dc55f784844a0ac021fde8d. This is a scalar pairing after one specified contraction, with a fixed compact physical cutoff and parameter test. It also proves exterior composition of the resulting scalar records over the common regulator. Full chartwise closure of related histories and a universal finite readout are separate questions.

## 1. Inputs and records

Set \(T=\log(1/\epsilon)\) and use a compact distribution \(\mu\) in a real frequency variable \(\tau\). Conjugation followed by reflection fixes \(\mu\). On each stage its support lies in a fixed compact interval and it has a fixed finite derivative estimate \(|\langle\mu,\phi\rangle|\le C\|\phi\|_{C^m}\) for tests on a fixed neighborhood. Use the source
\[
h(v)g(\log(1/|v|)),\qquad
g(t)=\langle\mu,e^{-i\tau t}\rangle,
\]
with \(h\) smooth, compact, even and equal to one on \([-d,d]\). It is real and locally integrable because \(|g(t)|\le C'(1+|t|)^m\). The same estimate holds in each fixed \(t\)-derivative order, with a suitable constant.

A record is an actual family with an expansion by real regulator powers \(\alpha\) from an index set bounded below and finite below every real order. The coefficient at a real power has the form \(\widehat{\mu_\alpha}(T)\) for a compact distribution, including derivatives of point masses. Remainders after all terms below a real threshold are bounded by that threshold's regulator power times a fixed polynomial in \(T\); one can below any threshold trade the polynomial for an arbitrarily small loss in its real exponent. In this draft the remainder claim concerns scalar seminorm and uniform bounded subsets of a fixed input distribution stage. It does not assume strong joint outputs in extra integrated parameters.

The unsigned narrow-edge pairing with difference \(v\) gives \(\langle\mu,e^{-i\tau T}M(\tau)\rangle\) modulo rapid Gaussian tails. After scaling \(v=\epsilon u\), the error is an integral over \(|u|\ge d/\epsilon\). Testing \(\mu\) uses at most \(m\) frequency derivatives, which supplies a factor bounded by a polynomial in \(1+T+|\log |u||\), and the Gaussian tail absorbs it. \(M(\tau)\) is the smooth Gaussian logarithmic moment of UC180.3. Multiplying \(\mu\) by \(M\) preserves compact support and fixed finite order. The actual slope contraction restores its fixed minus sign.

## 2. The genuine crossing

Use the difference \(a^2-v^2\) and its UC171 parameter test, equal to one when \(|a|\) is at most twice the radius of the support of \(h\). Take the unsigned contraction, with the one fixed slope sign reinserted for the actual Wick contraction.

For the UC171 profile \(F(s)\), expansion of \((1+x/s^2)^{-1/2}\) through degree \(2N+1\) on \(|x|\le s^2/2\) gives
\[
F(s)=\sum_{n=0}^{N}c_n s^{-1-4n}+O(s^{-5-4N}),
\qquad c_n={-1/2\choose 2n}\int x^{2n}\kappa_1(x)\,dx .
\]
Odd moments vanish. The positive discarded tail is Gaussian-small. The negative discarded tail has an integrable square-root singularity at \(x=-s^2\), and its integral is bounded by \(O(s)e^{-s^4/8}\). The coefficient \(c_0=1\).

Put \(H_N(s)=F(s)-{\bf1}_{s\ge1}\sum_{n=0}^N c_n s^{-1-4n}\) and \(B_N(\tau)=\int_0^\infty s^{i\tau}H_N(s)\,ds\). \(B_N\) is smooth by absolute logarithmic moments at both ends. In the pairing with \(\mu\), the cutoff in \(a\) can first be omitted rapidly by the quartic Gaussian tail and the finite-order derivative estimates. Then rescaling \(a\) and \(v\) by \(\sqrt\epsilon\) gives
\[
2\langle\mu,e^{-i\tau T/2}B_N(\tau)\rangle+
2\sum_{n=0}^N c_n\epsilon^{2n}
\left\langle\mu,\int_{\sqrt\epsilon}^\infty h(r)r^{i\tau-1-4n}dr\right\rangle
+O\big(\epsilon^{2N+2}(1+T)^m\big).
\]
The error comes from replacing \(h(\sqrt\epsilon s)\) by one in the \(H_N\) integral. For \(s\ge d/\sqrt\epsilon\), the tail bound \(s^{-5-4N}\) integrates to \(O(\epsilon^{2N+2})\), with at most \(m\) powers of \(1+T\) from differentiating \(e^{-i\tau T/2}s^{i\tau}\).

For \(n\ge1\), put \(\lambda_n=i\tau-4n\) and set \(J_n(\tau)=\int_d^\infty h(r)r^{\lambda_n-1}\,dr\). Below \(d\) the integral is elementary and yields
\[
2c_n\epsilon^{2n}\langle\mu,J_n+d^{\lambda_n}/\lambda_n\rangle-
2c_n\langle\mu,e^{-i\tau T/2}/\lambda_n\rangle .
\]
The second term is absorbed into the order-zero coefficient. Indeed \(B_N=B_0+\sum_{n=1}^N c_n/\lambda_n\) by direct integration. The successive truncations are thus compatible.

At the resonance \(n=0\), choose a real even smooth compact cutoff \(\chi\) equal to one near zero. Define the compact distribution \(\nu\) by
\[
\langle\nu,\phi\rangle=\left\langle\mu,\frac{\phi(\tau)-\phi(0)\chi(\tau)}{i\tau}\right\rangle .
\]
The divided smooth test is bounded in \(C^m\) by \(C^{m+1}\) on fixed compacts, by the integral Taylor remainder near zero and the inverse distance bound elsewhere. This construction is continuous between the declared stages, preserves the real conjugation condition, and \(i\tau\nu=\mu\). Its support lies in \({\rm supp}\,\mu\cup\{0\}\). Any two choices differ by a multiple of \(\delta_0\), since a test vanishing at zero is divisible by \(\tau\). The resonance term is
\[
2\big\langle\nu,d^{i\tau}-e^{-i\tau T/2}\big\rangle
+2\langle\mu,J_0\rangle .
\]
Here \(J_0(\tau)=\int_d^\infty h(r)r^{i\tau-1}\,dr\). The choice of \(\nu\) cancels in this expression. Including the \(H_0\) term, the order-zero coefficient is a Fourier transform of a compact distribution under dilation by \(1/2\), plus a constant. All higher terms \(\epsilon^{2n}\) have the constant coefficient displayed above. This is a full real-power expansion in the declared sense, with the entire transformed distribution retained at power zero.

## 3. Uniqueness and exterior composition

A Fourier transform of a compact distribution which decays exponentially on the positive real half-line must be zero. In fact the Cauchy transform is \(\langle\mu,(\tau-z)^{-1}\rangle=i\int_0^\infty e^{izt}\widehat\mu(t)\,dt\) for \({\rm Im}\,z>0\), using finite derivative estimates for absolute convergence. Exponential decay extends that Laplace integral below the real axis. Outside the compact support it agrees with the original Cauchy transform by continuation across a real interval. In the connected lower part of the extended strip it agrees by the identity theorem. The distributional jump of the Cauchy transform across the real line is \(2\pi i\mu\), since the difference along horizontal lines is \(2\pi i\) times convolution with the Poisson kernel. The extension therefore gives \(\mu=0\).

For two putative expansions of the same family, divide by the smallest real power with differing coefficient. The next term and the fixed polynomial prefactors give exponential decay of that Fourier transform as \(T\to+\infty\). This is impossible unless that coefficient vanishes. The argument also kills the coefficients of a rapid difference. The inequality between exponents can be taken at a real threshold strictly between the leading two, including when there is only one term.

Exterior products of scalar records over the same regulator multiply their coefficients by compact-distribution convolution. On fixed supports the convolution has the usual derivative bound from tensor pairing. Real exponent supports add and are still locally finite and bounded below. For any given target accuracy the truncations can be taken high enough to absorb each other record's fixed polynomial loss in \(\epsilon^{-1}\) and \(T\); this proves the expansion of the actual product, including both truncation remainders. These estimates apply to the values of generic expansions. For the original rapid relation, restrict to finite sums and products of the actual narrow-edge and crossing records, together with their rapid perturbations. On each generator there is a bound at every fixed regulator derivative order. Indeed \(\sup_{L\in\mathbb R}|\partial_\epsilon^j\kappa_\epsilon(L)|\le C_j\epsilon^{-1-j}\) by differentiating the scaled Gaussian. The physical source has uniformly bounded \(L^1\) norm on its fixed frequency stage and the parameter test has compact support. Finite sums and products preserve polynomial derivative bounds by Leibniz, so every derivative of a rapid difference multiplied by such a record is rapid. This proves congruence on the generated domain. The derivative restriction is essential. The value-flat family \(U_\epsilon=e^{-1/\epsilon}\sin(e^{3/\epsilon})\) has a zero expansion of values. The factor \(e^{-1/\epsilon}\) is rapid in all regulator derivatives, but the derivative of \(e^{-1/\epsilon}U_\epsilon\) grows exponentially along \(e^{3/\epsilon}=2\pi n\). Pure finite frequencies are the point-mass subclass, and the original polynomial log degrees correspond to their finite derivatives.

## 4. Hostile controls and the remaining question

For the jump density \(i\,{\rm sgn}(\tau)e^{-|\tau|}\) specified here, put an even smooth compact frequency cutoff equal to one near zero to meet the declared compact stage. Its uncut inverse transform is $2t/(1+t^2)$ by direct integration of the two half-lines. Removing the tail changes \(g(t)\) by a Schwartz function, because that tail is smooth through zero and its derivatives are integrable to all orders. Its cumulative integral in the crossing is convergent. Thus the compactly supported jump still has \(4\log T+O(1)\) at the unsigned crossing. Finite point spectra are inadequate here. For \(\mu=\delta_0\) the choice \(\nu=i\delta'_0\) gives \(T+2[B_0(0)+\log d+J_0(0)]+O(\epsilon^2)\), recovering the old logarithmic divergence. For spectral support away from zero we can choose \(\nu=\mu/(i\tau)\). The two terms at real order zero are then \(2\langle\mu,J_0+d^{i\tau}/(i\tau)\rangle\) and \(2\langle\mu,e^{-i\tau T/2}(B_0-1/(i\tau))\rangle\). This is exactly the UC180 endpoint formula paired with that spectrum. The opposite-frequency example of UC180.3 persists when using point spectra and the shared regulator.

This argument constructs and retains the continuous spectrum on this scalar crossing and on its exterior scalar products. It does not justify a canonical constant-extraction operation on every compact distribution spectrum. In particular the formal atom-at-zero rule is only intrinsic on a sound subcategory where that operation has been defined and proved continuous for the required parameter families. For general Gaussian/Wick configurations, the unproved step is a resolved-chart pushforward estimate uniform in all spectral test derivatives on fixed compact stages, with a compatible choice for simultaneous resonances. Those choices must recover the same actual family on overlaps and respect legal nested and disjoint groupings. The single-resonance division identity above is the mechanism to test there.
