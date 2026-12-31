from fractions import Fraction as F
from pathlib import Path
from itertools import product
import importlib.util, unittest, math
root=Path(__file__).resolve().parents[1]/"research/csm-001"
def load(n):
    s=importlib.util.spec_from_file_location(n,root/(n+".py"))
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
z=load("grid_free_calibration");m=load("multimode_calibration");flow=load("gap_free_flow");local=load("local_energy_policy");solve=load("finite_density_replacement").solve;p=load("sensor_phase");r=load("rectangle_corrections");f=load("frequency_tensor");a=load("adaptive_phase");e=load("evidence_weighted")
def ref(N,H=F(1,10),L=4,K=1):
    return z.reference(N,K,H,L,L,F(101,100),m,flow,local,solve,p,r,f,a,e)
class GridFreeTests(unittest.TestCase):
    def test_likelihood_norm(self):
        H=z.derivative_l1(2,F(1,2),e.sqrt_bounds)
        self.assertEqual(z.derivative_l1(0,F(1,2),e.sqrt_bounds),(0,0,0))
        rr=math.sqrt(4/17)
        # A first Gaussian reading selects the second or third coordinate.
        def der(y,n):
            x=rr*y;phi=math.exp(-x*x/2)/math.sqrt(2*math.pi)
            return [(1+math.erf(x/math.sqrt(2)))/2,rr*phi,-rr**2*x*phi,rr**3*(x*x-1)*phi][n]
        def Fder(y,alpha):
            u,v,w=alpha;P=der(y[0],u)
            H1=2*der(y[1],v)-(v==0)
            H2=2*der(y[2],w)-(w==0)
            return (P*H1 if w==0 else 0)+(((u==0)-P)*H2 if v==0 else 0)
        for y in product((-2.,0.,.75),repeat=3):
            for j in (1,2,3):
                norm=sum(abs(Fder(y,[ix.count(k) for k in range(3)])) for ix in product(range(3),repeat=j))
                self.assertLessEqual(norm,float(H[j-1])+1e-13)
    def test_reverse_additive(self):
        f0,ft,fT,i1,i2=map(F,(2,3,1,7,11))
        M=ft-f0+i1; R=f0-fT+i1+i2;R2=ft-fT+i2
        self.assertEqual((M+R-R2)/2,i1)
    def test_activity_grouping(self):
        N=12;root=F(101,100);lam=root*root
        ring=m.PinnedRing(N,N//2,lam)
        table={}
        for a0,b,c,d in product((0,1),repeat=4):
            odds=lam**((d-a0)*(b-c))
            table[a0,b,c,d]=odds/(1+odds) if b!=c else F(0)
        mu,_,cb=m.local_covariances(N,lam,1+2/(1+root)**2)
        self.assertEqual(local.window_covariance(ring,table,lam),cb)
        self.assertEqual(a.mean_activity(ring,lam),mu)
    def test_zero_query(self):
        b=z.budget(64,1,F(1,10),0,F(1,2),F(1,4),[100],[[1,0],[0,1]],[F(1,100)],[F(1,99)],e.sqrt_bounds,0)
        self.assertEqual(b[0],0)
    def test_physical_rate(self):
        for N in (32,64,384):
            for k in (1,2):
                rho=(22/7)**2*k*k/(3*N*N)
                x=math.pi*k/N
                self.assertGreaterEqual((math.sin(x)/x)**2,1-rho)
    def test_finite(self):
        val,parts,Hs,phys=ref(96)
        self.assertEqual(val,min(1,sum(parts)))
        self.assertTrue(all(x>=0 for x in parts))
        self.assertLess(ref(384)[0],1)
    def test_invalid(self):
        with self.assertRaises(ValueError):z.derivative_l1(-1,F(1,2),e.sqrt_bounds)
        with self.assertRaises(ValueError):z.budget(64,1,1,1,F(1,2),F(1,4),[1],[[1]], [1],[1],e.sqrt_bounds,0)
