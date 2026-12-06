from fractions import Fraction as F
from itertools import product
from pathlib import Path
import math
import sys
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"research/csm-001"))
import adaptive_grid_transport as m


class AdaptiveGridTests(unittest.TestCase):
    def test_kl_chain_with_adaptive_stopping(self):
        def choose(prefix):
            if not prefix:return 0
            if len(prefix)==1:return 1+prefix[0][1]
            if len(prefix)==2 and prefix[1][1]:return 3
            return None
        probs=(F(1,8),F(1,2),F(7,8))
        for ps in product(probs,repeat=4):
            p=[{0:1-x,1:x} for x in ps]
            for qs in (tuple(1-x for x in ps),(F(1,2),)*4,ps):
                q=[{0:1-x,1:x} for x in qs]
                direct,chain=m.policy_kl(p,q,choose)
                self.assertAlmostEqual(direct,chain,places=12)
                self.assertGreaterEqual(direct,-1e-12)

    def test_selection_correlates_with_hidden_error(self):
        def choose(prefix):
            if not prefix:return 0
            if len(prefix)==1:return 1+prefix[0][1]
            return None
        actual=F(0)
        marginal_visit=[F(0)]*3
        marginal_cost=[F(0)]*3
        for u in (0,1):
            first={u:F(3,4),1-u:F(1,4)}
            _,visits=m.finite_policy([first,{0:F(1)},{0:F(1)}],choose)
            costs=[0,int(u==0),int(u==1)]
            actual+=m.selected_cost(visits,costs)/2
            for s in range(3):
                marginal_visit[s]+=visits.get(s,0)/2
                marginal_cost[s]+=F(costs[s],2)
        self.assertEqual(actual,F(3,4))
        self.assertEqual(sum(a*b for a,b in zip(marginal_visit,marginal_cost)),F(1,2))

    def test_jitter_cost_independent_orientation(self):
        # Finite second-moment control: auxiliary noise squares 0 or 2
        # with equal probability. Repeated grid coordinate across fresh slots.
        paths=(((0,1,0),F(1,4)),((1,),F(3,4)))
        depth=sum(len(path)*w for path,w in paths)
        cost=sum(w*F(1,4)*sum(z[i] for i in path)
                 for path,w in paths for z in product((0,2),repeat=2))
        self.assertEqual(cost,depth)
        # A noise-aware policy can select its larger square, so orientation matters.
        self.assertGreater(sum(F(max(z),4) for z in product((0,2),repeat=2)),1)

    def test_crossing_tail_algebra(self):
        for V,J,x in product((0.001,0.2,2.0),(0.0,0.001,0.7,2.0),(0.1,1.0,30.0)):
            theta,z=m.crossing_parameters(V,J,x)
            self.assertLessEqual(theta*J,1+1e-12)
            self.assertGreaterEqual(theta*z-theta*theta*V+1e-12,x)
        for i in range(-100,101):
            u=i/100
            self.assertLessEqual(math.exp(u)-1-u,u*u+1e-15)

    def test_exponent_balance(self):
        for ell in (F(0),F(1,10),F(1,5),F(249,1000)):
            a,b,p=m.power_budget(ell)
            c=(1-4*ell)/10
            self.assertEqual(min(p.values()),c)
            self.assertEqual(p["rounding"],p["jitter"])
            self.assertEqual(p["jitter"],p["bracket"])
            self.assertEqual(b,a/2)
            self.assertTrue(all(x>0 for x in p.values()))

    def test_exponential_menu_and_chronology(self):
        for depth in range(1,9):
            times=[m.binary_menu_time(j,p,depth)
                   for j in range(depth) for p in range(2**j)]
            self.assertEqual(len(set(times+[F(1)])),2**depth)
            self.assertEqual(times,sorted(times))
            for bits in product((0,1),repeat=depth):
                prefix=0
                path=[]
                for j,bit in enumerate(bits):
                    path.append(m.binary_menu_time(j,prefix,depth))
                    prefix=2*prefix+bit
                self.assertTrue(all(x<y for x,y in zip(path,path[1:]+[F(1)])))

    def test_outside_contract(self):
        with self.assertRaises(ValueError):m.power_budget(F(1,4))
        with self.assertRaises(ValueError):m.binary_menu_time(2,4,3)
        with self.assertRaises(ValueError):m.finite_policy([{0:F(1)}],lambda p:0)
        with self.assertRaises(ValueError):m.crossing_parameters(0,1,1)


if __name__=="__main__":unittest.main()
