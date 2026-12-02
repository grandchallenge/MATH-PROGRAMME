# EXT-015 follow-on / UC150 — a moving-center obstruction in the mixed overlap domain

**Theorem.** On the actual source-controlled mixed free-scalar model, there is no same-open binary cochain product, natural for inclusions of physical opens and restrictions of smooth parameters, that extends the separated Wick maps on all inputs. The obstruction occurs in the two-slot component with quantum power zero, for one fixed and one moving point source on a line. It persists with the original whole-family rapid corrections. In the separately established scalar sector, moving smooth center coefficients have no such obstruction.

## 1. Exact setting and inputs

Use ZFC, the original real liquid site, the compact-history image of 108.7, the actual rapid quotient, and the joint parameter rule of 126 and 135. It is enough to work on the profinite singleton, though the sought product would have to work on all admitted tests. Take the two-slot coefficient of the weight-two, degree-zero output of any putative product. This is a question about equality of actual cochains modulo the rapid relation and naturality of their parameter sections. Agreement only up to cochain boundary is a different condition.

| Input at protected cut 9dc4484ba6dc9e5eafa3ca64e7d3ab0bbc0aba79 | Exact Git blob |
| --- | --- |
| [036 obstruction for a finite scalar readout](R2_MOVING_ATOM_CUSP_OBSTRUCTION_036.md) | 5e12698e5e9170fe495d336caa3f5a29eff8f7f3 |
| [108 mixed source class and rapid relation](MIXED_R1_NORMAL_PROFILE_PUSHDOWN_108.md) | 587c15fd6e24f6e6b14de574ff878221cdbd5cb6 |
| [111 actual Wick maps](RENORMALIZED_QUANTUM_STRUCTURE_111.md) | b7b1e5f970904d6e7de065a4fedd382e212a3022 |
| [126 source-controlled parameter rule](COMBINED_PARAMETER_LIQUID_REALIZATION_126.md) | 5b05c6147d237ca1d22e4dcbce9262b0f038c163 |
| [135 all-open source model](SOURCE_CONTROLLED_COMPLETED_WEISS_135.md) | 62d91e9d5f38fc85cf2793507d887d526eccce7a |
| [147 two-slot normal-regular estimates](WEIGHT_TWO_DIAGONAL_JET_COMPARISON_147.md) | 89b3d4a835f3750114e983854585e33d8184cb1f |
| [149 acceptance of the two-slot estimates](WEIGHT_TWO_DIAGONAL_JET_ACCEPTANCE_149.md) | 8b682e19407eb15b8ae922129771067970a8e688 |

Fix a physical interval $U$ about zero and a compactly contained parameter interval $A\subset U$ about zero. For $a\in A$ take the two even one-slot inputs

$$
u(a)=\delta_0,\qquad v(a)=\delta_a .
\tag{UC150.1}
$$

Use constant regulator families. The common physical support is compact after shrinking $A$. In arity one the R1 cone can be the whole punctured cotangent cone because there is no nonzero partition conormal in that arity. Each parameter derivative of $v$ is a signed spatial derivative of the delta. Its Fourier transform has polynomial growth of the corresponding order with a phase of modulus one. For any finite jet row, choose an ambient negative Sobolev order larger than the highest derivative order in the row plus $1/2$. Dominated convergence gives continuity there for all listed derivatives. This gives genuine 126 rows, after a finite order relaxation for each deeper row. The stationary source uses the same support and cone. Both inputs are actual allowable sections on $A$.

For any $a_0\ne0$, shrink around $a_0$ in parameter so that the moving source remains in a small physical subinterval disjoint from a small subinterval containing zero. In that neighborhood naturality would make the product agree with 111.10 after physical extension by zero. The two-slot term of the Wick product in quantum power zero is the normalized symmetric exterior product, since every cross contraction carries positive quantum power. Its value at $a_0$ is therefore the rapid class of

$$
D_{a_0}=\tfrac12\delta_{(0,a_0)}+\tfrac12\delta_{(a_0,0)} .
\tag{UC150.2}
$$

At any given nonzero parameter this is an admitted kernel. At zero the literal product of the point sources also has a separate admitted representative, namely the pushforward of $\delta_0$ along the pair diagonal. Pointwise existence is compatible with the obstruction below.

## 2. A necessary estimate for any hypothetical output

Suppose the sought product is defined on these parameter sections. At the coefficient singleton, shrink to a parameter chart around zero on which its two-slot coefficient has an actual source-controlled representative $w_\epsilon(a)$. This is the local 126 rule before sheafification, with finitely many whole histories and fixed physical compact supports and cones. Order relaxations for deeper derivative rows leave those histories and cones fixed. Only the row of derivative order zero is needed here.

Use the coordinates $c=(x+y)/2$ and $z=x-y$ for the two retained slots. In each term of the representative, the two retained labels lie in the same old block or different old blocks of (108.7). The same-block terms are supported on $z=0$ at every positive regulator, after the proper projections and physical derivatives. For the distinct-block terms apply (147.4)–(147.7). Pullback of a pure normal covector to block coordinates is an opposite pair on the two retained old blocks. This is excluded at their coincidence by the admissibility bound. Compact support and closed cones give a relative-coordinate strip common to the finite histories, with the fixed-order estimate (147.5) there. It bounds the distinct-block part as a smooth function of $z$ taking values in distributions of the center. For each requested normal derivative the bound is polynomial in the inverse regulator at a fixed tangential Sobolev order. These are the established estimates on whole completed source stages, including hidden vertices and projected normal jets.

Choose $a_0\ne0$ in the shrunk parameter chart sufficiently close to zero so that $z=-a_0$ lies strictly inside a smaller common strip in (147.5). Fix compact smooth cutoffs $\theta(c)$ and $\chi(z)$ which take value one at $c=a_0/2$ and $z=-a_0$, respectively. Choose the relative cutoff inside that strip and away from both zero and $+a_0$. Then the same-block terms give zero against every test using this cutoff. Apply (147.5) at normal derivative orders zero and one, pairing with the fixed $\theta$. The localized distinct-block part, after this center pairing and multiplication by $\chi$, is a compactly supported function of $z$. Its first derivative has an integral norm bounded by $C\epsilon^{-N}$ for some nonnegative integer $N$. The constants may depend on the already fixed $a_0$ and cutoffs. One integration by parts gives, for $\lambda\ge1$,

$$
\left|\left\langle w_\epsilon(a_0),
    \theta(c)\chi(z)\cos(\lambda(z+a_0))\right\rangle\right|
\le C\epsilon^{-N}\lambda^{-1}.
\tag{UC150.3}
$$

The cutoffs were chosen after fixing the common strip, and the test with frequency $\lambda$ is used only in this inequality. It does not enter the definition of the analytic source stage.

## 3. Separation modulo all rapid corrections

With $\lambda=\epsilon^{-N-1}$ the actual pairing (UC150.3) tends to zero. The fixed distribution (UC150.2) pairs to $1/2$ against the same tests for every $\epsilon$. The first point in (UC150.2) is isolated by the relative cutoff, and the phase at $z=-a_0$ is zero. If the required equality of classes held, the actual difference $w_\epsilon(a_0)-D_{a_0}$ would have a fixed finite negative Sobolev order $-t$ in which it is rapid at every regulator power. This follows by restriction to the parameter point from the local quotient, or by the admitted actual evaluation at a singleton and the fixed-order rapid definition. The chosen test has $H^t$ norm bounded by a fixed power of $\lambda$: choose any nonnegative integer above $t$ and differentiate the fixed compact cutoffs and the cosine through that order. The resulting polynomial loss in $\epsilon$ can be absorbed by requesting a larger decay power of the difference at the same order. Thus the difference pairing tends to zero, contradicting the different limits. This proves the theorem without any assumption that all parameter point values detect a section.

The proof accepts every possible actual representative of the supposed output, chooses its common strip, and only then selects the nonzero parameter and test oscillation. Shrinking the parameter neighborhood or using a larger but finite collection of source stages still yields a possible test in a strip of positive width. A whole-family rapid change cannot mask it. The fixed-order Sobolev estimate for exterior products in separate variables still gives a class in the ambient moderate/rapid quotient. The failure is its representability by an admissible mixed source family crossing zero, even if the extension attempts to choose an output other than the literal product at zero.

This differs from the scalar cusp in 036. The obstruction here precedes contraction and applies to the enriched distribution-family target, even though each fixed parameter has an admissible representative. It concerns a strict cochain product and gives no obstruction to maps that identify additional cochain boundaries or to an enlarged class with new parameter-collision sources. An enlarged construction would have to accommodate moving cross-collision conormals and prove again that later Wick contractions preserve the declared equality.
