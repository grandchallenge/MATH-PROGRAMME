# Mathematical developments · November–December 2026

<p class="page-deck">An account of consequential mathematical results, the ideas connecting them, and the distinction between a released proof, a checked formal theorem and an independently understood argument.</p>

**Editorial review:** 29 December 2026. Original observation: 26 November; December supplements: 11, 14 and 29 December. This is a source-linked editorial synthesis, not independent certification of the releases.

## December 25–29: the full Birch and Swinnerton-Dyer formula

[**How much is left when the zeros cancel?**](oai26/synthetic_arithmetic_cohomology.md) Follow one rank-two curve from counting points to the proposed cohomological comparison in five illustrations.

[Family 387](https://grandchallenge.ai/MATH-PROGRAMME/oai26/families/387/) publishes eight manuscripts, including four on synthetic arithmetic cohomology, a strong BSD formula for elliptic curves over the rationals, a general formula for abelian varieties over number fields, and an equivariant extension for Artin twists. The [pinned release](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/history.md#december-25-2026) claims both the order and the leading coefficient of the analytic function at its central point.

**What is being compared?** An elliptic curve is a cubic curve with a group law on its rational points. Its rank counts the independent infinite-order generators. An L-function packages local arithmetic information from reductions at primes into an analytic function. BSD says that the order of its zero at the central point equals that rank. The strong formula additionally predicts the exact leading coefficient.

| Arithmetic side | Analytic side |
| --- | --- |
| Rank zero: no independent infinite-order generator | Nonzero central value |
| Rank one: one independent infinite-order generator | Simple central zero |
| Rank two: two independent infinite-order generators | Double central zero |
| Regulator, periods, local factors, torsion and Tate–Shafarevich group | Leading coefficient in the central Taylor expansion |

The first three rows illustrate the proposed rank equality, not computations on particular curves. The fourth explains why the strong formula is more demanding: knowing that a zero is simple, for example, does not determine its slope. The release proposes to construct an arithmetic volume using synthetic cohomology, periods, heights and an integral Selmer complex; comparison with the Euler product determines its absolute value, and control of Frobenius trace cancellation addresses its sign. The underlying comparisons and integral normalizations, rather than the analogy with a volume alone, are the substantive mathematical work.

[Andrew Sutherland’s 29 December report](https://math.mit.edu/~drew/full-bsd/) records all 88 checks passing across eleven challenges. Two challenges were checked on the published commit; nine, including the full number-field BSD and strong elliptic-curve statements, were checked with two author-supplied patches applied after the original exports exceeded memory limits. The targets also include Sato–Tate equidistribution, connected monodromy independence, equivariant rank, and a specified Kato main conjecture away from primes containing 2. The precise statement and definition correspondence with each manuscript is a distinct obligation; the report does not establish it.

For GCL, this is an external mathematical development, not a promotion of our [BSD research](domains/birch_swinnerton_dyer.md). The proposed cohomological construction and volume comparison deserve careful study, including the arithmetic consequences of integral normalization and local-to-global compatibility. See [Clay's current classification](MILLENNIUM_PRIZE_STATUS.md).

## December 27–29: Langlands reciprocity and related results

An independent [verification report](https://math.mit.edu/~drew/gln/) on the library [constantterm/gln](https://github.com/constantterm/gln) describes a broad collection of formal statements on reciprocity for general linear groups, functoriality, automorphic and Galois representations, generalized Riemann hypotheses and related geometric questions. Reciprocity provides a proposed dictionary between arithmetic symmetries and analytic objects; an assertion of that dictionary must specify the objects on each side and the exact correspondence.

As of 29 December, 06:34 UTC, Sutherland reports four of eight checks passing, two running and two without a verdict because a checker could not handle the export's size. Nothing has been rejected in that report, but completion is not established. The author-defined challenge introduces extensive definitions above Mathlib, and the adequacy of those definitions for the standard mathematical conjectures is a separate semantic question. Do not infer a completed general Langlands theorem from the partial verification.

## December 19: rank, Tate–Shafarevich finiteness and function fields

[Family 386](https://grandchallenge.ai/MATH-PROGRAMME/oai26/families/386/) claims the rank equality for all elliptic curves over the rationals, RH for their L-functions and symmetric powers, finiteness of Tate–Shafarevich groups for all abelian varieties over number fields, and the Tate conjecture for divisors in positive characteristic. Over global function fields it claims the full BSD formula. Rank alone did not determine the general leading coefficient over number fields; the 25 December release addresses that further question. The [publisher’s 25 December correction](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/history.md#december-25-2026) changes a generator count in the finiteness argument, without changing its stated theorem.

[The 24 December verification report](https://math.mit.edu/~drew/openai-bsd/) records 48 of 48 checks passing across six challenges, five supplied and one extracted by the verifier. The formal Tate-divisor targets cover smooth projective schemes of dimension at most two over finite fields; the publisher's wider manuscript claims are not thereby independently compared in full. [Clay's 23 December statement](https://www.claymath.org/news/millennium-prize-problems-update-2/) acknowledges the significance of the 19 December development and emphasizes mathematical understanding and evaluation.

## December 18: Cogentic, learning and combinatorial structure

[Google Research’s 18 December account](https://research.google/blog/mathematical-proof-discovery-with-gemini/) brings together mathematical results attributed to Cogentic and its collaborators. Some were released earlier, including the factoring, log-rank and class-group papers discussed below. The broader account also identifies advances in learning theory, game theory and combinatorics.

| Reported result | Mathematical significance |
| --- | --- |
| Sample compression for VC classes | A near-quadratic bound in the VC dimension, rather than an exponential bound, would provide a polynomial-size description of the information necessary to reconstruct a consistent predictor. It does not establish the sharper linear conjecture. |
| Erdős–Hajnal for forbidden induced paths | A polynomial-sized clique or independent set when a fixed induced path is excluded; Google credits Tung H. Nguyen’s parallel prior result and describes independent rediscovery and additional graph families. |
| Edge reconstruction | A sufficiently dense graph is determined by its edge-deleted cards; the reported linear edge-count threshold does not settle the unrestricted reconstruction conjecture. |
| Approximate Nash equilibrium | A polynomial-time approximation guarantee of one fifth for normalized bimatrix games. This is an approximation statement, not efficient computation of an exact equilibrium. |
| Fictitious play | A convergence-rate obstruction that worsens with game size, with separately credited concurrent work. |

The provider reports human expert verification or formal Lean checks for its results. This summary does not identify each proof with a specific external replay or establish a GCL verdict. Read the [source paper collection](https://github.com/google-research/google-research/tree/master/cogentic_research_papers) and the announcement’s individual citations. For GCL, sample compression is especially relevant to the question of which information is sufficient for reconstruction. The combinatorial structure, representation of information, and meaning of a compression guarantee must be kept distinct from general-purpose computational capacity.

## December 14–15: arithmetic tensor geometry and perfect powers

[Family 385](https://grandchallenge.ai/MATH-PROGRAMME/oai26/families/385/) develops four manuscripts on Beal's conjecture, powerful progressions, simultaneous adelic comparison and absolute spectral height inequalities. A powerful integer is one in which every prime divisor occurs at least twice. For example 8 and 9 are powerful; 10 is not. The claimed result rules out three powerful integers in arithmetic progression with step one or two.

Beal's conjecture says that if positive integer powers satisfy an additive relation with every exponent at least three, their bases share a prime factor. Setting the three exponents equal and reducing to coprime bases would imply Fermat's Last Theorem. [The 15 December verification report](https://math.mit.edu/~drew/beal/) records all checks passing for both named challenges; the formal Beal proof differs from the accompanying paper's argument. The height and powerful-progression claims are not individually established by those two checks.

For GCL's interests, the [pinned collection](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/history.md#december-14-2026) is a second example of the move from geometric cost comparisons to arithmetic results. Read the [illustrated tensor geometry exposition](oai26/arithmetic_tensor_geometry.md) alongside the new comparison and height manuscripts. The full transfer mechanism still requires mathematical exposition and semantic comparison.

## December 12: arithmetic tensor geometry and transcendence

[Read the dedicated mathematical exposition](oai26/arithmetic_tensor_geometry.md): from geometric tensor prices to arithmetic transport and the proposed transcendence mechanism.

OpenAI released [twelve manuscripts in three families](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/history.md#december-12-2026), dated principally 11 December. The common intellectual development is a proposed passage from the Euclidean geometry of tensors used in November's complexity papers to arithmetic tensor geometry, then to comparison laws for periods and exponential values. The new [Family 382](https://grandchallenge.ai/MATH-PROGRAMME/oai26/families/382/) includes eight papers, spanning adelic comparison, Hodge filtrations, monodromy, Schanuel, Mumford–Tate, odd zeta values, Leopoldt and Gross–Kuz’min, and p-adic Schanuel.

Schanuel's conjecture asks whether rationally independent complex numbers and their exponentials together contain at least as many algebraically independent quantities as there are inputs. For example, the claimed result implies the algebraic independence of the circle constant and the base of the natural logarithm. The odd-zeta manuscript claims algebraic independence of the circle constant together with all positive odd zeta values beyond one. This would be a much stronger conclusion than irrationality of zeta at three.

[MIT's complex-transcendence checks](https://math.mit.edu/~drew/schanuel/) (19 December) report every challenge passing; one supplementary whole-build Lean kernel replay exhausted memory, while the corresponding lean4lean replay passed. The [p-adic and zeta report](https://math.mit.edu/~drew/leopoldt/) (14 December) reports all checks passing. These reports bind to the publisher's challenge declarations, not every assertion in the eight manuscripts. The full arithmetic tensor comparison and Mumford–Tate manuscript semantics are not inferred from these passes.

For GCL, the key scientific question is what is gained by imposing arithmetic compatibility jointly across embeddings and places. Our [Structural Capacity Calculus](scc.md), [geometry of information](oai26/geometry_of_information.md) and [odd zeta programme](campaigns/OZ_001_STATUS.md) can examine this proposed mechanism without assuming that the proof of transcendence or a Boolean complexity transfer follows from an analogy.

## December 7–12: Diophantine geometry

On 7 December Levent Alpöge announced results obtained with a colleague and Claude, including abc over number fields, effective Roth and Mordell results, Vojta, effective Zilber–Pink, and further analytic-number-theory claims. The [publisher's December 12 history](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/history.md#december-12-2026) explicitly acknowledges that announcement and links the released formal statements. A statement archive is not a proof replay; this account does not transfer the November RH verdict to the December Alpöge claims.

The three OpenAI papers in [Family 383](https://grandchallenge.ai/MATH-PROGRAMME/oai26/families/383/) claim explicit abc bounds, effective truncated Vojta inequalities for bounded-degree points with consequences for strong Bombieri–Lang, and effective Zilber–Pink in mixed Shimura varieties. The radical in abc counts each prime factor once, whereas the integer itself counts multiplicities. The claimed inequalities limit how far those two kinds of arithmetic information can diverge in a coprime additive triple. The wider results address the distribution of rational points and exceptional subvarieties.

| External check (revised source commit d8a83e95f278) | Reported result |
| --- | --- |
| [abc](https://math.mit.edu/~drew/abc/) | All four challenges pass (15 December). |
| [Vojta](https://math.mit.edu/~drew/vojta/) | All three challenges pass (15 December). |
| [Zilber–Pink](https://math.mit.edu/~drew/zilber-pink/) | Challenge passes all checks (19 December); supplementary single-process Lean replay interrupted, lean4lean replay passes. |

The earlier December 12–13 comparator discrepancies and incomplete runs are historical, not current verdicts. The revised checks are on the identified source commit; neither blanket manuscript equivalence nor GCL replay is implied.

Separately, [Sutherland’s 16 December report](https://math.mit.edu/~drew/alpoge-anon-claude/) records verification of all 41 Alpöge–Anonymous–Claude published statements in the readable edition, including 448 proof-file checks and 50 whole-closure replays. [Sernau’s shorter reconstruction](https://math.mit.edu/~drew/abc-lean/) is reported to pass every check of 287 author-defined statements, with Lean bridges to 40 AAC statements; standard-definition correspondence remains separate.

## December 12: the extended Riemann hypothesis

[Family 384](https://grandchallenge.ai/MATH-PROGRAMME/oai26/families/384/) claims that the zeros of every number field's Dedekind zeta function inside its critical strip lie on the critical line. The classical RH is the special case of the rational field. The formal targets include classical RH, primitive Dirichlet GRH, Dedekind ERH and related Hecke and Artin statements.

[Andrew Sutherland at MIT](https://math.mit.edu/~drew/erh/) reports both shipped challenge groups passing all checks, including the standard-axiom audit and kernel replays. [Michael Rubinstein at Waterloo](https://www.math.uwaterloo.ca/~mrubinst/openai_erh/) independently reports both Comparator groups and all his proof checks passing. This is substantial external formal evidence, not an assertion of full paper-semantic review or GCL certification. The [Clay statement of 4 December](https://www.claymath.org/news/millennium-prize-problems-update/) predates the new release and distinguishes formal verification from prize disposition.

## December 6: resolution of singularities and semistable reduction

[Bhargav Bhatt and János Kollár](https://www.math.ias.edu/~bhatt/resolutions/) published anonymous Lean materials for resolution and semistable reduction in positive and mixed characteristic on 6 December (updated 8 December). They report compiling approximately 4.5 million lines of code. Resolving singularities replaces a geometrically singular object by a suitably related regular one; semistable reduction controls degenerations after appropriate modifications. The announcement covers several precise field and scheme settings, not an undifferentiated universal theorem.

The accompanying expositions were generated from the Lean code and the hosts expressly do not guarantee their correctness or their agreement with the formal statements. The compilation is real reported evidence; the exact theorem statements, hypotheses, axioms and proof mechanisms remain separate review obligations.

## December 4: exotic four-spheres

The [upstream release](https://github.com/openai/math/tree/231fff3d84657fd4e36282e32c099d048bbe6b68) reports exotic smooth structures on the topological four-sphere, via Khovanov homology and non-Abelian monopoles, with related results on knotting, Yamabe invariants and connected sums. The six manuscripts are indexed in [Family 381](https://grandchallenge.ai/MATH-PROGRAMME/oai26/families/381/); the publisher supplies a Lean comparison challenge. Subsequently [Sutherland’s verification report](https://math.mit.edu/~drew/exotic4sphere/) records successful external builds, standard-axiom audits, statement comparisons and Comparator checks for OpenAI and Anthropic formal developments, with a documented checker adjustment for duplicate generated theorems. The formal targets differ in their topological hypotheses; their correspondence requires explicit comparison. This is external evidence, not GCL proof replay or mathematical acceptance. The question is not the three-dimensional Poincaré conjecture already solved by Perelman.

## December 2: invariant subspaces and class groups

[Anthropic's Hilbert-space release](https://github.com/anthropics/formal-math/tree/main/isp-hilbert-spaces) gives a paper and Lean development for a bounded operator on complex square-summable sequences with no nontrivial closed invariant subspace. This is a counterexample claim to the Hilbert-space invariant subspace problem, not merely a finite-dimensional construction. [Terence Tao’s 15 December motivated exposition](https://terrytao.wordpress.com/2026/12/) reconstructs the argument as a sequence of choices, beginning with finite-dimensional shifts and moving toward an infinite-dimensional counterexample. It is valuable because it explains why the proof takes its particular route, rather than simply compressing the proof. No GCL acceptance is claimed.

[Cogentic's December 2 listing](https://github.com/google-research/google-research/tree/master/cogentic_research_papers) adds manuscripts on average 5-torsion in imaginary quadratic class groups and bounded second moments of 3-torsion in quadratic class groups. These concern the statistical structure of arithmetic ideal classes. The source claims are not new GCL replay or certification.

## Riemann: from prime distribution to arithmetic constraints

On 20 November Levent Alpöge released a Lean proof of the Riemann Hypothesis. On 21 November the Lean FRO and Mathlib Initiative reported reproducible builds, two independent statement-comparison tools and multiple checkers accepting an inert proof export against the vetted Mathlib statement. Read the [joint statement](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/). [Clay](https://www.claymath.org/millennium-problems/) lists RH as Active; formal validation and prize disposition are separate.

The hypothesis asserts that nontrivial zeros of the zeta function lie on the critical line. It gives strong control of fluctuations in prime distribution. GCL's [arithmetic reconstruction](domains/rh_a26_audit_explained.md) examines local arithmetic data, character inequalities, tower estimates and the eventual analytic conclusion. The challenge now is to recover a readable proof spine with explicit hypotheses, not to mistake our incomplete reconstruction for a failure of the externally checked proof.

The September Navier–Stokes announcement is another landmark, involving forced-flow breakdown rather than universal unforced regularity. See the [Millennium status record](MILLENNIUM_PRIZE_STATUS.md).

## Tensor geometry: a possible new language of lower bounds

The [November 24 release](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/history.md) groups seven papers under [Family 379](https://grandchallenge.ai/MATH-PROGRAMME/oai26/families/379/). Rather than treat them as unrelated headlines, begin with the tensor-price construction.

Imagine sites at the corners of a triangle with sides 3, 4 and 5. Three independent shared bits on the edges have total distance cost 12. A single bit shared by all three sites has normalized mean-width cost 6, half the perimeter. This illustrates the proposed price law: the cost of a relationship depends on its joint structure, not just the number of coordinates. The geometric theorem and its applicability to general computation are the difficult parts.

The manuscript proposes spectral invariants compatible with tensor composition and local transformations. Companion results compare the cost of a target tensor to that of a computational network. The matrix lower bound requires more than the triangle estimate; the source develops rigidity and compression arguments. The [family analysis](https://grandchallenge.ai/MATH-PROGRAMME/oai26/families/379/) explains the proof architecture.

| Manuscript claim | Why it matters | Verification boundary |
| --- | --- | --- |
| Tensor geometry and mean width | Candidate accounting principle for shared information | Publisher formal scope imposes finite-dimensional chart and convexity conditions |
| Strict Valiant hierarchy (VF, VBP, VP, VNP) | Separates arithmetic resource classes | Selected inclusions and grid lower bound formalized by publisher; explicit rate separate |
| Hamiltonian cycle and permanent | Superpolynomial arithmetic circuit complexity; permanent excludes characteristic two | Publisher scope covers exact eventual superpolynomial bounds, not every stronger approximation statement |
| Matrix multiplication exponent 9/4 | Matching asymptotic upper and lower bounds | GCL hardened Comparator accepted square, dual and rectangular declarations; finite-size gate count not covered |
| Fourier transforms | Claimed binary linear-gate logarithmic exponent one-half | Selected single and batched transforms, not polynomial-multiplication lower bound |
| Integer multiplication | Claimed nearly linear time with square-root logarithmic factor on a fixed multitape machine | Matching lower exponent conditional on variable-count Weak ETH; division and square-root extensions separate |
| Sunflowers | Exponential threshold for fixed petal count | Fixed-base uniform-set version formalized, not quantitative base dependence |

**Evidence:** [GCL matrix Comparator run](https://github.com/grandchallenge/MATHFORGE/actions/runs/45584629927) accepted three named statements from the original pinned challenge. The other six manuscripts do not inherit that replay. A separate [10 December protected admission](https://github.com/grandchallenge/MATH-PROGRAMME/pull/4256) records the accepted modified split comparator for specified arithmetic hierarchy declarations. This does not certify the manuscripts. No independent paper-wide certification is claimed.

### Why this matters for P versus NP

Arithmetic circuits compute polynomials by field operations; Boolean decision algorithms return bits. A transfer needs a theorem relating representation, computation model, uniformity and charged resource bounds. Without such a theorem, algebraic separation is not Boolean P versus NP.

For GCL's [PNP-ABOVE](pnp_above/index.md) and [Structural Capacity Calculus](https://github.com/grandchallenge/MATHSOLVE/issues/1309), the productive question is whether tensor prices control logical relations under the actual operations of a classical machine. Study the primitive laws, the induced quotient, reuse and cancellation, and exactly where the lower-bound comparison applies. Do not assume a general Boolean invariant.

## Optimization: finding a destination need not mean walking there

[Family 380](https://grandchallenge.ai/MATH-PROGRAMME/oai26/families/380/) pairs two apparently conflicting claims: a strongly polynomial algorithm for explicit linear programming and bounded simple rational polytopes whose graph diameters exceed every fixed polynomial in the number of facets.

There is no contradiction. An edge-walking algorithm moves between adjacent vertices. A certificate-based method derives an optimum directly from inequalities, potentially without following such a path. The first manuscript claims the latter kind of resource bound; the second limits geometric traversal. The rational RAM formalization is narrower than the arbitrary-real manuscript claim. Independent GCL replay is not established for either paper.

## October developments: exact counting and wave geometry

[Family 378](https://grandchallenge.ai/MATH-PROGRAMME/oai26/families/378/) claims deterministic exact counting for fixed-width CNF in subexponential variable-count time and polynomial space. A positive count decides SAT. This would refute ordinary ETH, not establish polynomial time or refute the weaker variable-count hypothesis used for integer multiplication. The selected Lean bound is weaker than the sharp manuscript bound; GCL has not independently replayed it.

[Family 079](https://grandchallenge.ai/MATH-PROGRAMME/oai26/families/079/) claims Euclidean wave local smoothing, with consequences for Kakeya, restriction and related estimates. A Kakeya set contains a unit segment in every direction; the dimensional question asks how much space such a set must occupy. The proof uses wave-packet geometry and an auxiliary PDE. The strict-loss and exponent assumptions must be read separately from the headlines. GCL has not independently replayed the new release.

## Cogentic: arithmetic, communication and reconstruction

On 25 November the [Cogentic collection](https://github.com/google-research/google-research/tree/3f540f420bfae7e6ce48365a68d0ae003feb2f87/cogentic_research_papers) released six papers. GCL [source-locked the collection](https://github.com/grandchallenge/MATHFORGE/pull/617) and [extracted selected theorem statements and methods](https://github.com/grandchallenge/MATHFORGE/pull/618). All six results remain provider-attributed; the pinned release contains no Lean files.

### The arithmetic frontier

For an integer $N$, write

$$
L_N[\alpha,c]=\exp\big((c+o(1))(\log N)^\alpha(\log\log N)^{1-\alpha}\big).
$$

The reported unconditional randomized factoring algorithm has expected time $L_N[1/3,105]$ in the zero-error classical model. This is an asymptotic complexity claim, not a demonstrated practical attack on RSA. Its exponent matches the familiar heuristic number-field-sieve scale but its constant and rigorous hypotheses differ. The deterministic paper separately claims a nontrivial divisor in $O(\exp(3(\log N)^{3/4}))$ bit operations and a subexponential quadratic-nonresidue construction. Neither claims polynomial-time classical factoring.

For fixed-characteristic finite fields, the discrete logarithm paper claims sub-quasipolynomial expected time. Its field presentation, characteristic regime, preprocessing, descent and nonmembership certificate matter: the result does not directly transfer to arbitrary prime fields or elliptic curves.

### Log-rank: why exact Boolean structure matters

The log-rank paper claims deterministic communication complexity $O(r^{1/2-\varepsilon})$ for sign matrices of real rank $r$, with $\varepsilon=0.000005$. This improves the square-root exponent; it does not prove a polylogarithmic bound.

The proof architecture is particularly relevant to structural resource accounting. A relaxed real-valued matrix can have the correct rank, bias and centered spectrum while retaining a square-root-scale obstruction. The source instead exploits the exact pointwise identity $A_{xy}^2=1$, together with higher moments, entropy stability and quadratic Gaussian chaos. The crucial estimates remain to be independently verified.

There is a decisive distinction from unrestricted circuit complexity. For $x,y\in\mathbb F_2^n$, the parity of their inner product costs only $n$ AND gates with XOR free. Yet the sign matrix

$$
S_{xy}=(-1)^{x\cdot y},\qquad SS^{\mathsf T}=2^n I
$$

has real rank $2^n$. Orthogonality follows by pairing summands with opposite signs in a coordinate where two rows differ. GCL checked this exactly for $n=1,\ldots,7$. Thus raw real rank cannot serve as a polynomially bounded total circuit capacity; a useful invariant must depend on the actual resource model. Communication bounds are not general circuit lower bounds.

A second useful test is spectator invariance. Adding independent irrelevant coordinates preserves the nonzero weighted singular spectrum and the minimum relative entropy required to produce a specified change in an observable on the original coordinates. This follows by isometric lifting and the KL chain rule. The GCL derivation is recorded in the method extraction; it suggests a test for SCC, not a proven gate-local capacity theorem.

### Equilibria and graph reconstruction

| Claim | Exact scope to preserve |
| --- | --- |
| Bimatrix equilibrium | Deterministic polynomial-time rational strategies with regret at most one fifth; not exact Nash equilibrium or arbitrary approximation accuracy. |
| Edge reconstruction | Edge-deleted decks determine finite simple graphs with at least 1000 edges per vertex in the stated density bound; not the unrestricted edge reconstruction conjecture. |

The earlier collection also includes results on sample compression, fictitious play, prophet inequalities and approximate correlated equilibria in convex games. These deserve separate scope audits rather than being counted as validated consequences of the November 25 release.

**Research consequence:** prioritize the factoring and discrete-log resource models in the computational difficulty atlas, and the log-rank exact-versus-relaxed obstruction in SCC. Keep the source statements and GCL's derived comparisons distinct.

## Research priorities suggested by the releases

These are analytical priorities, not new campaign authorizations.

1. Family 379: reconstruct tensor prices, rigidity and compression, then examine the Valiant and circuit lower-bound endpoints in their exact computational models.
2. Family 378: establish the counting model and time and space bounds; compare ordinary ETH with variable-count Weak ETH.
3. Family 380: check the rational RAM and Hirsch challenges separately, including charged control work and polytope realizability.
4. RH: continue independent mathematical reconstruction and expose the key arithmetic ideas while retaining the externally validated formal status.
5. Cogentic: audit the factoring, discrete-log and communication models; test spectator-invariant SCC quantities against cheap-circuit/high-rank examples.
6. Family 079: trace the critical annular estimate, packet geometry and consequences through their exact exponent ranges.

For the underlying source inventory, see the [OpenAI Mathematics 2026 compendium](oai26/index.md). For ongoing GCL work, see [Current Work](CURRENT_WORK.md). The release has not settled Boolean P versus NP by implication, nor has the existence of a formalization established every statement of every associated manuscript.
