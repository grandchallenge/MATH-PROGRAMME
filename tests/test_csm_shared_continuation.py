from fractions import Fraction as F
from itertools import product
from math import factorial
from pathlib import Path
from random import Random
import sys,unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"research/csm-001"))
import shared_continuation as m

class SharedContinuationTests(unittest.TestCase):
    def test_exact_physical_marginals(self):
        world=m.World(4,1409)
        for a in product((0,1),repeat=2):
            for b in product((0,1),repeat=2):
                sums=[F(0)]*4
                probs=[F(q,16) for q in world.q]+[F(world.e[j][u],16) for j,u in enumerate(a)]+[F(world.o[j][u],16) for j,u in enumerate(b)]
                for bits in product((0,1),repeat=6):
                    mass=F(1)
                    for bit,p in zip(bits,probs):mass*=p if bit else 1-p
                    x=[bits[0],1-bits[0],bits[1],1-bits[1]]
                    for j in range(2):
                        if bits[2+j]:x[2*j],x[2*j+1]=x[2*j+1],x[2*j]
                    for j in range(2):
                        i=2*j+1;h=(i+1)%4
                        if bits[4+j]:x[i],x[h]=x[h],x[i]
                    self.assertEqual(sum(x),2)
                    for i,y in enumerate(x):sums[i]+=mass*y
                for j in range(2):
                    k=m.idx(a[j],a[(j+1)%2],b[j])
                    self.assertEqual(sums[2*j+1],F(world.table[j][0][k],m.DEN))
                    self.assertEqual(sums[(2*j+2)%4],F(world.table[j][1][k],m.DEN))
        self.assertEqual(sum(world.run((0,1),(1,0),Random(1))),2)

    def test_dp_vs_all_actions(self):
        world=m.World(6,1410)
        for w in m.contexts(6,1):
            v,a,b=m.optimize(world.table,w)
            self.assertEqual(v,m.score(world.table,w,a,b))
            self.assertEqual(v,max(m.score(world.table,w,x[:3],x[3:]) for x in product((0,1),repeat=6)))

    def test_sparse_residual_and_radius(self):
        world=m.World(16,1411);n=256
        rows=m.collect(world.m,world.sample,n,99)
        table,add,k,h,e,sparse=m.compress(rows,n)
        self.assertEqual(m.materialize(sparse),table)
        self.assertEqual(k,sum(len(s) for p in sparse for s in p))
        self.assertEqual(e,max(F(abs(v-8*x),8*n) for p,q in zip(table,rows) for a,b in zip(p,q) for v,x in zip(a,b)))
        self.assertLessEqual(e,F(1,50))
        self.assertGreater(sum(F(12**j,factorial(j)) for j in range(20)),81920)
        self.assertLess(2*(m.radius(256,2048)+F(1,50)),F(3,20))

    def test_frozen_cohort(self):
        for d,expected in ((16,(71,68,46)),(64,(283,275,291)),(256,(1028,1117,1084))):
            results=[m.trial(d,s) for s in range(3)]
            self.assertEqual(tuple(v["terms"] for v in results),expected)
            self.assertTrue(all(v["queries"]==8*d*2048 and v["cert"]<F(3,20) for v in results))
            self.assertTrue(all(max(v["regret"])<=F(3,256) for v in results))
            self.assertGreater(sum(sum(v["additive"]) for v in results),sum(sum(v["regret"]) for v in results))

if __name__=="__main__":unittest.main()
