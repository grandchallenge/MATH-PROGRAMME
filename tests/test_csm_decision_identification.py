from fractions import Fraction as F
from itertools import product
from pathlib import Path
import sys
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"research/csm-001"))
import decision_identification as m


class DecisionIdentificationTests(unittest.TestCase):
    def test_physical_symmetry(self):
        for i,j in enumerate(m.MIRROR):
            self.assertEqual(m.K[i],m.K[j])
            self.assertEqual(m.prior(1)[i],m.prior(-1)[j])
            for k,l in enumerate(m.MIRROR):
                for u in m.ACTIONS:
                    self.assertEqual(m.P[u][i][k],m.P[-u][j][l])

    def test_passive_and_active_words(self):
        for h in range(5):
            for z in product((0,1),repeat=h):
                self.assertEqual(m.word(1,(0,)*h,z),m.word(-1,(0,)*h,z))
        for u in product(m.ACTIONS,repeat=2):
            for z in product((0,1),repeat=2):
                self.assertEqual(m.word(1,u,z),m.word(-1,tuple(-a for a in u),z))

    def test_exact_regret(self):
        hi,mid,lo=F(3653,11536),F(115,412),F(731,2884)
        self.assertEqual([m.success(1,u) for u in m.ACTIONS],[hi,mid,lo])
        self.assertEqual(hi-mid,F(433,11536))
        self.assertEqual((hi-lo)/2,F(729,23072))
        self.assertGreater(hi-mid,(hi-lo)/2)
        for w in range(11):
            for v in range(11-w):
                weights=(F(w,10),F(v,10),F(10-w-v,10))
                regret=max(hi-sum(p*m.success(t,u) for p,u in zip(weights,m.ACTIONS)) for t in (-1,1))
                self.assertGreaterEqual(regret,(hi-lo)/2)

    def test_joint_compatibility(self):
        rows=[{"a":0,"b":0,"c":1},{"a":1,"b":0,"c":0},{"a":0,"b":1,"c":0}]
        self.assertEqual(m.compatible_choice(rows,0),set())
        for i in range(3):
            self.assertTrue(m.compatible_choice([rows[i],rows[(i+1)%3]],0))
        self.assertEqual(m.compatible_choice(rows,1),{"a","b","c"})

    def test_basis_closed(self):
        basis=m.rank_basis()
        self.assertEqual(len(basis),10)
        self.assertEqual(sorted(len(w) for w,v in basis),[0,1,1,1,2,2,2,2,2,2])
        # Independent elimination on the transposed test-column array.
        def rank(columns):
            a=[list(row) for row in zip(*columns)]; r=0
            for j in range(len(columns)):
                k=next((k for k in range(r,len(a)) if a[k][j]),None)
                if k is None:continue
                a[r],a[k]=a[k],a[r]
                a[r]=[x/a[r][j] for x in a[r]]
                for i in range(r+1,len(a)):
                    f=a[i][j]
                    if f:a[i]=[x-f*y for x,y in zip(a[i],a[r])]
                r+=1
            return r
        cols=[v for w,v in basis]
        self.assertEqual(rank(cols),10)
        ext=[tuple(sum(m.P[u][i][j]*v[j] for j in range(m.N) if m.K[j]==z)
                   for i in range(m.N)) for v in cols for u,z in product(m.ACTIONS,(0,1))]
        self.assertEqual(rank(cols+ext),10)

    def test_observable_learning_cohort(self):
        for n,count in ((32,46),(128,57),(512,86),(2048,95)):
            results=[m.experiment(t,n,s) for t in (-1,1) for s in range(48)]
            self.assertEqual(sum(r==0 for a,r in results),count)
            self.assertTrue(all(r>=0 for a,r in results))
        self.assertEqual(m.learn_best({-1:(2,10),0:(3,10),1:(4,10)}),1)
        self.assertLess(m.paired_probe_bound(2048),.017)
        with self.assertRaises(ValueError):m.learn_best({0:(1,2)})


if __name__=="__main__":unittest.main()
