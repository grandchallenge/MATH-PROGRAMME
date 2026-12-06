from pathlib import Path
from fractions import Fraction as F
from itertools import product
import importlib.util,unittest
root=Path(__file__).resolve().parents[1]/"research/csm-001"
sp=importlib.util.spec_from_file_location("phase_episode_relaxation",root/"phase_episode_relaxation.py")
z=importlib.util.module_from_spec(sp);sp.loader.exec_module(z)
class EpisodeTests(unittest.TestCase):
    def test_finite_energy(self):
        c,C=z.finite_energy_constants(4)
        self.assertEqual(c,F(1,257));self.assertEqual(C,4**8)
    def test_center_and_relax(self):
        xs,P,pi=z.surrogate(F(1,100))
        f=z.centered_indicator(xs,lambda x:x[1],lambda x:x[0],F(1,2),F(1,2))
        self.assertEqual(z.relaxation_oracle(P,pi,[f],0)[1],(F(1,4),))
        self.assertEqual(z.relaxation_oracle(P,pi,[f],1)[1],(0,))
        phase=[F(x[0]) for x in xs]
        self.assertEqual(z.relaxation_oracle(P,pi,[phase],2)[1],(F(49,50)**4,))
    def test_nontrivial_reversible_relaxation(self):
        xs,P,pi=z.surrogate(F(1,100))
        P=[[F(i==j,2)+P[i][j]/2 for j in range(4)] for i in range(4)]
        f=z.centered_indicator(xs,lambda x:x[1],lambda x:x[0],F(1,2),F(1,2))
        for k in (0,1,2,8):
            self.assertEqual(z.relaxation_oracle(P,pi,[f],k)[1],(F(1,4)**(k+1),))
    def test_episode_budget(self):
        a,b,p=z.episode_budget(F(1,100),F(1,1000),F(1,1000),0,3,3)
        self.assertEqual(p,(F(3,1000),)*2)
        self.assertEqual((a,b),(F(16,1000),F(32,1000)))
        a,b,p=z.episode_budget(0,0,0,F(1,100),2,8)
        self.assertEqual(a,F(1,50));self.assertEqual(b,F(1,25))
    def test_bayes(self):
        self.assertEqual(z.phase_belief(F(1,2),[(F(2,3),F(1,3)),(F(1,3),F(2,3))]),F(1,2))
        self.assertEqual(z.phase_belief(F(1,2),[(F(2,3),F(1,3))]*2),F(4,5))
    def test_adaptive_episode_fixture(self):
        # Different first outcomes select different gap lengths; phase changes slowly.
        xs,P,pi=z.surrogate(F(1,100))
        actual={};ref={}
        def likelihood(x,b):return F(2 if x[0]==(1 if b else -1) else 1,3)
        for i,x in enumerate(xs):
            for a in (0,1):
                mass=pi[i]*likelihood(x,a)
                v=[F(j==i) for j in range(4)]
                for _ in range(1+a):
                    v=[sum(v[k]*P[k][j] for k in range(4)) for j in range(4)]
                for b in (0,1):
                    key=(x[0],a,b)
                    actual[key]=actual.get(key,0)+mass*sum(v[j]*likelihood(y,b) for j,y in enumerate(xs))
                    ref[key]=ref.get(key,0)+mass*likelihood(x,b)
        self.assertEqual(sum(actual.values()),1);self.assertEqual(sum(ref.values()),1)
        self.assertGreater(z.tv(actual,ref),0)
        self.assertLessEqual(z.tv(actual,ref),z.episode_budget(0,F(2,100),0,0,2,2)[0])
    def test_invalid(self):
        with self.assertRaises(ValueError):z.finite_energy_constants(0)
        with self.assertRaises(ValueError):z.episode_budget(0,0,0,0,0,1)
        with self.assertRaises(ValueError):z.phase_belief(0,[(1,0)])
