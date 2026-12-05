from fractions import Fraction as F
from pathlib import Path
import importlib.util, math
import unittest
root=Path(__file__).resolve().parents[1]/"research/csm-001"
def load(name):
    spec=importlib.util.spec_from_file_location(name,root/(name+".py"))
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    return m
s=load("adaptive_phase");p=load("sensor_phase");e=load("evidence_weighted");r=load("rectangle_corrections");f=load("frequency_tensor");m=load("multimode_calibration");a=load("adaptive_grid_transport")
grids=[1,2,4,8,16,32,64,128]
class AdaptivePhaseTests(unittest.TestCase):
    def test_cubic_identity(self):
        N=64;sig=[1 if i%4 in (0,1) else -1 for i in range(N)]
        # Nonzero Fourier moments in a different half-filled pattern.
        sig=[1 if i<N//2 else -1 for i in range(N)]
        for k in (1,2):
            for trig,sign in ((math.cos,1),(math.sin,-1)):
                b=[math.sqrt(2/N)*trig(2*math.pi*k*i/N) for i in range(N)]
                c=[math.sqrt(2/N)*trig(6*math.pi*k*i/N) for i in range(N)]
                self.assertAlmostEqual(2*N*sum(z*x**3 for z,x in zip(sig,b)),sum(z*(3*x+sign*y) for z,x,y in zip(sig,b,c)),places=12)
    def test_bracket_and_jump(self):
        N=64;sp=lambda k:F(N,N-1);mu=F(N,2*(N-1));rows=s.physical_constants(N,2,sp,mu,m.cos_bounds,e.sqrt_bounds)
        for k,(var,G,mean,J) in enumerate(rows,1):
            self.assertEqual(var,10*F(N,N-1))
            self.assertEqual(mean,mu*G)
            for trig,sign in ((math.cos,1),(math.sin,-1)):
                z=[math.sqrt(2/N)*(3*trig(2*math.pi*k*i/N)+sign*trig(6*math.pi*k*i/N)) for i in range(N)]
                diff=[2*(z[(i+1)%N]-z[i]) for i in range(N)]
                self.assertLessEqual(N*N*sum(x*x for x in diff),float(G)+1e-7)
                self.assertLessEqual(max(map(abs,diff)),float(J)+1e-14)
    def test_reversal_identity(self):
        # Arbitrary endpoint values and drift integrals on two cells.
        f0,ft,fT,d1,d2=map(F,(2,3,1,7,11))
        mt=ft-f0-d1;rt=f0-fT-d1-d2;ru=ft-fT-d2
        self.assertEqual((mt-(rt-ru))/2,ft-f0)
    def test_selection_bias(self):
        # Each hidden fiber chooses the large-cost slot with probability 3/4.
        costs=[]
        for x in (0,1):
            laws=[{x:F(3,4),1-x:F(1,4)},{0:1},{0:1}]
            choose=lambda hist:0 if not hist else 1+hist[0][1] if len(hist)==1 else None
            _,visits=a.finite_policy(laws,choose)
            costs.append(a.selected_cost(visits,[0,int(x==0),int(x==1)]))
        self.assertEqual(sum(costs)/2,F(3,4))
        self.assertGreater(sum(costs)/2,F(1,2))
    def test_path_budget(self):
        N=384;rows=s.physical_constants(N,1,lambda k:2,F(1,2),m.cos_bounds,e.sqrt_bounds)
        x=s.phase_max(N,rows,0,grids,e.sqrt_bounds,p,r.up)
        self.assertGreaterEqual(x[0]**2,40)
        self.assertLessEqual(x[0],x[2])
        a0=s.sensor_budget(N,1,4,rows,F(1,100),grids,e.sqrt_bounds,p,r.up,e.scalar_sensor_bound)
        a1=s.sensor_budget(N,1,4,rows,1,grids,e.sqrt_bounds,p,r.up,e.scalar_sensor_bound)
        self.assertLess(a0[0],a1[0]);self.assertLessEqual(a1[0],a1[4])
        self.assertEqual(s.sensor_budget(N,1,0,rows,1,grids,e.sqrt_bounds,p,r.up,e.scalar_sensor_bound)[0],0)
    def test_interacting_reference(self):
        z,mu,rows=s.reference(384,1,4,F(1,100),F(101,100),grids,m,p,e,r,f)
        self.assertTrue(0<mu<1)
        self.assertLess(z[0],z[4]);self.assertLess(z[0],e.scalar_sensor_bound(384,4,F(1,2)))
    def test_scaling(self):
        # Uniform canonical exact symbolic spectra and activity; fixed horizon.
        vals=[]
        for N in (10**4,10**6,10**8):
            rows=s.physical_constants(N,1,lambda k:F(N,N-1),F(N,2*(N-1)),m.cos_bounds,e.sqrt_bounds)
            z=s.sensor_budget(N,1,1,rows,F(1,10),grids,e.sqrt_bounds,p,r.up,e.scalar_sensor_bound)
            vals.append(z[0]*N)
        self.assertLess(max(vals),10)
    def test_invalid(self):
        with self.assertRaises(ValueError):s.physical_constants(64,3,lambda k:1,F(1,2),m.cos_bounds,e.sqrt_bounds)
        with self.assertRaises(ValueError):s.phase_max(64,[(1,1,1,1)],-1,grids,e.sqrt_bounds,p,r.up)
