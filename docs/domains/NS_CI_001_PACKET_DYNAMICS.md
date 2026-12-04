---
hide:
  - navigation
---

# Where does the compression go?
 
*The mathematical development of NS-CI-001, from the moving packet to the escaping frequency.*

!!! info "Research status · 4 December 2026 · through L5-49"
    **Supported:** exact identities, conditional reconstruction estimates and smooth countermodels in a one-dimensional scalar normal form; an exact periodic Navier–Stokes shear used as a calibration. **Open:** extraction and control of these packets in selected unforced whole-space three-dimensional Navier–Stokes, and the restricted A2 theorem. The MATHCERT qualification is interface-only, not independent certification of the analytic results below. Read the [accessible research guide](NS_CI_001_RESEARCH_GUIDE.md) for the starting question and exercises; follow [MATHSOLVE #59](https://github.com/grandchallenge/MATHSOLVE/issues/59) for the live frontier.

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
| physical length of the arc | $\varepsilon^2|I|$ |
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

## 8. The next question: follow the escaping scale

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

## 9. What would count as success?

| Dependency | State | What would discharge the remaining debt? |
| --- | --- | --- |
| Selected unforced whole-space packet extraction | Open | Derive the scalar coefficients, normalizations and residual from actual selected dynamics, or prove a different whole-space mechanism |
| Compression ledger | Exact within the frame | Control expansion and signed phase source, or show that their absorption incurs another cost |
| Fixed-band reconstruction | Conditional | Obtain uniform upper mass, positive lower $D_4$ and sixth-moment/tightness control; uniform finite $h$ transfer and measurable-time LP reconstruction |
| Absolute occupation budget | Sufficient, not necessary | A selected-dynamics estimate, or use the signed envelope instead |
| Escape at varying scales | Exact scalar obstruction; charge open | Actual threshold-violating LP amplitude with duration and constants uniform in the escape parameter |
| Summing episodes | Open | A selection/packing argument avoiding double counting and ensuring a non-summable charge for the obstructing activity |
| A2 and the universal critical estimate | Open | Complete the above PDE bridge without assuming a stronger regularity criterion; supply the applicable continuation/correspondence theorem |

The foundation profile here is classical real and complex analysis, smooth periodic scalar functions and ODE flows, positive measures and Fourier analysis. Whole-space finite-energy Leray–Hopf solutions constitute a different carrier and solution class; the map from them to this scalar construction is not established. The mathematical support is analytic derivation and exact countermodels within their stated classes, internally reviewed and admitted to MATHSOLVE, not a formal proof or independent MATHCERT certification. The protected proof packages govern the exact statements; see the [domain master plan](https://github.com/grandchallenge/MATH-PROGRAMME/blob/main/DOMAIN_02_NAVIER_STOKES_CRITICAL_INTEGRABILITY_MASTER_PLAN.md), [canonical tracker](https://github.com/grandchallenge/MATH-PROGRAMME/issues/55) and [active L5 tracker](https://github.com/grandchallenge/MATHSOLVE/issues/59).

**First executable step:** take the L5-49 plateau and its finite $h$ profile as the bounded input. Derive a varying-scale Fourier mass-to-coefficient bound that retains the dependence on $\varepsilon,h$ and carrier amplitude. The completion test is a uniform threshold inequality for a reconstructed physical shell on a set of times of the required measure, or an explicit separator showing which additional normalization or packet structure is indispensable. Only then is a scale-independent charge available for the later selected-PDE and packing obligations. No A2 or regularity claim is made.
