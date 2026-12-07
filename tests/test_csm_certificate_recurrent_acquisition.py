from fractions import Fraction as F
from itertools import product
from math import factorial
from pathlib import Path
import sys
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"research/csm-001"))
import certificate_recurrent_acquisition as m

class CertificateTransportTests(unittest.TestCase):
    def test_integer_kernel_and_stationarity(self):
        for w in (0,1,2,64,128,256):
            p=m.power(w); d=m.D**w
            self.assertTrue(all(sum(row)==d for row in p))
            self.assertTrue(all(sum(col)==d for col in zip(*p)))
        self.assertEqual(m.power(3),m.multiply(m.power(2),m.power(1)))

    def test_mixing_and_contraction(self):
        self.assertGreater(m.mixing(64),F(1,10))
        self.assertGreater(m.mixing(128),F(1,100))
        self.assertLess(m.mixing(256),F(27,100000))
        self.assertLess(m.mixing(512),F(8,100000000))
        self.assertTrue(all(m.mixing(w)>=m.mixing(2*w) for w in (64,128,256)))

    def test_exact_symmetry_and_all_policies(self):
        q=m.exact_tests(); t=m.exact_tests(1)
        for z,u in product(m.Z,m.A):
            self.assertEqual(q[z,u],t[z,-u])
        for p in product(m.A,repeat=2):
            pp,g=m.transport(p,F(1,100),reflect=True)
            self.assertEqual(m.regret(q,p),m.regret(t,pp))
            self.assertEqual(g,F(1,100))

    def test_transport_bound_from_every_initial_state(self):
        q=m.exact_tests(); w=64; beta=m.mixing(w); d=m.D**(w+4)
        for row in m.power(w):
            p=m.r.advance(row,-1)
            vals={}
            for z,u in product(m.Z,m.A):
                x=m.r.branch(p,z)
                for _ in range(3):x=m.r.advance(x,u)
                vals[z,u]=F(sum(a*k for a,k in zip(x,m.K)),d)
            for policy in product(m.A,repeat=2):
                self.assertLessEqual(abs(sum(vals[z,u]-q[z,u] for z,u in enumerate(policy))),beta)
                self.assertLessEqual(m.regret(vals,policy),m.regret(q,policy)+2*beta)

    def test_confidence_rounding_and_invalid_evidence(self):
        self.assertGreater(sum(F(6**j,factorial(j)) for j in range(7)),240)
        self.assertGreaterEqual(m.radius(8192)**2,F(3,8192))
        with self.assertRaises(ValueError):m.certify({u:(10,10) for u in m.A},10,F(0))
        with self.assertRaises(ValueError):m.transport((1,0),F(0),F(-1))

    def test_frozen_single_trajectory_cohort(self):
        for seed in range(8):
            p=m.trial(seed,256,8192)
            self.assertEqual(p["policy"],(1,0))
            self.assertEqual(p["mirror"],(-1,0))
            self.assertEqual(p["regret"],0)
            self.assertEqual(p["mirror_regret"],0)
            self.assertLessEqual(p["gap"]+2*m.mixing(256),F(1,25))
            self.assertEqual(p["attempts"],6389760)
        # Cost and sample count include the unobserved wait.
        self.assertEqual(m.trial(0,128,8192)["attempts"],3244032)

if __name__=="__main__":unittest.main()
