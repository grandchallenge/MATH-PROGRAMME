# WP58 Section 30. A physical cubic correlation at positive time

Internal analytical candidate continuing [Section 29](G2_WP58_GAUSSIAN_TRANSFER.md) and the [transport decision](G2_WP58_TRANSPORT_DECISION_20261210.md). This is an exact result for the full periodic bilayer at side eight. It is not a conclusion about the fixed-temperature thermodynamic limit.

## 30.1 Subtract the entire linear prediction

Write $q_x$ for the physical count at cell x minus one. At side eight let F and Y be its unnormalized complex Fourier sums with weights $\exp(2\pi i x_1/8)$ and $\exp(2\pi i x_2/8)$ respectively. Put

$$
c=\frac{\mathbb E|F|^2|Y|^2}{\mathbb E|F|^2},
\qquad G=F(|Y|^2-c).
$$

Translation symmetry makes G orthogonal to every linear charge mode except possibly F, and the subtraction kills that one exactly. This uses the actual finite equilibrium, without replacing c by a Gaussian contraction. The statistic tests whether the transverse wave intensity modifies the prediction of the axial wave.

For the actual rate-one heat-bath dynamics with $L=64H$, every $A\ge1024$ and every diffusive lag $0<t\le1$, we obtain

$$
\boxed{\mathrm{Re}\mathbb E[\overline{G(X_0)}F(X_t)]>0.}
$$

In particular the correlation with the future wave after linear regression is strictly positive in real part. Rescaling both waves to unit variance preserves the sign with the corresponding rescaling of c.

## 30.2 A uniform bound on the omitted weight

Use the transformed layers with equal up count and fold by simultaneous complement so the smaller count m is at most 32. Use unnormalized measure w on the original states with each Gibbs weight multiplied by $A^{12}/2$. In complement-even sums this is equivalent to counting each folded pair once with weight $A^{12-\ell_1-\ell_2}$, halved at the tie. Write W for total w mass.

One-pair states have mass $4096A^4$. At m equal to two, D denotes the states where each layer is a nearest-neighbor dimer. Their mass is $128^2$. All other two-pair states B have mass

$$
2(128)(1888)A^{-2}+1888^2 A^{-4}<1/2 .
$$

The set T of states with m at least three has mass less than $10^{-5}$. Here is a counting proof. Bound the mass by squaring the sum of one-layer weights $A^{6-\ell}$ over counts 3 to 32, dropping the equality constraint. At perimeter at most eight there must be an empty row and column. Indeed a full row forces every column occupied and at most four partially filled, hence at least four full columns, exceeding 32 sites together with the row. With no full row every occupied row costs at least two horizontal edges, and similarly for columns. Thus the numbers of occupied rows and columns sum to at most four. At least three sites require perimeter eight and a straight triple or three or four corners of a unit square. For the straight triple the single occupied line must be contiguous, and for the two by two case each line containing a pair forces adjacency. There are at most 1024 such configurations.

At even lengths 10 through 16 use twice the ordered tour count

$$
a_0=1,\quad a_2=0,\qquad
a_p=\sum_{\ell=4,6,\ldots,p}256\,3^{\ell-1}a_{p-\ell}.
$$

Each connected dual wall component is even and has an Euler tour with 64 choices of start and at most four then three choices of directions. The dual torus is bipartite. The wall set fixes the bits up to complement. For lengths at least 18 use all $2^{64}$ configurations. Hence the one-layer sum is bounded by

$$
1024 A^{-2}+\sum_{p=10,12,14,16}2a_p A^{6-p}+2^{64}A^{-12}<0.003 .
$$

On one-pair states the axial and transverse coordinate differences are independent uniform residues, giving averages 2 and 4 for $|F|^2$ and $|F|^2|Y|^2$. On D and B the wave moduli are at most four and on T at most 64. Thus $0\le c<2.1$ by bounding the numerator outside the one-pair sector by $(128^2+1/2)4^4+10^{-5}64^4$ and retaining just $8192A^4$ in the denominator.

## 30.3 Propagation through a full diffusive time unit

Use microscopic time s and $\lambda=1-\cos(\pi/4)$, between 0.29 and 0.30. Write $P_s=\exp(-sH)$ and $U=(\lambda-H)F$. Rung exchanges preserve both waves. On one-pair states each minority bit has a rate one half to each neighbor, so $HF=\lambda F$ exactly. U vanishes there and at m zero. On B, $|U|\le18$ by at most eight active axial bonds with jump modulus at most two. On T, $|U|\le150$ since there are at most 128 axial bonds and each jump has modulus below one. On D every planar move breaks a dimer, adding two disagreements, so $|HF|\le16/A^2$.

Duhamel's identity and reversibility give

$$
W\,\mathrm{Re}\langle G,P_{64t}F\rangle
=\int_0^{64t}e^{-\lambda(64t-s)}
\,\mathrm{Re}\langle U,P_sG\rangle_w\,ds ,
$$

where the left pairing uses probability and the right uses w. We show the integrand before the exponential exceeds 25000 uniformly on $[0,64]$.

Let g equal G off T and zero on T. Its modulus is at most 64. Replacing G by g costs at most $150\cdot64^3\cdot10^{-5}$ by stationarity and positivity. The B contribution costs at most $18\cdot64/2$. Replacing U on D by $\lambda F$ costs at most $128^2\cdot16\cdot64/A^2$.

On D the two dimers are independently uniform. Each dimer has axial and transverse Fourier squared moduli a and b in some order, where $a=2+\sqrt2$ and $b=4$. Given orientations, the relative phases in the two directions are independent shifted uniform eighth roots, by independent coordinates of the relative translation. Thus the conditional mean of $|F|^2|Y|^2$ is the product of the two conditional second moments, each at least six. The average of $\mathrm{Re}(\overline F g)$ on D is therefore at least $6(6-2.1)$.

We must control loss of this signal along actual paths. The chance that two uniform dimers intersect is at most $4/64$ by a union bound. In that case their common site cancels in F so $|F|\le2$. Allow arbitrary evolution there at loss at most $2\cdot128\cdot4/64$ in the average. For disjoint dimers, no rung can remove a pair. A rung adding a pair adds at least four disagreements since a vacant site has at most one neighbor in each dimer on the triangle-free lattice. A singly occupied transformed cell permits no rung move. Thus the first change by time 64 has probability at most

$$
p=64(24 A^{-2}+64 A^{-4})<0.0016
$$

using even 24 possible planar moves as an upper bound. After that first change allow arbitrary evolution. The additional loss is at most $4\cdot128p$. Complementation gives the same estimates in the other orientation. Combining all bounds gives

$$
\begin{aligned}
\mathrm{Re}\langle U,P_sG\rangle_w
&\ge 0.29\cdot128^2(6\cdot3.9-16-512p)\\
&\quad-150\cdot64^3\cdot10^{-5}-576-128^2\cdot16\cdot64/A^2\\
&>25000 .
\end{aligned}
$$

In particular the physical correlation is at least $25000(1-e^{-64\lambda t})/(\lambda W)$. The estimate uses no assumed persistence after the first change and no truncation of the physical generator.

## 30.4 Why the limit still matters

For general n normalize the waves separately to unit variance, writing Z and Y for the normalized waves here. Put $c_n=\mathbb E|Z|^2|Y|^2$ and $G_n=Z(|Y|^2-c_n)$. At fixed A the joint Gaussian limit and uniform moment bounds give $c_n\to1$. In fact the fixed-mode moment bounds extend to every fixed even order. In an oriented short gas expand the cumulant of centered local variables by set partitions. For a tuple of diameter d, deleting a longest edge of a minimal spanning tree splits it into sets at distance at least d divided by the order minus one. Replacing mixed moments by products cancels the cumulant by independence and costs exponentially little by support mixing. Summing over tuples with one site fixed costs a constant at fixed order. Thus unnormalized cumulants are of order at most $n^2$, and the moment expansion gives bounded normalized moments. Use the one-layer marginal transfer and negligible exceptional set as in Section 17.1.

There is a sharp distinction at the initial instant. With the accelerated physical generator,

$$
\lim_{n\to\infty}\left.\frac{d}{dt}\mathrm{Re}\langle G_n,e^{-tL_n}Z\rangle\right|_{t=0}=0 .
$$

Indeed only axial exchanges change Z and these preserve Y exactly. Therefore the negative derivative is the expectation of $(|Y|^2-c_n)$ times the pointwise half rate-weighted sum of squared accelerated Z jumps (rates multiplied by $n^2$). The latter is a bounded deterministic prefactor times an empirical mean of local axial activities, since every active axial jump has the same modulus. Its centered L2 norm tends to zero by the one-layer covariance and marginal transfer bounds and complement invariance. The means in the two orientations agree. Cauchy-Schwarz now proves the assertion. This is a limit of derivatives and does not interchange differentiation with the volume limit.

The side-eight result establishes a genuine transverse cubic channel in the physical model. Its lower bound depends on the volume-specific sector weights. The derivative result does not decide the fixed-positive-lag thermodynamic coefficient. Neither statement supplies a positive limiting memory mass.
