# EXT-015 follow-on / UC180 — composition with logarithmically oscillating collision records

**Candidate theorem.** Extend the controlled source stages of the actual one-dimensional Gaussian/Wick model to primitive densities with finitely many fixed logarithmic frequencies. On qualifying histories the whole positive-regulator records compose under the same uniform rapid relation. Their strong joint expansions have a unique constant coefficient, which extends the old real-power finite coefficient. At a crossing that had no real power/logarithmic readout, a controlled oscillatory source has an explicit constant coefficient in the enlarged class. Two separated records with vanishing constant coefficients can combine to give a positive constant. An explicit bounded source lies beyond even this finite-frequency expansion.

## 1. Real sources and scalar stages

Use the qualifying geometries, actual compact coefficient stages, slot jets and parameter rows of [UC168](ANALYTIC_COLLISION_QUANTUM_COMPOSITION_UC168.md), blob cfdd38db882d56a205e199f31b4e239c17638873, and [UC177](RELATIVE_CURVED_COLLISION_COMPOSITION_UC177.md), blob ff7018032988350539c1ad6da1a4dcdd8c0bf477. In the relative case, keep the arbitrary variable free during ordinary integration, then pair the result with its independent compact distribution. Keep the strict UC165 intersection margins, placing on each primitive wall a finite real linear combination of powers of the following form:

$$
|\ell|^a(\log|\ell|)^k\cos(\tau\log|\ell|),
\qquad
|\ell|^a(\log|\ell|)^k\sin(\tau\log|\ell|).
\tag{UC180.1}
$$

Here $a$ is rational, $k$ is a nonnegative integer and $\tau$ is real. All are fixed on a stage. The strict integrability test uses the real powers $a$. Use the same finite-order distributional derivatives of the resulting compact primitives. They transfer to test factors before integration. The fixed scalar stages can be treated with complex exponent pairs and then realified by conjugation; the actual output operations act on real families. Setting all frequencies $\tau=0$ gives the original real-power conventions. All coefficients and frequencies must lift through the declared complete stage, with finite data below each fixed real order. Scalar input towers in the relative case require the same compatible b-maps as UC177.

The scalar topology is that of [105.5](GAUSSIAN_WICK_COLLISION_NORMAL_FORM_105.md), blob a8ce66ff0edec33e2aff299550fca2089d671033, using conjugation-invariant complex index families and real remainder weights strictly below the applicable real exponents. Each coefficient and each compatible finite-truncation remainder belongs to a complete locally convex space, using weighted iterated b-derivatives for the remainders. The truncation and overlap identities are closed equalities, so the same product construction gives complete stage topologies. The real stages are the fixed sections for conjugation of these complete spaces. Real and imaginary parts commute with differentiation and each test pairing. This permits the same real liquid realization by the complete locally convex criterion of 105.5. It uses actual functions with compatible expansions and forbids escaping index families within a fixed stage.

## 2. Joint expansions and uniqueness

Resolve the same geometries before pairing with the fixed arbitrary coefficient. A positive smooth unit multiplying a boundary monomial contributes a smooth factor to a complex power, using its real logarithm. The monomial transports the complex exponent by the ordinary exponent matrix. Fixed integer logarithmic degrees use the finite binomial expansions. At every vertical face the absolute value of a complex power is its real power, so the existing strict margins and Jacobian estimates apply. The Gaussian and Wick profile bounds and all actual operator estimates have the same fixed real lower weights. Scalar b-density pushforward uses complex index sets, with strict positivity of real exponents on the faces mapping to the interior. Its exponent formula and the fixed input data give only finitely many output terms below each fixed real order. The fixed compact stages have continuous pushforward by the closed-graph argument of 105.6: the positive-regulator integral is continuous by the vertical bounds and agrees with the limit in the target expansion topology. Tangential derivatives in the independent hidden variables are part of those estimates. The output joint coefficients and remainders are therefore strong distributions on bounded test sets after pairing with the fixed Sobolev stage. [Grieser–Talebi–Vertman, Definition 2.2 and Propositions 2.6 and 2.8](https://www.numdam.org/item/10.5802/jep.198.pdf#page=9)

To see uniqueness, pair with a joint test and use $t=\log(1/\epsilon)$. In a difference of two expansions of the same family, take its lowest real power with a nonzero coefficient and its largest logarithmic degree there. Divide out their magnitude factor. The leading group is a finite trigonometric polynomial in $t$ with distinct frequencies, plus an error tending to zero. The zero family then makes the polynomial tend to zero. Averaging its squared absolute value gives the sum of squared moduli of the coefficients, since the averages of exponentials at nonzero frequencies tend to zero. Therefore each leading coefficient must vanish. This contradicts the selection, proving uniqueness. The same argument applies to an actual rapid difference. Testing against each fixed joint test proves the distribution-valued uniqueness as well.

For the actual product, contraction, jet and projection maps use the same finite-order estimates as UC168 and UC177. At each fixed order, a rapid difference absorbs the polynomial regulator loss on the actual family. Exterior products retain the independent hidden lists and their coefficient stages. In the scalar expansions, complex exponents add and their finite index data remain fixed on each output stage. One can carry the entire regulator records through all permitted groupings. The signed positive-regulator Wick identities then descend at the original weights. This argument uses the old uniform rapid relation on the whole families.

## 3. Constant readout and the scale rule

Take the coefficient of complex exponent zero and logarithmic degree zero. After subtracting all negative real powers and all terms of positive log degree at real power zero, this coefficient is the Cesàro mean of the joint pairing in $t$. Indeed the modes of nonzero frequency which remain at real order zero average to zero, and the positive-real-order terms are exponentially decaying after truncation at a fixed order above zero. The frequencies are fixed and finite there. Their means are bounded by $2/(R|\tau|)$ over an interval of length $R$, which gives strong convergence of the averages on bounded joint tests using the finite seminorm estimates. This is intrinsic by uniqueness. It is the original finite coefficient on the old real-power stages. On the enlarged stages the constant coefficient may exist when an ordinary limit after subtraction is absent.

A fixed positive scale change $s$ takes a term to $s^\gamma\epsilon^\gamma(\log\epsilon+\log s)^k$. It preserves the frequency and gives the same triangular re-expansion of the log terms at frequency zero. The scale action belongs to the whole records. The constant projection is an output map and can lose input information for the next operation.

## 4. An explicit analytic crossing with an oscillatory density

In the analytic difference $a^2-v^2$, take a smooth even compact cutoff $h(v)$ equal to one near zero and the controlled source $h(v)\mathrm{Re}|v|^{i\tau}$. The primitive wall $v=0$ and the two ordinary edge branches form a clean arrangement. In this calculation $v$ is a controlled variable. The compact parameter test equals one up to twice the support radius of $h$. Its cutoff error is rapid by the quartic Gaussian bound in [UC171.3–4](RELATIVE_NONLINEAR_COLLISION_COMPOSITION_UC171.md), blob 87d0ac7ced97a98dcaf36ba5d77afd22984bbc78.

In the complexified unsigned pairing use $a=\sqrt{\epsilon}\,u$ and $v=\sqrt{\epsilon}\,t$. Let $F(t)$ and $B(\tau)$ be the integral profile and integrable tail constant of UC171.3–4. If $h=1$ on $[0,d]$, the leading terms are

$$
2\left(\frac{d^{i\tau}}{i\tau}+\int_d^\infty r^{i\tau-1}h(r)\,dr\right)
+2\epsilon^{i\tau/2}\left(B(\tau)-\frac1{i\tau}\right)+O(\epsilon^2).
\tag{UC180.2}
$$

For the tail difference obtained by subtracting $\mathbf 1_{[1,\infty)}(t)/t$ from $F(t)$, replacing $h(\sqrt{\epsilon}\,t)$ by one costs $O(\epsilon^2)$ because the tail is $O(t^{-5})$. For the subtracted term put $r=\sqrt{\epsilon}\,t$ and integrate over $[\sqrt{\epsilon},d]$ explicitly. The remaining integral gives the displayed constant. The formula is independent of the plateau endpoint $d$. For small nonzero $\tau$ the oscillatory coefficient is nonzero by the bound on $B(\tau)$. The complex constant is also nonzero for sufficiently small $\tau$ for a fixed chosen $h$, due to its pole term. Dilating $h$ by a fixed $R>0$ multiplies that constant by $R^{i\tau}$, and one can choose $R$ so its real part is nonzero. Taking the real part and the slope sign gives the actual constant coefficient. In particular the controlled sector supplies an explicit readout even with the persistent oscillation of this crossing.

## 5. Two separated oscillations with a nonzero product

For a compact cutoff $\chi$ equal to one near zero, one actual slope contraction with difference $v$ and density $\chi(v)\cos(\tau\log|v|)$ gives, apart from the slope sign,

$$
\mathrm{Re}(\epsilon^{i\tau}M(\tau))+O(\epsilon^\infty),
\qquad
M(\tau)=\int_{\mathbb R}|u|^{i\tau}\kappa_1(u)\,du .
\tag{UC180.3}
$$

This is the substitution $v=\epsilon u$ and a rapid Gaussian tail. For small nonzero $\tau$, continuity at zero makes $M(\tau)\ne0$. The constant coefficient of this record is zero. Use two such fixed histories in separated intervals, with their slot centers close to the respective interval centers before pairing. Their slope contractions leave scalar records over the common regulator. The actual product is multiplication of those records. The constant coefficient of that product is $|M(\tau)|^2/2$, from the opposite-frequency terms. The slope signs multiply to plus. The finite product detects information still present in the two records.

## 6. A slower oscillation outside the enlarged class

Take a bounded compact density equal near zero to $\cos(\log(\log(1/|v|)))$, cut off inside $|v|<e^{-1}$. The same normalized Gaussian pairing differs from $\cos(\log t)$ by $o(1)$, with $t=\log(1/\epsilon)$. For fixed nonzero $u$ after rescaling, the arguments of the cosines differ by $o(1)$, and the integrable Gaussian dominates the bounded difference. The bounded result has no limit. In an expansion of the declared kind its divergent terms would have to vanish by the leading trigonometric-polynomial argument. It would be asymptotic to a finite trigonometric polynomial at real order zero. But its average after multiplication by any fixed nonzero Fourier mode is zero in the limit, by integration by parts and the $O(1/t)$ bound for the derivative of $\cos(\log t)$. All nonzero frequencies of that polynomial would vanish. A constant would imply a limit, which fails. Thus even this enlarged finite-frequency class has an explicit boundary for unrestricted bounded densities.
