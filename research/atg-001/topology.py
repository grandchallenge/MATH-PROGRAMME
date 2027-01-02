"""Exact finite checks of the hidden-graph construction, Python 3.10+."""
from itertools import combinations, product

# Six sites, three terminals per site. Capacities are scaled by three.
prism = [(0,1),(1,2),(0,2),(3,4),(4,5),(3,5),(0,3),(1,4),(2,5)]
bip = list(product(range(3), range(3,6)))


def table(edges):
    masks = list(product((0,1), repeat=6))
    cost = [sum(y[i] != y[j] for i,j in edges) for y in masks]
    def profile(x):
        return min(c+3*sum(abs(t-3*b) for t,b in zip(x,y))
                   for c,y in zip(cost,masks))
    S = {x: profile(x) for x in product(range(4), repeat=6)}
    for x,s in S.items():
        if sum(x)<=2:
            assert s == 3*sum(x)
        assert s == S[tuple(3-t for t in x)]
    blocks = [x for x,s in S.items() if sum(x)==3 and s==3]
    assert len(blocks)==6 and all(max(x)==3 for x in blocks)
    for i,j in combinations(range(6),2):
        x = tuple(3*int(k in (i,j)) for k in range(6))
        assert 6-S[x] == 2*int((i,j) in edges)
    return S


P, K = table(prism), table(bip)
assert (P[(3,3,0,0,0,0)], K[(3,3,0,0,0,0)]) == (4,6)
print('PASS prism and K3,3: 4096 count patterns each, 64 center assignments per pattern')
print('First distinguishing cut size:', min(sum(x) for x in P if P[x]!=K[x]))


def stress():
    # All simple unweighted cores on four sites with three unit spokes.
    # Normalize core capacities by 1/3 and work in integer thirds.
    pairs = list(combinations(range(4),2))
    masks = list(product((0,1),repeat=4))
    for flags in product((0,1),repeat=6):
        edges = [p for p,f in zip(pairs, flags) if f]
        d = [sum(i in p for p in edges) for i in range(4)]
        for x in product(range(4),repeat=4):
            s = min(sum(y[i]!=y[j] for i,j in edges)
                    +3*sum(abs(t-3*b) for t,b in zip(x,y)) for y in masks)
            if all(t in (0,3) for t in x):
                assert s == sum(x[i]!=x[j] for i,j in edges)
            if sum(x)==2 and max(x)==2:
                assert s == 3+d[x.index(2)]
    print('PASS all 64 four-site simple cores')


if __name__ == '__main__':
    stress()
