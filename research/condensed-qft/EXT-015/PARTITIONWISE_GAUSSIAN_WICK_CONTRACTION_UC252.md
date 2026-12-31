# EXT-015 follow-on / UC252 — Wick contraction on partitionwise Gaussian observations

**Candidate theorem.** On the actual compact whole-history class of 108 with ordinary smooth parameter rows of 126, take a nonempty physical interval and apply the Gaussian observation at a fixed auxiliary width $\epsilon^k$ to each of the actual collision-partition summands of UC073 separately. The physical differential and both original Wick operators descend at every finite weight. A contraction deletes its two labels from the source partition. They induce the signed square-zero quantum differential and the finite Wick transport on these observed objects. The construction has the actual Wick composition for separated opens, with its unit and symmetry. In particular crossing two true pair blocks gives the genuine singleton output. No closure under arbitrary overlapping products of full mixed sources is assumed.

## 1. Actual partition observation

Use the original regulator and positive-scale representatives from [108](MIXED_R1_NORMAL_PROFILE_PUSHDOWN_108.md) and the ordinary smooth source-controlled rows from [126](COMBINED_PARAMETER_LIQUID_REALIZATION_126.md). The labelled physical slot complex is finite in each arity and uses the even/odd grading of [111](RENORMALIZED_QUANTUM_STRUCTURE_111.md). By [UC073](FINITE_PARTITION_TENSOR_UC073.md), its positive source image and its original rapid quotient have finite projections onto the true retained partitions. A source presentation is a way to compute these projections and supplies no independent tag. In particular an evaluated source lying in the partition $\pi$ has cover-local representatives obtained by keeping exactly the histories of that retained partition. Call its summand in the original quotient $Z_\pi$. Its tested object $A_{\pi,k}$ is the actual liquid image of $Z_\pi$ in the ambient Gaussian observation quotient of [UC234](BOUNDED_GAUSSIAN_OBSERVATION_TOWER_UC234.md), computed in the full physical slots, before summing with any other partition. For the true finite normal jets the equivalent tuple of joint admissible center observations is supplied by [UC246](FINITE_NORMAL_JET_GAUSSIAN_OBSERVATION_UC246.md). Use the original retained vacuum in arity zero. By [UC243](OLDER_COLLISION_CLASSES_AMBIENT_COMPARISON_UC243.md), its map to the ambient scalar quotient is injective.

Define the labelled object as the finite direct sum of $A_{\pi,k}$ over the partitions at that arity. Two different partitions can have equal images if summed in the ambient quotient. Our equality compares actual images separately. It is realized by taking the original partition projections before applying the probe, not by projecting after ambient equality. In this category the image epimorphisms have cover-local representatives; the proofs below apply to whole differences in any one partition summand.

## 2. The restriction of a genuine retained partition

Let $I$ be the finite physical label set and $J=I\setminus\{i,j\}$ its set of survivors. Write $p$ for the coordinate projection onto $J$. Let $M_\epsilon(x)$ be the actual scalar factor $P_\epsilon(x_i-x_j)$ or $\kappa_\epsilon(x_i-x_j)$, according to the marked pair operation in 111. Its parity sign is applied outside the distribution map.

For a represented complete history, write its positive output as $D^\gamma_x q_* (i_\sigma)_* T_\epsilon$, with notation as in 108.7. Here $q$ forgets physical vertices, $i_\sigma$ inserts the source partition, and $T_\epsilon$ includes the whole scalar and distributional coefficient on its block coordinates. The history's retained partition $\pi$ is induced by $\sigma$ on $I$. Products with smooth weights and projections in the following identity are those of 108.4. For any compactly supported physical distribution $u$ at fixed positive regulator, transposition and the finite Leibniz rule give

$$
p_* \bigl(M_\epsilon D^\gamma u\bigr)
=
\sum_{\beta\leq\gamma}
(-1)^{|\beta|}\binom{\gamma}{\beta}\,
p_*D^{\gamma-\beta}\bigl((D^\beta M_\epsilon)u\bigr).
\tag{UC252.1}
$$

If $\gamma-\beta$ differentiates a deleted coordinate, that term is zero by compact support and testing against a pullback independent of that coordinate on the support. Otherwise those derivatives become outer derivatives in the surviving coordinates. Substitute $u=q_*(i_\sigma)_*T_\epsilon$. In each term the differentiated smooth weight pulls back along $q i_\sigma$, and the proper output projection is now $p q$. The scalar heat stage is permitted by 108.4 and the source partition $\sigma$ is unchanged. The finite normal insertions and the outer physical derivatives are the same typed operations of 108.4. This gives genuine whole histories with retained partition exactly $\pi|_J$, deleting empty blocks. At fixed positive regulator the inserted cutoffs used in defining these pullback tests give the same result because they are one near the compact support. Estimates of 108.4 hold on the completed coefficient stages and all specified derivative rows, with each term requesting only finitely many input seminorms and finite regulator powers. Therefore the formula applies to the complete histories directly. In particular, when the two survivors belong to different blocks, the output is in the actual complementary summand. By the normal-regularity and uniqueness argument of UC073, keeping these source histories cannot manufacture an extra diagonal contribution.

This representation of the result is used only to determine its one output summand and admissible source estimates. Positive-scale distributional identities identify the result on any equivalent representation, and the original rapid agreement is preserved by 108.4. Thus each marked contraction induces an actual map $Z_\pi\to Z_{\pi|_J}$, even when several complete histories form one source.

## 3. Observation, quantum identities and separated multiplication

If a difference in $Z_\pi$ is invisible at width $\epsilon^k$, the entire ambient marked Wick contraction of that difference is invisible by [UC228](GAUSSIAN_TESTED_QUANTUM_ALGEBRA_UC228.md) and UC234 with the original physical Wick regulator. Their result is for each actual smooth Gaussian or propagator multiplication followed by proper slot projection. Section 2 gives only one actual output partition for this term, so the ambient output estimate is already the estimate in $A_{\pi|_J,k}$. No extraction from an ambient observed class is required. For no survivors use the scalar observation, which is the identity. The same argument gives $d$ on each summand, since applying a physical derivative leaves its retained partition unchanged. These maps descend from the cover-local complete sources to actual liquid image maps. Finite sums and finite graded symmetrization respect them.

Compositions of marked deletions restrict the partition by the composite deletion. Therefore every termwise pairing in the commutator proof of 111 lands in the same actual partition on both sides. Equivalently apply the joint old-to-observed epimorphism to the original identities, using the just-proved factorization of every operator. This gives the signed square-zero $Q=d+\hbar\Delta$ and finite triangular $W=\exp(\hbar B)$ with its inverse, at each total weight, and the split weight completion.

For the actual disjoint exterior product, 108.4 supplies complete source closure and the induced partition is the disjoint union of the two labelled input partitions. Gaussian convolution acts on independent variables by the tensor identity of UC228. The finite Sobolev product bound with one rapid and one moderate factor proves descent on each partition pair. The old separated exterior product identities descend, including the common scalar unit. Wick transport via $W$ supplies the old associative separated Wick composition on the partitionwise images. These maps include finite families of separated subintervals of the working interval by compact support and extension. The assertion is about actual separated maps. The full mixed source class on overlapping opens still needs its own exterior product domain.

## 4. Two true pairs and finite normal derivative controls

For the marked crossing case take $(1,2)$ and $(3,4)$ as the actual blocks. Use anchor coordinates $u=x_2$, $v=x_4$, $t=x_1-x_2$ and $s=x_3-x_4$. Both pair coordinate Jacobians have absolute value one. UC073's finite center-to-anchor change permits finite derivatives of the jointly admissible center coefficients, so it suffices to compute one term $a_\epsilon(u,v)\partial_t^r\delta_0(t)\partial_s^m\delta_0(s)$. With the parity sign suppressed, deleting 1 and 3 tests the normal distributions against $M_\epsilon(u-v+t-s)$ and an independent survivor test in $u,v$. Thus the labelled output is

$$
(-1)^r M_\epsilon^{(r+m)}(u-v)\,a_\epsilon(u,v).
\tag{UC252.2}
$$

There is no differentiation of the survivor test in these anchors. In mean coordinates the corresponding finite center derivatives and the terms on the survivor tests are the same distribution by the finite shear. For $r=m=1$ and the even–even factor the result is $-\kappa_\epsilon(u-v)a_\epsilon(u,v)$ by $P_\epsilon''=\kappa_\epsilon$. Choosing a nonnegative smooth compact $a(u,v)$ with nonzero restriction to the diagonal gives a nonzero limit of its mass paired with a fixed compact test positive on that intersection. This is a nonvacuous signed normal derivative control before the fixed grading convention. At every positive regulator the result is a smooth distinct-source density in this control. Its concentration as the regulator shrinks does not make it a true pair-block history.

For deletion of 1 and 2 the weight in these coordinates is $M_\epsilon(t)$. The actual result is $\partial_s^m\delta_0(s)$ times

$$
(-1)^r M_\epsilon^{(r)}(0)\int a_\epsilon(u,v)\,du .
\tag{UC252.3}
$$

This keeps the second true block. With $r=2$ for a mixed even–odd edge and a compact nonnegative smooth coefficient of nonzero mass, the coefficient is nonzero because $\kappa_\epsilon''(0)=-\epsilon^{-2}\kappa_\epsilon(0)$. The scalar power in this control is only a fixed regulator loss. These two computations can be made on the same interval with intersecting center supports. They establish both output types as distinct actual partition statements, rather than assuming that an auxiliary probe assigns a partition to a general ambient class.

The proof uses the already admitted analytic histories and their typed smooth multiplication and proper projection. It neither constructs an ambient partition projector nor proves an unrestricted same-source product. It settles the marked crossing test and extends it to all unary contractions on the old retained partitions. Computing the classical cohomology of the full partitionwise observed complex and establishing larger overlapping product domains are separate questions.

## Frozen dependencies

| Source | Exact blob |
| --- | --- |
| [FINITE_PARTITION_TENSOR_UC073.md](FINITE_PARTITION_TENSOR_UC073.md) | 1201a231c6573fd09f71ecb74ceb667398cae58f |
| [MIXED_R1_NORMAL_PROFILE_PUSHDOWN_108.md](MIXED_R1_NORMAL_PROFILE_PUSHDOWN_108.md) | 587c15fd6e24f6e6b14de574ff878221cdbd5cb6 |
| [RENORMALIZED_QUANTUM_STRUCTURE_111.md](RENORMALIZED_QUANTUM_STRUCTURE_111.md) | b7b1e5f970904d6e7de065a4fedd382e212a3022 |
| [COMBINED_PARAMETER_LIQUID_REALIZATION_126.md](COMBINED_PARAMETER_LIQUID_REALIZATION_126.md) | 5b05c6147d237ca1d22e4dcbce9262b0f038c163 |
| [GAUSSIAN_TESTED_QUANTUM_ALGEBRA_UC228.md](GAUSSIAN_TESTED_QUANTUM_ALGEBRA_UC228.md) | bc5ea5fdc7fefcf52d72970fa43d50e67e2c2b18 |
| [BOUNDED_GAUSSIAN_OBSERVATION_TOWER_UC234.md](BOUNDED_GAUSSIAN_OBSERVATION_TOWER_UC234.md) | d52ff527b010903fa7af2f2ee1f252629f7fd6c5 |
| [OLDER_COLLISION_CLASSES_AMBIENT_COMPARISON_UC243.md](OLDER_COLLISION_CLASSES_AMBIENT_COMPARISON_UC243.md) | 4cdf09c82f07f555a6f77e553c3e3aa012aae84c |
| [FINITE_NORMAL_JET_GAUSSIAN_OBSERVATION_UC246.md](FINITE_NORMAL_JET_GAUSSIAN_OBSERVATION_UC246.md) | 2d2e3b72acffe5bd1133649244e1b94e8305587c |
| [PAIR_DIAGONAL_QUANTUM_GAUSSIAN_CLASSES_UC249.md](PAIR_DIAGONAL_QUANTUM_GAUSSIAN_CLASSES_UC249.md) | b53ce47dfd74057217692940e0340e09af4d5ab1 |
