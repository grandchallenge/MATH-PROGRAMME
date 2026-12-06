from pathlib import Path
from fractions import Fraction as F
from itertools import product
import importlib.util,unittest,math
root=Path(__file__).resolve().parents[1]/"research/csm-001"
def load(n):
    s=importlib.util.spec_from_file_location(n,root/(n+".py"))
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
z=load("spatial_phase_transport");p=load("local_phase_time_correctors")
class SpatialPhaseTests(unittest.TestCase):
    def test_packing(self):
        k,e=z.packing(128,7)
        self.assertEqual(k,256)
        self.assertGreaterEqual(float(e)**2,math.log(2*(128**2+1))/(2*k))
        self.assertEqual(z.packing(4,3)[0],1)
        self.assertGreaterEqual(z.ceil_log_upper(123),math.log(123))
    def test_entropy_factorization(self):
        # Conditional on equal two-bit parity (one global constraint).
        # Product reference, two separated blocks; marginals stay fair.
        P={x:F(1,8) for x in product((0,1),repeat=4) if sum(x)%2==0}
        self.assertEqual(sum(P.values()),1)
        D=sum(float(v)*math.log(float(v*16)) for v in P.values())
        self.assertAlmostEqual(D,math.log(2))
        for i in range(4):
            self.assertEqual(sum(v for x,v in P.items() if x[i]),F(1,2))
    def test_monotone_marginal_bound(self):
        # A two-site ordered coupling with known mismatches.
        q={(0,0):F(1,4),(1,0):F(1,4),(1,1):F(1,2)}
        P={(0,0):F(1,5),(1,0):F(1,4),(0,1):F(1,20),(1,1):F(1,2)}
        plus={(1,0):F(1,4),(1,1):F(3,4)}
        self.assertLessEqual(z.tv(P,plus),z.tv(P,q)+sum(sum(v for x,v in plus.items() if x[i])-sum(v for x,v in q.items() if x[i]) for i in range(2)))
        self.assertEqual(z.initial_bound(F(3,4),[F(4,5)]*2,F(1,100)),F(13,100))
    def test_path_budget(self):
        self.assertEqual(z.phase_slip(16,3,F(1,1000)),F(49,1000))
        self.assertEqual(z.propagation(2,3,F(1,1000)),F(1,400))
        self.assertEqual(z.prediction_budget(F(1,10),F(1,20),F(1,40)),(F(7,40),F(7,20)))
        self.assertEqual(z.propagation(2,1,0),0)
    def test_prior_and_posterior(self):
        P,C,pn,b=z.finite_prior(4,4,[0,1])
        c=p.ising_torus_counts(4,4);Z=sum(c);_,canonical=p.collision([F(v,Z) for v in c])
        self.assertEqual(C,sum(F(v,Z)**2 for v in c))
        self.assertEqual(b,sum(canonical[7:10]))
        self.assertEqual(sum(P.values()),1)
        self.assertEqual(sum(v for x,v in P.items() if x[0]),pn)
        law={(1,x):v for x,v in P.items()}
        pp,qp=z.observe(law,0,"+",F(1,2));pm,qm=z.observe(law,0,"-",F(1,2))
        up,down,gap,risk=z.phase_local_obstruction(pn,F(1,2),F(1,100000))
        self.assertEqual(sum(v for (_,x),v in qp.items() if x[0]),up)
        self.assertEqual(sum(v for (_,x),v in qm.items() if x[0]),down)
        self.assertGreater(gap,0);self.assertGreater(risk,0)
        self.assertEqual(pp+pm,F(1,2))
        self.assertEqual(sum(z.plus_box(2,4,[0,1]).values()),1)
    def test_local_clock(self):
        # Two layers, one retained cell: a true rung conserves physical count.
        K,b=z.local_clock_kernel(1,4,1,(1,0))
        L,_=z.local_clock_kernel(1,4,1,(0,1))
        self.assertEqual(b,1);self.assertEqual(K[(0,1)],F(1,1+4**8))
        self.assertEqual(K[(0,1)],L[(1,0)]/4**8)
        for x in product((0,1),repeat=8):
            R,n=z.local_clock_kernel(2,4,-1,x)
            self.assertEqual(n,12);self.assertEqual(sum(R.values()),1)
            self.assertTrue(all(sum(y)==sum(x) for y in R))
    def test_invalid(self):
        with self.assertRaises(ValueError):z.packing(8,8)
        with self.assertRaises(ValueError):z.observe({(1,(0,)):1},0,"e",1)
        with self.assertRaises(ValueError):z.phase_local_obstruction(1,1,0)
