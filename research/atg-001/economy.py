"""Integer replay. All graph capacities below are doubled to avoid fractions."""
from itertools import combinations, product

V = (1, 2, 4, 8, 16)
pairs = list(combinations(V, 2))
passed = 0
for weights in product(range(4), repeat=6):
    z, *a = weights
    b = 3
    S = {}
    for x in range(32):
        n = x.bit_count()
        S[x] = b*min(n, 5-n) + z*(0 < n < 5) + sum(
            t for i,t in zip(V,a) if 0 < (x & (31 ^ i)).bit_count() < 4)
    d = {(i,j): S[i]+S[j]-S[i|j] for i,j in pairs}
    r = {i:2*S[i]-sum(t for ij,t in d.items() if i in ij) for i in V}
    feasible = True
    for i,j in pairs:
        p,q,h = [k for k in V if k not in (i,j)]
        I = S[p]+S[q]+S[h]+S[i|j]-S[p|q]-S[p|h]-S[q|h]
        assert I == z+a[V.index(i)]+a[V.index(j)]-b
        assert 2*I == 2*(r[i]+r[j])-sum(r.values())
        feasible &= I <= 0
    assert feasible == (z+sum(sorted(a)[-2:]) <= b)
    if feasible:
        passed += 1
        assert min(r.values()) >= 0 and min(d.values()) >= 0
        assert sum(r.values())+sum(d.values()) == 2*(5*b+sum(a))
        for x in range(32):
            t = sum(v for i,v in r.items() if x&i)
            cut = sum(v for (i,j),v in d.items() if bool(x&i) != bool(x&j))
            assert cut+min(t,sum(r.values())-t) == 2*S[x]
print("PASS: 4096 profiles,", passed, "feasible, 32 cuts each")

for x in range(64):
    p, q = (x & 7).bit_count(), (x >> 3).bit_count()
    double = min((3-p if i else p)+(3-q if j else q)+(i != j)
                 for i,j in product(range(2), repeat=2))
    single = min(p+q, 6-p-q)
    assert double == (1 if x in (7,56) else single)
print("PASS: 64 six-terminal cuts, one complementary pair differs")
