# What does the least expensive geometry determine?

GCL-ATG-001 • Stage III • Working deduction for review

Choose one meaning of economy. Among finite undirected graphs with a given terminal minimum-cut function $S$, minimize the sum of all edge capacities. Count a link once, including links between hidden vertices. This measures installed capacity, independently of the number of vertices, the lengths of edges, or the description length of a model.

## Five terminals, including the purifier

Write $S_i=S(\{i\})$ and $S_{ij}=S(\{i,j\})$. Assume complement symmetry, $S(\varnothing)=0$, pair subadditivity and grouped monogamy. The entropy-cone classification for four regions plus a purifier is established in [Bao et al.](https://arxiv.org/abs/1505.07839). The question here is the cost of realizing the data. No priority claim is made.

**Minimum capacity.** Define

$$
d_{ij}=(S_i+S_j-S_{ij})/2,\qquad
r_i=S_i-\sum_{j\ne i}d_{ij},\qquad R=\sum_i r_i.
$$

Then the exact minimum is

$$
C_{\min}=\sum_i S_i-\sum_{i<j}d_{ij}.
$$

**Lower bound for any number of terminals.** In any realizing graph choose an inclusion-minimal optimal isolating region for each terminal, containing it and no other terminal. These regions are disjoint. Indeed for two regions $P,Q$, the sum of their cut weights is at least the sum for $P\setminus Q,Q\setminus P$ by counting crossing edges. Both differences are admissible isolating regions, so optimality forces equality and minimality precludes overlap.

Let $e_{ij}$ be the capacity directly joining the two regions. Their union is an admissible pair cut, so $S_{ij}\le S_i+S_j-2e_{ij}$ and $e_{ij}\le d_{ij}$. Summing isolating costs counts these links twice, links to the remaining vertices once, and other links zero times. This proves the bound. Equality forces $e_{ij}=d_{ij}$ and zero capacity on all uncounted links.

**Attainment on five terminals.** Put weight $d_{ij}$ directly between terminals and attach each to one center by a spoke $r_i$. To justify these weights, take the three terminals complementary to a pair $i,j$. Their tripartite information, by substitution and complement symmetry, is $2(r_i+r_j)-R$. Thus every pair of spokes sums to at most $R/2$. Partition the four terminals other than $i$ into two pairs and add the two bounds to get $R-r_i\le R$. All spokes are nonnegative. Direct links are nonnegative by subadditivity.

For a singleton or pair the cheaper side of the star can therefore be the chosen region itself. Adding direct edges gives exactly $S_i$ and $S_i+S_j-2d_{ij}=S_{ij}$. Complements exhaust the data. Summing the graph weights attains the lower bound. Within the class of minimum-capacity realizations with a single hidden center and no parallel edges, the direct edges and spokes above give a canonical choice. Extra hidden vertices can remain invisible.

## Two consequences

**Economy does not imply uniqueness.** A unit five-spoke star has $S_i=1$, $S_{ij}=2$ and minimum cost five. Split the center into two disconnected centers each joined to all terminals by half-weight links. Every cut has the same minimum and total cost remains five. Even nonproportional splits work. Use spoke lists $(0.6,0.4,0.5,0.5,0.5)$ and $(0.4,0.6,0.5,0.5,0.5)$. Each pair weighs at most 1.1 in either star, below half of 2.5. The smaller side in terminal count thus minimizes both stars simultaneously.

**A complete overlap test for equal spokes.** Begin with five spokes of weight $b$. Add a full shared label of weight $z$ and five labels of weights $a_i$ each on the four sites other than $i$. All weights are nonnegative. Each label charges its weight once when split. In the grouping with doubleton $i,j$ and three singletons the star contributes $-b$ to tripartite information. The full label and exactly the two labels omitting $i$ or $j$ meet all four groups. The grouped test is therefore $z+a_i+a_j-b\le0$. These are all groupings and pair subadditivity holds term by term. By the construction and graph monogamy the exact feasibility condition is

$$
z+\text{sum of the two largest omission weights}\le b.
$$

In the feasible region, summing the formula for minimum cost gives $5b+\sum_i a_i$. A full label contributes five singleton charges and ten half-unit pair discounts per unit of weight. A four-site label contributes four charges and six half-unit discounts. Thus varying $z$ can change the observations without changing the optimal total capacity.

For $b=1,z=0,a_1=a_2=3/4$ with other weights zero, each label alone fits. Together they give $I_3=1/2$ for the grouping with doubleton 1,2. No ordinary graph realizes the joint profile. The original hypergraph still does.

## Six sites force a hidden link

Take six terminal spokes of weight one. In the first graph all meet one center. In the second, the first three meet one center and the other three meet another, with a unit bridge between centers. Both graphs have singleton costs one and pair costs two (moving either center cannot improve a pair cut). The first triple costs three in the first graph and one in the second. Their exact minimum capacities are six and seven.

**Proof of the second minimum.** In any realization contract the disjoint minimal isolating regions above. Every boundary cut value survives. For a minimizing cut use its side containing terminal $i$. Its intersection with the isolating region is an admissible singleton cut and its union is an admissible cut of the original type. Submodularity forces the intersection to be optimal, hence equal to the minimal isolating region. Contraction cannot increase installed capacity.

Now $d_{ij}=0$ forces zero direct capacity. The terminal degrees sum to six. Take a minimizing first-triple cut. Denote the hidden vertices on the two sides by $P,Q$, their total incident terminal capacities by $D_P,D_Q$, and the link capacity between them by $B$. Let $x$ be the capacity from the first triple to $P$ and $y$ the capacity from the second to $Q$.

For any pair in the first triple, adding $P$ to the pair cannot improve the pair cost two. Thus twice the capacity from that pair to $P$ is at most $D_P+B$. Summing over its three pairs gives $4x\le3(D_P+B)$. Likewise $4y\le3(D_Q+B)$. Since $D_P+D_Q=6$, the triple cost satisfies

$$
1=6-x-y+B\ge 3/2-B/2.
$$

Hence $B\ge1$. At least seven units are required, and the displayed two-center graph attains seven. The hidden link is forced in the reduced graph even without minimizing total capacity. In this example the triple observation detects a resource invisible to all singleton and pair measurements.

Run `python3 economy.py` with assertions enabled. The finite examples check the formulas. The proof applies to real capacities.
