"""Exact finite checks for the ranked-difference moment inequalities."""
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product
import unittest


def b3(a):
    t = list(combinations_with_replacement(sorted(a), 3))
    return len({sum(x) for x in t}) == len(t)


def shadow(p):
    return {a+b-c for a,b in combinations_with_replacement(p,2) for c in p}


def rank_differences(z,r):
    return [z[j]-z[i] for i in range(len(z)) for j in range(i+1,min(len(z),i+r+1))]


def first_holes(t,count):
    h = []
    x = 1
    while len(h)<count:
        if x not in t:
            h.append(x)
        x += 1
    return h


class RankedDifferenceMoment(unittest.TestCase):
    def check_carrier(self,p,blocks,ranks):
        a=min(p)
        p=tuple(x-a for x in p)
        n=len(p)
        ds=[]
        B=0
        for z,r in zip(blocks,ranks):
            k=len(z)
            d=rank_differences(z,r)
            self.assertEqual(len(d),r*k-r*(r+1)//2)
            self.assertLessEqual(2*sum(d),r*(r+1)*(z[-1]-z[0]))
            ds.extend(d)
            B+=r*(r+1)*(z[-1]-z[0])
        s=len(ds)
        e=[x+d for x in p for d in ds]
        t=shadow(p)
        self.assertEqual(len(set(ds)),s)
        self.assertEqual(len(set(e)),n*s)
        self.assertTrue(set(e).isdisjoint(t))
        self.assertTrue(all(x>0 for x in e))
        self.assertLessEqual(sum(first_holes(t,n*s)),sum(e))
        self.assertLessEqual(2*sum(e),n*B+2*s*sum(p))
        self.assertLessEqual(s*(n*s+1-2*Fraction(sum(p),n)),B)

    def test_exhaustive_small(self):
        carriers=checks=0
        for k in range(3,6):
            for a in combinations(range(19),k):
                if not b3(a):
                    continue
                carriers+=1
                for i in range(1,k):
                    p=a[:i]
                    z=a[i:]
                    for r in range(len(z)):
                        self.check_carrier(p,[z],[r])
                        checks+=1
                    # All nonempty chronological two-block partitions.
                    for j in range(i+1,k):
                        blocks=[a[i:j],a[j:]]
                        for ranks in product(*(range(len(b)) for b in blocks)):
                            self.check_carrier(p,blocks,ranks)
                            checks+=1
        self.assertGreater(carriers,100)
        self.assertGreater(checks,1000)
        print("small carriers",carriers,"rank selections",checks)

    def test_nonchronological_and_translation(self):
        a=(0,1,4,13,32,71,124,218)
        self.assertTrue(b3(a))
        for p in combinations(a,2):
            z=tuple(x for x in a if x not in p)
            # Interleaved disjoint blocks; no chronological assumption.
            blocks=[z[::2],z[1::2]]
            for ranks in product(range(3),repeat=2):
                self.check_carrier(p,blocks,ranks)
                self.check_carrier(tuple(x-100 for x in p),
                                   [tuple(x-100 for x in b) for b in blocks],ranks)

    def test_hostile(self):
        p=(0,1)
        z=(10,11,13)
        self.assertFalse(b3(p+z))
        d=rank_differences(z,2)
        e=[x+y for x in p for y in d]
        self.assertLess(len(set(e)),len(e))
        self.assertTrue(set(e)&shadow(p))

    def test_strict_bound(self):
        a=(0,1,4,13,32,71,124,218,375,572,744,1208,1556,2441,3097,4047)
        self.assertTrue(b3(a))
        p,z=a[:4],a[4:]
        n,k,r=len(p),len(z),3
        s=r*k-r*(r+1)//2
        mu=Fraction(sum(p),n)
        b=Fraction(s*(n*s+1-2*mu),r*(r+1))
        self.assertEqual(b,280)
        self.assertGreater(b,Fraction((k**3-k*k+2*k)//2-1,3))
        self.assertGreater(b,n*k*(k-1)//2-(max(p)-min(p))-1)
        self.assertGreater(b,k*k-1)
        self.check_carrier(p,[z],[r])

    def test_fixed_prefix_scalar_relaxation(self):
        for n in (1,2,7):
            K=3
            M=2*(n+1)*K*K
            ks=[K*2**i for i in range(3)]
            ls=[M*8**i for i in range(3)]
            self.assertLessEqual(sum(Fraction(k*k,L) for k,L in zip(ks,ls)),Fraction(1,n+1))
            for ranks in product(*(range(k) for k in ks)):
                S=sum(r*k-r*(r+1)//2 for r,k in zip(ranks,ks))
                B=sum(r*(r+1)*L for r,L in zip(ranks,ls))
                self.assertLessEqual(S*(n*S+1),B)


if __name__=="__main__":
    unittest.main()
