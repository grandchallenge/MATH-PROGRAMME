# CSM-G2-WP57 — uniform canonical static bounds and nonlinear bounded-observation memory

Internal analytical candidate. WP56 #4173 and public #4174 verified merged at 2f1c138b580b2dc755e04e0c18f6fcf74971cb33 and acdba104e45f52b9adbf8f599fa18e349b10c921; live heading and figure verified capture f528d5a657244e3991b07c8d83807b2d. Protected base ca7d50e7498fcc6cb80efe666ec882de7001342a. Resolves WP55's two sufficient static estimates in an explicit, very low positive temperature range, and strengthens WP53's linear squared-risk obstruction to a bounded binary readout and arbitrary reflection-even retained information. Does not decide WP55's current-memory alternative for the complete density state.

## 1. Physical contract

Use WP24/53's even n by n periodic square bilayer, m=n^2, physical particle count m in 2m sites, two transformed ferromagnetic Ising layers conditioned on equal up count, actual autonomous conservative heat-bath clocks. Set A=exp(2 beta) and assume fixed A>=1024, independent of n. This explicit threshold is sufficient for the elementary contour estimates below, not a critical temperature estimate. It is not the entire ordered regime. Write mu_n for the *unconditioned one-layer* periodic Ising law, M its total spin, u_i=(1+sigma_i)/2 its up bits. Do not confuse mu_n here with WP54's accepted bond activity; use alpha_n for that activity below.

For a real cell weight b, sum b_i=0, sum b_i^2=1, define Y_b=sum_i b_i u_i. The second-moment bound is uniform over all such weights. For the fourth moment additionally require |b_i|<=2/sqrt(m); fixed normalized real sine/cosine waves satisfy this. The canonical density is F_b=sum_i b_i(x_i+y_i-1), the difference of the two transformed up-bit sums. WP53's lower variance floor applies for its fixed nonzero low-wavevector band with zero mean on both checkerboard classes. All spatial distances below use the periodic lattice graph distance.

We first prove the uniform periodic one-layer estimates

$$
\mathrm{Var}_{\mu_n}(|M|)\le V m,\qquad
\mathbb E_{\mu_n} Y_b^2\le U_2,\qquad
\mathbb E_{\mu_n} Y_b^4\le U_4.
$$

The constants are explicit, independent of n and valid throughout A>=1024. Infinite-volume pure-phase truncated-correlation decay is classical (see Duminil-Copin, Goswami, Raoufi, *Exponential decay of truncated correlations for the Ising model in any dimension for all but the critical temperature*, Commun. Math. Phys. 374 (2020), DOI 10.1007/s00220-019-03633-y). We do NOT infer the required periodic finite-volume estimates from that result or import a contour expansion theorem with unchecked boundary hypotheses. Instead the following short-contour and two-copy switching argument proves the specific finite-volume estimates used here.

## 2. Exact torus domain-wall representation and removal of long components

Place dual edges across all disagreeing primal nearest-neighbor bonds. At each dual vertex an even number of these edges meet, since the product of spin signs around a primal plaquette is one. The admissible edge sets are the even dual subgraphs of trivial mod-two homology, equivalently primal cuts: parity of crossed edges defines a globally consistent spin assignment along primal paths precisely when the plaquette and both noncontractible-cycle parity conditions hold. Every such edge set has exactly two spin assignments related by global reversal. Its weight relative to the all-aligned configuration is A^(-number of edges).

Use maximal connected components with connectivity at dual vertices, NOT a choice of pairing of intersecting contours. Each nonempty component is an even connected dual edge subgraph (a polymer) of length ell, meaning its edge count. Different components are vertex disjoint. Conversely any vertex-disjoint family of even connected edge subgraphs gives an even graph with precisely these connected components. The only additional condition for a physical torus spin cut is total trivial mod-two homology. Thus define the unconstrained hard-core polymer gas with all such components, activity A^-ell and exclusion by sharing a dual vertex. The physical domain-wall law is this gas conditioned on the trivial total homology event. The global sign is an independent fair choice conditional on an admissible graph, using either of its two spin assignments.

Call a component short if ell<n/4. A short connected graph lifts to an ordinary finite planar dual graph: all closed walks have trivial torus winding because a simple noncontractible cycle has at least n edges, and a connected graph of length ell has a lift of graph diameter at most ell. Its bounding coordinate rectangle has side spans at most ell. In the planar lift an even graph bounds a unique finite primal site set (the spin-reversed fill), defined by parity of crossings from the unbounded exterior. The fill lies in the bounding rectangle up to a one-cell margin. Project it back to the torus; the definition is independent of the lift by periodic translation. Its boundary is exactly the component. These statements also cover self-touching components and holes, since the fill is mod-two parity, not a choice of a simple contour interior. For every vertex-disjoint family of short components, take the product of the individual spin flips relative to all plus. The cut is their union and is homologically trivial. This defines a translation-covariant oriented short-gas spin law sigma^o, without choosing an orientation by the sign of M. Overlapping nested fills are handled by parity. The physical conditional law given all components short is exactly sigma^o multiplied by an independent fair global sign. For the sign-invariant observables |M| and Y_b^2,Y_b^4, no orientation choice is required.

For a fixed dual vertex v the number of connected ell-edge subgraphs containing v is at most 16^ell: double each edge, traverse an Euler walk of length 2ell starting at v, and choose a deterministic encoding walk for each graph; the walk determines the edge set and there are at most 4^(2ell) choices. This overcounts even graphs, which is harmless. The total activity of long polymers is bounded by

$$
B_n=m\sum_{\ell\ge\lceil n/4\rceil}(16/A)^\ell
=\frac{m(16/A)^{\lceil n/4\rceil}}{1-16/A}.
$$

Let Z_short be the short-gas partition function; let Z_all and Z_phys be the unrestricted and homology-constrained partitions. Then Z_short<=Z_phys<=Z_all. Ignoring all incompatibilities between the long polymers and all other polymers gives Z_all<=Z_short exp(B_n). Therefore the actual physical probability of at least one long component is at most min(1,exp(B_n)-1)<=min(1,2B_n). For B_n<=1/2 the last inequality follows from the elementary exponential bound, and for B_n>=1/2 it follows from probability <=1. At A>=1024 this gives

$$
\delta_n:=\Pr_{\mu_n}(\text{long component})
\le\min(1,2B_n)\le3m\,2^{-n}.
$$

All inequalities concern the exact periodic law; there is no assumption of plus boundary conditions at an unverified finite torus interface.

## 3. Two-copy switching gives summable dependence in the short gas

Take two independent short-gas polymer configurations U,V, distinguished by colors. Make a graph on polymer occurrences in the two copies, joining occurrences if their dual vertex sets intersect. Components are allowed to contain both copies of the same polymer. Within each single copy polymers are compatible, so every nontrivial adjacency joins opposite colors. For sets I,J of primal sites let the connection event be that some connected component of this two-copy graph contains both a polymer whose fill intersects I and a polymer whose fill intersects J (possibly the same occurrence).

If there is no such connection, exchange the colors of every connected component touching the fills of I. This is an involution preserving the two-copy weight: incompatibilities are confined within connected components, where the swap exchanges the valid color classes; each polymer occurrence has the same activity in either color. The event of no connection is invariant. For f,g depending only on the oriented spins in I,J, respectively, this exchanges f(U) with f(V) but leaves g(U),g(V) unchanged. Indeed only polymers whose fills touch a set can affect its spins. In the independent-copy covariance identity the no-connection contribution therefore cancels:

$$
\mathrm{Cov}(f,g)
=\tfrac12\mathbb E[(f(U)-f(V))(g(U)-g(V))],
\quad
|\mathrm{Cov}(f,g)|\le
2\|f\|_\infty\|g\|_\infty\Pr(\text{connection}).
$$

We bound that probability by explicit path counting. In a hard-core gas the probability of containing a prescribed compatible family is at most the product of its activities: delete the prescribed family, leaving a partition over a subset of the original allowed configurations. An incompatible family has probability zero. For a prescribed path of distinct occurrences in the two independent colors the inclusion probability is therefore at most the product of their activities.

For a connected path of polymers with lengths ell_1,...,ell_r and total L, starting at a fill containing site i and ending at a fill containing site j, the site distance is at most 10L. To see this, identify each primal site with its corresponding nearby dual plaquette index. The distance from a filled site to a vertex of its short polymer is at most 2ell+2 by the lifted bounding rectangle; shared vertices and connected paths inside intermediate polymers contribute at most the sum of their lengths. The resulting bound 5L+4<=9L is in particular at most 10L. The number of first polymers of length ell_1 touching i by fill is at most 81(ell_1+1)^2 16^ell_1: the starting vertex is in the ball of radius 2ell_1+2, with cardinality at most (4ell_1+5)^2<=81(ell_1+1)^2. Each following polymer can be anchored at one of at most ell_previous+1 vertices of its predecessor and has at most 16^ell_next possibilities at that anchor.

For fixed L the number of compositions of L into positive lengths is 2^(L-1); the color choices are at most 2^L. Use (ell_1+1)^2<=4^ell_1 and ell+1<=2^ell for every ell>=1. All the path counts, with initial site i fixed, are bounded by 81*512^L, since 16*4*2*2*2=512. Counting non-simple candidate paths only increases this bound; the probability estimate was applied to a simple path of distinct occurrences. Thus, writing d=dist(I,J),

$$
\Pr(\text{connection})
\le81 |I|\sum_{L\ge\max(1,\lceil d/10\rceil)}(512/A)^L.
$$

At A>=1024 this yields the convenient uniform envelope, with q=19/20,

$$
|\mathrm{Cov}(f,g)|\le
324|I|\,\|f\|_\infty\|g\|_\infty\,q^{d}.
$$

Here q^10>=1/2 ensures 2^(-ceil(d/10))<=q^d. For zero distance the estimate remains a valid loose bound. The result applies to functions of multiple sites; in particular take I to be a singleton and J up to three sites. It does not assert a full mixing theorem for the physical, homology-conditioned gas without the long-component error already derived.

## 4. Uniform second and fourth moments

Use oriented up bits u_i^o from the short gas. Translation invariance gives their common mean p_o, possibly dependent on n,A. Let X_i=u_i^o-p_o, so |X_i|<=1 and E X_i=0. Put B(r)=(2r+1)^2, an upper bound on any torus ball of radius integer r. The covariance row sum is bounded by the finite constant

$$
C_2=324\sum_{r\ge0}B(r)q^r.
$$

Indeed use the single-site covariance estimate and bound the number of sites at distance exactly r by B(r). The symmetric matrix row bound, or 2|b_i b_j|<=b_i^2+b_j^2, gives E(sum b_i X_i)^2<=C_2||b||_2^2. For zero-sum b, sum b_i u_i^o=sum b_i X_i exactly.

For the fourth moment consider an ordered quadruple i_1,...,i_4 allowing repeats, and let r be the largest over its four positions of the distance to the nearest other position. If r>0 choose a position attaining r. Its centered factor has mean zero and is distance at least r from all three other positions. Apply Section 3 to it and the product of the three other centered factors to get

$$
|\mathbb E X_{i_1}X_{i_2}X_{i_3}X_{i_4}|\le324q^r.
$$

For r=0 this holds from boundedness. The number of ordered quadruples with largest nearest-neighbor distance <=r is at most 19 m^2 B(r)^3. To prove this, join pairs of the four labelled positions at distance <=r, so there are no isolated positions. If the graph is disconnected it consists of two pairs, with three pairings and at most m^2 B(r)^2 placements per pairing. If connected, it contains one of the 16 labelled spanning trees on four positions (four stars and twelve paths); anchoring the root and its three children in successive balls gives at most m B(r)^3 placements per tree. The claimed estimate follows. Repeated sites are still separate labelled positions at distance zero. With |b_i|<=2/sqrt(m), the product of four absolute weights is at most 16/m^2. Summing by exact r and using the preceding cumulative count as an upper bound gives

$$
\mathbb E(\sum_i b_i X_i)^4\le16C_4,\quad
C_4=324\cdot19\sum_{r\ge0}B(r)^3q^r.
$$

For the oriented spin sum M_o=2 sum u_i^o-m, the covariance row bound gives Var(M_o)<=4m C_2. Absolute value is a contraction under the two-copy variance identity, so Var(|M_o|)<=Var(M_o). In the true periodic spin ensemble, conditional on no long component, the sign-invariant moments are precisely these short-gas moments. On the bad event use |Y_b|<=sqrt(m) (Cauchy-Schwarz with unit weight norm) and |M| in [0,m]. For the magnitude variance use the deterministic reference E_short |M_o|, which lies in [0,m], and the minimizing property of the true mean in squared loss. Thus the periodic bounds in Section 1 follow with

$$
C_{\rm bad}=3\sum_{r\ge0}r^6 2^{-r},\quad
V=4C_2+C_{\rm bad},\quad
U_2=C_2+C_{\rm bad},\quad
U_4=16C_4+C_{\rm bad}.
$$

For example the fourth-moment error is at most m^2 delta_n<=3 n^6 2^-n<=C_bad. The second moment and the magnitude-variance error divided by m have smaller powers and are covered by the same constant. The constants are finite geometric power series with rational coefficients; they are deliberately not optimized low-temperature susceptibilities.

## 5. Canonical conditioning preserves the moment estimates

Write p_j for the one-layer up-count law and c_n=sum_j p_j^2 for the collision probability. In the conditional two-layer law the common count has weights p_j^2/c_n, and the layers are independent with the one-layer conditional law given that count. We now close both explicit sufficient static hypotheses of WP55 (within A>=1024).

Set c=(1+A^4)^-1. Conditional on the opposite checkerboard class the remaining m/2 independent bits have individual probabilities in [c,1-c]. Their sum characteristic function has modulus at most exp(-m c(1-c) sin^2(t/2)). Averaging over the other class does not increase the bound. Fourier inversion, sin(|t|/2)>=|t|/pi for |t|<=pi, and extension of the Gaussian integral to the real line yield

$$
\max_j p_j\le\frac{\sqrt\pi}{2n\sqrt{c(1-c)}}.
$$

From Var(|M|)<=V m, Chebyshev gives at least one half of the mass in two count intervals of total cardinality at most 4 sqrt(2Vm)+6. (Since M=2j-m, this integer count bound is deliberately generous.) Cauchy-Schwarz gives c_n>=1/[4(4 sqrt(2Vm)+6)]. Hence for all n>=4

$$
\frac{\max_j p_j}{c_n}\le
\mathcal R_A:=4(4\sqrt{2V}+6)\frac{1+A^4}{A^2}.
$$

We used sqrt(pi)<=2 and sqrt(c(1-c))=A^2/(1+A^4); no local central limit theorem is required.

Conditional on each count, Y_b has mean zero by translation and zero-sum b. The canonical second moment of F_b=Y_b^(1)-Y_b^(2) is twice the collision-weighted one-layer second moment. Its fourth moment is at most 16 times the collision-weighted one-layer fourth moment by |u-v|^4<=8(|u|^4+|v|^4). Combining the uniform transfer ratio with Section 4 gives

$$
\chi_n(b)=\mathbb E_\pi F_b^2\le 2\mathcal R_A U_2,\qquad
\mathbb E_\pi F_b^4\le16\mathcal R_A U_4.
$$

For the WP53 low-mode band its canonical variance also satisfies v_beta<=chi_n(b), where v_beta=1/[2(1+A^8)^2]. Thus for a single standardized mode Z_n=F_b/sqrt(chi_n(b)) under the bounded-weight condition,

$$
\sup_n\mathbb E_\pi Z_n^4\le H_A:=
\frac{16\mathcal R_A U_4}{v_\beta^2}.
$$

These are new scale-uniform static bounds for the actual canonical bilayer in the explicit temperature range, not simply bounds on a limiting pure Gibbs state. They do not prove convergence of chi_n to a specific susceptibility or an equilibrium CLT. Together with WP51's local equilibrium result (in its inherited phase-concentration range), the positive limiting accepted activity alpha_n gives the bare coefficient upper/lower bounds at sufficiently large n. The corrected coefficient and its frequency dependence still require a dynamical estimate.

## 6. A macroscopic memory witness with bounded noisy readouts

Consider the normalized first axial sine weight b_(r,c)=sqrt(2/m) sin(2 pi r/n), n even and n>4. This weight is odd under reflection (r,c)->(-r,c). The corresponding cosine and all reflection-even retained functions are unchanged. The physical canonical measure, generator and path law are invariant under this spatial reflection. The initial collective phase (including its independent fair tie-break) is unchanged. Layer exchange still gives independence of the entire density trajectory from the initial sign, as in WP53. Work at fixed diffusive lag tau>0, so t_n=n^2 tau. WP53 guarantees

$$
\mathbb E[Z_n(0)Z_n(t_n)]\ge
\rho=\exp(-2\pi^2\tau/v_\beta)>0.
$$

The same bound holds conditional on either given initial phase. We do not assume a Gaussian fluctuation law or uniform mixing at diffusive time.

A standardized unbounded measurement is not necessary. Choose a single finite threshold L>=4 sqrt(H_A)/rho, independent of n. Write U=clip(Z_n,-L,L). The fourth-moment estimate gives ||Z_n-U||_2<=sqrt(H_A)/L and ||U||_2<=1. Stationarity, Cauchy-Schwarz and the correlation bound imply

$$
\mathbb E[U(0)U(t_n)]\ge \rho-2\sqrt{H_A}/L\ge\rho/2.
$$

Use a fresh binary noisy channel at each endpoint, label B_j in {-1,1} with conditional mean U(j)/(2L), so each of its two probabilities is at least 1/4. Conditional on the physical path the two fresh labels are independent. The readout uses the standardized density amplitude; this is not a fixed absolute-noise instrument with no calibration. Reflection changes U to -U and swaps the two channel labels. Hence they have fair marginals, and

$$
\mathbb E[B_0 B_{t_n}]
=\frac{\mathbb E[U(0)U(t_n)]}{4L^2}
\ge\frac{\rho}{8L^2}.
$$

Now retain ANY reflection-invariant record H of the physical process (for example the initial phase and the exact cosine-mode values at any finite collection of times including the middle time t_n/2). It may contain arbitrary nonlinear functions of those quantities, or other reflection-even spatial observations with a reflection-invariant conditional channel. It may even contain a complete reflection-even path record up to the target. Require that this record is generated from the path and auxiliary noise jointly reflection-equivariant with H fixed, without reading the two odd binary endpoint labels, whose channel noise is fresh and independent. In particular this does not allow adaptive actions that expose the odd label through the chosen action metadata or feed back into the dynamics. For prediction use only records available before the target. The argument also applies conditional on the given initial sign.

The joint law of (H,B_0,B_t) is invariant under (H,B_0,B_t)->(H,-B_0,-B_t). Therefore each endpoint label is conditionally fair given H. If c(H)=E[B_0 B_t|H], their conditional joint law is (1+a b c(H))/4 for endpoint labels a,b in {-1,1}. Consequently the mean conditional TV of the two predictors is exactly

$$
\begin{aligned}
\mathbb E\,\mathrm{TV}\big(P(B_t|H,B_0),P(B_t|H)\big)
&=\tfrac12\mathbb E|c(H)|\\
&\ge\tfrac12\mathbb E c(H)\\
&\ge\boxed{\rho/(16L^2)>0}.
\end{aligned}
$$

This lower bound is uniform in n. The reference P(B_t|H) is already the BEST predictor based on the retained even record, not merely a proposed linear model or a poorly fitted reference. The bound is valid for arbitrary nonlinear predictors based on H (any other binary probability incurs at least this mean TV by symmetry and the triangle inequality for the two equally likely B_0 outcomes). It is a genuinely diffusive, bounded-label retention obstruction for an omitted reflection-odd density direction. This goes beyond WP53's common linear feature-span bound and eliminates the possible rare-fluctuation loophole for this observation contract.

Do not confuse this with WP56's same-algebra three-time composition defect: the initial and target odd measurements here are outside the reflection-even retained algebra. This proves an operational *insufficiency of that retained information for a specified continuation*, not non-Markovianity of the full macroscopic density field. If the odd direction is itself retained, the reflection obstruction no longer applies. A Markov density diffusion with both sine and cosine modes could satisfy this result. The actual current-corrector alternative is still open.

## 7. Exact arithmetic checks, limits and next physical objective

The implementation uses rational geometric power sums via Newton forward differences, exact domain-wall component fixtures, an independent two-copy finite hard-core gas cancellation check, canonical constant and clipping arithmetic and the physical sine/cosine reflection and conditional binary-law identities. Seven test groups pass; capture 6b4ebe0b3cf04b828768bc1961a0b4a8. The small polymer fixture checks the algebra of switching, not a simulation of the periodic Ising law. The rigorous estimates above rely on the path-count proof, not numerical validation of asymptotics.

For illustration V=78850818, U2=19733778, U4 approximately 4.98477e18. At A=1024 the WP53 variance floor is about 3.42114e-49, the new uniform canonical susceptibility upper is about 8.31630e18, and H_A is approximately 1.43586e128. These deliberately enormous constants are mathematical enclosures, not realistic estimates. For a supplied rho=1/2, the arithmetic gives L about 9.58621e64 and conditional TV lower about 3.40061e-132. The WP53 bound permits rho>=1/2 for sufficiently small positive fixed tau (tau<=v_beta log(2)/(2 pi^2)); this illustration does NOT claim rho>=1/2 at a practically sized tau such as 0.05. For any fixed finite tau>0 the analytic lower remains strictly positive, but it is generally far too small to be numerically useful. No simulated or measured correlation or practically sized risk is asserted.

This WP supplies the missing periodic static upper susceptibility and fourth-moment control and an actual bounded-observation nonlinear retention obstruction. The next physical objective is now to exploit these static controls in a non-gradient current replacement argument, proving decay of WP55's positive-parameter corrector norm or exhibiting a genuinely coupled current witness after the full relevant density band is retained. In particular the present reflection-odd witness cannot substitute for an obstruction to autonomous transport of that complete band. Sharper low-temperature constants, convergence of susceptibility, extension to the full ordered regime and independent source-semantic/specialist review remain debts. No novelty, certification, G2/G3 promotion, Gaussian or macroscopic Markov transport law asserted.
