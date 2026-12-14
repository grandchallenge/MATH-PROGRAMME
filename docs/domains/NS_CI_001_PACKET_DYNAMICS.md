---
hide:
  - navigation
---

# Where does the compression go?
 
*The mathematical development of NS-CI-001, from the moving packet to the escaping frequency.*

!!! info "Research status · 14 December 2026 · through L5-72"
    **Supported:** exact identities, conditional reconstruction estimates and smooth countermodels in a one-dimensional scalar normal form; exact periodic shear calibration; and a sufficient initial-data nonlinear persistence theorem and a moving-probe stress-charge dichotomy for actual finite-energy whole-space Navier–Stokes; an optimized annular envelope and summable relative far-low strain under A2 and Leray. **Open:** extraction and control of these packets in selected unforced whole-space three-dimensional Navier–Stokes, and the restricted A2 theorem. The MATHCERT qualification is interface-only, not independent certification of the analytic results below. Read the [accessible research guide](NS_CI_001_RESEARCH_GUIDE.md) for the starting question and exercises; follow [MATHSOLVE #59](https://github.com/grandchallenge/MATHSOLVE/issues/59) for the live frontier.

## 1. A small structure carrying a large frequency

A fluid can transfer activity to finer scales without increasing total kinetic energy. The research question is whether such activity must consume a finite budget in a way that rules out an unending sequence of increasingly fine, dangerous episodes.

We work under the **restricted** A2 hypothesis that the squared dissipation wavenumber is time-integrable:

$$
\int_0^T\Lambda(t)^2\,dt<\infty.
$$

In the programme's Littlewood–Paley convention, $\Lambda=\lambda_Q$ marks the transition to shells above the active threshold. At strict-high indices $p>Q$, the viscous-scale threshold is satisfied; a reconstructed violating shell forces $Q\ge p$. The goal is to obtain the critical $L_t^4 L_x^6$ estimate from this assumption together with the Leray–Hopf energy budget, without assuming regularity in advance. The original universal NS-CI question does not include A2 as a given.

Consider a carrier of amplitude $A_{\mathrm{car}}=R_{\mathrm{car}}\nu N$, base frequency $N$, effective shear Reynolds parameter $r\le R_{\mathrm{car}}$, and small parameter $h=r^{-1/3}$. The conditional model for its transverse profile is

$$
\partial_s\Phi_h+v_h\partial_Y\Phi_h
+ih^{-1}G_h\Phi_h
=h^2(\partial_Y^2-1)\Phi_h+r_h,
\qquad
dt=\frac{h^2}{\nu N^2}\,ds.
$$

Here $s$ is critical time, $Y$ is a periodic transverse coordinate, $v_h$ is transport, $G_h$ is real phase production, and $r_h$ is a residual. The symbols $r$ and $r_h$ have different meanings. The scalar equation is a **conditional reduction**, not a representation theorem for arbitrary three-dimensional flows.

The route to this model was itself an investigation. [L5-31](https://github.com/grandchallenge/MATHSOLVE/blob/e5ceb53cf89c125cb6b6d3ffdf8c2d15081c3724/work_packages/NS_CI_R014_A2_L5_31_C2_GENERAL_SHEAR_PROFILE.md) verifies the mechanism in exact unforced periodic coherent heat shears with a fixed finite profile; L5-32 shows that accumulated phase, not instantaneous profile freezing, is what matters. L5-33 finds the $O(h^3)$ direction-defect corridor under uniformly nondegenerate coupling when the defect is treated as a residual. L5-34 absorbs arbitrary spatially uniform direction motion by translation, but rapid translation can average the phase away. [L5-35](https://github.com/grandchallenge/MATHSOLVE/blob/e5ceb53cf89c125cb6b6d3ffdf8c2d15081c3724/work_packages/NS_CI_R014_A2_L5_35_C2_DIRECTION_DEFORMED_FRAME.md) incorporates spatially varying direction motion as a characteristic diffeomorphism under bounded smooth geometry. L5-38 identifies a far-low raw derivative budget and the amplitude-denominator problem; L5-39 shows that a small carrier amplitude can create large normalized direction gradients even in an exact periodic NSE solution. L5-40 through L5-43 narrow the issue to packet occupation and intrinsic, packet-weighted compression. The six results below address the actual evolving moment densities.

### Follow the packet rather than the coordinate grid

Write $Y=\chi(s,Z)$, where $Z$ labels the initial transverse position, $\chi_s=v\circ\chi$, and $J=\partial_Z\chi>0$. In the smooth limiting frame let

$$
F_s=G\circ\chi,\quad H=\partial_ZF,\quad
\xi=\frac{H}{J},\quad R=|A|^2,\quad \rho=JR.
$$

Here $A$ is the limiting demodulated amplitude, not the physical carrier amplitude. The exact chain rule turns $\partial_Y^2$ into $J^{-2}\partial_Z^2-J^{-3}J_Z\partial_Z$. Removing the rapidly oscillating phase gives the leading amplitude law $A_s=-\xi^2 A$. Put $\alpha=v_Y\circ\chi$ and $g=G_Y\circ\chi$. The resulting system is

$$
J_s=\alpha J,\qquad H_s=Jg,\qquad
\xi_s=g-\alpha\xi,\qquad R_s=-2\xi^2R.
$$

Compression means $\alpha<0$; it reduces $J$ and raises the frequency of a previously accumulated phase. The physical measure is $dY=J\,dZ$, so large local frequency does not imply large physical mass.

We use the unnormalized circle measure $dZ$ of total length $2\pi$ in the following models, and a consistent Parseval normalization. Define

$$
Q_{2k}(s)=\int \rho|\xi|^{2k}\,dZ,\qquad
M_0=Q_0,\qquad D_{2k}=\int_0^S Q_{2k}(s)\,ds.
$$

Under the fixed smooth bi-Lipschitz frame, accumulated-phase convergence, initial profile and small semiclassical residual hypotheses of L5-35, $M_0,Q_2,Q_4$ are limits of the physical scaled Fourier moments $\sum_n|c_n^{(h)}|^2$, $h^2\sum_n n^2|c_n^{(h)}|^2$, and $h^4\sum_n n^4|c_n^{(h)}|^2$. The sixth moment below is a limiting-frame auxiliary moment; no sixth-order Fourier transfer is assumed. Moment transfer for a family of degenerating frames needs additional uniform evidence.

## 2. L5-44: the exact ledger

Let $q_j=\rho|\xi|^j$ for even $j$. Differentiation, using the equations above, gives

$$
(q_2)_s=\alpha_-q_2-\alpha_+q_2
+2H g R-2q_4,
\qquad
\alpha_\pm=(\pm\alpha)_+.
$$

Set $C_2^\pm=\int_0^S\int\alpha_\pm q_2\,dZ\,ds$ and $P_{\rm tot}=\int_0^S\int 2HgR\,dZ\,ds$. When $H(0)=0$,

$$
\boxed{C_2^-=Q_2(S)+C_2^+-P_{\rm tot}+2D_4.}
$$

Every term has a meaning. Compression adds second moment; expansion removes it; phase production can have either sign; viscosity drains it through the fourth moment. Persistent compression cannot disappear from this account. But the account is not yet a proof of physical cost: the expansion and signed source channels can compete, and the moment terms must still be related to actual activated shells.

**Support:** exact continuum identity under the limiting-frame hypotheses. [Protected L5-44](https://github.com/grandchallenge/MATHSOLVE/blob/e5ceb53cf89c125cb6b6d3ffdf8c2d15081c3724/work_packages/NS_CI_R014_A2_L5_44_C2_DIRECTION_CRITICAL_DENSITY_BALANCE.md).

## 3. L5-45: a large moment can hide in a tiny tail

Imagine distributing unit mass between zero frequency and one remote frequency $L$. Give the remote frequency mass $L^{-4}$. Then the fourth moment is 1, the second moment is $L^{-2}$, and the mass on any fixed annulus away from zero vanishes for large $L$. More generally, with a nonnegative bounded profile $w$ satisfying $w(0)=0$ and $\int_0^S w\,ds=1$, put mass $K w(s)/L^4$ at $L$ and the remaining mass at zero. This gives $D_4=K$ and $\sup_s Q_2(s)\to0$.

This refutes the moment-only implication. It does not construct an NSE packet. The order of differentiation also matters: $D_4$ is one differential order above the finite Leray dissipation budget. In the spatial and amplitude normalization used in L5-45, $\|u\|_2^2\asymp N^{-1}M_0$; the physical dissipation scales as $N^{-1}D_2$, whereas the corresponding second-derivative dissipation scales as $Nh^{-2}D_4$.

**Support:** exact moment counterexample and scaling audit. The stronger proposed necessity of a particular kurtosis ratio was not admitted. [Protected L5-45](https://github.com/grandchallenge/MATHSOLVE/blob/e5ceb53cf89c125cb6b6d3ffdf8c2d15081c3724/work_packages/NS_CI_R014_A2_L5_45_C2_D4_MOMENT_SEPARATOR.md).

## 4. L5-46: use a higher moment to keep the tail honest

The fourth-moment density obeys

$$
(q_4)_s=-3\alpha q_4+4\rho\xi^3g-2q_6.
$$

For $a=\alpha_-$ and $y=\xi^2\ge0$, the identity $(y-4a)^2(y+2a)/2=y^3/2-3ay^2+16a^3$ shows that $3ay^2\le y^3/2+16a^3$. The square inequality gives $4|\xi|^3|g|\le|\xi|^6/2+8|g|^2$. Spending these two halves of sixth-moment damping leaves

$$
\boxed{Q_4(S)+D_6\le
\int_0^S\int \rho(16\alpha_-^3+8|g|^2)\,dZ\,ds.}
$$

This is a sufficient budget, not a consequence already derived from A2.

Suppose on a fixed critical-time cylinder $M_0(s)\le M$, $D_4\ge d>0$, and $D_6\le K$. Cauchy–Schwarz in spacetime implies $D_4^2\le D_2 D_6$, so $D_2\ge L=d^2/K$. Hölder gives $D_4\le B=(MS)^{1/3}K^{2/3}$, and pointwise $Q_2^2\le M Q_4$ implies $\int_0^S Q_2^2\,ds\le MB$.

Define $m=L/(4S)$, $T_*=16MB^2/L^2$ and the set of times

$$
E=\{s: Q_2(s)\ge m,\ Q_4(s)\le T_*\}.
$$

The integral of $Q_2$ on $\{Q_2<m\}$ is at most $L/4$. The integral on $\{Q_4>T_*\}$ is also at most $L/4$, by Markov and Cauchy–Schwarz. Consequently

$$
\int_E Q_2\,ds\ge L/2,\qquad
|E|\ge\frac{L^2}{4MB}>0.
$$

On this time set the low frequencies cannot carry all the second moment and the high frequencies cannot carry it either. Indeed, after the stated finite $h$ transfer, assume $M_{0,h}\le2M$, $Q_{2,h}\ge m/2$, $Q_{4,h}\le2T_*$. Choose $a^2=m/(16M)$ and $b^2=16T_*/m$. Each excluded tail carries at most $m/8$ of second moment. Thus

$$
\sum_{a\le|hn|\le b}|c_n^{(h)}|^2\ge \frac{m}{4b^2}.
$$

For a fixed limit the successful time set has at least half the guaranteed measure for small enough $h$; varying limits require uniform-in-measure transfer. Positive measure is not necessarily a connected interval. A uniform pointwise physical threshold reconstruction on that set would then give selector cost of order $1/\nu$; neither extraction nor that reconstruction follows from this moment lemma alone.

**Support:** conditional continuum inequality, with explicit constants. [Protected L5-46](https://github.com/grandchallenge/MATHSOLVE/blob/e5ceb53cf89c125cb6b6d3ffdf8c2d15081c3724/work_packages/NS_CI_R014_A2_L5_46_C2_WEIGHTED_SIXTH_MOMENT_RECONSTRUCTION.md).

## 5. L5-47: the geometry of a turning carrier

Suppose a nonvanishing real vector trigonometric polynomial $b(Y)$ has degree at most $m$ and write $e=b/|b|$. Near a small amplitude, its unit direction can turn very rapidly. But the entire spherical curve cannot turn without limit:

$$
\int_0^{2\pi}|e'(Y)|\,dY\le 2\pi m.
$$

To see why, take a cyclic partition of the circle and choose a uniformly random hyperplane through the origin. For unit vectors $p,q$, the probability that the hyperplane separates them is their angle divided by $\pi$. For almost every normal $n$, the real scalar trigonometric polynomial $n\cdot b$ has at most $2m$ zeros, because multiplication by the appropriate power of the complex circle coordinate makes it a polynomial of degree at most $2m$. The expected number of sign changes bounds the sum of successive spherical angles by $2\pi m$. Refining partitions gives the spherical length bound.

Since $|b|^2|e'|^2\le|b'|^2$, it follows that

$$
\boxed{\int |b|^2|e'|^3\,dY
\le 2\pi m\|b'\|_\infty^2.}
$$

The constant does not depend on a positive lower amplitude bound, but the carrier must be nonvanishing; no extension through exact zeros is asserted.

For the explicit direction model $v=\beta(s)\ell(s)\cdot e$, where $|\ell|\le1$ and $\ell$ is spatially constant, the natural weight is carrier amplitude squared. The actual physical packet weight, however, is $w=R\circ\chi^{-1}$. The change of variables shows

$$
\int \rho\alpha_-^3\,dZ=\int w(-v_Y)_+^3\,dY.
$$

Introduce the mismatch $\mathcal E_C=\int_0^S\int(w-C|b|^2)_+(-v_Y)_+^3\,dY\,ds$. Then

$$
K_\alpha=\int_0^S\int\rho\alpha_-^3\,dZ\,ds
\le2\pi m C\int_0^S|\beta|^3\|b_Y\|_\infty^2\,ds+\mathcal E_C.
$$

For a phase profile $G$ of degree at most $\ell_0$ with $\|G\|_\infty\le L(s)$, Fourier coefficient bounds also give $\|G_Y\|_\infty\le\ell_0(\ell_0+1)L(s)$, hence a sufficient weighted source bound using $\int M_0 L(s)^2\,ds$. These estimates need actual extraction and occupation information.

**Exact shear calibration.** The periodic unforced velocity $u=a_0e^{-\nu k^2t}(0,\varepsilon\cos(kx),\sin(kx))$ is divergence-free and has zero advective term, so solves the heat equation and NSE. Its energy, dissipation and shell-supremum envelopes remain bounded independently of $\varepsilon$ at fixed $a_0,k,\nu$. The normalized carrier $b=(\varepsilon\cos Y,\sin Y)$ has $r_b^2=\varepsilon^2\cos^2Y+\sin^2Y$. For $B=\sin Y/r_b$,

$$
B'=\frac{\varepsilon^2\cos Y}{r_b^3}.
$$

On $|Y-\pi|\le\varepsilon$, $r_b\asymp\varepsilon$ and the negative derivative is at least a constant times $\varepsilon^{-1}$. The integral of $r_b^p(-B')_+^3$ diverges at least as $\varepsilon^{p-2}$ for $0\le p<2$. The exponent two is sharp in this family for the absolute cubic mechanism. The scalar transport $v=B$ is an imposed model, **not** the actual transverse transport of the shear, whose $x$ velocity is zero. With zero phase source it can have $w=1$, illustrating the occupation gap.

**Support:** exact geometric theorem and exact periodic calibration; the occupation interface remains conditional. [Protected L5-47](https://github.com/grandchallenge/MATHSOLVE/blob/e5ceb53cf89c125cb6b6d3ffdf8c2d15081c3724/work_packages/NS_CI_R014_A2_L5_47_C2_CARRIER_WEIGHTED_ANGULAR_OCCUPATION.md).

## 6. L5-48: use the damping history, not the sum of all strain

A spring can be compressed and released many times without accumulating the displacement obtained by adding all its compression distances. Similarly, the signed history of the frame matters more than an unsigned strain total.

Let

$$
\mathcal V(Z)=\sup_{s\le S}\frac{|H(s,Z)|^4}{J(s,Z)^3}
=\sup_{s\le S}J(s,Z)|\xi(s,Z)|^4.
$$

The identity $2\rho|\xi|^6=-J|\xi|^4 R_s$ permits integration against the positive measure $-dR$. That measure has mass $R(0,Z)-R(S,Z)$, and the terminal fourth moment is bounded by $\mathcal V R(S,Z)$. Adding the two contributions gives

$$
\boxed{Q_4(S)+2D_6\le\int R(0,Z)\mathcal V(Z)\,dZ.}
$$

The damped amplitude cannot be consumed repeatedly without replenishment. The remaining envelope is geometric and source-dependent. Since $H(s)=\int_0^s J(t)g(t)\,dt$ and $J(t)/J(s)=\exp(-\int_t^s\alpha)$, it retains the signed compression and expansion history. Even replacing the source by its absolute value preserves this signed integrating factor:

$$
\mathcal V(Z)\le
\sup_{s\le S}\left[
\int_0^s J(t,Z)^{1/4}
e^{-\frac34\int_t^s\alpha(\sigma,Z)\,d\sigma}
|g(t,Z)|\,dt\right]^4.
$$

This bound does not require the absolute occupation excess to be controlled.

**A nondegenerate countermodel to necessity.** Reuse the elliptic $B_\varepsilon$ above but prescribe $v_\varepsilon=\sin(\omega_\varepsilon s)B_\varepsilon(Y)$ and $G=\sin Y$. If $\psi_\varepsilon$ is the autonomous flow of $B_\varepsilon$, the characteristic is exactly

$$
\chi_\varepsilon(s,Z)=\psi_\varepsilon((1-\cos(\omega_\varepsilon s))/\omega_\varepsilon,Z).
$$

For each fixed $\varepsilon$ the autonomous flow tends to the identity in $C^4$ as its flow time tends to zero. Choose $\omega_\varepsilon$ large enough to make $\chi_\varepsilon$ converge in spatial $C^4$ uniformly in $s$. Then $J_\varepsilon\to1$, $\xi_\varepsilon\to s\cos Z$ and $R_\varepsilon\to\exp(-2s^3\cos^2Z/3)$ uniformly. The fourth integrated moment remains positive and the sixth remains bounded. Yet on a positive fraction of times and the arc of length $2\varepsilon$, the negative strain is at least a constant times $\varepsilon^{-1}$, and $w$ stays bounded below. Therefore $\mathcal E_C$ diverges like at least $\varepsilon^{-2}$ for every fixed $C$. This is a prescribed scalar family, not a trajectory of the exact periodic shear. It shows absolute occupation control is not necessary even with nonzero mixing; it does not prove the signed envelope is controlled by selected NSE.

**Support:** exact continuum inequality and smooth limiting-frame countermodel. [Protected L5-48](https://github.com/grandchallenge/MATHSOLVE/blob/e5ceb53cf89c125cb6b6d3ffdf8c2d15081c3724/work_packages/NS_CI_R014_A2_L5_48_C2_SIGNED_PHASE_AMPLIFICATION_DAMPING.md).

## 7. L5-49: construct actual escape within the coupled frame

The earlier abstract two-point distribution was not constrained by the frame equations. Can the exact scalar dynamics realize its obstruction? Yes.

Take $S=4$, a fixed label arc $I$ near zero where $\cos Z\ge1/2$, and a smooth periodic function $k$ with $k'\ge-1$ everywhere and $k'=-1$ on $I$. A smooth bump equal to one on $I$ and with mean strictly between zero and one, rescaled to give derivative of mean zero, constructs such a $k$.

Let $L(s)=\min(1,\max(0,2-s))$. Smooth it by convolution with a positive unit-integral smooth kernel supported in $[-\delta,\delta]$, where $\delta=\varepsilon^2/4$. Write the smoothed function as $L_\varepsilon$. Put

$$
j(s)=\varepsilon^2+(1-\varepsilon^2)L_\varepsilon(s),
\quad
\chi(s,Z)=Z+(1-j(s))k(Z),
\quad
J=1+(1-j)k'.
$$

For $0<\varepsilon\le1/2$, the lift is an orientation-preserving degree-one circle diffeomorphism: $J\ge j>0$, $J=j$ on $I$, and the initial map is identity. The induced velocity $v=-j'k\circ\chi^{-1}$ has uniformly bounded amplitude because $|j'|\le1$. Its spatial derivatives need not be uniformly bounded.

Generate phase before compression: choose smooth nonnegative $\eta$ supported in $(0,1/2)$ with integral one, and $G=\varepsilon\eta(s)\sin Y$. During that support the map is identity. Thus $H=\varepsilon\cos Z\int_0^s\eta(t)\,dt$, with $|H|\le\varepsilon$ and $H=\varepsilon\cos Z$ afterwards. The source derivative is small. Define

$$
\xi=H/J,\qquad R(s,Z)=\exp\left(-2\int_0^s|\xi(t,Z)|^2dt\right).
$$

These solve the characteristic equations exactly; $M_0=\int JR\le2\pi$.

### Why the packet survives long enough

For the middle part of the compression ramp, $1-\delta\le s\le2-\delta$, monotonicity of the unsmoothed ramp implies $j(s)\ge\varepsilon^2+(1-\varepsilon^2)(2-s-\delta)$. Hence

$$
\int_{1-\delta}^{2-\delta}\xi^2\,ds
\le\int_0^1\frac{\varepsilon^2\,dz}
{[\varepsilon^2+(1-\varepsilon^2)z]^2}=1.
$$

The smoothed end costs at most $1/2$ because it lasts $2\delta$ and $\xi^2\le\varepsilon^{-2}$. Before the ramp the cost is at most $\varepsilon^2$. Over the first $\varepsilon^2$ of the plateau starting at $s_*=2+\delta$, an additional cost of at most one gives $R\ge e^{-6}$. On $I$ in that plateau, $J=\varepsilon^2$ and $|H|\ge\varepsilon/2$.

| Quantity on the compressed arc during this plateau | Scale |
| --- | --- |
| physical length of the arc | $\varepsilon^2\lvert I\rvert$ |
| phase derivative in label coordinates | $\varepsilon$ |
| local physical scaled frequency | $\varepsilon^{-1}$ |
| amplitude squared | bounded below independently of $\varepsilon$ |
| fourth-moment density per label | $\varepsilon^{-2}$ |
| sixth-moment density per label | $\varepsilon^{-4}$ |
| plateau duration used in lower bound | $\varepsilon^2$ |

This is a scaling table for the analytic construction, not simulation data. It explains the coexistence of a small physical region, a very fine phase, and a finite surviving local amplitude.

Consequently

$$
D_4\ge |I|e^{-6}/16,\qquad
D_6\ge |I|e^{-6}/(64\varepsilon^2).
$$

Moreover $H^2/J\le1$ and $2\rho\xi^4=-(H^2/J)R_s$, so $D_4\le\pi$. Split the second moment into $J>\varepsilon$ (where $\rho\xi^2\le\varepsilon$) and $J\le\varepsilon$ (where $2\rho\xi^2=-JR_s\le-\varepsilon R_s$). This gives

$$
D_2\le2\pi S\varepsilon+\pi\varepsilon\to0.
$$

Define $\mu_s$ as the pushforward of $JR\,dZ$ by $\xi$. If $|\xi|\ge a>0$, then $J\le\varepsilon/a$. Therefore, at every time,

$$
\mu_s(\{|\xi|\ge a\})\le2\pi\varepsilon/a.
$$

**The coupled escape result:** $D_4$ remains bounded and bounded away from zero, $D_6$ and $\int R(0)\mathcal V$ diverge, $D_2\to0$, and mass in every fixed annulus disappears. The signed phase envelope from L5-48 is at least $1/(16\varepsilon^2)$ on $I$.

For each fixed $\varepsilon$ the smooth frame and phase satisfy the fixed-frame hypotheses of L5-35 with constants depending on $\varepsilon$. Set $v_h=v$, $G_h=G$, initial $\Phi_h=1$, residual zero. First take $h\to0$ at fixed $\varepsilon$; then choose a diagonal $h_\varepsilon\to0$ so that the integrated second and fourth Fourier moments approximate $D_2,D_4$ within $\varepsilon$. Markov gives

$$
\int_0^S\sum_{a\le|h_\varepsilon n|\le b}|c_n(s)|^2\,ds
\le a^{-2}(D_2+\varepsilon)\to0.
$$

This is a conditional finite $h$ scalar PDE result. It is not a uniform convergence theorem over degenerating frames, nor an actual whole-space Navier–Stokes trajectory.

**Support:** exact smooth construction, continuum inequalities, and fixed-frame transfer followed by a diagonal choice. [Protected L5-49](https://github.com/grandchallenge/MATHSOLVE/blob/71a2c94d6ef0c6fe41589e32227168e874fbe098/work_packages/NS_CI_R014_A2_L5_49_C2_COUPLED_COMPRESSION_ESCAPE.md).

## 8. Follow the escaping scale: the question posed by L5-49

The obstruction suggests changing the target rather than insisting on a predetermined annulus. For the constructed plateau the candidate physical frequency and physical duration scale as

$$
\lambda_{\rm escape}\asymp\frac{N}{h\varepsilon},
\qquad
\Delta t\asymp\frac{h^2\varepsilon^2}{\nu N^2}.
$$

The product $\lambda_{\rm escape}^2\Delta t\asymp1/\nu$ is independent of the compression parameter. This is a promising **conditional scaling observation**, not a selector lower-bound theorem. A high-frequency wave can be too weak to violate the threshold $c_0\nu\lambda_p$ for any physical block $u_p$. A large fourth moment measures frequency-weighted squared mass, not an automatic $L^\infty$ amplitude.

In the earlier fixed-band bridge, mass in $O(h^{-1})$ modes supplies one Fourier coefficient of size at least a constant times $h^{1/2}$; the reconstruction contract converts that into physical block amplitude. With escaping scales, both the number of modes and the lower mass can change. One must prove a quantitative amplitude bound at the actual escaping frequency and keep the duration and physical reconstruction uniform. There is no permission to charge all frequencies as if they were activated.

### A hand-replayable scale fixture

Let $\varepsilon=1/8$, $h=1/32$, $N=\nu=1$. Then the nominal escaping frequency is 256 and duration is $1/65536$, so their product in the squared-frequency budget is 1. This example checks only the exponents and units. A replayable Wolfram Language companion uses exact rational arithmetic:

~~~wolfram
eps = {1/2, 1/4, 1/8, 1/16};
h = 1/32; n0 = 1; nu = 1;
rows = Table[
  {e, n0/(h e), h^2 e^2/(nu n0^2),
   (n0/(h e))^2 h^2 e^2/(nu n0^2)},
  {e, eps}
];
rows
And @@ (# == 1/nu & /@ rows[[All, 4]])
(* Expected: {{1/2,64,1/4096,1}, {1/4,128,1/16384,1},
   {1/8,256,1/65536,1}, {1/16,512,1/262144,1}}; True *)
~~~

This exact finite scale fixture is not a computation of Navier–Stokes or a test of threshold violation; the expected outputs are derived by arithmetic, not a reported Wolfram execution.

## 9. L5-50: recover the wave, rather than count its coefficients

The previous section posed a physical amplitude problem. L5-50 resolves it in a uniform parameter corridor for the exact prescribed L5-49 scalar equation and its periodic reconstructed carrier. The new observation is that diminishing total spectral mass need not imply diminishing **local shell amplitude**.

### The distinction between mass and amplitude

If a band of $O((h\varepsilon)^{-1})$ Fourier modes carries mass of order $\varepsilon^2$, the mass-to-single-coefficient argument guarantees only a coefficient of order at least $h^{1/2}\varepsilon^{3/2}$. Under the carrier normalization $A_{\rm car}=\nu N R_{\rm car}$, the corresponding lower bound for block amplitude divided by viscous threshold scale is proportional to $R_{\rm car}h^{3/2}\varepsilon^{5/2}$. This estimate loses powers through the count of modes. It does not imply the full shell is that weak.

A concentrated oscillating wave is better measured by a filter that reassembles all the Fourier modes belonging to its frequency band. A small physical region can have a small integrated squared amplitude yet a substantial maximum amplitude. The dissipation selector tests the latter.

### Uniform approximation of the scalar wave

Keep the exact smooth L5-49 family, with $\varepsilon$ in $(0,1/2]$. In physical transverse coordinates write $f=F\circ\chi^{-1}$ and $a=A_0\circ\chi^{-1}$, where $A_0=\exp(-\int_0^s\xi^2\,dt)$. The approximation is

$$
U_h=a e^{-if/h}.
$$

The phase and amplitude obey $(\partial_s+v\partial_Y)f=G$ and $(\partial_s+v\partial_Y)a=-f_Y^2a$. In particular $f_Y=\xi\circ\chi^{-1}$, and $U_h(0)=1$.

The scalar equation itself has the exact coefficients of L5-49, zero residual and initial profile one:

$$
\partial_s\Phi_h+v\partial_Y\Phi_h+iG\Phi_h/h
=h^2(\partial_Y^2-1)\Phi_h.
$$

We need estimates that remain valid while the frame degenerates, rather than a separate convergence constant for each fixed compression. Since $J\ge\varepsilon^2$, the label derivatives of $J$ are bounded and the label derivatives of $H$ are of order $\varepsilon$, differentiation of $\xi=H/J$ gives

$$
|\xi|\le\varepsilon^{-1},\quad
|\xi_Z|\le C\varepsilon^{-3},\quad
|\xi_{ZZ}|\le C\varepsilon^{-5}.
$$

Differentiating the exponent $\int_0^s\xi^2\,dt$ bounds its first and second label derivatives by $C\varepsilon^{-4}$ and $C\varepsilon^{-6}$ respectively. Differentiating the exponential then gives bounds $C\varepsilon^{-4}$ and $C\varepsilon^{-8}$ for the corresponding derivatives of $A_0$. The physical derivative is $J^{-1}\partial_Z$. Thus

$$
|f_{YY}|\le C\varepsilon^{-5},\quad
|a_Y|\le C\varepsilon^{-6},\quad
|a_{YY}|\le C\varepsilon^{-12}.
$$

For example, the second physical amplitude derivative contains both $J^{-2}(A_0)_{ZZ}$ and $-J^{-3}J_Z(A_0)_Z$. Neither is dropped.

Substitution gives the exact residual of $U_h$:

$$
e^{-if/h}
\left[-h^2(a_{YY}-a)+ih(2f_Ya_Y+f_{YY}a)\right].
$$

The real leading damping terms cancel. The error $\Phi_h-U_h$ starts at zero and satisfies the same real-drift, imaginary-potential scalar equation with the negative of this residual as forcing. Taking the modulus removes the imaginary potential from the growth estimate; diffusion and the scalar maximum principle bound the accumulated error without a uniform bound on $v_Y$. Consequently

$$
\sup_{s\le S}\|\Phi_h-U_h\|_\infty
\le C(h\varepsilon^{-7}+h^2\varepsilon^{-12}).
$$

The constants depend on the fixed construction and time interval, not on the two small parameters.

### A band filter reads the local frequency

Take a real even smooth multiplier $m$ equal to one on $1/2\le|q|\le1$ and zero outside $1/4<|q|<2$. Define $T_d$ by the Fourier multiplier $m(dn)$ with $d=h\varepsilon$. Its kernel $K$ is the inverse Fourier transform of $m$, a rapidly decreasing integrable function. On periodic profiles the exact convolution formula is

$$
T_dU_h(Y)=\int_{\mathbb R}K(t)U_h(Y-dt)\,dt.
$$

Expand $f(Y-dt)$ to first order. The leading oscillation in the convolution is $\exp(i\varepsilon t f_Y(Y))$, so Fourier inversion returns the multiplier value $m(-\varepsilon f_Y)$. The amplitude variation costs at most $d|t|\|a_Y\|_\infty$, and the phase Taylor remainder divided by $h$ costs at most $d^2t^2\|f_{YY}\|_\infty/(2h)$. Both kernel moments are finite. It follows that

$$
\|T_dU_h-m(-\varepsilon f_Y)U_h\|_\infty
\le C(h\varepsilon^{-5}+h\varepsilon^{-3}).
$$

The filter has uniformly bounded supremum operator norm, at most $\|K\|_1$. Combining with the scalar error estimate produces

$$
\|T_d\Phi_h-m(-\varepsilon f_Y)U_h\|_\infty
\le C(h\varepsilon^{-7}+h^2\varepsilon^{-12}).
$$

On the compressed L5-49 label arc and damping plateau, $1/2\le\varepsilon f_Y\le1$ and $a\ge e^{-3}$. Choose a fixed sufficiently small $c_*>0$. Then for all $0<h\le c_*\varepsilon^7$ the error is less than half the surviving amplitude, because $h\varepsilon^{-7}\le c_*$ and $h^2\varepsilon^{-12}\le c_*^2\varepsilon^2$. Thus

$$
\boxed{|T_{h\varepsilon}\Phi_h|\ge e^{-3}/2}
$$

there, uniformly in both parameters. The seventh-power corridor is conservative and sufficient, not claimed necessary or optimal. Unlike the earlier diagonal argument, this theorem explicitly supplies a simultaneous parameter regime.

### The periodic reconstructed carrier pays the charge

On the standard physical torus, with integer $N>0$, form the real vertical carrier

$$
z(t,x)=A_{\rm car}\,\mathrm{Re}\,[e^{iNx_1}\Phi_h(s,Nx_2)],
\qquad A_{\rm car}=\nu N R_{\rm car}.
$$

Taking the maximum over the horizontal phase gives $\|T_d z\|_\infty=A_{\rm car}\|T_d\Phi_h\|_\infty$ (the physical filter acts on transverse modes $Nn$ via the normalized index $n$). Because the filter is even, this identity also holds for the real carrier. Its support lies at physical frequencies comparable to $N/(h\varepsilon)$ and intersects only a bounded number of dyadic blocks. The partition of unity and bounded filter operator norm imply

$$
A_{\rm car}e^{-3}/2\le
\|K\|_1\sum_{p\ {\rm intersecting}}\|\Delta_p z\|_\infty.
$$

One such block must therefore have amplitude at least $cA_{\rm car}$. In the isolated reconstructed vector field $(0,0,z)$, the same lower bound holds for the physical velocity block. More generally this requires preservation of the projected carrier in the physical field; arbitrary additional components or interference are not covered.

At that block,

$$
\frac{\|\Delta_p z\|_\infty}{\nu\lambda_p}
\ge c R_{\rm car}h\varepsilon
\ge c\varepsilon/h^2
$$

when $R_{\rm car}\ge h^{-3}$, the earlier carrier normalization. The right side exceeds the fixed activation threshold in the sufficient corridor. As $p\le Q$, the reconstructed-field selector satisfies $\Lambda\ge cN/(h\varepsilon)$ on the entire plateau of critical duration $\varepsilon^2$. Physical time then gives the lower bound

$$
\boxed{\int_{t(P_\varepsilon)}\Lambda(t)^2\,dt\ge c/\nu.}
$$

This is now an actual selector estimate for the specified periodic reconstructed field, not merely a scaling observation. **The field is not asserted to solve the unforced Navier–Stokes equations.** Its scalar transport and phase source are prescribed; the equation governing the full selected three-dimensional velocity has not been derived. The result proves neither an NSE realization of the escape geometry nor a universal charge theorem.

### A precise local criterion for the next bridge

The mechanism works whenever a coherent local oscillation has surviving amplitude bounded below, a phase gradient in the varying passband, and a projection error controlled relative to that amplitude. In the scalar proof the error quantities are $h\varepsilon\|a_Y\|_\infty$ and $h\varepsilon^2\|f_{YY}\|_\infty$, together with the scalar approximation error. To move to selected whole-space packets one must establish such coherence and control after physical projection, not assume them from an energy moment. One must also retain the carrier amplitude and time-set scaling.

**Support:** continuum proof of a uniform two-parameter scalar approximation and filter estimate, with conditional periodic physical reconstruction. [Protected L5-50](https://github.com/grandchallenge/MATHSOLVE/blob/60b8b9d20cd7514e11cbfab43e94c230d6bf399c/work_packages/NS_CI_R014_A2_L5_50_C2_COHERENT_ESCAPE_RECONSTRUCTION.md). No independent certification.


## 10. L5-51: coherence in the actual whole-space equation

The previous theorem controlled a prescribed scalar wave and its reconstructed periodic carrier. Can a coherent high-frequency component survive its own nonlinear interactions in the actual unforced, finite-energy equation on three-dimensional Euclidean space? For a restricted but nonempty initial-data class, yes.

### Two geometries that suppress nonlinear forcing

Normalize viscosity and the candidate frequency to one. In the Fourier convention $f(x)=\int e^{ik\cdot x}\widehat f(k)\,dk$, let $\|f\|_{\mathcal A}=\int|\widehat f(k)|\,dk$. This Wiener norm bounds the spatial supremum and turns products into convolution estimates. Suppose the initial velocity is $f+g$, with both components real, divergence-free and smooth of finite energy. Let $R=\|f\|_\infty\ge1$, $\|f\|_{\mathcal A}\le MR$, and $\|g\|_{\mathcal A}\le\eta R$. The coherent component is confined to the thin frequency annulus $1-\delta\le |k|\le1+\delta$, with $0<\delta\le1/4$. There is no frequency restriction on the interfering component $g$.

Use the heat evolution $w=e^{t\Delta}f$ as reference on $0\le t\le1$. It has $\|w\|_{\mathcal A}\le MR$ and differs from $e^{-t}f$ by at most $C\delta MR$ in that norm.

**Directional coherence.** If the initial Fourier support lies in two balls of radius $\delta$ about opposite unit vectors $n,-n$, two interacting wavevectors $k,\ell$ in these balls have signs $s_k,s_\ell$ indicating their respective centres. Incompressibility gives

$$
|\widehat w(k)\cdot\ell|
=|\widehat w(k)\cdot(\ell-s_ks_\ell k)|
\le 2\delta|\widehat w(k)|.
$$

Thus the velocity is nearly perpendicular to both oscillation directions. The convolution formula, with Leray projection $\mathbb P$, implies

$$
\|\mathbb P[(w\cdot\nabla)w]\|_{\mathcal A}
\le2\delta M^2 R^2.
$$

**Helical coherence.** Alternatively, allow every angular direction but assume one common helicity sign $\sigma\in\{-1,1\}$:

$$
ik\times\widehat f(k)=\sigma|k|\widehat f(k).
$$

The heat evolution preserves this polarization, and $\|\nabla\times w-\sigma w\|_{\mathcal A}\le\delta MR$. Using the vector identity $(w\cdot\nabla)w=\nabla(|w|^2/2)-w\times(\nabla\times w)$, the gradient disappears under the pressure projection. The remaining term is controlled by $w\times(\nabla\times w-\sigma w)$ and hence has Wiener norm at most $\delta M^2R^2$.

These are distinct depletion mechanisms. Neither assumes that the actual solution stays in the original caps or helicity class. A nonzero exact plane wave or single-radius Beltrami field cannot itself be used as a finite-energy whole-space velocity; the finite-width construction below avoids that problem.

### Stability under all generated modes

Write the exact solution as $U=w+z$. Then

$$
z(t)=e^{t\Delta}g
-\int_0^t e^{(t-s)\Delta}\mathbb P[(w\cdot\nabla)w](s)\,ds
-\int_0^t e^{(t-s)\Delta}\mathbb P\nabla\cdot
(w\otimes z+z\otimes w+z\otimes z)(s)\,ds.
$$

The heat semigroup contracts the Wiener norm. The operator $e^{t\Delta}\mathbb P\nabla\cdot$ on tensors has norm bounded by $Ct^{-1/2}$, by maximizing the magnitude of the Fourier multiplier. Put $F=2\delta M^2R^2$. On a bootstrap interval where $\|z\|_{\mathcal A}\le R$,

$$
\|z(t)\|_{\mathcal A}
\le\eta R+Ft+C(2M+1)R\int_0^t(t-s)^{-1/2}\|z(s)\|_{\mathcal A}\,ds.
$$

An exponentially weighted norm is useful because the convolution kernel becomes integrable with an arbitrarily small mass:

$$
Y_\beta(t)=\sup_{0\le s\le t}e^{-\beta s}\|z(s)\|_{\mathcal A},
\qquad
\int_0^\infty r^{-1/2}e^{-\beta r}\,dr=\sqrt{\pi/\beta}.
$$

Choose $\beta=B_MR^2$ with $B_M$ sufficiently large that the convolution coefficient is at most $1/2$. Multiplying the preceding inequality by $e^{-\beta t}$ and using $te^{-\beta t}\le1/\beta$ gives

$$
Y_\beta(t)\le2(\eta R+F/\beta),
\qquad
\sup_{0\le t\le1}\|z(t)\|_{\mathcal A}
\le2e^\beta(\eta R+F/\beta).
$$

For any fixed small tolerance $\alpha>0$, there is a sufficient corridor

$$
\boxed{\delta+\eta\le c_{M,\alpha}e^{-B_MR^2}}
$$

in which $\sup_{0\le t\le1}\|z(t)\|_{\mathcal A}\le\alpha R$. Choosing $\alpha<1$ closes the bootstrap. Local classical existence for sufficiently smooth finite-energy data starts the argument; the Wiener bound controls the velocity supremum. The usual Sobolev product estimate gives $d\|U\|_{H^m}^2/dt+\|\nabla U\|_{H^m}^2\le C_m\|U\|_\infty^2\|U\|_{H^m}^2$ for integer $m\ge3$, so the smooth solution continues through time one. This is a sufficient initial-data result, not an assumption that coherence persists. The exponential width is very conservative; no sharpness claim is made.

### The actual physical charge

A smooth annular filter $T$ with multiplier between zero and one, equal to one on $3/4\le|k|\le5/4$ and supported in $1/2<|k|<2$, leaves the heat reference unchanged. The correction is bounded in supremum by its Wiener norm. For sufficiently small fixed $\alpha$ and $\delta$,

$$
\|TU(t)\|_\infty\ge e^{-t}R-C\delta MR-\alpha R
\ge e^{-1}R/2
$$

throughout the unit time interval. In physical variables $u(t,x)=\nu\lambda U(\nu\lambda^2t,\lambda x)$, where $\lambda\ge4$, the filter retains amplitude at least $c\nu\lambda R$ at physical frequency comparable to $\lambda$. It intersects only a bounded number of Littlewood–Paley blocks and has a uniformly integrable convolution kernel after scaling. At least one physical block has that same order of amplitude. For large enough $R$, this exceeds the fixed viscous activation threshold; the strict-high convention gives $\Lambda(t)\ge c\lambda$ for every time in the interval. Thus

$$
\boxed{\int_0^{1/(\nu\lambda^2)}\Lambda(t)^2\,dt\ge c/\nu.}
$$

The solution is now an actual unforced finite-energy whole-space Navier–Stokes solution, not a scalar approximation. The bound is conditional on the initial Fourier coherence and small complementary component, not on the desired future activation. No arbitrary selected-packet persistence or packet creation theorem is asserted.

### Nonvacuity under the energy budget

Take two conjugate smooth compactly supported Fourier bumps in the opposite caps and project their vector amplitudes onto the plane perpendicular to $k$. The inverse transform is a real divergence-free Schwartz field. For example, take a unit vector $e$ perpendicular to $n$, a nonnegative even unit-mass smooth bump $b$ supported within radius $1/2$, and $b_\delta(k)=\delta^{-3}b(k/\delta)$. Set

$$
\widehat f(k)=a_R[b_\delta(k-n)+b_\delta(k+n)]\mathbb P_k e.
$$

At the origin the component in direction $e$ is at least $2a_R(1-C\delta^2)$, whereas the Wiener norm is at most $2a_R$. Normalize $a_R$ so that $\|f\|_\infty=R$. This supplies a fixed ratio bound $M=2$ and energy at most $CR^2\delta^{-3}$. The initial remainder can be zero. The helical class has similar finite-energy examples by applying the helical projector $(\mathbb P_k+\sigma ik\times/|k|)/2$ to reflected smooth bumps away from the origin.

For the directional example, rescaling to a large enough physical frequency $\lambda$ makes $\|u(0)\|_2^2=\nu^2\lambda^{-1}\|f\|_2^2$ uniformly bounded even as $R$ grows and $\delta$ becomes tiny. The energy identity then supplies the uniform Leray energy and dissipation budgets over the smooth interval. The charge survives this scaling. This constructs separate initial-data families, not infinitely many charged episodes on a single trajectory.

### The remaining selection problem

If a selected escaping packet at scale $\lambda=N/(h\varepsilon)$ satisfies the stated initial coherence and interference corridor, the physical charge follows directly from the actual equation. But L5-50 does not imply that corridor. A large local filtered amplitude does not prove global Fourier alignment, a small complementary Wiener norm, or common helicity. Other strong bands may be present, and low-frequency advection may transport the packet without destroying it.

The next target is a **local, moving-frame signed interference criterion** which can be derived from the actual selected dynamics, or a charge when the criterion fails. In particular, it should distinguish transport by lower modes from genuine distortion or destructive interference. No claim that the required geometry is forced by the A2 hypothesis is made.

**Support:** conditional classical whole-space nonlinear persistence theorem and finite-energy constructions; [Protected L5-51](https://github.com/grandchallenge/MATHSOLVE/blob/65f32d165644a34c1d1a05d55bae73aeefa76daa/work_packages/NS_CI_R014_A2_L5_51_C2_WHOLE_SPACE_COHERENCE_STABILITY.md). No independent certification.


## 11. L5-52: a moving probe for the actual nonlinear stress

The initial coherence theorem of L5-51 places a strong restriction on the entire velocity's Fourier decomposition. We can remove that restriction from a different result: an equation-level **persistence-or-loss-charge dichotomy** for one moving signed annular observation. It applies even to the weakly continuous finite-energy Leray–Hopf solution, without presupposing its classical continuation.

### An observer that moves and compensates for viscosity

Fix a starting time $t_0$ and a target physical frequency $\lambda\ge4$. The observation window $J$ has length $\tau=1/(\nu\lambda^2)$ and must lie inside the solution's domain. Let $m$ be a real even smooth radial annular multiplier, equal to one for $3/4\le|k|\le5/4$, supported in $1/2<|k|<2$, and between zero and one. At a point $X_0$ choose a real unit direction $e$ with initial signed readout

$$
A=e\cdot[m(D/\lambda)u(t_0)](X_0)>0,\qquad R=A/(\nu\lambda).
$$

Here $D$ in a Fourier multiplier denotes the frequency variable. This $R$ is the normalized readout amplitude, not the squared scalar amplitude of the earlier characteristic model. Use a smooth low-pass $S_b$ equal to one at frequencies at most $b$ and zero at frequencies at least $2b$. Set $\kappa=\lambda/16$, choose $0<\mu\le\kappa$, and decompose

$$
v=S_\mu u,\qquad M=(S_\kappa-S_\mu)u,\qquad H=(1-S_\kappa)u.
$$

The $H$ in this section denotes the high-frequency velocity, not a label derivative of phase. The observer follows $\dot X=b(t)=v(t,X(t))$, $X(t_0)=X_0$. Energy and Bernstein bounds make the low-pass velocity bounded and spatially Lipschitz, so this trajectory is defined without assuming the full velocity has pointwise trajectories.

Construct a divergence-free vector test $\phi_\lambda$ by its spatial Fourier multiplier

$$
\widehat\phi_\lambda(t,k)=e^{-ik\cdot X(t)}e^{\nu(t-t_0)|k|^2}
m(k/\lambda)\mathbb P_k e.
$$

The inverse-heat factor cancels linear heat attenuation only on the compact annulus. It is bounded together with its rescaled derivatives over the specified parabolic time; this is not an attempt to invert heat evolution on arbitrary frequencies. In physical space,

$$
(\partial_t+\nu\Delta+b\cdot\nabla)\phi_\lambda=0.
$$

The signed readout $C(t)=\int u\cdot\phi_\lambda\,dx$ is $A$ at the initial time. The multiplier's kernel is integrable uniformly in both time and frequency on $J$. Only a bounded number of physical Littlewood–Paley blocks at frequencies comparable to $\lambda$ contribute. Thus $C(t)\ge A/2$ implies at least one such block has amplitude $\ge cA$. If $R$ exceeds a fixed activation constant, the actual selector satisfies $\Lambda(t)\ge c\lambda$.

### The exact signed identity

The weak Navier–Stokes equation gives

$$
\boxed{
C'(t)=\mathcal S(t)=
\int_{\mathbb R^3}(u-b)\otimes(u-b):\nabla\phi_\lambda\,dx.
}
$$

To derive it, pair the equation with the test. Its time derivative cancels the viscous term and subtracts transport at velocity $b$. Pressure pairs to zero by solenoidality. The other constant cross term vanishes by incompressibility of $u$, and the constant tensor contributes zero because the integral of a derivative of the test is zero. This removes uniform sweeping, not spatially varying strain.

The identity also holds for Leray–Hopf solutions: the smooth annular test is rapidly decaying in space, has bounded relevant time and space norms, and is Lipschitz in time along the low-pass trajectory. Write a Schwartz vector potential for it, cut off that potential, take its curl, and smooth in time to approximate by compact solenoidal tests. The finite-energy bounds justify the resulting pairings with $u$ and $u\otimes u$; weak $L^2$ continuity supplies the endpoints. In particular $C$ is absolutely continuous and the identity is valid in integrated form at every endpoint.

The low-low term has Fourier support at frequencies at most $4\kappa=\lambda/4$, whereas the differentiated test is supported at frequencies above $\lambda/2$. It is therefore **exactly zero**, even in the presence of the constant transport velocity. The stress that survives is

$$
\mathcal S=\int
[H\otimes H+H\otimes M+M\otimes H
+H\otimes(v-b)+(v-b)\otimes H]:\nabla\phi_\lambda\,dx.
$$

Every surviving term contains a frequency component at least of order $\lambda$ (possibly much higher); the far-low component enters only by its change across the observation region. The identity retains its sign.

### A localized stress charge

Define the integrable spatial weight $W_\lambda(t,x)=\lambda^3(1+\lambda|x-X(t)|)^{-8}$, local root-mean-square amplitudes $B_H^2=\int W_\lambda|H|^2dx$, $B_M^2=\int W_\lambda|M|^2dx$, and low strain $L=\|\nabla v\|_\infty$. The uniformly smooth rescaled multiplier implies

$$
|\nabla\phi_\lambda|\le C\lambda^4(1+\lambda|x-X|)^{-9}.
$$

Consequently both $|\nabla\phi_\lambda|\le C\lambda W_\lambda$ and $|x-X||\nabla\phi_\lambda|\le CW_\lambda$. Since $|v-b|\le L|x-X|$, Cauchy–Schwarz gives

$$
|\mathcal S|\le C[\lambda B_H(B_H+B_M)+LB_H].
$$

Define the episode charge

$$
K(J')=\int_{J'} B_H(B_H+B_M)\,dt
$$

for a subinterval $J'$ of $J$. This has the scaling of velocity squared times time. Under fixed-viscosity Navier–Stokes scaling, velocity gains one power of inverse length and time loses two, so the charge is scale-invariant when the probe, cutoffs and trajectory are scaled together. It is not itself a selector integral or a dissipative energy integral.

Let $E=\sup_J\|u\|_2$. Bernstein gives $L\le CE\mu^{5/2}$, and Young's inequality bounds $LB_H$ by $\lambda B_H^2/2+L^2/(2\lambda)$. Integrate over $[t_0,t]\subset J$ to obtain

$$
|C(t)-A|\le C\lambda K([t_0,t])
+\frac{CE^2\mu^5}{\nu\lambda^3}.
$$

For $R\ge R_*$, choose a fixed sufficiently small constant $c_*$ and the episode's far-low cutoff

$$
\mu=\min\left(\frac{\lambda}{16},
\left(\frac{c_*\nu^2 R_*}{E^2}\right)^{1/5}\lambda^{4/5}\right).
$$

The last term is then at most $A/4$ after choosing $c_*$ small enough. This cutoff follows from energy and the observation duration, not from differentiating a moving selector index. The exponent $4/5$ is sufficient here, not claimed sharp.

There are now two alternatives for the actual equation:

1. If $C$ stays above $A/2$ throughout $J$, the selector stays activated at comparable frequency almost everywhere and $\int_J\Lambda^2dt\ge c/\nu$.
2. If $C$ first reaches $A/2$ at $t_1\in J$, the signed identity gives $-\int_{t_0}^{t_1}\mathcal S\,dt=A/2$, and the estimates force

$$
\boxed{K([t_0,t_1])\ge c A/\lambda=c\nu R.}
$$

There may also be a selector charge before the first crossing. The crossing of one signed probe is not synonymous with complete loss of phase coherence or global shell inactivity: the wave can rotate, move relative to the chosen low-pass centre, or transfer to another readout or frequency. The alternative is a precise necessary cost for loss of the specified observation.

### Why the new cost is not yet a closed budget

The Leray budget is $\nu\int\|\nabla u\|_2^2dt$. The high-pass component satisfies $\|H\|_2\le C\lambda^{-1}\|\nabla u\|_2$, while $\|M\|_2\le C\mu^{-1}\|\nabla u\|_2$. Using $W_\lambda\le\lambda^3$, this gives

$$
K(J')\le C\frac{\lambda^2}{\mu}\int_{J'}\|\nabla u\|_2^2dt.
$$

The loss branch thus forces dissipative energy of at least $c\nu^2R\mu/\lambda^2$. Even at the largest permitted $\mu$ this lower bound can shrink like $R/\lambda$. For a separate probe with fixed fractional cutoff $\mu=\lambda/16$, one can estimate the low strain by $L^2\le C\mu^3\|\nabla u\|_2^2$ instead of absorbing it by the energy supremum. The resulting unconditional first-crossing dissipation bound is $c\nu^2R/\lambda$. Neither comparison supplies a uniformly positive physical energy cost for arbitrarily fine episodes.

There is a stronger-looking but circular comparison. Since $\|W_\lambda\|_{3/2}\le C\lambda$, Hölder gives $B_H^2+B_M^2\le C\lambda\|u\|_6^2$, and Cauchy–Schwarz in time gives

$$
K(J')\le C\nu^{-1/2}\left(\int_{J'}\|u\|_6^4dt\right)^{1/2}.
$$

So loss forces a critical integral of at least $c\nu^3R^2$. But finiteness of that integral is precisely the research objective; assuming it would beg the question.

The earlier scalar turnover ledger illustrates the gap. For $\nu=1$, take $R_n=2^n$, $\lambda_n=R_n^4$, amplitude $R_n\lambda_n$ and episode length $1/(R_n\lambda_n^2)$. A model high-tail amplitude equal to the episode amplitude gives $K_n=R_n$, while the selector and dissipative energy costs can be $R_n^{-1}$ and $R_n^{-3}$. Both latter sums converge, whereas the mixed stress charge does not. This is a scaling separator, not an actual Navier–Stokes loss trajectory or a proof that the signed stress takes those values.

The frontier is now the signed, genuinely high-frequency stress. We should seek either a controlled sum of its destructive contribution on selected episodes or a different probe that follows harmless rotations and phase changes while charging true transfers to other scales. The A2 hypothesis has not yet supplied this estimate, and packing the episodes remains essential.

**Support:** exact weak-equation identity and conditional charge alternatives for finite-energy whole-space solutions; [Protected L5-52](https://github.com/grandchallenge/MATHSOLVE/blob/50f015f9efb54e75867c83ba8cc1a15de4fcc305/work_packages/NS_CI_R014_A2_L5_52_C2_MOVING_PROBE_STRESS_CHARGE.md). No independent certification.


## 12. L5-53: an adaptive coherence envelope

The signed scalar readout of L5-52 can decrease when the wave changes phase, polarization or position. We now optimize over a family of observations, rather than impose one moving trajectory. This also permits an instantaneous choice of the frequency cutoff without differentiating it.

### A bank of complex annular responses

Fix an interval $J=[t_0,t_0+1/(\nu\lambda^2)]$ within the solution domain, with $\lambda\ge4$. Use the radial annulus multiplier $m$ from L5-52 and a smooth nonnegative angular multiplier $\chi$ supported in directions with cosine greater than $1/2$, positive near one and bounded by one. For $r\in[1/2,2]$ and $n\in S^2$ define

$$
T_{r,n}(t,k)=e^{\nu(t-t_0)|k|^2}m(k/(r\lambda))\chi(n\cdot k/|k|),
\quad Z_{r,n}=T_{r,n}(t,D)u.
$$

The response is a complex vector, so it retains both quadratures of the selected wave. Define

$$
\mathcal A_\lambda(t)=\max_{x,r,n}|Z_{r,n}(t,x)|.
$$

The Hermitian norm is unchanged by a common complex phase or a unitary change of output polarization. Maximization makes the envelope invariant under spatial translation and, because the orientation bank covers the sphere, rigid rotation of the field and coordinates. It allows a change of maximizing scale label within the prescribed bank. It is **not** invariant under arbitrary mode-dependent phase changes or frequency migration outside the bank, nor is it a complete characterization of physical coherence.

Uniform spherical averaging of the cap at $r=1$ gives a positive constant multiple of the radial annular response, so the new initial amplitude is at least a fixed fraction of the ordinary annular maximum. Every multiplier is supported between $\lambda/4$ and $4\lambda$, with inverse-heat exponent at most 16 over $J$. Its rescaled derivatives and convolution kernel's integral norm are uniformly bounded. Thus only a bounded number of comparable Littlewood–Paley blocks contribute. If $A_0=\mathcal A_\lambda(t_0)=\nu\lambda R$ and $R$ exceeds a fixed threshold, then $\mathcal A_\lambda(t)\ge A_0/2$ implies $\Lambda(t)\ge c\lambda$.

### Radial dynamics at an optimizing observation

The actual weak equation gives, with pressure projection $\mathbb P$,

$$
\partial_t Z=F=-T_{r,n}(t,D)\mathbb P\nabla\cdot(u\otimes u).
$$

The inverse-heat factor cancels viscosity as before. This equation is justified in the space of continuous responses vanishing uniformly at spatial infinity, with the scale and direction labels in a compact set. In detail, the projected differentiated annular kernel maps spatial $L^1$ stress to this space with bounded norm for each fixed $\lambda$. The stress is strongly measurable and uniformly integrable in space by the finite energy bound. Its Bochner time integral equals the response difference by the weak equation; thus the response is Lipschitz in time and differentiable almost everywhere in the uniform norm by differentiation of that integral. No classical regularity of the full velocity is assumed. A positive maximum is attained.

At a differentiability time and any maximizing point and labels, write $q=Z/|Z|$. Then

$$
\mathcal A_\lambda'=\Re(\bar q\cdot F),\qquad
\Re(\bar q\cdot\partial_j Z)=0.
$$

The first equality follows because the fixed maximizing response touches the envelope from below at that instant, so their derivatives coincide. The second is stationarity at the spatial maximum. We never differentiate a maximizing point, orientation or scale label. Tangential forcing, including common phase and norm-preserving polarization rotation of the response, has zero radial contribution.

### Isolate the far-low deformation

Take $\kappa=\lambda/64$ and an instantaneous measurable cutoff $0<\mu(t)\le\kappa$. With the low-pass $S_b$ from L5-52 put

$$
v=S_\mu u,\quad M=(S_\kappa-S_\mu)u,\quad H=(1-S_\kappa)u.
$$

At any maximizer $x$, subtract the spatially constant vector $b=v(t,x)$ inside the stress. The resulting force differs from $F$ by $b\cdot\nabla Z$, whose radial part vanishes at the maximum. The low-low tensor has Fourier support below $4\kappa$, disjoint from the filter. Therefore the exact radial equation is

$$
\mathcal A_\lambda'=\Re[\bar q\cdot(F_{\rm mix}+F_{\rm low})],
$$

where

$$
F_{\rm mix}=-T\mathbb P\nabla\cdot(H\otimes H+H\otimes M+M\otimes H),
$$

$$
F_{\rm low}=-T\mathbb P\nabla\cdot(H\otimes(v-b)+(v-b)\otimes H).
$$

Here $T$ is the maximizing multiplier at that instant. No derivative of $\mu$ occurs. A further exact frequency restriction applies in the low-high term: the low factor is supported in $|k|\le\lambda/32$, including the zero-frequency constant, so only partner frequencies between $7\lambda/32$ and $129\lambda/32$ can contribute to the bank. Choose a smooth guard multiplier equal to one on $[\lambda/5,5\lambda]$ and supported in $(\lambda/8,8\lambda)$. Its filtered velocity $U_g$ may replace $H$ in $F_{\rm low}$ exactly. Let $G=\|U_g\|_\infty$.

The projected differentiated kernel is bounded by $C\lambda^4(1+\lambda|y-x|)^{-9}$. With the local weighted amplitudes $B_H,B_M$ of L5-52 centred at the maximizer, and $L=\|\nabla v\|_\infty$, weighted Cauchy–Schwarz and the uniform first spatial moment of the kernel yield

$$
|F_{\rm mix}|\le C\lambda B_H(B_H+B_M),\qquad
|F_{\rm low}|\le C L G.
$$

The latter estimate uses the exact guard substitution; arbitrarily high frequencies cannot participate in the low-high term. It follows that the relative loss satisfies

$$
-\frac{\mathcal A_\lambda'}{\mathcal A_\lambda}
\le \frac{C\lambda B_H(B_H+B_M)}{\mathcal A_\lambda}
+\frac{CLG}{\mathcal A_\lambda}.
$$

### Make the relative far-low strain summable

The low gradient satisfies $L\le C\mu^{3/2}\|\nabla u\|_2$ by Fourier Cauchy–Schwarz. A fixed cutoff could leave an uncontrolled ratio $G/\mathcal A_\lambda$. Instead let

$$
\theta=\frac{\mathcal A_\lambda}{\mathcal A_\lambda+G},\qquad
\mu=\min\left(\kappa,(\theta\Lambda)^{2/3}\right)
$$

in the fixed frequency units of L5-38, wherever the envelope is positive and the selector finite. Then $\theta G/\mathcal A_\lambda\le1$, and with $D=\nu\|\nabla u\|_2^2$,

$$
\boxed{\frac{LG}{\mathcal A_\lambda}\le
C\nu^{-1/2}\Lambda D^{1/2}=:b_*}.
$$

Under A2 and Leray,

$$
\int b_*\,dt\le C\nu^{-1/2}
\left(\int\Lambda^2\,dt\right)^{1/2}\left(\int D\,dt\right)^{1/2}<\infty.
$$

The right hand side is a common budget, independent of the episode scale and guard ratio. This is a genuine summability improvement for the far-low contribution, not an estimate of the whole stress. The adaptive cutoff may become very small, transferring more frequencies into $M$.

### What the logarithmic loss costs

Take $A_0=\nu\lambda R$ with sufficiently large $R$. If the envelope never falls to half its initial value on $J$, the selector charge is at least $c/\nu$. Otherwise let $t_1$ be the first crossing. On this interval the maximizing parameters admit a measurable selection: the uniform response decay at infinity confines all positive maxima above $A_0/2$ to one compact spatial ball, and the continuous response on that compact bank has a measurable argmax selection. Define $K=\int_{t_0}^{t_1} B_H(B_H+B_M)\,dt$ along such a selection. The radial derivative identity and the previous bound give

$$
\boxed{\log 2=-\int_{t_0}^{t_1}
\frac{\mathcal A_\lambda'}{\mathcal A_\lambda}\,dt
\le\frac{2C\lambda}{A_0}K+C\int_{t_0}^{t_1}b_*\,dt}.
$$

Thus the loss branch either spends a fixed positive amount of the common integrable strain budget or incurs $K\ge c\nu R$. For a family of disjoint selected episodes the number of persistent episodes and strain-funded losses is bounded by the corresponding common budgets. Disjointness is a hypothesis here, not a packing theorem.

The remaining mixed stress charge is not yet summable. The absolute estimate from L5-52 still contains $\lambda^2/\mu$ and the shrinking adaptive cutoff can make that estimate worse. A fall of the entire comparable-frequency bank is stronger than loss of a single signed probe, but it need not be destruction of activity outside the bank. The next target is the signed radial contribution of near-active interactions and paired strict-high tails, together with the transfer of activity to other scales.

**Support:** exact weak-equation envelope dynamics and a conditional A2/Leray summability result; [Protected L5-53](https://github.com/grandchallenge/MATHSOLVE/blob/e7d09faae9c79160c2020b23ed5c89625c8f00c1/work_packages/NS_CI_R014_A2_L5_53_C2_ADAPTIVE_COHERENCE_ENVELOPE.md). No independent certification.


## 13. L5-54: the strict-high interference gap

The adaptive envelope controls far-low strain, but its residual contains interactions of frequencies above the actual dissipation selector. Those shells obey a small amplitude-to-frequency ratio. Does that automatically make their combined destructive force small? No: two high-frequency waves can interact at a much lower frequency. The following result identifies two controlled regions and a sharp obstruction to a proposed instantaneous budget estimate.

### Split the strict-high pairs

Write $u_p=\Delta_p u$, with $\lambda_p=2^p$ in the fixed LP partition, and $U^+=\sum_{p>Q}u_p$. For the maximizing multiplier $T$ of L5-53, define

$$
F_{++}=-T\mathbb P\nabla\cdot(U^+\otimes U^+).
$$

Its contribution to the radial derivative is $\Re(\bar q\cdot F_{++})$, with $q=Z/|Z|$. Before a half-amplitude crossing, the envelope satisfies $A\ge A_0/2=\nu\lambda R/2$. At sufficiently large normalized overshoot $R$, activation implies $\lambda\le C_*\Lambda$. Here $A=\mathcal A_\lambda$ and $D=\nu\|\nabla u\|_2^2$.

Choose $K\ge C_1\max(\lambda,\Lambda)$ with a fixed sufficiently large $C_1$. Split the pairs in the tensor product into those whose two shell frequencies are at most $K$, and those with at least one greater than $K$. Because $T$ outputs only frequencies between $\lambda/4$ and $4\lambda$, a remote pair can contribute only when its constituent frequencies are comparable within a fixed number of dyadic shells. Otherwise their sum has magnitude much larger than $4\lambda$. This is an exact Fourier-support restriction, not a probabilistic cancellation hypothesis.

For the first group, strict-high threshold control and geometric summation give

$$
\|F_{++}^{\le K}\|_\infty
\le C\lambda\left(\sum_{Q<p,\ \lambda_p\le K}c_0\nu\lambda_p\right)^2
\le Cc_0^2\nu^2\lambda K^2.
$$

Here the projected tensor-divergence kernel has integral norm at most $C\lambda$. For the remote group use its supremum bound $C\lambda^4$, the product estimate in $L^1$, and the finite number of comparable partners. With $d$ a fixed shell-distance constant, $2\|u_p\|_2\|u_j\|_2\le\|u_p\|_2^2+\|u_j\|_2^2$ for each pair $|p-j|\le d$. Hence Plancherel and finite overlap yield

$$
\|F_{++}^{>K}\|_\infty
\le C\lambda^4\sum_{\lambda_p\ge cK}\|u_p\|_2^2
\le C\lambda^4 K^{-2}\|\nabla u\|_2^2.
$$

The product sums are justified by $L^2$ convergence of the LP velocity and continuity of the output kernel on $L^1$ tensors. No differentiation of $Q$ is involved. Division by the surviving amplitude gives

$$
\boxed{\frac{|\Re(\bar q\cdot F_{++})|}{A}
\le C\left(\frac{c_0^2\nu K^2}{R}
+\frac{\lambda^3D}{\nu^2RK^2}\right).}
$$

Taking $K=C_2\sqrt R\,\Lambda$ bounds the first group by $C\nu\Lambda^2$. The second is then at most $C\lambda^3D/(\nu^2R^2\Lambda^2)$. Thus, in fixed reference frequency units, a sufficient corridor for the whole strict-high contribution to be covered by the common A2 and Leray budgets is

$$
R^2\Lambda^2\ge\lambda^3.
$$

A fixed reference wavenumber may be inserted to homogenize the units. This condition is sufficient, not necessary; activation alone does not imply it. Without the corridor, the near-selector pairs up to order $\sqrt R\,\Lambda$ are controlled by A2, and the very remote pairs above order $\lambda^{3/2}/\sqrt R$ by dissipation (subject to the fixed support constants and remote separation). There can be a gap between the two. For a disjoint collection of episodes within the corridor the integrated strict-high term is bounded by $C(\nu\int\Lambda^2+\nu^{-2}\int D)$. This does not control pairs with an active factor. To combine with L5-53, reduce its instantaneous far-low cutoff if necessary so that its support does not overlap strict-high shells, or expand the original stress first; this avoids counting the same tensor contribution twice.

### Actual smooth initial data expose the gap

Set $\nu=1$. First work in dimensionless coordinates $y$ at output frequency one. Let $e=e_2$, and let $b$ be real Schwartz with a nonnegative even smooth Fourier transform positive on the unit ball and zero outside radius $3/2$. Define the solenoidal field

$$
f_0=\tfrac12\mathbb P\nabla\cdot(b^2 e\otimes e).
$$

Its spectrum lies in the ball of radius three, and it belongs to every Sobolev space $H^m$ and to Fourier $L^1$. The Fourier transform of $b^2$ is positive inside radius two, so the symbol proportional to $ik_2\mathbb P_k e$ is nonzero on an open part of the unit annulus. Spherical cap averaging shows that the initial scale-one bank maximum $a_0$ of $f_0$ is positive.

For $\ell$ large, take

$$
w_\ell(y)=\mathbb P[e\,b(y)\cos(\ell y_1)].
$$

The Fourier support is concentrated in two balls of fixed radius about opposite wavevectors $\pm\ell e_1$. On either ball $\mathbb P_k e=e+O(\ell^{-1})$, so the Fourier $L^1$ difference from the unprojected modulated wave is at most $C/\ell$. The corresponding norms of $w_\ell$ in Fourier $L^1$ and $L^2$ are bounded, and its gradient norm is at most $C\ell$. The product of the unprojected wave with itself includes

$$
\tfrac12 b^2e\otimes e\,(1+\cos(2\ell y_1)).
$$

The second term is outside the output bank; the first survives at low frequencies. Product convolution and the bounded differentiated projected output symbol therefore give, uniformly over the initial bank and space,

$$
-T\mathbb P\nabla\cdot(w_\ell\otimes w_\ell)=-Tf_0+O(\ell^{-1}).
$$

This is a signed force, not merely an absolute size estimate.

Let $\lambda$ grow through dyadic values, $\ell=\lambda^{1/4}$ and $K_h=\lambda\ell=\lambda^{5/4}$. For fixed sufficiently large $R$ and fixed sufficiently small $\gamma>0$ take the actual initial velocity

$$
u(0,x)=\frac{R}{a_0}\lambda f_0(\lambda x)
+\gamma K_h w_\ell(\lambda x).
$$

The field is real, divergence-free and smooth of finite energy. Every LP block meeting the high packet has frequency comparable to $K_h$ and amplitude at most $C\gamma K_h$; taking $\gamma$ small places every such block strictly below its own viscous threshold. Above a fixed multiple of $\lambda$, all other blocks vanish. The low component alone is read by the bank and $A_0=R\lambda$, so activation implies $c\lambda\le\Lambda(0)\le C\lambda$. The entire high packet therefore belongs to the strict-high field. Its cross product with the strict-high portion of the low component cannot reach the bank by Fourier support. The low strict-high self-stress is at most $C_R\lambda^3$.

At every maximizing initial response the leading high-pair force is opposite to that response. The exact calculation gives

$$
\Re(\bar q\cdot F_{++})
=-\gamma^2 K_h^2\lambda a_0
+O(\gamma^2 K_h^2\lambda/\ell)+O_R(\lambda^3).
$$

Thus, for large enough $\lambda$ at fixed $R,\gamma$,

$$
-\Re(\bar q\cdot F_{++})/A_0\ge c_{R,\gamma,b}\lambda^{5/2}.
$$

At the same time the disjoint Fourier supports and physical rescaling give

$$
\|u(0)\|_2^2\le C_R\lambda^{-1}+C\gamma^2\lambda^{-1/2},
\qquad
D(0)\le C_R\lambda+C\gamma^2\lambda^2.
$$

The three common densities $\Lambda^2$, $D$ and $\Lambda D^{1/2}$ are all at most order $\lambda^2$. Consequently no uniform instantaneous bound on the whole destructive relative strict-high force by a constant times their sum can hold, even for fixed overshoot and bounded energy, and even at every optimizing bank observation. Classical local existence supplies an actual unforced whole-space trajectory for each initial field. This is an **initial-snapshot obstruction**, not a trajectory with divergent time-integrated stress and not a counterexample to A2. No persistence of the selector or the high packet is assumed.

### The temporal opportunity

The offending high wave has viscous time $K_h^{-2}$, shorter than the output viscous time $\lambda^{-2}$. Its relative force scales as $K_h^2/R$; multiplying by its own viscous time gives a scale of order $1/R$. This is a dimensional comparison, not a theorem bounding the time integral for the actual nonlinear solution. A nonlinear interaction may regenerate the high packet, or change its signed alignment with the observed response. The new question is whether the decay of a remote pair can be charged once and regeneration must pay a further cost. Neither the instantaneous budgets nor the earlier conservative shell ledger prove this. The next tranche must use actual time evolution and replenishment.

**Support:** exact LP and kernel estimates and an explicit whole-space smooth initial-data construction; [Protected L5-54](https://github.com/grandchallenge/MATHSOLVE/blob/54db123490ee9be0899cde17f33349848a38a118/work_packages/NS_CI_R014_A2_L5_54_C2_STRICT_HIGH_PAIR_GAP.md). No independent certification.


## 14. L5-55: the heat-pair transfer ledger

The preceding snapshot obstruction leaves a temporal opportunity. We can now separate the force already stored in remote high-frequency pairs from its nonlinear renewal, directly in the weak equation. A second result shows that the original snapshot obstruction survives one high-frequency viscous time in an actual smooth whole-space solution. This is stronger than an instantaneous scaling argument, but it does not exclude a budget that accounts for initial stock.

### The correct viscous divisor

Keep the L5-53 heat-compensated bank $T(t)$, with a fixed output label and support between $\lambda/4$ and $4\lambda$. For fixed comparable input shells $p,j$ of frequency order $K$ with $K$ sufficiently larger than $\lambda$, the actual projected shell equation is

$$
\partial_t u_p=\nu\Delta u_p+N_p,\qquad
N_p=-\Delta_p\mathbb P\nabla\cdot(u\otimes u).
$$

The ordered pair contributes $F_{pj}=-T(t)\mathbb P\nabla\cdot(u_p\otimes u_j)$. On its contributing Fourier support, the input wavevectors $k,\ell$ nearly cancel. The compensated heat divisor is

$$
\omega(k,\ell)=\nu(|k|^2+|\ell|^2-|k+\ell|^2)
=-2\nu k\cdot\ell\ge c\nu K^2.
$$

The minus output-frequency square is essential because the observation compensates for output heat decay. Define the bilinear pair resolvent

$$
B_{pj}(t;a,b)=
-\int_0^\infty T(t)e^{-\nu s\Delta}\mathbb P\nabla\cdot
[(e^{\nu s\Delta}a)\otimes(e^{\nu s\Delta}b)]\,ds .
$$

The apparent inverse heat operator is only the combined compact output multiplier, not an inverse heat flow on arbitrary data. Fourier integration shows that the symbol is precisely the pair-force symbol divided by $\omega$. The integral is convergent: insert smooth cutoffs equal to one on the input shells. Each input heat kernel has integral norm bounded by $C(1+\nu s K^2)^m e^{-c\nu s K^2}$, for fixed $m$, by scaled derivative bounds and integration by parts. The combined output kernel has integral norm at most $C\lambda(1+\nu s\lambda^2)^m e^{16\nu s\lambda^2}$; the fixed bank's time compensation has uniformly bounded rescaled derivatives on its parabolic window. Taking $K/\lambda$ sufficiently large, the product of the three bounds integrates to

$$
\|B_{pj}(t;a,b)\|_\infty
\le \frac{C\lambda}{\nu K^2}\|a\|_\infty\|b\|_\infty.
$$

All constants are uniform over bank labels. Alternatively, with input heat contraction on the fixed annuli in $L^2$ and the supremum bound for the output kernel, the same argument gives $C\lambda^4/(\nu K^2)$ times the product of input $L^2$ norms.

### Exact separation of stored stress and regeneration

Write $B_{pj}(t)=B_{pj}(t;u_p(t),u_j(t))$. Differentiating its symbol and the inputs, the three linear heat derivatives multiply the divided symbol by $-\omega$, giving

$$
\boxed{\partial_t B_{pj}=-F_{pj}+\mathcal R_{pj}},
$$

$$
\mathcal R_{pj}=B_{pj}(t;N_p,u_j)+B_{pj}(t;u_p,N_j).
$$

Thus at a fixed spatial point and fixed bank label, on any subinterval $[a,b]$,

$$
\boxed{\int_a^b F_{pj}\,dt=B_{pj}(a)-B_{pj}(b)
+\int_a^b\mathcal R_{pj}\,dt.}
$$

The endpoint difference is the signed expenditure of pair stock; the integral is its nonlinear renewal. For pure heat evolution the renewal vanishes. For actual Navier–Stokes, it contains the actual projected shell sources, not an assumed decorrelation model.

For weak solutions each fixed shell has an absolutely continuous $L^2$ representative: its Laplacian is bounded on the fixed Fourier support, and its nonlinear source is bounded in $L^2$ by the projected derivative kernel mapping $L^1$ stress to $L^2$. The time-integrated weak equation and Bochner differentiation give the shell equation and endpoints, with Bernstein upgrading the time regularity to the supremum norm. The bounded bilinear map obeys the product rule on these fixed supports. No differentiation of the selector or unproved infinite sum is required.

For a fixed finite set $\Sigma$ of remote pairs, sum these identities. If $Z=T(t)u$ is the observation and $F_{\rm rest}$ is the full projected compensated force minus the pair sum $F_\Sigma$, the corrected response satisfies

$$
Z_{\rm corr}=Z+B_\Sigma,\qquad
\partial_t Z_{\rm corr}=F_{\rm rest}+\mathcal R_\Sigma.
$$

Take supremum over the full spatial and angular/frequency bank, denoted by $\|\cdot\|_{\rm bank}$. If $A=\|Z\|_{\rm bank}$, the triangle inequality and the integrated corrected equation give

$$
A(a)-A(b)\le
\|B_\Sigma(a)\|_{\rm bank}+\|B_\Sigma(b)\|_{\rm bank}
+\int_a^b\|F_{\rm rest}+\mathcal R_\Sigma\|_{\rm bank}\,dt.
$$

This is the safe way to use the correction with a changing maximizing observation. Direct integration of a radial derivative at moving maximizing labels would not telescope the endpoint vectors. Nor is the far-low cancellation at uncorrected maxima automatically available at corrected maxima.

### Which budget entries are still missing?

For a pair strict-high at an endpoint, use $\|u_p\|_\infty<c_0\nu\lambda_p$ and $A_0=\nu\lambda R$ in the resolvent estimate:

$$
\frac{\|B_{pj}\|_{\rm bank}}{A_0}\le\frac{Cc_0^2}{R}.
$$

Each pair costs a scale-independent endpoint allowance. A finite comparable-pair block with $J_s$ different shell indices can therefore cost $Cc_0^2J_s/R$. The estimate does not prove a uniform bound as the number of occupied scales grows. While both input shells remain strict-high, the regeneration term satisfies

$$
\frac{\|\mathcal R_{pj}\|_{\rm bank}}{A_0}
\le\frac{Cc_0}{\nu RK}
(\|N_p\|_\infty+\|N_j\|_\infty).
$$

This is a heat-time-weighted cubic transfer observable. It distinguishes the force already present from subsequent changes in the interacting inputs. However the shell sources include advective transport and pressure-projected interactions, and their absolute weighted sum is not yet controlled by A2 and Leray. If inclusion of a pair depends on the changing selector, every entry and exit has an endpoint cost on intervals of inclusion. An arbitrary measurable selector set cannot be handled by multiplying the identity by its indicator and dropping its boundary variation. The result is an exact finite-pair ledger, not an assertion of its global summability.

### A genuine nonlinear time-interval separator

The earlier L5-54 example had large negative force only at time zero. Here we extend it through a full high-frequency viscous time, controlling the actual nonlinear modes. Set $\nu=1$, retain the L5-54 fixed profile $b$, polarization $e$, low solenoidal field $f_0=\mathbb P\nabla\cdot(b^2e\otimes e)/2$ and its positive scale-one bank maximum $a_0$. Take fixed sufficiently large $R$ and small fixed $\gamma>0$. As $\lambda$ grows dyadically, let $K_h=\lambda^{5/4}$ and $\varepsilon=\lambda/K_h=\lambda^{-1/4}$. Use high-frequency variables

$$
y=K_h x,\quad s=K_h^2t,\quad u(t,x)=K_h U(s,y).
$$

Then the L5-54 data become

$$
U(0,y)=\gamma w_\varepsilon(y)+(R/a_0)\varepsilon f_0(\varepsilon y),
\quad w_\varepsilon=\mathbb P[e\,b(\varepsilon y)\cos y_1].
$$

The heat reference $W=\gamma e^{s\Delta}w_\varepsilon$ has support in opposite caps of radius $3\varepsilon/2$ about $\pm e_1$. Write $\|\cdot\|_{\mathcal W}$ for the Fourier $L^1$ norm. In this norm, uniformly for $0\le s\le1$,

$$
\|W\|_{\mathcal W}\le C\gamma,\quad
\|W-\gamma e^{-s}e\,b(\varepsilon y)\cos y_1\|_{\mathcal W}
\le C\gamma\varepsilon.
$$

The projection onto the transverse plane and the heat factor each differ from their central cap values by $O(\varepsilon)$. As in L5-51, solenoidality implies $|\widehat W(k)\cdot\ell|\le3\varepsilon|\widehat W(k)|$ for either combination of signs in the caps. Therefore

$$
\|\mathbb P[(W\cdot\nabla)W]\|_{\mathcal W}
\le C\gamma^2\varepsilon.
$$

For the actual nonlinear correction $z=U-W$, the mild equation and the heat derivative bound give, on a bootstrap interval with $\|z\|_{\mathcal W}\le\gamma$,

$$
\|z(s)\|_{\mathcal W}\le C_R\varepsilon+C\gamma^2\varepsilon
+C\gamma\int_0^s(s-r)^{-1/2}\|z(r)\|_{\mathcal W}\,dr.
$$

Choose $\gamma$ so small that the coefficient times the kernel integral on $[0,1]$ is at most one half. Taking the time supremum gives $\sup_{s\le1}\|z\|_{\mathcal W}\le C_R'\varepsilon$, strictly closing the bootstrap for small $\varepsilon$. Local classical existence and the Sobolev continuation estimate of L5-51, using the bounded velocity supremum, give an actual smooth finite-energy solution on $[0,1]$. No uniform higher Sobolev norm or spectral cap support of the correction is assumed.

The physical correction has Fourier norm at most $C_R'\lambda$. Every shell above a sufficiently large fixed multiple of $\lambda$ that does not meet the high reference is therefore subthreshold. For the shells meeting the high reference, their frequency is comparable to $K_h$ and their reference amplitude at most $C\gamma K_h$. The small fixed $\gamma$ and then small $\varepsilon$ give strict subthreshold margins there as well. Consequently

$$
\Lambda(t)\le C_R\lambda\qquad (0\le t\le K_h^{-2}).
$$

Every high reference shell lies in the actual strict-high part, even though $Q(t)$ may change. Its partial LP projection has uniformly bounded Fourier symbol, so in high units the actual strict-high field is $W+z^+$ with $\|z^+\|_{\mathcal W}\le C_R\varepsilon$.

### The observed force really remains destructive

In high units the observed bank is at frequency $\varepsilon$, with heat factor $e^{s|k|^2}$ and support between $\varepsilon/4$ and $4\varepsilon$. Its initial response is

$$
Z_\varepsilon(0,y,r,n)=(R/a_0)\varepsilon
(T_1(0)f_0)(\varepsilon y,r,n),
\qquad A_\varepsilon(0)=R\varepsilon.
$$

The projected differentiated multiplier is bounded by $C\varepsilon$ in Fourier space. Since $\|U\|_{\mathcal W}\le C\gamma+C_R\varepsilon$, the compensated response satisfies $\|\partial_s Z_\varepsilon\|_{\rm bank}\le C\varepsilon\gamma^2$ for small enough $\varepsilon$. Thus it differs from its initial response by at most $C\varepsilon\gamma^2$ throughout the interval. At any maximizing label and point, with $q=Z_\varepsilon/|Z_\varepsilon|$, we obtain

$$
R\varepsilon/2\le A_\varepsilon(s)\le2R\varepsilon,\qquad
\Re[\bar q\cdot(T_1(0)f_0)(\varepsilon y,r,n)]\ge a_0/2.
$$

Indeed $\Re(\bar q\cdot Z_\varepsilon(0))\ge A_\varepsilon(s)-C\varepsilon\gamma^2$. The lower bound therefore holds for every maximizing response, not just a fixed chosen initial maximizer. The high-reference product has the slow term $b(\varepsilon y)^2e\otimes e/2$ multiplied by $\gamma^2e^{-2s}$, and a fast term near frequency two that cannot reach the observed bank. Its Fourier product error is $O(\gamma^2\varepsilon)$ and the output derivative gives one more $\varepsilon$. Replacing the output heat-compensated symbol by its initial value costs only $O(\varepsilon^2)$ in the symbol on the slow part. Hence

$$
-T_\varepsilon(s)\mathbb P\nabla\cdot(W\otimes W)
=-\gamma^2e^{-2s}\varepsilon (T_1(0)f_0)(\varepsilon y)
+O(\gamma^2\varepsilon^2)
$$

uniformly over the bank. Products involving the strict-high remainder $z^+$ add at most $C_R\varepsilon^2$, by the same output derivative bound and the Fourier norm product estimate. For sufficiently small $\varepsilon$ the leading force is strictly inward at every maximizing observation for the whole interval:

$$
-\Re(\bar q\cdot F_{++}^{\varepsilon})/A_\varepsilon
\ge c\gamma^2/R.
$$

The same calculation with $z$ instead of $z^+$ gives a negative total radial derivative. The envelope stays above half its initial amplitude, so there is no claim of an actual half-crossing episode. The response can be defined on the full output-viscous window using a Leray-Hopf extension past the smooth interval; only the displayed short interval is used.

Restoring physical units multiplies the force-to-amplitude ratio by $K_h^2$ and time by $K_h^{-2}$. On $I_\lambda=[0,K_h^{-2}]$,

$$
\boxed{\int_{I_\lambda}
-\frac{\Re(\bar q\cdot F_{++})}{A}\,dt
\ge c\gamma^2/R>0.}
$$

Meanwhile the actual selector bound gives $\int_{I_\lambda}\Lambda^2dt\le C_R\varepsilon^2\to0$, and the smooth energy identity gives

$$
\int_{I_\lambda}D\,dt\le\tfrac12\|u(0)\|_2^2
\le C_R\lambda^{-1}+C\gamma^2\lambda^{-1/2}\to0.
$$

Cauchy–Schwarz also gives $\int_{I_\lambda}\Lambda D^{1/2}dt\to0$. These are actual budgets on actual finite-energy smooth solution intervals with fixed $R,\gamma$ and viscosity one. A universal bound of the integrated destructive relative strict-high force by a constant times the sum of those three integrated densities, with no stock term, is therefore impossible even with a uniform upper energy bound. This is a family of separate solutions and short subintervals, not infinitely repeated coherence destruction on one trajectory or a counterexample to A2. The effect may be entirely supplied by the initial high-frequency stock; the example does not require repeated regeneration.

### The next conservation question

The correct goal is a stock-inclusive ledger: carry initial pair credit forward across selected episodes, rather than paying the same stock again at every entry, and identify the cost of genuinely renewed destructive coherence. In the exact regeneration term $N_p$ contains lower-frequency transport that may simply translate the pair. Commuting the pair resolvent with coarse advection is the next test: isolate strain and actual triadic renewal, then determine whether the surviving term can be controlled by a common finite budget. Changing selector entries, near-active interactions and episode packing are still substantive obligations.

**Support:** exact finite-pair weak-equation normal form and classical whole-space short-time nonlinear separator; [Protected L5-55](https://github.com/grandchallenge/MATHSOLVE/blob/d624035e9645f5a87bfe6319c0ce8cb9043060f5/work_packages/NS_CI_R014_A2_L5_55_C2_PAIR_RESOLVENT_LEDGER.md). No independent certification.


## 15. L5-56: transport-reduced pair renewal

The heat-pair ledger must distinguish moving existing coherence from generating new coherence. This tranche removes coarse advection from the corrected response, proves convergence of an infinite fixed remote-pair ledger at one observation scale, and controls its entire coarse deformation using the A2 and Leray budgets.

### The resolvent commutator preserves the viscous weight

Fix comparable remote shell indices $p,j$ with $K=\max(\lambda_p,\lambda_j)$ much larger than the observed frequency $\lambda$. Extend the L5-55 resolvent by inserting smooth fixed annular cutoffs $\rho_p,\rho_j$ equal to one on the shell supports and their enlargements by a ball of radius $\lambda/32$. Their supports remain comparable to $K$, with uniform scaled derivative bounds. This ensures the resolvent accepts transported inputs, not just the original Fourier shells.

Write

$$
B_{pj}(a,b)=-\int_0^\infty C_s[(A_s a)\otimes(H_s b)]\,ds,
$$

where $A_s=\rho_p(D)e^{\nu s\Delta}$, $H_s=\rho_j(D)e^{\nu s\Delta}$ and $C_s=T(t)e^{-\nu s\Delta}\mathbb P\nabla\cdot$. The inverse heat multiplier is confined to the fixed output annulus as before. For either input kernel $K_s$, scaled Fourier derivative estimates imply

$$
\|K_s\|_1+\||x|\nabla K_s\|_1
\le C(1+\nu sK^2)^m e^{-c\nu sK^2}.
$$

Indeed finitely many derivatives of the rescaled compact symbol are bounded by a polynomial times the heat exponential; integration by parts then bounds the kernel and its weighted derivative. A weighted derivative has the same scaling as the original kernel. The analogous output kernel bounds in $L^1$ and $L^\infty$ are respectively $C\lambda$ and $C\lambda^4$ times $(1+\nu s\lambda^2)^m e^{16\nu s\lambda^2}$. The fixed bank's time compensation has uniformly bounded derivatives throughout its observation interval. Choosing $K/\lambda$ sufficiently large ensures that the product of input decay and output growth integrates to the respective resolvent weights $\lambda/(\nu K^2)$ and $\lambda^4/(\nu K^2)$.

For any solenoidal bounded Lipschitz velocity $v$ and convolution operator $L$ with kernel $K_L$, integration by parts gives

$$
[v\cdot\nabla,L]f(x)=
\int (v(x)-v(y))\cdot\nabla K_L(x-y)f(y)\,dy.
$$

Thus its norm on $L^r$, for $1\le r\le\infty$, is bounded by $\|\nabla v\|_\infty\||x|\nabla K_L\|_1$; its norm from $L^1$ to $L^\infty$ is bounded by the corresponding kernel supremum. Constant translation cancels exactly.

Define the bilinear commutator

$$
\mathcal C_v(B;a,b)=v\cdot\nabla B(a,b)-B(v\cdot\nabla a,b)-B(a,v\cdot\nabla b).
$$

Leibniz expansion under the heat integral gives the sum of three linear commutators,

$$
\begin{aligned}
\mathcal C_v(B;a,b)=-\int_0^\infty\big\{&
[v\cdot\nabla,C_s]((A_s a)\otimes(H_s b))\\
&+C_s(([v\cdot\nabla,A_s]a)\otimes(H_s b))\\
&+C_s((A_s a)\otimes([v\cdot\nabla,H_s]b))\big\}\,ds.
\end{aligned}
$$

Use the weighted kernel bounds above on each term. With $L_v=\|\nabla v\|_\infty$, the result is

$$
\boxed{
\|\mathcal C_v(B_{pj};a,b)\|_\infty
\le\frac{CL_v\lambda}{\nu K^2}\|a\|_\infty\|b\|_\infty,
}
$$

$$
\|\mathcal C_v(B_{pj};a,b)\|_\infty
\le\frac{CL_v\lambda^4}{\nu K^2}\|a\|_2\|b\|_2.
$$

For the second bound use the input operators on $L^2$ and the output operator on the $L^1$ tensor product. No adverse ratio $K/\lambda$ appears. This is a derived commutator identity, not an assumption that the material derivative commutes with heat.

### The actual transport-reduced shell equation

Choose an instantaneous measurable coarse cutoff $0<\mu(t)\le\lambda/64$ and put $v=S_\mu u$, $w=u-v$. Both fields are solenoidal, and

$$
(u\cdot\nabla)u=(v\cdot\nabla)u+(w\cdot\nabla)v+(w\cdot\nabla)w.
$$

Write $T_p=\Delta_p\mathbb P$, $T_{\rm out}=T\mathbb P$, and $\mathscr D_v=\partial_t+v\cdot\nabla$. Then the actual projected shell and compensated output obey

$$
\mathscr D_v u_p=\nu\Delta u_p+E_p+M_p,
$$

$$
E_p=[v\cdot\nabla,T_p]u-T_p[(w\cdot\nabla)v],
\qquad M_p=-T_p\nabla\cdot(w\otimes w),
$$

$$
\mathscr D_v Z=E_{\rm out}+F_w,
$$

$$
E_{\rm out}=[v\cdot\nabla,T_{\rm out}]u-T_{\rm out}[(w\cdot\nabla)v],
\qquad F_w=-T\mathbb P\nabla\cdot(w\otimes w).
$$

The coarse velocity shifts Fourier support by at most $\lambda/32$. In the two terms defining $E_{\rm out}$ we may replace the unfiltered partner by the L5-53 guard $U_g=g(D/\lambda)u$, whose symbol is one on $[\lambda/5,5\lambda]$ and supported in $(\lambda/8,8\lambda)$. Only those frequencies can reach the bank, including in the term involving $v\cdot\nabla T_{\rm out}u$. With $G=\|U_g\|_\infty$, the zeroth-order annular convolution bound and its commutator give $\|E_{\rm out}\|_{\rm bank}\le CL_vG$ at every point and label, not only at uncorrected maxima.

Similarly choose shell guards $g_p$ equal to one on the shell and its shifts by at most $\lambda/32$, supported in fixed enlarged comparable annuli with bounded overlap. Write $H_p=\|g_p(D)u\|_2$. Then $\|u_p\|_2\le CH_p$ and $\|E_p\|_2\le CL_vH_p$. Its support lies within the enlarged shell accepted by the resolvent. At almost every time,

$$
\|M_p\|_2\le CK\|w\|_4^2\le CK\|u\|_4^2
$$

for $\lambda_p$ comparable to $K$, by the smooth projected derivative multiplier and uniform $L^4$ boundedness of the low pass.

The exact heat-pair identity and commutator now give

$$
\boxed{\mathscr D_v B_{pj}=-F_{pj}+V_{pj}+W_{pj}},
$$

$$
\begin{aligned}
V_{pj}&=B_{pj}(E_p,u_j)+B_{pj}(u_p,E_j)+\mathcal C_v(B_{pj};u_p,u_j),\\
W_{pj}&=B_{pj}(M_p,u_j)+B_{pj}(u_p,M_j).
\end{aligned}
$$

The first term is the signed force delivered by the original pair, $V_{pj}$ is coarse deformation, and $W_{pj}$ is renewal from the above-cutoff velocity acting on itself. In particular $W_{pj}$ may still contain transport above the cutoff; it is not yet an invariant of all genuine destruction. The quantitative bounds are

$$
\|V_{pj}\|_{\rm bank}\le
\frac{CL_v\lambda^4}{\nu K^2}H_pH_j,
\qquad
\|W_{pj}\|_{\rm bank}\le
\frac{C\lambda^4}{\nu K}\|u\|_4^2(H_p+H_j).
$$

The weak-equation justification uses the fixed-shell absolute continuity in $L^2$ of L5-55, Bernstein, and the bounded bilinear maps. The support extension is important: the transported shell is not assumed to retain its original support. No time derivative of the coarse cutoff occurs.

### A convergent infinite ledger at a fixed output scale

Fix $K_0\ge C\lambda$ and a set $\Sigma$ of ordered comparable pairs with both frequencies at least $K_0$ and shell distance at most a fixed $d$. The set can be infinite but does not change during the episode. The triangle inequality for Fourier support makes noncomparable remote pairs irrelevant to the bank for a suitable $d,C$. Pairs straddling the fixed boundary remain in the residual. Fixed pairs can become active; this is not a claim that they stay above the selector.

Define the nonnegative stock majorant

$$
S(t)=\frac{\lambda^4}{\nu}\sum_{(p,j)\in\Sigma}K^{-2}H_pH_j.
$$

With $E=\sup_J\|u\|_2$, finite partner count, guard overlap and Plancherel give

$$
S(t)\le\frac{C\lambda^4 E^2}{\nu K_0^2}.
$$

The signed stock sum converges uniformly in the bank norm and in time: its tail at frequencies above $L_0$ is at most $C\lambda^4 E^2/(\nu L_0^2)$. Spatial derivatives have the same estimate with an additional factor $\lambda$ per derivative because the output is annular. The sum of coarse deformation is bounded by $CL_vS$. The remaining renewal has the bound

$$
\sum_\Sigma\|W_{pj}\|_{\rm bank}
\le\frac{C\lambda^4}{\nu K_0}E\|u\|_4^2.
$$

Here Cauchy–Schwarz in the shell index bounds the sum of inverse-frequency-weighted $H_p$ by $CE/K_0$. Leray gives $\|u\|_4^2\le CE^{1/2}\|\nabla u\|_2^{3/2}$ by interpolation and Sobolev, which is integrable on a finite interval. The same estimate for the tail tends to zero with its cutoff. The original force sum converges in time-integrated bank norm by finite partner count and the energy bound; its tail is also bounded by $C\lambda^4 L_0^{-2}\|\nabla u\|_2^2$. The Eulerian renewal of L5-55 has the same integrability estimate using $u\otimes u$. Thus finite sums pass to the limit in the integrated normal form; $B_\Sigma$ is absolutely continuous in the bank norm. This proves actual fixed-scale time integrability, not uniform control in $\lambda$.

The velocity $v$ is bounded and spatially Lipschitz uniformly on the fixed observation interval by Bernstein and energy, since $\mu\le\lambda/64$. Its measurable-time flow exists and is invertible. The corrected response has bounded spatial derivatives and is absolutely continuous in time in the uniform norm, so its material identity can be integrated along this flow; alternatively pass from the finite-pair identities along the same flow using the convergence estimates above. Since the selected shell inputs of $w$ equal those of $u$, the pair force $F_\Sigma$ is exactly a subsum of $F_w$, with no duplicate coarse contribution. We obtain

$$
Z_{\rm corr}=Z+B_\Sigma,\qquad
\boxed{\mathscr D_v Z_{\rm corr}
=(F_w-F_\Sigma)+W_\Sigma+(E_{\rm out}+V_\Sigma).}
$$

The transport cancellation now holds for the **corrected** response, including at its own maximizing points, and does not rely on the old maximizing labels.

### All coarse deformation fits one common budget

Fix the initial envelope amplitude $A_0>0$ and choose, in the reference frequency units of L5-53,

$$
\theta=\frac{A_0}{A_0+G+S},\qquad
\mu=\min(\lambda/64,(\theta\Lambda)^{2/3}).
$$

On the null set of infinite selector under A2 one may use the fixed upper cutoff. Both $G$ and $S$ depend on the actual velocity and fixed guards, not on the adaptive cutoff, so this is an algebraic choice without an implicit equation. Bernstein gives $L_v\le C\mu^{3/2}\|\nabla u\|_2$. Thus, with $D=\nu\|\nabla u\|_2^2$,

$$
\boxed{
\frac{\|E_{\rm out}+V_\Sigma\|_{\rm bank}}{A_0}
\le C\nu^{-1/2}\Lambda D^{1/2}.
}
$$

Its integral is finite under A2 and Leray with a constant independent of the observation scale, remote cutoff, number of pairs, and guard/stock ratio. This generalizes L5-53 to the entire corrected fixed-tail ledger. The price is a potentially smaller coarse cutoff, leaving more terms in $w$.

Since the coarse flow is onto, integrating the corrected equation along it and using the endpoint triangle inequality yields, for any subinterval $[a,b]$,

$$
\begin{aligned}
\frac{A(a)-A(b)}{A_0}
\le{}&\frac{\|B_\Sigma(a)\|_{\rm bank}+\|B_\Sigma(b)\|_{\rm bank}}{A_0}\\
&+\int_a^b \frac{\|F_w-F_\Sigma+W_\Sigma\|_{\rm bank}}{A_0}\,dt\\
&+C\nu^{-1/2}\int_a^b\Lambda D^{1/2}\,dt.
\end{aligned}
$$

The vector endpoint terms telescope on adjacent intervals of the same bank and pair set along the same flow. The norm bounds for different banks or maximizing points do not automatically telescope. No differentiation of the selector or of maximizing labels is needed. At a first half crossing, either the endpoint stock allowance, the common strain budget, or the integrated residual supplies a fixed share of the loss. Persistent episodes still incur the selector charge. For disjoint episodes only the persistent and strain-funded branches have an established common finite count.

The outstanding problem is uniform control of the residual cubic renewal and the stock across selected scales. Its fixed-scale integrability bound contains $\lambda^4/K_0$ before normalization; this is not summability across an increasing sequence of observed scales. The fixed remote ledger avoids selector re-entry derivatives but does not solve the cost of active factors or changing banks. The next step separates strict-high self-renewal from near-active replenishment, testing absorption into a positive viscous stock-expenditure ledger without double charging. Above-cutoff transport, omitted interactions, migration and episode packing remain open.

**Support:** exact coarse commutator, convergent fixed-tail weak-equation normal form and conditional common deformation estimate; [Protected L5-56](https://github.com/grandchallenge/MATHSOLVE/blob/00a50e0de97e45399a3d5ccf5dea25f0f2c8dc02/work_packages/NS_CI_R014_A2_L5_56_C2_TRANSPORT_REDUCED_RENEWAL.md). No independent certification.


## 16. L5-57: positive stock absorption of strict-high self-renewal

The signed heat-resolvent ledger distinguishes stored stress from renewal. L5-57 constructs a positive majorant whose viscous expenditure absorbs the pure strict-high cubic renewal, on a fixed-tail interval and at a sufficiently small strict-high threshold. The remaining resource is complementary replenishment. The result does not close the exact inverse-square endpoint or the global selected-episode budget.

### A fixed remote tail of the actual velocity

Fix a subinterval $I=[a,b]$ of the L5-53 observation window at frequency $\lambda$. Use a real even smooth low-pass $S_{K_0}$ equal to one on $|k|\le K_0$, zero on $|k|\ge2K_0$, and between zero and one. Write

$$
H=1-S_{K_0},\qquad h=Hu,\qquad v=S_{K_0}u.
$$

Choose $K_0$ sufficiently large compared with both $\lambda$ and the actual selector $\Lambda(t)$ almost everywhere on $I$. The fixed comparison constants depend only on the LP partition and the remote-pair support separation. In particular, every LP shell meeting the high-pass support must have $p>Q(t)$. This is an interval hypothesis, not a consequence of A2. No differentiation of the selector or moving cutoff is used. The high-pass operator is smooth and need not be orthogonal; $h$ and $v$ overlap in the transition region. It is an exact algebraic split, not an orthogonal energy decomposition.

Since $H$ commutes with the LP blocks and is bounded on $L^\infty$ uniformly in $K_0$, the nonzero shells $h_p=\Delta_p h$ satisfy

$$
\|h_p\|_\infty\le Cc_0\nu\lambda_p,\qquad
a_p=\|h_p\|_2,\qquad \lambda_p\ge cK_0.
$$

The shell equation splits exactly into

$$
\partial_t h_p=\nu\Delta h_p+N_p^h+J_p,
$$

$$
N_p^h=-\Delta_p H\mathbb P\nabla\cdot(h\otimes h),
\quad
J_p=-\Delta_p H\mathbb P\nabla\cdot(v\otimes v+v\otimes h+h\otimes v).
$$

The first source is entirely internal to the selected tail, while the second contains at least one complementary factor. This split identifies the pure high self-renewal, not necessarily all destructive renewal modulo transport.

The observed force $F_h=-T\mathbb P\nabla\cdot(h\otimes h)$ involves only comparable ordered pairs $p,j$ within a fixed shell distance $d$, by Fourier support. With the L5-55 heat resolvent on those pairs, put

$$
\begin{aligned}
B_h&=\sum_{p,j}B_{pj}(h_p,h_j),\\
W_h&=\sum_{p,j}\big[B_{pj}(N_p^h,h_j)+B_{pj}(h_p,N_j^h)\big],\\
W_J&=\sum_{p,j}\big[B_{pj}(J_p,h_j)+B_{pj}(h_p,J_j)\big].
\end{aligned}
$$

The actual weak-equation identity is $\partial_t B_h=-F_h+W_h+W_J$. The fixed-tail convergence of L5-56 applies: the stock converges uniformly in time in the bank norm by the energy bound, and the source sums converge in time-integrated bank norm using $\|N_p^h\|_2+\|J_p\|_2\le C\lambda_p\|u\|_4^2$ and the geometric inverse-frequency square sum. Leray interpolation makes $\|u\|_4^2$ time-integrable. No differentiating a selector-dependent infinite sum is required.

### Soften the inverse-square weight

For $0<s<1$ write $\alpha=2(1-s)>0$ and use the positive stock and dissipation

$$
\mathcal E_s=\tfrac12\||D|^{-s}h\|_2^2,\qquad
\mathcal D_s=\nu\||D|^{1-s}h\|_2^2.
$$

The notation $|D|$ denotes the Fourier multiplier $|k|$. The two quantities are finite in $L^\infty_t$ and $L^1_t$ respectively from Leray, since the tail avoids zero frequency. Scale the stock and its expenditure to match the observed bank:

$$
\mathcal P_s=\frac{\lambda^4}{\nu K_0^\alpha}\mathcal E_s,\qquad
\mathcal L_s=\frac{\lambda^4}{\nu K_0^\alpha}\mathcal D_s
=\frac{\lambda^4}{K_0^\alpha}\||D|^{1-s}h\|_2^2.
$$

The following estimate is stronger than a signed cancellation estimate: it controls the sum of the absolute renewal contributions before summing their vectors.

$$
\boxed{
\sum_{p,j}
\big(\|B_{pj}(N_p^h,h_j)\|_{\rm bank}
+\|B_{pj}(h_p,N_j^h)\|_{\rm bank}\big)
\le C_s c_0\mathcal L_s.
}
$$

To prove this, use both the $L^2\times L^2$ resolvent estimate and the mixed norm estimate

$$
\|B_{pj}(f,g)\|_{\rm bank}
\le\frac{C\lambda^4}{\nu K^2}\|f\|_1\|g\|_\infty,\qquad
K=\max(\lambda_p,\lambda_j).
$$

The latter follows from the L5-55 heat representation: the input heat kernels with fixed annular cutoffs act on $L^1$ and $L^\infty$, and the differentiated compensated output kernel maps their product in $L^1$ to $L^\infty$. Integrating the high input decay against the low inverse heat growth preserves the divisor $\nu K^2$. The exchanged mixed norm is equally valid.

Decompose the quadratic source $N_p^h$ into separated and comparable input pairs $r,l$. In the separated case, the larger input index is within a fixed distance of the output index $p$. Put the smaller input in $L^\infty$; summation of its threshold bound yields at most $Cc_0\nu\lambda_p$. The larger input remains in $L^2$. The multiplier $\Delta_p H\mathbb P\nabla\cdot$ has integral kernel norm at most $C\lambda_p$, with uniform constants because the high-pass transition, when present, is at comparable scale. Therefore

$$
\|N_p^{\rm sep}\|_2
\le Cc_0\nu\lambda_p^2\sum_{|r-p|\le C}a_r.
$$

In the comparable case, both input indices are at least $p-C$ up to fixed constants. Use both input norms in $L^2$ and obtain

$$
\|N_p^{\rm comp}\|_1
\le C\lambda_p
\sum_{r\ge p-C}\sum_{|l-r|\le C}a_ra_l.
$$

The source decomposition follows by taking LP partial sums in $L^2$ and passing their products in $L^1$ through the fixed multiplier. The comparable products are absolutely summable in $L^1$ before filtering; the separated contributions have finitely many large input shells and a geometrically bounded small-input sum.

For separated inputs the $L^2\times L^2$ resolvent bound gives

$$
\|B_{pj}(N_p^{\rm sep},h_j)\|_{\rm bank}
\le Cc_0\lambda^4\sum_{|r-p|\le C}a_ra_j.
$$

For comparable inputs, use the mixed norm and the threshold $\|h_j\|_\infty\le Cc_0\nu\lambda_j$. Since $p,j$ are comparable, this gives

$$
\|B_{pj}(N_p^{\rm comp},h_j)\|_{\rm bank}
\le Cc_0\lambda^4
\sum_{r\ge p-C}\sum_{|l-r|\le C}a_ra_l.
$$

Multiply each estimate by $(\lambda_p/K_0)^\alpha$. For the first, finite neighbor count and $2a_ra_j\le a_r^2+a_j^2$ bound the weighted sum by $C_s c_0\lambda^4 K_0^{-\alpha}\sum_r\lambda_r^\alpha a_r^2$. For the second, interchange nonnegative sums and use the crucial geometric summation

$$
\sum_{p\le r+C}\lambda_p^\alpha
\le\frac{C\,2^{C\alpha}}{1-2^{-\alpha}}\lambda_r^\alpha.
$$

The finite comparable-input neighbor count and the same elementary product inequality give the identical weighted bound. The exchanged renewal terms obey the exchanged mixed-norm estimates. Since the nonzero input and source shells satisfy $\lambda_p\ge cK_0$, dropping the extra positive weight costs at most a fixed constant. The LP square sum is equivalent to $\||D|^{1-s}h\|_2^2$ by Plancherel and finite overlap. This proves the boxed absolute-renewal estimate uniformly in the number of shells and terminal frequency.

### The actual positive stock identity

The weak high-pass equation yields

$$
\mathcal E_s(b)-\mathcal E_s(a)+\int_I\mathcal D_s\,dt
=\int_I(\mathcal T_s+\mathcal I_s)\,dt,
$$

where

$$
\begin{aligned}
\mathcal T_s&=\int_{\mathbb R^3}(h\otimes h):\nabla H|D|^{-2s}h\,dx,\\
\mathcal I_s&=\int_{\mathbb R^3}(v\otimes v+v\otimes h+h\otimes v):
\nabla H|D|^{-2s}h\,dx.
\end{aligned}
$$

The test includes the adjoint $H$, since the high-pass equation has a source filtered by $H$. The pressure projector disappears because the test is divergence-free. The complementary input $\mathcal I_s$ is signed; it is not assumed to be positive.

The same two triad cases prove

$$
|\mathcal T_s|\le C_s c_0\mathcal D_s.
$$

Indeed, the differentiated test on shell $p$ has $L^2$ norm bounded by $C_s\lambda_p^{1-2s}a_p$ and $L^\infty$ norm bounded by $C_s c_0\nu\lambda_p^\alpha$. For separated tensor inputs, use the lower $L^\infty$ sum bounded by $Cc_0\nu\lambda_p$ and the larger $L^2$ input at a comparable scale. The sum is bounded by $C_s c_0\nu\sum_p\lambda_p^\alpha a_p^2$ using finite neighbor count. For comparable inputs, use the two $L^2$ norms and the test's $L^\infty$ bound; the same geometric sum over output shells gives the identical bound. Thus neither signed cancellation of the nonlinear energy transfer nor orthogonality of the smooth high pass is assumed.

For the weak justification, first insert a smooth fixed upper cutoff $S_L$ into the high-pass equation and test the weighted $L^2$ norm of $S_Lh$. This fixed band avoids zero, is absolutely continuous in $L^2$ by the projected weak equation, and has bounded time derivative in $L^2$ for each fixed $L$. The corresponding test on the original tensor is $\nabla H|D|^{-2s}S_L^2h$. Its shell multiplier bounds are uniform in $L$ and preserve support. At almost every time the absolute triadic majorants just proved are finite, and each fixed-shell test converges; dominated convergence in shell sums and time passes the self-transfer because $\mathcal D_s$ is integrable. For mixed terms, $v$ is bounded in spatial $L^2$ and $L^\infty$ at the fixed cutoff, so the tensors are bounded in $L^2$; the weighted tests converge in $L^2_tL^2$ by Plancherel and the Leray gradient bound. Dissipation passes by dominated convergence, and endpoint stock converges at every weakly continuous velocity representative (upper tails of the negative norm are uniformly bounded by $CL^{-2s}\sup\|u\|_2^2$). The limiting identity gives absolute continuity of the positive stock. No full-velocity energy equality or assumed regularity is required.

### Absorption and the replenishment obligation

Take $\eta_s=C_sc_0<1$, with the constant bounding both the absolute renewal and weighted self-transfer. For example the exponent $s=1/2$ is available under a sufficiently small threshold. This is a conditional threshold requirement; the proof does not assume that A2 for the campaign's selector passes to a stricter threshold.

Scaling the complementary input by $\mathcal I_s^{\rm bank}=\lambda^4\mathcal I_s/(\nu K_0^\alpha)$ gives

$$
\boxed{
\mathcal P_s(b)+(1-\eta_s)\int_I\mathcal L_s\,dt
\le \mathcal P_s(a)+\int_I\mathcal I_s^{\rm bank}\,dt.
}
$$

In particular the total absolute pure-tail renewal is bounded by

$$
\begin{aligned}
&\int_I\sum_{p,j}
\big(\|B_{pj}(N_p^h,h_j)\|_{\rm bank}
+\|B_{pj}(h_p,N_j^h)\|_{\rm bank}\big)\,dt\\
&\quad\le\frac{\eta_s}{1-\eta_s}
\left[\mathcal P_s(a)-\mathcal P_s(b)+
\int_I\mathcal I_s^{\rm bank}\,dt\right].
\end{aligned}
$$

The bracket is nonnegative by the stock inequality; replacing the signed input by its positive part gives a looser positive-resource estimate. Internal renewal therefore needs no separate unlimited allowance in this ledger. It is paid by the positive stock's expenditure and input from the complementary velocity. This is not an estimate by a fraction of the actual signed pair force, which can vanish through cancellation.

The positive stock also majorizes the original signed heat-resolvent stock:

$$
\|B_h\|_{\rm bank}\le
\frac{C\lambda^4}{\nu}\sum_{p,j}K^{-2}a_pa_j
\le C\mathcal P_s.
$$

The last comparison uses $K\ge cK_0$, the softened weight $K^{-2}\le CK_0^{-\alpha}K^{-2s}$ and finite neighbor count. The observed force satisfies $\|F_h\|_{\rm bank}\le C\lambda^4\|h\|_2^2\le C\mathcal L_s$ by lower frequency support. The available initial energy gives only $\mathcal P_s(a)\le C\lambda^4 E^2/(\nu K_0^2)$, where $E=\sup_I\|u\|_2$. Dividing by the observed amplitude does not make this uniform across all selected scales.

At the exact inverse-square endpoint $s=1$, the exponent $\alpha$ is zero. The comparable-input geometric sum becomes the number of eligible output shells. In a band of $N$ shells this proof loses a factor of order $N$; it does not establish that the exact endpoint inequality is false. The positive softened stock thus resolves a bounded absorption problem, not the endpoint summation.

Finally, neither the fixed-tail strict-high hypothesis on an interval nor a uniform bound for the signed complementary replenishment and the mixed pair renewal $W_J$ follows from A2 here. The complementary source can include harmless advection, and its signed energy contribution is not a bound on its absolute pair force. The next task is to identify actual transfer between adjacent scale stocks modulo transport, paying replenishment of one scale by expenditure from another without double counting. Cross-bank stock accounting, residual near-active stress, migration and episode packing remain open.

**Support:** conditional pure-tail absolute cubic absorption and actual weak-equation positive stock identity; [Protected L5-57](https://github.com/grandchallenge/MATHSOLVE/blob/665c88965c7148126b0a306935a311ee21dec667/work_packages/NS_CI_R014_A2_L5_57_C2_POSITIVE_STOCK_ABSORPTION.md). No independent certification.


## 17. L5-58: conservative cross-scale transfer and observation-sensitive stock

L5-57 pays pure strict-high renewal from a positive weighted energy stock. To combine such stocks across scales, we must distinguish actual physical energy transfer from the weight assigned to that transfer by different observation banks. The present result proves exact conservation across fixed frequency cuts and exposes a sharp limitation of the global positive majorant, even for a single activated bank.

### Fixed frequency cuts share one signed flux

Let $P_{\le k}$ be the orthogonal Fourier projection to the ball of radius $k>0$. Define

$$
e(k,t)=\tfrac12\|P_{\le k}u\|_2^2,\quad
d(k,t)=\nu\|\nabla P_{\le k}u\|_2^2,\quad
\Pi(k,t)=-\int_{\mathbb R^3}(u\otimes u):\nabla P_{\le k}u\,dx.
$$

The convention is that positive $\Pi$ transfers energy out of the ball. For actual Leray–Hopf solutions,

$$
e(k,b)-e(k,a)+\int_a^b d(k,t)\,dt=-\int_a^b\Pi(k,t)\,dt.
$$

The projected equation is absolutely continuous in $L^2$ at each fixed cutoff: the Laplacian is bounded on its Fourier support, and the pressure-projected derivative of the $L^1$ stress maps to $L^2$ by its bounded compact Fourier symbol. Smooth Fourier approximations give the projected distributional equation and its endpoints by weak $L^2$ continuity. Testing by the projected field is legitimate, and orthogonality and solenoidality remove the pressure. No sharp-cutoff multiplier bound in other $L^p$ spaces is needed.

At almost every time write $u=u_{\le k}+u_{>k}$. Solenoidality and spatial integration by parts give

$$
\Pi(k)=\langle u_{\le k},(u\cdot\nabla)u_{>k}\rangle
=-\langle u_{>k},(u\cdot\nabla)u_{\le k}\rangle.
$$

The low field and its gradient are bounded by Fourier Cauchy–Schwarz; the actual velocity belongs to $H^1$ at almost every time, justifying these products and integration by parts. The low-low tested transport vanishes. Each fixed solenoidal advector's contribution transporting the full velocity has the same skew identity. A spatially constant advector has exactly zero cross-cut flux by Fourier orthogonality.

For a finite fixed partition $0<k_0<\cdots<k_N$, put $e_i=e(k_i)-e(k_{i-1})$ and $d_i=d(k_i)-d(k_{i-1})$. Subtract the two fixed-ball identities:

$$
\boxed{
e_i(b)-e_i(a)+\int_a^b d_i\,dt
=\int_a^b[\Pi(k_{i-1})-\Pi(k_i)]\,dt.
}
$$

An outward boundary flux is debited from the lower band and credited to the adjacent upper band, with the same sign convention. Internal entries cancel exactly when the balances are summed. A nonlocal triad can cross several cuts; intermediate bands record equal incoming and outgoing flux, not new physical energy. This does not bound the sum of absolute fluxes, and it does not establish full energy equality by taking the terminal cutoff to infinity. No time derivative of the selector is used.

### The weighted stock assigns a price to each boundary transfer

For a nonnegative radial continuously differentiable spectral weight $m$ vanishing below a positive cutoff and tending to zero at infinity, assume

$$
\int_0^\infty |m'(k)|(1+k^{1/2})\,dk<\infty.
$$

With unitary Fourier normalization, let

$$
e_m=\tfrac12\int m(|\xi|)|\widehat u(\xi)|^2\,d\xi,\qquad
d_m=\nu\int|\xi|^2m(|\xi|)|\widehat u(\xi)|^2\,d\xi.
$$

Because $m(r)=-\int_r^\infty m'(k)\,dk$, Fubini gives $e_m=-\int m'e\,dk$ and $d_m=-\int m'd\,dk$. The fixed-ball ledger then gives

$$
\boxed{
e_m(b)-e_m(a)+\int_a^b d_m\,dt
=\int_a^b\int_0^\infty m'(k)\Pi(k,t)\,dk\,dt.
}
$$

The signed integral is well defined without an additional regularity assumption. Set $E=\sup_t\|u(t)\|_2$ and $g=\|\nabla u\|_2$. Interpolation and Sobolev imply $\|u\|_4^2\le CE^{1/2}g^{3/2}$. Consequently

$$
|\Pi(k)|\le\|u\|_4^2\|\nabla P_{\le k}u\|_2
\le CE^{1/2}g^{3/2}\min(kE,g)
\le CEg^2 k^{1/2}.
$$

The last bound uses $\min(x,y)\le\sqrt{xy}$. It is integrable in time under Leray and in frequency under the stated derivative moment. The energy and dissipation exchanges follow from $e(k)\le E^2/2$ and $d(k)\le\nu g^2$. The sharp projections are strongly continuous in the radius in $L^2$, so there is no measurability ambiguity. This proves the weighted identity and its absolute continuity without assuming the full kinetic energy equality.

Take the L5-57 weight $m_{s,K_0}(r)=H(r/K_0)^2r^{-2s}$, where the smooth high-pass symbol $H$ is zero below one and one above two. For $1/4<s<1$ the derivative moment holds: beyond $2K_0$ the derivative has magnitude $2sr^{-2s-1}$, and the transition is compact and avoids zero. This includes $s=1/2$. The weighted energy and dissipation are precisely the previous positive stock $\mathcal E_s$ and $\mathcal D_s$.

To recover the complementary replenishment exactly, split $h=H(D/K_0)u$, $v=u-h$ and define

$$
\begin{aligned}
\Pi_h(k)&=-\int(h\otimes h):\nabla P_{\le k}u\,dx,\\
\Pi_J(k)&=-\int(v\otimes v+v\otimes h+h\otimes v):\nabla P_{\le k}u\,dx.
\end{aligned}
$$

Their sum is $\Pi$. Uniform $L^4$ boundedness of the smooth multipliers gives the same integrable bound for each tensor. At almost every time the Bochner integral of $\nabla P_{\le k}u$ against $-m'(k)$ equals $\nabla m(D)u$ in $L^2$, by Plancherel and $\int|m'|<\infty$. It follows that the two L5-57 sources are exactly

$$
\mathcal T_s=\int_0^\infty m_{s,K_0}'(k)\Pi_h(k)\,dk,\qquad
\mathcal I_s=\int_0^\infty m_{s,K_0}'(k)\Pi_J(k)\,dk.
$$

The test is exactly $H(D/K_0)|D|^{-2s}h=m_{s,K_0}(D)u$. These split sources are not separately antisymmetric transfers between the cutoff regions. In particular the signed complementary input is not an absolute debit from the lower field alone, nor a bound on mixed pair renewal.

For multiple fixed weighted stocks the physical flux is still recorded only once at each boundary, with the sum of their signed prices. If the weights are piecewise constant on a finite partition, the coefficient of an interior boundary flux is simply $w_{i+1}-w_i$. Equal weights cancel; different weights leave a signed valuation defect. The signed conservation law alone does not bound that defect.

### The price of unrestricted cross-bank normalization

The L5-57 bank stock is $\mathcal P_s=\lambda^4\mathcal E_s/(\nu K_0^\alpha)$, with $\alpha=2(1-s)$. To count a fixed relative loss we normalize by $A_0=\nu\lambda R$. Test the reference family of all dyadic observed scales $\lambda_q\ge\lambda_{\min}\ge4$, with a fixed remote factor $L$, cutoffs $K_{0,q}=L\lambda_q$, and a common $R>0$. This is a calculation about the proposed aggregate majorant, not an assumption that all banks are activated or satisfy the strict-high interval hypothesis. The normalized stock has spectral weight

$$
w_q(r)=\frac{\lambda_q^{1+2s}}{\nu^2RL^\alpha}
H(r/(L\lambda_q))^2r^{-2s}.
$$

For $r\ge2L\lambda_{\min}$, let $W(r)=\sum_qw_q(r)$. Only $\lambda_q<r/L$ contribute, and geometric summation of $\lambda_q^{1+2s}$ yields the upper bound $Cr/(\nu^2RL^3)$. For the lower bound choose the largest dyadic $\lambda_q\le r/(2L)$, so $\lambda_q>r/(4L)$ and the high-pass factor is one. This proves

$$
\boxed{
\frac{c_s r}{\nu^2RL^3}\le W(r)\le\frac{C_s r}{\nu^2RL^3}.
}
$$

By Tonelli, even when the sums are infinite,

$$
\sum_q\frac{\mathcal P_{s,q}}{A_{0,q}}
=\tfrac12\int W(|\xi|)|\widehat u|^2\,d\xi,
\qquad
\sum_q\frac{\mathcal L_{s,q}}{A_{0,q}}
=\nu\int|\xi|^2W(|\xi|)|\widehat u|^2\,d\xi.
$$

Thus the unrestricted aggregate stock and expenditure recover the high-frequency critical $H^{1/2}$ and $H^{3/2}$ squared norms, not the kinetic energy and Leray gradient norms. The finite truncations have the same comparisons below their terminal relative cutoff, with uniform constants. The infinite weight grows rather than decays; the weighted flux identity cannot be passed to that limit without additional estimates. Using bounded $H^{1/2}$ and time-integrable squared $H^{3/2}$ to fund this ledger would already yield $L^4_tL^6_x$ by interpolation and Sobolev, the objective that the argument is meant to establish.

Varying the remote factor or selecting a sparse family may change this conclusion; no impossibility is asserted for every selected family. But multiplying the reference bank credits by nonnegative factors $\beta_q$ to make their aggregate bounded by kinetic energy requires $\beta_q\lambda_q$ to stay bounded: test the single term at $r=2L\lambda_q$. A mere attenuation of the ledger in this way cannot retain a uniform per-bank credit.

### Actual activated data with invisible high-tail stock

The previous result concerns an unrestricted reference family. A stronger single-bank separator shows that observation blindness is already present before any cross-bank counting.

Fix viscosity, a sufficiently large normalized overshoot $R$, and a real divergence-free Schwartz field $f$ with compact Fourier support in the scale-one annulus and positive initial bank maximum $a_0$. Such a field is obtained by projecting smooth symmetric Fourier bumps near opposite unit wavevectors onto a transverse direction; cap averaging gives a nonzero bank response. For dyadic $\lambda$ increasing without bound, define

$$
u_{\rm low}(x)=(\nu R/a_0)\lambda f(\lambda x).
$$

Its observed initial amplitude is exactly $\nu R\lambda$, and its squared energy norm is of order $\lambda^{-1}$. Fix a sufficiently large remote factor $L$, let $K_0=L\lambda$, $K_h=4L\lambda$, and choose a nonzero real Schwartz scalar $b$ with smooth even Fourier transform supported in the unit ball. Define the actual initial data

$$
z_\lambda=\mathbb P[e_2b(x)\cos(K_hx_1)],
\qquad u_\lambda(0)=u_{\rm low}+z_\lambda.
$$

The remote field has support in the two radius-one Fourier balls centered at $\pm K_he_1$. The transverse Leray projection differs from the identity on $e_2$ there by $O(K_h^{-1})$. Thus its supremum is uniformly bounded, and by Plancherel on the disjoint caps $\|z_\lambda\|_2^2\to\|b\|_2^2/2>0$. The complete smooth finite-energy initial field has bounded kinetic energy and admits a local classical unforced solution. Every high-wave LP shell is strictly subthreshold for large $\lambda$, while all other shells above a fixed multiple of $\lambda$ are zero. The actual selector is comparable to $\lambda$ by activation and support. Choose $L$ above the required comparison constants; the fixed high pass removes the low field and preserves the remote field, so $h(0)=z_\lambda$. The initial strict-high margin also persists on some short interval for each fixed $\lambda$ by classical Sobolev continuity; no uniform lifetime is asserted.

The positive stock normalized by the active bank satisfies

$$
\frac{\mathcal P_s(0)}{A_0}
=\frac{\lambda^3\mathcal E_s(0)}{\nu^2RK_0^\alpha}
\ge c_{s,L,b}\frac{\lambda}{\nu^2R}\longrightarrow\infty,
$$

because the high-tail energy has nonzero mass at order $K_h$, and $\alpha+2s=2$. Yet every high-shell pair product has Fourier support in the radius-two balls centered at zero and at $\pm2K_he_1$. None meets the observed annulus between $\lambda/4$ and $4\lambda$ for sufficiently large $\lambda$. The pressure projection and the divided-symbol heat resolvent do not enlarge that support. Therefore at every bank point and label, exactly,

$$
\boxed{F_h(0)=0,\qquad B_h(0)=0.}
$$

The global positive stock becomes arbitrarily large while the actual observed pair force and signed resolvent stock vanish. It is an energetically substantial but spectrally invisible reservoir. This is a snapshot separator for the *majorant*, not a large destructive-force or time-integrated counterexample, and not a counterexample to A2. It does not depend on quantitatively calibrating the smallness condition of L5-57.

### The next resource must be observation-sensitive

Exact cross-cut conservation and weighted complementary pricing are now available. But the stock needed by the coherence argument cannot be indiscriminate global high-tail energy. A successful positive ledger must distinguish pair correlations capable of reaching the observed band from energy that cannot contribute to it. It must also retain controlled renewal, be compatible with transport, and admit shared accounting across selected observations. Low-output projected tensors and localized pair-density majorants are natural candidates; positivity and nonlinear estimates must be proved, not inferred from the signed resolvent. The mixed pair renewal, near-active residual, exact inverse-square endpoint, threshold calibration, fixed-tail selection and episode packing remain open.

**Support:** exact fixed-cut and weighted weak-equation flux identities, critical aggregate weight comparison, and actual smooth activated-bank invisible-stock separator; [Protected L5-58](https://github.com/grandchallenge/MATHSOLVE/blob/de375853131a7b9c4b23294f15159b7ace9f8fde/work_packages/NS_CI_R014_A2_L5_58_C2_CROSS_SCALE_FLUX_LEDGER.md). No independent certification.


## 18. L5-59: positive observable heat-stock and cubic visibility

The L5-58 separator showed that a global energy stock can count waves that cannot contribute to the observed pair force. Here we replace it with a positive stock of the force profile itself. It has an exact heat-depletion law and finite nonlinear input at a fixed bank. But its zero set is not invariant under strict-high nonlinear evolution.

### The heat-future observable

Keep the fixed smooth remote high pass $H=1-S_{K_0}$, $h=Hu$, $v=u-h$, with $K_0$ sufficiently larger than $\lambda$. Keep the compensated annular bank $T(t)$ of L5-53. Introduce an auxiliary heat time $\sigma\ge0$, distinct from actual evolution time, and define

$$
G(t,\sigma)=-T(t)e^{-\nu\sigma\Delta}\mathbb P\nabla\cdot
[(e^{\nu\sigma\Delta}h(t))\otimes(e^{\nu\sigma\Delta}h(t))].
$$

The inverse heat is only a compact output multiplier. In the bank norm $X=C_0(\mathbb R^3\times\text{bank labels};\mathbb C^3)$, with compact label space, put

$$
F_h(t)=G(t,0),\qquad B_h(t)=\int_0^\infty G(t,\sigma)\,d\sigma,
\qquad \boxed{\mathcal S(t)=\int_0^\infty\|G(t,\sigma)\|_X\,d\sigma.}
$$

The signed $B_h$ is the L5-57 heat resolvent (the comparable-shell decomposition converges by the previous estimates). Thus $\|B_h\|_X\le\mathcal S$. Unlike a quadratic norm of the whole tail, $\mathcal S$ can vanish for nonzero $h$. In particular it vanishes for the spectrally invisible L5-58 fixture, since the heat multipliers preserve Fourier support. Uniform translations preserve the stock.

If $E=\sup_J\|u\|_2$, then Plancherel on the high support gives $\|e^{\nu\sigma\Delta}h\|_2\le E e^{-\nu\sigma K_0^2}$. Integration of the compact output symbol gives a kernel supremum bound $C\lambda^4e^{16\nu\sigma\lambda^2}$ uniformly over the compensated window. Hence

$$
\|G(t,\sigma)\|_X\le C\lambda^4E^2
e^{-\nu\sigma(2K_0^2-16\lambda^2)},\qquad
\mathcal S(t)\le C\lambda^4E^2/(\nu K_0^2).
$$

The improvement is spectral relevance, not a scale-uniform normalized energy bound.

### Depletion and nonlinear renewal

The actual fixed-tail equation is $h_t=\nu\Delta h+N$, where

$$
N=N_h+J_h,\quad N_h=-H\mathbb P\nabla\cdot(h\otimes h),\quad
J_h=-H\mathbb P\nabla\cdot(v\otimes v+v\otimes h+h\otimes v).
$$

Define the renewed force profile

$$
\begin{aligned}
\mathcal R(t,\sigma)=-T(t)e^{-\nu\sigma\Delta}\mathbb P\nabla\cdot
\big[ &(e^{\nu\sigma\Delta}N)\otimes(e^{\nu\sigma\Delta}h)\\
&+(e^{\nu\sigma\Delta}h)\otimes(e^{\nu\sigma\Delta}N)\big].
\end{aligned}
$$

Its pure and complementary parts use the two respective sources. The time derivative of the compensated bank equals $-\nu\Delta T$. Therefore the two input heat derivatives and the output compensation cancel between actual and auxiliary time, giving

$$
\boxed{(\partial_t-\partial_\sigma)G=\mathcal R.}
$$

For the weak justification, at each positive heat time the smoothed high-pass field has an absolutely continuous $L^2$ representative: the smoothed Laplacian and smoothed projected derivative of the actual $L^1$ stress are bounded in $L^2$ at fixed positive heat time. The time-integrated equation identifies endpoints by weak $L^2$ continuity. On compact positive heat-time strips the differentiated heat multipliers have uniform bounds, so the product rule holds in the bank norm by $L^2\times L^2$ multiplication into $L^1$ and the bounded output kernel. No strong time continuity of the full velocity is assumed.

At almost every actual time, Plancherel, the high support and the derivative heat estimate yield

$$
\|e^{\nu\sigma\Delta}N\|_2
\le C(\nu\sigma)^{-1/2}e^{-\nu\sigma K_0^2/2}\|u\|_4^2.
$$

The same bound holds for each split source, by uniform smooth-cutoff $L^4$ boundedness. Multiply by the other input heat bound and the compact output kernel bound. Integrating the resulting $\sigma^{-1/2}$ singularity against the high-frequency exponential gives

$$
\int_0^\infty\|\mathcal R(t,\sigma)\|_X\,d\sigma
\le \frac{C\lambda^4E}{\nu K_0}\|u(t)\|_4^2.
$$

Leray interpolation gives $\|u\|_4^2\le CE^{1/2}\|\nabla u\|_2^{3/2}$, integrable on a finite actual interval. This is a fixed-scale result, not a common scale-uniform budget.

For the scalar norm $g=\|G\|_X$, the reverse triangle inequality along the characteristics of $\partial_t-\partial_\sigma$ yields $(\partial_t-\partial_\sigma)g\le\|\mathcal R\|_X$. On compact positive heat-time strips $g$ is locally Lipschitz by the uniform smoothed derivative bounds; thus the inequality can be integrated on $[a,b]\times[\epsilon,M]$ with continuous boundary traces:

$$
\begin{aligned}
&\int_\epsilon^M[g(b,\sigma)-g(a,\sigma)]\,d\sigma+
\int_a^b g(t,\epsilon)\,dt\\
&\quad\le\int_a^b g(t,M)\,dt+
\int_a^b\int_\epsilon^M\|\mathcal R(t,\sigma)\|_X\,d\sigma\,dt.
\end{aligned}
$$

The upper boundary vanishes by uniform exponential decay. At each actual time the heat semigroup approximates $h(t)$ strongly in $L^2$ as $\epsilon\downarrow0$, and the output kernels converge uniformly; hence $G(t,\epsilon)\to F_h(t)$ in the bank norm. The energy majorant and integrable source estimate justify dominated convergence of every term. This proves the positive stock ledger at all endpoints:

$$
\boxed{
\mathcal S(b)+\int_a^b\|F_h(t)\|_X\,dt
\le\mathcal S(a)+\int_a^b\int_0^\infty\|\mathcal R(t,\sigma)\|_X\,d\sigma\,dt.
}
$$

For pure heat there is equality, since $G(b,\sigma)=G(a,\sigma+b-a)$. For actual evolution the nonlinear source is explicitly retained. Adjacent intervals telescope the same scalar stock without repeated initial credit, provided the bank and tail stay fixed. This is not yet a material commutator estimate for nonuniform coarse transport or a shared cross-bank ledger.

### Actual invisible triads generate visible pairs

The strict-high threshold alone does not control pure renewal by the present observable stock or its present force. Fix $K_0=L\lambda$ with large fixed $L$, $K=4K_0$, and $q=\lambda e_3$. Consider the three remote carrier wavevectors and transverse polarizations

$$
\begin{array}{ll}
k_1=(K,0,0), & a_1=(0,1,0),\\
k_2=(0,K,0), & a_2=(0,0,1),\\
k_3=(-K,-K,\lambda), & a_3=(1,-1,0).
\end{array}
$$

Every $k_i\cdot a_i=0$ and $k_1+k_2+k_3=q$. The six signed carriers have pair sums either zero or of magnitude comparable to $K$, outside the observation annulus. The only triples near $q$ are permutations of the three positive carriers: cancellation of the horizontal components requires equal net signed counts of each type, and three entries permit only one positive of each or one negative of each, giving $q$ or $-q$.

Compute the projected symbols on the positive unit-amplitude carriers, with conjugate negative carriers understood. Write $P_k=I-kk^{\mathsf T}/|k|^2$. The quadratic source at $k_i+k_j$ from both orderings has coefficient $-i n_{ij}$, where

$$
n_{ij}=P_{k_i+k_j}[(a_i\cdot k_j)a_j+(a_j\cdot k_i)a_i].
$$

The high pass is one at these pair sums. The cubic derivative of the force at $q$ from this source and the remaining carrier $a_r$ is

$$
C_{ij}=-P_q[(n_{ij}\cdot q)a_r+(a_r\cdot q)n_{ij}].
$$

Multiplication of the projector matrices gives

$$
\begin{aligned}
C_{12}&=(-K\lambda,K\lambda,0),\\
C_{13}&=(K\lambda,-2K\lambda^3/(K^2+\lambda^2),0),\\
C_{23}&=(0,K\lambda(K^2-\lambda^2)/(K^2+\lambda^2),0).
\end{aligned}
$$

Thus the actual pressure-projected cubic symbol is nonzero:

$$
\boxed{
C_{12}+C_{13}+C_{23}
=\frac{2K\lambda(K^2-\lambda^2)}{K^2+\lambda^2}\,e_2.
}
$$

The carrier calculation is not an infinite-energy solution. To obtain finite-energy real solenoidal Schwartz data $z$, put the same nonnegative even smooth Fourier bump of radius $\delta$ near each $\pm k_i$, with vector amplitude $\gamma P_\xi a_i$ and fixed sufficiently small $\gamma>0$. Choose $\delta$ sufficiently small relative to $\lambda$ and the nonzero symbol. By continuity the full symmetrized cubic symbol's second component stays positive near the three positive caps; all intermediate pair frequencies avoid zero and the high pass equals one there. Convolution of the three positive bumps is positive near the resultant. The bank label $r=1,n=e_3$ has positive multiplier near $q$, so the cubic renewal remains nonzero after observation. Negative triples near $-q$ cannot cancel that Fourier component. The pair products themselves still miss the whole bank, even after arbitrary heat evolution.

Add a real solenoidal Schwartz low packet with Fourier support in narrow caps near $\pm\lambda e_1$ and bank amplitude $A_0=\nu R_0\lambda$ at sufficiently large fixed $R_0$. By choosing $L$ sufficiently large and the high amplitudes sufficiently small, the actual initial selector is comparable to $\lambda$, the high pass removes the low packet and preserves $z$, and every high shell lies strictly below its threshold with a margin. Local classical existence and strong high Sobolev continuity preserve this margin on some positive interval, with no uniform lifespan asserted. The mixed cubic contributions at time zero cannot cancel the result near $q$: two high carriers and a low carrier can produce low output only if the high carriers cancel, leaving a frequency near $\pm\lambda e_1$, not $q$. One high and two low are remote, and the all-low source is removed by the high pass. Shrinking the cap widths keeps all these supports disjoint. The linear and explicit compensation derivatives preserve the initially invisible pair support.

Consequently the actual smooth solution satisfies

$$
\mathcal S(0)=0,\quad \|F_h(0)\|_X=0,\quad
\int_0^\infty\|\mathcal R_{\rm self}(0,\sigma)\|_X\,d\sigma>0.
$$

The last inequality follows from the nonzero cubic symbol at zero heat time and continuity in heat time. The actual force has a nonzero time derivative in the observed Fourier neighborhood of $q$, and hence the force and stock are positive in norm for sufficiently small positive times. Smooth continuity also gives a positive lower bound on the pure renewal integral near zero, while both the force and stock tend to zero. Thus no finite pointwise multiple of either current observable stock or current force alone bounds the pure renewal, even on actual fixed strict-high intervals. We do not assert that complementary renewal vanishes at other output frequencies, nor that the generated force produces an actual half-amplitude loss or repeats indefinitely.

The observation-sensitive pair stock is therefore not dynamically closed. Invisible correlations of order three can generate pair visibility. The next target is a positive stock of potential visibility, testing whether a finite higher-order hierarchy can control renewal with a uniform physical budget. Transport compatibility, cross-bank selection and mixed sources remain open.

**Support:** exact weak heat-future depletion ledger, fixed-scale renewal estimate and actual strict-high cubic visibility separator; [Protected L5-59](https://github.com/grandchallenge/MATHSOLVE/blob/406751c83ed1b0141f567be008faac0631580f48/work_packages/NS_CI_R014_A2_L5_59_C2_OBSERVABLE_CORRELATION_STOCK.md). No independent certification.


## 19. L5-60: quartic visibility beyond pairs and triads

The previous separator concerns a pair-only resource. Adding the pure cubic renewal profile is not sufficient either. The obstruction is geometric but must be checked against the full incompressible interaction symbol, not merely against the existence of a four-wave sum.

### The next source in the hierarchy

Keep the fixed high-pass field $h=Hu$, the compensated heat profile $G(t,\sigma;h)$ and the pure high-tail vector field $N(h)=-H\mathbb P\nabla\cdot(h\otimes h)$. At fixed actual and auxiliary times, take polynomial directional derivatives in $h$:

$$
\mathcal C=D_hG[N(h)],\qquad
\mathcal Q=D_h\mathcal C[N(h)].
$$

Here $\mathcal C$ is the pure cubic renewal of L5-59. If $G=\mathcal A(h,h)$ for a symmetric bilinear map $\mathcal A$, then

$$
\mathcal Q=2\mathcal A(N(h),N(h))+2\mathcal A(DN(h)[N(h)],h).
$$

Both contributions retain the full pressure projection and the fixed high pass at internal outputs. Define $\mathcal S_2=\mathcal S$ as before, and $\mathcal S_3=\int_0^\infty\|\mathcal C(t,\sigma;h(t))\|_{\rm bank}\,d\sigma$. These are finite continuous stocks on a local smooth solution interval, by high Sobolev continuity and the same exponential heat decay on the remote support. No general Leray quartic estimate is assumed.

### Four-wave support geometry and exact projection

In units of observed frequency one, choose a large positive $K$ and transverse polarizations

$$
\begin{array}{ll}
k_1=(K,0,0), & a_1=(0,1,0),\\
k_2=(0,K,0), & a_2=(0,0,1),\\
k_3=(2K,3K,0), & a_3=(3,-2,0),\\
k_4=(-3K,-4K,1), & a_4=(4,-3,0).
\end{array}
$$

Every polarization is perpendicular to its carrier, and the four carriers sum to $q=e_3$. A signed sum with net counts $n_i$ has horizontal components $K(n_1+2n_3-3n_4,n_2+3n_3-4n_4)$. With $\sum_i|n_i|\le4$, vanishing horizontal components force either all counts zero or all counts equal to $1$ or $-1$. This follows by substituting $n_1=3n_4-2n_3$ and $n_2=4n_4-3n_3$ into the bound on the sum of absolute values. Thus no pair or triple reaches the observed annulus: opposite pairs reach zero, and the other sums have horizontal magnitude at least $K$. Only permutations of the four positive carriers reach $q$ with four leaves. All proper nonempty subsets of those four carriers have remote outputs.

For a subset $S$, write $k_S=\sum_{i\in S}k_i$. Match Taylor coefficients of the quadratic projected convective symbol, with the ordered nonempty partitions $A\sqcup B=S$:

$$
v_{\{i\}}=a_i,\qquad
v_S=\frac{1}{|S|-1}P_{k_S}
\sum_{A\sqcup B=S}(v_A\cdot k_B)v_B,
\qquad P_k=I-kk^{\mathsf T}/|k|^2.
$$

The coefficient at order $|S|-1$ is $(-i)^{|S|-1}v_S$. At proper subsets the high-pass symbol is one. At the final output the observed force has the pressure projection but not a high-pass cutoff. Its second time derivative has the four-leaf coefficient $6i v_{\{1,2,3,4\}}$. Evaluation of the ordered recursion gives the strictly positive first component

$$
(v_{\{1,2,3,4\}})_1=
\frac{K^2(153504K^8+189392K^6+70782K^4+6817K^2+189)}
{6(2K^2+1)(13K^2+1)(18K^2+1)(20K^2+1)}.
$$

The protected argument includes a standalone exact SymPy replay, evaluated in the authoring runtime, with the rational value at $K=64$. This is a symbolic coefficient calculation, not a numerical simulation of an infinite-energy wave solution.

### Transfer to the actual whole-space dynamics

Multiply the carrier wavevectors by the observed frequency $\lambda$; the coefficient of the second force derivative scales by $\lambda^3$. Replace each signed carrier with a narrow smooth nonnegative even Fourier bump multiplied by the transverse projector and a sufficiently small positive amplitude. This gives real solenoidal Schwartz high data $z$. The support gaps remain exact after shrinking the bumps. Near the output $\lambda e_3$, the imaginary first component of the symmetrized quartic symbol stays positive by continuity, and convolution of the four bumps is positive near the resultant. The bank label with direction $e_3$ sees it. No other signed quadruple can cancel that component.

Add a real solenoidal low packet near $\pm\lambda e_1$, normalized to bank amplitude $A_0=\nu R\lambda$ with $R$ sufficiently large. Choose $K_0=L\lambda$ above the fixed selector comparison constants and the high carriers sufficiently remote relative to $K_0$. The high pass removes the low packet and preserves $z$. Small high amplitudes put every high shell strictly below its threshold; classical high Sobolev continuity preserves these margins on some positive interval. The total initial field is smooth and finite-energy and has a local classical unforced solution.

Initially, for every auxiliary heat time,

$$
G(0,\sigma)=\mathcal C(0,\sigma)=0,\qquad
\mathcal S_2(0)=\mathcal S_3(0)=0,
$$

yet

$$
\int_0^\infty\|\mathcal Q(0,\sigma)\|_{\rm bank}\,d\sigma>0.
$$

The last inequality follows from the nonzero quartic coefficient at zero auxiliary time and continuity. The pure quartic renewal therefore cannot be bounded by a finite multiple of these two current observable stocks alone, even for arbitrarily small strictly subthreshold high amplitudes. Smooth continuity extends the obstruction to a sufficiently short positive-time interval.

In actual evolution, the fixed Fourier subprojection of the force near $\lambda e_3$ has zero constant and linear Taylor coefficients. Terms with at most three high leaves either have a large horizontal sum or have zero net high counts; the low packet along $e_1$ cannot turn those sums into $\lambda e_3$. Shrinking the caps preserves these exclusions. Thus mixed four-leaf terms cannot cancel the pure high quartic coefficient near the designated output. Linear heat and compensation terms have too few leaves to reach it at second order. The actual projected force has a nonzero quadratic Taylor coefficient and the pair stock becomes positive. The whole force need not have zero first derivative at other outputs.

This is a specific failure of pair-plus-pure-cubic observable closure, not a proof against every degree-three resource that might retain correlations at intermediate frequencies, and not a proof that no finite-order closure exists. It is not a half-crossing or repeated regeneration trajectory.

### Structural direction

Rather than accumulate indefinitely many individual carrier examples, seek a convergent nonlinear-future observation functional or a generating-function hierarchy under a quantified smallness condition. The decisive test is a scale-uniform estimate on its stock and nonlinear input without counting invisible energy as in L5-58. Strict-high amplitude by itself is not assumed to imply contraction of that future evolution. Transport, mixed replenishment, selection, packing and the restricted A2 theorem remain open.

**Support:** exact ordered binary-tree calculation and local smooth whole-space visibility separator; [Protected L5-60](https://github.com/grandchallenge/MATHSOLVE/blob/d959a388be6da88c44851a1c24e88313cac0c087/work_packages/NS_CI_R014_A2_L5_60_C2_QUARTIC_VISIBILITY.md). No independent certification.


## 20. L5-61: a convergent nonlinear future stock

The cubic and quartic separators do not require indefinite enumeration of higher-order correlations. A single positive stock can include the entire autonomous nonlinear future, under an explicit collective smallness hypothesis. The hypothesis is stronger than the individual strict-high shell bounds.

### Autonomous high-tail flow

Keep the fixed smooth high pass $H=1-S_{K_0}$ with symbol between zero and one, supported above $K_0\ge8\lambda$, and the fixed compensated observation bank $T(t)$. For a Fourier integrable field use the norms

$$
X^r(f)=\int_{\mathbb R^3}|\xi|^r|\widehat f(\xi)|\,d\xi,\qquad r=-1,0,1.
$$

The $X^{-1}$ norm is invariant under the Navier–Stokes spatial-amplitude scaling. Consider the auxiliary autonomous equation on real solenoidal high-supported fields,

$$
\partial_\sigma z=\nu\Delta z-H\mathbb P\nabla\cdot(z\otimes z),
\qquad z(0)=h.
$$

Denote its solution by $\Phi_\sigma(h)$. This is the isolated projected tail, not the full physical unforced equation. The high support is invariant because $H$ removes the low outputs of the nonlinear term. No orthogonality of the smooth $H$ is needed.

Put $a=\nu K_0^2/4$ and use the weighted mild-solution norm

$$
Y(z)=\sup_{\sigma\ge0}e^{a\sigma}X^{-1}(z(\sigma))
+\nu\int_0^\infty e^{a\sigma}X^1(z(\sigma))\,d\sigma.
$$

Since $\nu|\xi|^2-a\ge3\nu|\xi|^2/4$ on the high support, direct Fourier integration and Fubini give the linear heat and forced heat estimates

$$
Y(e^{\nu\sigma\Delta}f)\le C X^{-1}(f),\qquad
Y\left(\int_0^\sigma e^{\nu(\sigma-r)\Delta}g(r)\,dr\right)
\le C\int_0^\infty e^{ar}X^{-1}(g(r))\,dr.
$$

For the bilinear source the derivative cancels the negative frequency weight,

$$
X^{-1}(H\mathbb P\nabla\cdot(z\otimes w))
\le C X^0(z)X^0(w).
$$

Fourier Cauchy–Schwarz yields $X^0(z)^2\le X^{-1}(z)X^1(z)$, so $\int e^{2a\sigma}X^0(z)^2\,d\sigma\le Y(z)^2/\nu$. Consequently the nonlinear Duhamel map has bilinear norm at most $C/\nu$ in $Y$. Picard contraction for $X^{-1}(h)\le\epsilon_*\nu$, with a fixed sufficiently small $\epsilon_*>0$, proves

$$
Y(\Phi(h))\le C X^{-1}(h),\qquad
Y(\Phi(h)-\Phi(g))\le C X^{-1}(h-g).
$$

All constants are independent of the remote cutoff and observation scale. The Fourier scalar absolute-value inequality also gives

$$
X^{-1}(z(b))+\nu\int_a^b X^1(z)\,dt
\le X^{-1}(z(a))+C\int_a^b X^{-1}(z)X^1(z)\,dt.
$$

Reducing $\epsilon_*$ if needed, the nonlinear term absorbs into half the viscosity. The initial-data ball is invariant; time translation and uniqueness give the semigroup law. If the datum is finite-energy, the heat energy estimate on Picard iterates also bounds their $L^\infty_tL^2_x$ and $L^2_t\dot H^1_x$ norms using the small $L^2_tX^0$ norm. The limit is finite-energy, without assuming a kinetic energy identity for the smooth projected auxiliary equation.

### The nonlinear future observable

Define

$$
\mathcal S_{\rm NL}(t,h)=\int_0^\infty
\left\|-T(t)e^{-\nu\sigma\Delta}\mathbb P\nabla\cdot
(\Phi_\sigma(h)\otimes\Phi_\sigma(h))\right\|_{\rm bank}\,d\sigma.
$$

The apparent inverse heat evolution acts only inside the compact output multiplier. Its differentiated symbol has magnitude at most $C\lambda e^{16\nu\lambda^2\sigma}$, and $2a\ge16\nu\lambda^2$. The preceding weighted $X^0$ estimate proves

$$
\boxed{\mathcal S_{\rm NL}(t,h)\le C\lambda X^{-1}(h)^2/\nu.}
$$

For initial observation amplitude $A_0=\nu\lambda R$, the relative stock therefore satisfies

$$
\boxed{\frac{\mathcal S_{\rm NL}(t,h)}{A_0}
\le\frac C R\left(\frac{X^{-1}(h)}{\nu}\right)^2.}
$$

This is uniform in scale on the collective small-data ball. It counts potential interference, not just present pair visibility. The narrow-cap cubic and quartic examples of L5-59/60 belong to the small ball when their high amplitudes are sufficiently reduced, and their nonzero projected coefficients generate a nonzero auxiliary future force. The entire nonlinear future is included without an asserted convergence of a formal Taylor series. The difference estimate on the two nonlinear flows gives the local Lipschitz bound

$$
|\mathcal S_{\rm NL}(t,h)-\mathcal S_{\rm NL}(t,g)|
\le\frac{C\lambda}{\nu}(X^{-1}(h)+X^{-1}(g))X^{-1}(h-g).
$$

Spatial translation commutes with the autonomous equation and preserves the bank supremum. Nonuniform deformation is not controlled by this argument.

### Exact expenditure and the actual complementary source

Write $F(t,h)=-T(t)\mathbb P\nabla\cdot(h\otimes h)$. By the semigroup law and the compensation identity $T(t+d)=T(t)e^{-\nu d\Delta}$ on its fixed output,

$$
\boxed{\mathcal S_{\rm NL}(t+d,\Phi_d(h))
+\int_0^d\|F(t+r,\Phi_r(h))\|_{\rm bank}\,dr
=\mathcal S_{\rm NL}(t,h).}
$$

The proof is the substitution of auxiliary time $\sigma+d$ in the terminal stock integral. Pure nonlinear renewal is now included in the flow whose observable is being expended; it requires no separate cubic or quartic allowance.

For an actual sufficiently smooth finite-energy solution on a compact interval $I$ in the observation window, let $h=Hu$, $v=u-h$, and retain the actual complementary source

$$
J_h=-H\mathbb P\nabla\cdot(v\otimes v+v\otimes h+h\otimes v).
$$

Assume $\sup_I X^{-1}(h)\le\epsilon\nu$ with $\epsilon\le\epsilon_*$ sufficiently small, continuous $X^{-1}$ and $X^0$ representatives, and integrable $X^{-1}(J_h)$. Uniform sufficiently high Sobolev bounds on a compact classical interval ensure these regularity conditions. Compare the actual tail on a short segment starting at $s$ with $\Phi_r(h(s))$. Their mild difference $e$ has zero initial value and the complementary source $J_h$. The unweighted Duhamel norm estimate gives

$$
Y_0(e)\le C\int_{\rm segment}X^{-1}(J_h)\,dt
+C\nu^{-1/2}(\|h\|_{L^2X^0}+\|\Phi\|_{L^2X^0})Y_0(e),
$$

where $Y_0$ is the unweighted supremum $X^{-1}$ plus $\nu$ times the integrated $X^1$. The second term absorbs for sufficiently short segments and sufficiently small collective radius. Thus $Y_0(e)\le C\int_{\rm segment}X^{-1}(J_h)\,dt$ and the difference's $L^2X^0$ norm is at most $\nu^{-1/2}Y_0(e)$. The Lipschitz estimate bounds the endpoint stock discrepancy by $C\epsilon\lambda\int_{\rm segment}X^{-1}(J_h)\,dt$. The integrated force discrepancy is bounded by

$$
C\lambda\nu^{-1/2}(\|h\|_{L^2X^0}+\|\Phi\|_{L^2X^0})
\int_{\rm segment}X^{-1}(J_h)\,dt.
$$

The coefficient in parentheses tends uniformly to zero as the segment length tends to zero. For the actual field this follows from absolute continuity of the time integral. For the reference flow, the initial states $h(s)$ form a compact set in $X^{-1}$ and their images in $L^2X^0$ are compact by the Lipschitz solution map. A finite-net argument gives uniform absolute continuity on short intervals. Summing the exact autonomous expenditure identities, applying these errors and taking a vanishing mesh proves

$$
\boxed{\mathcal S_{\rm NL}(b,h(b))+
\int_a^b\|F(t,h(t))\|_{\rm bank}\,dt
\le\mathcal S_{\rm NL}(a,h(a))+
C\epsilon\lambda\int_a^b X^{-1}(J_h(t))\,dt.}
$$

No differentiability of the norm integral is assumed. In relative units the source coefficient is $C\epsilon/(\nu R)$. The source includes complementary transport and has not been bounded by common A2/Leray densities. The argument holds on the stated smooth intervals, not arbitrary Leray intervals. It does not telescope across changing cutoffs or banks.

### Individual shell bounds are not collective smallness

Take a real nonzero solenoidal Schwartz profile $f$ with Fourier support in a compact annulus and well-separated dyadic scales $K_i=K_*2^{mi}$, with fixed sufficiently large $m$. Set

$$
h_N(x)=\delta\nu\sum_{i=1}^N K_i f(K_i x).
$$

Each LP shell meets at most one support. For sufficiently small fixed $\delta>0$, every shell is strictly subthreshold with a uniform margin. The Fourier supports are disjoint, so

$$
\|h_N\|_2^2=\delta^2\nu^2\|f\|_2^2\sum_{i=1}^N K_i^{-1}
\le C\delta^2\nu^2/K_*,
\qquad
X^{-1}(h_N)=N\delta\nu X^{-1}(f).
$$

The first is uniformly bounded; the second grows without bound. Adding the usual activated low packet and choosing $K_*$ sufficiently remote gives actual smooth finite-energy initial data with selector comparable to the fixed observed frequency, independently of $N$. Strict margins persist locally for each finite datum. Thus per-shell strict-high smallness and bounded kinetic energy do not imply the collective small ball, even at an activated bank. No failure of a large-data auxiliary flow is proved, and no divergence along a single trajectory is asserted.

The next task is a collective condition supported by actual selected dynamics, or a more local correlation-sensitive contraction that avoids adding every separated shell's critical norm. Complementary replenishment modulo transport, changing-bank stock and episode packing remain open.

**Support:** conditional nonlinear future flow, normalized stock and actual forced ledger, and strict-high collective-smallness separator; [Protected L5-61](https://github.com/grandchallenge/MATHSOLVE/blob/2e225642dbdaac279cf50e5bbfdedb345b4c8051/work_packages/NS_CI_R014_A2_L5_61_C2_NONLINEAR_FUTURE_STOCK.md). No independent certification.


## 21. L5-62: coherent accumulation across separated shells

The critical Fourier norm used for the nonlinear future in L5-61 is not simply an excessively cautious way to add unrelated shells. Separated input pairs can all contribute to the same observed output with aligned phases. The heat-future observable measures their quadratic accumulation, and the same construction tests the quadratic response of the nonlinear future.

### The square-sum bound

Keep the remote high-pass field $h=Hu$ with $K_0\ge C\lambda$, and write $h_p=\Delta_p h$. Set

$$
b_p=\frac{\|h_p\|_\infty}{\nu\lambda_p},\qquad b=\sup_p b_p.
$$

Let $\mathcal S_{\rm heat}$ denote the heat-only observable stock of L5-59. Only comparable ordered input pairs $p,j$ can reach the observed annulus. If their scale is $K$, the integrated heat kernel bound of L5-55 is $C\lambda/(\nu K^2)$ times the two supremum norms. Finite neighbor count and $2b_pb_j\le b_p^2+b_j^2$ yield

$$
\boxed{\mathcal S_{\rm heat}(t,h)\le C\nu\lambda\sum_p b_p^2.}
$$

The alternative integrated $L^2\times L^2$ estimate for the same pair is $C\lambda^4\|h_p\|_2\|h_j\|_2/(\nu K^2)$. Taking the smaller bound for each pair, with $E=\|h\|_2$ and $b>0$, gives

$$
\frac{\mathcal S_{\rm heat}(t,h)}{\nu\lambda}
\le C\sum_{\lambda_p\ge cK_0}
\min\left(b^2,\frac{\lambda^3E^2}{\nu^2\lambda_p^2}\right)
\le Cb^2\left[1+\log_+\left(\frac{\lambda^3 E^2}{\nu^2b^2K_0^2}\right)\right].
$$

Here the final geometric split is at frequency of order $\lambda^{3/2}E/(\nu b)$; for $b=0$ the stock vanishes. The $L^2$ bound also supplies convergence of the infinite pair sum in the integrated bank norm. These bounds are for the heat future only.

### Actual coherent initial data

For a target frequency $\rho$, put $q=\rho e_2$, take separated dyadic scales $K_i=M^i\rho$ with fixed large power-of-two $M$, and choose carriers

$$
k_i=K_i e_1,\qquad \ell_i=-K_i e_1+q.
$$

Their transverse polarizations are $e_2$ and $e_3$. Let $\phi_\rho$ be an even nonnegative smooth Fourier bump of integral one supported in a ball of radius $\eta\rho$, for small fixed $\eta$. At the four signed carriers $\pm k_i,\pm\ell_i$ define the packet by

$$
\widehat h_i(\xi)=\gamma\nu K_i P_\xi
\left[e_2(\phi_\rho(\xi-k_i)+\phi_\rho(\xi+k_i))
+e_3(\phi_\rho(\xi-\ell_i)+\phi_\rho(\xi+\ell_i))\right].
$$

The real field $h_N=\sum_{i=1}^N h_i$ is solenoidal, smooth and finite-energy. Each LP shell meets at most one packet. Disjoint Fourier supports and rescaled bump norms give

$$
b\le C\gamma,\qquad
\|h_N\|_2^2\le C\gamma^2\nu^2 M^{2N}/\rho.
$$

For fixed sufficiently small $\gamma$, every shell lies below the strict-high threshold. Choosing $\rho$ of order $M^{2N}$ keeps the total energy bounded uniformly.

Only the pair $k_i,\ell_i$ from the same scale, with its two tensor orderings, reaches a small cap about $q$. Distinct-scale sums are remote. The projected derivative coefficient at the central frequencies is

$$
-iP_q[(e_2\cdot q)e_3+(e_3\cdot q)e_2]=-i\rho e_3.
$$

In the narrow caps the real projected coefficient in the $e_3$ direction remains bounded below by $c\rho$. The error in input polarizations is of order $\eta\rho/K_i$; the output projector varies by order $\eta$. The nonnegative bumps and heat multipliers preserve the sign. Evaluating the imaginary component of the complex positive-cap observation at the origin therefore gives, for $w(s)=e^{\nu s\Delta}h_N$ and a smooth cap multiplier $L_q$ equal to one on the pair-sum cap,

$$
\|L_q[-\mathbb P\nabla\cdot(w(s)\otimes w(s))]\|_\infty
\ge c\rho\sum_{i=1}^N(\gamma\nu K_i)^2e^{-C\nu K_i^2s}.
$$

The physical velocity remains real; the complex readout excludes the conjugate negative output.

For the observed bank set $\rho=\lambda$, $K_0=L\lambda$, and take $M$ sufficiently large compared with fixed remote factor $L$. The bank label with direction $e_2$ and radial parameter one has uniformly positive symbol on the pair-sum cap. The compensated inverse heat also has positive symbol there. Integrating the above sign-coherent estimate over the observation window of length $1/(\nu\lambda^2)$ yields

$$
\boxed{\mathcal S_{\rm heat}(t_0,h_N)\ge c\gamma^2\nu\lambda N.}
$$

Each pair supplies a contribution of order $\gamma^2\nu\lambda$ on its own viscous time. Adding the usual separate low packet with bank amplitude $A_0=\nu R\lambda$ activates the bank, leaves the high pass unchanged, and gives actual smooth initial data with bounded total energy and selector comparable to $\lambda$, independently of $N$. The strict-high margins persist on some short classical interval for each finite datum. No uniform lifespan is asserted.

Thus $\mathcal S_{\rm heat}/A_0\ge c\gamma^2N/R$, unbounded as the number of packets grows. With $\lambda$ of order $M^{2N}$ this realizes the logarithmic scale order of the preceding energy/threshold upper estimate. Unlike L5-58's invisible reservoir, the contributions here really reach the observer. This is a hypothetical heat-future stock from actual initial data, not an integrated force bound along the full nonlinear solution.

### The internal high-pass Picard obstruction

Use the same construction with target $\rho=4K_0$, now within the region where $H=1$. For $s_*=(\nu\rho^2)^{-1}$ the quadratic Duhamel coefficient of the auxiliary flow is

$$
Z_2(s_*)=-\int_0^{s_*}e^{\nu(s_*-s)\Delta}H\mathbb P\nabla\cdot(w(s)\otimes w(s))\,ds.
$$

The final output heat factor is bounded below on the cap by a positive constant. Hence $\|L_q Z_2(s_*)\|_\infty\ge c\gamma^2\nu\rho N$. For the critical shell norm $B(f)=\sup_p\lambda_p^{-1}\|\Delta_p f\|_\infty$, the cap kernel has uniformly bounded $L^1$ norm and meets only finitely many shells of scale $\rho$, so $\|L_q f\|_\infty\le C\rho B(f)$. In particular,

$$
B(h_N)\le C\gamma\nu,\qquad
B(Z_2(s_*))\ge c\gamma^2\nu N.
$$

A uniform quadratic estimate of the second Picard coefficient by $CB(h)^2/\nu$ is impossible. This excludes a bilinear fixed-point estimate in a solution norm controlled only by that maximum-shell initial norm and controlling the same shell norm during evolution. It does not establish nonlinear norm inflation, since higher-order Duhamel terms have not been bounded at fixed amplitude.

### The quadratic response of the nonlinear future stock

For a fixed finite datum from the external-bank construction, scale its high amplitude by $\alpha>0$ and let $\alpha$ tend to zero. The L5-61 collective small ball then applies. Writing $z_\alpha=\Phi(\alpha h_N)$ and $w=e^{\nu\sigma\Delta}h_N$, the weighted mild estimate gives

$$
Y(z_\alpha)\le C\alpha X^{-1}(h_N),\qquad
Y(z_\alpha-\alpha w)\le C\alpha^2X^{-1}(h_N)^2/\nu.
$$

The weighted $L^2X^0$ product estimate bounds the integrated difference of the compensated force profiles by $C\lambda\alpha^3 X^{-1}(h_N)^3/\nu^2$. The reverse triangle inequality proves

$$
\lim_{\alpha\downarrow0}\alpha^{-2}\mathcal S_{\rm NL}(t_0,\alpha h_N)
=\mathcal S_{\rm heat}(t_0,h_N).
$$

The limit is taken for fixed $N$, before increasing $N$; no uniform remainder is assumed. The coherent lower bound therefore excludes a universal estimate $\mathcal S_{\rm NL}(t_0,h)\le C\lambda B(h)^2/\nu$, even within the collective small ball. This does not exclude an allowance depending on the fixed campaign threshold rather than on the actual maximum shell amplitude, nor does it prove large nonlinear future stock at fixed $\gamma$.

The next task is to determine whether actual nonlinear evolution preserves or compensates the aligned quadratic contributions over their successive viscous times, with a uniform physical budget. Complementary replenishment, transport, selected-bank stock conservation and packing remain open.

**Support:** square-sum and energy/threshold heat-stock estimates; coherent finite-energy activated data, internal quadratic Picard obstruction and nonlinear stock small-amplitude limit; [Protected L5-62](https://github.com/grandchallenge/MATHSOLVE/blob/2330a690bc0fcc90e49df0cfb3257ebe1f21187b/work_packages/NS_CI_R014_A2_L5_62_C2_COHERENT_SHELL_ACCUMULATION.md). No independent certification.


## 22. L5-63: actual nonlinear coherent half-crossing

The preceding quadratic obstruction does not decide whether full nonlinear evolution reorganizes the aligned pairs before their stored interference is spent. In a controlled triangular shear regime the answer is negative: the accumulated destructive contribution survives. A parameterized whole-space realization then gives genuine finite-energy smooth Navier–Stokes solutions, not periodic infinite-energy examples.

### Exact nonlinear dynamics

Normalize viscosity and observed frequency to one for the construction. Fix a small $\gamma>0$, separated dyadic carriers $K_i=K_1M^{i-1}$, and $T=K_1^{-2}$. Put

$$
L(t)=\frac{\gamma^2}{2}\sum_{i=1}^{N}(1-e^{-2K_i^2t}),
\qquad R=L(T)\asymp\gamma^2N.
$$

The value $R$ is independent of $K_1$. Choose $N$ sufficiently large for activation and then keep $N,\gamma,M,R$ fixed while increasing $K_1$. For $a\in[0,1]$, use fast periodic fields $w^a=(0,U^a,W^a)$, where

$$
\begin{aligned}
U^a(t,x_1)&=2a\gamma\sum_iK_i e^{-K_i^2t}\cos(K_ix_1),\\
W^a(t,x_1,x_2)&=2\Re(e^{ix_2}V^a(t,x_1)),\\
V^a(0,x_1)&=a(iR+\gamma\sum_iK_i e^{-iK_ix_1}).
\end{aligned}
$$

This is an exact triangular Navier–Stokes family, with zero pressure gradient:

$$
\partial_t V^a=(\partial_1^2-1)V^a-iU^aV^a.
$$

Let $\|\cdot\|_A$ be the sum of absolute fast Fourier coefficients, $V_{\rm lin}^a=e^{t(\partial_1^2-1)}V^a(0)$, and $E^a=V^a-V_{\rm lin}^a$. Heat contraction and Duhamel give

$$
\int_0^T\|U^a\|_A\,dt\le C\gamma/K_1,\qquad
\int_0^T\|U^a\|_A\|V_{\rm lin}^a\|_A\,dt
\le C(R\gamma/K_1+\gamma^2 N).
$$

The second estimate follows by summing $K_iK_j/(K_i^2+K_j^2)\le M^{-|i-j|}$. Gronwall gives $\sup_{a,t}\|E^a\|_A\le CR$. The compensated zero horizontal coefficient of the second shear obeys the exact identity

$$
e^tV_0^a(t)=i(aR-a^2L(t))+r^a(t),
\qquad
r^a(t)=-i\int_0^t e^s(U^aE^a)_0\,ds,
\qquad
|r^a(t)|\le CR\gamma/K_1.
$$

All higher-order interactions are included in $E^a$; the bound is not a Picard truncation. Choosing $K_1$ large enough makes the error at most $R/16$. At $T$ the maximum over the whole amplitude parameter range is at most $5R/16$, since $\max_{a\in[0,1]}a(1-a)=1/4$. Only the pair of fast modes $\pm e_2$ lies in the observation bank: the other horizontal indices are nonzero multiples of $K_1$.

### Whole-space realization and uniform observation

Choose real Schwartz $b$ with compact Fourier support, $0\le b\le1$, $b(0)=1$, and define the two-coordinate family $w(t,x,y)=w^{b(y)}(t,x)$. Set $w_e(t,x)=w(t,x,ex)$ and $u_e^{\rm app}=\mathbb P w_e$. For each fixed carrier family, $w$ is smooth, fast-periodic and slow-Schwartz, uniformly on the compact time interval; it vanishes for amplitude parameter zero. Smooth parameter dependence follows by differentiating the prescribed-shear equation. Every fast carrier $m$ is nonzero. In the weighted Wiener norms $\|f\|_{W^j}=\int(1+|\xi|)^j|\widehat f(\xi)|\,d\xi$, lifting a fast Fourier coefficient $w_m(t,y)$ uses $\xi=m+e\eta$. Its moment sums

$$
\sum_m\int(1+|m|+|\eta|)^j|\widehat w_m(t,\eta)|\,d\eta
$$

are finite uniformly in time, including any fixed finite number of derivatives. Fast solenoidality and the projector difference bound $C\min(1,e|\eta|/|m|)$ give $\|u_e^{\rm app}-w_e\|_{W^j}\le C_j e$. The chain rule replaces fast derivatives by fast plus $e$ times slow derivatives. Since the fast family solves the exact nonlinear equation at each slow point, the projected lifted equation has residual

$$
\partial_t u_e^{\rm app}-\Delta u_e^{\rm app}
+\mathbb P\nabla\cdot(u_e^{\rm app}\otimes u_e^{\rm app})=f_e,
\qquad
\sup_t\|f_e\|_{W^j}\le C_je.
$$

This includes the slow divergence correction and the replacement of the lifted field by its solenoidal projection. The constants here may depend on the fixed carrier family. Simply cutting off a single periodic solution would not give this residual because its convection is quadratic in amplitude.

Take exact unforced whole-space data $u_e(0)=u_e^{\rm app}(0)$, in every Sobolev space. Subtract the mild equations on short segments of length $d$. If $D$ is the supremum of the Wiener difference on a segment starting at $s$, and $M_0$ bounds the approximate velocity in Wiener norm, the projected derivative heat kernel yields

$$
D\le\|u_e(s)-u_e^{\rm app}(s)\|_{W^0}+Ced
+C\sqrt d(2M_0+D)D.
$$

Choose $d$ small with the last coefficient absorbable when $D\le1$, and iterate finitely many segments. This gives $\sup_{[0,T]}\|u_e-u_e^{\rm app}\|_{W^0}\le Ce$ for sufficiently small $e$. Classical existence through $T$ follows by the same mild argument in high Sobolev norms, using the Fourier product bound in terms of Wiener and Sobolev norms and the uniform Wiener control. No uniform Sobolev norm or energy as $e\to0$ is assumed.

Each smooth compact bank symbol, including its projected derivative, differs at $m+e\eta$ and $m$ by at most $Ce|\eta|$. The lifted moment sums therefore pass the compensated response and force to the exact whole-space solution uniformly over time, space and bank labels. The cap function cannot see both conjugate modes simultaneously. If $C_B>0$ is the maximum bank multiplier at $e_2$ at time zero, the exact envelope $A_e$ satisfies

$$
|A_e(0)-C_BR|\le Ce,\qquad A_e(T)\le 5C_BR/16+Ce.
$$

Take $e$ sufficiently small for an activated initial bank and $A_e(T)<A_e(0)/2$. Continuity gives an actual first half-crossing $t_e\le T$ of the full optimized envelope. This is not cancellation of one scalar component at one observation point.

### Remote strict-high forcing and small common charges

The linear lifted carriers occupy disjoint LP neighborhoods with shell supremum at most $C\gamma\lambda_p$ at high indices. The nonlinear remainder has pointwise norm at most $CR$ by the full Fourier coefficient estimate, and the whole-space correction is at most $Ce$. Uniform LP kernel bounds thus give, for high shells,

$$
\|\Delta_pu_e(t)\|_\infty\le C\gamma\lambda_p+C(R+1).
$$

Choose $\gamma$ small relative to the campaign threshold and $B_0$ large relative to $(R+1)/c_0$. Every shell above $B_0$ is strictly subthreshold throughout the interval; the selector satisfies $\Lambda_e\le CB_0$, independently of $K_1$ and sufficiently small $e$. Choose a fixed remote high pass $H$ at $L\gg B_0$ and then $K_1>4L$. On the fast family it keeps every nonzero horizontal carrier and removes the zero horizontal second-shear modes. The full fast bank force equals the pure remote pair force: the low second-shear mode cannot advect, and its product with the first shear cannot reach the bank. The same lifting estimates, now applied to the smooth high pass and the tensor products, give $\sup\|F_e-F_{Hu_e}\|_{\rm bank}\le Ce$. Hence the exact radial maximum identity supplies an integrated destructive pure-high contribution of at least $A_e(0)/2-CeT$ before the crossing.

For a sequence $K_1\to\infty$, first choose $e$ sufficiently small for these estimates and a vanishing relative error, then choose a dyadic physical scale $\lambda$ arbitrarily large. Restore the original viscosity by the exact Navier–Stokes scaling

$$
u_{\rm phys}(t,x)=\nu\lambda\,u_e(\nu\lambda^2t,\lambda x).
$$

The compensated bank amplitude rescales by $\nu\lambda$. The selector satisfies $\Lambda_{\rm phys}\le CB_0\lambda$, and the physical crossing time is $t_*=t_e/(\nu\lambda^2)\le 1/(\nu\lambda^2K_1^2)$. Thus

$$
\int_0^{t_*}\Lambda_{\rm phys}^2\,dt\le CB_0^2/(\nu K_1^2)\longrightarrow0.
$$

Each normalized initial energy $E_e^2=\|u_e(0)\|_2^2$ is finite. Smooth energy equality gives

$$
\|u_{\rm phys}(0)\|_2^2=\nu^2E_e^2/\lambda,\qquad
\int_0^{t_*}\nu\|\nabla u_{\rm phys}\|_2^2\,dt\le\nu^2E_e^2/(2\lambda).
$$

Choose $\lambda$ large enough after the other parameters so both vanish along the family. Cauchy–Schwarz gives vanishing mixed selector-dissipation charge as well. Nevertheless the relative integrated destructive remote force is at least $1/2-o(1)$, with fixed activated normalized initial amplitude. No uniform lifetime across the family or full-window A2 estimate is invoked.

This blocks a stock-free common-budget charge per half-crossing in the actual equation. It does not block an estimate that pays for the prepared initial coherent stock, and does not give repeated crossings within one solution or disprove A2. The next question is whether a depleted reservoir of coherent interference can be rebuilt repeatedly in actual evolution, and what physical resource replenishment consumes.

**Support:** exact nonlinear triangular evolution, controlled finite-energy whole-space realization, optimized strict-high half-crossing with vanishing common charges; [Protected L5-63](https://github.com/grandchallenge/MATHSOLVE/blob/b79bc605e312c0680eb3c9971839aae66e40b8d3/work_packages/NS_CI_R014_A2_L5_63_C2_ACTUAL_COHERENT_HALF_CROSSING.md). No independent certification.


## 23. L5-64: trajectory-conditioned replenishment and physical memory loss

The previous construction spends a prepared coherent reservoir. We now work inside one actual solution and distinguish reorganization of that reservoir from additional input. No new initial-data example is needed.

### Exact high-tail propagation along the actual velocity

On a fixed compact classical interval $[a,B]$ of the compensated bank, use the sharp orthogonal Fourier cut $P=P_{\le K}$, $Q=1-P$, with $K$ sufficiently remote from $\lambda$. Write $\ell=Pu$, $h=Qu$. The exact tail equation is

$$
\partial_t h=\nu\Delta h-Q\mathbb P[(u\cdot\nabla)h]+J,\qquad
J=-Q\mathbb P[(u\cdot\nabla)\ell].
$$

Here $u$ is the full actual advector. The homogeneous evolution operator $U(t,s)$ on the solenoidal high-frequency $L^2$ space is well defined on a classical interval by the linear heat mild equation. Bounded advector and the projected derivative heat estimate give local contraction, continuation on a finite partition and uniqueness; smooth data permit the energy test, then density extends the result to arbitrary $L^2$ high data. Orthogonality of the projections and divergence freedom remove the transport term from the energy identity. The spectral gap proves

$$
\|U(t,s)f\|_2\le e^{-\nu K^2(t-s)}\|f\|_2,\qquad
h(t)=U(t,a)h(a)+\int_a^tU(t,s)J(s)\,ds.
$$

The first term retains every reorganization of the inherited high field along this actual advector; the second records subsequent low-to-high transported input. There is no collective smallness hypothesis. The cut is deliberately sharp for orthogonality. No uniform sharp-ball $L^\infty$ multiplier bound or equivalence to the previous smooth tail force is asserted.

### Observable source pricing along one trajectory

Define the bilinear bank observation $O_t(f,g)=-T(t)\mathbb P\nabla\cdot(f\otimes g)$ and $F_h(t)=O_t(h(t),h(t))$. Its compact differentiated output kernel gives $\|O_t(f,g)\|_{\rm bank}\le C\lambda^4\|f\|_2\|g\|_2$. Keep the actual advector and the terminal horizon $B$ fixed. Set

$$
\begin{aligned}
\mathcal S_B(t)&=\int_t^B\|O_r(U(r,t)h(t),U(r,t)h(t))\|_{\rm bank}\,dr,\\
\mathcal R_B(s)&=\int_s^B\|O_r(U(r,s)J(s),U(r,s)h(s))\\
&\hspace{27mm}+O_r(U(r,s)h(s),U(r,s)J(s))\|_{\rm bank}\,dr.
\end{aligned}
$$

Both are finite, with

$$
\mathcal S_B(t)\le\frac{C\lambda^4}{2\nu K^2}\|h(t)\|_2^2,\qquad
\mathcal R_B(s)\le\frac{C\lambda^4}{\nu K^2}\|h(s)\|_2\|J(s)\|_2.
$$

For each fixed observation time $r$ the composition law and variation of constants give the absolutely continuous $L^2$ curve

$$
\begin{aligned}
U(r,s)h(s)&=U(r,c)h(c)\\
&+\int_c^s U(r,v)J(v)\,dv
\end{aligned}
$$

for $c\le s\le r$. The ordinary bilinear product rule for $O_r$ expresses the change of its observed pair by the two source terms displayed in $\mathcal R_B$. Compare the actual force on $[c,d]$ with propagation from $h(c)$, and the remaining stock at $d$ with that same propagation on $[d,B]$. Reverse triangle inequality and Fubini give the two-sided account

$$
\boxed{
\left|\mathcal S_B(d)+\int_c^d\|F_h(r)\|_{\rm bank}\,dr-\mathcal S_B(c)\right|
\le\int_c^d\mathcal R_B(s)\,ds.
}
$$

Thus if the conditioned stock begins below $\delta A_{\rm ref}$, recovers to $r_0A_{\rm ref}$, and spends at least $\theta A_{\rm ref}$ in observed force, the necessary source expenditure is at least $(r_0+\theta-\delta)A_{\rm ref}$ when positive. The same terminal horizon makes adjacent stocks telescope without fresh initial credit. If $J=0$, the discrepancy is zero regardless of internal reorganization.

This is a retrospective conditional account, not a state-only forecast. The homogeneous propagator uses the actual future transporting velocity, so the initial stock already includes all subsequent internal reorganization along that path. One cannot infer that the currently visible pair cannot regenerate with $J=0$. Nor is the observable source cost the same thing as signed energy input. An input orthogonal to the present high field may change correlations without adding energy.

### Physical memory and a necessary positive energy input

The signed cross-cut flux of L5-58 is

$$
\Pi(K,t)=-\int(u\otimes u):\nabla\ell\,dx
=-\langle h,(u\cdot\nabla)\ell\rangle=\langle h,J\rangle.
$$

For the actual classical solution, $y(t)=\|h(t)\|_2^2$ obeys $\tfrac12 y'+\nu\|\nabla h\|_2^2=\Pi(K,t)$. Write $\kappa=2\nu K^2$, $\Pi_+=\max(\Pi,0)$. The integrating factor yields

$$
\boxed{
y(t)\le e^{-\kappa(t-a)}y(a)
+2\int_a^t e^{-\kappa(t-s)}\Pi_+(K,s)\,ds.
}
$$

For Leray–Hopf solutions subtract the exact bounded-frequency low energy equality from the strong full energy inequality at admissible start times. Orthogonality splits both energy and dissipation, giving $y'+\kappa y\le2\Pi_+$ in distributions. The flux is integrable at fixed $K$ since $|\Pi|\le CE K^{1/2}\|\nabla u\|_2^2$ by the interpolation estimate of L5-58, with $E=\sup\|u\|_2$. The integrating-factor bound follows at Lebesgue endpoints and suffices for integrated estimates. No weak transport-propagator uniqueness is asserted.

For each observation interval $I=[c,d]\subset[a,B]$ define the exact discount weight

$$
W_I(s)=\kappa\int_{I\cap[s,B]} e^{-\kappa(t-s)}\,dt.
$$

It is bounded by $e^{-\kappa(c-s)_+}$, and vanishes for $s\ge d$. In particular $W_I(a)=e^{-\kappa(c-a)}(1-e^{-\kappa(d-c)})$. For pairwise disjoint interiors $I_j$,

$$
\sum_j W_{I_j}(s)\le\kappa\int_s^B e^{-\kappa(t-s)}\,dt\le1.
$$

The quadratic force estimate and Tonelli therefore give

$$
\boxed{
\int_I\|F_h(t)\|_{\rm bank}\,dt
\le \frac{C\lambda^4}{\kappa}
\left[y(a)W_I(a)+2\int_a^B W_I(s)\Pi_+(K,s)\,ds\right].
}
$$

If an episode has relative pure sharp-tail destructive contribution at least $\theta A_{\rm ref}$, where $A_{\rm ref}=\nu\lambda R$, its norm integral must also be that large. It follows that

$$
2\int_a^B W_I(s)\Pi_+(K,s)\,ds
\ge\frac{\theta A_{\rm ref}\kappa}{C\lambda^4}-y(a)W_I(a).
$$

After the initial discounted energy term falls below half the demand, positive energy acquisition across the fixed cut is necessary. This requires exhaustion of the inherited energy allowance, not just vanishing of the presently observed force. For $n$ disjoint episodes with the same cut, bank and minimum demand, the exact discount allocation yields

$$
n\,\frac{\theta A_{\rm ref}\kappa}{C\lambda^4}
\le y(a)+2\int_a^B\Pi_+(K,s)\,ds.
$$

No physical input receives a fresh full credit at every restart. This is a necessary accounting law inside a single actual solution, not a construction of repeated episodes. It does not assume all full-bank half-crossings are caused by the sharp remote tail.

### The remaining correlation cost

At $K=L\lambda$ the energy demand per washed-out episode is of order $\nu^2 R L^2/\lambda$. It is not a scale-independent lower charge. The conditioned observable stock also retains the global-energy majorant and relies on the actual future advector. Thus neither estimate closes selected-bank packing or the common A2 budget. We have isolated the remaining issue: the cost of reconstructing destructive phase correlations while high-frequency energy still remains, without assigning a retrospective initial price based on the entire future velocity. Seek a causal transport comparison or local correlation metric with a scale-normalized budget; retain the discount allocation for old energy. No A2 closure or independent certification.

**Support:** [Protected L5-64](https://github.com/grandchallenge/MATHSOLVE/blob/b5ebbeebe50468c7a5b73da14e9d186fc856b49c/work_packages/NS_CI_R014_A2_L5_64_C2_TRAJECTORY_REPLENISHMENT_LEDGER.md); exact classical trajectory-conditioned observable accounting and fixed-cut physical memory bound with Leray extension.


## 24. L5-65: terminal rescaling rigidity and the obstruction to parabolic reconstruction

The objective now returns directly to the selected regularity criterion. Rather than price separate destructive episodes, ask what nonconstant spatial structure can be reconstructed at successive terminal magnifications of a single hypothetical singular solution.

### The rescaled selector disappears

Let $u$ be classical from an earlier regular time up to a first finite singular time $T$, with the original finite-energy hypotheses. Take dyadic $K_n=2^{m_n}\to\infty$, times $t_n\to T$, and arbitrary centers $x_n$. In viscosity-one coordinates put

$$
v_n(s,y)=\frac{u(t_n+s/(\nu K_n^2),x_n+y/K_n)}{\nu K_n}.
$$

For every fixed backward slab $[-B,0]$, A2 gives

$$
\int_{-B}^0
\left(\frac{\Lambda(t_n+s/(\nu K_n^2))}{K_n}\right)^2ds
=\nu\int_{t_n-B/(\nu K_n^2)}^{t_n}\Lambda(t)^2dt\longrightarrow0.
$$

A fixed homogeneous annular block $p$ of $v_n$ corresponds exactly to block $p+m_n$ of the original field for all sufficiently large $n$. The exceptional set where the strict-high threshold does not apply to that block has measure at most $2^{-2p}$ times the displayed integral. Consequently every locally uniformly convergent rescaled limit with a uniform whole-space supremum bound on compact slabs satisfies

$$
\|\Delta_p v(s)\|_\infty\le c_0 2^p,\qquad p\in\mathbb Z.
$$

Convolution by the fixed Schwartz kernels passes the blocks to the limit; continuity and vanishing exceptional measure extend the inequality to every slab time. The same inheritance holds for continuous profiles approached strongly in $L^1_tL^6_x$ on each slab, by the fixed-block convolution bound. This conclusion uses the actual locked selector, without any new threshold assumption.

### Bounded ancient mild rigidity

Suppose $v$ is a bounded ancient mild viscosity-one solution satisfying the preceding all-shell bound for all negative times. If $S_j$ denotes the homogeneous low cutoff, downward telescoping proves that $S_jv(t)$ tends uniformly as $j\to-\infty$ to a spatial constant $c(t)$. The derivative bound $\|\nabla S_jv\|_\infty\le C2^j\sup\|v\|_\infty$ proves spatial constancy. The low-projected mild equation has linear heat increment at most $C(t-s)2^{2j}\sup\|v\|_\infty$ and nonlinear increment at most $C(t-s)2^j\sup\|v\|_\infty^2$. The latter follows by summing the annular projected derivative kernel bounds. Thus $c(t)=c(s)$.

Remove this constant by a Galilean translation, writing $w(t,x)=v(t,x+ct)-c$ and $M_w=\sup_{s\le0}\|w(s)\|_\infty$. The homogeneous annular mild equation for $w$ retains the same block bound. Sending the initial time to minus infinity eliminates its annular heat term and gives

$$
\|\Delta_p w(t)\|_\infty\le C_H M_w^2\,2^{-p}.
$$

Together with the small all-shell bound this is summable in both directions. Since the low cutoff of $w$ tends to zero, the block sum equals $w$. Geometric splitting where $2^p$ is of order $M_w/\sqrt{c_0}$ proves

$$
\|w(t)\|_\infty\le
\sum_p\min(c_0 2^p,C_H M_w^2 2^{-p})
\le C_*\sqrt{c_0}\,M_w.
$$

Hence, for a sufficient LP-dependent threshold $c_0\le\epsilon_{\rm LP}=1/(4\max(1,C_*)^2)$, $w=0$ and $v$ is constant in space and time. This is an ancient rigidity lemma modulo constants, not a small-initial-data Cauchy theorem in the critical maximum-shell norm. The sufficient threshold must be compared to the locked selector; no silent replacement of $c_0$ is permitted. The protected source normalization does not specify a numerical comparison.

### Actual record-scale consequences

At a first singular time the velocity supremum becomes unbounded by the bounded-velocity local mild continuation criterion. Let $t_n$ be first hitting times of the doubling levels $M_n=2^nM_{\rm base}$, and choose dyadic $K_n$ with $M_n\le\nu K_n<2M_n$. The rescaled velocities are uniformly bounded by one on their whole backward domains, which exhaust ancient time. At near-maximizing centers their terminal modulus is at least $1/2-o(1)$. Bounded mild compactness follows directly from the heat formula: spatial shifts of the Oseen kernel have $L^1$ modulus bounded by $C\min(\tau^{-1/2},|z|\tau^{-1})$, integrable in elapsed time with resulting spatial modulus of order $|z|(1+|\log|z||)$. The mild time increment supplies temporal equicontinuity. Local uniform limits pass the mild identity by integrable kernel domination.

The inherited shell bound and the rigidity lemma imply that every such record tangent is constant, including those obtained at arbitrary centers. For near-maximizers that constant is nonzero. Under the same threshold condition, arbitrary-center compactness gives for every fixed $B,L>0$

$$
\sup_{\substack{-B\le s\le0,\ x\in\mathbb R^3\\ |y|\le L}}
\frac{|u(t_n+s/(\nu K_n^2),x+y/K_n)-u(t_n,x)|}{\nu K_n}
\longrightarrow0.
$$

In particular the velocity on the amplitude-based viscous scale becomes flat. The previous half-amplitude record could not lie at a bounded rescaled elapsed time, since its normalized supremum is half the terminal record amplitude. Thus

$$
\boxed{\frac{M_n^2}{\nu}(t_n-t_{n-1})\longrightarrow\infty.}
$$

For a velocity Type I singularity one has $\sqrt{(T-t)/\nu}\|u(t)\|_\infty\le C_I$. The record tangent would then obey $\|v(s)\|_\infty\le C_I/\sqrt{-s}$ for $s<0$, so its constant would be zero, contradiction. The conditional result excludes every velocity Type I first singularity under A2 in the stated classical-before-breakdown class. It does not prove A2 in the general case.

### Calibration against the November unforced blow-up claim

Alpöge and Buckmaster, [Finite-time blow-up for the Navier–Stokes equations, 20 November 2026](https://github.com/tristanbuckmaster/navier-stokes/blob/ad53419de079eb8f95f60313473374624a348546/paper/finite-time-blow-up-navier-stokes.pdf), describe a nonzero decaying backward discretely self-similar profile, periodic up to an orthogonal isometry. Their Theorem 1.1, equation (1.6), and Proposition 2.1 assert for the whole-space constructed solution convergence to that profile in the homogeneous gradient norm in similarity variables, at rate $Ce^{-\kappa s}$ for some $\kappa>0$. This implies convergence in $L^6$ by homogeneous Sobolev embedding with the specified $L^6$ representative. This exact source topology was confirmed from the manuscript text after the L5-65 proof merge; its authors' Lean README states that the formal breakdown theorem omits convergence and rate. Neither the numerical certificate nor its checking computation is available in the authors' repository; their patched formal package was not rebuilt there. The claim of existence is not independently verified by this calibration.

Conditional on the asserted profile and convergence, the viscosity-one ancient profile is bounded on negative slabs bounded away from zero and decays in supremum backwards in time. It cannot satisfy the small all-shell bound on its entire negative history: the rigidity lemma would make it a constant, and backwards decay would make that constant zero. Each phase-shifted rotated profile must therefore have a strict violating shell on an open time interval. Phase and rotation parameters are compact; the profiles are continuous in $L^6$ by smoothness and decay. A finite subcover supplies finitely many violating shell/time intervals in one slab $[-B,-1]$ and a positive minimum threshold margin and charge. Uniform similarity convergence transfers the violations to the dyadically rescaled actual solution, independently of the dyadic phase relative to the profile's period.

It follows, conditional on the sufficient threshold comparison and the external theorem's analytic hypotheses, that each sufficiently late interval $[1-B/K^2,1-1/K^2]$ has a selector charge bounded below by a fixed positive number. Choose a geometrically separated dyadic subsequence with squared ratio greater than $B$ to make the intervals disjoint. Then

$$
\boxed{\int_0^1\Lambda(t)^2dt=\infty.}
$$

Thus this recurrent parabolic blow-up mechanism, if realized as claimed, violates A2 rather than refuting it. The argument uses fixed-shell threshold inheritance and an actual strict violation, not merely a similarity-exponent inference. It requires no knowledge of the numerical certificate to establish the conditional implication.

### The remaining reconstruction mechanism

A2 rules out nonconstant bounded amplitude-scale ancient reconstruction under the sufficient threshold condition. Any surviving hypothetical A2 singularity must instead organize its growing velocity at scales escaping that magnification and have increasingly long normalized doubling intervals. The amplitude scale is not necessarily the Galilean-invariant deformation scale. The remaining question is whether actual larger-scale, high-Reynolds-number deformation can continually reconstruct concentrated overshoot. Return to the L5-15 continuation-relevant upper-band excess; no further global stock hierarchy is needed. Neither the necessary record-time conditions nor the profile-class theorem exclude general Type II reconstruction.

**Support:** [Protected L5-65](https://github.com/grandchallenge/MATHSOLVE/blob/96364da46b2c9daa960104ef9e507b903176c1cc/work_packages/NS_CI_R014_A2_L5_65_C2_TERMINAL_RESCALE_RIGIDITY.md); conditional analytic results, not independent certification.


## 25. L5-66: deformation records and necessary high-Reynolds scale escape

A constant velocity can disappear under a Galilean translation, but a velocity gradient cannot. We now magnify the actual solution at successive gradient records, without assuming bounded rescaled absolute velocity.

### Gradient-scale magnification and the material frame

Let $M_n$ be increasing first records of $\|\nabla u\|_\infty$ at times $t_n\to T$. Choose dyadic $K_n$ with $\sqrt{M_n/\nu}\le K_n<2\sqrt{M_n/\nu}$. The normalized solution $v_n$ has gradient bounded throughout its preceding classical history by $m_n=M_n/(\nu K_n^2)\in(1/4,1]$, and terminal gradient norm $m_n$. Its preceding time domain tends to the whole negative half-line. Under A2, the rescaled selector integral on each fixed backward slab tends to zero as in L5-65.

For a general smooth normalized solution $v$ with $\|\nabla v\|_\infty\le m$, take a material trajectory $X'(s)=v(s,X(s))$ and set $V(s,y)=v(s,X(s)+y)-v(s,X(s))$. Then $|V(s,y)|\le m|y|$. The exact projected annular equation in this frame is

$$
\partial_s\Delta_p V=\Delta\Delta_p V
-\Delta_p\mathbb P\nabla\cdot(V\otimes V).
$$

The translation cancels constant advection, and the annular multiplier kills the derivative of the spatially constant subtracted velocity. First and second absolute kernel moments give

$$
\left|\frac{d}{ds}\Delta_p v(s,X(s))\right|
\le C(m2^p+m^2 2^{-p}).
$$

Because the material flow is bijective, the same bound is a Lipschitz constant for the shell supremum in time. A second estimate uses the heat mild equation in that frame. The first term commutes the gradient through the annular heat kernel; the nonlinear gradient source has a second spatial moment bounded by $C e^{-c2^{2p}(t-s)}$. Integrating yields

$$
\begin{aligned}
\|\nabla\Delta_p v(t)\|_\infty
&\le C m e^{-c2^{2p}(t-a)}\\
&\quad+C m^2 2^{-2p}.
\end{aligned}
$$

Both estimates apply to actual nonlinear evolution without any bound on absolute velocity entering the constants.

### A2 transfers the threshold to deformation records

On each fixed rescaled slab $[-B,0]$, the strict-high condition for a fixed annulus holds except on a time set of vanishing measure. The material-frame Lipschitz bound makes a strict violation persist for positive time uniformly in $n$. Therefore

$$
\limsup_n\sup_{-B\le s\le0}
2^{-p}\|\Delta_p v_n(s)\|_\infty\le c_0.
$$

This includes the terminal record itself and requires no compactness of the absolute velocities. Let $S_j$ be the homogeneous low cutoff summing $p<j$. The annular Bernstein estimate and the preceding gradient estimate combine, with a uniformly summable high-frequency tail, to give

$$
\begin{aligned}
&\limsup_n\sup_{-B\le s\le0}
\|\nabla(1-S_j)v_n(s)\|_\infty\\
&\qquad\le C\sum_{p\ge j}
\min(c_0 2^{2p},2^{-2p})
\le C_*\sqrt{c_0}.
\end{aligned}
$$

The constant is independent of fixed $j,B$. If the locked threshold meets the sufficient bound $C_*\sqrt{c_0}\le1/16$, the remaining low gradient must carry a positive fraction of the terminal record. The threshold comparison is still outstanding. Choosing a slowly decreasing diagonal $j_n\to-\infty$ gives physical cutoffs $k_n=2^{j_n}K_n\to\infty$, with $k_n/K_n\to0$, and

$$
\|\nabla S_{\log_2 k_n}u(t_n)\|_\infty\ge cM_n.
$$

The omitted gradient is small on every fixed normalized record slab. The low-gradient component is nearly spatially constant on bounded rescaled balls because its spatial derivative is bounded by $C2^{j_n}$. Its time variation and magnitude are not controlled by this conclusion.

### The escaping frequency band

The actual energy bound $E=\sup\|u\|_2$ gives $\|\nabla S_q u\|_\infty\le C E2^{5q/2}$. A lower dyadic cutoff $d_n$ of order $(M_n/E)^{2/5}$, with sufficiently small constant, has too little gradient to account for the preceding lower bound. The difference between the two low cutoffs is a finite annular band with gradient at least $c'M_n$. Writing $R_p=\|\Delta_p u(t_n)\|_\infty/(\nu2^p)$, its gradient is bounded by $C\nu k_n^2\max R_p$ over that band. Thus there is an actual shell with frequency $\lambda_{p_n}$ and ratio $R_{p_n}$ satisfying

$$
c(M_n/E)^{2/5}\le\lambda_{p_n}\le k_n,
\qquad k_n=o(\sqrt{M_n/\nu}),
$$

$$
R_{p_n}\ge c M_n/(\nu k_n^2)\longrightarrow\infty.
$$

The shell violates the viscous threshold and therefore lies at or below the actual selector index. No identification with the top active shell is implied. The lower scale has the same four-fifths exponent relative to $K_n$ as the energy-only strain reduction of L5-15. The upper scale escapes the gradient-based parabolic magnification.

### Vorticity reconstruction and the remaining affine strain

For the actual rescaled vorticity $\omega_n=\nabla\times v_n$, use the vorticity maximum inequality, splitting the gradient at the diagonal low cutoff. If the vorticity supremum grows by a factor $e^\theta$ between fixed normalized times $c,d$, then

$$
\begin{aligned}
\int_c^d\|\nabla S_{j_n}v_n(s)\|_\infty\,ds
\ge\theta-(C_*\sqrt{c_0}+o(1))(d-c).
\end{aligned}
$$

The low gradient can be replaced by its symmetric part in this inequality. A substantial vorticity gain in bounded normalized time must therefore use the escaping deformation whenever the right side is positive. This does not assume that vorticity doubles at gradient records.

An affine field $v(s,y)=A(s)y$ with symmetric trace-free $A$ solves the local equation with a quadratic pressure, while all homogeneous annuli vanish. This polynomial field is not a finite-energy counterexample and has zero vorticity. It illustrates why an affine strain cannot be discarded by the constant-velocity argument of L5-65. In the actual finite-energy problem the larger-scale field and its nonlocal pressure determine any such strain.

The new necessary mechanism is an increasingly high-Reynolds band between the energy-limited lower scale and an upper scale much smaller than $K_n$. It has not yet been shown to consume a nonvanishing A2 charge. The next target is evolution and pressure compatibility of this band between successive records, with an occupancy or upper-band overshoot estimate. No general A2 theorem or independent certification.

**Support:** [Protected L5-66](https://github.com/grandchallenge/MATHSOLVE/blob/e6689981d0bf0e51b9cb9c1a2a2d05992b5f466b/work_packages/NS_CI_R014_A2_L5_66_C2_DEFORMATION_RECORD_SCALE_ESCAPE.md).


## 26. L5-67: pressure localization and the directional stretching alternative

At the gradient records of L5-66 write $A_n=\nabla v_n$, $H_n=\nabla^2p_n$ in viscosity-one coordinates. The canonical pressure satisfies $-\Delta p_n=\mathrm{tr}(A_n^2)$ and $H_{n,ij}=R_iR_j\mathrm{tr}(A_n^2)$, where $R_i$ denotes a Riesz transform. Its trace-free part is $H_n^\circ=H_n+\mathrm{tr}(A_n^2)I/3$. No unlocalized Riesz-transform supremum bound is assumed.

### Spatial variation and pressure output localization

On a fixed normalized backward slab set $a_{n,q}=\sup_s\|\Delta_q A_n(s)\|_\infty$. The L5-66 estimates give the fixed-annulus limit bound $C\min(c_0 2^{2q},2^{-2q})$, with uniform majorants $C$ for negative $q$ and $C2^{-2q}$ for nonnegative $q$. Bernstein and dominated summation give

$$
\begin{aligned}
\limsup_n\|\nabla A_n\|_\infty
&\le C\sum_q\min(c_0 2^{3q},2^{-q})\\
&\le Cc_0^{1/4}.
\end{aligned}
$$

All norms here are uniform on the slab. For the pressure estimate split $A_n=L+Z$ with $L=S_{p-d}A_n$, choosing a fixed integer $d$ so that the product of two such low fields misses annulus $p$. The annular pressure kernel has uniformly bounded $L^1$ norm. The difference $\mathrm{tr}(A_n^2)-\mathrm{tr}(L^2)$ is bounded by $C\|Z\|_\infty$, since the gradient record is bounded by one. Therefore

$$
\|\Delta_p H_n\|_\infty
\le C\min\left(1,\sum_{q\ge p-d}a_{n,q}\right).
$$

Summing with derivative weights and exchanging positive sums gives a bound by $C\sum_q2^qa_{n,q}$. The differentiated annular series reconstructs the canonical finite-energy pressure, and thus

$$
\boxed{\limsup_n\|\nabla H_n\|_\infty\le Cc_0^{1/4}.}
$$

The trace-free Hessian obeys the same bound. This controls spatial variation, not the magnitude or time dependence of an approximately constant Hessian.

For the unweighted high output sum, the corresponding multiplicity is $q-j+d+1$ for $q\ge j-d$. At any fixed integer $j\le0$,

$$
\begin{aligned}
\limsup_n\|(1-S_j)H_n^\circ\|_\infty
&\le C\sqrt{c_0}\\
&\quad\times(1+|j|+\log(1/c_0)).
\end{aligned}
$$

We take $0<c_0\le1$; the zero-threshold limiting bound is zero. At the physical low end, the pressure Hessian is an order-two multiplier on the $L^1$ velocity tensor. Its annular kernel supremum is bounded by $C2^{5q}$, giving $\|S_q\nabla^2p\|_\infty\le CE^2 2^{5q}$, where $E=\sup\|u\|_2$. The trace-free estimate is identical. Choose a dyadic physical cutoff $d_n$ of order $\eta(M_n/E)^{2/5}$, with fixed small $\eta>0$, and put $r_n=\log_2(d_n/K_n)$. Then the intermediate normalized pressure

$$
P_n=(S_0-S_{r_n})H_n^\circ
$$

approximates $H_n^\circ$ with limiting supremum error at most

$$
C\{\eta^5+\sqrt{c_0}(1+\log(1/c_0))\}.
$$

The pressure-output band has physical endpoints of order $\eta(M_n/E)^{2/5}$ and $K_n$. The generating velocity-input frequencies need not lie in that band. The upper bound for the intermediate pressure amplitude still contains the growing logarithm of $K_n/d_n$; A2 has not bounded that amplitude uniformly.

### The actual material strain equation

Let $B_n(s)=S_0 A_n(s,X(s))$, where $X'=v_n(s,X)$ is an actual material trajectory. Set $\delta_n=\|\nabla A_n\|_\infty+\|\nabla H_n\|_\infty$. The fixed filter has an integral-one Schwartz kernel. Its approximation error is bounded by the first moment times $\delta_n$. The filtered convection commutator uses the velocity increment times the gradient of $A_n$, bounded by the same quantity; the diffusion term moves one derivative onto the filter. The product error for $A_n^2$ also has this bound. Taking the trace-free part of the filtered actual gradient equation gives

$$
\begin{aligned}
B_n'&=-B_n^2+\tfrac13\mathrm{tr}(B_n^2)I\\
&\quad-H_n^\circ(s,X(s))+e_n,\\
|e_n|&\le C\delta_n .
\end{aligned}
$$

The limiting error is at most $Cc_0^{1/4}$; no smallness of the actual unfiltered Laplacian or absolute pressure is required.

Write $B=S+W$ for symmetric strain and skew rotation. Let $Wx=(\omega\times x)/2$. On an interval where the coarse vorticity satisfies $|\omega|\ge\beta>0$, define its direction $\xi=\omega/|\omega|$, directional stretching $a=\xi^TS\xi$, and misalignment $b=(I-\xi\xi^T)S\xi$. With $J=I-\xi\xi^T$, let $D=JSJ+(a/2)J$ be the trace-free transverse strain. The coarse vorticity equation gives $\xi'=S\xi-a\xi+O(\delta_n/\beta)$. Since $W\xi=0$, differentiating $a$ gives

$$
\begin{aligned}
a'&=|S\xi|^2-2a^2+\tfrac13\mathrm{tr}(B^2)\\
&\quad-\xi^TH_n^\circ\xi+O(\delta_n(1+\beta^{-1})).
\end{aligned}
$$

The identities $|S\xi|^2=a^2+|b|^2$ and $\|S\|_F^2=3a^2/2+2|b|^2+\|D\|_F^2$, together with $\mathrm{tr}(B^2)=\|S\|_F^2-|\omega|^2/2$, yield the directional alternative

$$
\begin{aligned}
a'&=-\tfrac12 a^2-\tfrac16|\omega|^2\\
&\quad+\tfrac53|b|^2+\tfrac13\|D\|_F^2\\
&\quad-\xi^TH_n^\circ\xi+O(\delta_n(1+\beta^{-1})).
\end{aligned}
$$

In particular, for sustained $a\ge\alpha>0$, $|\omega|\ge\beta$ and nondecreasing endpoint stretching $a(d)\ge a(c)$, suppose the sum of the two positive anisotropy terms is at most $\sigma$ on $[c,d]$. Substitution of the intermediate pressure and integration give the necessary signed pressure cost

$$
\begin{aligned}
\int_c^d-\xi^TP_n\xi\,ds
&\ge(\alpha^2/2+\beta^2/6\\
&\qquad-\sigma-\epsilon_n)(d-c).
\end{aligned}
$$

Here the limiting error is bounded by a constant times the sum of $(1+\beta^{-1})c_0^{1/4}$, $\eta^5$, and $\sqrt{c_0}(1+\log(1/c_0))$. Thus persistent, nearly aligned axisymmetric stretching requires favourable anisotropic pressure if the coefficient is positive. Without that pressure, misalignment or transverse anisotropy must contribute. No universal geometry is attributed to singular solutions.

The result is a necessary dimensionless pressure/strain balance on the actual evolving solution, not yet an A2 selector charge. Neither the signed pressure integral nor the positive anisotropy terms have been bounded by the rescaled selector expenditure. The next target is a lower selector occupancy bound for this actual-flow alternative or a direct control of L5-15 overshoot. The locked threshold comparison and A2 remain open.

**Support:** [Protected L5-67](https://github.com/grandchallenge/MATHSOLVE/blob/7693786fe6d92c499c7ec81de84eb4fc85a38472/work_packages/NS_CI_R014_A2_L5_67_C2_PRESSURE_STRAIN_RECONSTRUCTION.md). No independent certification.


## 27. L5-68: log-free pressure input localization and quantitative occupancy

The previous pressure estimate controlled high output with an unweighted logarithmic loss. Incompressibility removes that loss, and also identifies the velocity inputs responsible for the remaining pressure.

### Pressure generated by the escaping velocity

For smooth solenoidal inputs $f,g$,
$\partial_i\partial_j(f_i g_j)=\partial_j f_i\partial_i g_j$.
Thus we can estimate a pressure Hessian either by an order-zero multiplier on the gradient product or an order-two multiplier on the velocity tensor. Write $m=\|\nabla v\|_\infty$ and $a_q=\|\nabla\Delta_qv\|_\infty$. In a separated low-high product the low partial gradient sum is bounded by $Cm$ and the output is comparable to the higher index. In a comparable pair $q,r$, the velocity tensor estimate for output $p$ instead retains two powers of the output/input ratio. Annular inverse derivatives give $\|\Delta_qv\|_\infty\le C2^{-q}a_q$. Consequently, for a fixed LP-dependent offset $C_0$,

$$
\begin{aligned}
\|\Delta_pH[v]\|_\infty
&\le Cm\sum_{|q-p|\le C_0}a_q\\
&\quad+C\sum_{q\ge p-C_0}2^{2(p-q)}a_q
       \sum_{|r-q|\le C_0}a_r.
\end{aligned}
$$

The trace-free pressure Hessian satisfies the same bound. Summing over all output indices above $j$, the comparable-pair weights sum geometrically even for arbitrarily remote inputs. Hence

$$
\sum_{p\ge j}\|\Delta_pH[v]\|_\infty
\le Cm\sum_{q\ge j-C_0}a_q.
$$

The same argument applied to products with at least one high-pass input gives the stronger full pressure difference estimate

$$
\boxed{\|H[v]-H[S_jv]\|_\infty
\le Cm\sum_{q\ge j-C_0}a_q.}
$$

For separated inputs, the higher index must be above $j-C_0$; for comparable inputs the geometric output sum controls even outputs below $j$. Low partial gradients of both filtered fields remain bounded by $Cm$. The individual classical finite-energy solutions have absolutely summable block gradients, justifying the expansions by finite sums and passage to canonical pressure. No global Riesz-transform supremum bound is used.

Apply the L5-66 gradient-record bounds with the diagonal cutoff $j_n$ tending to minus infinity. The sum of block gradients above that cutoff has limiting bound $C\sqrt{c_0}$, not just the supremum of the reconstructed high gradient. The pressure generated by the actual escaping low velocity therefore approximates the entire pressure Hessian to this accuracy, including its anisotropic part. This is input localization, not merely pressure output localization. The low field is not an autonomous Euler solution.

### Actual shell persistence and a quantitative cutoff

Keep the notation of L5-66: $D_n$ is the elapsed normalized history from the classical start, $K_n$ is the dyadic gradient-record frequency, and $v_n$ is the normalized velocity. Enlarge the fixed backward slab $[-B,0]$ to $[-B-1,0]$. Let $L_n(s)$ be the rescaled selector and define

$$
\begin{aligned}
\delta_n&=\int_{-B-1}^0 L_n(s)^2\,ds,\\
\delta_{n,q}&=2^{2q}|\{s:L_n(s)\ge2^q\}|.
\end{aligned}
$$

The set in the second line is restricted to the enlarged slab. At each time, the sum of the dyadic squared frequencies below the selector is at most four thirds of its square. Tonelli gives

$$
\sum_q\delta_{n,q}\le\tfrac43\delta_n.
$$

For a shell corresponding to an original annulus above the inhomogeneous bottom, the strict-high threshold holds on the good time set $L_n<2^q$. If $\delta_n 2^{-2q}<1/2$, every time in the smaller slab has a preceding good time within twice the bad-time measure. The L5-66 material-frame Lipschitz bound for the shell amplitude, followed by Bernstein, gives

$$
a_{n,q}\le Cc_0 2^{2q}
+C\delta_{n,q}(1+2^{-2q}).
$$

This also holds at the terminal record even if it is not a good time. Independently, the material heat estimate gives

$$
a_{n,q}\le C e^{-c2^{2q}(D_n-B)}+C2^{-2q}.
$$

For a dyadic cutoff $r=2^j\le1$ with $r^2\ge C_1\delta_n$ and physical frequency $K_nr$ above the bottom, combine the estimates and sum. The overlap of the threshold and heat bounds gives $C\sqrt{c_0}$; the persistence error uses the geometric occupancy sum rather than charging every shell the whole budget:

$$
\boxed{
\sum_{q\ge j-C_0}a_{n,q}
\le C\sqrt{c_0}+C\delta_n/r^2+C\mathcal E_n(r).
}
$$

Here $\mathcal E_n(r)$ is the sum of the initial heat terms above the cutoff, tending to zero if $r^2(D_n-B)$ tends to infinity. Choose dyadic $r_n$ comparable to $\sqrt{C_2\delta_n+D_n^{-1/2}}$. Under A2, $r_n$ tends to zero, the physical frequency $k_n=K_nr_n$ tends to infinity, and the heat remainder vanishes. The constant $C_2$ can be chosen large enough for any prescribed fixed error tolerance $\epsilon>0$. With $\ell_n=S_{\log_2r_n}v_n$,

$$
\begin{aligned}
&\|\nabla(v_n-\ell_n)\|_\infty\\
&\quad+\|H[v_n]-H[\ell_n]\|_\infty
\le C\sqrt{c_0}+\epsilon+o(1).
\end{aligned}
$$

The bounds are uniform on the record slab. The corresponding high-output pressure and trace-free pressure error obey the same estimate. Thus one quantitative escaping cutoff controls deformation and pressure together.

### The necessary selector cost still decreases

If the locked threshold meets the sufficient smallness bound and $\epsilon$ is sufficiently small, the low gradient at the terminal record must carry a positive fraction of $M_n$. In physical units finite energy gives

$$
cM_n\le \|\nabla S_{\log_2k_n}u(t_n)\|_\infty
\le CE k_n^{5/2}.
$$

Using $K_n^2\asymp M_n/\nu$ and $r_n^2\le C(C_2\delta_n+D_n^{-1/2})$, the heat floor is negligible relative to the resulting lower bound. For all sufficiently large $n$,

$$
\boxed{\delta_n\ge c\nu E^{-4/5}M_n^{-1/5}.}
$$

Here $\delta_n$ is $\nu$ times the physical selector-squared integral over the enlarged record window of length comparable to $M_n^{-1}$. The estimate does not assume that different record windows are disjoint. A terminal selector integral that is little-oh of interval length to the power one fifth would contradict these records. By Holder, the classical $L^{5/2}$ sufficient integrability gives that rate; this recovers its exponent rather than improves it.

The cost can still decay summably along geometric records. A2 alone does not give the needed terminal rate. The remaining pressure/strain reconstruction is generated by the escaping high-Reynolds low velocity itself, rather than independently supplied by remote tails. The next task is to relate its deformation time to its longer viscous time, or control signed upper-band overshoot by a different estimate. No claim of a uniform per-record cost, autonomous low Euler dynamics, A2 closure or independent certification.

**Support:** [Protected L5-68](https://github.com/grandchallenge/MATHSOLVE/blob/e026c4b9791e44c1ca09b1466572af1febcc6c77/work_packages/NS_CI_R014_A2_L5_68_C2_PRESSURE_OCCUPANCY.md).


## 28. L5-69: escaping-field evolution and finite-strain frequency propagation

The pressure localization of L5-68 identifies the velocity responsible for the deformation. We now ask how that velocity evolves and how rapidly it can produce new fine gradient structure. Amplification of existing strain and transfer of strain across frequency space are different obligations.

### A buffered actual low Euler equation

For a classical solenoidal solution $v$ of viscosity $\mu$, set $m=\|\nabla v\|_\infty$, $a_q=\|\nabla\Delta_qv\|_\infty$, and $G_j=\sum_{q\ge j}a_q$. Let $w=S_jv$ and $\ell=S_{j+d}v$ for a fixed buffer $d$ large enough that products of two $w$ fields lie in the unit plateau of the outer filter. Put $R=2^{j+d}$. For the bilinear covariance of the outer filter,

$$
\tau_R(f,g)=S_{j+d}(f\otimes g)
-(S_{j+d}f)\otimes(S_{j+d}g),
$$

subtract the constant values $f(x),g(x)$ before differentiating and evaluating at $x$. Covariance is unchanged by those constants. The second kernel moment and the product rule give

$$
\|\nabla^2\tau_R(f,g)\|_\infty
\le C\|\nabla f\|_\infty\|\nabla g\|_\infty.
$$

The low-low covariance of $w$ vanishes exactly by the buffer. Each remaining product includes an input $v-w$, whose gradient is bounded by $CG_{j-C_0}$ and by $Cm$. The L5-68 pressure difference estimate applied to $v,w$ and $\ell,w$ controls the pressure correction: the pressure Hessian of $w$ is unchanged by the outer filter. Finally the gradient of viscous diffusion is at most $C\mu R^2m$. Thus the actual low field obeys

$$
\begin{aligned}
\ell_t+(\ell\cdot\nabla)\ell+\nabla p[\ell]&=F_E,\\
\|\nabla F_E\|_\infty
&\le CmG_{j-C_0}+C\mu R^2m.
\end{aligned}
$$

This is a bound on the acceleration-gradient defect, not on absolute acceleration. No autonomous Euler solution or stability theorem is asserted.

On the viscosity-one A2 record slabs of L5-68 choose the quantitative escaping cutoff $j_n$ and the fixed outer buffer. Then $R_n=2^{j_n+d}\to0$ and, for fixed prescribed tolerance $\epsilon>0$,

$$
\begin{aligned}
\|\nabla(v_n-\ell_n)\|_\infty
&\le C\sqrt{c_0}+\epsilon+o(1),\\
\|\nabla F_{E,n}\|_\infty
&\le C\sqrt{c_0}+\epsilon+o(1).
\end{aligned}
$$

The tolerance is achieved by choosing the cutoff constant beforehand, not by changing the locked threshold. In spatial coordinates $Y=R_n y$ the velocity $R_n\ell_n(s,Y/R_n)$ has fixed bounded frequency support, the same normalized gradient, and viscosity coefficient $R_n^2$ if diffusion is retained. Thus the escaping field follows its own pressure-coupled Euler dynamics with a controlled gradient defect on each fixed record slab.

Along the actual low-field flow, let $D(t,s)$ be its deformation matrix. Its determinant is one. The coarse vorticity $\omega_\ell$ satisfies the Cauchy formula with defect

$$
\begin{aligned}
\omega_\ell(t,X(t))
&=D(t,a)\omega_\ell(a,X(a))\\
&\quad+\int_a^t D(t,s)\nabla\times F_E(s,X(s))\,ds.
\end{aligned}
$$

The error is bounded by the integral of $\|\nabla F_E\|_\infty$ multiplied by $C\exp(C\int_s^t m)$. Material stretching entails transverse compression by volume conservation, but does not by itself ensure a consequential velocity or vorticity contrast across the compressed direction.

### Direct moving-annulus gradient dynamics

The following estimate is valid for any classical solution, without A2. For each annulus choose a low advector $W_p=S_{p-d_0}v$ with fixed $d_0$ so that its low-low product misses annulus $p$. Write $Z_p=v-W_p$, $B_p=\nabla\Delta_pv$. Move the transport by $W_p$ to the left of the projected gradient equation:

$$
(\partial_t+W_p\cdot\nabla-\mu\Delta)B_p=E_p.
$$

The low-low contribution is zero. Mixed products only involve nearby input blocks. The low transport commutator is bounded using the first absolute moment of the annular kernel, the low gradient bound, and one derivative of the nearby gradient block. The other mixed term is bounded by the same nearby sum, including its pressure correction via the polarized solenoidal gradient source identity.

For the two $Z_p$ inputs retain the entire projected velocity tensor derivative, rather than estimating separate gradient products. In separated pairs the high index is near $p$ and the lower velocity sum is at most $Cm2^{-p}$ because $Z_p$ starts near $p$. Comparable high-high inputs contribute to output $p$ with the squared output/input frequency ratio from the order-two projected annular kernel. Therefore for a fixed integer $L$,

$$
\|E_p\|_\infty
\le Cm\sum_{q\ge p-L}2^{-2(q-p)_+}a_q.
$$

Here $(q-p)_+=\max(q-p,0)$. No absolute drift bound enters the constant. The matrix-modulus maximum principle and summation of the geometric output weights give

$$
\boxed{
G_j(t)\le G_j(s)+C\int_s^t m(r)G_{j-L}(r)\,dr .
}
$$

This estimates actual gradient transfer, not just pressure or a hypothetical heat future. It is an upper bound, not a positive cascade law.

### The accumulated strain needed to cross a frequency gap

Fix an interval $[a,t]$, a base index $j_0$, and $j_k=j_0+Lk$. Define $\sigma=C\int_a^t m(s)\,ds$ and $H_0=\sup_{a\le s\le t}G_{j_0}(s)$. Iterate the preceding inequality $M$ times for $1\le M\le N$. The ordered integrals of the nonnegative strain clock have mass $\sigma^k/k!$, giving

$$
\begin{aligned}
G_{j_N}(t)&\le
\sum_{k=0}^{M-1}\frac{\sigma^k}{k!}G_{j_{N-k}}(a)\\
&\quad+H_0\frac{\sigma^M}{M!}.
\end{aligned}
$$

In particular with $M=\lceil N/2\rceil$,

$$
G_{j_N}(t)\le e^\sigma G_{j_{N-M+1}}(a)
+H_0\frac{\sigma^M}{M!}.
$$

The first term allows for initially present finer gradients; the second is the remaining bound from the iterated inequality, not an exact decomposition into two solutions. If the final fine-tail demand is at least $\theta>0$ and the inherited allowance is below $\theta/2$, then, for $H_0>0$,

$$
\boxed{\sigma\ge\frac{M}{e}
\left(\frac{\theta}{2H_0}\right)^{1/M}.}
$$

For a fixed demand relative to $H_0$, the necessary accumulated strain grows with the number of frequency steps, hence logarithmically with the frequency ratio. If $H_0=0$ the demand is impossible.

On the fixed normalized record slab the escaping cutoff tends to zero while the viscous-scale target annulus stays fixed. The number of steps tends to infinity, $H_0\le C\sqrt{c_0}+\epsilon+o(1)$, and $\sigma$ is bounded by a constant times the slab length. The factorial remainder tends to zero. The inherited allowance remains; L5-68 does not guarantee its depletion below an actual shell threshold of order $c_0$ at the viscous scale.

If the previous half-gradient record lies in the fixed slab, the same buffered low field carries an order-one increase in normalized gradient up to the small errors above. If it does not, the normalized elapsed deformation time becomes large along the corresponding subsequence. Neither case implies a nonvanishing A2 expenditure. The next task is to establish a **necessity** of fine-scale production by repeated low-field amplification, for example through persistent material contrasts in compressed directions, or to bound the low-band overshoot directly. The strain clock in the transfer inequality is not the selector clock. No independent initial-data construction, autonomous Euler limit, A2 closure or certification.

**Support:** [Protected L5-69](https://github.com/grandchallenge/MATHSOLVE/blob/a856a64ee12e701409d83b54c2d6c456ecbd20ea/work_packages/NS_CI_R014_A2_L5_69_C2_ESCAPING_FIELD_DYNAMICS.md).


## 29. L5-70: material contrasts and compressed covector constraints

Stretching entails transverse compression but does not ensure that consequential differences occur in the compressed directions. We now obtain a conditional lower gradient demand from the actual material flow, rather than another upper propagation estimate.

### Finite energy provides contrasts along every direction

Use the fixed buffered low field $\ell$ of L5-69 with Fourier support in a ball of radius $R$, absorbing fixed cutoff factors into $R$. Write $\omega_\ell=\nabla\times\ell$ and $E_a=\|\ell(a)\|_2$. For any point $x$ and unit vector $e$ the one-dimensional Fourier transform of $\omega_\ell(x+re)$ is an integral of the three-dimensional Fourier transform over the two perpendicular frequency coordinates. Each cross-section has area at most $\pi R^2$. Cauchy-Schwarz and Plancherel therefore give

$$
\int_{\mathbb R}|\omega_\ell(t,x+re)|^2\,dr
\le CR^4\|\ell(t)\|_2^2.
$$

The trace is defined everywhere by compact Fourier support and finite energy; the estimate is rotation independent. Each half-line contains a point with magnitude at most $\beta_0>0$ within distance $CR^4\|\ell(t)\|_2^2/\beta_0^2$. This guarantees contrast in any direction from a strong vortex, but not within a uniformly bounded number of low-field wavelengths.

### Actual material contrast survival

Let $\Phi_s(y)$ be the flow from time $a$ and $D_s(y)=\nabla_y\Phi_s(y)$. The actual coarse Cauchy formula is

$$
\omega_\ell(b,\Phi_b(y))=D_b(y)\omega_\ell(a,y)+e_b(y).
$$

With $m_\ell=\|\nabla\ell\|_\infty$, write $\Sigma=\int_a^b m_\ell\,ds$ and

$$
Q=\int_a^b e^{\int_s^b m_\ell(t)\,dt}
\|\nabla\times F_E(s)\|_\infty\,ds.
$$

Then $\|D_b\|_{\rm op}\le e^\Sigma$, $\|e_b\|_\infty\le Q$. On fixed A2 record slabs the bound from L5-69 gives $Q\le C_B(\sqrt{c_0}+\epsilon+o(1))$, not necessarily small on diverging time intervals.

Take $\beta=|\omega_\ell(b,\Phi_b(x))|>0$ with $Q<\beta/4$, and $y_r=x+re$ for $0\le r\le L$. Define $J=\{r\in[0,L]:|\omega_\ell(b,\Phi_b(y_r))|\ge\beta/2\}$. On this set the initial magnitude must be at least $(\beta/2-Q)/\|D_b(y_r)\|_{\rm op}$. The initial trace estimate implies

$$
\boxed{
\int_J\|D_b(y_r)\|_{\rm op}^{-2}\,dr
\le \frac{CR^4E_a^2}{(\beta/2-Q)^2}.
}
$$

If the entire line exceeds that weighted length allowance, some terminal vorticity differs from the central one by at least $\beta/2$. Put $d_*=\sup_{0\le r\le L}|\Phi_b(y_r)-\Phi_b(x)|$. Band limitation implies $CRm_\ell(b)d_*\ge\beta/2$. More generally splitting the coarse vorticity at dyadic frequency $k=2^q$ gives

$$
\boxed{G_{q-C_0}(b)\ge c\beta-C k m(b)d_*.}
$$

Here $G_j$ is the actual block-gradient tail of L5-69. The low part of the contrast is bounded by its spatial derivative times $d_*$, and the high part is bounded by the commuting low filter of the actual gradient tail. This is a conditional lower fine-gradient demand. If $k$ exceeds the support of $\ell$ the geometry of the band-limited field itself precludes the compressed contrast.

Infinitesimal contraction at one point does not control the material image of a finite line. If $s_*=|D_b(x)e|$, its image arclength is at most $s_* L+\int_0^L|(D_b(y_r)-D_b(x))e|\,dr$. A surviving contrast therefore requires

$$
\int_0^L|(D_b(y_r)-D_b(x))e|\,dr
\ge \frac{\beta}{CRm_\ell(b)}-s_*L.
$$

The difference of the two variational equations yields

$$
\begin{aligned}
D_b(y)-D_b(x)
&=\int_a^b D(b,s;y)\big[A_\ell(s,\Phi_s(y))\\
&\qquad-A_\ell(s,\Phi_s(x))\big]D_s(x)\,ds,
\end{aligned}
$$

where $A_\ell=\nabla\ell$ and $D(b,s;y)=D_b(y)D_s(y)^{-1}$. Its norm is at most $e^\Sigma$ times the time integral of actual strain-matrix variation between the particles. The missing finite compression can thus be traced to actual spatially varying deformation, but this need not yet be fine-scale deformation.

### The directional compressed-normal constraint

Retain the orientation discarded by the operator-norm weight. Define the transported material normal and the stretching of the initial line direction by

$$
n_r=\frac{D_b(y_r)^{-T}e}{|D_b(y_r)^{-T}e|},
\qquad h_r=|D_b(y_r)e|.
$$

The normal need not equal the tangent of the transported line. The identity $(D_b e)\cdot(D_b^{-T}e)=1$ implies $|D_b^{-T}e|\ge1/h_r$. Pulling the material covector through the actual Cauchy formula gives

$$
(\omega_\ell(b,\Phi_b(y_r))-e_b(y_r))
\cdot D_b(y_r)^{-T}e=\omega_\ell(a,y_r)\cdot e.
$$

Consequently

$$
\boxed{
\int_0^L
\frac{(|\omega_\ell(b,\Phi_b(y_r))\cdot n_r|-Q)_+^2}
{h_r^2}\,dr\le CR^4E_a^2.
}
$$

For $h_r\le\chi$ on the segment, the root-mean-square terminal normal component is at most $C\chi R^2E_a/\sqrt L+Q$. Large terminal vorticity can avoid this demand by lying tangent to the transported planes.

Let $\xi=\omega_\ell(b,\Phi_b(x))/\beta$ and define

$$
\gamma_\xi=\frac1L\int_0^L|\xi\cdot n_r|^2\,dr.
$$

This measures how strongly the compressed normals sample the central vortex direction. It need not be positive. Comparing the central vector with the actual terminal vectors and applying the preceding root-mean-square bound yields

$$
\boxed{
\begin{aligned}
\beta\sqrt{\gamma_\xi}
&\le C\chi R^2E_a/\sqrt L+Q\\
&\quad+C k m(b)d_*+C G_{q-C_0}(b).
\end{aligned}
}
$$

If the first three terms on the right are less than half the left, a consequential fine-gradient tail is necessary. This is a directional lower demand, not a universal cascade theorem. The same estimate with the last two terms replaced by $CRm_\ell(b)d_*$ holds for the band-limited low field itself.

### What is still needed

On fixed normalized A2 record slabs $R_n\to0$, $m\le1$ and the high block-gradient sum above any fixed normalized cutoff is small for a sufficiently small locked threshold. The displayed inequalities exclude compressed segments with sufficient surviving contrast or directional sampling, provided their forcing and line allowances are small. We do not assume nonzero coarse vorticity at every gradient record.

Finite energy does not bound the dimensionless line allowance $R_n^5 E_a^2/\beta^2$ uniformly: in normalized coordinates $E_a^2$ can be as large as order $K_n E_{\rm phys}^2/\nu^2$. Nor does volume preservation force normal diversity. With singular values $s_1\ge s_2\ge s_3>0$ and product one, $s_3\ge s_1^{-2}$, so the inverse-square operator weight in the magnitude estimate is at most the image arclength density. Strong stretching can make this weight small as compression increases. A family of compressed normals can also remain perpendicular to the vortex direction, making $\gamma_\xi=0$. These are limitations of the inequalities, not constructed singular Navier-Stokes solutions.

The next challenge is to show that recurrent actual vortex amplification cannot indefinitely avoid capturing weak material labels or sampling the vortex direction with compressed material normals. The evolution of the covectors and the width and curvature of the actual vortex tube provide a precise target; neither generic alignment nor a uniform long-time forcing bound may be assumed. The lower gradient demand has not yet been converted to a nonvanishing selector charge. A2 and locked-threshold calibration remain open; no independent certification.

**Support:** [Protected L5-70](https://github.com/grandchallenge/MATHSOLVE/blob/784ad1b2e993922081070e1682fbb24f30425481/work_packages/NS_CI_R014_A2_L5_70_C2_MATERIAL_CONTRAST_OBSTRUCTION.md).


## 30. L5-71: necessary circulation divergence and material flux reconstruction

A more geometric necessary condition does not require the compressed-normal diversity of L5-70. Circulation detects escaping deformation even at a gradient record not known to be dominated by vorticity.

### Circulation detects a Fourier annulus

For a solenoidal velocity $f$, let $C_f(\rho)$ be the supremum of the absolute circulation over all round circles of radius $\rho$, with arbitrary center and normal. By Stokes, this is the flux of $\omega_f=\nabla\times f$ through the corresponding planar disks.

For a fixed coordinate normal, the disk-average multiplier on the normal component of vorticity is the Fourier transform of the uniform unit disk in the transverse frequency variables scaled by $\rho$. It equals one at zero and is smooth and nonzero near zero. Choose a fixed sufficiently small $\alpha>0$ and $\rho=\alpha/2^q$. On an enlarged annular support the disk-average multiplier then has a smooth inverse with a uniformly bounded rescaled annular kernel. Applying this inverse and the annular inverse-curl gradient multiplier gives

$$
\|\nabla\Delta_q f\|_\infty
\le C2^{2q}C_f(\alpha/2^q).
$$

Only the three coordinate normals are needed. No global Riesz-transform supremum bound is used. Circulation is invariant under addition of a constant velocity. For a smooth low filtered velocity, its circle circulation is the convolution in circle center of the actual velocity circulation. The filtered supremum is therefore bounded by a fixed multiple of the actual one at the same radius.

### Necessary unbounded flux on shrinking circles

At the L5-68 gradient records use $M_n=\|\nabla u(t_n)\|_\infty$ and $K_n\asymp\sqrt{M_n/\nu}$. The quantitative escaping frequency $k_n=K_nr_n$ satisfies

$$
r_n^2\asymp C_2\delta_n+D_n^{-1/2},
$$

where $\delta_n$ is the normalized local selector expenditure and $D_n$ the preceding normalized classical history. Under A2, $r_n\to0$ and $k_n\to\infty$. At sufficient locked-threshold smallness the inner low field $w_n=S_{\log_2 k_n}u$ carries a fixed fraction of $M_n$. The buffered low field $\ell_n=S_{\log_2 k_n+d}u$ contains it.

Finite energy excludes the frequencies below a sufficiently small multiple of $(M_n/E)^{2/5}$ from carrying all that deformation. Apply the circle estimate to the remaining finite band of $\ell_n$, with the inner low filter. The squared frequencies sum geometrically:

$$
cM_n\le Ck_n^2\max_q C_{\ell_n}(\alpha/2^q).
$$

Hence there are actual round circles for the low and full velocities, not necessarily at the same center, with radii $\rho_n$ and circulation magnitudes satisfying

$$
\begin{aligned}
c/k_n&\le\rho_n\le C(E/M_n)^{2/5},\\
|\Gamma_n|&\ge cM_n/k_n^2\\
&\ge\frac{c\nu}{C_2\delta_n+D_n^{-1/2}}.
\end{aligned}
$$

Both radii tend to zero and both circulations diverge in units of viscosity. This conclusion does not require persistent vortex alignment or a uniform lower bound on normalized vorticity at the gradient records. In particular, a uniform bound on circulation over all sufficiently small round circles, together with A2 and the sufficient threshold comparison, would exclude a first singularity.

### Actual Kelvin transport

Orient a selected full-velocity circle positively and follow its spanning disk backward by the actual full material flow to a fixed earlier regular time $a$. Write $S_n(t)$ for the transported disk and $\Gamma_n(t)$ for its boundary circulation. The exact unforced Navier–Stokes Kelvin equation is

$$
\Gamma_n'(t)=\nu\int_{S_n(t)}\Delta\omega\cdot n\,dA.
$$

The pressure and kinetic-energy gradients integrate to zero. The viscous term is signed; no nonpositive sign is assumed. Define its accumulated positive part by

$$
P_n=\nu\int_a^{t_n}
\left(\int_{S_n(t)}\Delta\omega\cdot n\,dA\right)_+dt.
$$

The necessary circulation demand therefore gives

$$
\boxed{
\frac{c\nu}{C_2\delta_n+D_n^{-1/2}}
\le |\Gamma_n(a)|+P_n.
}
$$

The initial flux is bounded by initial vorticity supremum times transported disk area, or initial velocity supremum times boundary length. Initial energy does not bound circulation over arbitrary deformed loops. If the positive viscous input does not account for the demand, the initial material surface must have increasingly large area or boundary length. Volume preservation bounds the area expansion of backward material transport by $\exp(\int_t^{t_n}\|\nabla u\|_\infty ds)$: the cofactor of the inverse deformation equals the transpose of the forward deformation. Thus the geometric alternative has a quantitative inverse-strain requirement, but the strain clock is not the A2 selector clock.

### Coherent low-vortex flux is approximately inherited

Use a fixed buffered low field on one record slab, with the exact forced Euler equation of L5-69. Follow a terminal round disk of radius $\rho$ backward by its own low-field flow, not the full velocity flow. The Kelvin defect is bounded by

$$
|\Gamma_\ell(b)-\Gamma_\ell(a)|\le\pi\rho^2 Q,
$$

where $Q$ is the area-weighted curl-force integral of L5-70. It is small on fixed normalized record slabs for sufficiently small threshold and tolerance.

If a terminal center has vorticity magnitude $\beta>0$, orient the disk along that vorticity and choose $\rho=\alpha_1\beta/(Rm_\ell(b))$ with small fixed $\alpha_1$, where $R$ bounds the low support and $m_\ell=\|\nabla\ell\|_\infty$. The band-limited vorticity derivative estimate ensures flux density at least $3\beta/4$ throughout this disk. Hence

$$
\begin{aligned}
\Gamma_\ell(b)&\ge3\pi\rho^2\beta/4,\\
\frac{|\Gamma_\ell(b)-\Gamma_\ell(a)|}{\Gamma_\ell(b)}
&\le4Q/(3\beta).
\end{aligned}
$$

For normalized $\beta$ bounded below and $R\to0$, the physical circulation diverges at least as $c\nu R^{-2}$. If $Q\le\beta/4$, at least two thirds of this terminal circulation was already present on the transported initial loop. The initial loop need not be round. The relative defect estimate need not apply to every circle in the strain-based detection theorem, because its average vorticity may be small.

A coherent transverse section with flux density at least $c\beta$ has area radius divided by the vorticity-based viscous length bounded by $C\sqrt{|\Gamma|/\nu}$. Stretching a fixed bounded-flux coherent tube therefore cannot by itself produce the diverging relative width of the strong escaping vortex. New material circulation must be recruited or produced. This does not assume nested record-dependent loops, a single tube spanning all records, or small cumulative force error over changing filters.

The remaining obligation is to bound both initial material flux recruitment and positive viscous flux production by a common A2 resource. Neither has been controlled here. No universal lower cascade theorem, independent certification or A2 closure.

**Support:** [Protected L5-71](https://github.com/grandchallenge/MATHSOLVE/blob/5399ececc1b18aa81546f977253bd4435a7d5f6b/work_packages/NS_CI_R014_A2_L5_71_C2_CIRCULATION_RECONSTRUCTION.md).


## 31. L5-72: perimeter-normalized circulation inheritance and material occupancy

The material flux alternative of L5-71 can be sharpened by selecting circulation relative to perimeter. This permits control of the actual total viscous circulation variation, including its positive part, over a growing terminal window.

### The growing record interval

Use the gradient-record normalization of L5-66 and L5-68, with $M_n=\|\nabla u(t_n)\|_\infty$, dyadic $K_n\asymp\sqrt{M_n/\nu}$, normalized velocity $v_n$, and elapsed normalized history $D_n$. Its gradient is bounded by one throughout the preceding history and its terminal gradient exceeds one quarter. Write $L_n(s)=\Lambda(t_n+s/(\nu K_n^2))/K_n$. Choose the growing window $B_n^*=\sqrt{D_n}$ and define

$$
\delta_n^*=\int_{-B_n^*-1}^0 L_n(s)^2\,ds.
$$

Its physical length tends to zero and the interval approaches the hypothetical singular time, so A2 implies $\delta_n^*\to0$. The L5-68 proof uses only a preceding unit margin for the good-time argument and the elapsed heat time $D_n-B_n^*$. Its constants do not grow with the slab length. Choose the escaping dyadic cutoff $r_n$ with

$$
r_n^2\asymp C_2\delta_n^*+D_n^{-1/2}.
$$

Then $r_n\to0$ and the physical frequency $k_n=K_nr_n\to\infty$. Under the same sufficient locked-threshold comparison and fixed small tolerance, the inner low field carries a positive fraction of the terminal gradient.

Independently of threshold smallness, the record gradient bound and the L5-66 moving-frame heat estimate give a uniform second-derivative bound on this entire growing window. Indeed the negative annular indices contribute at most $C\sum_{q<0}2^q$, while the positive indices contribute the summable initial heat terms and $C\sum_{q\ge0}2^{-q}$. Bernstein and differentiated reconstruction give

$$
\sup_{-B_n^*\le s\le0}\|\Delta v_n(s)\|_\infty\le C.
$$

### A stronger circulation detector

Write $C_u(\rho)$ for the maximum absolute circulation over round circles of radius $\rho$ at the record. The L5-71 disk-average inverse and the same finite-energy lower cutoff give, in the intermediate physical band,

$$
\begin{aligned}
c M_n&\le C\sum_q\lambda_q^2 C_u(\alpha/\lambda_q)\\
&\le Ck_n\max_q\{\lambda_q C_u(\alpha/\lambda_q)\}.
\end{aligned}
$$

This time the geometric sum is of $\lambda_q$, not of its square. A near-maximizing actual circle can therefore be oriented positively so that, with physical radius $\rho_n$ and circulation $\Gamma_n(t_n)$,

$$
\begin{aligned}
c/k_n&\le\rho_n\le C(E/M_n)^{2/5},\\
\Gamma_n(t_n)/(2\pi\rho_n)&\ge cM_n/k_n,\\
\Gamma_n(t_n)&\ge cM_n/k_n^2.
\end{aligned}
$$

In normalized coordinates let $g_n=\Gamma_n/\nu$ and let $l_n$ denote material perimeter, equal to $K_n$ times physical perimeter. Then $g_n(0)/l_n(0)\ge c/r_n$ and $g_n(0)\ge c/r_n^2$. No lower bound on the normalized average vorticity of the disk or alignment hypothesis is needed.

### Negligible total viscous variation

Transport this same circle backward by the full actual velocity. Exact Kelvin differentiation is a boundary integral,

$$
g_n'(s)=\oint_{C_n(s)}\Delta v_n(s)\cdot dy.
$$

The tangent variational equation and the gradient record bound give $l_n(-\tau)\le l_n(0)e^\tau$. Thus the actual total absolute variation is bounded by

$$
\int_{-\tau}^0|g_n'(s)|\,ds
\le C l_n(0)(e^\tau-1).
$$

This uses two velocity derivatives and the perimeter, rather than three velocity derivatives and the spanning area. Choose

$$
B_n=\tfrac12\log(1/r_n).
$$

It tends to infinity, lies in the larger window, and its physical duration tends to zero. The perimeter-normalized detector gives

$$
\boxed{
\frac{\int_{-B_n}^0|g_n'(s)|\,ds}{g_n(0)}
\le C\sqrt{r_n}\longrightarrow0.
}
$$

Consequently all but a vanishing fraction of the selected circulation is inherited throughout this growing window, not merely on a fixed normalized slab. This controls positive viscous production as well as net change. Uniformly for $0\le\tau\le B_n$,

$$
g_n(-\tau)/l_n(-\tau)\ge c r_n^{-1}e^{-\tau}.
$$

All these predecessor material loops also have shrinking physical perimeter. Indeed $r_n\ge cD_n^{-1/4}$ and $D_n$ is comparable to $M_n$, so

$$
\begin{aligned}
\operatorname{length}_{\rm phys}(C_n(-\tau))
&\le C(E/M_n)^{2/5}r_n^{-1/2}\\
&\le C' M_n^{-11/40}.
\end{aligned}
$$

The disk areas shrink as well, since the inverse-flow area distortion is bounded by $e^\tau$ by volume preservation. This does not bound loop size backward to a common regular time; the beginning of the growing window still tends to the terminal time.

### Selector occupancy weighted by material perimeter

Set $E_n=\sqrt{K_n}E/\nu$. The actual selector-low velocity has supremum bounded by $CE_n L_n(s)^{3/2}$. Each strict-high annular velocity has both the threshold bound $c_0 2^q$ and the inverse-gradient bound $C2^{-q}$. Their minimum sums geometrically, including the rescaling of the original inhomogeneous bottom. Hence

$$
\|v_n(s)\|_\infty
\le C E_n L_n(s)^{3/2}+C\sqrt{c_0}.
$$

The normalized circulation per perimeter is no larger than this velocity supremum. It follows on the selected growing window, using the inherited positive circulation and its diverging perimeter ratio, that

$$
\boxed{
\begin{aligned}
\int_{-B_n}^0 L_n(s)^2\,ds
&\ge c E_n^{-4/3}g_n(0)^{4/3}\\
&\quad\times\int_{-B_n}^0 l_n(s)^{-4/3}\,ds.
\end{aligned}
}
$$

This is a direct lower bound on the actual A2 resource involving the SAME material loop throughout. There is no multiple counting of different loops. The pointwise envelope from worst-case perimeter expansion is

$$
L_n(-\tau)^2\ge
c E_n^{-4/3}r_n^{-4/3}e^{-4\tau/3}.
$$

Its time integral is bounded below but does not grow proportionally to the window length. Together with the cutoff relation and negligible history floor it recovers the $M_n^{-1/5}$ record charge of L5-68, not a stronger regularity exponent. The integral with the actual perimeter retains the benefit of improved geometry if it can be proved.

The remaining obligation is long-history material recruitment: bound circulation on the shrinking predecessor loops, or prove enough inverse-perimeter occupation to force nonsummable selector expenditure. Viscous production before the selected window is not excluded. The natural record deformation clock is not the integrated actual strain clock; neither is automatically the selector clock. No nested family of record loops or uniform material geometry bound is assumed. Locked threshold calibration and A2 remain open; no independent certification.

**Support:** [Protected L5-72](https://github.com/grandchallenge/MATHSOLVE/blob/fc3cbc5215d3078d4f8e7f386efa521af6cf757f/work_packages/NS_CI_R014_A2_L5_72_C2_PERIMETER_CIRCULATION_INHERITANCE.md).


## 32. What would count as success?

| Dependency | State | What would discharge the remaining debt? |
| --- | --- | --- |
| Selected unforced whole-space packet extraction | Open | Derive the scalar coefficients, normalizations and residual from actual selected dynamics, or prove a different whole-space mechanism |
| Compression ledger | Exact within the frame | Control expansion and signed phase source, or show that their absorption incurs another cost |
| Fixed-band reconstruction | Conditional | Obtain uniform upper mass, positive lower $D_4$ and sixth-moment/tightness control; uniform finite $h$ transfer and measurable-time LP reconstruction |
| Absolute occupation budget | Sufficient, not necessary | A selected-dynamics estimate, or use the signed envelope instead |
| Escape at varying scales | Uniform scalar reconstruction; actual whole-space persistence under a separate initial global coherence contract | Derive selected local coherence and interference control, or a charge for its failure; control scale/time and packing |
| Local nonlinear interference | Actual perimeter-normalized circulation inheritance over growing record windows; perimeter-weighted selector occupancy | Calibrate threshold; control long-history material recruitment and inverse-perimeter occupation |
| Summing episodes | Open | A selection/packing argument avoiding double counting and ensuring a non-summable charge for the obstructing activity |
| A2 and the universal critical estimate | Open | Complete the above PDE bridge without assuming a stronger regularity criterion; supply the applicable continuation/correspondence theorem |

The foundation profile here is classical real and complex analysis, smooth periodic scalar functions and ODE flows, positive measures, Fourier analysis, and classical parabolic mild and Sobolev stability estimates. Whole-space finite-energy Leray–Hopf solutions constitute a different carrier and solution class; the map from them to this scalar construction is not established. The mathematical support is analytic derivation and exact countermodels within their stated classes, internally reviewed and admitted to MATHSOLVE, not a formal proof or independent MATHCERT certification. The protected proof packages govern the exact statements; see the [domain master plan](https://github.com/grandchallenge/MATH-PROGRAMME/blob/main/DOMAIN_02_NAVIER_STOKES_CRITICAL_INTEGRABILITY_MASTER_PLAN.md), [canonical tracker](https://github.com/grandchallenge/MATH-PROGRAMME/issues/55) and [active L5 tracker](https://github.com/grandchallenge/MATHSOLVE/issues/59).

**First executable step:** calibrate the locked threshold and investigate long-history material recruitment of the inherited circulation on shrinking predecessor loops. Seek an inverse-perimeter occupation estimate strong enough to contradict A2; the worst-case exponential perimeter bound still recovers only the classical exponent. A2 remains open.
