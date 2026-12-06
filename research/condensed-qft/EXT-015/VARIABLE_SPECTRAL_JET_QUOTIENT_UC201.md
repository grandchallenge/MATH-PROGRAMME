# EXT-015 follow-on / UC201 — the liquid variable-source jet quotient at a shared collision

**Candidate theorem.** At the marked quadratic crossing with an actual transverse continuation, calibrated joint tests recover every weighted normal jet of a smooth compact-spectrum source coefficient. On a fixed frequency stage the resulting quotient by flat germs is the full liquid jet array, including on profinite parameter families. Each tested downstream Gaussian tangency through the same crossing factors through it. The quotient and calibrated measurements agree under adapted changes of the ordinary collision coordinates.

## 1. Actual source stage and observation

Use the quadratic crossing and labelled slope pairs of [UC195](MIXED_SPECTRAL_READOUT_AND_SHARED_CONTRACTIONS_UC195.md), blob b1a4bf56c06c19660c1846973c613c50edc12d82, and the fixed-spectrum transverse comparison of [UC198](TRANSVERSE_SPECTRAL_RECOVERY_UC198.md), blob 408d196b86e1c77776b041392f7fcc31d77f542d. Keep $a$ as a joint real parameter and $v$ as the difference of the marked transverse slots before their contraction. The designated differences are $a^2-v^2$ and $v$ or another fixed $v^q$, with positive integer $q$. Use separated centers for the pairs so that cross differences are units. Fix a compact ordinary patch containing a neighborhood of $(0,0)$ and smooth cutoffs equal to one there. The original signed slope contraction is the marked Gaussian multiplier with its fixed sign.

Let $E$ be the real Banach stage of frequency distributions in the dual of $C^m(I)$ with prescribed compact support in the interior of the fixed interval $I$, with conjugation and reflection fixing the distribution. Support and reality are closed conditions. The input is $\mu(a,v)$ smooth into $E$, supported in the fixed ordinary patch, with the standard derivative seminorms. In the ordinary positive-regulator pairing its primitive factor is

$$
f(a,v)=\left\langle\mu(a,v),|v|^{i\tau}\right\rangle .
$$

The value on the measure-zero wall can be assigned arbitrarily. The factor is locally integrable since its absolute value costs at most the fixed source seminorm times $(1+|\log|v||)^m$. A fixed compact independent hidden distribution may be carried in a separated spectator slot as in UC195. In that case the estimates below are taken before pairing it. Observations recover the compared joint coefficient after that pairing.

The calibrated observation is an actual test of the first retained record with its two surviving slope jets. Choose smooth compact tests $\xi,\chi$, with $\chi$ supported in a fixed short positive interval about $1$. At fixed $a$ use the twice primitive on the physical slot difference

$$
W_\epsilon(a,v)=\int_0^v (v-u)\,\kappa_\epsilon(u)\,
                  \xi(a/\sqrt\epsilon)\chi(u/\epsilon)\,du.
$$

For negative $v$, the integral has its ordinary oriented meaning. Insert $W_\epsilon(a,x_4-x_3)$ as the physical test, multiplied by compact slot cutoffs identically one on a neighborhood of the retained supports. The surviving labelled slope derivatives give $-\partial_v^2 W_\epsilon$, since the slot difference is $x_4-x_3$. The compact cutoffs have no derivatives on those supports. The negative sign combines with the first slope sign to give the unsigned weighted Gaussian expression below. This is an observation using the two surviving jets. Multiplying the ordinary Wick test by the scaled cutoff directly would add two Leibniz terms to the required derivative.

On the compact physical test domain, every needed mixed derivative of $W_\epsilon$ is bounded by a fixed regulator power, using the integral over a bounded segment and the scaled derivatives of its integrand. Thus its use as a physical probe preserves the tested rapid relation of [126](COMBINED_PARAMETER_LIQUID_REALIZATION_126.md), blob 5b05c6147d237ca1d22e4dcbce9262b0f038c163, on an actual first retained family carrying that relation. All tested positive-regulator integrals in this theorem use the full such family before the calibrated observation.

## 2. Recovery of all weighted source jets

Put $t=\log(1/\epsilon)$ and $s=\sqrt\epsilon$. Set $a=s x$, $v=s^2 y$ in the calibrated observation and multiply by $\epsilon^{1/2}$. For small enough positive regulator its compact tests lie on the plateau of the physical cutoffs. Up to the two slope signs, which multiply to plus, the observation is

$$
\int \xi(x)\chi(y)\kappa_1(x^2-s^2y^2)\kappa_1(y)
  \left\langle\mu(sx,s^2y),e^{-it\tau}y^{i\tau}\right\rangle\,dx\,dy .
$$

Tested spectator factors can be kept independently. The source has an ordinary Banach-valued Taylor formula, which, on the fixed compact supports of the normalized tests, gives

$$
\mu(sx,s^2y)=\sum_{i+2j\le N}s^{i+2j}x^i y^j\mu_{ij}
       +O_E(s^{N+1}),
\qquad
\mu_{ij}=\frac{\partial_a^i\partial_v^j\mu(0,0)}{i!j!}.
$$

To see the remainder, take the ordinary Taylor formula through total degree $N$, and delete the monomials of higher weighted degree after scaling. Test the stage norm using the first $m$ frequency derivatives. Pairing each remainder against the frequency exponential on the compact positive $y$ support costs at most $C(1+t)^m$. Also Taylor expand the smooth scaled Gaussian in powers of $s$, with no negative powers. Thus each observed family has a full series in nonnegative powers of $s$ with compact-spectrum Fourier coefficients, an error $O(s^{N+1}(1+t)^m)$ at a fixed truncation and continuous bounds in finitely many fixed source and test seminorms. One-sided spectral uniqueness from [UC183](COMPACT_SPECTRAL_COLLISION_RECORDS_UC183.md), blob c78a4d532523ff6fbb6be960960e93404021efcb, identifies each coefficient on the evaluated families and their rapid classes.

At a given weight $\ell=i+2j$, subtract the terms involving lower source jets and positive-order Gaussian Taylor factors. The remaining compact frequency coefficient for any chosen normalized test is

$$
\int \xi(x)\chi(y)\kappa_1(x^2)\kappa_1(y)y^{i\tau}
       \left(\sum_{i+2j=\ell}x^iy^j\mu_{ij}(\tau)\right)\,dx\,dy .
$$

The $x$ exponents in this sum are distinct. Choose a smooth nonnegative compact bump contained in an interval of nonempty interior. Its Gram matrix of those powers of $x$ with weight $\kappa_1(x^2)$ is positive definite, since a polynomial vanishing on such an interval is zero. Linear combinations of the bumped powers give tests $\xi$ dual to any one of the listed powers. Choose $\chi$ nonnegative and nonzero with support sufficiently close to $1$ that $\cos(\tau\log y)>1/2$ on the prescribed compact frequency support. The remaining multiplier

$$
\tau\longmapsto\int\chi(y)y^j\kappa_1(y)y^{i\tau}\,dy
$$

then has strictly positive real part there. It is therefore invertible on the fixed compact support as a smooth multiplier of distributions. This recovers the corresponding $\mu_{ij}$. Testing with the real conjugation convention uses the same real test family and the conjugation-invariant inversion. Starting at weight zero and repeating this finite triangular step recovers every jet. Each finite step is continuous on the tested coefficient spaces. The recovered jets are independent of the auxiliary dual tests by the formula and uniqueness. In particular a difference is flat exactly when its complete calibrated observation family is derivative-rapid, using the forward estimate below for flat sources.

## 3. Liquid quotient and flat errors after both edges

With $K$ the fixed compact ordinary support, the continuous jet map

$$
C^\infty_K(\mathbb R^2,E)\longrightarrow\prod_{i,j\ge0}E
$$

uses the displayed normalized derivatives. Its kernel is the closed flat subspace. It is surjective on every profinite test with its actual compact coefficient topology. To prove this, take a continuous compact family of jet arrays. Group them by ordinary degree $n=i+j$, and form the prescribed homogeneous degree $n$ polynomial. Each degree has a uniform finite coefficient bound over that compact family. Multiply its polynomial by a fixed smooth cutoff rescaled to radius $\delta_n$ inside $K$, equal to one around zero. For derivative order $r$, its seminorm is bounded by the coefficient bound times $C_{n,r}\delta_n^{n-r}$. For $n$ large choose one radius for the whole family so that this is at most $2^{-n}$ for every $r\le n/2$. With finitely many low orders handled individually, the series converges uniformly on the family in each smooth seminorm, varies continuously into the fixed smooth stage, and has exactly the requested jets. If smooth real parameters are included, choose the radii using in addition the first $n/2$ derivative bounds on the first $n$ parameter compacts. This gives the corresponding local smooth lifts.

These spaces are complete Hausdorff locally convex spaces, with the underlined liquid realizations of [105](GAUSSIAN_WICK_COLLISION_NORMAL_FORM_105.md), blob a8ce66ff0edec33e2aff299550fca2089d671033. The compact-family lifting proves surjectivity on the actual profinite tests. The kernel is exactly the flat subspace on those tests. Since the liquid heart is closed under the indicated kernels and cokernels in condensed vector spaces, this identifies the quotient with the underlined product of the fixed stages. [Clausen–Scholze, Theorem 3.11](https://arxiv.org/pdf/2605.11731#page=28) The construction chooses radii on each compact family.

For every fixed positive integer $q$, equality of the jets yields a derivative-rapid difference after the two actual marked kernels $\kappa_\epsilon(a^2-v^2)$ and $\kappa_\epsilon(v^q)$. It also does so for their fixed tested derivative controls on the common source chart. Choose $0<\theta<\min(1/2,1/q)$. In the region $|a|+|v|\le\epsilon^\theta$, flatness of every fixed derivative of the source coefficient gives arbitrary powers of $\epsilon^\theta$. The frequency test costs only $(1+|\log|v||)^m$, with uniform integrability of this weight in $v$. Every fixed derivative of the scaled kernels and tests contributes at most a finite loss in powers of the regulator. In the complementary region one of the two rapidly decaying kernels supplies an arbitrary power: when $|v|\ge\epsilon^\theta/4$, the second edge has scaled difference growing like $\epsilon^{q\theta-1}$, and otherwise $|a|>3\epsilon^\theta/4$ and the first has scaled difference growing at least like $\epsilon^{2\theta-1}$. Fixed derivatives of Gaussians have the same decays, and the same argument covers a fixed Schwartz chart test on the second scale with its fixed power shifts. The split is used only to estimate the integrals after differentiation. Thus it gives actual uniform mixed rapid tests, including compact $a$ parameter derivatives and physical slot tests at fixed finite orders, with the cutoffs held fixed.

Consequently the full array determines the indicated tested doubly localized histories on the source stage, with the original rapid law. Actual marked Gaussian operations obey their ordinary positive-regulator orderings, and the factorization respects those identities. General chart-only tests descend through equality of recovered source jets on this chart. The claim on equivalence of evaluated physical families is for the actual physical operations and for the calibrated transverse tests of Section 1.

## 4. Adapted joint-coordinate changes

Consider an ordinary smooth change near the origin of the form $a'=A(a,v)$ and $v'=vV(a,v)$, where $A(0,0)=0$ and the map is a diffeomorphism with $V(0,0)\ne0$. Keep a possible independent hidden spectator coordinate fixed. The two weighted filtrations agree: by smooth division $A=aU+vW$ with $U(0,0)\ne0$, and the inverse has the same adapted form. Thus substitution cannot lower the order determined by weights $1,2$. Under the density transformation the source coefficient in the new chart is the pullback of $\mu$ times the ordinary Jacobian and the smooth spectral factor $|V|^{-i\tau}$. This follows by writing $|v|^{i\tau}$ in terms of $|v'|^{i\tau}$. Its derivatives are continuous on the fixed compact frequency stage. The transformed jet maps are finite at each weighted order, with an inverse from the inverse change. The cocycle identity follows directly from the multiplication of the Jacobians and of the positive absolute units.

For the new adapted chart, use the same fixed-a primitive with the integrand weights evaluated at the new coordinates of $(a,u)$. Smooth extension of the local weights and the fixed physical slot cutoffs give the same polynomial bounds. Thus the initial slope pairing gives exactly the new joint test multiplying the pulled actual kernels. In the transverse scaling $a'=s x, v'=s^2 y$, the functions $a/s$ and $v/s^2$ pulled back by the inverse are smooth at $s=0$, with leading values $\alpha x$ and $\beta y$ for nonzero constants $\alpha,\beta$. This follows from the same adapted form of the inverse. The leading two scaled kernels are then $\kappa_1(\alpha^2x^2)$ and $\kappa_1(\beta y)$, which stay positive on the compact tests. Their positive-order Taylor factors affect only lower source terms in the inductive subtraction. The same moment Gram argument and the small support in $y$ prove recovery in the new chart. Realization of an actual changed joint family here is by ordinary joint test substitution. For changes preserving the external parameter role, the polynomial estimates of the physical row tests also apply directly. Thus the quotient for these adapted charts identifies the same localized two-kernel source information, with its explicit twisted transition.

## 5. Hostile controls and scope

The bare scalar transverse Gaussian output without its calibrated normal tests can miss the jets. Take an even cutoff in $v$ and the odd coefficient $v\delta_0$ near the collision. At each fixed $a$ both designated Gaussian factors are even in $v$, so the scalar integration vanishes identically. A twice-primitive calibrated test formed from a nonnegative $\chi$ supported at positive $v/\epsilon$ detects the first derivative in $v$. Its weight-two moment in the $y$ direction is $\int y\chi(y)\kappa_1(y)\,dy>0$. This verifies the need to keep the earlier slot data for the chart observation. On the other hand a smooth source supported near a point of the first collision line away from the common origin is flat at the common origin. Its first contraction alone can have a nonzero limit by the ordinary submersion coordinate there. It is rapidly suppressed after the second localizing edge.

The quotient is for the fixed localized two-kernel comparison, including variable spectral coefficients, precise higher tangencies, and the stated adapted chart transitions. The original intermediate record keeps its ordinary data away from the common origin. The gluing problem for several overlapping collision strata needs the corresponding regular Wick sector and compatible jets along the other strata. This is separate from identifying the exact fixed-stage quotient at this chart.
