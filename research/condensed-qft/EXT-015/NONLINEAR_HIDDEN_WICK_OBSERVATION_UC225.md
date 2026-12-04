# EXT-015 follow-on / UC225 — nonlinear Wick weights on the same hidden Gaussian record

**Candidate theorem.** The moving Gaussian record of UC222 supports actual Wick factors of arbitrary fixed smooth hidden differences on a compact chart. The difference may be nonlinear in the hidden variables and its derivative may vanish. The same observation generally fails for arbitrary fixed Schwartz normal profiles scaled at the common regulator. A finer auxiliary Gaussian observation gives a sufficient record for those profiles.

## 1. Domain

Use [UC222](HIDDEN_GAUSSIAN_WICK_RECORD_UC222.md) without changing its compact distributions $U_\epsilon$, local smooth or conormal parameter graphs, hidden coordinates $z\in\mathbb R^d$, retained physical separation $v$, or physical moving Gaussian observation. Write $G_s$ for hidden convolution of variance $s\epsilon^2$ per coordinate. Restrict the value analysis to a fixed compact external parameter patch. Use the mixed Sobolev orders $B_{m,n}$ of UC222. The proposed factors are fixed derivatives $P_\epsilon^{(j)}(L(p,v,z))$ of the actual Wick propagator, where $L$ is a fixed real smooth difference on a neighborhood of the compact source support. No submersion of $L$ is imposed. Allow smooth unregulated compact-chart multipliers as well. Finite sequences of these factors and partial projections are understood on actual positive-regulator source families with their specified labelled slots.

Insert fixed smooth cutoffs equal to one near the current support in $v,z$ to estimate the multipliers globally. All derivatives of the cutoffs and $L$ needed below are uniformly bounded on the chosen compact chart. At each positive regulator the weights and their fixed mixed derivatives have polynomial regulator bounds by differentiating the actual Gaussian and Wick profiles. Thus the multiplied source is moderate on the original graph. Only value rapidness needs to be checked for the observation, by UC222 and its fixed-order interpolation.

## 2. Fourier estimate for a nonlinear difference

First take a factor $h_\epsilon=A(p,v,z)\kappa_\epsilon^{(r)}(L(p,v,z))$, with $r$ fixed and $A$ a smooth fixed compact multiplier. Let $\widehat h_\epsilon(p,v,\omega)$ be its Fourier transform in $z$. The Gaussian Fourier formula writes each fixed $v$ derivative through order $m$ as a finite sum of integrals with factors

$$
(i\nu)^{r+k}e^{-\epsilon^2\nu^2/2}
  \int e^{i\nu L(p,v,z)-i\omega\cdot z} A_k(p,v,z)\,dz ,
\qquad 0\le k\le m .
$$

Here $A_k$ are smooth compact amplitudes produced by the derivatives of $A,L$. Choose $K\ge1$ controlling $\lvert\nabla_z L\rvert$ on their common compact supports. For $|\nu|\le|\omega|/(2K)$ and $|\omega|\ge1$, divide the inner phase by $|\omega|$ and differentiate it in the direction $\omega/|\omega|$. This derivative has absolute value at least $1/2$ and all its fixed higher derivatives are uniformly bounded. Repeated adjoint integration by parts gives $C_R|\omega|^{-R}$ at every prescribed finite $R$ for the inner integral, uniformly in this region. The repeated derivatives act on known smooth amplitudes and the fixed difference, rather than on the hidden source. On the complementary range in $\nu$ use the absolute amplitude integral and a Gaussian tail. Absorbing half the Gaussian in the $\nu$ integral leaves $e^{-c\epsilon^2|\omega|^2}$. Consequently there are fixed $N_0,c>0$ such that, uniformly for all $v$ derivatives through order $m$,

$$
|\partial_v^k\widehat h_\epsilon(p,v,\omega)|
 \le C\epsilon^{-N_0}e^{-c\epsilon^2|\omega|^2}
       +C_R\epsilon^{-N_0}\langle\omega\rangle^{-R},
\qquad 0\le k\le m .
$$

The trivial Gaussian integral covers $|\omega|<1$ on increasing the first constant. The estimate is uniform for $sL$ with $0\le s\le1$, including differences that are constant. The exponent $N_0$ depends on the fixed derivative orders but does not grow with the number $R$ of integrations. A smooth fixed multiplier alone has the same estimate without any need for the Gaussian term.

## 3. The preserved observation

In hidden Fourier variables multiplication by $h$ is convolution in $\omega$, with multiplier $\widehat h(p,v,\omega)$ on the retained $v$ space. Its $H^{-m}_v$ operator norm is bounded by the supremum of its fixed $v$ derivatives through order $m$. The hidden Sobolev weight ratio between $\xi$ and $\xi-\omega$ costs at most $C\langle\omega\rangle^n$ for any fixed $n$. Use the norm triangle inequality in $\omega$.

On $|\omega|\le\epsilon^{-1}$, inserting the inverse factor for $G_\theta U$ costs at most a constant after retaining the $G_1$ weight, since $|\xi-\omega|^2\le2|\xi|^2+2|\omega|^2$ and $\theta$ can be chosen at most $1/4$. The integral of the multiplier bound and weight costs a fixed power of $\epsilon^{-1}$. On $|\omega|>\epsilon^{-1}$ the Gaussian majorant in Section 2 still permits this same estimate with a smaller fixed $\theta$, chosen using $c$. Indeed
$e^{-\epsilon^2|\xi|^2/2-c\epsilon^2|\omega|^2+\theta\epsilon^2|\xi-\omega|^2/2}$
is bounded by $e^{-c\epsilon^2|\omega|^2/2}$. For the polynomial tail majorant do not invert any heat time. Its contribution is at most $C_R\epsilon^{R-n-d-N_0}\|U\|_{B_{m,n}}$ by the tail integral and contractivity of $G_1$. Together this proves, with one pair of fixed physical orders,

$$
\|G_1(hU)\|_{B_{m,n}}
  \le C\epsilon^{-N_1}\|G_\theta U\|_{B_{m,n}}
        +C_M\epsilon^M\|U\|_{B_{m,n}}
$$

for all desired $M$, by choosing $R$ accordingly. The Gaussian comparison of UC222 makes the first term rapid whenever the original observation is rapid. Moderation of the actual input absorbs the second term. Neither estimate decomposes a summed input into individually rapid representatives. The case of a fixed smooth multiplier follows by exactly the low-frequency step and the polynomial tail bound.

For orders zero and one use the actual Taylor identities of UC222, with prefactors $L^2$ and $L$, respectively. Those prefactors are absorbed into $A$ in the Fourier estimate, and the estimate is uniform in the $sL$ integration. The constant term of $P_\epsilon$ plainly preserves the observation. All higher orders are Gaussian derivatives. Therefore the actual Wick weights preserve the original derivative-rapid Gaussian record on both smooth and resolved parameter graphs. The same liquid descent and the partial projections of UC222 give all finite legal sequences. The moving Gaussian probes themselves still belong to the class, so this enlarges the continuation class for which one and the same record is sufficient and necessary.

## 4. Limits and a finer test for general normal profiles

An arbitrary scaled Schwartz profile can change the observed class. In one hidden coordinate put $t=\log(1/\epsilon)$ and $U_\epsilon(z)=\chi(z)\cos(tz/\epsilon)$ with a plateau compact cutoff. Include a fixed nonzero smooth retained factor if needed. Its Gaussian observation is rapid: in frequency each shifted cutoff transform is centered at $\pm t/\epsilon$. On $|\xi|\ge t/(2\epsilon)$ the Gaussian supplies $e^{-t^2/8}$, and on the complement both cutoff transforms have Schwartz tails at distance at least $t/(2\epsilon)$. The latter estimate can be made rapid at the same weak testing order by increasing the available fixed cutoff seminorm. All mixed graph rows are moderate, so the Gaussian test is rapid in the full relation.

Take the real even Schwartz function $S$ with Fourier transform $\exp(-(1+\nu^2)^{1/4})$. This transform and all derivatives are rapidly decreasing, so the inverse Fourier transform lies in Schwartz space. As a fixed smooth normal weight take $\epsilon^{-1} S(z/\epsilon)$. Its terminal integral against this $U_\epsilon$ equals $\widehat S(t)$ up to a rapid cutoff error after scaling. It decays like $\exp(-\sqrt t)$ and is nonrapid. This is an obstruction in the ambient moderate graph to extending the same single-scale observation to arbitrary Schwartz normal weights. It is not an example against the actual Gaussian/Wick operations above.

There is a sufficient auxiliary graph for such weights. Fix $\delta>0$ and give the moving observation Gaussian width $\epsilon^{1+\delta}$. Fixed relative variations of that width give the analogue of UC222's heat interpolation. For $h=A\epsilon^j S(L/\epsilon)$ with $S$ any fixed Schwartz function and $j$ fixed, the identical Fourier proof with $\widehat S(\epsilon\nu)$ in place of the Gaussian gives an envelope $\epsilon^{-K}(1+\epsilon|\omega|)^{-R}+\epsilon^{-K}\langle\omega\rangle^{-R}$ for arbitrary $R$, after the fixed $v$ derivative losses. At $|\omega|\le\epsilon^{-1-\delta/2}$ the finer inverse-time weight is uniformly bounded after retaining the forward weight. Beyond that threshold the first envelope has $\epsilon|\omega|\ge\epsilon^{-\delta/2}$ and supplies arbitrary decay after the weighted tail integral. The second envelope does too. Thus the finer observation kernel is stable for all these scaled Schwartz weights at fixed physical testing orders. Moderate rows and interpolation apply because the finer width is a fixed power of the original regulator. This defines an auxiliary record with an explicit different scale. Identifying it with physical same-regulator observations would need additional admissible tests.

**Frozen inputs and scope.** UC222 proof blob 2f980d97f19560f81b5616f7ca54483b8a44f4d0. UC219 proof blob 75c03406d33ade30989b9ca27286448cf8a72386. The theorem uses fixed smooth hidden differences on compact sets, actual evaluated positive-regulator families, and the rapid relation of those source images. It gives no multiplication of arbitrary distribution coefficients and no joint finite readout or smooth parameter derivative that was excluded by the earlier graph.
