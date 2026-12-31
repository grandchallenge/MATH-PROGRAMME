# EXT-015 follow-on / UC276 candidate — an obstruction at a moving point collision

**Claim.** Work in ZFC with the actual one-dimensional compact source class of 108, ordinary smooth complete rows of 126, and the original uniform fixed-order rapid relation, on an interval containing zero. There are two actual degree-zero one-slot parameter rows with overlapping support whose exact independent-slot exterior product has no cover-local complete two-slot source lift even modulo that rapid relation. The obstruction already occurs at the labelled split versus joined pair. It also obstructs a weight-preserving Wick product on the entire original domain if its two-slot term is required to represent this actual product. The smooth-center product and the ambient moderate product retain their proved domains.

## 1. Actual inputs and target contract

Use the parameter $q$ near zero and compactly supported single-slot rows

$$
u(q,\epsilon)=\delta_0,\qquad v(q,\epsilon)=\delta_q.
$$

At one slot the partition-conormal condition on old coefficients is vacuous. Each shifted point distribution is a compact R1 family on any fixed compact parameter interval. Its parameter derivatives are translated fixed finite derivatives of a delta. Translation gives continuous values in sufficiently negative fixed Sobolev orders for each derivative, and the regulator derivatives vanish. These are ordinary source rows of 108 and 126. Their exact exterior product in independent physical variables is

$$
F(q,\epsilon)=\delta_0(x_1)\delta_q(x_2).
$$

It is an ambient complete moderate family by the Fourier product estimate in UC147.2. The question is whether a locally represented original whole history agrees with it modulo the original joint rapid rule, uniformly on compact parameter sets. Use ordered slots first. The even invariant average exchanges the slots and will obey the same probe calculations.

At positive regulator write a putative lift as the sum $S(q,\epsilon)+D(q,\epsilon)$ of the two retained partitions by UC073 §2, using finitely many complete stages on one chart near zero. Distinct-block normal regularity for $S$ at the physical diagonal is the finite-order estimate used in UC073 and UC255. In anchor coordinates $x=x_1$, $z=x_2-x_1$, for a fixed compact tangential test $a$ its pairing in $x$ is bounded uniformly in a small normal strip by $C\epsilon^{-N}$ for $q$ in a common compact chart. Only the zeroth normal derivative is needed. For $D$ use a finite jet $\sum_{j=0}^J D_j(q,\epsilon;x)\partial_z^j\delta_0(z)$ at fixed stage, as in 147 and UC073. For the fixed tangential pairing $m(q,\epsilon)=\langle D_0(q,\epsilon),a\rangle$, the prescribed first parameter row gives $|\partial_q m|\le C\epsilon^{-M}$ there. The bound uses the complete stage of each lifted joined history. We use continuity and derivative bounds on those actual positive-regulator stages.

## 2. A uniform contradiction

Choose $a=1$ near zero and choose a compact smooth $\rho$ that is identically one near zero and supported in $[-1,1]$. For $h>0$ small use the actual smooth compact probe $\varphi_h(x,z)=a(x)\rho(z/h)$. The joined part pairs exactly to $m(q,\epsilon)$, since every positive normal derivative of the test at zero vanishes. The distinct part has absolute pairing at most $C h\epsilon^{-N}$. For any fixed order $t$ there is $c(t)<\infty$ with $\|\varphi_h\|_{H^t}\le C_t h^{-c(t)}$. Applying this estimate to the actual rapid difference of the entire lift and $F$ yields a uniform error at most $C_L h^{-c(t)}\epsilon^L$ for every $L$, with one fixed $t$. This step treats corrections that cancel across any histories before taking norms.

Choose an integer $B>M+1$ and compare $q=0$ with $q_\epsilon=\epsilon^B$. Choose an integer $A>\max(B,N+1)$ and set $h=\epsilon^A$. Both parameter values are eventually inside the same compact chart. The exact pairing of $F(0,\epsilon)$ is one. The exact pairing of $F(q_\epsilon,\epsilon)$ is zero because $q_\epsilon>h$. Choosing $L>A c(t)+1$ shows

$$
m(0,\epsilon)=1+o(1), \qquad m(q_\epsilon,\epsilon)=o(1).
$$

On the other hand the parameter row implies

$$
|m(q_\epsilon,\epsilon)-m(0,\epsilon)|\le C\epsilon^{B-M}\longrightarrow0.
$$

This is a contradiction. For the symmetric average, the relative coordinates in the two terms are $q_\epsilon$ and $-q_\epsilon$. Both are outside the probe at the second parameter value and both give one at zero. The same argument works for every collision path with relative displacement comparable to $|q|^r$ for some positive integer $r$, by taking $A>rB$.

## 3. Quantum meaning and exact scope

At total weight two the two-slot exterior component is unchanged by $W^{\pm1}$. The Wick correction is a vacuum component with one power of $\hbar$. Projecting a putative actual product to the classical two-slot term would give the forbidden lift. The obstruction concerns a product natural in the genuine ordinary parameter rows and agreeing with the actual exterior family modulo its original uniform rapid rule. It applies even when corrections may change the partition split and introduce an arbitrary finite sum of admitted joined jets. A single stationary value is weaker, since the product at the coincidence point alone is an allowed joined point jet. The proof uses one moving path and its complete output stage. The enlarged ambient domain, any individual fixed auxiliary Gaussian observation, and meetings of infinite order require separate statements.

## 4. Frozen source dependencies

| Source | Exact blob |
| --- | --- |
| [108 original whole-history domain and rapid rule](MIXED_R1_NORMAL_PROFILE_PUSHDOWN_108.md) | 587c15fd6e24f6e6b14de574ff878221cdbd5cb6 |
| [126 genuine ordinary parameter rows](COMBINED_PARAMETER_LIQUID_REALIZATION_126.md) | 5b05c6147d237ca1d22e4dcbce9262b0f038c163 |
| [147 two-slot jets and normal strip estimates](WEIGHT_TWO_DIAGONAL_JET_COMPARISON_147.md) | 89b3d4a835f3750114e983854585e33d8184cb1f |
| [UC073 actual partition split](FINITE_PARTITION_TENSOR_UC073.md) | 1201a231c6573fd09f71ecb74ceb667398cae58f |
| [UC147 actual exterior product bounds](SCALAR_OVERLAP_QUANTUM_COMPOSITION_UC147.md) | 3146b429b34d3193ca74c725f2874e9d6fb71d6b |
| [UC255 pair-normal regularity](PARTITIONWISE_GAUSSIAN_MOMENT_COMPARISON_UC255.md) | 0dffd742d400cde61dd5099ab607e19f0ea2e73a |
| [UC258 smooth-center overlapping algebra](OVERLAP_COHOMOLOGY_SMOOTH_CENTER_CORE_UC258.md) | eea12a23753c26b80d097bb1f77dc47b9b1 |
| [111 actual Wick transport](RENORMALIZED_QUANTUM_STRUCTURE_111.md) | b7b1e5f970904d6e7de065a4fedd382e212a3022 |

The proof uses an infinite family of shrinking tests and the full fixed-order rapid rule. A finite fixture can exercise the pairing and parity but cannot supply the uniform contradiction.
