# EXT-015 follow-on / UC147 — overlapping quantum products of scalar collision kernels

**Theorem.** For the declared one-dimensional Gaussian/Wick model, the scalar heat-space and finite normal-jet sector of 105, taken in the actual rapid quotient of 108, admits a same-open quantum multiplication. Inputs may have overlapping physical support, without a lower bound on the distance between their supports. This multiplication preserves the scalar sector, is graded commutative, associative and unital, and has the existing square-zero quantum differential as a derivation. Its restriction to separated opens is the existing Wick structure map. It applies to finite products at all total weights and to the specified formal completion. The proof uses actual families on fixed liquid stages and genuine smooth parameter rows.

## 1. Domain and exact inputs

Work in ZFC at the original fixed real liquid site and Wick scale. Use the compactly supported scalar sector $\mathcal C_n(U)$ of 105.10 on an open $U$ of the line. An input of arity $n$ is a finite sum of actual families $\partial^\beta(i_\sigma)_*a_\epsilon$, where $\sigma$ is a partition of the physical slots, the coefficient is scalar in an admitted fixed-index stage of 105, and the density and finite derivatives are the actual ones. Terms with smooth compact coefficients on a collision stratum are included even when their induced distribution in the slot variables is singular. The arity-zero sector has the scalar regulator unit and the admitted scalar regulator stages. Take the image $\mathcal Z^{\mathrm{sc}}_n(U)$ of this domain in 108.10, with the inherited rapid relation for whole actual families. For manifold parameters use actual compatible source derivatives on fixed stages in the sense of 126.

| Input at protected cut 9dc4484ba6dc9e5eafa3ca64e7d3ab0bbc0aba79 | Exact Git blob |
| --- | --- |
| [105 scalar heat spaces and operators](GAUSSIAN_WICK_COLLISION_NORMAL_FORM_105.md) | a8ce66ff0edec33e2aff299550fca2089d671033 |
| [108 actual quotient and operator rules](MIXED_R1_NORMAL_PROFILE_PUSHDOWN_108.md) | 587c15fd6e24f6e6b14de574ff878221cdbd5cb6 |
| [111 quantum operations](RENORMALIZED_QUANTUM_STRUCTURE_111.md) | b7b1e5f970904d6e7de065a4fedd382e212a3022 |
| [113 accepted quantum scope](QUANTUM_STRUCTURE_ACCEPTANCE_113.md) | e9e0ff6ff3719c23b895e21e9d1e96117a393efe |
| [126 actual parameter rows](COMBINED_PARAMETER_LIQUID_REALIZATION_126.md) | 5b05c6147d237ca1d22e4dcbce9262b0f038c163 |
| [135 compact localization and all-open model](SOURCE_CONTROLLED_COMPLETED_WEISS_135.md) | 62d91e9d5f38fc85cf2793507d887d526eccce7a |

## 2. Exterior product on overlapping physical supports

Keep the slot labels of the two inputs disjoint before graded symmetrization. Write $\sigma\sqcup\tau$ for their union partition. Its center variables have one coordinate for each block in either input. This imposes the old block equations and leaves cross-input center coordinates independent, including at points where those coordinates happen to coincide. If $a_\epsilon,b_\epsilon$ are the two center coefficients, their joint coefficient is

$$
(\pi_1^*a_\epsilon)(\pi_2^*b_\epsilon),
\tag{UC147.1}
$$

with the two vertex-forgetting projections from the combined center configuration. Each projection lifts to the full heat space by 105.4. In particular the preimage of a target partition is the same partition on the retained vertices with singleton forgotten vertices. Changing the retained anchor for either projection changes its center coordinate by an affine function of the combined center and relative coordinates. Such changes are smooth in the blown-up charts and preserve the compact support estimates with the corresponding derivatives. If an input has no slots, its coefficient just pulls back along the regulator coordinate, the zero-relative-dimensional case of 105.4.

In a compact combined chart, each target defining function is a positive smooth unit times a product of powers of source defining functions. Substituting this formula into the power/logarithmic expansion gives fixed output index and lower-weight data, including full Taylor units and logarithmic binomial terms. Each target remainder estimate requires finitely many input remainder estimates and the bounds of the other factor. This is the scalar pullback and multiplication estimate of 105.6 on these particular projections. The joint chart includes all cross-input and simultaneous collision faces. Neither the index bound nor the proof uses separation of the two compact physical supports. For arbitrary opens each fixed compact support is covered by finitely many such ambient charts as in 135; all maps on the actual families commute with extension by zero from a compactly containing open.

At positive regulator the exterior product of the differentiated jet insertions is precisely the differentiated insertion for $\sigma\sqcup\tau$ of (UC147.1). This follows from product test pairings for spatial distributions and multiplicativity of product densities. Each physical derivative on one slot list acts on its own tensor factor. If the terms have hidden projected vertices one can either use the output jet normal form of 105.6 first or take the product on the independent source variables and apply the product projection. The two give the same actual family by proper integration and test pullback. There is no pullback to a cross-input diagonal and no product of two singular counterterms on the same variables in (UC147.1).

The bilinear stage bounds are continuous and extend to completed coefficient tensors by the completed projective source estimates of 108.4. Actual positive evaluation gives the exterior product, a map on distributions in independent variables, so it respects every relation between whole source presentations. Continuous profinite coefficient families lift locally on projective covers through fixed complete sources as in 108; the bounds apply on these stages and actual equality gives descent. For smooth parameter rows the product rule is the finite derivative sum of the actual products of the lifted coefficients of the two rows. These are continuous lifts through the prescribed output stages. If the two parameters are shared, pulling back along the parameter diagonal is the ordinary smooth pullback on the parameter charts. This is a statement about the actual joint rows of 126 rather than their point values.

## 3. The existing negligible-error rule and quantum identities

For compact actual distributions in independent variables, with $s,t\ge0$, the Fourier transform of the exterior product is the product of the two Fourier transforms. Hence

$$
\|u\boxtimes v\|_{H^{-(s+t)}}\le
\|u\|_{H^{-s}}\|v\|_{H^{-t}} .
\tag{UC147.2}
$$

Indeed $1+|\xi|^2+|\eta|^2$ dominates both $1+|\xi|^2$ and $1+|\eta|^2$. For a mixed regulator/parameter derivative use the finite Leibniz sum. When one whole family is rapid, each term has one fixed-order rapid bound and one polynomially bounded moderate bound. Raising the input rapid power absorbs the fixed regulator loss. The maximum of the finitely many output Sobolev orders for that derivative does not depend on the requested output power. This proves ideal preservation on whole actual differences, including cancellation between histories, without a cone restriction for this independent-variable product. It is distinct from analytic closure in the declared scalar class, which was proved in Section 2. Thus the exterior product descends to the same rapid quotient used by 108 even when supports meet.

Use the actual graded symmetrization of the exterior product for $\mu_{\mathrm{cl}}$. It is associative, graded commutative and unital. At the kernel level the two normalized symmetrizations for an iterated product give the full symmetrization, since the full permutation average absorbs each subgroup average, with Koszul signs. The free differential $d$ differentiates one slot at a time with the graded derivation sign. This proves its derivation rule on the new domain. The operators $B$ and $\Delta$ preserve the scalar sector by 105.6 and 108.4, using scalar edge multiplication, finite normal derivatives and proper slot forgetting. They preserve the rapid quotient, and 111.2 supplies their commutator identities on it. Set

$$
W=\exp(\hbar B),\qquad
\mu_Q=W\mu_{\mathrm{cl}}(W^{-1}\otimes W^{-1}),\qquad
Q=WdW^{-1}=d+\hbar\Delta .
\tag{UC147.3}
$$

All contractions lower arity by two, so the exponential is finite termwise and preserves the total weight $n+2k$ on arity $n$ and quantum power $k$. All weights are nonnegative. Fixed-weight products use finitely many input weight splits, and the split formal completion preserves the identities. Inserting $W^{-1}W$ at the intermediate step in any parenthesization gives the same iterated exterior product followed by the same $W$. The same transport proves the quantum derivation law, graded symmetry and unit. The rule is natural under open inclusions and restricts exactly to 111.10 for separated opens. Writing (UC147.3) in subtraction-record coordinates means reconstructing the whole actual class first and putting the output in its canonical record. Coherence does not require equality of separately prepared finite remainders.

For labelled inputs at positive regulator, $B$ on the combined slot list has the internal contractions of each input and the cross-input contractions. These are sums of constant-kernel pair operations, which commute as even operators on distinct surviving slots. Terms sharing a deleted slot vanish in either order. The internal terms cancel in (UC147.3), leaving the exponential of cross contractions. This gives an exact check of the individual Wick channels and their combinatorics before taking physical coefficients.

## 4. Quartic and three-input controls

For a compact smooth $f$ on $U$, insert the local even observable $\int f(x)(\partial_x\phi(x))^4\,dx$ by the four-slot diagonal jet, with one derivative in each slot. Use unnormalized quartics and the Wick convention of 111.10. A cross contraction of slope slots at $x,y$ is $\partial_x\partial_y P_\epsilon(x-y)=-\kappa_\epsilon(x-y)$. At three cross contractions of two quartics, there are $\binom{4}{3}^2 3!=96$ matchings, leaving one slope slot at each center. The kernel of that channel is therefore $-96\hbar^3\kappa_\epsilon(x-y)^3$ multiplying the two-center coefficient with the two remaining decorated slots.

Take $c=(x+y)/2$, $z=x-y$ with unit absolute Jacobian, and the actual normalized Gaussian of 111. With $C=1/(2\pi\sqrt{3})$, the distributional expansion in the difference is

$$
\kappa_\epsilon(z)^3
=C\epsilon^{-2}\delta_0(z)+\frac{C}{6}\partial_z^2\delta_0(z)
+O(\epsilon^2).
\tag{UC147.4}
$$

After $z=\epsilon u$ the mass is $C$ and the normalized second moment of $u$ is $1/3$. The Taylor coefficient is half the second moment. To obtain the stated strong remainder, use the fourth-derivative Taylor remainder and the vanishing of odd Gaussian moments. The constants are uniform on compact sets of smooth parameter derivatives and bounded physical test seminorms, including translations of $f,g$ through overlapping supports on a compact translation range. Differentiating the integral Taylor remainder in the regulator gives $O(\epsilon^{2-j})$ for each fixed regulator derivative of order $j$ with finitely many more test seminorms. No inverse distance between supports occurs. The full normal derivative acts on all factors of the test pairing. For $f=g$ nonconstant, pair with a field of slope one near their common compact support. The integrated second normal derivative of $f(c+z/2)f(c-z/2)$ at $z=0$ is $-\int (f')^2$, so the signed finite coefficient in this channel is $16C\int(f')^2$ multiplying $\hbar^3$. This verifies a nonzero finite term with the actual sign. Two cross lines give $\kappa_\epsilon^2$, which has a pole of order one and zero finite coefficient by Gaussian parity. A third contraction along the same difference produces (UC147.4). In particular carrying forward the finite coefficient of the two-line channel loses the next finite term. Even replacing the two-line family by its pole jet loses the second normal derivative, because multiplication of that jet by $\kappa_\epsilon$ produces only a pure pole supported at $z=0$.

For three labelled quartics choose two edges between $x,y$ and one each between $x,z$ and $y,z$, with distinct slots for all edges. Both parenthesizations contain exactly this indexed matching with the same coefficient. They use the same actual scalar weight $\kappa_\epsilon(r)^2\kappa_\epsilon(t)\kappa_\epsilon(t-r)$ in $r=x-y,\ t=x-z$ before projection. Its normalized Gaussian has precision matrix with rows $(3,-1)$ and $(-1,2)$. Integrating normal variables gives the pole $C_3\epsilon^{-2}\delta_{(0,0)}$, with $C_3=1/(2\pi\sqrt{5})$, and the finite term

$$
\frac{C_3}{10}
  \left(2\partial_r^2+2\partial_r\partial_t+3\partial_t^2\right)
      \delta_{(0,0)} .
\tag{UC147.5}
$$

The inverse precision matrix is one fifth of the matrix with rows $(2,1)$ and $(1,3)$. Taylor expansion in the two coordinates proves (UC147.5) with the same uniform remainder argument, including its mixed derivative. This tests a simultaneous collision in two distinct groupings on actual records. On supports at a fixed positive separation all cross slope kernels are Gaussian tails, hence rapid with their derivatives, as required by 111.3. No estimate for the crossing family requires such separation.

## 5. Boundary of the extension

The closure theorem concerns the scalar heat-space and finite normal-jet sector, including singular diagonal observables with smooth center coefficients. For general mixed 108 inputs, (UC147.2) still controls the independent-variable exterior product in the ambient moderate/rapid quotient. Membership of that product in the admitted analytic image is a separate condition. Two conic coefficients on distinct input slot lists can have opposite covectors on a new cross-collision conormal. The next analytic problem is to give an admissible representation for those products when possible, or an actual obstruction for families of moving singular centers, allowing whole-family rapid corrections. The theorem supplies a multiplication of enlarged records with a separate physical readout. It uses the undeformed free action and the declared fixed normalization, and the older support comparison retains its own domain.
