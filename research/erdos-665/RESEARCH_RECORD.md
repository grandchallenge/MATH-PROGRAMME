# Erdős #665: incidence rigidity and the limits of linear certificates

Research record, 2026-12-05. Status: **UNCERTIFIED CANDIDATE RESEARCH; problem OPEN**. This records exploratory deductions, unsuccessful mechanisms, and reproducible local computations; it does not assert novelty, independent specialist review, formal verification, protected theorem admission, or resolution of the Erdős–Larson problem. The user's direct instruction is to preserve the preceding inquiry and pursue uniform arithmetic obstructions. This is not a new reserved Solve campaign, a change to the source catalogue, or a change to any certification ledger.

Source and context: [Erdős #665](https://www.erdosproblems.com/665), [GCL compendium](https://grandchallenge.ai/MATH-PROGRAMME/erdos/problems/0665/), [source docket #1936](https://github.com/grandchallenge/MATH-PROGRAMME/issues/1936). Erdős and Larson, 1982, DOI 10.1016/S0304-0208(08)73259-6; Shrikhande and Singhi, 1985, DOI 10.1007/BF02579251. The embedding theorem is imported, not independently certified here. The asymptotic projective-plane order and the exact induced-subdesign semantics must be checked against the full source before promotion of the gap-transfer results. The primary source pages were inspected in preceding conversation; this archive does not reconstruct that inspection as a fresh independent review.

## A. Problem and prior reduction

For proper pairwise balanced designs on n points let K(n) be the largest achievable minimum block size and let the deficit be square root of n minus K(n). The original question is whether the deficit is bounded. In a projective plane of order q there are v = q²+q+1 points and lines; its incidence matrix A satisfies both Gram identities, with Gram matrix qI+J, where J is the all-ones matrix. For an integer b at least two, the refined spectrum P_b comprises orders admitting a set S of exactly q points meeting each line in at most b points.

Prior candidate reductions: bounded deficit is equivalent to eventual bounded gaps in some P_b, using the Shrikhande–Singhi embedding theorem and bounded-damage deletion. For a deleted set D, suppose each induced block has size at least Q+1-s in a plane of order Q. An exceptional line retains at most one point. If a deleted point lies on no exceptional line, counting other deleted points along its Q+1 incident lines gives |D| at most (s-1)Q+s. Otherwise D is covered by exceptional lines. If there are at most s-1 such lines their union has size at most (s-1)Q+1, while s such lines contain at least sQ minus binomial(s,2) deleted points. Thus the intermediate open interval between (s-1)Q+s and sQ minus binomial(s,2) is forbidden. Here s is a positive fixed integer, Q large.

Gap transfer candidate: if arbitrarily large q have no plane orders q+1 through q+L, put h=floor(sqrt(q)), n=(q+1)^2-h, k=q-L. A design of minimum block size k embeds in a plane with Q=sqrt(n)+O(1), if the imported theorem has the stated semantics. Its deleted set has O(Q) points, so only O(1) lines can retain at most one point (count pairs of deleted points). Some retained point lies on none, implying (Q+1)(k-1) at most n-1. This forces Q at most q+L+1 and capacity forces Q at least q+1. The gap forces Q=q+L+1. Now s=2L+2 and d=(s-1)Q+1-L²+h is inside the forbidden interval for sufficiently large q. Therefore K(n) is at most q-L-1 and the limsup deficit is at least L+2. For L=2, take q=20+4356t. The orders q+1 and q+2 are 1 and 2 mod 4 respectively and have odd valuations at 3 and 11 respectively, excluding sums of two squares by Bruck–Ryser. Candidate lower bound C at least 4 follows. These are conditional on accurate import of the embedding theorem; no claim of priority is made.

For refined-spectrum necessity, assume a positive integer C at least 2 suffices with strict size > sqrt(n)-C. Set n=q²+C²+2. Then k at least q-C+1 and the embedding order Q=q+j satisfies 0<=j<=C-1 by the retained-point count above. The deleted count is (2j+1)Q+1-(C²+2)-j². Since 2j+1 exceptional lines would contain at least (2j+1)Q-binomial(2j+1,2) deleted points, there are at most 2j. The deletion-gap lemma excludes j=C-1. Removing all exceptional-line points from D leaves at least Q-O(C²) points with line degree at most j+C. Add up to O(C²) further points outside the residual set, with no three of the added points collinear, by greedily avoiding their pair-lines (O(Q) forbidden points per bounded-size step). Take a subset if the residual set already exceeds Q. This supplies Q points of degree at most 2C, and a P_(2C) order in [q,q+C-2].

For sufficiency suppose every interval [q,q+H] eventually meets P_b. Choose Q in that interval with q=ceil(sqrt(n)). To delete d=Q²+Q+1-n points, use an arbitrary d-subset of S if d<=Q. Otherwise write d=tQ+1+r, 0<=r<Q, remove t concurrent lines and r further points from the surviving generalized arc, supplementing with at most tb additional points with no three collinear if necessary. Here t=O(H), so greedy selection is possible. Every surviving line loses at most t+b+2 points. With delta=Q-sqrt(n), t<=2delta+1-delta²/Q, giving deficit <H+b+3. No proof here that any P_b has unbounded gaps.

## B. Algebraic and local barriers (preceding investigations)

Let x be the characteristic vector of q selected points and y=Ax. The degree-b arc condition is equivalent to the existence of an integer vector y in {0,...,b}^v with sum q(q+1), A^T y divisible coordinatewise by q, and squared norm at most 2q². Necessity follows from A^T A=qI+J. For sufficiency set x=A^T y/q-1. The sum is q and the squared norm is ||y||²/q-q<=q. Every integer coordinate satisfies x_i(x_i-1)>=0, so equality holds and x is Boolean. Multiplying by A gives Ax=y. Thus the energy bound forces Boolean selection but not Boolean realization of A itself.

At a prime p dividing q exactly once, determinant valuation (v-1)/2 gives rank of A mod p at least (v+1)/2 by Smith normal form. Since AA^T=J mod p, Sylvester rank inequality gives the reverse bound. This is classical. The distribution of line occupancies alone cannot exclude orders: N0=(q²-q+2)/2, N1=2q, N2=q(q-1)/2 satisfies all point/pair moments at every integer q.

At Bruck–Ryser-admissible orders a rational Gram factorization can be normalized by an orthogonal map to have both line sums q+1. Given the prescribed Boolean degree-two arc columns B (one row per pair, two singleton rows per point, and all other rows zero), B^TB=qI+J. The centered columns together with the all-ones vector have the same Gram data as the corresponding vectors of the rational factorization. Witt extension maps the columns to B while fixing the all-ones vector. This is a barrier to rational quadratic relaxation only; the imported rational factorization theorem and extension assumptions need independent source review.

### Integral-local partial-incidence compatibility

For every integer q congruent to 3 mod 4 and prime p dividing q, the stronger candidate result is that an incidence Gram factorization over Z_p can have the entire prescribed Boolean B as its first q columns. Decompose Z_p^v orthogonally as the all-ones span and W=1-perp, since v is a p-adic unit. W has rank q(q+1), divisible by four, and determinant v in the difference basis, a unit square mod p. The classification of nondegenerate forms over odd finite fields and lifting to Z_p makes W hyperbolic. Write U for centered B and G=I_q-J_q/v. Then U^T U=qG; U has independent columns mod p by the singleton rows and zero rows. The reduced columns span a totally isotropic frame. Extend with dual isotropic vectors D mod p and lift the equations U^T D=I and D^T D=0. Explicitly the differential of these equations is surjective: variation along D controls U^T D, and variation along U controls the symmetric correction to D^T D (2 is a unit). Hensel lifting yields D over Z_p. Set C=U-(q/2)DG. Then C^T C=D^T D=0 and C^T D=I. The resulting hyperbolic direct summand admits the similitude C_i->C_i, D_i->qD_i, sending C+(1/2)DG to U. The source frame has Gram G, as do the centered coordinate vectors; G is unimodular. Matching the frames and their complements by integral orthogonal isometries (classification of unimodular odd-p forms), extend the similitude over the remaining hyperbolic summands. Act by q+1 on the all-ones span. This gives both Gram equations and both line sums, with the first q columns exactly B. The p-adic proof uses imported quadratic-form classification and Hensel lifting; no independent review or Lean replay. The finite modular witnesses in the accompanying scripts are explicitly non-Boolean outside B. They do not assert that a projective plane exists.

## C. Higher-order concurrency theorem (preceding result)

Let T be any odd-sized subset of the points of a genuine plane and L_T its odd secants. Write t_P for the number of odd secants through P. Over F_2 the two incidence operations compose to qI+J, so t_P is congruent to q times the indicator of membership in T plus 1. In particular, at every external point t_P is odd. Define N=v-|T|, M=sum of external t_P, and Gamma_r=sum of binomial(t_P,r) over external points. Then

$$
\Gamma_3\equiv (M-N)/2\pmod 8.
$$

Proof: for t=2a+1, binomial(t,3)-a=4a(a-1)(a+1)/3 is divisible by 8. Sum. This is a consequence of pointwise parity, not an independent strengthening of the complete parity equations. The occupancy polynomial F_T(X)=sum of X raised to t_P at external points is odd, and the coefficients of F_T(1+z) are the Gamma_r. This packages all higher concurrency moments into polynomial constraints, coupled across odd point subsets.

For an odd q and a q-point ordinary arc there are 2q tangents, two per selected point. External counts are N=q²+1, M=2q², and Gamma_3 is congruent to (q²-1)/2 modulo 8. At q=15 the two distributions {1:135,3:70,5:21} and {0:1,1:132,2:3,3:69,5:21} both have N=226, M=450, and second binomial moment 420; triple moments are 280 and 279. The second fails parity and the cubic congruence. Neither is a realizability claim. Replay covers 454 odd subsets in nine prime-order planes and 498 symbolic counterfixtures; see prior-replay.txt.

## D. Exact Boolean completion by cliques (preceding reduction)

Take a partial Boolean incidence matrix B with v rows and a selected set S of q columns. Assume each column has q+1 ones, each pair shares exactly one row, and each row trace T_l is a subset of S of size at most b. Distinct traces may be identical as sets (especially empty or singleton); rows remain distinct. Let G_B have the rows as vertices and connect distinct rows precisely if their traces are disjoint. For a row with trace size s, the s families of other rows meeting that trace are disjoint (two selected points determine a unique row), each has q members. Hence degree is q(q+1-s). The graph has (v-q)binomial(q+1,2) edges by summing degrees and using total trace size q(q+1).

A Boolean completion is equivalent to a decomposition of G_B into cliques K_(q+1): an external point gives such a clique, and each edge must appear once. Conversely a clique decomposition gives exactly v-q new columns C. Each row appears in degree/q cliques, and [B|C] has row sum q+1 and Gram AA^T=qI+J. This square matrix is invertible. Row sums and the Gram identity imply column sums q+1, then the reverse Gram identity; the Boolean matrix encodes a projective plane (for q>=2, the usual nondegeneracy follows from its parameters). Every clique in a genuine decomposition covers S, since each external point is joined to each selected point by one line. More generally this follows by counting: any clique has pairwise disjoint traces, so covers at most q selected points; a decomposition's total coverage is q(v-q) from the row degrees and trace counts, forcing equality for each clique.

Proposed linear modular certificate: D is the edge-by-clique incidence matrix; seek an edge weight lambda annihilating every clique mod m but with nonzero sum on all edges. This would obstruct Dw=1 with integral w, and hence Boolean completion. The following new result rules out that proposal for the unrestricted clique matrix.

## E. New theorem: universal-reservoir signed decomposition

Let k>=3 and let a finite simple graph G have at least k+2 universal vertices. An integer edge vector x (not necessarily nonnegative) is in the integer span of K_k incidence vectors if and only if every vertex's weighted degree is divisible by k-1 and the total edge weight is divisible by binomial(k,2).

Necessity is immediate. For sufficiency choose a set R of exactly k+2 universal vertices, and let O be its complement. Use [C] for the edge-incidence vector of a clique C, and e_uv for a unit edge. Fix distinct a,b in R and a (k-2)-subset F of R disjoint from a,b. For each edge uv in O, the following signed vector is available:

$$
[F\cup\{u,v\}]-[F\cup\{u,b\}]-[F\cup\{a,v\}]+[F\cup\{a,b\}]=e_{uv}-e_{ub}-e_{av}+e_{ab}.
$$

Subtract its multiple x_uv to clear that edge without affecting any other O-O edge. The remaining weighted degree at each u in O is a multiple of k-1. Subtract an appropriate integer multiple of a clique consisting of u and k-1 reservoir vertices, leaving the u-R weights of sum zero. For distinct a,b in R choose a (k-2)-subset F of R disjoint from both. The difference [F union {u,a}]-[F union {u,b}] shifts one unit from ub to ua, affecting only other edges inside R. Repeating these differences clears the entire star of u, without changing any other O star. All operations preserve the two divisibility conditions.

The residual vector is supported on the complete graph on R. Put W equal to its total weight divided by binomial(k,2), and d_a equal to its degree at a. For the clique R minus {a,b}, assign integer coefficient

$$
w_{ab}=x_{ab}+W-(d_a+d_b)/(k-1).
$$

Here x and d refer to the residual. Summing these coefficients gives W, and their sum over b distinct from a is W-d_a/(k-1), using sum d=2 binomial(k,2)W and |R|=k+2. The coefficient of any edge ab in the signed clique sum is therefore W-(W-d_a/(k-1))-(W-d_b/(k-1))+w_ab=x_ab. This completes the constructive proof.

### Application to every fixed-degree trace graph

For the trace system in section D, let N0 be the number of empty rows, and let s_l denote trace sizes. Since sum s_l=q(q+1)=v-1,

$$
N_0=1+\sum_{s_l>0}(s_l-1)\ge 1+q(q-1)/b.
$$

Indeed sum s_l(s_l-1)=q(q-1), and s_l<=b. Empty rows are universal vertices. For fixed b and sufficiently large q, N0>=q+3=k+2. Every degree is divisible by q=k-1, and the total edge count is divisible by binomial(k,2). The signed-decomposition theorem therefore gives an integer solution Dw=1 for every such trace system, without assuming any projective plane exists. For any modulus m, multiplying by lambda proves that an unrestricted-clique modular certificate as proposed in section D is impossible. This is a universal negative result for that method, not a nonexistence result for planes. Signed coefficients may be negative, and cliques need not cover S. Do not conflate this theorem with the restricted matrix of saturated cliques.

## F. New theorem: nonnegative fractional saturated completion for ordinary arcs

Consider the degree-two partial trace system B with q>=3: one pair row for each selected pair, two distinct tangent rows for each selected point, and Z=(q²-q+2)/2 empty rows. Put N=q²+1. A saturated clique covers every selected point exactly once, and has size q+1. Construct one randomly as follows: pick a count t of singleton points, select t of the q points uniformly, choose one of their two tangents independently and uniformly, pair the other q-t points by a uniform perfect matching, and add f=(q+2-t)/2 uniformly chosen distinct empty rows. All traces are disjoint; the clique is saturated.

Choose t with probability n_t/N, with integer counts given below. For odd q use

$$
n_1=(5q^2-4q+15)/8,\quad n_3=(q-1)(q+5)/4,\quad n_5=(q-1)(q-3)/8.
$$

For even q use

$$
n_0=(q^2-2q+4)/4,\quad n_2=q(q+2)/2,\quad n_4=q(q-2)/4.
$$

These nonnegative integers sum to N; unavailable t values have zero weight (at q=3, n_5=0). Their moments are E[t]=2q²/N and E[t(t-1)]=4q(q-1)/N. The six disjoint-edge types and their conditional inclusion probabilities are:

| Row types | Probability conditional on t |
| --- | --- |
| Two tangents at distinct points | t(t-1)/(4q(q-1)) |
| Tangent and disjoint pair | t(q-t)/(2q(q-1)(q-2)) |
| Disjoint pairs (q>=4) | (q-t)(q-t-2)/(q(q-1)(q-2)(q-3)) |
| Tangent and empty | tf/(2qZ) |
| Pair and empty | (q-t)f/(q(q-1)Z) |
| Two empties | f(f-1)/(Z(Z-1)) |

Taking expectations using the two moments gives exactly 1/N for every existing edge type. Therefore w_K=N times the probability of clique K is a nonnegative rational solution of D_sat w=1 for all q>=3, including Bruck–Ryser-excluded orders. The weights need not be integers. The orbit totals n_t themselves are integers, so even aggregating the solution by the tangent count and requiring integer orbit totals cannot produce an obstruction. This does not imply existence of a signed integer solution to the saturated clique system, nor of a nonnegative integer solution. The degree-two case is included in every degree bound b>=2; hence a uniform exclusion for all bounded-degree trace systems cannot use ordinary LP infeasibility alone.

## G. Replay, review boundaries and exact next action

The three earlier scripts are preserved byte-for-byte from the available conversation attachments; the new script independently verifies signed edge counts from its output and checks fractional marginals using exact rational arithmetic. See SHA256SUMS, prior-replay.txt and new-replay.txt. All four were rerun locally on 2026-12-05. NumPy is used by the two modular scripts (fixed small parameters with bounded exact int64 arithmetic); the concurrency and clique scripts use the Python standard library. The new signed replay used thirteen degree-two and degree-three synthetic trace systems, including q=6,10,12,15. Fractional formulas were checked for q=3..300. These are local author-side checks, not independent attestation or exhaustive geometric search. The scripts intentionally do not claim a genuine projective plane at composite orders. No historical unretained execution transcript is reconstructed.

Next action: restrict to saturated cliques and investigate their integer lattice, preserving the exact point-cover partition constraints. If that lattice also has an integral signed solution, proceed to integrality obstructions involving intersections between *different* candidate cliques (two external points must share exactly one line) or nonnegative integer certificates of higher degree. Test any proposed obstruction first on the explicit fractional witnesses and on actual prime-power planes. Do not repeat a search for unrestricted linear modular certificates. A decisive uniform result must exclude all trace systems of fixed degree at arbitrarily long intervals of orders, not merely degree two or a selected trace pattern. No such result is currently established. The new theorem and prior candidate results need independent specialist review, source/novelty audit, and applicable formal verification before mathematical promotion. No public claim of a solved Erdős problem, certification, or external priority is authorized.

**Follow-on, same research session:** `SATURATED_LATTICE_BARRIER.md` resolves the proposed restricted-lattice question negatively for the certificate method: a signed integer solution exists even with every clique saturated, for every fixed-degree trace system at sufficiently large orders. Its proof and an additional executed replay supersede the next-action sentence in section G. The next target is nonlinear integer incompatibility, not any further search for linear modular clique-lattice certificates.
