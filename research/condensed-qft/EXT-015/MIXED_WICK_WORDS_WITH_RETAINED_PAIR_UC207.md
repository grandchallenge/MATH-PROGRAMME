# EXT-015 follow-on / UC207 — mixed Wick words with a common retained pair

**Candidate theorem.** On the quadratic chart of [UC204](BRANCH_AND_ORIGIN_RECORD_GLUING_UC204.md), finite Gaussian/Wick words in the two prescribed separations have four exact source quotients. Which quotient a word sees depends on which separations its kernels concentrate on. Their sum has a common actual retained-family quotient. Each further factor in either separation acts on that quotient and preserves the original derivative-rapid relation, including cancellations across words. The exact split into a smooth bulk and a Schwartz remainder induces a change-of-cutoff identity on this domain.

## 1. Category and actual word

Work in the real liquid heart at exponent $p$ for a fixed $0<p\le 1$, with the compact ordinary box and smooth fixed-order compact-spectrum stage of UC204. Use $a$ as the common real parameter, $v$ as the separation of the retained slopes at $A,A+v$, and $L=a^2-v^2$. The source is $M=C^\infty_K(\mathbb R^2,E)$ with the fixed real spectral Banach stage $E$ from [UC201](VARIABLE_SPECTRAL_JET_QUOTIENT_UC201.md). Let $f_\mu(a,v)=\langle\mu(a,v),|v|^{i\tau}\rangle$ off $v=0$, as a locally integrable function. The stage norm bounds $f_\mu$ by a seminorm times $(1+|\log|v||)^m$. Derivatives holding $v$ fixed have the same type of bound.

Use the actual Gaussian propagator $P_\epsilon(z)=\epsilon P_1(z/\epsilon)$ with $P_1=\kappa_1*(|\cdot|/2)$, so $P''_\epsilon=\kappa_\epsilon$. Work with products

$$
g_{\epsilon}(a,v)=\prod_{i=1}^{r}P_\epsilon^{(j_i)}(L)
                      \prod_{k=1}^{s}P_\epsilon^{(n_k)}(v)
$$

with all orders fixed nonnegative integers, including empty groups. Fixed Wick orientation signs can be absorbed as scalar factors. These products include disjoint labelled Wick pairs with these prescribed differences when their pair centers are separated. The two retained slope slots are kept in every record discussed here. The positive-scale word is evaluated by

$$
T_g(\mu)_{a,\epsilon}(\phi)
  =\int f_\mu(a,v)\,g_\epsilon(a,v)\,
       (\partial_1\partial_2\phi)(A,A+v)\,dv .
$$

The fixed slot cutoffs are one near the retained supports. Each fixed mixed derivative in $a,\epsilon$ has a polynomial bound in a fixed finite negative physical Sobolev order. Indeed the derivative in $a$ leaves the phase at $v$ fixed and costs only ordinary source seminorms, bounded derivatives of $L$ and polynomial regulator losses in the smooth propagator. The same facts hold uniformly on compact profinite families in the source. Compact support in $v$ and the log-polynomial weight give an integrable majorant. These are the actual mixed graph stages and rapid relation of [126](COMBINED_PARAMETER_LIQUID_REALIZATION_126.md). Testing order is fixed in each row independently of the requested decay power.

For identifiability, the observations are precisely the physical distributions $T_g$ modulo the original rapid relation. The candidate recovered object is a source-image quotient. Positive-scale spectral representations of the same scalar $f_\mu$ are already observationally equivalent. No stronger reconstruction of the representing smooth spectral function away from the recovered jets is asserted.

## 2. The common operator domain

The domain is the image of the liquid direct sum of copies of $\underline M$, indexed by all finite words, under actual evaluation and then quotient by derivative-rapid families. One may use the complete weighted mixed graphs of 126 directly. Equivalently, take the filtered union in liquid modules of the underlined complete graphs of compactly supported smooth families with given finite Sobolev order and given integer regulator weight in each row. Quotient by the union of the corresponding graphs rapid in every row, allowing any fixed finite testing order for a row. Inclusions increasing the order and weights are injective as families. The graph seminorms are the weighted sup norms on each compact parameter interval and each row, together with usual smooth topology on positive-scale compacts. Profinite plots at a represented stage have uniform bounds via their compact images. Construction of the source image uses the liquid heart. It imposes no ambient induced topology on the pointwise image of a stage.

For a smooth weight $h_\epsilon(a,v)$ with all needed derivatives polynomially bounded on the compact joint chart, define the transformed test at fixed $a,\epsilon$ by

$$
\widetilde\phi(x_1,x_2)
 =-\rho(x_1,x_2)
 \int_0^{x_2-x_1}(x_2-x_1-u)\,
 h_\epsilon(a,u)(\partial_1\partial_2\phi)(A,A+u)\,du ,
$$

where $\rho$ is a compact cutoff identically one near the retained support and the weight may be smoothly extended with a fixed compact cutoff to the segment of integration. The compact joint bound is taken on the slightly enlarged segment, where all the indicated Wick and split weights are available. The two derivatives of $\widetilde\phi$ on the retained support give exactly $h_\epsilon(a,v)(\partial_1\partial_2\phi)(A,A+v)$. The negative sign compensates the two opposite derivatives of $x_2-x_1$. Thus $T_g(\mu)(\widetilde\phi)=T_{hg}(\mu)(\phi)$ at positive scale.

For an input testing order $q$ take a finite target testing order controlling the sup norms of $\phi$ through order $q+2$ on that compact. The primitive, the cutoff and the weight bound the input Sobolev norm of $\widetilde\phi$ by that target norm times a fixed regulator power. Differentiating in $a,\epsilon$ gives finitely many tests with the same type of estimate. If the old orders differ by derivative row, take the maximum among the finitely many rows in each output estimate. These bounds are continuous on fixed graph stages and send the actual rapid subobject into the rapid subobject. In particular they apply to a sum whose rapidness follows from cancellations among its summands. They are not estimates based on making every source representative separately small.

For each generator $h=P_\epsilon^{(j)}(L)$ or $P_\epsilon^{(j)}(v)$ this action maps the image into itself by appending a factor. At positive scale composition gives multiplication of the weights, as the displayed test identity holds on every source summand. The induced operators commute and the empty factor acts as identity. These are maps of real liquid modules, obtained by passing the continuous graph estimates to the image and quotient. This gives actual sequential composition for the prescribed operations on retained records. The fixed parameter derivative also acts on this image. It differentiates the smooth coefficient, and on each $L$ factor raises its derivative order by one and multiplies the source by $2a$. The slots are independent of $a$. The product rule is the ordinary derivative of the joint retained family and therefore preserves rapidness.

There is an actual terminal contraction of the retained slope pair. Append $P''_\epsilon(v)$ with its physical slope sign, and then test against the fixed function $\phi_0=-\rho(x_1,x_2)(x_2-x_1)^2/2$. Its two slot derivatives equal one on the retained support. This gives the scalar parametric Gaussian pairing of the last pair with all earlier factors, with the correct sign. Evaluation of a fixed smooth test is bounded on each physical graph stage, including all mixed rows, so this also descends through cancellations and agrees with appending the same factors in either order before the final test. This terminal map forgets the two slots. The present operator construction uses them when more collision operations must follow.

## 3. Four exact single-word quotients

Call a group localized if it contains a derivative of order at least two. In that case the group is a fixed regulator power times a Schwartz function of its scaled argument. Indeed every derivative of order at least two is a Gaussian times a polynomial in the normalized coordinate. $P_1$ grows linearly, $P_1'$ is bounded, and their derivatives are at most polynomial. At every fixed derivative order the entire group has Schwartz tails after scaling. For an unlocalized group, away from vanishing of its argument the group converges smoothly with rapid error to the product of its factors $|z|/2$ or $\mathrm{sgn}(z)/2$. This limiting product is nonzero there. The empty product is one.

Write $F$ for the source quotient by $f_\mu=0$ almost everywhere, $R_L$ for the actual branch-and-origin source quotient of UC204, $R_v$ for the source quotient by $\partial_v^k\mu(a,0)=0$ for every $a,k$, and $J$ for the quotient by the full jet at $(0,0)$ of UC201. By $F$ and $R_v$ we mean liquid image objects of the maps to the fixed compact $L^1$ stage and the product of ordinary smooth Banach-valued wall coefficient stages, respectively. This does not put an induced Banach or punctured-compact topology on an image. Each condition is closed on $M$. The actual word image is its indicated source quotient with the quotient structure.

| Localized groups | Quotient |
| --- | --- |
| Neither | $F$ |
| $L$ only | $R_L$ |
| $v$ only | $R_v$ |
| Both | $J$ |

For sufficiency in the first row, $f_\mu=0$ yields the exact zero word. In the second row the three-region estimate of UC204 uses only Schwartz decay in $L/\epsilon$, arbitrary ordinary flatness at the intersection and Taylor bounds at fixed punctured $v$ along either branch. The unlocalized group and its fixed derivatives cost at most polynomial regulator powers. These losses are absorbed by choosing higher Taylor order or higher Schwartz decay. In the third row Taylor at fixed $a$ gives $O(|v|^N)$ at the wall for each fixed derivative in $a$. Split at $|v|=\epsilon^\theta$ with $0<\theta<1$. The small region gives arbitrary powers by flatness with the same integrable logarithmic loss, and the large region gives arbitrary powers by Schwartz decay. For both localized groups use the two-region estimate of UC201 with its transverse separation $v$. Near the intersection the flat smooth source absorbs any fixed polynomial loss. Outside $|a|+|v|\le \epsilon^\theta$ with $0<\theta<1/2$, one of $|v|/\epsilon$ or $|a^2-v^2|/\epsilon$ supplies a large scaled separation. Each split is applied after the required differentiations. All estimates use only finitely many controlling seminorms at a time.

For necessity when neither group is localized, use the primitive construction with an arbitrary smooth compact joint weight and integrate in $a$. On each compact away from the union of the three lines the product converges smoothly to a nowhere-zero weight. Rapidness forces $f_\mu$ to vanish there as a distribution. Local integrability and the measure-zero excluded set give $f_\mu=0$ almost everywhere.

For necessity on a punctured $L$ branch, the other group is unlocalized and converges to a smooth nonzero multiplier on every fixed punctured subinterval of that branch. Normalize the concentrated group to its fixed profile $Q_L$. Each $P_1^{(j)}$ is nonzero real analytic and has no interval of zeros. Thus the finite product has constant nonzero sign on some open interval in the positive half-line. On the chosen punctured interval, use the normal variable $w=L/\epsilon$ and the smooth inverse $a=\pm\sqrt{v^2+\epsilon w}$ near the given branch. Observe with a compact test in $v$ and a nonnegative smooth bump of $w$ supported in that sign interval. Multiply by the known regulator power from the profile and from $da$. Taylor at fixed $v$ gives a triangular sequence for the normal derivatives in $L$, with a smooth nonvanishing leading multiplier for order $n$, proportional to $\int w^n Q_L(w)\theta(w)\,dw$. The Jacobian in $a$ and the other group have nonzero leading values. After the lower derivatives have vanished, the rapid pairing forces each remaining derivative to vanish for arbitrary tangent tests. Normal derivatives in $L$ and $a$ give equivalent arrays by their invertible triangular relation on the punctured branch.

At the wall $v=0$ with $a\ne0$, the $L$ group if unlocalized has a nonzero smooth limit. In coordinates $v=\epsilon y$, test with a compact smooth function in punctured $a$ and a compact bump in $y>0$ on a constant sign interval for $Q_v$. Normalize away the fixed regulator power. Write $t=\log(1/\epsilon)$. The coefficient of $\epsilon^k$ after lower derivatives vanish is the Fourier transform at $t$ of the integrated wall derivative times the smooth spectral multiplier

$$
m_k(\tau)=\int \chi(y)y^k Q_v(y)y^{i\tau}\,dy .
$$

A small support interval about any $y_0>0$ in that sign interval makes this multiplier nowhere zero on the fixed spectral support. Indeed after factoring $y_0^{i\tau}$ and the constant sign, the remaining real part is positive. Taylor remainders are $O(\epsilon^{k+1}(1+t)^m)$ on the supports, including the rapidly convergent $L$ factors. By [UC183](COMPACT_SPECTRAL_COLLISION_RECORDS_UC183.md), the rapid observation kills the coefficient as a compact frequency distribution. Varying the smooth $a$ tests shows that the smooth wall-derived row vanishes for all $a\ne0$. It vanishes at $a=0$ by continuity. This gives the third row.

Finally at the origin use $a=\sqrt{\epsilon}x$ and $v=\epsilon y$, with test bumps in the scaled variables and the calibrated physical primitive. Factoring fixed regulator powers makes the two leading normalized weights $Q_L(x^2)$ and $Q_v(y)$. Here each $Q$ is the exact product of its normalized group $P_1^{(j)}$, whether localized or not, and one for an empty group. Choose compact intervals in $x>0,y>0$ with fixed nonzero sign of the respective weights and take the $y$ interval sufficiently short near its chosen $y_0$ for the same spectral inversion. The first weight before taking leading terms is $Q_L(x^2-\epsilon y^2)$. Taylor expansion in $s=\sqrt{\epsilon}$ gives the UC201 weighted jets at $i+2j$ and lower triangular correction terms. The remainder bound in each finite truncation is the same $O(s^{N+1}(1+t)^m)$, since all normalized tests and arguments have stayed compact. The powers $x^i$ at each weight are distinct. Their Gram matrix with the constant sign removed from the interval weight is positive definite. Dual tests isolate the corresponding $x$ powers and the nonvanishing $y$ multiplier recovers each compact spectral coefficient by uniqueness. This proves necessity of the full origin jet in the second and fourth rows. No locality claim about either of the two actual slopes alone is used here.

All test primitives incur only fixed polynomial losses, including the normal scaling and the physical cutoffs. Necessity holds on every point of a profinite test. The upper bounds on compact families prove the reverse vanishing at the level of tested families. If a profinite family vanishes in the categorical quotient, it vanishes locally before quotient by the exact condensed image condition, so its pointwise representatives satisfy the necessities just proved. Thus the same kernels identify the liquid source images. The construction uses UC201's profinite lift for $J$ and UC204's branch extension for $R_L$. It makes no claim of general Borel surjectivity onto arbitrary prescribed wall data at the ends of the fixed box.

Appending a localized factor in a previously unlocalized separation gives the indicated quotient arrow. In particular the diagram has arrows $F\to R_L\to J$ and $F\to R_v\to J$, with the same composite by multiplication before evaluation. A source bump off all three walls has nonzero $F$ and zero $R_L,R_v$. With zero frequency, a bump on one punctured $L$ branch off the wall gives nonzero $R_L$ and zero $R_v,J$. A bump on the punctured wall off both $L$ branches gives nonzero $R_v$ and zero $R_L,J$. These controls show that either comparison route to $J$ can lose different information and that the equal composites are nontrivial. An origin bump with nonzero constant jet has nonzero $J$.

## 4. Wick bulk, localized remainders and cutoff change

Choose one smooth even $\psi$ equal to zero in a neighborhood of zero and equal to one outside a compact interval. Put $B(u)=\psi(u)|u|/2$ and $R=P_1-B$. Gaussian tail estimates make $R$ Schwartz with every derivative. The exact same split works in every derivative order:

$$
P_\epsilon^{(j)}(z)
  =\epsilon^{1-j}B^{(j)}(z/\epsilon)
    +\epsilon^{1-j}R^{(j)}(z/\epsilon).
$$

In order one the derivative of the cutoff is included. In orders at least two the bulk derivatives are compactly supported in the transition region. Under regulator differentiation the fixed prefactor and $u\partial_u$ give the ordinary derivatives of the split identity. The two profiles may be added as separate allowed generators in the common domain construction of Section 2, keeping the whole word. The resulting sums refer exclusively to smooth positive-regulator multipliers.

For one undifferentiated or once differentiated factor in $L$, the bulk word keeps $F$, by away-from-wall tests. The localized remainder word has kernel exactly that of $R_L$. For the upper bound use the $L$ Schwartz estimates. For the lower bound the same punctured and origin probes can choose strictly positive scaled intervals in which $\psi=0$. There $R=P_1>0$ and $R'=P_1'>0$. The moment and Gram arguments then give both branch arrays and the origin jet. Thus regular and collision data in the split arise from the same source image $F$ and its canonical map to $R_L$. These are generally dependent records, not two arbitrary independent inputs.

For a change of cutoff the difference of bulk profiles is smooth with compact normal support, so its word factors through $R_L$ for a factor in $L$, or through $R_v$ for one in $v$. On a word having both localization conditions its image factors through $J$. This follows from the sufficiency estimates in Section 3, applied to the regrouped product. The localized remainder changes by the negative of the exact same transfer. These transfers add under three cutoff choices before any finite evaluation, and their cancellation persists under every subsequent word operation by Section 2. The derivative identity $P_\epsilon''=\kappa_\epsilon$ holds on the common domain with the full smooth cutoff derivatives included. One exact cancellation control is to replace the single scaled Wick weight by the sum of the two right-hand profiles, subtract the unsplit weight, and append an arbitrary word. The resulting actual distribution is zero for every test and every positive regulator. Approximating the first-order bulk by a sign and dropping the transition derivative would violate this control.

## 5. Scope and source cut

This proves a common module for the declared fixed-chart operations on retained two-slot records, an actual comparison of the bulk with collision data and quotient maps for arbitrary finite length in those two separations. It neither assumes nor identifies the exact source kernel of a general linear combination of words with the separate kernels of its summands. The common quotient handles these sums by actual test equality modulo rapid errors. Other separations, changes mixing the retained slot with an integrated vertex, arbitrary products of record classes at overlapping collisions, and further contraction after losing the last separating slot are further obligations. No singular zero-scale counterterm product enters the proof.

Frozen dependencies: UC204 proof blob e593ae7c22e4dd6279f5a55708454c66f52428c4; UC201 proof blob ec117f0c1d8c4839229c9cb7e3c86612276a361c; UC183 proof blob c78a4d532523ff6fbb6be960960e93404021efcb; 126 proof blob 5b05c6147d237ca1d22e4dcbce9262b0f038c163. The analytic proof uses the one-sided compact-spectrum uniqueness already stated and proved in UC183. No new set-theoretic hypothesis is used.
