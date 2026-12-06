# EXT-015 follow-on / UC279 candidate — prescribed Gaussian width detects the moving point product

**Candidate claim.** In the actual original whole-history class of 108 with the ordinary complete parameter rows of 126, fix any positive integer auxiliary width exponent $k$ as in UC234. The ambient Gaussian-tested product of the two one-slot rows $\delta_0,\delta_q$ has no single original two-slot local source witness near $q=0$ at that prescribed width. The witness may depend on $k$. This improves the per-stage choice in UC278 and uses the unchanged one-dimensional Gaussian/Wick model. It concerns the original curve of products and its two-slot component.

## 1. Fix the putative source stage and a nonzero parameter

At the coefficient singleton use the local witness rule of 126. Work over one compact chart near zero. Every term of a witness is a finite fixed source history 108.7. At a parameter point its complete coefficient belongs to $E_{s,K,\Gamma}\widehat\otimes_\pi S_\lambda$ or a finite direct sum of such stages. At positive regulator the two retained labels of a source are either in the same old block or in different old blocks. Choose a positive parameter $q_0$ small enough after fixing all compact supports and cones, as specified in §2. Test near the ordered point $(0,q_0)$ with smooth compact $\theta(c)$ and $\chi(z)$ in the center $c=(x_1+x_2)/2$ and relative coordinate $z=x_2-x_1$. Take both cutoffs equal to one at their required point. Take the relative support inside $(q_0/2,2q_0)$, so the test sees neither the true joined part nor the other ordered point $(q_0,0)$ in the even average.

For a distinct-block term, transpose the physical projection and finite derivatives onto $\theta(c)\chi(z)\exp(i\lambda(z-q_0))$. On the source block coordinates $w$, $z=\ell(w)=w_j-w_i$ with $i\ne j$. The result is a finite sum of terms

$$
c_\alpha\lambda^{m_\alpha}
\langle T,a_\epsilon(w)b_\alpha(w)e^{i\lambda\ell(w)}\rangle
$$

times a unit-modulus phase. Here the fixed functions $b_\alpha$ are cutoffs and their pulled-back derivatives, and fixed compact localization is understood on the input supports. This formula holds on the completed stages by the same finite-seminorm estimates as 108.7.

## 2. Separate clusters of old block coordinates on finitely many patches

For each fixed finite support and each partition $\sigma$ of the source block labels, the original coefficient cone avoids the fixed normal subspace of $\Delta_\sigma$ above $\Delta_\sigma$. On the spatial compact support and unit covectors this yields a positive angular separation on a sufficiently small physical neighborhood of $\Delta_\sigma$. There are finitely many source histories and partitions. Hence decrease $q_0$ so every source configuration at distance at most $C_d q_0$ from one of these diagonals lies in the corresponding neighborhood. Here $C_d$ may be chosen as $4\sqrt d$ on a history with $d$ old blocks.

On a source support point with $\ell(w)\in(q_0/2,2q_0)$, group points of the line into connected clusters by joining pairs within $q_0/(8d)$. Each cluster has diameter less than $q_0/8$. The two retained blocks lie in different clusters. Distinct clusters have positive separation. This remains true on a small open patch with the same cluster label lists, with diameter bounds $q_0/4$ and with a positive uniform gap on each smaller closed patch. Pass to a finite collection of patches and a cutoff partition on the physical compact source support. Write $\pi$ for the cluster partition on one patch and $\sigma$ for its join with the equality of $i,j$. The diameter of the joined cluster is at most $2q_0+q_0/2$ on the patch. Thus this patch is within $C_d q_0$ of $\Delta_\sigma$. The cone there stays a positive angle away from the linear conormal $N^*\Delta_\sigma$. Choose spatial cutoffs to keep this separation on the support of the localized $T$.

Use an orthogonal splitting $w=(u,v)$ into the span of cluster translations and its orthogonal complement. The conormal subspace is

$$
N^*\Delta_\sigma=\{0\}_u\oplus\mathbb R^{\dim v}\;+\;\mathbb R\ell .
$$

Here $\ell$ also denotes its frequency covector. Its projection on the cluster translations is nonzero because the two retained blocks are in different clusters.

The crucial scalar bound is that each cluster translation lifts to a smooth b-vector field on the heat resolution over this patch. Any blowup center meeting the patch is the zero-scale cut of a partition diagonal using only equalities internal to the clusters. The local translations preserve every such center and the original boundary. Their flows lift at every blowup to flows preserving the proper transforms of the remaining centers and all new boundary faces. Differentiation gives the claimed b-vector fields. Scalar conormal weights in 105 are preserved by arbitrary iterates of these b-derivatives. The finitely many fixed lower weights are bounded by one inverse regulator power on a compact patch since the regulator is a positive unit times a monomial in the heat faces. For each fixed number $N$ of $v$ derivatives, first use 105.6 to pass to finitely many enlarged stages. The unscaled $u$ derivatives then preserve the new fixed lower weights. The constant physical derivatives commute. Consequently, for the scalar coefficient times all fixed cutoffs, for every $m,N$ one has

$$
|\widehat{a_\epsilon b}(\eta_u,\eta_v)|
\le C_{m,N}\epsilon^{-P_N}(1+|\eta_u|)^{-m}(1+|\eta_v|)^{-N}
$$

with $P_N$ independent of $m$. Increase weights and use a finite number of physical derivatives if needed to obtain exactly this Fourier inequality. The powers may depend on the requested $v$ decay and the fixed source stage. Output cutoffs remain in the same compact geometry.

## 3. Arbitrarily small polynomial frequency exponents detect the failure

For each patched pairing split Fourier convolution into $|\eta_u|\le c\lambda$ and its complement. On the first region choose the fixed $c>0$ small. The vector $-\lambda\ell-\eta$ is uniformly close in angle to $N^*\Delta_\sigma$ and has length at least $c'\lambda$, because its $u$ component has length at least $\lambda|\ell_u|-|\eta_u|$. The Fourier transform of the localized $T$ decays there to any chosen order, bounded by an off-cone seminorm. The integral of the scalar Fourier transform costs one fixed power of $\epsilon^{-1}$ by the preceding bound with fixed integrable decay orders. Thus the first region gives $C_L\lambda^{-L}\epsilon^{-P}$ with $P$ independent of $L$.

On the complementary region the Fourier transform of $T$ grows at most polynomially, with some fixed degree $D$ on the fixed source. Since $\lambda\le|\eta_u|/c$ there, that growth is bounded by $C(1+|\eta_u|)^D(1+|\eta_v|)^D$. First choose $N>D+\dim v+1$ once. Arbitrarily high $u$ decay gives the same type of bound $C_L\lambda^{-L}\epsilon^{-P_N}$ with fixed $P_N$ independent of $L$. All these inequalities are products of finitely many seminorms on the fixed two factors. The completed projective tensor inherits them, and taking the finite test partition and finite Leibniz terms preserves them. In particular at $\lambda=\epsilon^{-a}$ with any fixed $a>0$, the raw pairing of the candidate is rapid. The distinguished point product pairs to one in the ordered case and to one half after even symmetrization.

## 4. Transfer the test to exactly the stipulated Gaussian width

Choose $0<a<a'<k$ and put $R=\epsilon^{-a'}$. In physical Fourier variables let $\Pi_R$ be a fixed smooth cutoff equal to one on the ball of radius $R/2$ and supported inside the ball of radius $R$. The raw test $\varphi_\epsilon=\theta(c)\chi(z)\exp(i\lambda(z-q_0))$ has Fourier transform a translate of one fixed Schwartz function, at frequency of size $O(\lambda)$. Thus $(1-\Pi_R)\varphi_\epsilon$ is rapid in each fixed Sobolev norm. Define $\psi_\epsilon$ by Fourier transforming $\Pi_R\varphi_\epsilon$ and multiplying on its support by the reciprocal Gaussian factor $\exp(\epsilon^{2k}|\xi|^2/2)$. This multiplier is bounded by a fixed constant there. Every prescribed Sobolev norm of $\psi_\epsilon$ therefore has a fixed polynomial regulator bound. Spatial convolution at width $\epsilon^k$ satisfies $\mathcal G_{\epsilon^k}\psi_\epsilon=\Pi_R\varphi_\epsilon$ exactly. Tests may be taken over the line after compact physical localization of the source, by the Gaussian tail comparison of UC228 and UC234.

If one candidate witness agreed with the point product at the prescribed width near the collision, restrict to $q_0$ in its chart. The smoothed difference is rapid in one finite weak Sobolev order and so pairs rapidly with $\psi_\epsilon$. The omitted high-frequency part gives a rapid pairing on the original difference as well, since that original difference is moderate at one fixed order. Thus the raw pairings with $\varphi_\epsilon$ must agree modulo rapid errors, in contradiction to §3. The cutoff and two polynomial frequencies used in the test depend on the prescribed $k$, with $q_0$ and localization allowed to depend on the candidate's fixed physical stage. In particular $k=1$ is covered. Real test pairings can use the cosine, with the same argument at both signs.

## 5. Scope and hostile controls to verify

This is the top arity term. Contraction terms have positive quantum power and cannot change it. The proof requires the actual 105 heat resolution with scalar polyhomogeneous conormal weights, original R1 exclusion of all partition conormals including a joined partition, and the fixed source stages of 108/126. It applies to finitely many arbitrary hidden vertices and tensor-completed coefficients through the patch and seminorm estimates. It gives no assertion for an enlarged graph whose scalar coefficient fails the cluster-translation bounds. It does not identify the full ambient observed algebra with the original admissible histories.

Review the existence of a uniform separation near each joined diagonal on compact support, the legal local blowup lifting with clusters separated, the independence of the regulator exponent from the number of cluster-translation derivatives, the Fourier angular split, cutoff of the inverse Gaussian, and the categorical passage from the actual local witness to the fixed parameter value before claiming acceptance.

## 6. Frozen dependencies

| Frozen source | Git blob |
| --- | --- |
| [GAUSSIAN_WICK_COLLISION_NORMAL_FORM_105.md](GAUSSIAN_WICK_COLLISION_NORMAL_FORM_105.md) | a8ce66ff0edec33e2aff299550fca2089d671033 |
| [MIXED_R1_NORMAL_PROFILE_PUSHDOWN_108.md](MIXED_R1_NORMAL_PROFILE_PUSHDOWN_108.md) | 587c15fd6e24f6e6b14de574ff878221cdbd5cb6 |
| [COMBINED_PARAMETER_LIQUID_REALIZATION_126.md](COMBINED_PARAMETER_LIQUID_REALIZATION_126.md) | 5b05c6147d237ca1d22e4dcbce9262b0f038c163 |
| [WEIGHT_TWO_DIAGONAL_JET_COMPARISON_147.md](WEIGHT_TWO_DIAGONAL_JET_COMPARISON_147.md) | 89b3d4a835f3750114e983854585e33d8184cb1f |
| [MOVING_CENTER_OVERLAP_OBSTRUCTION_UC150.md](MOVING_CENTER_OVERLAP_OBSTRUCTION_UC150.md) | e84a13f555e87f8cc4d17a170223a5a3a4e8481c |
| [GAUSSIAN_TESTED_QUANTUM_ALGEBRA_UC228.md](GAUSSIAN_TESTED_QUANTUM_ALGEBRA_UC228.md) | bc5ea5fdc7fefcf52d72970fa43d50e67e2c2b18 |
| [BOUNDED_GAUSSIAN_OBSERVATION_TOWER_UC234.md](BOUNDED_GAUSSIAN_OBSERVATION_TOWER_UC234.md) | d52ff527b010903fa7af2f2ee1f252629f7fd6c5 |
| [OVERLAPPING_DELTA_PATH_SOURCE_OBSTRUCTION_UC276.md](OVERLAPPING_DELTA_PATH_SOURCE_OBSTRUCTION_UC276.md) | 48f48be2779c7d61516c1a5d923f3e951d2c601b |
| [MOVING_POINT_PROBE_ACCEPTANCE_UC278.md](MOVING_POINT_PROBE_ACCEPTANCE_UC278.md) | c4f91e7531913ea7601ff46649ce5b23f723259e |
