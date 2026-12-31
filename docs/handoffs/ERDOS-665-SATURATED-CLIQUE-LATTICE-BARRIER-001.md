# Erdős #665 — incidence rigidity and the saturated clique-lattice barrier

**Status:** PROVED_ON_PAPER_UNADJUDICATED

**Plain-language status:** complete candidate arguments, not independently adjudicated, formally verified or certified theorems. The protected routing marker above identifies the unadjudicated research-handoff class; it does not assign mathematical proof authority. Erdős #665 remains open. No novelty or priority claim is made.

## Executive orientation

The Erdős–Larson problem asks whether near-uniform pairwise balanced designs exist for every sufficiently large point count. We sought an arithmetic obstruction to completing a bounded-degree partial projective-plane incidence system. A sequence of candidate arguments shows why increasingly strong linear relaxations cannot settle the problem: first rational and local congruence compatibility, then a signed clique lattice, and finally the signed clique lattice restricted to cliques that cover every selected point. In the ordinary-arc case even a nonnegative rational solution exists. The remaining obstruction must distinguish actual nonnegative integer decompositions from both relaxed systems.

The full earlier research record and the follow-on proof are preserved below, with all replay sources and outputs in appendices. The original eleven-file candidate archive is preserved at [exact commit fa52f871ab2f74e22e554c6922647701f1677f8f](https://github.com/grandchallenge/MATH-PROGRAMME/tree/fa52f871ab2f74e22e554c6922647701f1677f8f/research/erdos-665). Its original protected review failed closed because the mixed research/code directory was unclassified. This handoff uses the existing expressly unadjudicated research-note route, not a certification or approval bypass. The original Git blob identities and SHA-256 manifest are retained; no historical execution evidence is invented.

## Erdős #665: incidence rigidity and the limits of linear certificates

Research record, 2026-12-05. Status: **UNCERTIFIED CANDIDATE RESEARCH; problem OPEN**. This records exploratory deductions, unsuccessful mechanisms, and reproducible local computations; it does not assert novelty, independent specialist review, formal verification, protected theorem admission, or resolution of the Erdős–Larson problem. The user's direct instruction is to preserve the preceding inquiry and pursue uniform arithmetic obstructions. This is not a new reserved Solve campaign, a change to the source catalogue, or a change to any certification ledger.

Source and context: [Erdős #665](https://www.erdosproblems.com/665), [GCL compendium](https://grandchallenge.ai/MATH-PROGRAMME/erdos/problems/0665/), [source docket #1936](https://github.com/grandchallenge/MATH-PROGRAMME/issues/1936). Erdős and Larson, 1982, DOI 10.1016/S0304-0208(08)73259-6; Shrikhande and Singhi, 1985, DOI 10.1007/BF02579251. The embedding theorem is imported, not independently certified here. The asymptotic projective-plane order and the exact induced-subdesign semantics must be checked against the full source before promotion of the gap-transfer results. The primary source pages were inspected in preceding conversation; this archive does not reconstruct that inspection as a fresh independent review.

### A. Problem and prior reduction

For proper pairwise balanced designs on n points let K(n) be the largest achievable minimum block size and let the deficit be square root of n minus K(n). The original question is whether the deficit is bounded. In a projective plane of order q there are v = q²+q+1 points and lines; its incidence matrix A satisfies both Gram identities, with Gram matrix qI+J, where J is the all-ones matrix. For an integer b at least two, the refined spectrum P_b comprises orders admitting a set S of exactly q points meeting each line in at most b points.

Prior candidate reductions: bounded deficit is equivalent to eventual bounded gaps in some P_b, using the Shrikhande–Singhi embedding theorem and bounded-damage deletion. For a deleted set D, suppose each induced block has size at least Q+1-s in a plane of order Q. An exceptional line retains at most one point. If a deleted point lies on no exceptional line, counting other deleted points along its Q+1 incident lines gives |D| at most (s-1)Q+s. Otherwise D is covered by exceptional lines. If there are at most s-1 such lines their union has size at most (s-1)Q+1, while s such lines contain at least sQ minus binomial(s,2) deleted points. Thus the intermediate open interval between (s-1)Q+s and sQ minus binomial(s,2) is forbidden. Here s is a positive fixed integer, Q large.

Gap transfer candidate: if arbitrarily large q have no plane orders q+1 through q+L, put h=floor(sqrt(q)), n=(q+1)^2-h, k=q-L. A design of minimum block size k embeds in a plane with Q=sqrt(n)+O(1), if the imported theorem has the stated semantics. Its deleted set has O(Q) points, so only O(1) lines can retain at most one point (count pairs of deleted points). Some retained point lies on none, implying (Q+1)(k-1) at most n-1. This forces Q at most q+L+1 and capacity forces Q at least q+1. The gap forces Q=q+L+1. Now s=2L+2 and d=(s-1)Q+1-L²+h is inside the forbidden interval for sufficiently large q. Therefore K(n) is at most q-L-1 and the limsup deficit is at least L+2. For L=2, take q=20+4356t. The orders q+1 and q+2 are 1 and 2 mod 4 respectively and have odd valuations at 3 and 11 respectively, excluding sums of two squares by Bruck–Ryser. Candidate lower bound C at least 4 follows. These are conditional on accurate import of the embedding theorem; no claim of priority is made.

For refined-spectrum necessity, assume a positive integer C at least 2 suffices with strict size > sqrt(n)-C. Set n=q²+C²+2. Then k at least q-C+1 and the embedding order Q=q+j satisfies 0<=j<=C-1 by the retained-point count above. The deleted count is (2j+1)Q+1-(C²+2)-j². Since 2j+1 exceptional lines would contain at least (2j+1)Q-binomial(2j+1,2) deleted points, there are at most 2j. The deletion-gap lemma excludes j=C-1. Removing all exceptional-line points from D leaves at least Q-O(C²) points with line degree at most j+C. Add up to O(C²) further points outside the residual set, with no three of the added points collinear, by greedily avoiding their pair-lines (O(Q) forbidden points per bounded-size step). Take a subset if the residual set already exceeds Q. This supplies Q points of degree at most 2C, and a P_(2C) order in [q,q+C-2].

For sufficiency suppose every interval [q,q+H] eventually meets P_b. Choose Q in that interval with q=ceil(sqrt(n)). To delete d=Q²+Q+1-n points, use an arbitrary d-subset of S if d<=Q. Otherwise write d=tQ+1+r, 0<=r<Q, remove t concurrent lines and r further points from the surviving generalized arc, supplementing with at most tb additional points with no three collinear if necessary. Here t=O(H), so greedy selection is possible. Every surviving line loses at most t+b+2 points. With delta=Q-sqrt(n), t<=2delta+1-delta²/Q, giving deficit <H+b+3. No proof here that any P_b has unbounded gaps.

### B. Algebraic and local barriers (preceding investigations)

Let x be the characteristic vector of q selected points and y=Ax. The degree-b arc condition is equivalent to the existence of an integer vector y in {0,...,b}^v with sum q(q+1), A^T y divisible coordinatewise by q, and squared norm at most 2q². Necessity follows from A^T A=qI+J. For sufficiency set x=A^T y/q-1. The sum is q and the squared norm is ||y||²/q-q<=q. Every integer coordinate satisfies x_i(x_i-1)>=0, so equality holds and x is Boolean. Multiplying by A gives Ax=y. Thus the energy bound forces Boolean selection but not Boolean realization of A itself.

At a prime p dividing q exactly once, determinant valuation (v-1)/2 gives rank of A mod p at least (v+1)/2 by Smith normal form. Since AA^T=J mod p, Sylvester rank inequality gives the reverse bound. This is classical. The distribution of line occupancies alone cannot exclude orders: N0=(q²-q+2)/2, N1=2q, N2=q(q-1)/2 satisfies all point/pair moments at every integer q.

At Bruck–Ryser-admissible orders a rational Gram factorization can be normalized by an orthogonal map to have both line sums q+1. Given the prescribed Boolean degree-two arc columns B (one row per pair, two singleton rows per point, and all other rows zero), B^TB=qI+J. The centered columns together with the all-ones vector have the same Gram data as the corresponding vectors of the rational factorization. Witt extension maps the columns to B while fixing the all-ones vector. This is a barrier to rational quadratic relaxation only; the imported rational factorization theorem and extension assumptions need independent source review.

#### Integral-local partial-incidence compatibility

For every integer q congruent to 3 mod 4 and prime p dividing q, the stronger candidate result is that an incidence Gram factorization over Z_p can have the entire prescribed Boolean B as its first q columns. Decompose Z_p^v orthogonally as the all-ones span and W=1-perp, since v is a p-adic unit. W has rank q(q+1), divisible by four, and determinant v in the difference basis, a unit square mod p. The classification of nondegenerate forms over odd finite fields and lifting to Z_p makes W hyperbolic. Write U for centered B and G=I_q-J_q/v. Then U^T U=qG; U has independent columns mod p by the singleton rows and zero rows. The reduced columns span a totally isotropic frame. Extend with dual isotropic vectors D mod p and lift the equations U^T D=I and D^T D=0. Explicitly the differential of these equations is surjective: variation along D controls U^T D, and variation along U controls the symmetric correction to D^T D (2 is a unit). Hensel lifting yields D over Z_p. Set C=U-(q/2)DG. Then C^T C=D^T D=0 and C^T D=I. The resulting hyperbolic direct summand admits the similitude C_i->C_i, D_i->qD_i, sending C+(1/2)DG to U. The source frame has Gram G, as do the centered coordinate vectors; G is unimodular. Matching the frames and their complements by integral orthogonal isometries (classification of unimodular odd-p forms), extend the similitude over the remaining hyperbolic summands. Act by q+1 on the all-ones span. This gives both Gram equations and both line sums, with the first q columns exactly B. The p-adic proof uses imported quadratic-form classification and Hensel lifting; no independent review or Lean replay. The finite modular witnesses in the accompanying scripts are explicitly non-Boolean outside B. They do not assert that a projective plane exists.

### C. Higher-order concurrency theorem (preceding result)

Let T be any odd-sized subset of the points of a genuine plane and L_T its odd secants. Write t_P for the number of odd secants through P. Over F_2 the two incidence operations compose to qI+J, so t_P is congruent to q times the indicator of membership in T plus 1. In particular, at every external point t_P is odd. Define N=v-|T|, M=sum of external t_P, and Gamma_r=sum of binomial(t_P,r) over external points. Then

$$
\Gamma_3\equiv (M-N)/2\pmod 8.
$$

Proof: for t=2a+1, binomial(t,3)-a=4a(a-1)(a+1)/3 is divisible by 8. Sum. This is a consequence of pointwise parity, not an independent strengthening of the complete parity equations. The occupancy polynomial F_T(X)=sum of X raised to t_P at external points is odd, and the coefficients of F_T(1+z) are the Gamma_r. This packages all higher concurrency moments into polynomial constraints, coupled across odd point subsets.

For an odd q and a q-point ordinary arc there are 2q tangents, two per selected point. External counts are N=q²+1, M=2q², and Gamma_3 is congruent to (q²-1)/2 modulo 8. At q=15 the two distributions {1:135,3:70,5:21} and {0:1,1:132,2:3,3:69,5:21} both have N=226, M=450, and second binomial moment 420; triple moments are 280 and 279. The second fails parity and the cubic congruence. Neither is a realizability claim. Replay covers 454 odd subsets in nine prime-order planes and 498 symbolic counterfixtures; see prior-replay.txt.

### D. Exact Boolean completion by cliques (preceding reduction)

Take a partial Boolean incidence matrix B with v rows and a selected set S of q columns. Assume each column has q+1 ones, each pair shares exactly one row, and each row trace T_l is a subset of S of size at most b. Distinct traces may be identical as sets (especially empty or singleton); rows remain distinct. Let G_B have the rows as vertices and connect distinct rows precisely if their traces are disjoint. For a row with trace size s, the s families of other rows meeting that trace are disjoint (two selected points determine a unique row), each has q members. Hence degree is q(q+1-s). The graph has (v-q)binomial(q+1,2) edges by summing degrees and using total trace size q(q+1).

A Boolean completion is equivalent to a decomposition of G_B into cliques K_(q+1): an external point gives such a clique, and each edge must appear once. Conversely a clique decomposition gives exactly v-q new columns C. Each row appears in degree/q cliques, and [B|C] has row sum q+1 and Gram AA^T=qI+J. This square matrix is invertible. Row sums and the Gram identity imply column sums q+1, then the reverse Gram identity; the Boolean matrix encodes a projective plane (for q>=2, the usual nondegeneracy follows from its parameters). Every clique in a genuine decomposition covers S, since each external point is joined to each selected point by one line. More generally this follows by counting: any clique has pairwise disjoint traces, so covers at most q selected points; a decomposition's total coverage is q(v-q) from the row degrees and trace counts, forcing equality for each clique.

Proposed linear modular certificate: D is the edge-by-clique incidence matrix; seek an edge weight lambda annihilating every clique mod m but with nonzero sum on all edges. This would obstruct Dw=1 with integral w, and hence Boolean completion. The following new result rules out that proposal for the unrestricted clique matrix.

### E. New theorem: universal-reservoir signed decomposition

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

#### Application to every fixed-degree trace graph

For the trace system in section D, let N0 be the number of empty rows, and let s_l denote trace sizes. Since sum s_l=q(q+1)=v-1,

$$
N_0=1+\sum_{s_l>0}(s_l-1)\ge 1+q(q-1)/b.
$$

Indeed sum s_l(s_l-1)=q(q-1), and s_l<=b. Empty rows are universal vertices. For fixed b and sufficiently large q, N0>=q+3=k+2. Every degree is divisible by q=k-1, and the total edge count is divisible by binomial(k,2). The signed-decomposition theorem therefore gives an integer solution Dw=1 for every such trace system, without assuming any projective plane exists. For any modulus m, multiplying by lambda proves that an unrestricted-clique modular certificate as proposed in section D is impossible. This is a universal negative result for that method, not a nonexistence result for planes. Signed coefficients may be negative, and cliques need not cover S. Do not conflate this theorem with the restricted matrix of saturated cliques.

### F. New theorem: nonnegative fractional saturated completion for ordinary arcs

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

### G. Replay, review boundaries and exact next action

The three earlier scripts are preserved byte-for-byte from the available conversation attachments; the new script independently verifies signed edge counts from its output and checks fractional marginals using exact rational arithmetic. See SHA256SUMS, prior-replay.txt and new-replay.txt. All four were rerun locally on 2026-12-05. NumPy is used by the two modular scripts (fixed small parameters with bounded exact int64 arithmetic); the concurrency and clique scripts use the Python standard library. The new signed replay used thirteen degree-two and degree-three synthetic trace systems, including q=6,10,12,15. Fractional formulas were checked for q=3..300. These are local author-side checks, not independent attestation or exhaustive geometric search. The scripts intentionally do not claim a genuine projective plane at composite orders. No historical unretained execution transcript is reconstructed.

Next action: restrict to saturated cliques and investigate their integer lattice, preserving the exact point-cover partition constraints. If that lattice also has an integral signed solution, proceed to integrality obstructions involving intersections between *different* candidate cliques (two external points must share exactly one line) or nonnegative integer certificates of higher degree. Test any proposed obstruction first on the explicit fractional witnesses and on actual prime-power planes. Do not repeat a search for unrestricted linear modular certificates. A decisive uniform result must exclude all trace systems of fixed degree at arbitrarily long intervals of orders, not merely degree two or a selected trace pattern. No such result is currently established. The new theorem and prior candidate results need independent specialist review, source/novelty audit, and applicable formal verification before mathematical promotion. No public claim of a solved Erdős problem, certification, or external priority is authorized.

**Follow-on, same research session:** `SATURATED_LATTICE_BARRIER.md` resolves the proposed restricted-lattice question negatively for the certificate method: a signed integer solution exists even with every clique saturated, for every fixed-degree trace system at sufficiently large orders. Its proof and an additional executed replay supersede the next-action sentence in section G. The next target is nonlinear integer incompatibility, not any further search for linear modular clique-lattice certificates.

---

## The saturated integer clique lattice is also unobstructed

2026-12-05 follow-on to RESEARCH_RECORD.md, section G. **UNCERTIFIED CANDIDATE PROOF.** This is a method-elimination theorem for synthetic partial incidence data; no projective-plane existence or Erdős #665 resolution is claimed. It supersedes the earlier proposed next action of searching the saturated linear clique lattice.

### Theorem and hypotheses

Let q>=2, and let B be a partial Boolean incidence system with v=q²+q+1 distinct rows whose traces are subsets of a q-point set S. Every selected point is in exactly q+1 traces, and every pair of distinct selected points is in exactly one trace. Let b be the maximum trace size, Z the number of empty traces, and suppose Z>=max(2b-1,b+2). Define G_B as in section D of RESEARCH_RECORD.md. A saturated clique has q+1 pairwise disjoint traces whose union is S. Let D_sat be the edge-incidence matrix of all saturated cliques.

**Claim:** the all-ones edge vector belongs to the integer column lattice of D_sat. Thus no edge weight annihilating every saturated clique modulo any modulus can have nonzero sum on all edges. This does not supply nonnegative integer coefficients.

For every fixed b>=2 and sufficiently large q the empty-trace hypothesis follows from Z>=1+q(q-1)/b, established in section E of RESEARCH_RECORD.md. The theorem therefore applies uniformly to every admissible trace system of fixed degree, including at composite and Bruck–Ryser-forbidden orders. This is a stronger barrier than unrestricted clique-lattice membership and is independent of the imported embedding theorem.

### 1. Nonempty partitions admit all required signed moments

Write V for the nonempty rows and E for the Z empty rows; put k=q+1, N=q²+1, and m_r=k-|T_r| for r in V. Each selected point i has at least two distinct singleton rows: the nonsingleton rows through i partition the other q-1 selected points, so there are at most q-1 such rows out of q+1. Choose one baseline singleton row p_i per point. The baseline partition P0 consists of the q chosen rows. A move indexed by any nonbaseline nonempty row r replaces the baseline rows of all points in T_r by r. Any family of moves with pairwise disjoint traces defines a partition of S. Each move of size s reduces the number of nonempty rows by s-1. A partition with at most two moves can always be filled with empty rows to a saturated k-clique, because at most 2b-1 empty rows are required.

Let z_P be the Boolean row vector of a partition P restricted to V. If I is the compatible move family, then z_P=z_P0+sum of delta_r over r in I, where delta_r=z_Pr-z_P0 and Pr is the one-move partition. The coordinate for a nonbaseline row is its move indicator. For each compatible pair r,t of nonbaseline rows let P_rt be the two-move partition.

Take the following signed sum of partitions (brackets now denote a unit weight at a partition):

$$
N[P_0]+\sum_r m_r([P_r]-[P_0])+\sum_{\{r,t\}\text{ compatible}}([P_{rt}]-[P_r]-[P_t]+[P_0]).
$$

It has total weight N, nonbaseline single-row counts m_r, and every distinct compatible nonbaseline pair has count one, with incompatible pairs having zero. This follows directly by applying each single or pair indicator to the sum; no denominator appears.

We verify that baseline row counts and pair counts are forced by these moments. Every partition has exactly one row through each selected point. In the target moment matrix Q on V, set Q_rr=m_r and Q_rt=1 when distinct traces are disjoint, zero otherwise. For every selected point i,

$$
\sum_{r:i\in T_r}m_r=N.
$$

Indeed the trace sizes through i sum to (q+1)+(q-1)=2q. For any r in V we also have

$$
\sum_{t:i\in T_t}Q_{rt}=m_r.
$$

If i belongs to T_r, only the diagonal term survives. Otherwise exactly |T_r| rows through i meet T_r, all distinct by uniqueness of selected-pair incidences, leaving q+1-|T_r| disjoint rows. The signed partition sum obeys the same point-cover identities. These determine the missing singleton counts by subtraction, then baseline/nonbaseline pairs, then baseline/baseline pairs. Hence all desired moments are attained. In particular each nonempty row r appears with signed multiplicity m_r, and each required nonempty-nonempty edge appears once.

Fill each partition in this sum with any suitable number of distinct empty rows. We now have a signed integer sum of saturated cliques, with exactly correct nonempty-nonempty edge weights. Let x denote the target minus current weighted edge vector. Our next two steps eliminate x.

### 2. Empty-row swaps repair mixed edges

For every nonempty row r, the total residual over all its empty neighbors is zero: all its nonempty edge weights are already correct, and the total signed degree contributed by the initial cliques is q m_r, the target degree.

Fix an empty row a, and write c_r=x_(r,a) for the mixed residual over nonempty rows. For any selected point i the sum of c_r over r with i in T_r equals q+1 minus the current signed number of cliques containing a. This is independent of i, because every clique is saturated. Denote the common integer by h. Then the vector c is an integer combination of partition vectors:

$$
c=h z_{P_0}+\sum_{r\text{ nonbaseline}}c_r(z_{P_r}-z_{P_0}).
$$

Proof: both sides agree on every nonbaseline row, and the sums over rows through any point agree; the single remaining baseline coordinate at that point therefore agrees too.

Choose one pivot empty row a*. For any partition P among P0 and the single-move partitions, let f=k-|P|. Here 1<=f<=b. Choose f-1 other empty rows avoiding a and a*. The difference of the two saturated cliques with these common empty rows and with either a or a* has mixed edge vector z_P times (e_a-e_a*). It does not change nonempty-nonempty edges. It may change empty-empty edges. Such fillers exist since Z>=b+1. Apply the integer combination above to correct the entire mixed column at a while shifting its opposite to a*. Repeat over all a except a*. Mixed residual row sums remain zero, so the pivot residual also vanishes.

After this step only empty-empty residual edges remain. Each empty row a now has exactly q+1 signed clique appearances: sum its mixed edges through any selected point i, and use saturation. Its total signed degree is q(q+1), the target degree. Thus the residual on the complete graph on E has all vertex degrees zero.

### 3. Four-edge switches repair the empty graph

There is at least one nonsingleton trace, since q>=2 and selected pairs have to occur. Fix its one-move partition P, which needs f=|T_r|>=2 empty rows. For any four distinct empty rows u,v,a,b, choose a common set F of f-2 other empty rows. Such a set exists by Z>=b+2. Four saturated cliques give the switch

$$
[P\cup F\cup\{u,v\}]-[P\cup F\cup\{u,b\}]-[P\cup F\cup\{a,v\}]+[P\cup F\cup\{a,b\}].
$$

The notation now denotes the edge-incidence vector of a clique, not a partition weight. All nonempty and mixed edges cancel; the remaining vector is exactly e_uv-e_ub-e_av+e_ab.

These switches span the entire integer zero-degree edge lattice of a complete graph on at least four vertices. To see this, fix two anchor vertices a,b and use the displayed switch to clear every edge among the other vertices. At each other vertex u its remaining edges to a and b sum to zero. Summing the two anchor-degree equations gives twice the residual edge ab equal to zero, hence ab is zero and the weights at the a-star sum to zero. Switches involving a,b and two other vertices transfer one unit between these star weights, clearing them all. This proof uses integers, including the fact that an integer with twice its value zero is zero; no division of coefficients is required.

Using the saturated-clique realization of each switch clears the empty residual and preserves all earlier correct edge weights. The resulting signed integer combination of saturated cliques equals the all-ones edge vector. This proves the claim.

### 4. Evidence and consequence

The accompanying erdos665_saturated_lattice.py implements all three phases and directly recomputes edge counts and saturation from the final signed output. The file saturated-replay.txt records its actual local run on 18 synthetic trace systems of degrees 2 through 6, including q=6,10,12,15, and degree-two q=3 where the earlier unrestricted-reservoir threshold is unnecessary. All signed edge sums equal one, and all cliques cover the selected points. Negative coefficients occur; no genuine geometric completion is implied. These are author-side computational checks, not independent certification. The proof above is independent of those finite checks.

**Decisive methodological result:** even preserving the full selected-point covering constraint, the signed integer lattice has no modular obstruction of the proposed linear kind for any fixed degree at all sufficiently large orders. Searching for higher moduli or using a different basis of this same lattice cannot rescue that approach. Section F of RESEARCH_RECORD.md also gives a nonnegative rational completion in the ordinary-arc case. The two relaxations are distinct: we do not claim a nonnegative integer completion, nor nonnegative rational completion of every trace system.

**Next mathematical objective:** characterize higher-degree integer certificates that distinguish nonnegative integer clique multiplicities from signed integer or nonnegative rational solutions. In an actual decomposition, distinct selected cliques may share at most one row; clique incompatibilities create quadratic constraints. Use these joint incidence constraints and integer nonnegativity, not another linear modular search. A valid uniform obstruction must exclude all fixed-degree trace systems in arbitrarily long intervals of orders. No such obstruction has been proved. Independent specialist review, source and novelty audit, and formal verification remain outstanding for all candidate theorems in this archive. No claim promotion.

---

## Reproducibility appendices

The following are the verbatim contents of the five replay scripts, three executed output logs and the SHA-256 manifest in the original archive. Save the scripts with the indicated names in a common directory; the saturated script imports the clique-barrier script. The two modular scripts require NumPy. All are author-side evidence and are not independent attestations. The standalone manuscripts referenced in the checksum file are available at the immutable archive commit above.

### erdos665_clique_barrier.py

```python
"""Exact signed clique decompositions and saturated fractional moment checks.
All input trace systems are synthetic, not alleged projective planes.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import comb


def edge(a, b):
    return tuple(sorted((a, b)))


def traces(q, triple=False):
    pairs = list(combinations(range(q), 2))
    if triple:
        pairs = [p for p in pairs if not set(p) <= {0, 1, 2}]
        pairs.append((0, 1, 2))
    counts = Counter(x for t in pairs for x in t)
    rows = [frozenset(t) for t in pairs]
    rows += [frozenset([x]) for x in range(q) for _ in range(q+1-counts[x])]
    rows += [frozenset()] * (q*q+q+1-len(rows))
    assert all(sum(x in t for t in rows) == q+1 for x in range(q))
    assert all(sum({x,y} <= t for t in rows) == 1 for x,y in combinations(range(q),2))
    return rows


def signed_decompose(rows, k):
    v = len(rows)
    R = tuple(i for i,t in enumerate(rows) if not t)[:k+2]
    assert len(R) == k+2
    O = sorted(set(range(v))-set(R))
    E = { (a,b) for a,b in combinations(range(v),2) if not rows[a]&rows[b] }
    target = Counter(dict.fromkeys(E,1))
    x = target.copy()
    w = Counter()
    def apply(C, c):
        if not c: return
        C = tuple(sorted(C))
        assert len(C) == len(set(C)) == k
        w[C] += c
        for e in combinations(C,2):
            assert e in E
            x[e] -= c
    a,b = R[:2]
    F0 = R[2:k]
    for u,vv in combinations(O,2):
        c=x[edge(u,vv)]
        if c:
            apply(F0+(u,vv),c); apply(F0+(u,b),-c)
            apply(F0+(a,vv),-c); apply(F0+(a,b),c)
    assert all(x[edge(u,vv)]==0 for u,vv in combinations(O,2))
    for u in O:
        tot=sum(x[edge(u,r)] for r in R)
        assert tot%(k-1)==0
        apply((u,)+R[:k-1],tot//(k-1))
        pivot=R[-1]
        for a in R[:-1]:
            c=x[edge(u,a)]
            F1=tuple(r for r in R if r not in (a,pivot))[:k-2]
            apply((u,a)+F1,c); apply((u,pivot)+F1,-c)
        assert all(x[edge(u,r)]==0 for r in R)
    W,rem=divmod(sum(x[edge(a,b)] for a,b in combinations(R,2)),comb(k,2))
    assert rem==0
    d={a:sum(x[edge(a,b)] for b in R if b!=a) for a in R}
    assert all(z%(k-1)==0 for z in d.values())
    coeff={(a,b):x[edge(a,b)]+W-(d[a]+d[b])//(k-1) for a,b in combinations(R,2)}
    for (a,b),c in coeff.items():
        apply(tuple(r for r in R if r not in (a,b)),c)
    assert not any(x.values())
    # Independent direct recomputation from the signed output.
    got=Counter()
    for C,c in w.items():
        if c:
            for e in combinations(C,2): got[e]+=c
    assert {e:c for e,c in got.items() if c} == dict(target)
    return len(E),sum(c>0 for c in w.values()),sum(c<0 for c in w.values())


def fractional(q):
    N=q*q+1
    if q%2:
        n={1:(5*q*q-4*q+15)//8,3:(q-1)*(q+5)//4,5:(q-1)*(q-3)//8}
    else:
        n={0:(q*q-2*q+4)//4,2:q*(q+2)//2,4:q*(q-2)//4}
    assert all(c>=0 and (not c or 0<=t<=q) and t%2==q%2 for t,c in n.items())
    assert sum(n.values())==N
    E=lambda f:sum((F(c,N)*f(t) for t,c in n.items()),F(0))
    assert E(lambda t:t)==F(2*q*q,N)
    assert E(lambda t:t*(t-1))==F(4*q*(q-1),N)
    assert E(lambda t:F(t*(t-1),4*q*(q-1)))==F(1,N)
    if q>=3:
        assert E(lambda t:F(t*(q-t),2*q*(q-1)*(q-2)))==F(1,N)
    if q>=4:
        assert E(lambda t:F((q-t)*(q-t-2),q*(q-1)*(q-2)*(q-3)))==F(1,N)
    assert E(lambda t:F(t,2*q))==F(q,N)
    assert E(lambda t:F(q-t,q*(q-1)))==F(q-1,N)
    # Empty-row pair marginal, mixed marginals: evaluate directly, not by degree balance.
    Z=(q*q-q+2)//2
    fill=lambda t:(q+2-t)//2
    assert E(lambda t:F(t*fill(t),2*q*Z))==F(1,N)
    assert E(lambda t:F((q-t)*fill(t),q*(q-1)*Z))==F(1,N)
    assert E(lambda t:F(fill(t)*(fill(t)-1),Z*(Z-1)))==F(1,N)
    return n

if __name__=='__main__':
    for q in (4,5,6,7,10,12,15):
        for triple in (False,True):
            rows=traces(q,triple)
            if sum(not t for t in rows)<q+3: continue
            print('SIGNED',q,'degree',max(map(len,rows)),signed_decompose(rows,q+1))
    for q in range(3,301):
        fractional(q)
    print('FRACTIONAL exact all pair types and integer orbit totals: q=3..300 PASS')
    print('q=15 orbit counts',fractional(15))
```

### erdos665_concurrency.py

```python
"""Exact checks of the concurrency congruence, plus a moment-only counterfixture.
No external packages. The tested planes are PG(2,p), p prime.
"""
from itertools import product, combinations
from collections import Counter
from math import comb
from random import Random

def plane(p):
    V=[(1,a,b) for a,b in product(range(p),repeat=2)]+[(0,1,a) for a in range(p)]+[(0,0,1)]
    lines=[frozenset(i for i,x in enumerate(V) if sum(a*b for a,b in zip(l,x))%p==0) for l in V]
    assert len(V)==p*p+p+1 and all(len(l)==p+1 for l in lines)
    return V,lines

def check(q, lines, T, explicit=False):
    L=[l for l in lines if len(l&T)%2]
    t=[sum(x in l for l in L) for x in range(len(lines))]
    for x,tx in enumerate(t): assert tx%2==(len(T)+q*(x in T))%2
    ext=[t[x] for x in range(len(lines)) if x not in T]
    M=sum(ext); N=len(ext)
    assert M==(q+1)*len(L)-sum(t[x] for x in T)
    assert (M-N)%2==0
    C3=sum(comb(a,3) for a in ext)
    assert (C3-(M-N)//2)%8==0
    if explicit:
        C3_direct=0
        for a,b,c in combinations(L,3):
            C3_direct+=bool((a&b&c)-T)
        assert C3_direct==C3
    return C3, (M-N)//2%8

def counterfixture(q):
    assert q>=5 and q%2
    n5=(q*q-4*q+3)//8
    n3=(q*q+4*q-5)//4
    n1=q*q+1-n3-n5
    N=Counter({1:n1,3:n3,5:n5})
    M=N.copy(); M.update({0:1,1:-3,2:3,3:-1})
    assert all(n>=0 for n in M.values())
    def moments(C): return tuple(sum(n*comb(t,k) for t,n in C.items()) for k in range(4))
    a,b=moments(N),moments(M)
    assert a[:3]==b[:3]==(q*q+1,2*q*q,2*q*(q-1))
    assert (a[3]-(q*q-1)//2)%8==0
    assert (b[3]-(q*q-1)//2)%8==7
    return a,b

if __name__=='__main__':
    rng=Random(665)
    total=0
    for q in [2,3,5,7,11,13,17,19,23]:
        V,L=plane(q)
        # q points on an affine parabola in homogeneous coordinates
        S={V.index((1,a,a*a%q)) for a in range(q)}
        assert max(len(l&S) for l in L)<=2
        subsets=[{x} for x in S]
        if q<=7: subsets += [set(t) for k in range(3,q+1,2) for t in combinations(sorted(S),k)]
        else: subsets += [set(rng.sample(sorted(S),rng.randrange(1,q+1,2))) for _ in range(30)]
        # Also test arbitrary odd sets, not just arcs.
        subsets += [set(rng.sample(range(len(V)),rng.randrange(1,len(V)+1,2))) for _ in range(15)]
        for i,T in enumerate(subsets): check(q,L,T,explicit=(q<=5 and i<3))
        total+=len(subsets)
        print(f'PG(2,{q}): {len(subsets)} odd subsets passed')
    for q in range(5,1000,2): counterfixture(q)
    a,b=counterfixture(15)
    print(f'Total geometric cases: {total}; 498 symbolic-moment counterfixtures passed')
    print('q=15 valid moments+congruence:',a,'mutated:',b)
```

### erdos665_local_relaxation.py

```python
"""Exact modular witnesses for the non-Boolean incidence relaxation, q=15."""
import numpy as np
from math import prod

def witness(q,p,e):
    M=p**e; v=q*q+q+1; m=v-1
    assert q%4==3 and q%p==0
    I=np.eye(v,dtype=np.int64); one=np.ones(v,dtype=np.int64)
    def inv(a): return pow(int(a)%M,-1,M)
    def refl(d): return (I-2*inv(d@d)*np.outer(d,d))%M
    root=next(r for r in range(M) if r%p==p-1 and (r*r-v)%M==0)
    d=one.copy(); d[-1]-=root; H=refl(d)
    assert np.array_equal(H@one%M, (I[:,-1]*root)%M)
    a,b=next((a,b) for a in range(M) for b in range(M) if (a*a+b*b+1)%M==0)
    E=np.array([[1,0,inv(2),0],[0,1,0,inv(2)],[a,-b,-a*inv(2),b*inv(2)],[b,a,-b*inv(2),-a*inv(2)]],dtype=np.int64)%M
    G=np.roll(np.eye(4,dtype=np.int64),2,axis=0)
    assert np.array_equal(E.T@E%M,G)
    T=(E@np.diag([q,q,1,1])@G@E.T)%M
    B=np.zeros((v,v),dtype=np.int64)
    for j in range(0,m,4): B[j:j+4,j:j+4]=T
    B[-1,-1]=q+1
    A=(H@B@H)%M
    rng=np.random.default_rng(665)
    x=np.zeros(v,dtype=np.int64); x[:q]=1
    y=np.zeros(v,dtype=np.int64); y[:2*q]=1; y[2*q:2*q+q*(q-1)//2]=2
    target=(q*I+1)%M
    assert y.sum()==q*(q+1) and y@y==2*q*q
    for _ in range(100):
        Ap=A[:,rng.permutation(v)]; u=Ap@x%M
        if np.any(u%p): break
    else: raise AssertionError('column search')
    for _ in range(100):
        Ar=Ap[rng.permutation(v),:]; u=Ar@x%M
        if (u@y)%p: break
    else: raise AssertionError('row search')
    A=refl(u-y)@Ar%M
    verify(A,x,y,q,M)
    return A,x,y,M

def verify(A,x,y,q,M):
    v=len(x); I=np.eye(v,dtype=np.int64); one=np.ones(v,dtype=np.int64)
    target=(q*I+1)%M
    assert np.array_equal(A@A.T%M,target) and np.array_equal(A.T@A%M,target)
    assert np.array_equal(A@one%M,((q+1)*one)%M) and np.array_equal(A.T@one%M,((q+1)*one)%M)
    assert np.array_equal(A@x%M,y%M) and np.array_equal(A.T@y%M,q*(x+one)%M)
    print(f'q={q}, modulus={M}, dimension={v}, non-Boolean entries={np.count_nonzero((A!=0)&(A!=1))}: all identities passed')

if __name__=='__main__':
    q=15
    A,x,y,M=witness(q,3,3); B,xx,yy,N=witness(q,5,3)
    assert np.array_equal(x,xx) and np.array_equal(y,yy)
    C=(A+M*((B-A)*pow(M,-1,N)%N))%(M*N)
    verify(C,x,y,q,M*N)
```

### erdos665_partial_incidence.py

```python
"""Modular q-arc-frame completion over prime powers, with the full Boolean arc
columns prescribed. A witness of a relaxation only; NOT a projective plane.
"""
import numpy as np
from itertools import combinations

def complete(q,p,e):
    M=p**e; v=q*q+q+1; n=v-1; t=q
    assert q%4==3 and q%p==0
    I=np.eye(v,dtype=np.int64); one=np.ones(v,dtype=np.int64)
    def inv(x):return pow(int(x)%M,-1,M)
    def invp(x):return pow(int(x)%p,-1,p)
    def refl(d):return (np.eye(len(d),dtype=np.int64)-2*inv(d@d)*np.outer(d,d))%M
    root=next(r for r in range(M) if r%p==p-1 and (r*r-v)%M==0)
    d=one.copy(); d[-1]-=root; H=refl(d)
    assert np.array_equal(H@one%M,I[:,-1]*root%M)
    B=np.zeros((v,t),dtype=np.int64)
    row=0
    for i,j in combinations(range(t),2):B[row,i]=B[row,j]=1;row+=1
    for i in range(t): B[row:row+2,i]=1;row+=2
    assert np.array_equal(B.T@B,q*np.eye(t,dtype=np.int64)+1)
    U=(H@B%M)[:-1,:]
    X=H[:-1,:t].copy()  # centered standard source columns in W coordinates
    G=X.T@X%M
    assert np.array_equal(U.T@U%M,q*G%M)
    # D dual to U: find invertible minor of U.T, row reduce over mod p.
    R=U.T.copy()%p; idx=[]
    for col in range(n):
        k=len(idx); piv=next((i for i in range(k,t) if R[i,col]),None)
        if piv is None:continue
        R[[k,piv]]=R[[piv,k]]; R[k]=R[k]*invp(R[k,col])%p
        for i in range(t):
            if i!=k:R[i]=(R[i]-R[i,col]*R[k])%p
        idx.append(col)
        if len(idx)==t:break
    assert len(idx)==t
    F=np.hstack([U[idx,:].T.copy(),np.eye(t,dtype=np.int64)])%M
    for k in range(t):
        piv=next(i for i in range(k,t) if F[i,k]%p)
        F[[k,piv]]=F[[piv,k]];F[k]=F[k]*inv(F[k,k])%M
        for i in range(t):
            if i!=k:F[i]=(F[i]-F[i,k]*F[k])%M
    D=np.zeros((n,t),dtype=np.int64);D[idx,:]=F[:,t:]
    assert np.array_equal(U.T@D%M,np.eye(t,dtype=np.int64))
    # Make dual isotropic modulo p, then lift the two equations simultaneously.
    D=(D-U@((inv(2)*(D.T@D%p))%p))%M
    for k in range(1,e):
        pk=p**k; E=(U.T@D-np.eye(t,dtype=np.int64))%(pk*p); F=D.T@D%(pk*p)
        assert np.all(E%pk==0) and np.all(F%pk==0)
        Y=-(E//pk)%p; Z=(-inv(2)*(F//pk))%p
        D=(D+pk*((D@Y+U@Z)%p))%M
    assert np.array_equal(U.T@D%M,np.eye(t,dtype=np.int64)) and not np.any(D.T@D%M)
    C=(U-D@(q*inv(2)*G%M))%M
    assert not np.any(C.T@C%M) and np.array_equal(C.T@D%M,np.eye(t,dtype=np.int64))
    # Canonical hyperbolic basis in W, one explicit 4-dimensional block at a time.
    a,b=next((a,b) for a in range(M) for b in range(M) if (a*a+b*b+1)%M==0)
    E=np.array([[1,0,inv(2),0],[0,1,0,inv(2)],[a,-b,-a*inv(2),b*inv(2)],[b,a,-b*inv(2),-a*inv(2)]],dtype=np.int64)%M
    Eh=np.zeros((n,n),dtype=np.int64)
    for j in range(0,n,4):Eh[j:j+4,j:j+4]=E
    ci=[j+i for j in range(0,n,4) for i in (0,1)];di=[j+i for j in range(0,n,4) for i in (2,3)]
    P=Eh[:,ci]; Q=Eh[:,di];
    assert np.array_equal(P.T@Q%M,np.eye(n//2,dtype=np.int64)) and not np.any(P.T@P%M) and not np.any(Q.T@Q%M)
    # Map ordered orthogonal unit-norm frames by reflections (working modulo p^e).
    def map_orthogonal(A,B):
        A=A.copy()%M; B=B.copy()%M; O=np.eye(n,dtype=np.int64)
        for j in range(A.shape[1]):
            x=A[:,j];y=B[:,j]; assert (x@x-y@y)%M==0 and (x@x)%p!=0
            d=(x-y)%M
            if (d@d)%p==0:
                d=(x+y)%M; assert (d@d)%p
                # Reflect x to -y, then -y to y.
                ds=[d,y]
            else:ds=[d]
            for d in ds:
                f=2*inv(d@d)%M
                A=(A-np.outer(d,(f*(d@A%M))%M))%M
                O=(O-np.outer(d,(f*(d@O%M))%M))%M
            assert np.array_equal(A[:,:j+1],B[:,:j+1])
        assert np.array_equal(O.T@O%M,np.eye(n,dtype=np.int64))
        return O
    O=map_orthogonal(np.hstack([P[:,:t]+Q[:,:t],P[:,:t]-Q[:,:t]]),np.hstack([C+D,C-D]))
    # A q-similitude: scale Q by q, leave P unchanged.
    T=(P@Q.T+q*Q@P.T)%M
    Z=(P[:,:t]+Q[:,:t]@(inv(2)*G%M))%M
    assert np.array_equal(Z.T@Z%M,G)
    assert np.array_equal(O@T@Z%M,U)
    # Diagonalize the unimodular source Gram frame with common basis operations.
    F=X.copy()%M; J=Z.copy()%M
    for k in range(t):
        pivot=next((i for i in range(k,t) if (F[:,i]@F[:,i])%p),None)
        if pivot is None:
            i,j=next((i,j) for i in range(k,t) for j in range(i+1,t) if (F[:,i]@F[:,j])%p)
            F[:,i]=(F[:,i]+F[:,j])%M;J[:,i]=(J[:,i]+J[:,j])%M;pivot=i
        F[:,[k,pivot]]=F[:,[pivot,k]];J[:,[k,pivot]]=J[:,[pivot,k]]
        u=F[:,k]; coeff=(inv(u@u)*(u@F[:,k+1:]%M))%M
        F[:,k+1:]=(F[:,k+1:]-np.outer(u,coeff))%M
        J[:,k+1:]=(J[:,k+1:]-np.outer(J[:,k],coeff))%M
    V=map_orthogonal(F,J)
    assert np.array_equal(V@X%M,Z)
    L=np.zeros((v,v),dtype=np.int64);L[:-1,:-1]=O@T@V%M;L[-1,-1]=q+1
    A=H@L@H%M
    verify(A,B,q,M)
    return A,B,M

def verify(A,B,q,M):
    v=len(A); target=(q*np.eye(v,dtype=np.int64)+1)%M
    assert np.array_equal(A.T@A%M,target) and np.array_equal(A@A.T%M,target)
    assert np.all(A.sum(axis=0)%M==(q+1)%M) and np.all(A.sum(axis=1)%M==(q+1)%M)
    assert np.array_equal(A[:,:q],B)
    assert np.all(B.sum(axis=1)<=2)
    print(f'q={q}, modulus={M}: both Gram equations, both sum equations, {q*v} prescribed Boolean entries and degree-two arc verified; non-Boolean entries={np.count_nonzero((A!=0)&(A!=1))}')

if __name__=='__main__':
    q=15
    A,B,M=complete(q,3,3); C,D,N=complete(q,5,3)
    assert np.array_equal(B,D)
    F=(A+M*((C-A)*pow(M,-1,N)%N))%(M*N)
    verify(F,B,q,M*N)
```

### erdos665_saturated_lattice.py

```python
"""Construct signed INTEGER decompositions using ONLY saturated cliques.
Inputs are synthetic partial incidence systems, NOT projective planes.
"""
from collections import Counter
from itertools import combinations
from erdos665_clique_barrier import traces, edge


def verify_partial(rows, q):
    assert len(rows) == q*q+q+1
    assert all(t <= frozenset(range(q)) for t in rows)
    assert all(sum(i in t for t in rows)==q+1 for i in range(q))
    assert all(sum({i,j} <= t for t in rows)==1 for i,j in combinations(range(q),2))


def saturated_decompose(rows, q):
    verify_partial(rows,q)
    k=q+1; N=q*q+1; v=len(rows); b=max(map(len,rows))
    E=tuple(i for i,t in enumerate(rows) if not t)
    V=tuple(i for i,t in enumerate(rows) if t)
    assert len(E)>=max(2*b-1,b+2)
    P0=tuple(next(r for r in V if rows[r]=={i}) for i in range(q))
    M=tuple(r for r in V if r not in P0)
    target={(r,s):1 for r,s in combinations(range(v),2) if not rows[r]&rows[s]}
    w=Counter(); residual=Counter(target)
    def partition(*moves):
        used=frozenset().union(*(rows[r] for r in moves))
        assert len(used)==sum(len(rows[r]) for r in moves)
        return tuple(r for r in P0 if not rows[r]&used)+moves
    def apply(P,fill,c):
        if not c: return
        C=tuple(sorted(P+tuple(fill)))
        assert len(C)==len(set(C))==k
        assert sum(len(rows[r]) for r in C)==q
        assert frozenset().union(*(rows[r] for r in C))==frozenset(range(q))
        w[C]+=c
        for e in combinations(C,2):
            assert e in target
            residual[e]-=c
    def init(P,c):
        apply(P,E[:k-len(P)],c)
    # Phase 1: all nonempty pair margins and diagonal counts by degree-two Mobius differences.
    m={r:k-len(rows[r]) for r in V}
    init(P0,N)
    for r in M:
        init(partition(r),m[r]); init(P0,-m[r])
    for r,s in combinations(M,2):
        if not rows[r]&rows[s]:
            init(partition(r,s),1); init(partition(r),-1)
            init(partition(s),-1); init(P0,1)
    assert sum(w.values())==N
    assert all(residual[edge(r,s)]==0 for r,s in combinations(V,2))
    for r in V:
        assert sum(c for C,c in w.items() if r in C)==m[r]
    assert all(sum(residual[edge(r,a)] for a in E)==0 for r in V)
    # Phase 2: all mixed edges, via signed partition-span corrections.
    p=E[-1]
    def swap(P,a,c):
        f=k-len(P)
        common=tuple(r for r in E if r not in (a,p))[:f-1]
        assert len(common)==f-1
        apply(P,common+(a,),c); apply(P,common+(p,),-c)
    for a in E[:-1]:
        c={r:residual[edge(r,a)] for r in V}
        h=[sum(c[r] for r in V if i in rows[r]) for i in range(q)]
        assert len(set(h))==1
        # c = h*z0 + sum c[r]*(z_Pr-z0). Aggregate z0 coefficient.
        swap(P0,a,h[0]-sum(c[r] for r in M))
        for r in M:
            swap(partition(r),a,c[r])
        assert all(residual[edge(r,a)]==0 for r in V)
    assert all(residual[edge(r,a)]==0 for r in V for a in E)
    assert all(sum(residual[edge(a,d)] for d in E if d!=a)==0 for a in E)
    # Phase 3: zero-degree complete-graph residual via four-edge switches.
    r=next(r for r in M if len(rows[r])>=2)
    P=partition(r); f=k-len(P)
    def switch(u,vv,a,b,c):
        common=tuple(d for d in E if d not in (u,vv,a,b))[:f-2]
        assert len(common)==f-2 and len({u,vv,a,b})==4
        apply(P,common+(u,vv),c); apply(P,common+(u,b),-c)
        apply(P,common+(a,vv),-c); apply(P,common+(a,b),c)
    a,b=E[:2]; O=E[2:]
    for u,vv in combinations(O,2):
        switch(u,vv,a,b,residual[edge(u,vv)])
    assert all(residual[edge(u,vv)]==0 for u,vv in combinations(O,2))
    assert residual[edge(a,b)]==0
    p=O[-1]
    for u in O[:-1]:
        # e_ua - e_ub - e_pa + e_pb
        switch(u,a,p,b,residual[edge(u,a)])
    assert not any(residual.values())
    # Independent direct edge and saturation replay of the final signed output.
    got=Counter(); total=0
    for C,c in w.items():
        if not c: continue
        assert len(C)==q+1 and sum(len(rows[r]) for r in C)==q
        assert frozenset().union(*(rows[r] for r in C))==frozenset(range(q))
        total+=c
        for e in combinations(C,2): got[e]+=c
    assert total==N
    assert {e:c for e,c in got.items() if c}==target
    return len(target),len(E),sum(c>0 for c in w.values()),sum(c<0 for c in w.values())


def multitraces(q,groups):
    """Replace cliques of selected pairs by higher traces, preserving exact partial axioms."""
    G=[frozenset(g) for g in groups]
    assert all(len(a&b)<=1 for a,b in combinations(G,2))
    rows=[frozenset(p) for p in combinations(range(q),2) if not any(set(p)<=g for g in G)]+G
    rows += [frozenset([i]) for i in range(q) for _ in range(q+1-sum(i in t for t in rows))]
    rows += [frozenset()]*(q*q+q+1-len(rows))
    return rows

if __name__=='__main__':
    for q in (3,4,5,6,7,10,12,15):
        for triple in (False,True):
            rows=traces(q,triple)
            if sum(not t for t in rows)<max(2*max(map(len,rows))-1,max(map(len,rows))+2): continue
            print('SATURATED',q,'degree',max(map(len,rows)),saturated_decompose(rows,q))
    for q,G in [(7,[(0,1,2,3),(3,4,5,6)]),(10,[(0,1,2,3,4),(4,5,6,7,8)]),(12,[(0,1,2,3,4,5),(5,6,7,8,9,10)])]:
        rows=multitraces(q,G)
        print('SATURATED',q,'degree',max(map(len,rows)),saturated_decompose(rows,q))
    print('All exact signed integer saturated-clique edge marginals verified.')
```

### new-replay.txt

```text
SIGNED 4 degree 2 (170, 132, 47)
SIGNED 5 degree 2 (390, 346, 82)
SIGNED 5 degree 3 (390, 344, 84)
SIGNED 6 degree 2 (777, 712, 126)
SIGNED 6 degree 3 (777, 712, 125)
SIGNED 7 degree 2 (1400, 1310, 176)
SIGNED 7 degree 3 (1400, 1307, 181)
SIGNED 10 degree 2 (5555, 5366, 374)
SIGNED 10 degree 3 (5555, 5363, 379)
SIGNED 12 degree 2 (11310, 11035, 546)
SIGNED 12 degree 3 (11310, 11032, 551)
SIGNED 15 degree 2 (27120, 26686, 864)
SIGNED 15 degree 3 (27120, 26683, 869)
FRACTIONAL exact all pair types and integer orbit totals: q=3..300 PASS
q=15 orbit counts {1: 135, 3: 70, 5: 21}
```

### prior-replay.txt

```text
=== erdos665_concurrency.py ===
PG(2,2): 17 odd subsets passed
PG(2,3): 19 odd subsets passed
PG(2,5): 31 odd subsets passed
PG(2,7): 79 odd subsets passed
PG(2,11): 56 odd subsets passed
PG(2,13): 58 odd subsets passed
PG(2,17): 62 odd subsets passed
PG(2,19): 64 odd subsets passed
PG(2,23): 68 odd subsets passed
Total geometric cases: 454; 498 symbolic-moment counterfixtures passed
q=15 valid moments+congruence: (226, 450, 420, 280) mutated: (226, 450, 420, 279)
=== erdos665_local_relaxation.py ===
q=15, modulus=27, dimension=241, non-Boolean entries=54903: all identities passed
q=15, modulus=125, dimension=241, non-Boolean entries=57834: all identities passed
q=15, modulus=3375, dimension=241, non-Boolean entries=58079: all identities passed
=== erdos665_partial_incidence.py ===
q=15, modulus=27: both Gram equations, both sum equations, 3615 prescribed Boolean entries and degree-two arc verified; non-Boolean entries=50370
q=15, modulus=125: both Gram equations, both sum equations, 3615 prescribed Boolean entries and degree-two arc verified; non-Boolean entries=54033
q=15, modulus=3375: both Gram equations, both sum equations, 3615 prescribed Boolean entries and degree-two arc verified; non-Boolean entries=54455
```

### saturated-replay.txt

```text
SATURATED 3 degree 2 (60, 4, 21, 9)
SATURATED 4 degree 2 (170, 7, 78, 29)
SATURATED 4 degree 3 (170, 6, 79, 29)
SATURATED 5 degree 2 (390, 11, 221, 54)
SATURATED 5 degree 3 (390, 10, 211, 52)
SATURATED 6 degree 2 (777, 16, 495, 81)
SATURATED 6 degree 3 (777, 15, 478, 81)
SATURATED 7 degree 2 (1400, 22, 965, 113)
SATURATED 7 degree 3 (1400, 21, 938, 113)
SATURATED 10 degree 2 (5555, 46, 4361, 239)
SATURATED 10 degree 3 (5555, 45, 4292, 239)
SATURATED 12 degree 2 (11310, 67, 9300, 348)
SATURATED 12 degree 3 (11310, 66, 9193, 348)
SATURATED 15 degree 2 (27120, 106, 23301, 549)
SATURATED 15 degree 3 (27120, 105, 23122, 549)
SATURATED 7 degree 4 (1400, 16, 918, 124)
SATURATED 10 degree 5 (5555, 34, 4170, 310)
SATURATED 12 degree 6 (11310, 47, 8922, 486)
All exact signed integer saturated-clique edge marginals verified.
```

### SHA256SUMS

```text
3c0d7480fd1a82b1962cc917a3d91d8dea020eaba32df548591c7ea6f2abccd1  RESEARCH_RECORD.md
d987c8b42b636057cb9dba2066096de086db9e35339cb0dd4972f092870b8dbd  SATURATED_LATTICE_BARRIER.md
9b8da7ad377b527da7e14d129e695529cb95373ce5bf57af22c050ad0e197ccd  erdos665_clique_barrier.py
35df1aa9b233e20af654a839a96b0ad282d8f902674163a502b03611ab589334  erdos665_concurrency.py
deef9778a646a46b75759920a97a6e3202b17c7e31d98e776a2b093088cd87d4  erdos665_local_relaxation.py
bddacf4342c2e23dfcd24ee3b2071524963e8f217f161d637d87ebbd4574eba2  erdos665_partial_incidence.py
158eb8400c4466ce8c45979f063d073d5305dbb6e1f000a113aa0ca0a5a58959  erdos665_saturated_lattice.py
509df68d38ef66abfbb98403d811bc3b072cc02b6d7f6dc218d729db4648ff24  new-replay.txt
6fff1b53ec525cf21a0706676b8e33b6e5647fd3d6486f2480542be92709455c  prior-replay.txt
e7b2f9e8acce0098347e341a0922da67f1354631d171434927733907b0521c34  saturated-replay.txt
```

