# CSM-G2-WP56 — autonomous observable algebras, composition defect and operational memory

Internal analytical candidate. WP55 research #4162 and public #4163 verified merged at 685e4e3aca85b3f8f1a49175728b7bfaa784d828 and f6a0524f24a16139776fce7b7196a6825efe3691; live heading/figure verified capture 91b84e8ab78e4bf8ac1a87ba8a365eef. Protected base 1396b13442d192595e1a48e263ae7b6fad7ba8fa. Extends the scalar WP55 criterion to a full retained finite observable algebra and bounded adaptive prediction. No originality, independent certification or G2/G3 promotion.

## 1. Retained algebra and exact composition defect

Let X be a finite state space with strictly positive equilibrium law pi, autonomous reversible Markov evolution T_t=exp(-tL) on real L2(pi), L self-adjoint nonnegative. Let c:X->Y be a deterministic retained variable with each fiber nonempty. The retained algebra A consists of every real function of c, including constants and products. Its orthogonal projection P is conditional expectation given c; write Q=I-P. This is crucial: an arbitrary predictive linear span need not be an algebra, and multiplication by a retained likelihood need not preserve it.

On A the compressed operator S_t=P T_t P is a self-adjoint, positivity-preserving, constant-preserving contraction. In retained coordinates it is precisely the equilibrium conditional transition kernel Pr(c(X_t)=y'|c(X_0)=y). It is a stochastic kernel at each t, but these kernels need not constitute a semigroup.

Using T_(t+s)=T_t T_s, insert I=P+Q:

$$
S_{t+s}-S_tS_s=P T_t Q T_s P.
$$

In particular reversibility gives the exact positive composition defect

$$
\boxed{S_{2t}-S_t^2=(Q T_t P)^*(Q T_t P).}
$$

Define epsilon(t)=||Q T_t P||_(2->2). Then ||S_2t-S_t^2||=epsilon(t)^2, and ||S_(t+s)-S_t S_s||<=epsilon(t)epsilon(s). This measures squared Hilbert-space leakage of the retained functions, not entropy or a bit count.

For finite reversible continuous-time systems, the following are equivalent:

- The generator maps A into A (equivalently Q L P=0).
- The microscopic transition maps A into A at every time.
- S_t is a Markov semigroup on Y.
- The composition defect S_2t-S_t^2 vanishes at ONE positive t.
- The full retained three-time law at 0,t,2t is the stationary Markov law constructed from the two-time kernel S_t, for ONE positive t.

The first two follow by differentiation and power series. The third implies the fourth. The fourth implies invariance of A under T_t by the positive factorization. Since T_t is self-adjoint with strictly positive finite spectrum and x->exp(-t x) is injective, L is a polynomial in T_t by interpolation on its distinct eigenvalues. Thus A is invariant under L. For the last equivalence use the three-time witness below. Invariance means that for every microscopic input the transition law of the retained state depends only on its retained value (strong lumpability); by multiplying retained likelihoods and composing kernels it also gives exact adaptive prediction for every microscopic prior whose pushforward is used. This is WP50's exact instrument commutation for state evolution and retained observations. It does not apply to observations whose likelihood reads an eliminated variable.

## 2. Memory can be observed in a three-time experiment

Under stationary reversible dynamics, past and future at 0 and 2t are conditionally independent given X_t, and the expectation of a retained function f of either endpoint given X_t is T_t f(X_t). Conditioning only on Y_t=c(X_t) therefore gives

$$
\mathrm{Cov}(f(Y_0),f(Y_{2t})\mid Y_t)
=\mathrm{Var}(T_t f(X_t)\mid Y_t).
$$

Here f denotes its lifted function on X as necessary. Averaging gives

$$
\mathbb E\mathrm{Cov}(f(Y_0),f(Y_{2t})\mid Y_t)
=\|Q T_t f\|_2^2
=\langle f,(S_{2t}-S_t^2)f\rangle.
$$

Let P_3 be the actual stationary three-time retained law; let Q_3 be the reset reference with initial pushforward equilibrium and two successive S_t transitions. Both have identical adjacent two-time laws. The difference of their endpoint product expectations equals the displayed nonnegative defect. For an indicator f=1_D of a retained event D, the product is an event indicator; hence

$$
\mathrm{TV}(P_3,Q_3)
\ge \|Q T_t 1_D\|_2^2.
$$

Since their histories (Y_0,Y_t) have the same law, this joint TV is EXACTLY the actual-history mean conditional TV of predicting Y_(2t) given both previous values versus using S_t(Y_t) alone. Thus a positive defect produces an operational prediction failure even without postselecting a rare history. If all such indicator defects vanish then every basis indicator is invariant under T_t and the whole algebra closes. This proves the remaining exact equivalence in Section 1. A single exponential covariance of a chosen observable is not enough: its indicator functions and nonlinear products must also pass the test.

## 3. From leakage to bounded adaptive prediction

The following finite bound applies even if S_t is not a semigroup. Start with a microscopic prior of density g relative to pi with ||g||_2<=G; the reference starts from its retained pushforward. The first observation time is deterministic conditional on a common independent policy seed (a prior unobserved wait can be included by contraction on g). Subsequent times and retained observation channels may be chosen causally from earlier finite-alphabet labels. Each chosen channel is a normalized probability kernel depending only on the current retained value; observation noise is fresh conditional on the hidden path. The physical generator is autonomous (no feedback). At most q actual readings including the target, alphabet size at most a, padded with a dummy label to fixed q. All gaps belong to an admitted interval or set I. Fix a seed and a complete word. Its action metadata and physical times are then deterministic. Its likelihood is a product of multiplication operators M_i by the chosen label likelihoods, alternating with T_(t_i), applied to 1. Each M_i has norm at most one and preserves A; it commutes with P. The reset reference uses S_(t_i) once per selected gap, not at every microscopic time.

Replace the propagators from the rightmost one toward the left, or telescope the products with all already-replaced suffixes in A. The difference T_t-S_t on a retained suffix is Q T_t P, so each replacement costs at most G epsilon(t). The word probability difference is at most G sum_i epsilon(t_i). This uses the prior norm and fixed-word deterministic times, not stationarity of an adaptively selected state. Summing all complete words gives

$$
\mathrm{TV}(P_{\rm word},Q_{\rm word})
\le \min\{1,\tfrac12(a+1)^q G(q-1)
\sup_{t\in I}\epsilon(t)\}.
$$

With stationarity G=1. The bound is independent of the cardinality of the potential time/action menu but can be pessimistic in actual depth; no growing-depth claim. It also covers known action and target metadata reconstructed from the word and seed. WP50's conditional triangle argument bounds mean conditional TV of the chosen terminal label given its actual history by twice the joint TV (capped at one), with arbitrary reference conditional on reference-null histories. No minimum evidence is needed; no uniform rare-history assertion is made. This reset comparator is an experiment-dependent composition of stochastic kernels. To promote it to a single autonomous physical law one must establish semigroup closure or convergence to such a law.

The estimate generalizes to a sequence of finite partitions and generators, even with growing state dimension, if the leakage bound is uniform and the admitted word count remains bounded. For all-priors uniform approximation, an L2 norm estimate with bounded G is not enough if microscopic priors can concentrate on arbitrarily rare states.

## 4. Matrix scale criterion for a genuinely autonomous limiting law

Now take a sequence of irreducible finite reversible systems, with a fixed finite retained alphabet Y of d labels and equilibrium probabilities p_n(y)->p(y)>0. Identify their retained Hilbert spaces with real Euclidean d-space by the isometry U_n which sends a vector v to the function v(c_n(x))/sqrt(p_n(c_n(x))). Thus P_n=U_n U_n*. Let L_n denote the generator at the chosen physical time scale, and define

$$
A_n=U_n^* L_n U_n,\quad
R_n=Q_n L_n U_n,\quad B_n=Q_n L_n Q_n|_{Q_n}.
$$

B_n is strictly positive on the complement since the constant function belongs to the retained algebra (a trivial complement gives zero memory). Assume sup_n tr(A_n)<infty, an explicit resolved-energy hypothesis. It is not supplied for an entire algebra of quantized density functions by WP53's bound on linear Fourier weights. Let E_n be the spectral resolution of B_n and define the positive operator-valued weighted spectral measure

$$
\eta_n(d\lambda)=\lambda^{-1}R_n^*E_n(d\lambda)R_n,\quad
D_n(z)=A_n-R_n^*(B_n+z)^{-1}R_n.
$$

Completing the square gives 0<=eta_n((0,infty))<=A_n in positive operator order. The compressed resolvent is

$$
U_n^*(L_n+z)^{-1}U_n=(zI+D_n(z))^{-1}.
$$

Taking traces gives exactly WP55's scalar middle-window criterion, now for the total coupling weight across ALL retained directions. In particular for fixed 0<z_1<z_2,

$$
\mathrm{tr}(D_n(z_2)-D_n(z_1))
=\int\frac{(z_2-z_1)\lambda}{(z_1+\lambda)(z_2+\lambda)}
\,\mathrm{tr}(\eta_n(d\lambda)).
$$

The integrand is positive at finite positive rates and vanishes at zero and infinity. Uniform bounded trace mass and the same window estimates as WP55 show equivalence of:
(i) tr eta_n([1/M,M])->0 for every M>1;
(ii) tr(D_n(z_2)-D_n(z_1))->0 for one fixed pair;
(iii) ||h_n(z)||_HS->0 at one (equivalently all) positive z, where h_n(z)=-(B_n+z)^-1 R_n. Indeed tr D_n'(z)=||h_n(z)||_HS^2 and its spectral integrand lambda/(z+lambda)^2 has the same positivity and endpoint behavior. For fixed d, Hilbert-Schmidt and operator-norm vanishing are equivalent. The trace criterion is a matrix strengthening, not merely testing the original individual mode covariances.

Suppose D_n(z_0)->D in norm at one positive z_0. It is positive semidefinite, and its norm is uniformly bounded by the energy hypothesis. With z=z_0, h=h_n(z), and J=U_n+h, the block identity is

$$
L_nJ-JD_n(z)=-zh-hD_n(z).
$$

Duhamel and the two positive contraction semigroups give

$$
\|T_t^n J-J e^{-tD_n(z)}\|
\le t(z+\|D_n(z)\|)\|h\|.
$$

Since U_n*h=0, projection and the removal of h yield

$$
\|U_n^*T_t^n U_n-e^{-tD_n(z)}\|
\le [1+t(z+\|D_n(z)\|)]\|h\|,
$$

$$
\|Q_n T_t^n U_n\|
\le [2+t(z+\|D_n(z)\|)]\|h\|.
$$

The latter is precisely the leakage needed by Section 3. If the middle-window trace vanishes, both bounds tend to zero uniformly on bounded time intervals. The conjugate by diag(sqrt(p)) of e^(-tD) is a stochastic transition semigroup: each finite compressed operator in its own p_n coordinates is stochastic, p_n converges with all entries positive, and the semigroup property passes from the exponential. In detail the row kernel is diag(p)^(-1/2) e^(-tD) diag(p)^(1/2). Its generator is the corresponding conjugate of -D. Positivity and preservation of constants hold by entrywise limiting positivity and by e^(-tD)sqrt(p)=sqrt(p). This is an autonomous Markov law on the full retained alphabet, not just a covariance model.

For stationary experiments of fixed depth and bounded observation time, finite word likelihoods in Euclidean coordinates use the diagonal multipliers M_i and endpoint vectors sqrt(p_n), with the compressed transitions between them. Replace the compressed operators by e^(-tD), uniformly on the admitted bounded gaps, and sqrt(p_n) by sqrt(p). Each factor is a contraction; the extra word probability error is bounded by (q-1) times the uniform compressed operator error plus 2||sqrt(p_n)-sqrt(p)||. Summation over bounded words and Section 3 prove convergence of complete adaptive word laws and mean conditional predictions to the autonomous Markov reference. This statement permits finite menus varying with n, not feedback or arbitrary unbounded observation depth. Retained likelihoods must use the same label semantics on both sides.

Conversely, if compressed transitions converge at every fixed t to a stochastic continuous-time semigroup on the finite alphabet, its conjugate is self-adjoint in the limiting equilibrium inner product and has the form e^(-tD). Dominated Laplace integration of the bounded compressed contractions gives convergence of their resolvents to (zI+D)^-1. Finite-dimensional inversion is continuous at this positive definite matrix, so D_n(z)->D for every z>0. The trace rate gap vanishes and the middle-window criterion follows. This proves the promised necessary and sufficient limiting criterion under the stated fixed-alphabet, probability, energy and convergence conditions. It determines autonomous stochastic/predictive closure, not only preservation of the covariance of one chosen variable. In the converse the convergence at one positive parameter follows from the asserted semigroup convergence. Without the energy or alphabet hypotheses no extrapolation of this theorem is licensed; Section 1–3 still give exact finite identities and a finite leakage certificate.

## 5. A counterexample to reasoning from a single covariance

Consider four microscopic states, equilibrium uniform, retained classes (0,0,1,2). Use symmetric continuous-time rates 1 between state 0 and each of states 2,3, and 2 between state 1 and each of states 2,3; all other distinct-state rates zero. The diagonal makes row sums zero. The observable f=(0,0,1,-1) is a generator eigenfunction with decay rate 3, so its normalized stationary covariance is exactly exp(-3t). However f^2=(0,0,1,1) is a retained function and its generator values at states 0 and 1 are 2 and 4, respectively. Thus the retained variable (equivalently f itself as a three-valued state) is not a Markov process at stationarity.

For exact arithmetic the uniformized stochastic matrix I+G/4 is

| Row | 0 | 1 | 2 | 3 |
| --- | ---: | ---: | ---: | ---: |
| 0 | 1/2 | 0 | 1/4 | 1/4 |
| 1 | 0 | 0 | 1/2 | 1/2 |
| 2 | 1/4 | 1/2 | 1/4 | 0 |
| 3 | 1/4 | 1/2 | 0 | 1/4 |

Its one-step action on f is f/4; on f^2 the squared leakage is 1/32. Exact enumeration of three retained observations at successive steps gives joint actual-versus-reset TV 1/16, also the mean conditional prediction TV by Section 2. If the last gap in microscopic steps is selected as 1 plus the first label (0,1,2), exact adaptive joint TV is 41/1024. The discrete fixture verifies algebra and the word composition bounds; these values are NOT continuous-time TV values or bilayer predictions. The continuous-time counterexample follows separately from its generator.

## 6. Physical test: full cell counts and exact magnetization still fail finite closure

Apply Section 1 to the actual WP24/53 bilayer, even side n>=4, physical total count m=n^2, aligned bond weight A=exp(2 beta)>1, conservative heat-bath exchanges. Retain all physical cell counts q_i=x_i+y_i-1 AND exact upper-layer magnetization M=2 sum_i x_i-m. This is more information than retaining phase sign or any low density modes alone. The following construction proves non-lumpability for this specific full-count-plus-M partition, as well as the full-count-only or full-count-plus-sign partitions; it does not imply non-lumpability for every coarser function.

Use row/column coordinates modulo n. Cell D=(0,0) is double occupied and E=(2,2) empty. Every other cell is singly occupied in the upper layer except one lower-only cell. In configuration X put that lower-only cell at (1,0); in configuration X' put it at (2,0). Both configurations have identical complete cell-count field, total physical count m, and upper magnetization m-4 (positive). Consider the target retained state where one particle moves from D to j=(0,1), leaving D singly occupied and j double occupied, with M unchanged. In both configurations j is upper-only, and only the lower-layer edge D->j can realize this target in one jump. Rungs leave cell counts unchanged; other edges do not give the required pair of cell changes.

The lower-layer swap changes the aligned-bond count by -2 in X and 0 in X'. The six neighboring interaction bonds excluding the common edge determine this difference: in X the occupied D has one occupied additional neighbor and two empty ones, while in X' all three are empty; j has three empty additional neighbors in both. The common bond remains unlike. The actual generator rates to the SAME retained target are therefore

$$
r_X=\frac{1}{1+A^2},\qquad r_{X'}=\frac12.
$$

The target may be defined by counts alone, or counts plus exact M or sign; the same unique physical edge realizes it. Since all canonical configurations have positive equilibrium probability, the indicator f of this target has Q G f nonzero. By Section 1 no exact autonomous retained Markov semigroup exists for these partitions at any finite positive temperature with A>1. By Section 2, at every positive observation gap some retained indicator yields a positive three-time conditional prediction obstruction. The finite exact rates are:

| A | X to target | X' to target | Rate separation |
| ---: | ---: | ---: | ---: |
| 1 | 1/2 | 1/2 | 0 |
| 2 | 1/5 | 1/2 | 3/10 |
| 4 | 1/17 | 1/2 | 15/34 |
| 16 | 1/257 | 1/2 | 255/514 |

The A=1 fixture has no separation for this pair, not a proof of closure for its full partition. To make the finite obstruction quantitative without enumerating the canonical sector, let p_min=[binomial(2m,m) A^(4m)]^-1, a lower bound on the stationary mass of either configuration, since each physical configuration has weight at least one and at most A^(4m). Put Delta=r_X'-r_X>0. The conditional variance on their common fiber gives ||Q G f||_2^2 >= pi(X)pi(X') Delta^2/pi(fiber) >= p_min^2 Delta^2. The unscaled positive generator H=-G is a sum of 5m orthogonal heat-bath projection complements, so ||H||<=5m. Taylor expansion with the positive contraction remainder gives

$$
\|Q T_t f\|_2
\ge t p_{\min}\Delta-\tfrac12t^2(5m)^2 .
$$

For 0<t<=p_min Delta/(5m)^2 this is at least t p_min Delta/2, yielding an explicit three-time conditional TV lower bound t^2 p_min^2 Delta^2/4. The rate separation is exact and uniform in side, but this stationary probability lower bound is extremely pessimistic and decays with volume. Thus this is a finite exact obstruction, NOT a scale-uniform obstruction on diffusive times. The full-count partition grows with n and has no proved uniform resolved-energy bound. The matrix limit theorem cannot simply be applied to it. WP55's actual interacting macroscopic spectral alternative and static susceptibility estimates remain open.

## 7. Verification, relation to prior work and next obligation

Seven scoped exact rational regression groups passed: eigenfunction versus algebra, stationary three-time witness and conditional TV identity, adaptive gap enumeration, exact full-state lumping fixture, positive spectral trace inequalities, physical count-fiber rates on sides 4/6/8, invalid contracts. The numerical and test replay capture is 53d9ca68d3a34f33b3033119d754cb9e (0.068 s for seven tests); not independent certification. The physical example counts all available bonds for the target event, not a guessed swap rate. The three-time fixture is a small algebraic counterexample, not physical simulation.

Strong lumpability, reversible conditional independence and projection calculus are classical mechanisms; the scoped synthesis of exact finite algebra closure, a trace-weighted limiting Markov criterion and bounded adaptive word comparison is an internal candidate for source-semantic and non-author review. WP20's predictive linear spaces and WP50's typed instruments remain distinct contracts. WP55's scalar spectral test alone did not prove autonomous stochastic evolution. WP56 supplies sufficient and necessary conditions for a fixed retained finite algebra under explicit hypotheses. It does not yet certify such an algebra for the actual growing interacting density field.

Next: return to the physical scale-uniform problem, not another abstract closure refinement. Establish the low-temperature canonical susceptibility bounds and an admissible finite-algebra or richer fluctuation observation contract with provable leakage decay, or a nonvanishing stationary three-time witness on genuine diffusive horizons. The finite full-count example identifies the hidden microscopic arrangement that must be controlled by a corrector or retained as additional state; its rare-configuration bound does not settle that limit. No general Gaussian field, unrestricted physical-theory autonomy, originality or promotion claim.
