from fractions import Fraction as F
from itertools import product
from pathlib import Path
import sys
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"research/csm-001"))
import purposeful_exploration as m

class PurposefulExplorationTests(unittest.TestCase):
    def test_kernels_and_mass(self):
        q=m.initial()
        self.assertEqual(sum(q),1442)
        for u in m.A:
            for row,ref in zip(m.P[u],m.model.P[u]):
                self.assertEqual(sum(row),m.D)
                self.assertEqual(tuple(F(x,m.D) for x in row),ref)
            p=m.advance(q,u)
            self.assertEqual(sum(p),sum(q)*m.D)
            self.assertEqual(tuple(map(sum,zip(m.branch(p,0),m.branch(p,1)))),p)

    def test_independent_two_stage_enumeration(self):
        q=m.initial()
        scale=sum(q)*m.D**2
        for price in (F(0),F(1,200),F(1,100)):
            values=[]
            for u,v in product(m.A,repeat=2):
                p=m.advance(m.advance(q,u),v)
                values.append(F(sum(x*k for x,k in zip(p,m.K)),scale))
            for u,v,w in product(m.A,repeat=3):
                p=m.advance(q,u)
                s=sum(sum(x*k for x,k in zip(m.advance(m.branch(p,z),a),m.K))
                      for z,a in enumerate((v,w)))
                values.append(F(s,scale)-price)
            self.assertEqual(m.solve(2,price)["value"],max(values))

    def test_hard_cap_frontier_and_compiled_policy(self):
        expected=(F(66729126335,193541963776),F(17787180025,48385490944),
                  F(17847140713,48385490944),F(17878646729,48385490944))
        def max_reads(tree):
            if tree is None:return 0
            u,read,*children=tree
            return int(read)+max(map(max_reads,children))
        for b,v in enumerate(expected):
            p=m.solve(4,budget=b)
            self.assertEqual(p["success"],v)
            self.assertLessEqual(max_reads(p["tree"]),b)
            s,r=m.evaluate(p["tree"],m.initial(),4)
            self.assertEqual(F(s,sum(m.initial())*m.D**4),v)
            self.assertEqual(F(r,sum(m.initial())*m.D**4),p["reads"])

    def test_pricing_and_conditional_stop(self):
        p=m.solve(4,F(1,100))
        self.assertEqual(p["value"],F(432583127889,1209637273600))
        self.assertEqual(p["reads"],1)
        self.assertGreater(p["value"],m.solve(4,F(1,100),mode="never")["value"])
        self.assertGreater(p["value"],m.solve(4,F(1,100),mode="always")["value"])
        q=m.solve(4,F(1,1000))
        self.assertEqual(q["reads"],F(18113,11536))
        self.assertEqual(m.solve(4,F(1,20))["reads"],0)
        for sol,c in ((p,F(1,100)),(q,F(1,1000))):
            s,r=m.evaluate(sol["tree"],m.initial(),4)
            self.assertEqual((s-c*r)/(sum(m.initial())*m.D**4),sol["value"])

    def test_preparation_overlap_and_observable_posterior(self):
        self.assertEqual(m.initial_error_floor(),F(65,721))
        for z,p,post in ((0,F(16495,23072),F(7883,16495)),
                         (1,F(6577,23072),F(3653,6577))):
            a=m.model.word(1,(-1,),(z,))
            b=m.model.word(-1,(-1,),(z,))
            self.assertEqual((a+b)/2,p)
            self.assertEqual(a/(a+b),post)
        # TV of full active words cannot exceed initial TV.
        for acts in product(m.A,repeat=2):
            tv=sum(abs(m.model.word(1,acts,z)-m.model.word(-1,acts,z))
                   for z in product((0,1),repeat=2))/2
            self.assertLessEqual(tv,1-2*m.initial_error_floor())

    def test_complementary_information(self):
        self.assertEqual(m.xor_value(()),F(1,2))
        self.assertEqual(m.xor_value((0,)),F(1,2))
        self.assertEqual(m.xor_value((1,)),F(1,2))
        self.assertEqual(m.xor_value((0,1)),1)
        self.assertGreater(m.xor_value((0,1))-F(2,5),m.xor_value(()))

    def test_invalid_contract(self):
        with self.assertRaises(ValueError):m.solve(0)
        with self.assertRaises(ValueError):m.solve(2,F(-1))
        with self.assertRaises(ValueError):m.solve(2,budget=-1)
        with self.assertRaises(ValueError):m.initial((0,0))

if __name__=="__main__":unittest.main()
