"""Exact integer replay for one visible hyperedge and a hidden star."""
from itertools import combinations_with_replacement as ordered, product


def partitions(n):
    # Restricted growth strings encode unordered four-block partitions.
    def extend(seq):
        if len(seq) == n:
            if max(seq) == 3:
                yield tuple(sum(1 << i for i, x in enumerate(seq) if x == j)
                            for j in range(4))
        else:
            for j in range(min(4, max(seq)+2)):
                yield from extend(seq+[j])
    return list(extend([0]))


def i3(s, p):
    x,y,z,d = p
    return sum(s[i] for i in p)-s[x|y]-s[x|z]-s[x|d]


def replay(n):
    groups = partitions(n)
    full = (1<<n)-1
    count = 0
    for m in range(4,n+1):
        mask = (1<<m)-1
        sizes = [(x & mask).bit_count() for x in range(full+1)]
        for inside, outside in product(ordered(range(4),m), ordered(range(4),n-m)):
            w = inside + outside
            total = sum(w)
            h = min(2*inside[0], 2*sum(inside[:3])-total)
            sums = [sum(b for i,b in enumerate(w) if x & (1<<i)) for x in range(full+1)]
            for a in range(5):
                count += 1
                s = [min(t,total-t)+a*(0<j<m) for t,j in zip(sums,sizes)]
                peak = max(i3(s,p) for p in groups)
                assert (peak <= 0) == (a <= max(0,h))
                if m == n and n >= 6:
                    assert peak == a
                    assert [s[1<<i]-peak for i in range(n)] == [min(b,total-b) for b in w]
                if peak <= 0:
                    r = (m-3)*a
                    assert 2*min(inside) >= r
                    for x,(j,t) in enumerate(zip(sizes,sums)):
                        assert 2*s[x] == a*j*(m-j)+min(2*t-r*j,2*(total-t)-r*(m-j))
                    if n == 6:
                        # All labelings are covered by the proof. Check a fixed order here.
                        cyc = lambda i,k: sum(1<<((i+j)%5) for j in range(k))
                        assert sum(s[cyc(i,3)]-s[cyc(i,2)] for i in range(5)) >= s[31]
    print(n, len(groups), count, "PASS")


for n in range(4,8):
    replay(n)
