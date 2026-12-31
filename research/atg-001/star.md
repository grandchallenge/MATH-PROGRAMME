# What can a hidden star conceal?

GCL-ATG-001 • Stage III • Working proof for review

A single label shared by six sites always reveals itself in a suitably chosen four-region test. The proof also tells us how much of the network can be recovered.

## Model and answer

Let $V$ be a finite set of visible sites, including any purifier. Site $i$ has a spoke of weight $w_i\ge0$ to one hidden center. Write $w(X)=\sum_{i\in X}w_i$ and $W=w(V)$. One additional label has weight $a\ge0$ and support $E\subseteq V$ of size $m\ge4$. The cost is

$$
S(X)=\min(w(X),W-w(X))+a\,{\mathbf{1}}_{0<|X\cap E|<m}.
$$

The minimum chooses the cheaper side for the center. This is a cut model, with no assumption that an arbitrary physical tensor contraction attains its cut bound.

Order the spoke weights **inside the support** as $u_1\le\cdots\le u_m$. Keep all outside spokes in $W$. Put

$$
T=\max\{0,\min(2u_1,\,2(u_1+u_2+u_3)-W)\}.
$$

**Theorem.** The following are equivalent.

1. Every partition into four nonempty groups satisfies monogamy $I_3\le0$.
2. $a\le T$.
3. An ordinary nonnegative weighted graph reproduces every cut cost after minimization over hidden vertices.

Consequently no example in this family passes grouped monogamy while failing the five-party cyclic inequality. This uses the [graph contraction theorem and cyclic inequalities](https://arxiv.org/abs/1505.07839). In fact the graph is explicit.

## Proof

For four groups, tripartite information is the sum of the four singleton-group costs minus the three distinct pair-group costs, using complement symmetry. A label contributes $a$ if it meets all four groups and zero otherwise. For the star, sort the four group weights as $p\le q\le r\le s$. Direct subtraction gives

$$
I_3^{\mathrm{star}}=p+q+r+\min(s,p+q+r)
-(p+q)-(p+r)-\min(p+s,q+r)
=-\max(0,\min(2p,W-2s)).
$$

Isolate the three lightest support sites and put everyone else together. The remaining group has weight at least $u_3$. Thus the observed value is $a-T$. This proves necessity. In any other partition meeting the label four ways, $p\ge u_1$ and $s\le W-u_1-u_2-u_3$, so the chosen test is sharp among such partitions.

For $m\ge6$ the remaining group weighs at least as much as the three singles together. Thus $T=0$. If $a=0$ the original star suffices. Otherwise only $m=4,5$ remain under condition 2.

On those supports place a complete graph with edge weight $a/2$. Subtract $c=(m-3)a/2$ from each support spoke. For four sites nonnegativity follows from $a\le2u_1$. For five it follows from $a\le 2(u_1+u_2+u_3)-W\le u_1$.

To check the minimizing side, suppose one side contains $j>m/2$ support sites. For $j=3$ its weight exceeds the other side by at least $a$. Each additional support site increases this lower bound by at least $2c$. Thus its advantage is at least $c(2j-m)$, exactly the amount lost in the subtraction. Equal support counts lose equal weight. Hence the smaller support count $k=\min(j,m-j)$ determines a minimizing side whenever counts differ. The star cost falls by $ck$. The clique adds $ak(m-k)/2$. The net increase is $ak(3-k)/2$, zero for $k=0$ and $a$ for $k=1,2$, exhausting all cuts. This proves sufficiency. Graph cuts satisfy monogamy, closing the implication cycle.

## Inverse result for a full label

For $E=V$ and $|V|\ge6$, every partition meets the label four ways. Therefore

$$
a=\max I_3,\qquad b_i=S(\{i\})-a=\min(w_i,W-w_i).
$$

These data recover the full cut profile. At most one spoke can exceed the sum of the rest. Replacing it by that sum leaves every cut unchanged because the side without that site is always a minimizer. Thus the $b_i$ are canonical spoke weights. If no $b_i$ equals the sum of the others, the weights are unique in the assumed model. Otherwise an arbitrarily large excess on a tied dominant spoke remains invisible. For example $(5,1,1,1,1,1)$ and $(50,1,1,1,1,1)$ agree on every cut.

This reconstruction is stable in a limited sense. Uniform cut errors at most $\epsilon$ change each seven-term test by at most $7\epsilon$, hence its maximum by at most $7\epsilon$ and each reconstructed spoke by at most $8\epsilon$. This does not recover topology outside the model or any ambient curvature.

## Replay

Run `python3 star.py` with assertions enabled. The replay checks all four-block partitions for four through seven sites with weights zero through three up to within-support and outside permutations, and label weights zero through four. It checks every cut of each constructed graph and one fixed cyclic ordering for six sites. The proof covers real weights and all orderings. The zero spoke example $(0,1,1,1)$ with $a=1$ refutes dropping the $2u_1$ term.

The next question is whether two overlapping labels can exhaust the same star capacity in incompatible ways while passing every grouped monogamy test. The single-label proof spends part of each spoke, so applying it twice independently is unjustified.
