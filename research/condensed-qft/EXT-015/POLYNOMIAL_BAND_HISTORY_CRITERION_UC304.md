# EXT-015 follow-on / UC304 — which parameter families can be reused in the completed model?

**Candidate theorem (ZFC).** For the free scalar on the line, the completed history image of [UC285](FACTORIZED_WHOLE_HISTORY_QUANTUM_ALGEBRA_UC285.md) or equivalently [UC294](AFFINE_SOURCE_QUANTUM_ALGEBRA_AND_GLUE_UC294.md), modulo the original uniform rapid relation, is exactly the part of the moderate physical graph satisfying (UC304.1) below. The condition tests outputs. It requires no source decomposition. In particular it classifies the earlier [123](RETAINED_FAMILY_DIFFERENTIABLE_LIQUID_AUDIT_123.md) families that have a representative in this model. A lift uses two auxiliary vertices, one fixed scalar heat stage and completed independent coefficients. This decides membership at the cochain level, before taking cohomology.

## 1. Domain and test

Use the ordinary compatible parameter rows of [126](COMBINED_PARAMETER_LIQUID_REALIZATION_126.md) and fixed real liquid exponent $0<p\le1$. Work locally on a finite-dimensional smooth parameter chart, on a compact box inside a larger chart, shrinking around the point in question. Include a compact profinite coefficient parameter on a common represented cover when present. All bounds are uniform there. Use the actual moderate distribution graph of [UC228](GAUSSIAN_TESTED_QUANTUM_ALGEBRA_UC228.md) with the **unsmoothed** relation of [UC234](BOUNDED_GAUSSIAN_OBSERVATION_TOWER_UC234.md). In this statement take ordinary smooth rows. Each mixed jet has a fixed negative Sobolev order and one polynomial growth bound, both possibly depending on that jet, with the continuous graph witnesses and distributional compatibility. A rapid error has one finite order per jet working for every decay power. Put $D=\epsilon\partial_\epsilon$. Replacing ordinary regulator derivatives by powers of $D$ in either definition is equivalent by the finite triangular relations with polynomial losses.

Fix an arity $n$, a parity component and a common compact support $K\Subset U^n$ for a physical open $U$. Extend by zero to $\mathbb R^n$. Let $P_R$ be Fourier projection to $|\xi|\le R$. At arity zero use the identity on scalars. Work for small regulator $0<\epsilon<1$ as in UC234. An upper cutoff equal to one near zero changes a moderate family by a rapid error. At every finite ordinary parameter depth $r$ require finite nonnegative integers $s_r,A_r$ such that

$$
 \sup_{a,\,|\alpha|\le r}
 \|P_{\epsilon^{-L}}\partial_a^\alpha D^k u_{a,\epsilon}\|_{H^{-s_r}}
 \le C_{r,k,L}\epsilon^{-A_r}
 \quad \text{for every integer } k\ge0,\ L\ge1 .
 \tag{UC304.1}
$$

Here $a$ denotes the ordinary parameter, with the additional coefficient supremum understood. The constants can depend on the resolution $L$ and derivative order $k$. **The physical order and growth exponent cannot.** A frequency test is applied after taking the derivative. There is no differentiation of a sharp moving frequency cutoff.

The statement is local in the parameter and weightwise in the formal completion $w=n+2j$ for $\hbar^j$. At a profinite test it concerns image membership locally on covers, with common represented data as above. No global splitting of the liquid image is claimed. The criterion applies in particular at the coefficient singleton, including germs invisible at every individual parameter value.

## 2. Necessity and invariance under the full error rule

For a completed history, [UC301](REGULATOR_DERIVATIVE_FAMILY_OBSTRUCTION_UC301.md) §1 gives one test order and one growth exponent for all normalized regulator derivatives. Apply the same estimate to the finitely many continuous coefficient derivatives in row $r$ of (126.6). The scalar stage is fixed, and transposition of spatial derivatives and projection has cost independent of $k$. Insert a compact cutoff equal to one near the support and use Sobolev embedding to dominate the finite test norm. This gives (UC304.1) even without $P$. Use maxima for a finite sum. The same argument works uniformly on compact coefficient plots.

If a mixed error jet $e$ is rapid in order $-t$, then

$$
 \|P_{\epsilon^{-L}}e\|_{H^{-s}}
 \le C_{s,t}\epsilon^{-L(t-s)_+}\|e\|_{H^{-t}} .
$$

Thus each fixed band is rapid in any target order. Taking a common exponent and order in (UC304.1) survives addition and subtraction of **every** original rapid error. The full unprojected estimate on a supplied representative would not follow by this argument.

## 3. One rapid correction for all rows

Choose a smooth nonnegative partition $\sum_{m\in\mathbb Z}\theta(t-m)=1$ with $\theta$ supported compactly in $(-1,1)$, obtained by normalizing translates of a bump positive on $[-1/2,1/2]$. Write $t=\log_2(1/\epsilon)$ and $\theta_m=\theta(t-m)$. All $D$ derivatives of the translates are uniformly bounded at each order. Work with $m$ large, discarding finitely many upper scales by a smooth cutoff. All statements about exact equality in this section hold for sufficiently small $\epsilon$.

Choose integers $L_m\to\infty$ sufficiently slowly. On $|t-m|\le1$ take the **constant** bandwidth $R_m=2^{m L_m}$. For each proposed $L_m=j$ this is at most $\epsilon^{-2j}$ when $m\ge2$. For all $r,k\le j$ use (UC304.1) at $L=2j$. Choose increasing thresholds $M_j\ge j+2$ so that their finitely many constants are at most $2^{m-1}$ for $m\ge M_j$. Take $L_m=j$ on $[M_j,M_{j+1})$. The same sequence works for every row and parameter.

Fix a compact smooth cutoff $\chi$ in $U^n$ equal to one near $K$. At arity zero put $\chi=1$. Set

$$
 v=\chi\sum_{m\ge M_1}\theta_m P_{R_m}u .
 \tag{UC304.2}
$$

For any fixed $r,k$, Leibniz, finite overlap, the threshold bounds and continuity of multiplication by $\chi$ imply

$$
 \sup_{a,\,|\alpha|\le r}
 \|\partial_a^\alpha D^k v_{a,\epsilon}\|_{H^{-s_r}}
 \le C'_{r,k}\epsilon^{-A_r-1}.
 \tag{UC304.3}
$$

The finitely many earlier transition intervals have finite constants since their projections have bounded frequency and the original mixed rows are moderate. Every finite band maps each input row continuously into every spatial Sobolev order, so on regulator compacts the construction has genuine continuous mixed jets. Distributional jet compatibility follows by the ordinary product rule.

For a fixed target mixed jet choose one common weak order $-b$ and growth exponent $B$ for all finitely many input jets arising when derivatives hit the partition. Near zero use $\chi u=u$. Each residual term is bounded in $H^{-(b+1)}$ by a constant times $R_m^{-1}\epsilon^{-B}$, since the omitted Fourier tail gains one inverse frequency in this weaker norm. On the active window $R_m^{-1}\le\epsilon^{L_m/2}$. This proves uniform rapidness at that **single** order for all powers. For coefficient plots the tails in the weighted seminorms are uniform, and the finitely many other windows are continuous, giving continuous rapid witnesses. This is one correction of the entire family. Choosing a new representative separately for each requested jet would not suffice.

## 4. Encode the whole corrected family with a fixed heat multiplier space

We give the converse construction for any compact $v$ satisfying (UC304.3) with genuine continuous jets in the indicated orders on positive regulator compacts, allowing a finite common order relaxation per depth. This applies directly to (UC304.2). Localize the upper end smoothly so $v$ vanishes for $t$ below a fixed positive threshold. Use the same partition in $t$. For each relevant $m$ form the period-four smooth function in $q$ given on $[-2,2]$ by

$$
 h_m(a,q)=\theta(q)v_{a,2^{-(m+q)}},
 \qquad
 c_{m,l}(a)=\tfrac14\int_{-2}^2 h_m(a,q)e^{-\pi i l q/2}\,dq
 \quad(l\in\mathbb Z).
$$

Extend the zero region before evaluating this formula. For every $N$, integration by parts and (UC304.3) give

$$
 \sup_{a,\,|\alpha|\le r}
 \|\partial_a^\alpha c_{m,l}\|_{H^{-s_r}}
 \le C_{r,N} 2^{m(A_r+1)}(1+|l|)^{-N}.
 \tag{UC304.4}
$$

The $q$ derivatives only use powers of $D$ with constant factors. The common exponent in $N$ is essential. Fourier inversion holds in the indicated Sobolev space by absolute convergence and scalar testing. The coefficients are supported in the fixed physical compact of $v$.

Introduce independent hidden positions $z,b$, with the second anchored by $\delta_0(b)$. Choose $\rho\in C_c^\infty((-2,2))$ equal to one on $[-1,1]$. Use scalar profiles

$$
 F_l(u)=\rho(\log_2 u)e^{\pi i l\log_2 u/2}\quad(u>0),
 \qquad F_l(u)=0\quad(u\le0).
$$

The multiplier is $F_l((z-b)/\epsilon)$ times fixed physical cutoffs equal to one near all contributing supports. Each profile is supported in a fixed compact annulus in the positive half-line. In the two-vertex heat blowup it is smooth in the relative ratio on that annulus, zero near both omitted ratio ends. Smooth compact localization and pullback by forgetting the retained vertices give one fixed scalar stage of [105](GAUSSIAN_WICK_COLLISION_NORMAL_FORM_105.md) §§7–8. Each stage seminorm is bounded by some polynomial in $1+|l|$, by finite differentiation in the ratio, smooth pullback and Taylor remainder bounds on the fixed compact charts. Equivalently the localized profile map is continuous from smooth functions supported in this fixed annulus. No varying face powers occur.

The raw point mass at $z_m=2^{-m}$ need not make a summable series. At each depth $r$ choose an integer $J>A_r+1$ and replace it by the distribution

$$
 \langle E_{m,J},f\rangle
 = f(z_m)-\sum_{i=0}^{J-1}\frac{z_m^i}{i!}f^{(i)}(0).
 \tag{UC304.5}
$$

Taylor's estimate gives $\|E_{m,J}\|_{H^{-J-1}(\mathbb R)}\le C_J2^{-mJ}$ by one-dimensional Sobolev embedding. All the subtracted terms evaluate to **exactly zero** after multiplication and forgetting, since at $b=0$ the profile vanishes near $z=0$ at each fixed positive regulator. This argument uses the independent point mass in $b$, with no derivative on that anchor.

Lift each $c_{m,l}$ by the compact Fourier map of [UC298](COMPLETED_FACTORIZED_AFFINE_HISTORY_EQUIVALENCE_UC298.md), (UC298.1), to completed independent one-slot coefficients. Use fixed enlarged cutoff supports inside $U$ and allow the common weak order to increase with $r$. In the scalar case the lift is the identity. Tensor this lift with $E_{m,J}$, the anchor and the indicated multiplier, then sum over $m,l$. These auxiliary coefficients are admitted full-cone one-slot Sobolev factors. For a scalar seminorm of growth degree $d$ in $l$ the projective seminorm of the differentiated series is bounded by a constant times

$$
 \sum_m 2^{-m(J-A_r-1)}
 \sum_{l\in\mathbb Z}(1+|l|)^{d-N}<\infty
 \quad(N>d+1).
$$

Complex notation abbreviates real tensors obtained by pairing conjugate frequencies and taking real and imaginary parts. Convergence through $r$ ordinary derivatives is uniform on compact parameter sets and compact represented coefficient tests. The coefficients are genuine $C^r$ rows by the uniform derivative theorem, also continuous in the profinite variable by uniform convergence. The source history is the identity partition, zero outer jets, these same two forgotten vertices and the same fixed scalar stage for every depth. Only finite distribution orders change.

At fixed positive regulator only indices with $|t-m| < 2$ survive. Evaluation gives

$$
 \log_2((z_m-b)/\epsilon)\big|_{b=0}=t-m,
 \qquad \rho(t-m)h_m(a,t-m)=\theta_m v_{a,\epsilon}.
$$

The second identity evaluates the Fourier series on this window. Summing over the translates gives $v$ exactly. The evaluations on whole families agree for every depth, hence so do their common derivatives. This is precisely the cross-row condition of (126.6), while the within-row identities already hold in the coefficient spaces. The origin jets in (UC304.5) were needed to make the rows converge and are invisible under this particular full evaluation. No assertion of coefficient equality across depths is needed.

## 5. Consequences and controls

The construction gives actual local lifts in the complete row stages. On represented compact coefficient covers use the same thresholds for the whole compact set and the continuous rows just proved. Different choices agree after evaluation modulo the original rapid ideal. This identifies the image as a subobject on the stated axes by local lifting and descent. It does not assign a functorial preferred coefficient tensor or assert projectivity of arbitrary profinite tests. Compact projections into disconnected opens fit the cutoffs of UC298. Graded averaging uses finite sums and the signed slot actions. At the empty physical open only arity zero remains. In that case there is no Fourier tail in §3 and the construction represents every scalar satisfying the shared bounds, including the unit, locally near zero. Apply the criterion separately at each total weight with its own stages.

For inputs passing (UC304.1), use these lifts in UC285 §2. All allowed independent exterior products, overlapping Wick operations, marked Gaussian contractions, the differential and their finite composites land back in the tested image. The operations agree with the actual moderate operations modulo the unsmoothed rapid relation. Indeed a rapid factor tensored with a moderate one remains rapid by the fixed-order exterior estimate. A smooth edge and its fixed jets cost only finitely many regulator powers and test derivatives on a compact support. Proper projection has finite test cost there. Leibniz therefore preserves rapidness of the entire difference. This proves compatibility for arbitrary choices of the constructed lifts and for cancellations across presentations. It also gives a test for reentry after any such ambient operation. The established quantum identities and the UC294 gluing result on the completed image transfer by the image identification.

Three controls distinguish the quantifiers.

* The narrow pulses of UC301 fail this criterion. Otherwise §§3–4 would give precisely the local representative contradicted by (UC301.6). This also follows by cutting the tests there to a frequency ball of radius $r_m^{-3}$. For any fixed test order $b$, the discarded $H^b$ norm is at most $C_N r_m^{3N}\|p_m\|_{H^{b+N}}\le C'_N r_m^{N-2b}$, using integer orders. Thus the tail is negligible against each fixed moderate jet. Inside the band the common bound contradicts the same lower estimate by taking $k>A_0+2s_0+1$.
* For $n=0$, a smooth function of $\log_2(1/\epsilon)$ with all derivatives bounded satisfies the criterion even if it has no limit. For example a nonconstant sine is represented by the hidden construction. Its oscillation excludes a finite limiting readout. A constant scalar needs no auxiliary construction.
* Any fixed maximum resolution misses some failures. In the pulse construction (UC301.3–5), replace $r_m^{-2}$ in the **spatial cosine only** by $r_m^{-H}$ with integer $H>\max(2,L_{\max})$. All earlier admission estimates improve in integration by parts and still cost only finite powers per jet. On $|\xi|\le\epsilon^{-L_{\max}}$ the scaled tangential Fourier argument has size at least $c r_m^{1-H}$, uniformly on each active pulse. Schwartz decay absorbs the polynomial band volume and each fixed mixed loss. Yet the matching modulated test has norm $O(r_m^{-H s})$ at every fixed integer order $s$, and the same leading term $C r_m^{1-k}$ follows from the squared cosine. Choosing $k>A+Hs+1$ again excludes every completed lift. Hence no finite list of resolutions suffices.

These statements concern the actual free scalar algebra and its original error rule. The image test does not itself extend the completed algebra to the excluded families, decide a derived comparison on all earlier families, give a general finite subtraction map on the enlarged vacuum or settle unconditional R3.

## Frozen inputs

Protected parent 88296e75599fa118e832828cac7cbe109fdf4e24. The analytic inputs are the following Git blobs.

| Source | Blob |
| --- | --- |
| 105 | a8ce66ff0edec33e2aff299550fca2089d671033 |
| 123 | c5195a38414e3b45dbf75bb89b0db055ce01a5a2 |
| 126 | 5b05c6147d237ca1d22e4dcbce9262b0f038c163 |
| UC228 | bc5ea5fdc7fefcf52d72970fa43d50e67e2c2b18 |
| UC234 | d52ff527b010903fa7af2f2ee1f252629f7fd6c5 |
| UC285 | d5da4345bae3832f9beb6f17ad002e987e1b5431 |
| UC294 | 2e38377cbee82e756c39cbfe759c433358f9b6dd |
| UC298 | 49cb74daf5962307a5885eeab53bcd5e1364fedb |
| UC301 | 07d28716bbab4d81e205bbe0ab22d8345f54bbad |
