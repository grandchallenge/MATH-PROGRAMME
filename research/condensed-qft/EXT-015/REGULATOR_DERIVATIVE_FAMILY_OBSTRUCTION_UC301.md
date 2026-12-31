# EXT-015 follow-on / UC301 candidate — an original parameter family outside the completed model

**Claim.** A real one-parameter family with two even slots on a nonempty interval belongs to the original joint rule of 123 and has no local representative in the completed UC285/UC294 model modulo the original uniform mixed-jet rapid relation. This holds at the coefficient singleton and parameter zero. The obstruction is an all-orders bound on logarithmic regulator derivatives, independent of the old partition-conormal restriction. The earlier UC055 family itself admits exact coefficient rows in the completed model.

## 1. A shared growth exponent for every logarithmic regulator derivative

Set $D_\epsilon=\epsilon\partial_\epsilon$. In a fixed scalar heat stage of 105 on a compact source patch, there is one finite $A$ such that each spatial order $\alpha$ and every $k\geq 0$ satisfy

$$
\sup_w\bigl|\partial_w^\alpha \epsilon^k\partial_\epsilon^k f_\epsilon(w)\bigr|
\leq C_{\alpha,k}\epsilon^{-A-|\alpha|} Q_{\alpha,k}(f).
\tag{UC301.1}
$$

Here $Q_{\alpha,k}$ is a continuous stage seminorm. The regulator rescaling flow $(\epsilon,w)\mapsto(e^\tau\epsilon,w)$ preserves all linear centers of the heat arrangement in 105.8 and lifts through the successive radial blowups. In normal polar coordinates a diffeomorphism preserving the center acts by a smooth transformation of the angular variables and a smooth positive factor on the radial variable. At later steps the flow preserves the strict transforms and every existing face. Its generator therefore lifts to a smooth b-vector field, meaning a smooth vector field tangent to every boundary hypersurface. The fields $\epsilon\partial_{w_j}$ lift by the translation argument of UC055 §2. The product $\epsilon^k\partial_\epsilon^k$ is $D_\epsilon(D_\epsilon-1)\cdots(D_\epsilon-k+1)$, with the empty product the identity. Applying the lifted spatial fields costs just $\epsilon^{-|\alpha|}$ because they leave the regulator fixed. A fixed scalar stage controls all b-derivatives with the same lower face weights, using a different seminorm at each order. On the compact patch the defining monomial for $\epsilon$ converts these lower weights into one inverse power, as in (UC055.3). This proves (UC301.1), also on the smaller source partition spaces. The geometric argument uses the heat arrangement already fixed by 105.

Consider a compact parameter interval on which a fixed finite UC285 history has a continuous zeroth row. For that row there are finite $A_0$ and an integer $l$ giving

$$
\left|\left\langle
   \epsilon^k\partial_\epsilon^k v_{a,\epsilon},p
 \right\rangle\right|
 \leq C_k\epsilon^{-A_0}\|p\|_{C^l}
 \qquad(k\geq0)
\tag{UC301.2}
$$

uniformly on the parameter interval for smooth tests supported on a fixed physical compact patch. Both $A_0$ and $l$ are independent of $k$. To prove this, transpose the fixed outer derivatives, partition insertion and proper projection onto the test as in (UC285.2). On a pure coefficient the distributional factor is the independent tensor of the original factors, each bounded on compact tests by a fixed finite test order and its negative Sobolev norm. Applying the resulting total finite test order to the source-variable test uses at most that order in (UC301.1), regardless of $k$. The scalar factor contains all regulator dependence. Partition insertion, density, support cutoffs and outer physical derivatives are fixed, so their costs are independent of $k$. The estimate factors through a product of fixed seminorms on the distribution factors and a continuous seminorm on the scalar stage for each $k$. It extends to the complete projective source stage. The bound on each resulting seminorm over the compact parameter interval follows from continuity of the same zeroth coefficient row. Finite sums take maxima of the finite orders and exponents. The regulator derivatives here are derivatives of the entire evaluated family of this zeroth row, which coincides with the actual family for every positive regulator. No separate lift for the higher regulator derivatives is needed.

This is a bound on the physical output. It covers arbitrary alternative presentations, cancellations, independent distribution factors with cross-factor conormals, forgotten vertices and fixed outer jets. UC298 gives equality of actual families with UC294, including on this parameter axis, so (UC301.2) also holds there. Equivalently the additional affine-edge factors in UC294 have the same bound by Gaussian and Wick scaling and the fixed affine chain rule, and the fixed affine output map only changes finite test constants. The same source test works with no retained variables via the scalar unit convention.

## 2. A previously admitted family with narrow regulator windows

Choose two disjoint compact patches inside the physical interval. The retained pair has center $c=(x+y)/2$ near $c_0$ and difference $t=x-y$. One hidden vertex $d$ lies in the second patch. Fix a real even nonzero $\omega\in C_c^\infty(\{1<|t|<2\})$. Fix a smooth real cutoff $b(s)$ supported in $|s|<1/8$ and equal to $e^s$ on a neighborhood of zero. Set $a_m=2^{-m}$ and $r_m=r_*2^{-m^2}$ with $0<r_*<1/4$ small enough for the patches. Choose disjoint parameter bumps $\beta_m$ supported in $|a-a_m|<a_m/8$ with $\beta_m(a_m)=1$ and derivatives bounded by $C_j a_m^{-j}$. Put

$$
b_m(\epsilon)=b\bigl((\epsilon-r_m)/r_m^2\bigr).
$$

Choose disjoint open intervals in the hidden patch with centers accumulating at an interior point and widths comparable to $a_m$. Choose cutoffs $\zeta_m(d)$ with support in these intervals and derivative estimates $C_j a_m^{-j}$. In their plateaus choose nonnegative smooth compact $\eta_m$ of integral one with derivative estimates $C_j a_m^{-1-j}$. Let $\lambda_m=r_m^m$. On the original three-vertex configuration use the single fixed compact scalar multiplier given, on all contributing supports, by

$$
f_\epsilon(c,t,d)=\omega(t/\epsilon)\sum_{m\geq 1}\lambda_m b_m(\epsilon)\zeta_m(d).
\tag{UC301.3}
$$

Insert fixed spatial cutoffs equal to one there. The hidden sum extends by zero to a smooth function flat at $\epsilon=0$, uniformly with all fixed spatial and regulator derivatives. On a nonzero summand $\epsilon\asymp r_m$ and the derivative request of orders $k,j$ costs at most $C_{k,j}r_m^{-2k}a_m^{-j}$ times $\lambda_m$. The supports in regulator are disjoint, and these bounds give every desired power for each request after omitting finitely many terms. The extension and its zero jets at $\epsilon=0$ follow by the derivative bounds and difference quotients. The lifted hidden sum is smooth and flat at each heat face since $\epsilon$ pulls back as a smooth monomial vanishing on every such face. The compact localized normal profile $\omega(t/\epsilon)$ is in one fixed scalar heat stage by 105 §§7–8 and the pullback there along vertex forgetting. Their product lies in one fixed scalar stage. All its scalar seminorms and coefficients are independent of $a$.

Use the identity source partition and the original graph coefficient, at each parameter,

$$
T_a(c,t,d)=\delta(c-c_0)\sigma(t)
 \sum_{m\geq1}\beta_m(a)\lambda_m^{-1}\eta_m(d)\cos(t/r_m^2),
\tag{UC301.4}
$$

where the fixed smooth compact cutoff $\sigma$ is one on all the active retained annuli. At any parameter at most one summand contributes. The wavefront lies only in the center direction, whose nonzero covectors have nonzero total sum on the physical coordinate list and thus avoid all partition conormals. Every parameter jet has a witness in the same compact support and finite-order cone stage, with its bump differentiated. In particular the order and cone need not change with $m$. The raw witnesses in (UC301.4) are not locally bounded before evaluation. The old rule puts the uniform estimates on compatible evaluated mixed jets, with fixed supports, cone, finite histories and scalar stages, as distinguished in 138 §5 and in the reviewed original UC055 admission. The requisite distributional jet compatibility here is for the evaluated families.

Projecting out $d$ gives the actual symmetric even pair

$$
u_{a,\epsilon}(c,t)
=\delta(c-c_0)\omega(t/\epsilon)
   \sum_{m\geq 1}\beta_m(a)b_m(\epsilon)\cos(t/r_m^2).
\tag{UC301.5}
$$

There is no density factor since the absolute Jacobian from $(x,y)$ to $(c,t)$ is one, and $\int\eta_m=1$. The unprojected evaluated kernel has the same expression with the smooth factor $\eta_m(d)$ in each term. For each positive regulator the families have actual compatible distributional derivatives and vanish identically for parameters sufficiently near zero. For a fixed mixed derivative and any fixed spatial order, all smooth amplitudes have a uniform finite inverse-regulator bound. The losses come from $a_m^{-1}$, $r_m^{-2}$, $\epsilon^{-1}$, and the fixed hidden bump seminorms on the active terms $\epsilon\asymp r_m$. Away from the center wavefront cone the smooth tangential factors give arbitrarily many Fourier decay powers by taking finitely many of those spatial derivatives. This gives the fixed graph bounds for the projected and unprojected evaluated jets. Continuity in the bounded mixed-jet norms with a finite slack in the polynomial power follows by these same estimates at small regulator and the locally finite smooth expression on every regulator compact away from zero.

The required fixed-test physical estimates hold uniformly with all mixed derivatives, even after multiplication by bounded sets in a fixed admitted scalar stage. At each fixed mixed derivative we integrate in $t$, with $c=c_0$ and the hidden $d$ remaining in its compact patch if present. Each integration by parts gains $r_m^2$ from the phase and costs at most $\epsilon^{-1}$ per additional tangential derivative of the amplitude by (UC055.3). Fixed jets of the scalar stage, the other factors and the test impose finite base powers. The hidden bump has integral one and fixed finite regulator losses for any already requested derivative. A fixed number of integrations by parts gives each requested decay power, uniformly on bounded sets of the permitted tests. In the rescaled coordinate $t/\epsilon$ the frequency is $\epsilon/r_m^2\asymp r_m^{-1}$ and the same argument applies. The physical and fixed smooth normal-test coefficients vanish. The annulus gap gives zero on the retained diagonal at each positive scale, with all its normal derivatives. These are the old scalar and evaluated graph conditions and give admission to 123. They neither supply continuous unevaluated witnesses nor claim all-order rapidness in any fixed finite Sobolev order. For each fixed $a$ the family vanishes at sufficiently small regulator. The joint class near zero still has to be tested by the joint relation.

## 3. Obstruction modulo every permitted error

Use a fixed compact smooth center test $\chi$ with $\chi(c_0)=1$. Take the sequence of physical tests

$$
p_m(c,t)=\chi(c)\omega(t/r_m)\cos(t/r_m^2).
$$

Each $p_m$ is held fixed while differentiating in $\epsilon$. Its $C^l$ norm costs at most $C_l r_m^{-2l}$ and every fixed finite Sobolev norm costs at most a finite inverse power of $r_m$. At $(a_m,r_m)$ one has $b_m^{(k)}(r_m)=r_m^{-2k}$. Putting all $k$ derivatives on $b_m$ gives the leading term of the normalized regulator derivative pairing. If $j\geq1$ derivatives hit the annulus factor instead, they cost at most $C_j r_m^{-j}$. The cosine is independent of $\epsilon$ for this summand. Its squared pairing has integral $r_m\int \omega(v)^2\cos^2(v/r_m)\,dv$. By ordinary integration by parts in the oscillating part it is $r_m(C+O(r_m^N))$ for every $N$, where $C=\int\omega(v)^2\,dv/2>0$. Thus for each fixed $k$,

$$
\left\langle
 r_m^k\partial_\epsilon^k u_{a_m,r_m},p_m
\right\rangle
= C r_m^{1-k}+O_k(r_m^{2-k}).
\tag{UC301.6}
$$

Every uniformly rapid correction has pairings $O(r_m^N)$ for every chosen $N$ at each fixed derivative order $k$. Use the fixed Sobolev order for the $(0,k)$ jet of that error against $p_m$ and increase the requested rapid power by the finite test loss. The polynomial factor $r_m^k$ only improves the estimate. A local representative as in (UC301.2) on a compact interval about zero gives $O_k(r_m^{-A_0-2l})$ for the same tests. Choose one integer $k>A_0+2l+1$. On the tail of the $a_m$ in this interval the lower bound (UC301.6) contradicts the candidate bound even after the rapid correction. A further localization or real manifold sheafification cannot remove this tail. At total weight two the even-pair component is tested directly, separately from the scalar component of quantum weight two. All estimates act on whole evaluated distributions at positive regulator.

## 4. The earlier control and the precise scope

The UC055 witness uses $\Lambda(\epsilon/r_m)$ with logarithmic derivatives bounded at each order and with no loss of additional inverse regulator powers for increasing order. Its bare coefficient does have a genuine weak-order Sobolev row after forgetting the joint cone condition. In (UC055.6) integration by parts once in $t$ grants $r_m^2$ against a bounded $C^1$ test. The hidden $z$ bump has uniform $L^1$ norm. Each parameter derivative costs a fixed power of $a_m^{-1}$, so in one fixed sufficiently negative Sobolev order the tested coefficient and each parameter derivative tend to zero faster than every power of $a_m$ on the bands. The difference quotients at zero give actual smoothness in that order with all derivatives zero there. The exact compact Fourier lift of UC298.1 then yields genuine completed independent one-slot rows for this example, leaving its original scalar multiplier intact. Thus the accepted UC055 obstruction for the old joint cone remains true and cannot by itself separate the completed model.

The new separation applies to the stated completed model and the actual earlier rules at the coefficient singleton. It answers the universal family-recovery question negatively in ZFC. No classification of the whole image or failure claim for a different, enlarged parameter rule follows. The collision comparison, quantum operations and gluing remain within their proved domains. The earlier liquid degree-two support comparison is independent of this real one-parameter obstruction.

## Frozen inputs

| Source | Git blob |
| --- | --- |
| [105](GAUSSIAN_WICK_COLLISION_NORMAL_FORM_105.md) | a8ce66ff0edec33e2aff299550fca2089d671033 |
| [108](MIXED_R1_NORMAL_PROFILE_PUSHDOWN_108.md) | 587c15fd6e24f6e6b14de574ff878221cdbd5cb6 |
| [117](R1_WICK_DRESSED_QUANTUM_COMPARISON_117.md) | e95b1155ebb2018a80d2dc559560730fd7ea6594 |
| [123](RETAINED_FAMILY_DIFFERENTIABLE_LIQUID_AUDIT_123.md) | c5195a38414e3b45dbf75bb89b0db055ce01a5a2 |
| [138](REACH_M5_REMAINING_CONTRACT_AUDIT_138.md) | de621fb8f1ddd384c2ed0fce5f542068517e69cd |
| [UC055](TWO_SLOT_UNIFORM_SOURCE_BOUNDS_UC055.md) | 8f546b89507123d5a4f7f7590046aba76b8e9877 |
| [UC056](AGENT_CRITICAL_REVIEW_TWO_SLOT_UNIFORM_BOUNDS_UC056.md) | 2b5151f0708c68b95ca56431e18bf9035137b99e |
| [UC285](FACTORIZED_WHOLE_HISTORY_QUANTUM_ALGEBRA_UC285.md) | d5da4345bae3832f9beb6f17ad002e987e1b5431 |
| [UC294](AFFINE_SOURCE_QUANTUM_ALGEBRA_AND_GLUE_UC294.md) | 2e38377cbee82e756c39cbfe759c433358f9b6dd |
| [UC298](COMPLETED_FACTORIZED_AFFINE_HISTORY_EQUIVALENCE_UC298.md) | 49cb74daf5962307a5885eeab53bcd5e1364fedb |
