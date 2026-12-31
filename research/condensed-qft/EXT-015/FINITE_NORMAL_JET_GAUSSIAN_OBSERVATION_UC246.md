# EXT-015 follow-on / UC246 — finite normal jets under a Gaussian probe

**Candidate theorem.** On a fixed compact smooth-parameter stage of finite normal jets along a prescribed physical collision diagonal, Gaussian observation of the total physical family is equivalent to the separate Gaussian observations in the tangential coordinates of its normal jet coefficients. Equivalence means equality of observed classes and bounded reconstruction in the two actual images. Orders and constants may refine with the stage and the row.

Let the fixed regulator width be $h=\epsilon^k$, with $k$ a fixed positive integer, and normalize the physical Gaussian to mass one. Use an orthogonal decomposition of the labelled physical coordinate space into its diagonal coordinates $u$ and relative coordinates $v$, of dimensions $a$ and $b$. For several prescribed disjoint blocks the subspace consists of tuples constant within each block and its orthogonal complement is the sum of the internal relative spaces. Orthogonality makes the ambient product isotropic Gaussian factor exactly into the Gaussians of dimensions $a$ and $b$ at the same width. For a single block of size two, these are normalized sum and difference. Cases with no normal direction use the scalar unit directly.

A fixed stage has one compact support and a finite set of normal derivatives. Enlarge that finite set to all multi-indices $\gamma$ with $|\gamma|\le m$ and extend missing coefficients by zero. The family is the actual distribution

$$
T_\epsilon(u,v)=\sum_{|\gamma|\le m} t_{\gamma,\epsilon}(u)\,\partial_v^\gamma\delta_0(v).

$$

Finite jet duality before Gaussian testing gives unique coefficients, with a fixed loss of testing order, and respects compact support and coefficient rows. At positive regulator its observation is exactly

$$
\mathcal G_hT=\sum_{|\gamma|\le m} (\kappa_h^{a}*t_\gamma)(u)\,\partial_v^\gamma\kappa_h^{b}(v).

$$

These are identities of distribution maps on independent variables, respecting actual family equality.

Take a compact nonnegative smooth bump in the normal space positive on a nonempty ball. Multiplying by it and using the finite Gram inverse gives compact tests $\rho_\gamma$ dual to the finite list $\partial^\beta\kappa_1^b$. The Gram form is positive definite: every derivative is the Gaussian times a polynomial with nonzero distinct leading monomial for its multi-index. A linear combination vanishing on the ball would make its polynomial vanish identically. Thus the normal test

$$
R_{\gamma,\epsilon}(v)=h^{|\gamma|}\rho_\gamma(v/h)

$$

pairs to one with $\partial_v^\gamma\kappa_h^b$ and to zero with every other term of order at most $m$. Pairing $\mathcal G_h T$ with this test in the normal variables recovers the entire center observation, exactly. This formula acts on the actual observed image and on sums that have cancellations. If enlarged to a higher jet stage, it recovers the same existing coefficients on the smaller image because the normal coefficient expansion there is unique at each positive width.

We check the rapid relation on mixed rows, with finite negative Sobolev orders chosen separately for each row. To estimate the output in the center weak norm, pair against a center test of positive order $s$. Its exterior tensor with $R_{\gamma,\epsilon}$ has ambient positive order $s$ bounded by the product of the positive-order norms, since $1+|\xi|^2+|\eta|^2$ is bounded by $(1+|\xi|^2)(1+|\eta|^2)$. The scaled smooth normal test has each such norm bounded by a fixed regulator power. For regulator derivatives use the finite pairing Leibniz rule. Each differentiated normal test, computed from $h=\epsilon^k$ and the compact functions $\rho_\gamma$, has the same type of fixed polynomial bound for its derivative order. Thus ambient observed rapidness implies rapidness of each center observation at fixed orders. Conversely each differentiated normal Gaussian factor has fixed polynomial $L^2$ bound, and the negative-order exterior product bound controls every mixed row of the reconstructed ambient observation by products of those Gaussian bounds and the weak center bounds. Thus separate center rapidness implies ambient observed rapidness. These arguments prove polynomial moderation as well. The losses do not depend on the requested rapid power. Ordinary external parameters commute with the fixed normal tests; the result applies row by row on compact represented families.

The two maps are mutual inverses on the actual liquid images after imposing the Gaussian rapid relations. To see this without making an ambient-topology identification, use the finite stage evaluation and extraction identities before quotienting. Normal coefficient graphs can be inserted into the fixed jet stage with the stipulated compact support, and every physical allowed source in the image extracts its own admissible center coefficients. The maps commute with restrictions on profinite tests and refine the stages by the displayed bounds, so cover-local lifts and actual image equality descend. For an older restricted center class use its actual subspace of admissible coefficient tuples in this statement, rather than asserting every tuple independently belongs to that class. This is a comparison at one prescribed partition. It does not extract that partition from an arbitrary ambient source.

**First use.** For the genuinely retained two-slot diagonal, the finite invariant jet-to-center comparison in UC073 only uses finite polynomial operations in derivatives. Those commute with tangential heat observation, and compact convolutions in the cubic center primitive preserve the observed kernel as in the compact primitive calculation. The fixed smooth output correction also needs the center multiplication estimate. This is the route to the three retained diagonal classes at a fixed width. The separate complementary partition and descent of Wick projection require their own checks. The smooth superpolynomial mollification control for failure of arbitrary ambient partition extraction is recorded separately.

## Sharp ambient control

For a compact smooth center density $a(u)$ on the pair diagonal, compare

$$
T_\epsilon=a(u)\delta_0(v),\qquad
S_\epsilon=a(u)\eta(\epsilon)^{-1}\rho(v/\eta(\epsilon)),
\qquad
\eta(\epsilon)=e^{-1/\epsilon^2}.
$$

Here $\rho$ is a fixed smooth compact mass-one bump, and the normal support is kept inside the same physical interval for small regulator. These are moderate on the ambient fixed-order weak rows. For the value row, subtracting the normal test value at zero gives $\eta$ times a uniform bound on its first normal derivative. In each positive regulator row, use the expression of the tests as $\varphi(u,\eta(\epsilon)y)$. Every differentiated term has at least one positive-order derivative of $\eta$ as a factor, and its remaining test derivative order is bounded by the row order. A fixed high Sobolev order controls those test derivatives on the full compact support. Each resulting estimate is rapid at that fixed order, since all derivatives of $\eta$ are rapidly small. Compact ordinary external parameter rows work identically by Leibniz on $a$. Thus $T$ and $S$ are equal already in the original ambient quotient. Any endomorphism that fixes an exact nonzero pair-diagonal family and kills every everywhere smooth positive-regulator family cannot descend on that quotient. The normal coefficient extraction theorem uses a declared true jet sector, and an ambient endomorphism with this pointwise behavior is impossible. The smoothing example is allowed in the ambient weak graph, while the earlier partition projectors require their normal-regular source bounds.

## Frozen dependencies

| Source | Exact blob |
| --- | --- |
| [BOUNDED_GAUSSIAN_OBSERVATION_TOWER_UC234.md](BOUNDED_GAUSSIAN_OBSERVATION_TOWER_UC234.md) | d52ff527b010903fa7af2f2ee1f252629f7fd6c5 |
| [GAUSSIAN_TESTED_QUANTUM_COHOMOLOGY_UC237.md](GAUSSIAN_TESTED_QUANTUM_COHOMOLOGY_UC237.md) | 5c48e75a41edbf290e06db4f5c0e77399b7e4a8e |
| [OLDER_COLLISION_CLASSES_AMBIENT_COMPARISON_UC243.md](OLDER_COLLISION_CLASSES_AMBIENT_COMPARISON_UC243.md) | 4cdf09c82f07f555a6f77e553c3e3aa012aae84c |
| [NONLINEAR_HIDDEN_WICK_OBSERVATION_UC225.md](NONLINEAR_HIDDEN_WICK_OBSERVATION_UC225.md) | 6a4b66cca7e9bc5c4e25ae420ad92ac46e1b3c8a |
