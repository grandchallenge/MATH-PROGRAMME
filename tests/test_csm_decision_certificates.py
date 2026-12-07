from fractions import Fraction as F
from itertools import product
from math import factorial
from pathlib import Path
import sys
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"research/csm-001"))
import decision_certificates as m

class DecisionCertificateTests(unittest.TestCase):
    def test_exact_composition_all_policies(self):
        q=m.exact_tests()
        for p in product(m.A,repeat=2):
            tree=(-1,True,*[(u,False,(u,False,(u,False,None))) for u in p])
            s,r=m.ring.evaluate(tree,m.ring.initial(),4)
            self.assertEqual(m.value(q,p),F(s,1442*128**4))
        self.assertEqual(max(m.value(q,p) for p in product(m.A,repeat=2)),
                         m.ring.solve(4,budget=1)["success"])
        self.assertEqual(m.exact_regret(q,(1,0)),0)

    def test_rational_outward_radius(self):
        self.assertGreater(sum(F(8**j,factorial(j)) for j in range(16)),2160)
        for n in (512,1024,131072):
            lo,hi=m.intervals(n//2,n,9,F(1,20))
            self.assertGreaterEqual((hi-F(1,2))**2,F(4,n))
            self.assertLessEqual(lo,F(1,2))
            self.assertEqual(lo+hi,1)

    def test_regret_bound_box(self):
        # Exhaust all corners of a joint interval box; certificate bounds
        # each policy's regret even when variables are correlated.
        b0={-1:(F(1,10),F(2,10)),0:(F(0),F(1,20)),1:(F(1,5),F(1,4))}
        b1={-1:(F(1,20),F(1,10)),0:(F(1,5),F(3,10)),1:(F(1,10),F(1,5))}
        u,g=m.certificate(b0,set(m.A))
        v,h=m.certificate(b1,set(m.A))
        for q in product(*(b[a] for b in (b0,b1) for a in m.A)):
            true=dict(zip(product(m.Z,m.A),q))
            self.assertLessEqual(m.exact_regret(true,(u,v)),g+h)

    def test_certificate_replay_and_tampering(self):
        p=m.run(0)
        self.assertTrue(p["certified"])
        self.assertEqual(m.verify(p["proof"]),((1,0),F(100293,4194304)))
        with self.assertRaises(ValueError):m.verify(p["proof"][1:])
        with self.assertRaises(ValueError):m.verify(p["proof"][:-1])
        bad=list(p["proof"]);kind,z,u,g,rows=bad[-1]
        bad[-1]=(kind,z,u,F(0),rows)
        with self.assertRaises(ValueError):m.verify(bad)

    def test_paired_cohort(self):
        a=b=opt=0
        for seed in range(12):
            p=m.run(seed);q=m.run(seed,False)
            self.assertTrue(p["certified"] and q["certified"])
            self.assertEqual(m.verify(p["proof"]),(p["policy"],sum(p["gaps"])))
            self.assertEqual(m.verify(q["proof"]),(q["policy"],sum(q["gaps"])))
            self.assertLessEqual(p["true_regret"],sum(p["gaps"]))
            a+=sum(p["counts"].values());b+=sum(q["counts"].values())
            opt+=p["true_regret"]==0
        self.assertEqual((a,b,opt),(3211264,4521984,9))

    def test_fail_closed(self):
        p=m.synthesize(lambda u,n:(0,0),checkpoints=(1,),tolerances=(F(0),F(0)))
        self.assertFalse(p["certified"])
        with self.assertRaises(ValueError):m.verify(p["proof"],checkpoints=(1,))
        with self.assertRaises(ValueError):m.synthesize(lambda u,n:(0,0),checkpoints=(2,1))

if __name__=="__main__":unittest.main()
