# NS-CI-001 Accessible Research Guide

!!! info "Research surface authority"
    **LIVE:** [NS-CI-001 canonical tracker #55](https://github.com/grandchallenge/MATH-PROGRAMME/issues/55).  
    **AUTHORITY:** `DOMAIN_02_NAVIER_STOKES_CRITICAL_INTEGRABILITY_MASTER_PLAN.md`.  
    **EXPOSITION:** this guide explains current protected state; it does not promote an analytic estimate or regularity claim.

## 1. Status

The three-dimensional Navier–Stokes critical-integrability target remains open. The protected interface and conditional-regularity structure are qualified, but the universal estimate $u\in L_t^4 L_x^6$ for the full rapidly decreasing data class is unproved.

## 2. Plain object

The campaign asks whether every relevant Leray–Hopf solution satisfies $\int_0^T \left\|u(t)\right\|_6^4\,dt < \infty$ for every finite $T$. This is the scale-critical Ladyzhenskaya–Prodi–Serrin pair $(4,6)$.

## Reader entry and prerequisites

**Status:** open analytic estimate, conditional regularity interface only. **Audience:** educated general readers, graduate PDE students, analysts, formalization collaborators. **Time to first example:** 10 minutes. **Time to first fixture:** 10 minutes.

| Level | Concepts |
| --- | --- |
| Required | Improper integrals, $L^p$ spaces, elementary Hölder inequality |
| Helpful | Weak solutions, Sobolev embedding, Navier–Stokes scaling |
| Deferred | Leray–Hopf theory, critical regularity criteria, nonlinear commutators |

## 3. Exact obstruction

Energy-class control yields $L_t^2 L_x^6$, not the required $L_t^4 L_x^6$. The missing gain cannot come from finite-interval inclusion. A successful route needs a genuinely equation-specific cancellation, commutator, depletion, decorrelation, or comparable mechanism.

## 4. Working model

The prior L4 excursion-persistence route is terminated absent such a mechanism. The direct L5 critical-integral lane is the active mathematical direction. The WP06 computability/undecidability lane is non-blocking and supplies no evidence for the true viscous equation without a complete reduction.

## Core bridge and first examples by hand

Energy control yields a time $L^2$ condition where the target asks for $L^4$. These exponents cannot be reversed.

**Friendly example:** for $f(t)=1$ on $(0,1)$, both $\int_0^1|f|^2dt$ and $\int_0^1|f|^4dt$ equal 1.

**Edge example:** $f(t)=t^{-1/3}$ has $\int_0^1|f|^2dt=3$, but $\int_0^1|f|^4dt=\infty$, because the integrand is $t^{-4/3}$. This is a **scalar counterexample to a functional-analytic inference**, not a Navier–Stokes solution or blow-up example.

Bridge: time-integrability condition → stronger exponent → failure of the $L^2$ to $L^4$ implication → search for PDE-specific gain.

## First computation or fixture

Python 3 exact rational exponent check:

```python
from fractions import Fraction
alpha = Fraction(1, 3)
for q in (2, 4):
    beta = q * alpha
    print(q, beta, "finite" if beta < 1 else "divergent")
# Expected:
# 2 2/3 finite
# 4 4/3 divergent
```

Input $\alpha=1/3$; operation checks the elementary criterion $\int_0^1t^{-\beta}dt<\infty\iff\beta<1$. **Support route:** exact arithmetic fixture. **Limitation:** it is not PDE evidence.

## First theorem or local proposition

**Finite-interval embedding.** For finite $T$, $\|f\|_{L^2(0,T)}\le T^{1/4}\|f\|_{L^4(0,T)}$. Hölder applied to $\int |f|^2\cdot1$ proves this. The reverse inference is not valid, as the edge example shows.


## From the river to the critical scale

**Research edition · 10 December 2026 · L5-66.** We have identified a precise obstruction to converting compression into a viscosity-scale charge, and a conditional way around it using coherent band reconstruction. The results include scalar and geometric models, a sufficient coherence theorem for actual whole-space Navier–Stokes, and an exact moving-probe loss-charge dichotomy for Leray–Hopf dynamics. An optimized annular envelope now places far-low relative strain in a common finite A2/Leray budget; L5-54 bounds strict-high pairs in a sufficient amplitude corridor and excludes a generic instantaneous common-budget estimate by an actual smooth initial-data example. L5-55 supplies an exact heat-pair stock/renewal ledger and extends the snapshot to actual short-time evolution, excluding a homogeneous integrated estimate without initial stock. L5-56 removes coarse advection from a convergent fixed remote-pair ledger and makes its entire coarse deformation summable under A2 and Leray. L5-57 absorbs absolute pure strict-high self-renewal into a softened positive stock on fixed-tail intervals at sufficiently small threshold. L5-58 establishes exact cross-cut conservation and weighted flux pricing, but unrestricted normalized positive stocks recover critical energy; actual activated-bank data can have diverging global positive stock with zero observed pair stress. L5-59 gives positive observable heat-stock depletion but proves that invisible strict-high triads can generate visible pair force from zero observable stock. L5-60 extends the obstruction to the pair-plus-pure-cubic stocks using an exact quartic projected coefficient. L5-61 constructs a convergent nonlinear future stock and exact expenditure on a collective critical Fourier small-data ball, and shows why per-shell smallness does not imply that ball. L5-62 establishes coherent square-sum heat-stock accumulation and excludes uniform quadratic maximum-shell estimates for the internal Picard coefficient and nonlinear stock. L5-63 proves actual nonlinear survival and a whole-space optimized strict-high half-crossing with vanishing common charges. L5-64 derives a trajectory-conditioned observable source cost and discounted physical energy replenishment within one solution. L5-65 establishes terminal rescaled threshold inheritance and, at a sufficiently small LP threshold, bounded ancient rigidity, Type I exclusion, record-scale flattening and a conditional recurrent-profile calibration. L5-66 locates necessary high-Reynolds deformation in an escaping intermediate frequency band at gradient records, under sufficient threshold smallness. L5-67 localizes pressure outputs, bounds pressure variation and establishes a signed directional pressure/anisotropy balance. L5-68 removes the high-pressure logarithm, localizes the pressure inputs to the escaping low velocity, and gives a quantitative occupancy charge that decreases like the inverse one-fifth power of the gradient record. L5-69 derives the buffered low Euler acceleration-gradient defect and actual frequency propagation, with a conditional logarithmic strain cost for regenerating depleted fine gradients. L5-70 establishes finite-energy material-line contrast constraints and a directional lower fine-gradient demand when compressed material normals sample the central vortex direction. L5-71 derives necessary divergent circulation on shrinking circles at A2 gradient records and a material flux recruitment versus viscous production alternative. L5-72 proves negligible total viscous circulation variation on growing normalized terminal windows and inheritance on shrinking predecessor material loops. Its perimeter-weighted selector occupancy still permits the classical decaying record charge. Long-history material flux control remains open. No global regularity, finite-time breakdown, or certification claim is made.

For the complete mathematical development, including the estimates, the smooth compression construction and their exact sources, read [Where does the compression go?](NS_CI_001_PACKET_DYNAMICS.md). This guide is its accessible companion, not a replacement for the full derivation.

### Why energy alone does not settle the matter

Imagine a fixed amount of motion organized into progressively smaller whorls. Its kinetic energy need not increase, yet its gradients can grow. Viscosity opposes those gradients. The mathematical question is not simply whether viscosity acts, but whether the equation forces every potentially dangerous concentration to consume enough of a finite budget.

The narrower active A2 investigation starts with an additional hypothesis: the time integral of the square of the dissipation wavenumber $\Lambda(t)$ is finite. Think of $\Lambda$ as the frequency marking the upper end of the potentially active part of the spectrum in the programme's threshold convention. A larger value corresponds to activity at a finer length scale. If one can show that every sufficiently dangerous episode consumes a fixed positive amount of $\int\Lambda^2\,dt$, and that the episodes can be selected without double counting, infinitely many such episodes are incompatible with this hypothesis.

This is a restricted question, not the original universal critical-integrability theorem. A2 does not assert that the additional hypothesis always holds.

### The packet and its moving frame

Rather than follow every Fourier mode of the fluid at once, the active research examines a conditional model of a small oscillating packet transported across a shear. Two processes interact: the direction field moves and deforms the packet, while phase production creates oscillations. Viscosity damps those oscillations.

Label the initial transverse position by $Z$ and its current position by $Y=\chi(s,Z)$. The Jacobian $J=\partial_Z\chi$ is the local ratio of current to initial length. A value below one means compression. If $F$ is the accumulated phase, $H=\partial_ZF$ measures how rapidly it changes with the original label. The actual scaled frequency in the moving physical coordinate is

$$
\xi=H/J.
$$

The squared amplitude $R=|A|^2$ decreases according to

$$
R_s=-2\xi^2 R.
$$

So two packets with the same original phase gradient may have quite different frequencies after deformation. The physical mass carried by a label is $JR\,dZ$, not just $R\,dZ$. This distinction is the heart of the latest result.

The model is derived under smooth characteristic-frame, phase and residual hypotheses. It is not yet a general reduction of the three-dimensional unforced equation.

### A ledger for compression (L5-44)

A frequency moment is a weighted average of frequency powers: the second moment $Q_2$ measures squared frequency times mass, the fourth moment $Q_4$ weights the same mass by frequency to the fourth power. Their time integrals are denoted $D_2,D_4$.

When the initial phase vanishes, the coupled equations yield an exact ledger:

$$
C_2^-=Q_2(S)+C_2^+-P_{\rm tot}+2D_4.
$$

Read the left side as accumulated compression weighted by the second-moment density. On the right, its effect can appear as terminal second-moment growth, compensating expansion, a signed phase source, or fourth-moment damping. Compression is accounted for, but no individual channel is forced to pay the desired physical selector cost. A balance identity is not yet a lower bound.

### The first obstruction: large moment, small mass (L5-45)

Put mass one millionth at frequency $\sqrt{1000}$ and the remaining mass at zero. The remote contribution to the fourth moment is one, but the second moment is only one thousandth. Moving the small mass farther out and reducing it appropriately keeps the fourth moment fixed while the second moment tends to zero.

The exact abstract countermodel puts mass $L^{-4}$ at frequency $L$ and the rest at zero. Its fourth moment stays one, its second moment is $L^{-2}$, and every fixed frequency band away from zero eventually contains no mass. The failure is not a calculation error: high moments reward remote frequencies disproportionately. Nor is fourth-moment damping the same as the finite first-derivative dissipation budget of Leray–Hopf.

### The first repair: control the sixth moment (L5-46)

A sixth moment penalizes the distant tail even more strongly. With positive integrated fourth moment and uniformly bounded sixth moment, Cauchy–Schwarz gives

$$
D_4^2\le D_2D_6.
$$

Thus $D_4\ge d>0$ and $D_6\le K$ force $D_2\ge d^2/K$. With upper mass control, the protected proof then extracts a time set of positive measure and an annulus containing a fixed positive amount of mass. The proof gives explicit bounds, not just a qualitative compactness claim.

Where might the required sixth-moment bound come from? The fourth-moment evolution supplies a sufficient weighted budget involving cubic compressive strain and squared phase-gradient production. This is a conditional result; neither that budget nor the physical transfer from scalar moments to active shells is automatically supplied by A2.

### Why direction geometry helps, and why it is insufficient (L5-47)

A vector whose length becomes very small can change direction abruptly, even when its components are smooth. But if the carrier is a nonvanishing trigonometric polynomial of finite degree $m$, its normalized direction $e=b/|b|$ cannot turn indefinitely around the sphere. Counting intersections with planes through the origin gives

$$
\int_0^{2\pi}|e'|\,dY\le2\pi m.
$$

Combining this with the angular-gradient identity gives a denominator-free weighted cubic-strain bound using $|b|^2$. An exact elliptically polarized periodic NSE shear shows that weaker powers of carrier amplitude cannot generally replace the square in this bound. The field's energy can stay bounded while its direction changes arbitrarily fast near a small amplitude.

But the actual packet is not obliged to live where the carrier is strong. Its physical weight is $w=R\circ\chi^{-1}$, not $|b|^2$. The difference creates an occupation excess $\mathcal E_C$. Bounding that excess is an additional dynamical obligation, not a consequence of the geometric theorem.

### Reversible compression changes the question (L5-48)

If a spring is compressed and released repeatedly, the sum of the compression distances can become large while its actual displacement stays small. The same issue occurs in the moving packet: counting all instantaneous negative strain discards cancellation by expansion.

The intrinsic amplitude law gives a better sufficient condition. Define the phase-amplification envelope

$$
\mathcal V(Z)=\sup_{s\le S}\frac{|H(s,Z)|^4}{J(s,Z)^3}.
$$

Because amplitude is only lost, the total sixth-moment damping plus the terminal fourth moment obeys

$$
Q_4(S)+2D_6\le\int R(0,Z)\mathcal V(Z)\,dZ.
$$

A smooth alternating compression–expansion scalar model makes the point exact. The instantaneous strain and occupation excess can diverge, while its frame tends to the identity, phase mixing stays nondegenerate and $D_6$ remains bounded. This shows why the absolute occupation budget is sufficient but not necessary. It is a model counterexample, not an actual selected whole-space NSE trajectory.

### A more serious obstruction: coupled escape (L5-49)

The previous abstract distribution could have been dismissed as impossible under packet dynamics. L5-49 answers that objection within the scalar frame equations.

First, generate a small phase gradient of order $\varepsilon$ on a fixed interval of labels. Then compress that interval until the Jacobian is of order $\varepsilon^2$. The resulting frequency is of order $\varepsilon^{-1}$, while the physical interval has shrunk by $\varepsilon^2$. A plateau lasting $\varepsilon^2$ in critical time is short enough that the amplitude remains bounded below.

The following table gives the scaling of the exact construction, not measurements from a simulation.

| Quantity | Behaviour |
| --- | --- |
| Jacobian on the compressed labels | $\varepsilon^2$ |
| Local scaled frequency | order $\varepsilon^{-1}$ |
| Physical length carrying that frequency | order $\varepsilon^2$ |
| Time spent on the initial damping plateau | $\varepsilon^2$ |
| Integrated fourth moment | bounded above and away from zero |
| Integrated sixth moment | diverges |
| Integrated second moment | tends to zero |
| Mass in any fixed annulus away from zero | tends to zero |

The smooth construction has bounded transport speed and a small phase source. The velocity gradients and inverse frame derivatives need not remain uniformly bounded. The protected proof also transfers the obstruction to a diagonal family of scalar advection-diffusion equations, first taking the semiclassical limit in a fixed smooth frame and then selecting a sequence as compression increases. It does **not** prove a uniform transfer theorem for all degenerating frames.

**What we learned:** positive fourth-moment damping does not by itself force fixed-band mass, even under the coupled scalar evolution. That proposed inference is closed. What we have not learned is whether selected whole-space NSE can realize this geometry, or whether the escaping frequencies themselves incur the required physical charge.

### Follow the escaping scale instead

There is a possible way forward. If $N$ is the base frequency, $h$ is the small critical-scale parameter and $\nu$ is viscosity, the L5-49 scaling suggests the escaping frequency and its duration are

$$
\lambda_{\rm escape}\asymp\frac{N}{h\varepsilon},
\qquad
\Delta t\asymp\frac{h^2\varepsilon^2}{\nu N^2}.
$$

Doubling frequency and quartering residence time leave the squared-frequency cost unchanged. Indeed,

$$
\lambda_{\rm escape}^2\Delta t\asymp\frac1\nu.
$$

But this becomes a genuine selector cost only if an actual physical frequency shell exceeds its viscous-scale amplitude threshold. As compression increases, the available mass decreases and the possible number of Fourier modes increases. An amplitude threshold cannot be inferred just from the frequency or its fourth moment.

The L5-49 next step was therefore **variable-scale reconstruction**: prove a mass-to-amplitude estimate at the actual escaping frequency, retain the time-set and scale dependence, and derive the physical threshold without presupposing it. Then resolve the selected whole-space extraction and the selection of distinct episodes needed to use the finite budget. L5-50 now supplies that reconstruction within the specified scalar corridor, as explained next; the selected whole-space bridge remains open.

### Recover the coherent wave (L5-50)

The amplitude question has now been answered in a specified scalar model and parameter regime. A compressed region may have a very small contribution to total energy while retaining substantial amplitude at its own location. The distinction is like a thin, sharply focused beam: less total illuminated area need not mean a weaker intensity at its centre.

Counting individual Fourier coefficients loses that information. Instead, use a smooth filter which retains the entire escaping frequency band. The filter reassembles the oscillations of a coherent packet.

Let $U_h=a e^{-if/h}$ be the scalar wave formed from the accumulated phase $f$ and surviving amplitude $a$. For the exact prescribed L5-49 scalar equation, L5-50 proves a uniform approximation estimate

$$
\|\Phi_h-U_h\|_\infty
\le C(h\varepsilon^{-7}+h^2\varepsilon^{-12}).
$$

The filter $T_{h\varepsilon}$ selects transverse frequencies of order $(h\varepsilon)^{-1}$. Its action on the coherent wave is close to multiplication by the filter's value at the local scaled frequency $-\varepsilon f_Y$. On the compressed region this frequency lies in the passband and $a\ge e^{-3}$. If $h\le c_*\varepsilon^7$, for a sufficiently small fixed constant, the actual scalar solution therefore satisfies

$$
|T_{h\varepsilon}\Phi_h|\ge e^{-3}/2
$$

throughout the damping plateau on the compressed arc. The bound does not shrink with the size of the compressed region. The seventh-power condition is sufficient, not asserted necessary.

For the explicitly reconstructed periodic carrier of amplitude $A_{\rm car}=\nu N R_{\rm car}$, only a bounded number of physical frequency shells intersect the filter. At least one of them retains amplitude of order $A_{\rm car}$, at frequency of order $N/(h\varepsilon)$. When $R_{\rm car}\ge h^{-3}$, the ratio to the viscous threshold scale is at least a fixed multiple of $\varepsilon/h^2$; it exceeds the activation threshold within the sufficient corridor. The plateau then incurs a scale-independent selector charge of at least $c/\nu$.

**What has changed:** the variable-scale charge is no longer merely a dimensional suggestion. It is proved for this scalar equation and the explicit periodic reconstructed field. **What has not changed:** this field is not proved to be a selected whole-space unforced NSE solution. The actual three-dimensional dynamics must supply the coherent phase, surviving amplitude, and small projection errors. Otherwise destructive interference or unresolved scales can obstruct the transfer.

For the full derivative estimates, filter proof, and physical threshold calculation, see [L5-50 in the mathematical development](NS_CI_001_PACKET_DYNAMICS.md#9-l5-50-recover-the-wave-rather-than-count-its-coefficients).

### Can the actual fluid retain coherence? (L5-51)

L5-50 recovered the amplitude of a prescribed compressed wave. L5-51 takes a different step: it proves persistence of an initially coherent high-frequency component under the actual unforced whole-space Navier–Stokes equation, accounting for all newly generated nonlinear modes.

Two distinct geometries suppress self-interaction. First, if the wavevectors point in nearly the same or opposite directions, incompressibility makes the velocity nearly perpendicular to the directions of oscillation. Second, if vorticity is nearly a common signed multiple of velocity, the nonlinear force is largely a gradient absorbed into pressure. This second geometry is associated with common helicity and nearly Beltrami fields; it need not have a narrow angular direction.

At a normalized target frequency, suppose the coherent component has amplitude $R$, its Fourier absolute-integral norm is at most $MR$, its spectral width is $\delta$, and the remaining velocity has Fourier norm at most $\eta R$. In either geometry the projected nonlinear forcing of the heat-evolving coherent reference is at most $C_M\delta R^2$. A stability estimate for the exact nonlinear equation proves that a sufficient condition for small interference over one viscous time is

$$
\delta+\eta\le c_M e^{-B_MR^2}.
$$

This is an initial-snapshot condition, not an assumption about the future evolution. It is restrictive and conservative; its optimality is not asserted. Under it, the actual solution retains a physical shell whose amplitude is comparable to the initial coherent amplitude. For large enough normalized amplitude, the selector remains activated at a frequency comparable to $\lambda$ for a physical time $1/(\nu\lambda^2)$. Thus the actual solution incurs the charge

$$
\int_0^{1/(\nu\lambda^2)}\Lambda(t)^2\,dt\ge c/\nu.
$$

The proof includes smooth, finite-energy whole-space examples satisfying uniform energy and dissipation budgets. This is not simply a periodic shear or an infinite plane wave. It does not show that the escaping packet forms in actual NSE, or that arbitrary selected packets have this global spectral coherence. A local wave may coexist with many other strong components, even if it is coherent at its own location.

The central problem has therefore sharpened. **Can we replace the small global interference condition by a local, signed interference bound along a moving frequency probe?** Transport by lower modes should not be counted as destruction of the packet. Distortion and destructive interference must either be controlled, or shown to incur another physical charge. The [full mathematical development](NS_CI_001_PACKET_DYNAMICS.md#10-l5-51-coherence-in-the-actual-whole-space-equation) explains the two geometric mechanisms, the nonlinear stability proof, and this remaining selection problem.

### Follow the wave rather than watch a fixed point (L5-52)

A strong wave can pass a stationary observer and appear to vanish. Ordinary viscous decay can also be confused with interference. L5-52 creates an observer that moves with the far-low velocity and compensates for the linear viscous attenuation of a fixed frequency band. The compensation acts only within a smooth annular filter and over one viscous time, so its norm is uniformly bounded.

Let $C(t)$ be the signed amplitude registered by the observer, initially $A>0$. The moving centre is $X(t)$ and the probe $\phi_\lambda(t,x)$ is divergence-free. Directly from the weak Navier–Stokes equation,

$$
C'(t)=\int (u-\dot X)\otimes(u-\dot X):\nabla\phi_\lambda\,dx.
$$

Pressure, uniform transport and linear diffusion no longer appear as independent loss terms. Low-frequency interactions whose combined frequencies cannot reach the observed band cancel exactly. What remains is a signed nonlinear stress, containing at least one velocity component with frequency comparable to or greater than the observed frequency.

Call the local root-mean-square amplitudes of this high component and the intermediate-frequency component $B_H$ and $B_M$. Their weights decay away from the moving observer over a distance of order $\lambda^{-1}$. With a suitable far-low cutoff justified by the energy bound, the actual equation forces one of two outcomes for a sufficiently large normalized initial amplitude $R=A/(\nu\lambda)$:

- If the readout remains above half its initial value for one viscous time $1/(\nu\lambda^2)$, an actual physical shell stays activated and the selector charge is at least $c/\nu$.
- If the readout first falls to half its initial value at $t_1$, the mixed stress charge satisfies

$$
K([t_0,t_1])=
\int_{t_0}^{t_1}B_H(B_H+B_M)\,dt\ge c\nu R.
$$

The second cost is independent of the length scale when the normalized amplitude is held fixed. This is a necessary charge for loss of this observation, not necessarily the destruction of the entire wave. Its phase or polarization might have rotated, or it might have transferred to another frequency or location.

**What has changed:** no global Fourier alignment or small residual is required for this alternative. The exact equation supplies the stress identity and a quantitative loss charge. **What remains open:** the new stress charge is not known to be summable from the A2 and Leray budgets. The global dissipation estimate still allows it to become large at increasingly fine scales, and invoking finiteness of the very critical integral we seek would be circular.

The [full mathematical development](NS_CI_001_PACKET_DYNAMICS.md#11-l5-52-a-moving-probe-for-the-actual-nonlinear-stress) gives the weak-equation justification, spectral cancellation, cutoff choice and budget comparison. The next challenge is to distinguish harmless changes of the observer's readout from genuinely destructive interference, and control or charge the latter across selected episodes.

### Observe amplitude, not just a signed coordinate (L5-53)

A wave can rotate its phase or polarization without becoming weaker. Instead of following a single signed reading, L5-53 takes the magnitude of a complex vector response (both oscillation quadratures) and maximizes over position, orientation and comparable frequencies. Call the resulting envelope $\mathcal A_\lambda(t)$. A common phase change, a norm-preserving output polarization rotation, or a rigid translation of the field does not by itself reduce this envelope. It can still decrease when activity migrates outside its frequency bank; it is not an invariant of every possible change of wave structure.

At a maximizing observation, with $q=Z/|Z|$ the unit complex response, the weak Navier–Stokes equation gives the exact radial derivative $\mathcal A_\lambda'=\Re(\bar q\cdot F)$, where $F$ is the pressure-projected nonlinear force after heat compensation. Uniform transport and tangential rotations have zero radial contribution. The argument does not require a differentiable maximizing trajectory.

The low-low stress vanishes by frequency support. A genuinely far-low velocity can interact with the observed band only through a partner at a comparable frequency. Call the maximum amplitude of that wider guard band $G$. The remaining far-low contribution to relative amplitude loss is bounded by $CLG/\mathcal A_\lambda$, where $L$ is the supremum of its spatial gradient. Instead of assuming $G$ is small, choose the low-frequency cutoff adaptively:

$$
\theta=\frac{\mathcal A_\lambda}{\mathcal A_\lambda+G},
\qquad
\mu=\min\left(\frac{\lambda}{64},(\theta\Lambda)^{2/3}\right).
$$

The frequency units are those of the earlier far-low hierarchy. A smaller cutoff reduces the strain estimate but enlarges the intermediate band. With $D=\nu\|\nabla u\|_2^2$, the adaptive choice yields

$$
\frac{LG}{\mathcal A_\lambda}\le C\nu^{-1/2}\Lambda D^{1/2}.
$$

This right side is integrable under the A2 assumption and the Leray dissipation budget by Cauchy–Schwarz, uniformly in the observed frequency. No derivative of the cutoff or selector is used. The improvement is important: far-low deformation cannot repeatedly halve the optimized readout on disjoint episodes without spending a finite common budget.

If the envelope stays above half its initial value for one viscous time, the usual scale-independent selector charge applies. If it halves, the exact logarithmic loss is $\log 2$. It must be funded either by a fixed positive share of the integrable far-low budget or by the remaining mixed stress charge of size at least $c\nu R$. The latter is still uncontrolled. We have not proved that disjoint selected episodes can be packed, or that transfers outside the bank are harmless or costly.

The [full derivation](NS_CI_001_PACKET_DYNAMICS.md#12-l5-53-an-adaptive-coherence-envelope) explains the exact support cancellation, weak-equation maximum derivative and adaptive guard estimate. The next step is to separate the remaining near-active interactions from paired strict-high tails and seek a signed loss or scale-transfer budget.

### Two small waves can make a large slow beat (L5-54)

Strict-high shells are those above the actual dissipation selector, with amplitudes below their own viscous threshold. This is a relative restriction: a very fine wave may still have a large absolute amplitude. Two fine waves with nearly opposite wavevectors can create stress at the much coarser observed scale. They are like two close musical frequencies whose product produces a slow beat; the analogy describes frequency addition, not acoustic fluid dynamics.

L5-54 separates the strict-high pairs at a frequency $K$. Below it, the geometric sum of threshold bounds controls the force. Far above it, any contributing pair must consist of comparable frequencies, and their gradient energy controls the projected force. Before the observed envelope halves, the relative contribution obeys

$$
\frac{|\Re(\bar q\cdot F_{++})|}{A}
\le C\left(\frac{c_0^2\nu K^2}{R}
+\frac{\lambda^3D}{\nu^2 RK^2}\right).
$$

Here $\lambda$ is the observed frequency, $A$ its surviving envelope, $R$ its initial normalized overshoot, $D$ the physical dissipation density, and $F_{++}$ the pressure-projected stress of two strict-high factors. Choosing $K$ proportional to $\sqrt R\,\Lambda$ makes the near contribution summable from A2. The remote contribution is also summable if $R^2\Lambda^2\ge\lambda^3$ in fixed frequency units. This is a sufficient amplitude corridor, not a consequence of activation. Outside it there is an intermediate range of pairs not yet controlled by those budgets.

To test whether a stronger instantaneous bound is possible, the proof constructs actual smooth divergence-free finite-energy initial fields for the unforced whole-space equation. The observed component has amplitude $R\lambda$ at fixed large $R$ and viscosity one. The high packet has a carrier frequency $K_h=\lambda^{5/4}$, with small enough amplitude relative to that frequency that every high shell is strictly below threshold. Its two opposite modulated Fourier caps produce a slow beat that points directly against the observed complex response at every maximizing bank observation. The relative destructive force grows at least as $\lambda^{5/2}$, whereas $\Lambda^2$, $D$ and $\Lambda D^{1/2}$ grow at most as $\lambda^2$; the initial energy is bounded.

This excludes a uniform **instantaneous** common-budget estimate for the whole strict-high stress. Unlike earlier scalar ledgers, the construction is genuine initial data for a classical Navier–Stokes solution. But it is not a time-integrated counterexample. Its high wave has a much shorter viscous time $K_h^{-2}$ than the observed wave's time $\lambda^{-2}$. A force of order $K_h^2/R$ lasting only its own viscous time would cost order $1/R$; this is a scaling observation, not yet a bound on the actual nonlinear evolution.

The next challenge is therefore to track the lifetime and replenishment of high-frequency pairs. If the original pair decays, can we charge its effect once? If new pairs regenerate it, must that renewal consume another controlled resource? The [full derivation](NS_CI_001_PACKET_DYNAMICS.md#13-l5-54-the-strict-high-interference-gap) gives the precise stress split, sufficient corridor and signed initial-data calculation. Near-active interactions and episode packing also remain open.









For the exact hypotheses and derivations, including the finite positive-time reconstruction constants, the angular-length proof, the signed envelope, and the smooth escape construction, continue to [Where does the compression go?](NS_CI_001_PACKET_DYNAMICS.md).


## 5. Theorem-spine location

Authority is `DOMAIN_02_NAVIER_STOKES_CRITICAL_INTEGRABILITY_MASTER_PLAN.md`; LIVE state is tracker #55. The MATHCERT qualification is interface-only and leaves the analytic predicates and continuation bridge obligations explicit.

## 6. Debt audit

Open debt includes the restricted A2 estimate, selected whole-space packet extraction, control of expansion and signed phase production, uniform finite $h$ moment transfer, actual LP threshold reconstruction at fixed or escaping scales, non-overlapping episode selection, and the continuation/correspondence interfaces for the exact target class. The universal critical-integral estimate remains open.

## 7. Claim boundary

No regularity theorem, universal critical-integrability theorem, undecidability result, blow-up result, or independence result is admitted by the current protected state.

## Challenge ladder

| Stage | Duty | Completion test |
| --- | --- | --- |
| Exercise | Integrate $t^{-2/3}$ by hand | Obtain 3 |
| Exploration | Find exponents $\alpha$ with $2\alpha<1\le4\alpha$ | Give interval $[1/4,1/2)$ |
| Fixture | Replay exponent checker | Exact $2/3$ and $4/3$ |
| Lemma candidate | Prove $L^4\hookrightarrow L^2$ on $(0,T)$ | State dependence on $T$ |
| Open direction | Specify an equation-specific signed gain | Name actual PDE term and admissible bound |

## Certification path and continuation graph

Finite scalar checks are independently replayable. The real PDE theorem would require a source-normalized analytic proof of the critical estimate and its continuation/correspondence bridge, followed by independent review—not a finite simulation.

`scalar exponent fixture → critical scaling → conditional packet model → moment ledger → fixed-band tightness OR coherent variable-scale charge and whole-space persistence [CONDITIONAL] → selected NSE and packing [OPEN] → A2 [OPEN] → continuation / Cert handoff`

## Trust quartet

**Proved within stated models:** the elementary embedding, moment identities, conditional reconstruction inequalities, geometric angular bound and scalar escape obstruction. **Checked:** scalar exponent fixture; exact proof packages admitted through protected MATHSOLVE review and repository checks. **Open:** the selected whole-space PDE bridge, A2 and universal critical integrability. **External verification:** imported analytic continuation/weak–strong theorems and any promoted nonlinear estimate.

## Bibliography and source audit

| Source | Use | Audit state |
| --- | --- | --- |
| [NS-CI master plan](https://github.com/grandchallenge/MATH-PROGRAMME/blob/main/DOMAIN_02_NAVIER_STOKES_CRITICAL_INTEGRABILITY_MASTER_PLAN.md) | Exact PDE, solution class, obligations | Protected Programme authority |
| [Campaign tracker #55](https://github.com/grandchallenge/MATH-PROGRAMME/issues/55) | LIVE routing | Mutable, not proof authority |
| Primary LPS and Leray–Hopf results (source ledger in master plan) | Imported continuation and regularity tools | Must preserve source hypotheses |

**First executable learning step:** Replay both scalar integrals, then reproduce the fixed fourth-moment / vanishing second-moment example and the cancellation of the escaping frequency against its residence time. For the research completion test see the next section.


### The cost of renewing an interference pattern (L5-55)

The L5-54 instantaneous example suggests that a high-frequency pair has its own short lifetime. L5-55 turns this into an exact accounting identity in the actual weak Navier–Stokes equation. Two remote interacting frequencies $k,\ell$ create a much lower resultant $k+\ell$. Their viscous decay relative to that compensated resultant is

$$
\omega=\nu(|k|^2+|\ell|^2-|k+\ell|^2).
$$

It is positive and comparable to $\nu K^2$ for a remote pair at frequency $K$. Divide the projected pair-force symbol by this rate. The resulting quantity $B_{pj}$ is the pair's heat-resolvent stock: what its signed stress would expend through linear viscous decay, measured by the observed bank. This division is well-defined on the remote-pair support; it does not require reversing heat flow on arbitrary data.

Let $F_{pj}$ be the pair's actual force and $\mathcal R_{pj}$ its actual nonlinear renewal. The exact identity is

$$
\int_a^b F_{pj}\,dt
=B_{pj}(a)-B_{pj}(b)+\int_a^b\mathcal R_{pj}\,dt.
$$

The initial stock, its remaining terminal value, and genuine nonlinear changes in the two inputs are now distinct entries. Under heat evolution alone the renewal term is zero. Under the full equation it contains the two pressure-projected shell sources, including transport that may not destroy coherence. At a strict-high endpoint the stock of a comparable pair divided by the initial observed amplitude is bounded by $Cc_0^2/R$. Thus each pair has a finite allowance, but summing an increasing number of pairs or counting the same pair again at every selector entry can consume it repeatedly. The renewal term is weighted by the input pair's own heat time. The exact identity is for fixed observation labels; a corrected response handles maximizing labels without asserting false signed telescoping along them.

**Why the initial-stock entry is essential.** The earlier snapshot is now extended through an actual high-frequency viscous time. At viscosity one, take $K_h=\lambda^{5/4}$, $\varepsilon=\lambda/K_h$, and fixed large normalized overshoot $R$ with small fixed high-wave coefficient $\gamma$. A pair of opposite narrow caps evolves close to its heat reference: incompressibility suppresses its self-advection, and a Fourier norm stability estimate bounds all generated nonlinear modes by $C_R\varepsilon$ in high-frequency units. This proves the actual selector stays comparable to $\lambda$ throughout $I_\lambda=[0,K_h^{-2}]$. The high wave remains strictly subthreshold, yet its projected force points inward at every maximizing observation. The actual time integral satisfies

$$
\int_{I_\lambda}-\Re(\bar q\cdot F_{++})/A\,dt
\ge c\gamma^2/R>0.
$$

At the same time, the integrated selector, dissipation and mixed common budgets all tend to zero as $\lambda$ grows. This proves that an estimate of destructive relative strict-high stress by those three integrated densities alone cannot hold uniformly on arbitrary such intervals. The envelope does not halve on this interval; the construction is not a counterexample to A2, and it does not establish repeated renewal on a single trajectory. It shows that the destructive contribution of already stored stress must be included in an accounting law.

The [full derivation](NS_CI_001_PACKET_DYNAMICS.md#14-l5-55-the-heat-pair-transfer-ledger) supplies both the exact resolvent and the actual nonlinear short-time proof. The next task is to remove harmless coarse transport from the renewal term, control the remaining strain and triadic regeneration, and carry the stock across selector entries without paying repeatedly for the same initial resource. This is the precise stock-inclusive question still open.



### Follow the stock with the fluid (L5-56)

An existing interference pattern can travel without being regenerated. The previous pair ledger distinguished initial stock and nonlinear renewal, but its nonlinear source still contained this transport. L5-56 follows the stock with a divergence-free coarse velocity $v=S_\mu u$. Its material derivative is $\mathscr D_v=\partial_t+v\cdot\nabla$.

For a remote pair at frequency $K$, observed near frequency $\lambda$, the bilinear heat-pair resolvent has a transport commutator. It measures the difference between transporting the output and transporting both inputs:

$$
\mathcal C_v(B;a,b)=v\cdot\nabla B(a,b)-B(v\cdot\nabla a,b)-B(a,v\cdot\nabla b).
$$

The proof expands the heat integral into three ordinary convolution commutators. For each one the transport velocity appears only as the difference between two spatial points, bounded by its Lipschitz constant times their separation. Thus

$$
\|\mathcal C_v(B_{pj};a,b)\|_\infty
\le \frac{C\lambda}{\nu K^2}\|\nabla v\|_\infty\|a\|_\infty\|b\|_\infty.
$$

Uniform translation cancels exactly, and the high-frequency viscous weight is retained. There is no extra factor proportional to the ratio of the high and observed frequencies. A corresponding estimate using the two input energies permits summation over infinitely many fixed comparable remote pairs at one output scale.

The actual shell equation, split into the coarse velocity $v$ and remaining velocity $w=u-v$, now yields

$$
\mathscr D_v B_{pj}=-F_{pj}+V_{pj}+W_{pj}.
$$

Here $V_{pj}$ contains coarse deformation and the commutator, while $W_{pj}$ contains the heat-weighted nonlinear interactions of $w$ against itself. The latter may include transport by frequencies above the coarse cutoff; it is not yet a complete measure of genuine destruction.

Fix a set $\Sigma$ of remote pairs throughout the observation interval, rather than repeatedly entering and leaving the set according to the instantaneous selector. The energy bound controls the convergence of its signed stock, and the Leray dissipation bound gives time integrability of its cubic source at this fixed observed frequency. The corrected response $Z_{\rm corr}=Z+B_\Sigma$ has material derivative

$$
\mathscr D_v Z_{\rm corr}
=(F_w-F_\Sigma)+W_\Sigma+(E_{\rm out}+V_\Sigma).
$$

The terms in parentheses at the end are the entire coarse deformation of the corrected response. The other terms represent omitted interactions and above-cutoff renewal. This identity holds for actual Leray–Hopf solutions, not just a smooth model of a wavepacket.

Let $A_0$ be the initial observed amplitude, $G$ the guard-band velocity amplitude and $S$ a positive energy-based majorant of the fixed-pair stock. As in L5-53, an adaptive coarse cutoff with $\theta=A_0/(A_0+G+S)$ and $\mu=\min(\lambda/64,(\theta\Lambda)^{2/3})$ in fixed frequency units gives

$$
\frac{\|E_{\rm out}+V_\Sigma\|_{\rm bank}}{A_0}
\le C\nu^{-1/2}\Lambda D^{1/2}.
$$

The right side is integrable from A2 and Leray, independently of the number of remote pairs, their separation from the output scale and the stock-to-amplitude ratio. This is stronger than the previous bound on deformation of the uncorrected observer. The trade-off is that the cutoff can shrink and leave additional interactions in the residual.

The stock is now transported rather than repeatedly initialized. On the same bank, fixed pair set and flow, the signed endpoint terms telescope across adjacent intervals. Different observation scales or maximizing points do not automatically share a single stock account. Nor does fixing the pair set prove that each pair stays strictly above the selector. The cubic source is integrable for a fixed scale, but that bound grows with the observation frequency; we still need uniform control across selected episodes.

The [full mathematical development](NS_CI_001_PACKET_DYNAMICS.md#15-l5-56-transport-reduced-pair-renewal) supplies the commutator proof, weak-equation convergence and common budget. The next target is to distinguish strict-high self-renewal from near-active replenishment and test whether the former can be absorbed into viscous stock expenditure. The latter must be charged without counting a transfer twice. Stock across different banks, the remaining interactions and episode packing are still open.



### Can the high tail replenish itself? (L5-57)

The previous ledger separates transport, stored stress and nonlinear renewal. L5-57 answers a narrower question affirmatively: the *absolute* internal nonlinear renewal of a fixed remote strict-high tail can be paid by the viscous expenditure of a positive stock, with a sufficiently small threshold.

Take a fixed smooth high-pass tail $h=(1-S_{K_0})u$ and complementary velocity $v=S_{K_0}u$, with $K_0$ sufficiently larger than both the observed frequency $\lambda$ and the selector $\Lambda(t)$ throughout the interval (almost everywhere). Thus every shell of $h$ is strictly subthreshold. This is a condition on the interval, not something already proved from A2. The actual projected equation for $h$ splits into its internal tensor $h\otimes h$ and the complementary tensors $v\otimes v+v\otimes h+h\otimes v$.

For $0<s<1$, define

$$
\mathcal E_s=\tfrac12\||D|^{-s}h\|_2^2,\qquad
\mathcal D_s=\nu\||D|^{1-s}h\|_2^2.
$$

The stock is positive and discounts fine frequencies. Its exact weak-equation balance consists of viscous expenditure, an internal transfer $\mathcal T_s$, and signed complementary replenishment $\mathcal I_s$. The internal transfer satisfies $|\mathcal T_s|\le C_sc_0\mathcal D_s$. The proof uses separated-frequency interactions, in which the smaller input is bounded by its strict-high threshold, and comparable-frequency interactions, in which two $L^2$ input norms are tested against the threshold bound on the output. Summing the latter requires the positive exponent $\alpha=2(1-s)$.

Rescale the stock and its expenditure to match the observed bank:

$$
\mathcal P_s=\frac{\lambda^4}{\nu K_0^\alpha}\mathcal E_s,\qquad
\mathcal L_s=\frac{\lambda^4}{\nu K_0^\alpha}\mathcal D_s.
$$

The absolute sum of heat-weighted pair renewal terms from the internal tensor is bounded by $C_sc_0\mathcal L_s$, before any cancellation of their vectors. If $\eta_s=C_sc_0<1$, the signed stock balance gives

$$
\mathcal P_s(b)+(1-\eta_s)\int_I\mathcal L_s\,dt
\le\mathcal P_s(a)+\int_I\mathcal I_s^{\rm bank}\,dt,
$$

with $\mathcal I_s^{\rm bank}$ the complementary input in the same units. Thus internal renewal on the interval can cost at most $\eta_s/(1-\eta_s)$ times the net stock expenditure plus complementary input. In this ledger, it need not be assigned a separate unlimited allowance. The estimate majorizes the signed heat-resolvent stock, not the actual signed force itself, which might be small by cancellation.

**Two restrictions matter.** The threshold must satisfy the displayed smallness condition for the chosen exponent; one cannot silently replace the campaign's selector by a stricter selector and assume A2 still holds. And the exact inverse-square weight corresponds to $s=1$. At that endpoint the geometric summation becomes a shell count, so the present proof does not give a uniform bound there. This is a limitation of the proof, not an endpoint counterexample.

The complementary renewal, the stock normalized by observed amplitude across different banks, and the selection and packing of fixed-tail intervals are still open. The [full mathematical development](NS_CI_001_PACKET_DYNAMICS.md#16-l5-57-positive-stock-absorption-of-strict-high-self-renewal) supplies the actual weak-equation stock identity and the absolute cubic estimate. The next challenge is to trace complementary input across adjacent scale stocks: credit a receiving scale only when the supplying scale has paid the corresponding expenditure, without counting the same transfer twice.



### Conservation of energy is not yet conservation of useful coherence (L5-58)

We can now record physical transfer exactly once at each fixed frequency boundary. Let $\Pi(k,t)$ denote the signed outward kinetic-energy flux through frequency $k$. For the energy $e_i$ in the band between consecutive fixed cuts $k_{i-1}$ and $k_i$, and its viscous expenditure $d_i$,

$$
e_i(b)-e_i(a)+\int_a^b d_i\,dt
=\int_a^b[\Pi(k_{i-1})-\Pi(k_i)]\,dt.
$$

A debit from one band is the same credit to its neighbor. Summing adjacent balances cancels internal entries, including the intermediate boundaries of a transfer that jumps several bands. This is an exact identity of the weak Navier–Stokes equation for fixed finite partitions; it does not presume equality for the entire unfiltered kinetic energy or control the absolute sum of all transfers.

The positive stock of L5-57 assigns a different value to energy at different frequencies. If $m(k)$ is its decaying spectral weight, the exact stock balance has nonlinear input $\int_0^\infty m'(k)\Pi(k,t)\,dk$. For a finite family of stocks the prices add, rather than each stock claiming an independent copy of the flux. On a partition with constant weights the price at an interior cut is the difference of its two neighboring weights. Equal prices cancel; unequal prices leave a signed contribution. Its size and sign remain mathematical questions.

The complementary source of L5-57 also has this exact priced-flux representation. It cannot simply be called a debit from the lower-frequency field: the smooth cutoff fields overlap, and the mixed source does not itself give an antisymmetric transfer between two disjoint energy reservoirs.

**A normalization obstacle.** When we compare all dyadic observation banks with a fixed relative remote cutoff $K_0=L\lambda$ and a common overshoot $R$, the sum of their normalized positive spectral weights behaves like $r/(\nu^2RL^3)$ at high constituent frequency $r$. The combined stock therefore measures the critical $H^{1/2}$ energy, and its viscous expenditure the corresponding $H^{3/2}$ norm squared. These are stronger than the ordinary Leray budgets; assuming them would already imply the desired $L^4_tL^6_x$ estimate. This comparison is for an unrestricted reference family, not a proof about every sparse or dynamically selected family.

**An actual single-bank separator.** The issue is not just counting too many banks. Construct smooth finite-energy initial data with an activated wavepacket at frequency $\lambda$ and a remote high wave with fixed physical envelope and bounded amplitude, carried by Fourier caps of radius one near $\pm4L\lambda e_1$. The remote wave stays below its own shell thresholds and has nonvanishing kinetic energy. For fixed $R$ and $L$, the positive global stock divided by the active amplitude grows proportionally to $\lambda$.

Yet the product of any two remote shells has Fourier support near zero or $\pm8L\lambda e_1$, outside the observed annulus. The actual remote-pair force and signed heat-resolvent stock are exactly zero initially, at every bank point and label. In short, the positive stock can assign an arbitrarily large allowance to energy which cannot participate in the observed interference at all. This is an actual initial-data obstruction to the majorant, not an example of repeated coherence destruction or a counterexample to A2.

The [full mathematical development](NS_CI_001_PACKET_DYNAMICS.md#17-l5-58-conservative-cross-scale-transfer-and-observation-sensitive-stock) gives the fixed-cut weak balance, priced flux formula, critical normalization calculation and explicit spectral separator. The next task is to construct a positive resource sensitive to the pair correlations that can reach an observation bank, rather than the entire high-tail energy. Its renewal, transport and shared accounting across observations must still be established.



### Can invisible correlations become visible? (L5-59)

Rather than count all the energy of the high tail, define its hypothetical future force $G(t,\sigma)$ if the present tail were allowed to evolve by viscosity alone, compensating for the heat decay of the observed band. Its positive stock is

$$
\mathcal S(t)=\int_0^\infty\|G(t,\sigma)\|_{\rm bank}\,d\sigma.
$$

This stock measures only interference able to reach the observed band. It is zero for the invisible reservoir of L5-58, and it bounds the magnitude of the signed heat-resolvent stock. The actual equation gives $(\partial_t-\partial_\sigma)G=\mathcal R$, where $\mathcal R$ contains the nonlinear sources of the two inputs. The resulting weak-equation budget is

$$
\mathcal S(b)+\int_a^b\|F_h(t)\|_{\rm bank}\,dt
\le\mathcal S(a)+\int_a^b\int_0^\infty
\|\mathcal R(t,\sigma)\|_{\rm bank}\,d\sigma\,dt.
$$

Under pure viscosity this is an equality: the future profile simply shifts forward in its heat time. The source is integrable on any fixed bank by Leray, but the estimate is not uniform across increasing observation scales.

There is a new obstruction. Three remote transverse Fourier carriers can have no pair sum in the observed annulus, yet their triple sum can lie inside it. A pressure-projected cubic calculation gives nonzero renewal of the observed pair force. Replacing the carriers by narrow smooth Fourier caps produces actual real divergence-free finite-energy initial data, with a separate activated low packet. All remote shells stay below their thresholds on a short classical solution interval. Initially both the observable stock and force vanish, but the pure high nonlinear renewal is nonzero. The actual force then becomes visible; its generation near the chosen output cannot be cancelled by the initial complementary interactions.

Thus present pair visibility cannot pay for all its own future renewal. The [full mathematical development](NS_CI_001_PACKET_DYNAMICS.md#18-l5-59-positive-observable-heat-stock-and-cubic-visibility) proves the weak depletion inequality and the explicit cubic separator. The next question is whether a finite hierarchy of hidden correlations, rather than all tail energy or just the visible pairs, can provide the missing resource. No repeated coherence-loss trajectory or counterexample to A2 is established.



### A fourth wave exposes another hidden correlation (L5-60)

The triad example raises a natural question: can we simply keep both pair visibility and the pure cubic renewal as two stocks? L5-60 answers negatively for those particular stocks. In units of the observation frequency choose four remote carriers with wavevectors $(K,0,0)$, $(0,K,0)$, $(2K,3K,0)$ and $(-3K,-4K,1)$. No signed pair or triple reaches the observed band, but the sum of all four is $e_3$.

The geometry alone does not prove a nonlinear effect. We evaluated the full ordered, pressure-projected quadratic interaction tree and obtained a nonzero quartic coefficient. The [full derivation and exact symbolic calculation](NS_CI_001_PACKET_DYNAMICS.md#19-l5-60-quartic-visibility-beyond-pairs-and-triads) specify the transverse polarizations and the recurrence. Narrow smooth Fourier caps turn the carrier calculation into genuine real solenoidal finite-energy initial data, with a separate low packet activating the observed frequency. The remote shells are strictly below threshold on a short actual solution interval.

Let $\mathcal S_2$ denote the positive pair heat-stock and $\mathcal S_3$ the integrated norm of the pure cubic renewal profile. Both begin at zero, while their next, quartic renewal has nonzero magnitude. The actual force near the designated output has a nonzero second-order time coefficient. Thus visibility at orders two and three is insufficient to measure the potential for renewal at order four.

This does not rule out every finite hierarchy, especially an account retaining latent correlations at intermediate frequencies. Nor does it prove repeated coherence loss. The next test should be structural: can a convergent nonlinear-future functional capture such hidden correlations with a uniform budget, without reverting to the indiscriminate global-energy stock?



### Accounting for the entire nonlinear future (L5-61)

The cubic and quartic examples suggest tracking latent correlations through the autonomous future of the remote tail, rather than assigning a separate stock to each polynomial degree. Keep the fixed high pass $H$, and let $\Phi_\sigma(h)$ evolve the isolated tail by viscosity and its own projected quadratic interaction. For the critical Fourier norm

$$
X^{-1}(h)=\int |\widehat h(\xi)|/|\xi|\,d\xi
$$

a sufficiently small collective value $X^{-1}(h)\le\epsilon_*\nu$ gives a globally convergent, exponentially weighted mild flow. The positive future stock integrates the norm of its compensated observed force. The resulting bound is uniform in the observation frequency:

$$
\frac{\mathcal S_{\rm NL}(t,h)}{\nu\lambda R}
\le\frac C R\left(\frac{X^{-1}(h)}{\nu}\right)^2.
$$

The semigroup law gives an exact expenditure identity: the initial future stock equals the observed force spent during any elapsed interval plus the remaining future stock. All internally regenerated correlations are included in the nonlinear future. For an actual smooth interval on which the high tail stays in the same small collective ball, comparison with the autonomous flow yields

$$
\mathcal S_{\rm NL}(b,h(b))+
\int_a^b\|F(t,h(t))\|_{\rm bank}\,dt
\le\mathcal S_{\rm NL}(a,h(a))+
C\epsilon\lambda\int_a^b X^{-1}(J_h(t))\,dt.
$$

Here $J_h$ is the actual complementary interaction with the remainder of the velocity. Its common-budget estimate, including transport, is not yet established.

The collective hypothesis is substantive. Put a fixed small critical-amplitude wavepacket on each of many separated frequency scales. Every shell remains strictly below its viscous threshold, and their total kinetic energy stays bounded because the packet energies decrease geometrically. But the critical Fourier norm adds one equal contribution per packet and grows linearly in their number. Adding an activated low packet produces actual smooth initial data with this property. Therefore the per-shell criterion does not imply the collective smallness needed for our contraction.

The [technical development](NS_CI_001_PACKET_DYNAMICS.md#20-l5-61-a-convergent-nonlinear-future-stock) proves convergence, stability, exact autonomous expenditure, the forced comparison inequality and the collective-smallness separator. The next question is whether actual selected dynamics supplies a usable collective condition or a more local correlation-sensitive contractive norm. This is not an A2 proof.



### Separated waves can feed the same observable (L5-62)

The previous collective norm counts each frequency packet. Could we instead use the largest individual shell amplitude and ignore the number of separated packets? L5-62 establishes a specific obstruction. For critical shell amplitudes $b_p=\|h_p\|_\infty/(\nu\lambda_p)$, the heat-future observable obeys

$$
\mathcal S_{\rm heat}\le C\nu\lambda\sum_p b_p^2.
$$

The energy bound and a maximum shell threshold reduce this to a logarithmic scale allowance, not a constant allowance. There are real smooth activated initial data realizing that growth. At each separated scale $K_i$, use two transverse carriers $K_i e_1$ and $-K_i e_1+\lambda e_2$, with suitably narrow Fourier caps. Their sum is the same observed frequency $\lambda e_2$ at every scale. The actual pressure-projected pair coefficient has the same phase, so the contributions add. Each pair spends order $\gamma^2\nu\lambda$ over its own viscous time. The maximum shell amplitude remains small, and choosing the observed scale sufficiently large keeps the total kinetic energy bounded, even as the number $N$ of participating scales increases.

Consequently the heat-future stock relative to the active amplitude is at least $c\gamma^2N/R$. Moving the target into the high-pass region also gives a quadratic Picard coefficient that grows linearly with $N$ in the critical maximum-shell norm. This is a failure of the proposed quadratic contraction estimate, not a proof of nonlinear norm inflation.

There is an additional connection with the convergent nonlinear future: for each fixed finite datum, scale its amplitude to zero. The nonlinear stock divided by the amplitude squared tends to the heat-future stock. Thus a universal quadratic bound for the nonlinear stock using only the maximum critical shell amplitude is impossible, even on the collective small ball. A fixed nonvanishing threshold allowance, or a genuinely nonlinear estimate using additional dynamics, is not excluded.

The [full derivation](NS_CI_001_PACKET_DYNAMICS.md#21-l5-62-coherent-accumulation-across-separated-shells) includes the exact sign, support, energy and small-amplitude calculations. The next question is whether the actual nonlinear flow preserves or compensates this coherent accumulation over the successive viscous intervals. That requires nonlinear evolution estimates rather than an extrapolation from the quadratic coefficient.



### The coherent contributions survive actual evolution (L5-63)

L5-62 gave a quadratic obstruction, but that alone did not tell us whether higher nonlinear interactions would cancel the effect. L5-63 constructs a controlled actual nonlinear regime in which the effect survives. A triangular shear field has one component that evolves by viscosity alone, and a second component that is transported by the first without feeding back into it. This permits an exact equation for the second component, including all higher-order interactions.

Choose many separated carrier pairs with a common observed output. Each pair spends order $\gamma^2$ of coherent amplitude in normalized units during its own viscous time. The integrated transporting shear is at most $C\gamma/K_1$, where $K_1$ is the lowest carrier frequency. Thus the accumulated aligned impulse is of order $\gamma^2N$, but the full nonlinear correction to it can be made arbitrarily small by taking the carriers sufficiently remote.

The intermediate fast periodic family is converted to a genuine finite-energy whole-space solution. Instead of just cutting off a periodic field, we use a family of exact fast solutions whose initial amplitudes vary with a slow envelope, then project to divergence-free velocity. Its residual tends to zero uniformly in a Fourier norm, and actual mild-solution stability controls the difference on the crossing interval. This also controls the whole optimized observation bank, not only one scalar probe. The envelope loses more than half its initial amplitude; essentially all the destructive contribution comes from the pure remote tail, which remains strictly subthreshold.

Finally, choose the physical observation scale sufficiently large after the finite-energy realization. The selector integral, ordinary viscous expenditure and their mixed charge all tend to zero along the constructed family, while the relative loss of the bank stays at least one half. Even the initial kinetic energy can tend to zero. The [full mathematical development](NS_CI_001_PACKET_DYNAMICS.md#22-l5-63-actual-nonlinear-coherent-half-crossing) establishes the exact nonlinear coefficient, the whole-space residual and stability, and the physical scaling.

This eliminates a universal charge per crossing based only on the common integrals over that crossing. It does not eliminate an estimate that accounts for the prepared initial coherent reservoir. Nor does it give infinitely many crossings in one solution, or disprove the restricted A2 criterion. The next challenge is repeated replenishment: can such destructive coherence be rebuilt after expenditure, and what resource must that reconstruction consume?



### How much of a later loss must be replenished? (L5-64)

We now follow one actual solution. Split the velocity at a fixed orthogonal frequency boundary $K$. The high field $h$ is transported by the full actual velocity and receives a source $J$ from transport of the low field. The homogeneous high-field propagator $U(t,s)$ is energy-contracting: its $L^2$ norm decays at least as $e^{-\nu K^2(t-s)}$. This holds without requiring the collective Fourier norm to be small.

For a fixed horizon $B$, define a positive stock $\mathcal S_B(t)$ by integrating the observed pair force of the present high field propagated along the actual velocity until $B$, with no additional complementary input. The change in this stock plus the force already spent is bounded in absolute value by an observable source integral $\int_c^d\mathcal R_B(s)\,ds$. The source records the two pair products of the propagated complementary input with the propagated high field. Thus recovering depleted conditioned stock requires observable input. The account is retrospective: the initial stock already includes internal reorganization along the actual future advector. It is not a prediction from the current high field alone.

A separate physical estimate uses the actual signed energy flux $\Pi(K,t)$ through the cut. For $y=\|h\|_2^2$, $\kappa=2\nu K^2$ and $\Pi_+=\max(\Pi,0)$,

$$
y(t)\le e^{-\kappa(t-a)}y(a)+2\int_a^t e^{-\kappa(t-s)}\Pi_+(K,s)\,ds.
$$

This also follows from the weak energy inequality. The old energy reservoir loses memory exponentially. For a later observation interval $I$, a nonnegative discount $W_I(s)$ allocates the part of an earlier energy input that can still be spent during $I$. The integral of the pure high force is bounded by $C\lambda^4/\kappa$ times the discounted initial energy plus twice the discounted positive flux. For disjoint intervals at the same cut and bank, the sum of the discount weights is at most one. The same acquired energy cannot receive a fresh full allowance at every restart.

Once the inherited physical energy allowance is sufficiently depleted, a later substantial destructive contribution must receive positive new energy. The necessary amount for a fixed relative loss scales as $\nu^2 R K^2/\lambda^3$, so it is not yet a scale-independent charge. Depletion of observable coherence alone is not depletion of the energy reservoir: surviving waves may reorganize their phases without net energy input.

The [full mathematical development](NS_CI_001_PACKET_DYNAMICS.md#23-l5-64-trajectory-conditioned-replenishment-and-physical-memory-loss) proves both accounts and states their distinct limitations. The next task is to price correlation reorganization itself without knowing the entire future advector, with a common budget across selected frequencies. No repeated-episode construction or A2 closure is claimed.



### What a singularity must keep reconstructing (L5-65)

Instead of tracking individual coherence-loss events, magnify the actual fluid repeatedly as it approaches a hypothetical first singularity. Under A2, the dissipation-wavenumber integral on each fixed rescaled backward time slab tends to zero. Each fixed annular block of a bounded ancient limit must therefore obey the strict-high threshold in the limit.

A small-threshold rigidity lemma says that such a bounded ancient mild solution is spatially and temporally constant. The proof adds the low-shell threshold estimate and the independent high-shell estimate from the ancient heat equation, after removing any constant drift. This requires a sufficiently small LP-dependent threshold; comparison with the locked selector has not been completed.

At successive amplitude-doubling records $M_n$, the whole rescaled past is bounded. Consequently the amplitude-scale tangents flatten under the sufficient threshold condition, and the normalized doubling time $(M_n^2/\nu)(t_n-t_{n-1})$ must tend to infinity. A velocity Type I singularity is impossible under these hypotheses, because its ancient limit would decay backwards and therefore could not retain a nonzero constant.

The November 20, 2026 Alpöge–Buckmaster manuscript states that its proposed finite-energy singular solution converges to a decaying backward discretely self-similar profile in the homogeneous gradient norm, which implies $L^6$ convergence. Our conditional calibration proves that this nontrivial recurrent profile forces a nonvanishing selector charge on successive disjoint logarithmic time slabs. If the profile and convergence exist as claimed and the threshold comparison holds, the construction violates A2; it is not an A2 counterexample. The numerical certificate remains unreleased in the authors' repository, and our argument does not independently verify their theorem.

See the [technical development](NS_CI_001_PACKET_DYNAMICS.md#24-l5-65-terminal-rescaling-rigidity-and-the-obstruction-to-parabolic-reconstruction). The remaining problem is a possible larger-scale, high-Reynolds-number reconstruction of deformation and upper-band overshoot, not another refinement of a global coherence stock. A2 remains open.



### Deformation must escape the viscous magnification (L5-66)

Instead of magnifying absolute velocity, magnify at successive gradient records $M_n=\|\nabla u(t_n)\|_\infty$. The natural frequency is $K_n\asymp\sqrt{M_n/\nu}$. In a frame following a material particle, velocity increments are bounded by the gradient times distance. Exact annular kernel estimates then control both time variation and the high-frequency gradient without any bound on absolute velocity.

Under A2, every fixed rescaled annulus inherits the threshold even at a gradient record. Combining this with the high-frequency gradient estimate shows that all frequencies above any fixed fraction of $K_n$ carry at most $C\sqrt{c_0}$ of the normalized gradient. For a sufficiently small threshold, a fixed positive fraction of the record must come from lower frequencies. The locked threshold comparison remains open.

The energy bound prevents this remaining deformation from coming from arbitrarily low physical frequencies. There is an actual shell in an intermediate band, above order $(M_n/E)^{2/5}$ and below $o(K_n)$, with dimensionless Reynolds ratio tending to infinity. It must violate the actual viscous threshold. If the vorticity grows substantially on a bounded normalized record interval, the stretching inequality requires a corresponding input from the escaping larger-scale strain.

The [technical development](NS_CI_001_PACKET_DYNAMICS.md#25-l5-66-deformation-records-and-necessary-high-reynolds-scale-escape) identifies the remaining obstruction: an affine velocity gradient is invisible to homogeneous annuli and can be maintained by nonlocal pressure. The argument does not establish that such a gradient is realizable in a singular finite-energy solution, nor that its reconstruction requires divergent A2 expenditure. The next challenge is to control the evolution and pressure compatibility of the escaping band between records.



### What pressure must supply (L5-67)

At successive gradient records, the variation of the rescaled velocity gradient and pressure Hessian across a unit distance is bounded by order $c_0^{1/4}$ in the limit. Small variation does not imply small magnitude: an approximately constant anisotropic pressure Hessian can maintain deformation. Finite energy suppresses very low pressure output frequencies, and the A2 annular estimates suppress output above the natural gradient scale. Substantial pressure therefore comes from an intermediate output band, possibly generated by remote velocity pairs.

Following an actual fluid particle, a fixed coarse gradient obeys the material strain equation with a controlled small error. Where coarse vorticity has nonzero magnitude bounded below, write $a$ for the stretching rate along its direction, $b$ for strain misalignment, and $D$ for trace-free transverse strain. The directional equation has negative contributions $-a^2/2$ and $-|\omega|^2/6$, positive contributions $5|b|^2/3$ and $\|D\|^2/3$, and the signed directional pressure term. Consequently sustained nearly aligned axisymmetric stretching requires a favourable anisotropic pressure contribution if the positive geometric terms are insufficient. Other geometries can instead supply those terms.

The [technical development](NS_CI_001_PACKET_DYNAMICS.md#26-l5-67-pressure-localization-and-the-directional-stretching-alternative) gives the exact coefficients, threshold errors and intermediate pressure cost. Neither pressure nor the compensating geometry has yet been shown to require divergent selector expenditure. No universal alignment assumption or A2 conclusion is made.



### The escaping velocity supplies its own pressure (L5-68)

Incompressibility makes remote pressure inputs less dangerous than an unrestricted sum of gradient products suggests. Two comparable high-frequency velocities producing a lower-frequency pressure Hessian carry a squared output/input frequency ratio. Its geometric summability removes the earlier logarithmic high-pressure loss. The full pressure difference between the actual velocity and its low part is bounded by the maximum gradient times the sum of high block gradients.

At gradient records, a shell cannot turn off its excess amplitude instantaneously in the material frame. Its time of activity contributes to the selector integral. The sum of the squared-frequency occupation charges of all shells is at most four thirds of that integral in normalized units. Combining persistence and viscous damping gives a quantitative escaping cutoff, of order $K_n\sqrt{C\delta_n+D_n^{-1/2}}$, where $\delta_n$ is the selector expenditure on a fixed enlarged record slab and $D_n$ the preceding normalized history. Both deformation and its generating pressure lie below this cutoff up to a small threshold-dependent error.

Finite energy then requires a normalized selector charge at least $c\nu E^{-4/5}M_n^{-1/5}$ at each sufficiently large gradient record, conditional on sufficient locked-threshold smallness. This recovers the classical time-integrability exponent $5/2$ but does not improve it. The charge decreases with record size; A2 alone does not exclude it. The remaining question is how the escaping high-Reynolds low velocity can maintain its own deformation and pressure on times much shorter than its viscous time. See the [technical development](NS_CI_001_PACKET_DYNAMICS.md#27-l5-68-log-free-pressure-input-localization-and-quantitative-occupancy).



### Amplification and production of fine structure are distinct (L5-69)

A fixed buffer around the escaping low cutoff lets us retain the actual low field's Euler equation. The gradient of its acceleration defect is bounded by the total high block gradient times the maximum gradient, plus the low-scale viscous term. Thus on a bounded normalized record slab the low field follows its own pressure-coupled, nearly inviscid dynamics up to the small threshold-dependent error. Its material vorticity follows the deformation matrix of its actual flow plus a controlled source error. Transverse compression is necessary for volume-preserving stretching, but the presence of a consequential vorticity contrast in the compressed direction is not guaranteed.

The direct moving-annulus estimate tracks actual gradient transfer. Writing $G_j$ for the sum of all block gradient amplitudes above index $j$, and $m$ for the maximum velocity gradient, it gives

$$
G_j(t)\le G_j(s)+C\int_s^t m(r)G_{j-L}(r)\,dr
$$

with a fixed number of frequency steps $L$. Iterating across a large gap yields an initial finer-tail allowance and a factorial remainder. If the initial allowance is sufficiently depleted, producing a fixed relative fine-gradient demand requires accumulated strain at least of order the logarithm of the frequency ratio. This is a restriction on the speed of producing new fine structure, not evidence that the cascade must occur. The inherited finer structure need not be negligible under A2.

See the [technical development](NS_CI_001_PACKET_DYNAMICS.md#28-l5-69-escaping-field-evolution-and-finite-strain-frequency-propagation). The next question is whether repeated low-field amplification necessarily creates material contrasts which survive compression and require finer active scales. No uniform A2 charge has been derived.


### Material contrasts and directional compression (L5-70)

Finite energy guarantees that every ray from a region of strong low-frequency vorticity eventually meets weaker vorticity. It does not guarantee that the contrast is nearby on the relevant scale. Following actual material particles, the Cauchy formula with the L5-69 forcing defect bounds the amount of initial material line that can be amplified to match a central vortex. A surviving contrast compressed into a sufficiently small region requires fine gradients.

The directional version transports the normal of an initial material plane. Its projection onto the central vortex direction controls a conditional lower demand on the actual fine-gradient tail. Volume preservation does not force that projection to be substantial: the vortex may remain tangent to the compressed planes, and compression at a point need not extend over the whole contrast-bearing line. These are exact remaining alternatives, not singular solution examples. See [the detailed packet development](NS_CI_001_PACKET_DYNAMICS.md#29-l5-70-material-contrasts-and-compressed-covector-constraints).

### Vortex flux must be reconstructed (L5-71)

Circulation around a circle equals the signed vorticity flux through its disk. A disk-average Fourier multiplier can detect the gradient in each annular velocity block. At an A2 gradient record, the dominant escaping low gradient therefore forces unbounded circulation in units of viscosity on physical round circles whose radii shrink to zero. This does not require the record to have a strong local vorticity value or a prescribed alignment.

Following these disks backward by the actual full velocity, Kelvin's equation says that the large terminal circulation must come from large initial material circulation or positive viscous flux production. Finite initial energy does not give a bound on the circulation of arbitrarily deformed material loops. In the buffered low velocity, the small Euler defect gives an additional bound on circulation change along its own material flow. A strong coherent low vortex must inherit most of its flux over a bounded record slab when the threshold-dependent error is sufficiently small. Stretching a coherent tube of bounded flux cannot produce arbitrarily large width relative to its viscous length.

See [the technical development](NS_CI_001_PACKET_DYNAMICS.md#30-l5-71-necessary-circulation-divergence-and-material-flux-reconstruction). The next task is to control the acquisition or recruitment of material flux. Neither the initial material geometry nor the signed viscous input has been priced by A2.

### The circulation is inherited over growing deformation intervals (L5-72)

The round-circle detector can be strengthened by selecting circulation per unit perimeter. Kelvin's viscous circulation change is a boundary integral of the velocity Laplacian. The actual record gradient and annular heat estimate bound that Laplacian uniformly in record units. Although the transported loop may grow backward in time, its perimeter grows by at most the exponential of the elapsed normalized time. Consequently the total absolute circulation variation, divided by the terminal circulation, tends to zero over a logarithmically growing number of natural record deformation times. Both the terminal loop and its material predecessors on this interval shrink physically. No coherent-vorticity or persistent alignment assumption is needed.

There is also a direct price in the selector integral: it is bounded below by a constant times the four-thirds power of the inherited circulation times the time integral of the inverse four-thirds power of the actual material perimeter, with the energy and viscosity factors. This preserves the effect of the true loop geometry. Using only the worst exponential length expansion still recovers the classical decreasing charge. See [the technical development](NS_CI_001_PACKET_DYNAMICS.md#31-l5-72-perimeter-normalized-circulation-inheritance-and-material-occupancy). Recent viscous acquisition is negligible, but recruitment before this growing terminal interval remains unresolved.

## 8. First executable step

Calibrate the locked threshold and investigate the long-history material recruitment of circulation on the shrinking predecessor loops. Use the actual inverse-perimeter occupation inequality; the worst exponential perimeter distortion is still insufficient to close A2.
