# The saturated integer clique lattice is also unobstructed

2026-12-05 follow-on to RESEARCH_RECORD.md, section G. **UNCERTIFIED CANDIDATE PROOF.** This is a method-elimination theorem for synthetic partial incidence data; no projective-plane existence or Erdős #665 resolution is claimed. It supersedes the earlier proposed next action of searching the saturated linear clique lattice.

## Theorem and hypotheses

Let q>=2, and let B be a partial Boolean incidence system with v=q²+q+1 distinct rows whose traces are subsets of a q-point set S. Every selected point is in exactly q+1 traces, and every pair of distinct selected points is in exactly one trace. Let b be the maximum trace size, Z the number of empty traces, and suppose Z>=max(2b-1,b+2). Define G_B as in section D of RESEARCH_RECORD.md. A saturated clique has q+1 pairwise disjoint traces whose union is S. Let D_sat be the edge-incidence matrix of all saturated cliques.

**Claim:** the all-ones edge vector belongs to the integer column lattice of D_sat. Thus no edge weight annihilating every saturated clique modulo any modulus can have nonzero sum on all edges. This does not supply nonnegative integer coefficients.

For every fixed b>=2 and sufficiently large q the empty-trace hypothesis follows from Z>=1+q(q-1)/b, established in section E of RESEARCH_RECORD.md. The theorem therefore applies uniformly to every admissible trace system of fixed degree, including at composite and Bruck–Ryser-forbidden orders. This is a stronger barrier than unrestricted clique-lattice membership and is independent of the imported embedding theorem.

## 1. Nonempty partitions admit all required signed moments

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

## 2. Empty-row swaps repair mixed edges

For every nonempty row r, the total residual over all its empty neighbors is zero: all its nonempty edge weights are already correct, and the total signed degree contributed by the initial cliques is q m_r, the target degree.

Fix an empty row a, and write c_r=x_(r,a) for the mixed residual over nonempty rows. For any selected point i the sum of c_r over r with i in T_r equals q+1 minus the current signed number of cliques containing a. This is independent of i, because every clique is saturated. Denote the common integer by h. Then the vector c is an integer combination of partition vectors:

$$
c=h z_{P_0}+\sum_{r\text{ nonbaseline}}c_r(z_{P_r}-z_{P_0}).
$$

Proof: both sides agree on every nonbaseline row, and the sums over rows through any point agree; the single remaining baseline coordinate at that point therefore agrees too.

Choose one pivot empty row a*. For any partition P among P0 and the single-move partitions, let f=k-|P|. Here 1<=f<=b. Choose f-1 other empty rows avoiding a and a*. The difference of the two saturated cliques with these common empty rows and with either a or a* has mixed edge vector z_P times (e_a-e_a*). It does not change nonempty-nonempty edges. It may change empty-empty edges. Such fillers exist since Z>=b+1. Apply the integer combination above to correct the entire mixed column at a while shifting its opposite to a*. Repeat over all a except a*. Mixed residual row sums remain zero, so the pivot residual also vanishes.

After this step only empty-empty residual edges remain. Each empty row a now has exactly q+1 signed clique appearances: sum its mixed edges through any selected point i, and use saturation. Its total signed degree is q(q+1), the target degree. Thus the residual on the complete graph on E has all vertex degrees zero.

## 3. Four-edge switches repair the empty graph

There is at least one nonsingleton trace, since q>=2 and selected pairs have to occur. Fix its one-move partition P, which needs f=|T_r|>=2 empty rows. For any four distinct empty rows u,v,a,b, choose a common set F of f-2 other empty rows. Such a set exists by Z>=b+2. Four saturated cliques give the switch

$$
[P\cup F\cup\{u,v\}]-[P\cup F\cup\{u,b\}]-[P\cup F\cup\{a,v\}]+[P\cup F\cup\{a,b\}].
$$

The notation now denotes the edge-incidence vector of a clique, not a partition weight. All nonempty and mixed edges cancel; the remaining vector is exactly e_uv-e_ub-e_av+e_ab.

These switches span the entire integer zero-degree edge lattice of a complete graph on at least four vertices. To see this, fix two anchor vertices a,b and use the displayed switch to clear every edge among the other vertices. At each other vertex u its remaining edges to a and b sum to zero. Summing the two anchor-degree equations gives twice the residual edge ab equal to zero, hence ab is zero and the weights at the a-star sum to zero. Switches involving a,b and two other vertices transfer one unit between these star weights, clearing them all. This proof uses integers, including the fact that an integer with twice its value zero is zero; no division of coefficients is required.

Using the saturated-clique realization of each switch clears the empty residual and preserves all earlier correct edge weights. The resulting signed integer combination of saturated cliques equals the all-ones edge vector. This proves the claim.

## 4. Evidence and consequence

The accompanying erdos665_saturated_lattice.py implements all three phases and directly recomputes edge counts and saturation from the final signed output. The file saturated-replay.txt records its actual local run on 18 synthetic trace systems of degrees 2 through 6, including q=6,10,12,15, and degree-two q=3 where the earlier unrestricted-reservoir threshold is unnecessary. All signed edge sums equal one, and all cliques cover the selected points. Negative coefficients occur; no genuine geometric completion is implied. These are author-side computational checks, not independent certification. The proof above is independent of those finite checks.

**Decisive methodological result:** even preserving the full selected-point covering constraint, the signed integer lattice has no modular obstruction of the proposed linear kind for any fixed degree at all sufficiently large orders. Searching for higher moduli or using a different basis of this same lattice cannot rescue that approach. Section F of RESEARCH_RECORD.md also gives a nonnegative rational completion in the ordinary-arc case. The two relaxations are distinct: we do not claim a nonnegative integer completion, nor nonnegative rational completion of every trace system.

**Next mathematical objective:** characterize higher-degree integer certificates that distinguish nonnegative integer clique multiplicities from signed integer or nonnegative rational solutions. In an actual decomposition, distinct selected cliques may share at most one row; clique incompatibilities create quadratic constraints. Use these joint incidence constraints and integer nonnegativity, not another linear modular search. A valid uniform obstruction must exclude all fixed-degree trace systems in arbitrarily long intervals of orders. No such obstruction has been proved. Independent specialist review, source and novelty audit, and formal verification remain outstanding for all candidate theorems in this archive. No claim promotion.
