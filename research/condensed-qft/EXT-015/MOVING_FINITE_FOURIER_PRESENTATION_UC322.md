# EXT-015 follow-on / UC322 — finite Fourier lists for the full joint quantum model

**Candidate theorem.** Every joint intermediate entry of [UC307](JOINT_SCALAR_EXTENSION_UC307.md) can be represented by a finite list of scalar wave readings at each positive width, with a single predetermined growth rule for the list. There is a test for admissibility and equality on the arrays, including the fixed-setting condition. One can use these lists after every step of a finite quantum calculation. This works for the full unsmoothed joint error rule. Even on completed inputs the resolution threshold below is sharp.

The numbers in a list are actual regulator-dependent representatives. The error test concerns the **whole array**. Taking the scalar quotient separately in each position can erase a nonzero input. The finite list at one width does not determine the lists at other widths.

## 1. Data and scope

Work in ZFC with the same real liquid exponent $0<p\le1$, ordinary parameter charts, compact coefficient plots and physical line as [UC319](FOURIER_RECONSTRUCTION_JOINT_COCHAINS_UC319.md). Use its notation $H,C,E$ and $D=\epsilon\partial_\epsilon$. Thus $H$ is the compact moderate graph modulo uniform rapid errors, $C$ its completed-history subobject, and $E$ its joint subobject testing every ordinary jet at every fixed setting against $C(*)$ in the liquid heart. We keep the original quantum operations, including both edges of 111. Use labelled slots at fixed arity $n$ and parity before graded averaging. There is no assumption of one physical order across jets.

Fix an open $U$ and a compact physical patch in $U^n$. Enclose it in the interior of a product cube $Q$ of side $2\pi c$ in $\mathbb R^n$, $c>0$, and choose a smooth compact cutoff $\chi$ in $U^n\cap{\rm int}(Q)$ equal to one on a neighborhood of the patch. Patches, cubes and cutoffs may be enlarged. Functions used as cutoffs are extended by zero. Use periodic characters $e_\ell(x)=\exp(i\ell\cdot x/c)$ and coefficients

$$
 c_\ell(u)=|Q|^{-1}\langle u,\overline{e_\ell}\rangle,
 \qquad \rho_\ell=1+|\ell|_\infty,\quad\ell\in\mathbb Z^n .
$$

The physical test has a compact cutoff equal to one near the support. Complex notation means real sine and cosine pairs, with conjugate symmetry. At arity zero use the single scalar, with no spatial cutoffs or frequency truncation.

**Resolution.** Take a smooth nonnegative partition $\sum_m\theta(t-m)=1$ on the real line supported per translate in $|t-m|<3/4$. For example normalize translates of a bump supported there and positive on $[-1/2,1/2]$. Only the central translate contributes for $|t-m|<1/4$. Write $t=\log_2(1/\epsilon)$. For all sufficiently large integers $m$ choose finite integers $R_m\ge1$. Put

$$
 \lambda_\ell(\epsilon)=\sum_m\theta(t-m){\bf1}_{\rho_\ell\le R_m}.
 \qquad
 \frac{\log_2 R_m}{m}\longrightarrow+\infty .
 \tag{UC322.1}
$$

The limit is the condition on the schedule. It allows $R_m=2^{m^2}$. All calculations are near zero, with an upper cutoff as in UC234. The active set consists of the union of the boxes $\rho_\ell\le R_m$ for $|t-m|\le3/4$. It is finite and locally bounded on positive width compacts. Every derivative $D^k\lambda_\ell$ is bounded independently of $\ell,m$ for fixed $k$. No moving discontinuity is differentiated.

## 2. The array rule

An array $z=(z_\ell)$ consists of smooth scalar rows, zero outside the active set, with all mixed jets extended across changes of the list. Coordinate derivatives in the ordinary parameters are denoted by $\partial^\alpha$. Include a supremum over the compact parameter patch and coefficient test unless a parameter is fixed. Use the following tests.

**Moderation.** At each mixed row there are finite nonnegative integers $s,A$ with

$$
|\partial^\alpha D^k z_\ell|\le C\epsilon^{-A}\rho_\ell^s .
\tag{UC322.2}
$$

A rapid array satisfies in each row a bound $C_N\epsilon^N\rho_\ell^s$ for every $N$, with one $s$ for that row. Use the same definitions on full lattices when comparing arrays with different bandwidths. Take the quotient by this rapid relation.

**Localization.** Write $M_\chi z$ for the sequence $\sum_j c_{\ell-j}(\chi) z_j$. Require $z-M_\chi z$ rapid on the full lattice. The sum over $j$ is finite at each width. Section 3 reduces the test to the active list.

**Fixed settings.** For each ordinary parameter $a$ and multi-index $\alpha$ require finite $s,B$ such that for all integers $k\ge0,L\ge1$,

$$
|(\partial^\alpha D^k z_\ell)(a,\epsilon)|
    \le C_{a,\alpha,k,L}\epsilon^{-B}\rho_\ell^s
    \quad(\rho_\ell\le\epsilon^{-L}).
\tag{UC322.3}
$$

Include the whole coefficient plot at that setting. No joint uniformity of $s,B$ in $a,\alpha$ is required here.

For moderation and rapidness use continuous graph witnesses in the weighted sup seminorms of these estimates with fixed indices of orders and losses, as in 126 and UC234. These are complete stages. A Cauchy limit has the required derivatives by uniform convergence in each coordinate on parameter and positive regulator compacts, and preserves the support and reality conditions. The weighted bounds pass to the limit. One may use a countable compact exhaustion of a chart. Take the filtered unions, actual quotient and local sheafification, testing by compact projectives as in UC099 §1. At fixed settings we will identify the condition directly with a kernel intersection. We do not assume projectivity of all compact profinite sets.

Rapid changes preserve localization because convolution with the rapidly decreasing coefficients of $\chi$ preserves polynomial frequency bounds, using $\rho_j\le\rho_\ell\rho_{\ell-j}$. They preserve (UC322.3) since every polynomial cost on a fixed band can be absorbed by the arbitrary decay. Equation (UC322.3) in particular implies that each individual mode, tested alone, belongs to $E_0$ by the scalar case of UC304. This individual conclusion is weaker than the array rule.

## 3. The two inverses

Define analysis and synthesis by

$$
 (Au)_\ell=\lambda_\ell c_\ell(u),
 \qquad
 Jz=\chi\sum_\ell z_\ell e_\ell .
 \tag{UC322.4}
$$

First work in the moderate and rapid graphs. On a compact stage a row in order $H^{-b}$ gives Fourier coefficients of growth at most $\rho_\ell^b$ by testing with cutoff characters. Conversely a sequence of growth at most $\rho_\ell^s$ gives, after smooth compact multiplication, a bounded map into $H^{-d}$ for $d>s+n+1$. Indeed $\|\chi e_\ell\|_{H^{-d}}\le C_d\rho_\ell^{-d}$ by UC298.2 and the series is absolutely summable there. These estimates on mixed rows with finite Leibniz sums preserve polynomial losses and arbitrary decay with one order per row. They are continuous estimates of graph stages, including for plots. For $J$ use local finiteness in the regulator. For the full uncut Fourier series of compact distributions, distributional inversion followed by the cutoff holds by UC298 §1.

A useful stronger fact is that **discarding the complement of the mask changes any moderate sequence by a rapid sequence** in the full lattice graph. Indeed $1-\lambda_\ell$ and its derivatives vanish unless some active window has $\rho_\ell>R_m$, for small width. At each mixed row take common $s,A$ for the finitely many contributing rows. Increasing the frequency order to $s+1$ gives a bound $C\epsilon^{-A}\max_{|t-m|\le3/4}R_m^{-1}$ in that weighted sup norm, hence every decay power by (UC322.1). This also proves rapid graph continuity, by uniform tails and positive compact continuity, or directly by the bounded seminorm estimates.

It follows that $JAu=\chi u$ modulo the original rapid relation. For $u$ on the chosen patch this is $u$. The Fourier coefficients of $\chi u$ equal $M_\chi c(u)$ by smooth Fourier convergence. Hence $Au$ passes localization when $\chi u=u$. Conversely $AJz=\lambda M_\chi z$ agrees with a localized $z$ modulo array rapidness. In particular the synthesis of a localized array is unchanged modulo rapid errors by another multiplication by $\chi$. These identities do not require a smooth idempotent cutoff.

The localization test is the kernel of $1-M_\chi$ from the active-array quotient to the full-lattice quotient. The latter has the same sup graph definition with no active restriction. Convolution by the fixed rapidly decreasing sequence is continuous there in each chosen row order by the weighted sum estimate. Thus the test makes sense as a liquid subobject. In particular one need only examine the finite residual $z-\lambda M_\chi z$ at each width, retaining its dependence on that width. The equivalence follows by applying the rapid complement estimate to $M_\chi z$.

For precision, within this cube the localization kernel corresponds to compact classes supported inside the cube and fixed by $\chi$ modulo rapid errors. For such a class use a representative supported inside the cube and use $\chi u=u$ in the quotient in the same argument. If equality is witnessed on larger supports, the difference of two representatives inside this cube already has its given compact support and the same full-space rapid estimates. Every compact input admits a patch on which $\chi u=u$ exactly. Moving to a larger chart with cutoff one near the previous cutoff support uses the matrix $A'J$. Two successive changes agree with the direct one in the quotient by $J'A'J=J$ there. Any two compact choices have a common enlargement, also for disconnected opens. This defines identification on the directed system, with no boundary periodicity imposed on the physical problem.

## 4. Testing the joint point constraint

Suppose $u$ represents a joint class. Fix $a,\alpha$ on a projective coefficient test. Lift its point jet to a completed point representative, using one lift for just this jet. By UC301.2 its $D$ derivatives in every order have a common physical testing order and a common growth exponent. Compact cutoff character testing gives (UC322.3) before masking for that lift. The difference from the supplied jet is rapid on every fixed polynomial band, since character tests have only polynomial cost there for each fixed mixed row. Use a common test cutoff over both supports, whether or not the point lift has the same support. The bounded mask derivatives and Leibniz give (UC322.3) for $Au$.

Conversely fix such a jet of an array passing (UC322.3). We prove the continuous band criterion UC304.1 for the corresponding jet of $Jz$ at the parameter point. For a target band $|\xi|\le\epsilon^{-L}$ use (UC322.3) at $L+1$ for $\rho_\ell\le\epsilon^{-(L+1)}$. Testing this part in $H^{-d}$ for $d>s+n+1$ by the absolutely convergent estimate in §3 gives growth at most $\epsilon^{-B}$ with $d,B$ independent of $k,L$.

For the other indices, for sufficiently small $\epsilon$ one has $|\xi-\ell/c|\ge c'\rho_\ell$ in the target band for some $c'>0$. The translated Fourier transform of $\chi$ is therefore bounded there by $C_N\rho_\ell^{-N}$ for any $N$. For this mixed row take its moderation orders $b,A$. The high part in the target band has $L^2$ norm at most

$$
 C_N\epsilon^{-Ln/2-A}
 \sum_{\rho_\ell>\epsilon^{-(L+1)}}\rho_\ell^{b-N}
 \le C'_N \epsilon^{-Ln/2-A+(L+1)(N-b-n)}
 \qquad(N>b+n).
$$

Choose $N$ after $k,L$ to make the contribution bounded. This proves UC304.1 at the point with one exponent and order for all $k,L$. Thus the jet lies in the completed point object, even if its witness differs from those of all other jets.

These two implications identify the localized array condition in §2 with the inverse image under $J$ of the kernel intersection UC307.4. All graph maps in §3 are liquid by continuity on complete stages and passage through the actual rapid quotient. The equivalence at projective coefficient tests therefore identifies the subobjects and descends to arbitrary coefficient tests, with the estimates checked locally on represented covers. No intersection has been exchanged with a tensor or an image. Pullback and ordinary differentiation commute with the character tests, fixed cutoffs and masks. Both preserve the conditions by the chain rule. The point condition on its own permits a different pair of orders for every individual jet. This proves a joint liquid presentation in each arity with its flat parameter connection.

## 5. Calculating inside the lists

Here are explicit matrix rules. Work on input cubes with their chosen cutoffs and choose an output cube with cutoff one on a neighborhood of the actual compact output support of the syntheses. Let $L$ be a unary operation on representatives and $T$ a binary one from the following list. Write $b_i=\chi e_i$ and $\tilde b_j=\tilde\chi\tilde e_j$ on the two input cubes. With primes for output conventions the rows are

$$
 (L_{\rm list} z)_\ell=\lambda'_\ell\sum_i c'_\ell(Lb_i) z_i,
 \qquad
 (T_{\rm list}(z,w))_\ell=
 \lambda'_\ell\sum_{i,j}c'_\ell(T(b_i,\tilde b_j))z_iw_j .
 \tag{UC322.5}
$$

Use labelled permutations with Koszul signs, independent exterior product, spatial cutoff and extension, and the free differential applying the signed second derivative in an odd slot. In particular it differentiates the cutoff as well as the wave. For a pair of slots $r,s$ take the Gaussian or Wick contraction with the conventions of 111. With $\widehat{rs}$ denoting the remaining slots, the unary matrix before signs and the output mask is

$$
 \frac1{|Q'|}\int
   b_i(x) K_\epsilon(x_r-x_s)
   \overline{e'_\ell(x_{\widehat{rs}})}\,dx ,
 \qquad
 K_\epsilon=\kappa_\epsilon
 \quad\text{or}\quad
 K_\epsilon=P_\epsilon .
$$

For the scalar target omit the character and volume factor. Use the Gaussian on the prescribed even–odd pairs and Wick propagator on even pairs. These formulas use finite sums at each width and the indicated smooth compact integrals. They do not give finite-cost exact integration for arbitrary supplied functions.

By ordinary finite expansion at each positive width the displayed outputs are exactly $A'LJz$ and $A'T(Jz,Jw)$ on representatives. The entire output, including derivatives when windows change, has the required estimates by §§3–4 and UC307 §4. In detail, in any mixed row the independent tensor estimate adds finite weak physical orders. Transposing a fixed derivative, a smooth pair factor and compact projection costs a finite test order and polynomial regulator loss there. One rapid input difference absorbs the loss in that fixed order for every power. The ordinary point jet condition follows from the Leibniz sum on the point subobjects. These estimates apply to the whole sums before any new analysis. Counting the number of active terms and treating each one as a worst case would lose this control.

Consequently inserting a new analysis and synthesis between any two operations preserves the result modulo the **original** relation. Induction proves this for arbitrary finite expressions, including changing the boxes in mid-calculation. It yields all Wick products and separated compositions, the relations $[B,d]=\Delta$ and $Q^2=0$ for $Q=d+\hbar\Delta$ with the conventions of 111, the unit and graded symmetry by transport along the isomorphism. There is no assertion of exact identities on unquotiented truncated arrays. No multiplication of overlapping singular counterterms is introduced. Compact subsets meet only finitely many component intervals in each coordinate. At weight $n+2j$ with formal factor $\hbar^j$ only finitely many arities and contractions contribute. The maps thus give the split completed algebra diagram as well, including the gluing comparisons of UC310 by natural isomorphism. This gives no uniform size bound across all weights.

## 6. Exact resolution threshold

Suppose the limit in (UC322.1) fails. There are a finite integer $L$ and infinitely many large $m$ with $R_m\le 2^{mL}$. Restrict to this set $I$. Work in one even slot on a fixed interval and torus box. Choose a nonzero real compact smooth $\sigma$ inside the plateau of $\chi$, a smooth bump $\beta$ supported in $(-1/8,1/8)$ with $\beta(0)=1$, and set $h=L+2$, taking $L\ge1$. Put

$$
 u_\epsilon(x)=\sigma(x)\sum_{m\in I}
     \beta(t-m)\cos(2^{mh} x/c).
 \tag{UC322.6}
$$

There is no ordinary parameter dependence. At most one term contributes and every normalized regulator derivative is bounded in $L^2$ by a constant depending on its order. Thus $u$ is completed by UC304, and also belongs to the stationary image of UC319. On the central widths $\epsilon=2^{-m}$ the pairing with $\sigma(x)\cos(2^{mh}x/c)$ tends to $\tfrac12\int\sigma^2>0$ by integration by parts. The test costs only $O(2^{mh b})$ in any fixed order $b$. A rapid error cannot have this pairing on the subsequence. The class survives.

On each pulse the only contributing mask translate is the central one. All measured frequencies are separated from the two carriers by at least a constant times $2^{mh}$ for large $m$. The transform of $\sigma$ gives every power of decay there, uniformly through each fixed number of $D$ derivatives. Off the pulse support there is nothing to record. Hence $Au$ is a rapid array even with frequency order zero. This defeats injectivity on that cube and interval. It also shows why each fixed frequency taken by itself is insufficient even with a successful schedule. Every fixed-mode reading of (UC322.6) is rapid, whereas a schedule satisfying (UC322.1) retains the nonzero whole array by §3.

Thus (UC322.1) is necessary and sufficient for universal recovery by these masks with their stated plateaus. In particular no fixed polynomial schedule works. This is a threshold for this observation design, without a lower bound for all possible ways of encoding the input.

**Other controls and limits.** The moving point has coefficients $|Q|^{-1}\lambda_\ell\exp(-i\ell a/c)$ on its patch. Each ordinary derivative costs another frequency power, permitted by (UC322.2) and the separate jet tests. The returning nonzero input of UC313 outside the full scalar image survives by the inverse identity of §3, including its zero point jets. Its list cannot be interpreted as an element of the underived scalar extension by taking a different representative. These controls separate the presentation here from a single stationary tensor or a moving completed history with scalar coefficients. The classification of that full scalar image, general finite scalar evaluation as $\epsilon$ tends to zero and unconditional original R3 remain separate questions.

## Frozen inputs

Protected parent fa98400534d6a1897cc0682c35a591dfe20a30b6. The mathematical dependencies are fixed by these Git blobs.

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
| UC319 | 472671e639ee499c854a35eb1a782e61f42aa769 |
