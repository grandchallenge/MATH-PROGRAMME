# EXT-015 follow-on / UC204 — gluing the branch and crossing records

**Candidate theorem.** The actual first retained slope-contraction family at the quadratic crossing is determined, modulo the original derivative-rapid relation, by the spectral jet at the origin and the ordinary scalar normal jets along its two punctured branches. On the fixed variable-source stage this gives an exact liquid extension of the crossing jet array by two products of flat branch jets. The spectral jet is recoverable from the asymptotics of either full branch array, but the punctured smooth topology alone loses it. The liquid extension gives compatible lifts on compact profinite families.

## 1. Actual stage and data

Use the actual first retained history and corrected physical calibration of [UC201](VARIABLE_SPECTRAL_JET_QUOTIENT_UC201.md), blob ec117f0c1d8c4839229c9cb7e3c86612276a361c. Keep $a$ as the joint real parameter and the two surviving slope positions $A,A+v$. The first marked difference is $a^2-v^2$. Set $x=a-v$, $y=a+v$ and fix an ordinary compact box $K=\{|x|,|y|\le R_0\}$ within the cutoff plateaus. Take the smooth coefficient $\mu(a,v)$ with support in $K$, valued in the fixed compact real spectral Banach stage $E$ of UC201, and suppose its frequency support contains zero. Work with $f_\mu(a,v)=\langle\mu(a,v),|v|^{i\tau}\rangle$ away from the initial null set $v=0$. Its log-polynomial bound is locally integrable. The actual first retained distribution on a test $\phi$ in its two slots is

$$
R_\epsilon^\mu(a)[\phi]
=-\int_{\mathbb R}\kappa_\epsilon(a^2-v^2)\,
  f_\mu(a,v)\,\partial_{3}\partial_{4}\phi(A,A+v)\,dv .
$$

The sign and the two remaining derivative slots are those of UC201. The stated physical tests use a compact slot cutoff identically one near the whole retained slot support if necessary. At fixed regulator all these are ordinary tested integrals. In any fixed mixed parameter and regulator derivative order the formula has polynomial regulator losses in one sufficiently negative physical Sobolev order. Indeed the test needs two bounded slot derivatives, the slot positions are independent of $a$, and the derivatives of the kernel and smooth coefficient cost a fixed negative power of the regulator against the locally integrable logarithmic weight. This gives continuous evaluation into a complete weighted mixed-derivative graph stage with fixed compact supports. For example one can take Sobolev testing order greater than three in the two remaining slots and use the weights $\epsilon^{1+i+j}$ for derivatives of orders $i,j$ in $a,\epsilon$. Take the image modulo derivative-rapid differences and denote it by $\mathcal R$. The rapid condition is the one of [126](COMBINED_PARAMETER_LIQUID_REALIZATION_126.md), blob 5b05c6147d237ca1d22e4dcbce9262b0f038c163, on this actual family. The proof below also identifies the same kernel if larger fixed testing orders are allowed.

The retained data of a source consist of $j_0\mu$, its full normal spectral jet at $(0,0)$, and the two arrays of scalar branch derivatives

$$
b_n^+(v)=\partial_a^n f_\mu(v,v),
\qquad
b_n^-(v)=\partial_a^n f_\mu(-v,v),
\qquad n\ge0,\quad v\ne0 .
$$

These are ordinary smooth functions on the punctured branches. Derivatives in $a$ hold the tangential variable $v$ fixed. The origin spectral jet uses the fixed support and fixed derivative order in frequency from UC201.

## 2. Exact kernel on the actual first retained family

Suppose the difference of two sources has zero origin spectral jet and all its punctured branch derivatives vanish. Write $r=|x|+|y|$ and $d=\min(|x|,|y|)$. Choose $0<\theta<\beta$ with $\theta+\beta<1$. Differentiate the actual tested first-family integral in any fixed mixed order and split the estimates into three regions.

- For $r\le\epsilon^\theta$, ordinary flatness of all derivatives of the spectral coefficient in the joint variable gives arbitrarily large powers of $\epsilon^\theta$. Fixed frequency tests cost at most $(1+|\log|v||)^m$. That weight is uniformly integrable in the compact $v$ interval, and differentiated kernels and slot tests cost only fixed powers.
- For $r>\epsilon^\theta$ and $d>\epsilon^\beta$, the first difference satisfies $|xy|\ge rd/2>\epsilon^{\theta+\beta}/2$. All differentiated Gaussian tails absorb arbitrary powers of the regulator.
- For $r>\epsilon^\theta$ and $d\le\epsilon^\beta$, the smaller normal coordinate belongs to a single branch and $|v|=|y-x|/2$ is bounded below by a constant times $r$ for small $\epsilon$. Taylor expand in $a$ at fixed nonzero $v$ towards the nearer branch. Every normal derivative there vanishes. The fixed higher derivatives in $a$ are bounded by a source seminorm times $(1+|\log|v||)^m$, because they never differentiate the frequency phase in $v$. The Taylor estimate gives every desired power of $d$, with only polynomial logarithmic losses in the regulator here.

The split is solely an estimate after differentiation. It proves rapidness of the original parametric Sobolev family in the fixed order and in each fixed mixed derivative order. For a compact profinite family, the finite source seminorms used in each estimate have uniform bounds, so the same implication holds on that family.

Conversely, let the first retained family be derivative-rapid. Every calibrated transverse observation of UC201 is a tested operator with fixed regulator losses on this physical family. Its recovery theorem gives zero origin spectral jet. To recover punctured branch data, fix a compact punctured interval of $v$, a smooth compact test $\gamma(v)$ on it and a nonzero nonnegative smooth test $\theta$ supported in strictly positive arguments. The weight to observe is

$$
\gamma(v)\theta((a\mp v)/\epsilon).
$$

Take its twice primitive in the physical difference $v$ at fixed $a$ and localize in the surviving slot supports as in UC201. After differentiating the physical slots this test gives exactly the intended weight, with the two slope signs cancelling. All mixed test losses are polynomial in the regulator. The calibrated test therefore gives a rapid value on the first family. Near the selected branch put $a=\pm v+\epsilon u$. The first scaled Gaussian is $\kappa_1(\pm 2vu+\epsilon u^2)$, and the measure $da$ cancels its scaling power. At each order $n$, Taylor expansion in $\epsilon$ after subtracting lower source derivatives gives the tested coefficient of the branch jet against $\gamma(v)B_n(v)$, with

$$
B_n(v)=\frac1{n!}\int_{\mathbb R}\theta(u)u^n\kappa_1(2vu)\,du .
$$

The multiplier is smooth and strictly positive on the chosen punctured compact interval. Rapidness forces each coefficient to vanish. Varying $\gamma$ and inducting in $n$ gives all the asserted branch derivatives. This argument works whenever the original rapid relation holds in a fixed finite order for each mixed row, since each probe has at most polynomial losses in that order. The forward implication returns a bound even in the original fixed stage order.

Thus the kernel of the actual first-family comparison is exactly the intersection of the three data kernels. Each kernel is a closed linear condition on the smooth source stage. Equality of all these data gives a single actual retained class on this domain. Its existing physical Wick operations preserve that equality by their fixed-order bounds on the actual rapid relation.

## 3. An exact extension in the liquid heart

Let $J_E=\prod_{i,j\ge0}E$ be the topological origin jet product of UC201. Let $B_+$ and $B_-$ denote the underlined products of smooth scalar normal jet arrays on each axis, with fixed compact tangent support and every jet flat at its origin. Use the ordinary smooth topology for these flat functions. One can use the $a$ derivatives above as normal coordinates, or the coordinate-axis normal derivatives. The two sets differ by a finite triangular linear change at each order, since $\partial_a$ at fixed $v$ equals $\partial_x+\partial_y$ and tangent derivatives of lower normal orders are already recorded. Substitution of $y=2v$ or $x=-2v$ handles the indicated axis coordinates.

There is a short exact sequence in real liquid modules

$$
0\longrightarrow B_+\oplus B_-
 \longrightarrow \mathcal R
 \longrightarrow \underline{J_E}
 \longrightarrow0 .
$$

Indeed the map of actual source stages to the formal origin jets is the uniform compact-family Borel epimorphism of UC201. It factors through $\mathcal R$ by Section 2. In the kernel, a source flat at the origin has branch arrays extending smoothly and flatly to $v=0$. Differentiating along either branch can lose a fixed number of powers of $v$ and produce logarithms from evaluation of the spectral phase. Extra ordinary flat derivatives of $\mu$ absorb all such losses; Taylor bounds give continuity from the Fréchet flat source stage to the ordinary smooth flat branch stages. The fixed ordinary support implies compact tangent supports.

Conversely any two flat scalar branch arrays admit a simultaneous smooth scalar lift. After the triangular change above, extend the array of normal derivatives in $x$ by a Borel series in $x$ with values in smooth functions of $y$, multiplying each normal degree by a compact cutoff in $x$ alone. Use the same uniform compact-family radius estimate as in UC201, now with finitely many tangent seminorms at each index. Every coefficient is flat at $y=0$, so the convergent extension is flat at that axis. Extend the array of normal derivatives in $y$ by the symmetric construction with cutoffs in $y$ alone. Their sum realizes both arrays, is flat at the origin and is supported in the original ordinary box. Multiplying this scalar lift by $\delta_0$ gives an actual spectral source in the same stage whose evaluation is that scalar lift. This proves the two-branch epimorphism on the flat-origin source stage, including compact profinite families.

The algebraic kernel of this flat-source epimorphism is exactly the all-data kernel proved in Section 2. Passing to the underlined spaces and quotients gives the sequence by the kernel-of-quotient identity in the liquid heart. The fixed mixed-derivative graphs are complete locally convex stages with the usual liquid realization. Surjectivity for the stated lifts holds on every profinite test by the uniform Borel construction, rather than only at points. This construction uses the same source family and supports throughout the gluing.

For an explicit matching criterion, first choose a compact-family Borel lift of proposed origin jets. Subtract the two ordinary branch arrays of that lift from the proposed punctured data. A family is realizable exactly when these differences extend to flat smooth branches in the stated product stages. A different Borel lift differs by an origin-flat source, whose branch corrections have just been shown to be flat on those stages. Thus this criterion is independent of that choice.

## 4. The branch asymptotics and hostile controls

On an actual fixed smooth spectral source stage either *full* branch array at positive $v$ determines every origin jet by its asymptotic coefficients. For example $b_r^+(v)$ pairs $\partial_a^r\mu(v,v)$ against $v^{i\tau}$. Taylor expansion of the Banach-valued coefficient gives powers $v^\ell$ with compact spectral Fourier factors in $\log(1/v)$ and remainder $O(v^{N+1}(1+|\log v|)^m)$ at a fixed order. The coefficients are unique by [UC183](COMPACT_SPECTRAL_COLLISION_RECORDS_UC183.md), blob c78a4d532523ff6fbb6be960960e93404021efcb. In total ordinary degree $n$, take the coefficient of $v^{n-r}$ for $r=n,n-1,\ldots,0$. In row $r$ it is

$$
\sum_{i+j=n-r}\frac{\partial_a^{r+i}\partial_v^j\mu(0,0)}{i!j!}.
$$

The row $r=n$ isolates the pure $a$ derivative. Each descending row adds one previously unknown mixed derivative with nonzero factorial coefficient. This recovers the full degree $n$ array. For the other branch, the additional factors $(-1)^i$ do not affect the triangular inversion. Thus the spectral jet supplies asymptotic structure on the actual branches rather than independent incompatible data.

There are two different limitations visible in exact controls. A smooth zero-frequency source supported near a nonzero point on one branch and away from the other has zero origin jet and zero full array on the other branch. Its first retained class is nonzero by the local submersion coefficient on the chosen branch. Also take $\mu_j(x,y)=\rho(jx,jy)\delta_0$ with $\rho$ a smooth compact bump equal to one near the origin. Every punctured compact set of either branch has identically zero jets for all sufficiently large $j$, but the zeroth origin spectrum is always $\delta_0$. Hence recovery of the origin jet is not continuous for just the ordinary punctured-compact topology of those arrays. The actual liquid stage of the comparison keeps the controlled behavior at the common point.

This theorem concerns the actual first Gaussian slope contraction of the fixed quadratic crossing with the stated smooth variable-spectrum stage. The matching rule and its operator consequence are local to these two ordinary branches and their common point. More general collision arrangements and the regular bulk of the undifferentiated Wick propagator require further compatible records.
