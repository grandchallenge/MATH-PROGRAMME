"""Finite checks for GCL-ATG-001. Python 3, standard library."""
from math import sqrt, log2, cosh, acosh, isclose


def split(edge, region):
    return int(bool(edge & region) and bool(edge & (15 ^ region)))


def i3(entropy):
    return sum(entropy(x) for x in (1, 2, 4, 7)) - sum(
        entropy(x) for x in (3, 5, 6))


assert sqrt(6) > 1 + sqrt(2)
q = sqrt(2) / (1 + sqrt(2))
assert isclose(-q*log2(q)-(1-q)*log2(1-q)+q/2, log2(1+sqrt(2)))
for e in range(1, 16):
    assert i3(lambda x: split(e, x)) == int(e == 15)
    sites = [i for i in (1, 2, 4, 8) if i & e]
    if len(sites) in (2, 3):
        for region in range(16):
            crossings = sum(split(i | j, region) for i in sites
                            for j in sites if i < j)
            assert crossings == (len(sites)-1)*split(e, region)
for a in range(9):
    for b in range(9):
        def cut(x):
            n = bin(x).count('1')
            return a*split(15, x) + b*min(n, 4-n)
        assert i3(cut) == a - 2*b
        if a <= 2*b:
            for x in range(16):
                n = bin(x).count('1')
                assert cut(x) == a*n*(4-n)/2 + (b-a/2)*min(n, 4-n)
assert isclose(acosh(cosh(1)**2), 1.5134, abs_tol=0.00005)
print("PASS: direct sum, block optimum, 15 supports, graph cuts, 81 star cases, curvature")
from itertools import combinations_with_replacement
for weights in combinations_with_replacement(range(6), 4):
    u,v,w,z = weights
    t = max(0, min(2*u, u+v+w-z))
    bits = [1,2,4,8]
    for a in range(12):
        def cost(x):
            y = sum(b for i,b in zip(bits,weights) if x&i)
            return a*split(15,x) + min(y,sum(weights)-y)
        assert i3(cost) == a-t
        if a <= t:
            edges = {(i,j):cost(i)+cost(j)-cost(i|j)
                     for i in bits for j in bits if i<j}
            assert min(edges.values()) >= 0
            for x in range(16):
                n = bin(x).count('1')
                assert 2*cost(x) == sum(b*split(i|j,x) for (i,j),b in edges.items()) + (t-a)*min(n,4-n)
print("PASS: 1512 unequal-spoke parameter cases including ties and zeroes")
