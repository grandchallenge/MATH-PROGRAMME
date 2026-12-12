# EXT-015 follow-on / UC319 — Fourier reconstruction from stationary quantum inputs

**Candidate theorem (ZFC).** In the joint free scalar model [UC307](JOINT_SCALAR_EXTENSION_UC307.md), allow all joint scalar coefficients and all compact stationary distributions in the physical slots. Their ordinary liquid tensor embeds faithfully before taking quantum boundaries. Its exact image is given by one spatial order on every polynomial frequency band, simultaneously for all ordinary and regulator derivatives. It is closed under the quantum operations and computes the same quantum cohomology as the joint model. The statement includes the negligible point jets proposed in [UC318](TWO_RATE_COCHAIN_ACCEPTANCE_UC318.md) and allows nonzero point jets as well.

## 1. The map and the test

Keep the real liquid heart with fixed $0<p\le1$, tensor unit $R$, the ordinary smooth parameter charts of 126, and the joint category of UC099 and UC105. Use the physical line and opens $U$ of UC310, including disconnected ones. Work with labelled slots and then take graded symmetry. Write $H$, $C$ and $E$ for the unsmoothed moderate quotient, completed histories and joint extension of UC307. Thus $E$ consists of the classes in $H$ whose ordinary parameter jets at every fixed setting belong to $C(*)$ as liquid objects. Write $H_0,C_0,E_0$ for arity zero without formal powers. Work at a fixed arity $n$, parity component and formal order, then take the split completion in weight $n+2j$ for $\hbar^j$.

For compact $K\Subset U^n$ let $F_{s,K}=H^{-s}_K(\mathbb R^n)$ with $s$ a nonnegative integer. Put

$$
 V_n(U)=\mathop{\rm colim}_{K,s}\underline{F_{s,K}},
 \qquad
 S_n(U)=\left[M\longmapsto E_0(M)\otimes_R V_n(U)\right]^\# .
$$

Here $\#$ is manifold sheafification, with the connection on the scalar factor. Stationary means independent of both the ordinary parameter and the regulator. The coefficient axis of $V_n$ is still liquid. A stationary distribution is a completed input by [UC298 §1](COMPLETED_FACTORIZED_AFFINE_HISTORY_EQUIVALENCE_UC298.md) or UC304. Multiplication defines

$$
 S_n(U)\xrightarrow{\ \nu\ } E_n(U),
 \qquad
 S_n(U)\longrightarrow E_0\otimes_{C_0} C_n(U)
      \xrightarrow{\ \mu_n\ } E_n(U).
 \tag{UC319.1}
$$

The composite on the right factors the first, using constant pullback and balancing. The middle tensor allows the physical input itself to vary. All tensors here are ordinary liquid tensors.

**Test.** Work locally on a compact parameter box inside a larger chart, with common compact physical support and continuous represented rows on a compact coefficient test. Use extremally disconnected covers when lifting. Let $u$ be any such representative of a class of $E_n$. Set $D=\epsilon\partial_\epsilon$ and let $P_b$ project to $|\xi|\le b$ after extension by zero. Require a single $s$ such that for every multi-index $\alpha$ and integer $k\ge0$ there exists $A_{\alpha k}\ge0$ with

$$
 \sup_a\|P_{\epsilon^{-L}}\partial_a^\alpha D^k u_{a,\epsilon}\|_{H^{-s}}
 \le C_{\alpha k L}\epsilon^{-A_{\alpha k}}
 \qquad(L=1,2,\ldots).
 \tag{UC319.2}
$$

Include the coefficient supremum. Only the constant may change with $L$. The projection is applied **after** differentiation. In [UC304.1](POLYNOMIAL_BAND_HISTORY_CRITERION_UC304.md) the order could vary with ordinary depth and the exponent was uniform over regulator depth. Here we allow the exponent to vary with both depths and require one order throughout.

Then $\nu$ is monic, and its image consists exactly of those joint classes passing (UC319.2) locally on the stated covers. In fact the test on $H_n$ alone detects existence of one representative with

$$
 \sup_a\|\partial_a^\alpha D^k v_{a,\epsilon}\|_{H^{-s}}
 \le C_{\alpha k}\epsilon^{-A'_{\alpha k}}
 \qquad(\text{all }\alpha,k)
 \tag{UC319.3}
$$

for one order, allowing slack. To use it for $S_n$ we require membership in $E_n$ as well. At arity zero use $V_0=R$, the identity projection and $S_0=E_0$. On the empty open the positive arities vanish.

## 2. One correction for the whole graph

The rapid denominator is that of UC234. A mixed row of a rapid error has one finite weak order $b$ for every decay power. Its band in (UC319.2) costs at most a constant times $\epsilon^{-L(b-s)_+}$ at each fixed $L$. Thus the criterion is invariant under the full relation, even if the supplied representative loses any proposed common order. Equation (UC319.3) implies (UC319.2).

Conversely use the translates $\theta_m$ of UC304 §3 partitioning $t=\log_2(1/\epsilon)$ on $|t-m|<1$, and a cutoff $\chi$ supported in $U^n$ equal to one near $K$. Use an upper regulator cutoff as there. On successive blocks of integers $m$, take slowly increasing $L_m=j\to\infty$ and put

$$
 v=\chi\sum_m\theta_m P_{2^{m L_m}}u.
$$

For $|\alpha|,k\le j$ use the bounds at $L=2j$, starting each block so late that their finitely many constants are at most $2^{m-1}$ throughout it. The fixed band on a window lies in that test band for $m\ge2$. Finite overlap and bounded derivatives of the translates give (UC319.3) with loss $1+\max_{i\le k}A_{\alpha i}$ near zero. The finite early windows for a given row have continuous finite-band bounds. These fixed projections also give compatible continuous derivatives in the indicated Sobolev space on positive regulator compacts.

In each residual row take one order $b$ and loss $B$ for its finite list of input jets. For small regulator the omitted tails in order $b+1$ cost at most $C2^{-mL_m}\epsilon^{-B}$ on each active window, including the cutoff by boundedness in this norm. Since $2^{-mL_m}\le\epsilon^{L_m/2}$ there for large $m$, this is rapid in that one order for the row. An extra power of slack gives weighted graph continuity by uniform tails and continuity on positive compacts, for the corrected and rapid plots. This proves the equivalence in $H_n$ with one change for all jets.

We will also use the following fact. If a representative satisfying (UC319.3) in order $s$ is rapid in the original relation, it is rapid in **order $s+1$ for all rows**. For each row interpolate its moderate $H^{-s}$ norm with its rapid $H^{-b}$ norm, using a positive fraction of the latter to reach $H^{-(s+1)}$ if $b>s+1$. For $b\le s+1$ use inclusion. The interpolation inequality follows by Hölder in Fourier space. Any prescribed power follows by increasing the decay request in order $b$. This works on actual differences of plots with the same bounds and gives continuous rapid stages.

## 3. Recovering the point estimates without simultaneous point lifts

The key step is that for $[v]\in E_n$ with (UC319.3) the same actual $v$ satisfies, at **each** fixed $a,\alpha$,

$$
 \|\partial_a^\alpha D^k v_{a,\epsilon}\|_{H^{-d}}
 \le C_{a,\alpha,k}\epsilon^{-B_{a,\alpha}}\quad(k\ge0),
 \qquad d=s+n+3 .
 \tag{UC319.4}
$$

The order is common even as $a,\alpha$ change. There is no uniformity in $a,\alpha$ of the exponent here. With zero point jets one can instead apply the rapid interpolation of §2 at that point. For general point jets the following argument supplies the missing uniformity in $k$.

Fix $a,\alpha$, write $z=\partial_a^\alpha v_a$ and use a completed point representative $w$ of its class. On a projective coefficient test we may make this lift for this one jet by 126 §§5–7 and UC099 §1. By UC301.2 there are $t_0,B$ working for all logarithmic regulator derivatives of $w$ in compact test order $t_0$. Write $\rho=1+|\xi|$. Pair with a cutoff times the Fourier character on the joint compact. For each $N,L$,

$$
 |D^N\widehat z_\epsilon(\xi)|\le C_{N,L}\epsilon^{-B}\rho^{t_0}
 \qquad(|\xi|\le\epsilon^{-L}).
$$

Indeed $D^N(z-w)$ is rapid against that band by its fixed weak order for this $N$. Enlarge $B$ to be nonnegative. On the complement use (UC319.3) giving $C_N\epsilon^{-A'_{\alpha N}}\rho^s$. Taking $L>A'_{\alpha N}$ separately for each $N$ gives a global bound with one order $t=\max(t_0,s+1)$ and one exponent $B$ for every $N$.

Now at each frequency put $f(y)=\widehat z_{\exp(-y)}(\xi)$. Its zeroth derivative has order $s$ and exponent $A'_{\alpha 0}$. For $k\ge1$ and $N>k$, interpolation of the values at $N$ distinct equally spaced nodes in $[y,y+h]$ gives

$$
 |f^{(k)}(y)|\le C_{k,N}\left(
 h^{-k}\sup |f|+h^{N-k}\sup |f^{(N)}|\right).
$$

Indeed take the Taylor polynomial of degree $N-1$ in the rescaled variable on $[0,1]$, invert the fixed Vandermonde matrix and bound the integral remainders. Use $h=\rho^{-1/k}$ and choose $N$ with $(N-k)/k\ge t-s-1$. Regulator values on this interval are comparable within a factor of $e$. Both terms are bounded by $C_k\epsilon^{-\max(B,A'_{\alpha 0})}\rho^{s+1}$. Since $f^{(k)}$ corresponds to $(-D)^k$, integration with weight $\langle\xi\rangle^{-2d}$ after squaring proves (UC319.4). The estimates use a compact coefficient supremum. No common choice of $w$ across settings was made.

## 4. A liquid tensor identity from spatial Fourier series

Here and below use complete graph stages with the continuous seminorm estimates of 096, 099 and UC234. Continuous bilinear maps on those stages induce liquid maps by the tensor adjunction. We use neither flatness of a Sobolev stage nor density of finite sums in an arbitrary liquid tensor.

For any $F=F_{d,K}$ there are $G=F_{m,K'}$ on a larger compact in $U^n$ and a liquid tensor

$$
 \omega:R\longrightarrow \underline{F^*}\otimes_R\underline G
$$

such that contracting the first factor with $\underline F$ gives the inclusion $\underline F\to\underline G$. Use the Banach dual $F^*$. Place $K$ inside a large product torus and cut the Fourier characters back by a compact smooth function supported inside the box and in $U^n$, equal to one near $K$. Write the resulting real expansion of the inclusion as $\sum_\ell c_\ell(-)b_\ell$. Pair conjugate terms, taking a bounded number of real terms per lattice point. With $\rho_\ell=1+|\ell|$ the bounds are

$$
 \|c_\ell\|_{F^*}\le C\rho_\ell^d,\qquad
 \|b_\ell\|_{H^{-m}}\le C_m\rho_\ell^{-m}.
$$

The first follows by cutting off the test on $K$. The second follows by translating the rapidly decreasing transform of the spatial cutoff, as in UC298.2. The indexing includes frequency zero. For disconnected opens the cutoff may have disconnected support.

Choose $0<q<p$, an integer $b$ with $bq>n$, and $m>d+1+b+n$. On the one-point compactification of the countable index set, take the continuous plots

$$
 \rho_\ell^{-d-1}c_\ell,\qquad
 \rho_\ell^{d+1+b}b_\ell
$$

with value zero at infinity. Use the free liquid extension of their pointwise tensor on the atomic measure with weights $\rho_\ell^{-b}$. The clopen quotients have bounded sums of powers of exponent $q$ because the individual weights do. This defines $\omega$ by 091 §2 and UC313 §5. In the Banach space of bounded operators $F\to G$ its image under the rank-one map is the absolutely convergent sum $\sum_\ell c_\ell(-)b_\ell$, by finite clopen approximation. Fourier inversion on distributions identifies the sum with the inclusion. Operator evaluation therefore proves the tensor identity as a morphism, including after tensoring with any liquid object. No projectivity of the index space is used.

## 5. Existence and uniqueness in the stationary tensor

We spell out the use of the graph before taking the quotient. For compact $K$ write $F=F_{d,K}$. A fixed-order graph with values in $F$ uses continuous mixed rows in $F$ with one polynomial loss per row as in (UC319.3). Denote the union of these moderate graph stages by $\mathcal G(F)$ on a compact chart, working locally on interiors. Write $\mathcal G(\mathbb R)$ for the scalar version. Pointwise pairing and scalar multiplication give liquid maps

$$
 \underline{F^*}\otimes_R\mathcal G(F)\to\mathcal G(\mathbb R),
 \qquad
 \mathcal G(\mathbb R)\otimes_R\underline F\to\mathcal G(F).
$$

There is also an action by bounded maps $F\to G$ into $\mathcal G(G)$. The respective operator norms multiply each weighted row estimate. On these graphs contracting by $\omega$ through the first two maps is exactly the change of stage $F\to G$ from §4. Indeed the trilinear action factors through the rank-one operator map by the bilinear and internal Hom adjunctions, and its value there was just computed. This argument evaluates an actual liquid tensor and does not exchange a rapid quotient with an infinite sum.

**Forward construction.** Test on a compact extremally disconnected coefficient set $T$ with free object $P_T$. Start with the representative $v$ of §§2–3 on a parameter patch $M$ and let $K$ now contain its support. Pairing gives

$$
 P_T\otimes_R\underline{F^*}\longrightarrow H_0(M)
$$

for $d$ as in (UC319.4). This map lands in $E_0(M)$. For each fixed ordinary jet at each point the prequotient pairing factors through a scalar stage having one exponent for every logarithmic regulator derivative, by (UC319.4). For clarity, the coefficient plot of this jet is continuous in the graph with exponent increased by one. This follows by uniform tails at each fixed derivative and ordinary graph continuity on positive compacts. The dual pairing there is continuous with the same loss. That scalar stage maps into $C_0(*)$ by the arity-zero case of UC304 §§4–5. Thus the point condition holds on the entire tensor by factorization through stages. Apply the kernel intersection UC307.4.

Insert $\omega$ and contract this map against its dual factor. The resulting map from $P_T$ to $E_0(M)\otimes_R\underline G$ gives the required lift. By the graph identity its image is $[v]$. In the zero-point-jet case the entire paired coefficient family at each fixed setting and jet is rapid, including after normalized frequency testing. It can still be a nonzero joint class.

**Necessity.** Locally a section of $S_n$ on $T$ comes from $E_0(M)\otimes_R\underline{F_{s,K}}$ for some $s,K$ by compactness and sheafification. After mapping the scalar factor into $H_0$, lift the resulting tensor locally through the moderate scalar graph tensored with this same stage. Indeed the scalar quotient is locally an epimorphism, tensor is right exact, and we test by compact projectives. More explicitly, on underlying liquid stalks the scalar quotient is a cokernel and tensor commutes with the filtered neighborhood colimit. A lifted germ on $T$ is represented on a smaller chart by compactness, with one scalar stage there. This uses UC099 §1 and UC105 §2. Multiplication in the graph now gives (UC319.3) in order $s$ and represents the image of the original section. It also proves necessity for sections requiring the full liquid tensor.

**No hidden kernel.** Suppose this last image is zero. Use the lift just made, with physical stage $F_{s,K}$ and graph output $u$. On a smaller patch $u$ is rapid in the original sense by 126 §§5–7. Section 2 makes it rapid in the fixed space $F=F_{s+1,K}$ in all rows. Increase the physical stage of the original tensor to $\underline F$ and contract it with $\underline{F^*}$. This gives a map

$$
 P_T\otimes_R\underline{F^*}\longrightarrow E_0(M).
$$

Its composite into $H_0(M)$ is zero. Indeed this composite can be computed from the lifted scalar graph tensor by pairing $u$ with $\underline{F^*}$, by associativity of the continuous stage actions. The whole pairing factors through the scalar rapid graph by the fixed-order result. The scalar inclusion is monic, so the contraction into $E_0(M)$ already vanishes. Insert $\omega$ for this $F$. By §4 the original tensor maps to zero in $E_0(M)\otimes_R\underline G$, and hence is zero locally in $S_n$. We never needed tensor to preserve the scalar inclusion.

Projective tests detect the monomorphism. The lifts therefore agree on overlaps and descend, also from extremally disconnected covers to general profinite tests. This proves independence of all choices, including the original rapid correction and the torus. Uniqueness here concerns the tensor class in $S_n$. It assigns no unique series or earlier history. The inverse onto the image is a liquid map and commutes with parameter pullback, the connection and physical inclusions by the natural monomorphism.

## 6. Quantum composition and sharpness

The image is a differential quantum subalgebra. Indeed the actual operations on $E$ of UC307 preserve the common-order representatives. Independent exterior products add the two fixed orders by the tensor Sobolev estimate. A spatial derivative increases the order by at most one. Compact projection deleting slots pairs against fixed cutoffs equal to one over the projected-away support, with a bounded transpose in each fixed testing order. The smooth pair factors are the Gaussian $\kappa_\epsilon$ and $P_\epsilon=(|\cdot|/2)*\kappa_\epsilon$ of 111. Each fixed $D$ derivative has polynomial cost in any fixed finite spatial norm on compact sets. For the Gaussian this follows by scaling. For the propagator one may differentiate the Gaussian under convolution, using its finite absolute moments and those of its derivatives. Thus edge multiplication in $H^{-s}$ uses only its spatial derivatives through $s$ by transposition and Leibniz. The exponent may depend on the mixed request, while the physical order stays fixed. These are continuous stage estimates valid also for the whole tensor of two graph stages. They preserve original rapid changes by using the finite order of the relevant error row. Section 5 and right exactness give the restrictions as liquid operations.

Consequently all finite Wick operations, $Q=d+\hbar\Delta$ in the differential notation of 111, both signs of Wick transport, and the separated products restrict with their original identities. The signed slot projectors split by averaging. Products have only finitely many terms at a fixed total weight. The construction uses independent slots even on overlapping opens. It makes no product of overlapping singular counterterms.

The inclusion $S(U)\to E(U)$ is a quasi-isomorphism at each weight. In the free coordinates of UC310 §2 the affine moment projections, bump reinsertions and corrected compact primitives there act on $S$ by bounded maps of stationary stages with fixed finite losses. Only finitely many components meet each compact projection. The same telescoping homotopy, averaged over permutations, retracts both complexes onto the identical affine moment complex over $E_0$. It commutes with the inclusion by the actual formulas. Conjugate back by Wick transport and use split completion. This is an objectwise comparison by a natural inclusion, with no natural choice of bumps required.

**Controls.**

* In UC316.2 take $h_m=1+\nu_2(m)$ as in UC316 §4, so every height recurs. With $g=l=1$ the mixed losses can depend on both orders and no spatial order increase is needed, since the cut-off cosine is bounded in $L^2$. Thus a nonzero joint entry invisible at every fixed setting lies in $S$. More generally both vanishing ratios in UC316 give (UC319.3) in order one on the recurrent subsum by UC313.5 and UC316 §5. The two exclusions there remain exclusions by (UC319.1).
* The moving point $a\mapsto\delta_a$ on an interior parameter interval is completed by UC304. At depth $r$ its first $r$ derivatives have a common finite order and its positive logarithmic derivatives vanish. But it fails (UC319.2) for any proposed $s$. At derivative $i>s$ the Fourier modulus is proportional to $|\xi|^i$. On the outer half of a band of radius $\epsilon^{-L}$ the norm grows at least as a constant times $\epsilon^{-L(i-s+1/2)}$. Choose $L$ after the proposed loss. Thus the stationary image is strictly smaller than the full scalar image already in the even one-slot case. UC313 separates that full image from $E$.
* Equalities of outputs are taken before forgetting any intermediate entry by a quantum boundary. In particular the retraction above cannot justify replacing a moving point by a stationary tensor during a cochain calculation.

The theorem gives an exact stationary presentation and an inverse on its image. The full $\mu_n$ image with moving completed inputs, a presentation covering all joint intermediate entries, general scalar finite readout and the unconditional original support comparison remain separate.

## Frozen inputs

Protected parent 745550a9651520b37b0a3c5d4148b62322f253ba. These Git blobs bind the mathematical inputs.

| Source | Blob |
| --- | --- |
| 091 | c517fe1ae46bcaa9f4a3fc0e64381ae8096bfe27 |
| 096 | ee15ed47d90123bdd958dcb4a93cd51b428c1702 |
| 099 | bcdd5328c52361403b54c24c662c336bff4ce7ae |
| 105 | a8ce66ff0edec33e2aff299550fca2089d671033 |
| 108 | 587c15fd6e24f6e6b14de574ff878221cdbd5cb6 |
| 111 | b7b1e5f970904d6e7de065a4fedd382e212a3022 |
| 117 | e95b1155ebb2018a80d2dc559560730fd7ea6594 |
| 123 | c5195a38414e3b45dbf75bb89b0db055ce01a5a2 |
| 126 | 5b05c6147d237ca1d22e4dcbce9262b0f038c163 |
| 138 | de621fb8f1ddd384c2ed0fce5f542068517e69cd |
| UC099 | 8124c1c3d7283c8642536415b8b0064de49781e7 |
| UC105 | 61968c2deae30f0f9d7a9b382b4cfa3c098bfe1c |
| UC228 | bc5ea5fdc7fefcf52d72970fa43d50e67e2c2b18 |
| UC234 | d52ff527b010903fa7af2f2ee1f252629f7fd6c5 |
| UC285 | d5da4345bae3832f9beb6f17ad002e987e1b5431 |
| UC294 | 2e38377cbee82e756c39cbfe759c433358f9b6dd |
| UC298 | 49cb74daf5962307a5885eeab53bcd5e1364fedb |
| UC301 | 07d28716bbab4d81e205bbe0ab22d8345f54bbad |
| UC304 | db1d2f71ced7d928ed92b57c197a5152f498769c |
| UC307 | 251691e28df25f728aae17e5216985af94c31af2 |
| UC310 | b7439adce0151c99fe808dd8930afd52e420e9be |
| UC313 | cf380ec648fc86a668f20d864fe40c0aa7c4e184 |
| UC316 | 2abaa3a9c3c60d4d380412626d5748f3f9a358f7 |
| UC318 | 3eda2e64798db0d388b649185e3b026f9d6db978 |
