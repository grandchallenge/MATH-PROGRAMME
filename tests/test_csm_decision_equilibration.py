from fractions import Fraction as F
from itertools import product
from pathlib import Path
import sys
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"research/csm-001"))
import decision_equilibration as m

class DecisionEquilibrationTests(unittest.TestCase):
    def test_reward_columns(self):
        q=m.c.exact_tests()
        for k,v in m.columns().items():
            self.assertEqual(m.mean(v),q[k])
        for p,v in m.values().items():
            self.assertEqual(m.mean(v),sum(q[z,u] for z,u in enumerate(p)))
        # Independently propagate every point preparation for each policy.
        for i in range(m.N):
            x=tuple(int(j==i) for j in range(m.N))
            for p in m.POL:
                y=m.c.r.advance(x,-1); s=0
                for z,u in enumerate(p):
                    a=m.c.r.branch(y,z)
                    for _ in range(3):a=m.c.r.advance(a,u)
                    s+=sum(v*k for v,k in zip(a,m.K))
                self.assertEqual(s,m.values()[p][i])

    def test_uniform_transport_and_monotonicity(self):
        prev=None
        for w in (0,32,64,80,96,112,128,160,256):
            d=m.drifts(w); gamma=m.pairwise(w)
            self.assertLessEqual(gamma,2*m.c.mixing(w))
            for p in m.POL:
                self.assertLessEqual(m.anchored(w,p),gamma)
                self.assertEqual(m.oracle_regret(w,p),
                    max(max(m.mean(m.values()[q])-m.mean(m.values()[p])+d[q][i]-d[p][i]
                            for q in m.POL) for i in range(m.N)))
            if prev is not None:self.assertLessEqual(gamma,prev)
            prev=gamma

    def test_exact_robust_optimality(self):
        p=(1,0)
        self.assertGreater(m.oracle_regret(97,p),0)
        self.assertEqual(m.oracle_regret(98,p),0)
        self.assertGreater(m.c.mixing(98),F(1,100))
        self.assertEqual(m.spectral_witness(),(True,F(110081223,16777216)))

    def test_matched_reuse(self):
        rows=[]
        for s in range(8):
            p,u=m.source(s)
            self.assertEqual(p,(1,0))
            e=max(u.values())
            old=m.c.trial(s,256,8192)
            self.assertEqual(e,old["gap"])
            t=m.thresholds(p,u)
            for k,w in t.items():
                self.assertLessEqual(m.bounds(w,p,u)[k],F(1,25))
                self.assertGreater(m.bounds(w-1,p,u)[k],F(1,25))
            rows.append(tuple(t[k] for k in ("global_TV","pairwise_contrast","anchored_contrast","competitor_specific")))
        self.assertEqual(tuple(map(sum,zip(*rows))),(1165,822,798,790))

    def test_matched_acquisition(self):
        for w,expected in ((64,(0,0)),(128,(0,5)),(160,(0,7)),(192,(6,7)),(256,(8,8))):
            counts=[0,0]
            for seed in range(8):
                s=m.c.Stream(seed,w);obs={u:s.draw(u,8192) for u in m.A}
                for j,local in enumerate((False,True)):
                    p,u=m.from_counts(obs,8192,w,local)
                    b=m.bounds(w,p,u)["competitor_specific" if local else "global_TV"]
                    counts[j]+=b<=F(1,25)
            self.assertEqual(tuple(counts),expected)

if __name__=="__main__":unittest.main()
