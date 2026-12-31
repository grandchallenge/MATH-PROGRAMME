# How many terminals must cooperate to reveal topology?

GCL-ATG-001 • Working proof for review • 31 December 2026

Two networks can agree on every observation involving at most a million terminals, have the same least total capacity, and differ in whether a planar realization is possible at that minimum. Here is an explicit family. The order of observation is adjustable. No limit or random network is needed.

## The experiment

Let $H$ be any finite simple undirected graph on $n$ vertices with positive edge capacities, scaled so that each weighted degree $d_i$ is at most one. Add a block $B_i$ of $k=2q+1$ new visible leaves to each vertex $i$, each with unit capacity, where $q\ge1$. Only the leaves are terminals. Write $S(X)$ for the minimum capacity separating $X$ from the other terminals, with every hidden vertex free to choose its side.

The inverse problem allows **any** finite undirected graph with nonnegative capacities giving these observations. Cost counts each edge capacity once. Delete zero edges and isolated hidden vertices and merge parallel edges by addition. Compare [minimum capacity](economy.md) with the [mimicking network problem](https://arxiv.org/abs/1207.6246), which studies preservation of terminal cut values under compression. We make no priority claim.

**Result.** The minimum is $nk+w(H)$, where $w(H)$ sums the core capacities. Every minimizer yields exactly the weighted core $H$ after contraction of the connected block regions defined below. More generally, a realization spending less than the smallest core edge above minimum contains $H$ as a graph minor. For an edgeless core only the exact statement is needed.

## Read the hidden graph from the cuts

Let $x_i=|X\cap B_i|$. Choosing a set $U$ of hidden sites on the side of $X$ gives

$$
S(X)=\min_U\left[\sum_{i\notin U}x_i+\sum_{i\in U}(k-x_i)+w(\partial_H U)\right].
$$

Every center can follow its local majority. Correcting a disagreement saves at least one spoke and raises the core cut by at most one. Doing this successively proves the formula below even in ties. With $M=\{i:x_i>q\}$,

$$
S(X)=\sum_i\min(x_i,k-x_i)+w(\partial_H M).
$$

Thus every union of blocks reads the corresponding core cut. In particular $S(B_i)=d_i$ and $2w_{ij}=d_i+d_j-S(B_i\cup B_j)$, taking missing edges to have weight zero. Even if the blocks are hidden, they are exactly the subsets of size $k$ and cost at most one. Every other subset of size $k$ splits at least two blocks and pays at least two.

For two cores with equal labeled weighted degrees and the same blocks, every cut on at most $k$ terminals agrees because at most one block can have a strict majority. Take $q+1$ leaves in each of two blocks. Their cut is

$$
2q+d_i+d_j-2w_{ij}.
$$

Consequently two different edge tables with identical degrees first disagree at exactly $k+1$ terminals. Only the probes need grow in order. Increasing $k$ with the same core leaves its cycles unchanged.

## Why cheaper competing graphs cannot evade the conclusion

Work in any realization. The cut weight is submodular and satisfies the difference inequality used in [the isolating-region proof](economy.md). Both follow edge by edge. Inclusion-minimal minimizing sides for disjoint terminal sets are disjoint by taking differences. For nested sets those sides are nested by taking intersection and union. A minimal singleton side lies wholly on its terminal's side of every optimum cut, by the same intersection argument. Contracting all singleton sides therefore preserves all observations and cannot increase cost.

In this reduced graph each terminal has degree one. Every pair costs two by the majority formula, so no positive terminal-to-terminal link exists. Edges incident to terminals already cost $nk$.

Choose disjoint minimal minimizing regions $P_i$ for the blocks. Each is connected. A component without terminals contradicts minimality. If terminals are split across components, their cut weights sum to at least two since any nonempty proper subset of one block costs at least one. But $P_i$ costs at most one.

For a leaf $t$ in $B_i$, write $b$ for its capacity to the outside of $P_i$. Removing $t$ from $P_i$ gives a cut of weight $d_i+1-2b$. The majority formula gives $S(B_i\setminus\{t\})=d_i+1$. Thus $b=0$. All terminal edges stay within their own regions. Each region contains a hidden vertex.

Write $e_{ij}$ for the capacity between regions. Taking their union gives $e_{ij}\le w_{ij}$. The hidden-edge capacity touching region boundaries is exactly

$$
\sum_i d_i-\sum_{i<j}e_{ij}
=w(H)+\sum_{i<j}(w_{ij}-e_{ij}).
$$

Indeed a link between regions was counted twice and a link to the unassigned remainder once. This proves the lower bound. The original construction attains it. If the excess is smaller than the lightest positive core edge, all required adjacencies survive. Contract the connected regions and delete any remainder to obtain $H$ as a minor. The earlier singleton contractions are also minor operations since minimal singleton regions are connected.

At equality every deficit vanishes. No links to the remainder can exist since $\sum_j w_{ij}=d_i$. No positive hidden links can remain inside a region or in the remainder. No positive edge could have been lost in the singleton contractions either. Nevertheless multiple hidden vertices can occur in each region. For instance, two half-capacity copies of the entire construction, identifying only corresponding terminals, preserve all cuts and cost. The two sets of hidden vertices minimize independently. Accordingly the forced object is the **quotient by the observed blocks**. Splitting hidden vertices can change the microscopic graph.

## Topology, dimension and curvature

Use six core sites and $k=3$. Compare a triangular prism with the complete bipartite graph $K_{3,3}$, assigning weight $1/3$ to each core edge. Both have cost 21 and agree through triples. With the two classes numbered 0,1,2 and 3,4,5, two leaves each from blocks 0 and 1 cost $10/3$ in the prism and $4$ in the bipartite case. The prism admits a planar optimum. Every realization of the other profile costing less than $21+1/3$ is nonplanar since a planar graph cannot contain the nonplanar $K_{3,3}$ as a minor.

For $d\ge2$ and $m\ge5$, compare the cycle on $m^d$ vertices with the periodic grid in $d$ dimensions of side $m$. Give each edge reciprocal degree as capacity. Both have degree sum $n$ and total minimum $nk+n/2$. In the recovered quotient use hop distance, counting each positive edge as one step. Cycle balls have size $2r+1$ below wraparound. Grid balls for $1\le r<m/2$ contain a cube of side $2\lfloor r/d\rfloor+1$ and lie in a cube of side $2r+1$. This forces growth of order $r^d$ for fixed $d$ over expanding ranges as $m$ grows. This is a dimension of volume growth of the quotient family. A single finite graph does not have that asymptotic dimension.

The data contain no rule converting capacities into physical lengths or specifying a smooth metric. The same finite graph can be drawn in a small ball of Euclidean or hyperbolic three-space using disjoint edge interiors, with capacities unchanged. The observation law is blind to the ambient curvature. A curvature claim needs more structure.

## Replay

Run `python3 topology.py` with assertions enabled. The code minimizes directly over all center assignments. It checks 4,096 count patterns per six-site graph and all 64 simple four-site cores. The universal lower bound rests on the argument above.
