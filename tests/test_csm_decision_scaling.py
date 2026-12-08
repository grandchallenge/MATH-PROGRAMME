from fractions import Fraction as F
from math import factorial
from pathlib import Path
import sys
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"research/csm-001"))
import decision_scaling as m

class DecisionScalingTests(unittest.TestCase):
    def test_physical_response_and_pivotality(self):
        self.assertEqual(m.GAP,F(729,11536))
        self.assertEqual(m.PROB[1,-1],m.PROB[-1,1])
        self.assertEqual(m.PROB[1,0],m.PROB[-1,0])
        a=m.truth([1,-1,1]);b=m.truth([1,-1,-1])
        self.assertEqual(a[-1]-a[1],m.GAP/3)
        self.assertEqual(b[-1]-b[1],-m.GAP/3)
        self.assertGreater(a[-1],a[0])
        self.assertGreater(b[1],b[0])

    def test_confidence_and_information_arithmetic(self):
        self.assertGreater(sum(F(5**k,factorial(k)) for k in range(11)),120)
        self.assertGreaterEqual(m.radius(m.N,5)**2,F(5,2*m.N))
        self.assertLessEqual(2*m.radius(m.N,5),m.EPS)
        self.assertEqual(m.information_cap(),F(531441,108487615))
        self.assertEqual([m.full_lower_bound(d) for d in m.SIZES],[2005,34183,549036,8786678])
        self.assertEqual(m.full_storage_lower_bound(65536),62259)
        self.assertLess(m.EPS,m.GAP/2)

    def test_variable_accuracy_physical_mixtures(self):
        for e in (m.GAP/4,m.GAP/16,m.GAP/128):
            a=4*e/m.GAP
            for t in (-1,1):
                for u in m.A:
                    q=m.ring.prior(t);r=m.ring.prior(-t)
                    b=tuple((1+a)*x/2+(1-a)*y/2 for x,y in zip(q,r))
                    p=sum(m.ring.step(b,u,1))
                    self.assertEqual(p,m.diluted_probability(t,u,a))
            self.assertEqual(m.diluted_probability(1,-1,a)-m.diluted_probability(-1,-1,a),4*e)
            mid=(m.PROB[1,-1]+m.PROB[-1,-1])/2
            self.assertEqual(m.information_cap(a),4*e*e/(mid*(1-mid)))

    def test_streaming_and_table_same_observations(self):
        theta=m.population(16,0);o=m.Oracle(theta,7117)
        rows,p=m.collect(16,o.draw,12011,1024)
        self.assertEqual(o.calls,3072)
        self.assertEqual(p.certificate(),m.direct(16,rows,1024))
        self.assertEqual(sum(p.samples.values()),3072)
        self.assertEqual(len(p.successes)+len(p.samples),6)

    def test_frozen_matched_cohort(self):
        for d,actual in zip(m.SIZES,(1,0,0,0)):
            rows=[m.experiment(d,s) for s in range(8)]
            self.assertTrue(all(x["trials"]==98304 for x in rows))
            self.assertTrue(all(x["certificate"]<=m.EPS for x in rows))
            self.assertTrue(all(x["regret"]==x["table_regret"]==0 for x in rows))
            self.assertEqual(sum(x["table_error"]<=m.EPS for x in rows),actual)
            self.assertTrue(all(x["table_radius"]>m.EPS for x in rows))
            self.assertTrue(all(x["table_bound"]>m.EPS for x in rows))

if __name__=="__main__":unittest.main()
