# EXT-015 follow-on / UC325 — sharp resolution for all continued scalar calculations

**Candidate theorem (ZFC).** For the one-dimensional free scalar, two joint inputs give the same scalar class after every continuation specified below exactly when their original-width Gaussian observations agree. There is a sharp frequency test for this equality. The finite lists of [UC322](MOVING_FINITE_FOURIER_PRESENTATION_UC322.md) need only reach beyond every constant multiple of the inverse width times the square root of its logarithm. This preserves every such scalar answer. Full intermediate recovery still requires the stronger UC322 threshold.

## 1. What can be measured?

Use the joint model $E$ of [UC307](JOINT_SCALAR_EXTENSION_UC307.md), fixed real liquid exponent $0<p\le1$, ordinary smooth parameter axes and common compact physical stages on open $U\subset\mathbb R$. A scalar answer is a class of $E_0$, with the original uniform rapid relation on the whole family. It may depend on width, parameters, coefficient plots and formal order. No limit at zero is taken.

Compare inputs in each finite arity and parity sector before taking quantum boundaries. Allow finite compositions of the following maps, retaining the same regulator throughout:

* ordinary parameter pullback and differentiation, adjoining new ordinary parameters, scalar operations and support inclusions,
* linear combinations, graded permutations and independent exterior products with arbitrary joint entries, including coincident physical supports,
* the free differential $d$, the Gaussian contraction $\Delta$, the Wick contraction $B$, and thus $Q$, Wick transport and Wick products at fixed weight,
* projection to arity and parity sectors and reading the scalar component.

Use the conventions of [111](RENORMALIZED_QUANTUM_STRUCTURE_111.md), including the even–odd Gaussian and even–even Wick pairings. The test includes extra **moving** independent one-slot probes with centres in $U$. All ordinary and coefficient variables are retained jointly, allowing common pullbacks. For labelled inputs allow the corresponding labelled operations. On graded symmetric inputs the proof will use only symmetrized products and the summed contractions. Weights and formal coefficients can be read separately. At the empty open only scalars remain. Arbitrary multiplication in a shared singular variable and access to auxiliary finer-width observation maps are outside this list.

For a compactly supported difference $u$ of arity $n$ put

$$
 (G_\epsilon u)(y)=
 \left\langle u_\epsilon(x),\prod_{i=1}^n
          \kappa_\epsilon(y_i-x_i)\right\rangle,\qquad
 \kappa_\epsilon(v)=\frac{e^{-v^2/(2\epsilon^2)}}{\sqrt{2\pi}\epsilon}.
 \tag{UC325.1}
$$

Suppress parameter and coefficient variables. Use the identity at arity zero. Equality in this observation means rapidness through all mixed derivatives, including derivatives of the centres, locally on compact parameter and centre charts with the represented coefficient supremum. Write $D=\epsilon\partial_\epsilon$. Ordinary regulator derivatives give the same rapid condition by triangular conversion.

**Claim.** The kernel of (UC325.1) is the largest compatible equality for these operations keeping the original equality on scalars. This applies to the actual liquid image of $E$, weight by weight.

**Sufficiency.** The observation on $E$ is the restriction of the moderate observation of [UC228 §§1–3](GAUSSIAN_TESTED_QUANTUM_ALGEBRA_UC228.md). Its derivative-rapid kernel is stable under these independent operations. In particular the exterior Gaussian test factors, spatial derivatives commute with convolution, and Gaussian and Wick multiplication followed by deletion preserve the kernel by the hidden-variable multiplier and projection estimates of UC222 and UC225 used there. These estimates include the actual $P_\epsilon=(|\cdot|/2)*\kappa_\epsilon$, including its low frequencies. The centre tails away from a compact neighborhood of the support are rapid in every fixed test norm. These properties apply on compact represented plots and descend through the actual quotients. Ordinary jets and pullbacks preserve the observation relation by differentiation and the chain rule. Hence the observation is compatible, and it is unchanged scalar equality in arity zero. Induct through the finite expression, replacing one input at a time.

**Separation by scalar calculations.** A unit point distribution at a varying centre $y$ is a completed family in either parity. Locally its derivatives through depth $r$ have a common negative order and all positive $D$ derivatives vanish, so [UC304](POLYNOMIAL_BAND_HISTORY_CRITERION_UC304.md) applies. For a labelled input, pair each slot with its own complementary point and delete both slots. The scalar result is (UC325.1) up to a fixed sign. The centres are independent new coordinates on $U^n$, which allows uniform testing on compact patches.

For clarity, the same experiment is available in the graded symmetric algebra. For a homogeneous input $F$ and one point probe $v$ use

$$
 T_v F=\Delta(F\,v)-(\Delta F)\,v ,
$$

where juxtaposition is the independent graded symmetric product and $\Delta v=0$. With the summed-pair convention of 028 and 111 only contractions with the new slot remain. Take an input with $r$ even and $s$ odd slots. First use $r$ odd probes to remove the even slots, then $s$ even probes to remove the odd slots, in a fixed order. When the new odd slot is paired, moving it across the old odd slots gives the same sign for every even choice. When an old odd slot is removed, the alternating sign for its position is exactly compensated by alternation of the input in its odd variables. In the normalization identifying the sector with a separately symmetric and alternating kernel by the graded averaging of an ordered even-then-odd list, the result is (UC325.1) times $r!s!$ and an overall sign. Indeed at each step all choices give the same signed term after relabelling the removed variable, and the numbers of choices run down from $r$ and $s$. This calculation uses permutation identities of the kernels and works for arbitrary correlated distributions. No expansion in algebraic pure tensors is needed.

Thus a compatible identification forces the entire centre-dependent scalar difference to be rapid. The test on $U^n$ suffices by the compact support and Gaussian tails as in UC228 §1. The experiment is a finite combination of actual liquid maps on the joint model with added parameters. It works over each compact projective coefficient test and on the represented covers of UC099 §1 and 126. Hence it separates the indicated quotient as an image in the liquid heart. Testing each fixed centre separately would not justify the conclusion about joint classes.

## 2. The exact band test

Fix a cube $Q$ of side $2\pi c$ and a compact cutoff $\chi$ as in UC322, equal to one near the chosen support in $U^n$. Use the coefficients $c_\ell$, characters $e_\ell$ and indices $\rho_\ell=1+|\ell|_\infty$ there. For $0<\epsilon<e^{-1}$ set

$$
 H(\epsilon)=\epsilon^{-1}\sqrt{\log(1/\epsilon)} .
$$

In positive arity, a compact moderate difference is zero under (UC325.1) if and only if at every mixed row, for every constant $M>0$ and every decay power $N$,

$$
 \sup_{a,\ \rho_\ell\le M H(\epsilon)}
 \left|c_\ell(\partial_a^\alpha D^k u)\right|
 \le C_{\alpha,k,M,N}\epsilon^N .
 \tag{UC325.2}
$$

Use the joint coefficient supremum and local parameter boxes throughout. One may equivalently take positive integer $M$ and nonnegative integer $N$. The band is applied after differentiation.

**Necessity.** The unperiodized Gaussian observation and its mixed derivatives are rapidly small in $L^1$ of the centres. On a compact neighborhood use (UC325.1) and outside it transpose the kernel with a compact support cutoff. Every prescribed derivative costs only polynomial factors against an integrable Gaussian tail separated from zero, even after using the finite order of a given input row. Thus its Fourier transform and all indicated derivatives are uniformly rapid. At $\xi=\ell/c$ the transform is

$$
 |Q|\exp(-\epsilon^2|\xi|^2/2)c_\ell(u)
$$

with the unnormalized Euclidean transform. In the band the reciprocal multiplier and every fixed $D$ derivative of it have at most polynomial cost in $1/\epsilon$, since $\epsilon^2|\xi|^2\le n M^2\log(1/\epsilon)/c^2$. Differentiate at fixed frequency, then restrict. This proves (UC325.2).

**A tail estimate.** For any fixed number of centre derivatives $\gamma$ and normalized width derivatives $k$, for $\rho_\ell\ge2$, some $a_0>0$ and any $P$ there is a bound

$$
 \|\partial_y^\gamma D^k G_\epsilon(\chi e_\ell)\|_\infty
 \le C_{\gamma,k,P}
 \left(\epsilon^{-|\gamma|}e^{-a_0\epsilon^2\rho_\ell^2}
             +\rho_\ell^{-P}\right).
 \tag{UC325.3}
$$

Here the argument of $G$ is stationary. In Fourier space the integrand is a constant times $\xi^\gamma$ times a polynomial in $\epsilon^2|\xi|^2$ times $e^{-\epsilon^2|\xi|^2/2}\widehat\chi(\xi-\ell/c)$. For $|\xi|\ge|\ell|/(2c)$ absorb the polynomial and spatial powers into part of the Gaussian and integrate the translated transform in $L^1$. On the complement the transform is Schwartz at distance at least $|\ell|/(2c)$ from its peak. Increase the decay order to absorb the spatial factors and volume, since the polynomial times Gaussian stays bounded. This proves the estimate with constants independent of the mode. A fixed exceptional mode costs only a polynomial in $1/\epsilon$.

**Sufficiency.** Expand $u=\sum_\ell c_\ell(u)\chi e_\ell$ by compact Fourier inversion. For a desired observed row take common moderation bounds $C\epsilon^{-A}\rho_\ell^b$ for the finitely many coefficient rows produced by Leibniz. For $\rho_\ell>M H(\epsilon)$ the sum of the two terms in (UC325.3), including those factors, is at most a constant times

$$
 \epsilon^{-A-|\gamma|-b-n+a_0 M^2/2}
       +\epsilon^{-A}(M H(\epsilon))^{b+n-P}
 \qquad(P>b+n).
 \tag{UC325.4}
$$

Indeed use half the exponential at the threshold, and sum the remaining Gaussian with polynomial weight by lattice shells. The second estimate follows by the same shell count. Choose $M$ and then $P$ large enough for the requested power. In the remaining band the number of indices and the derivative costs per wave are polynomially bounded, so (UC325.2) gives the requested decay there as well. The split only estimates an already differentiated series. On positive regulator compacts the same bounds give absolute convergence of every prescribed derivative by increasing $P$. This proves sufficiency. The argument also shows that any moderate sequence satisfying the band decay synthesizes to a Gaussian-null entry after a smooth compact cutoff, without a localization assumption.

## 3. How much to send at each width

Use the same smooth plateau partition and finite masks $\lambda_\ell$ as in UC322 §1, but now with arbitrary finite $R_m\ge1$. Keep the upper cutoff convention there. A budget means the last **index**, not the number of multidimensional tuples. Write $A_R$ for masked analysis and $J$ for synthesis on a cube with cutoff. Then the following is necessary and sufficient for universal preservation of the scalar answers of §1 by these lists:

$$
 \frac{R_m}{2^m\sqrt m}\longrightarrow+\infty .
 \tag{UC325.5}
$$

This condition is on the whole schedule, including all subsequences. For sufficiency we use the reanalysis rule of UC322. For necessity we allow a decoder with access to the whole array modulo the original array rapid relation of UC322.2. The result does not bound other encodings or decoders that exploit arbitrarily amplified raw numerical leakage.

**Admissibility with shorter lists.** For any schedule $J A_R u$ is moderate, since each masked coefficient and derivative has the original polynomial frequency cost by the uniform $D$ bounds of the mask. Summing with a weaker physical order after the cutoff as in UC322 §3 incurs no factor depending on the number of active modes. At each fixed ordinary jet, the supplied input in $E$ has coefficients satisfying UC322.3, and masking preserves those estimates. The proof of UC322 §4 that the synthesized jet is completed uses only moderation and those band bounds. It does not require the rapid complement property of UC322.1. Thus $J A_R$ takes joint inputs into joint inputs. This matters when the intermediate calculation has to continue with actual entries of $E$.

Here is an explicit presentation if only scalar continuations are needed. Take the moderate active lists of UC322.2 satisfying the point requirement UC322.3 and localization $z-M_\chi z$ with **band decay** in (UC325.2), using sequence components in place of $c_\ell(u)$. Compare these lists by band decay of their difference. Require the point test on a representative. We do not infer that it is invariant under this weaker comparison. Equivalently first impose the ordinary uniform array quotient and the point condition as in UC322, then take the indicated observational image. The point test on the array before localization is a liquid condition: at each fixed jet the common orders and loss on all polynomial bands are given by a filtered union over $s,B$ of complete graph stages with the extra countable band seminorms (one for each $k,L$), modulo the original rapid errors. Compact coefficient continuity follows with one extra loss by the uniform tail argument and local finiteness on positive compacts. Pull back those subobjects along the individual jet maps and intersect. The band-decay requirement is itself a countable rapid graph using integer $M,N$. The bounded-frequency part on a positive compact uses finitely many indices, and the sup bounds are closed for each requested row. Uniform rapid estimates give continuity in these seminorms by using one further decay power at zero. As in UC322, work locally on common represented coefficient covers and test subobjects by compact projectives.

Under (UC325.5), at each fixed $M$ the mask equals one and all its positive derivatives vanish throughout the band of (UC325.2) for small enough $\epsilon$. Indeed $|t-m|\le3/4$ makes $H(\epsilon)$ comparable to $2^m\sqrt m$. In particular deleting the complement from any moderate sequence changes it by a band-decaying sequence. Convolution by the coefficients of a fixed smooth cutoff preserves band decay. For a target band at $M$ use the source band at $2M$ for the near indices and sum the absolutely summable cutoff coefficients. For the other indices $\rho_{\ell-j}$ is bounded below by a constant times $\rho_j$. Rapid Fourier decay of the cutoff absorbs the polynomial moderation and gives an arbitrarily high inverse power of $H(\epsilon)$ by the shell sum of §2. This argument works at each mixed row. It also reduces the localization test to the active residual $z-\lambda M_\chi z$.

Consequently $A_R u$ passes localization when $\chi$ equals one near the input support. The synthesis of the discarded tail is Gaussian-null by §2, so $J A_R u$ and $u$ have the same observations. Conversely $A_R Jz=\lambda M_\chi z$ agrees with $z$ by band decay. A band-decaying difference synthesizes to an observationally null entry, and a null difference on a compact support analyzes to band decay by necessity in §2. Thus the maps are inverse on the declared quotients, locally and after taking the directed chart comparisons $A'_R J$ of UC322 §3. In this argument inside a chart we use the kernel of $1-M_\chi$ modulo band decay, corresponding to classes fixed by $\chi$ modulo observation. Multiplication by a fixed smooth cutoff preserves nullity by the just proved convolution estimate and §2. Such kernels exhaust all compact inputs on enlarging cutoffs.

All maps used before the comparisons are continuous graph maps on the chosen stages by the bounds above and UC322 §§3–5. Equality of the kernels and images on projective tests therefore gives the asserted liquid comparisons. In particular the construction does not assert that arbitrary quotient-valued points have simultaneous lifts. At each step use the finite matrices (UC322.5) with the shorter masks, with an output cutoff equal to one near the compact output support. They still compute analysis after the actual operation on synthesized inputs. By compatibility in §1 and the new inverse identities, reanalysis can be inserted after every step. Every terminal scalar has exactly the original scalar class, including on parameter families and all formal weights. No complexity estimate for evaluating the compact matrix integrals follows.

## 4. A scalar witness for every failing schedule

If (UC325.5) fails there are $C>0$ and infinitely many $m$ in a set $I$ with $R_m\le C2^m\sqrt m$. Use one even slot, a box $(-\pi,\pi)$ and a compact smooth $\sigma$ supported in a smaller physical interval and equal to one near zero. Take $\beta$ supported in $(-1/8,1/8)$, smooth with $\beta(0)=1$. With $t=\log_2(1/\epsilon)$ set

$$
 j_m=\left\lceil (2C+2)2^m\sqrt m\right\rceil,\qquad
 u_\epsilon(x)=\sigma(x)\sum_{m\in I}\beta(t-m)\cos(j_m x).
$$

There is at most one active term. All normalized regulator derivatives are bounded in $L^2$ with one common exponent zero and constants depending on the derivative. This gives a completed input by UC304 without ordinary parameter variation. On each pulse the only contributing mask translate is the central one. All recorded frequencies are separated from both carriers by at least a constant times $2^m$. By rapid Fourier decay of $\sigma$ the entire masked list is rapid in frequency order zero through every mixed row. Transitions cause no error because the pulses are interior to the plateaus.

Yet the scalar contraction with the odd point at zero at $\epsilon_m=2^{-m}$ is, up to the fixed sign,

$$
 \exp(-\epsilon_m^2 j_m^2/2)+O_N(\epsilon_m^N)
 \qquad\text{for every }N .
$$

Indeed the full Gaussian transform is exact and the cutoff contributes only a separated Gaussian tail. Since $j_m\le(2C+3)2^m\sqrt m$, the leading term is at least $\epsilon_m^{(2C+3)^2/(2\log 2)}$. It is therefore nonrapid. Even one further contraction distinguishes the input from zero. The same counterexample applies to any slower subsequence, regardless of how much is stored at other widths.

## 5. Why both budgets matter

At small widths a choice $R_m=\lceil 2^m m\rceil$ passes (UC325.5) and fails UC322.1. The hidden completed entry (UC322.6) for that schedule survives as an original cochain and has zero Gaussian observation by §3. Thus the comparison is strictly weaker on joint entries, already in the completed sector. Conversely a fixed multiple of $2^m\sqrt m$ fails even for the scalar problem. The distinction is forced by the intended future operations. Testing at the finer widths of UC234 can recover information discarded here. The stronger UC322 lists remain available whenever the original cochain itself must be retained.

This result settles the continuation and resolution question for the declared independent Gaussian/Wick operations. It does not identify the entire moving-input scalar tensor image, give a limiting readout of arbitrary scalar classes, allow unrestricted exact sharing of singular input coordinates or resolve the separate unconditional support comparison.

## Frozen inputs

Protected parent 189c165a0a3b79e667d106d0e20772ccf5f1673d. These Git blobs bind the inputs.

| Source | Blob |
| --- | --- |
| 091 | c517fe1ae46bcaa9f4a3fc0e64381ae8096bfe27 |
| 096 | ee15ed47d90123bdd958dcb4a93cd51b428c1702 |
| 099 | bcdd5328c52361403b54c24c662c336bff4ce7ae |
| 105 | a8ce66ff0edec33e2aff299550fca2089d671033 |
| 108 | 587c15fd6e24f6e6b14de574ff878221cdbd5cb6 |
| 111 | b7b1e5f970904d6e7de065a4fedd382e212a3022 |
| 117 | e95b1155ebb2018a80d2dc559560730fd7ea6594 |
| 123 | c5195a38414e3b45dbf75bb89b0db055ce01a5a2 |
| 126 | 5b05c6147d237ca1d22e4dcbce9262b0f038c163 |
| 138 | de621fb8f1ddd384c2ed0fce5f542068517e69cd |
| UC099 | 8124c1c3d7283c8642536415b8b0064de49781e7 |
| UC105 | 61968c2deae30f0f9d7a9b382b4cfa3c098bfe1c |
| UC228 | bc5ea5fdc7fefcf52d72970fa43d50e67e2c2b18 |
| UC234 | d52ff527b010903fa7af2f2ee1f252629f7fd6c5 |
| UC285 | d5da4345bae3832f9beb6f17ad002e987e1b5431 |
| UC294 | 2e38377cbee82e756c39cbfe759c433358f9b6dd |
| UC298 | 49cb74daf5962307a5885eeab53bcd5e1364fedb |
| UC301 | 07d28716bbab4d81e205bbe0ab22d8345f54bbad |
| UC304 | db1d2f71ced7d928ed92b57c197a5152f498769c |
| UC307 | 251691e28df25f728aae17e5216985af94c31af2 |
| UC310 | b7439adce0151c99fe808dd8930afd52e420e9be |
| UC313 | cf380ec648fc86a668f20d864fe40c0aa7c4e184 |
| UC316 | 2abaa3a9c3c60d4d380412626d5748f3f9a358f7 |
| UC318 | 3eda2e64798db0d388b649185e3b026f9d6db978 |
| UC319 | 472671e639ee499c854a35eb1a782e61f42aa769 |
| 028 | 1d55b85560e0dfb9b112b8b84a4298e58a8866c3 |
| UC147 | 3146b429b34d3193ca74c725f2874e9d6fb71d6b |
| UC213 | 6a25fd2afc927bac058f43548fd074e723a9f1df |
| UC222 | 2f980d97f19560f81b5616f7ca54483b8a44f4d0 |
| UC225 | 6a4b66cca7e9bc5c4e25ae420ad92ac46e1b3c8a |
| UC322 | 3d71674c65e399a838ff4f43f852eef565e86c50 |
| UC324 | 98f4adbf3972bb6d6bc88b927d7145a51d46cd9f |
