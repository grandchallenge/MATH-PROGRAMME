from fractions import Fraction as F
from pathlib import Path
import importlib.util, math, cmath
import unittest

root=Path(__file__).resolve().parents[1]/"research/csm-001"
def load(name):
    spec=importlib.util.spec_from_file_location(name,root/(name+".py"))
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    return m
s=load("rectangle_corrections");d=load("distinct_harmonics");p=load("sensor_phase");e=load("evidence_weighted");g=load("general_sensor");q=load("quadrature_sensor");m=load("multimode_calibration")
grid=[(R,r,w) for R in (3,4,5,6,7,8) for r in (F(1,8),F(1,4),F(1,2),F(1)) for w in (F(1,8),F(1,4),F(1,2),F(1))]
def calc(N,modes,S):
    return s.choose(N,modes,[1]*len(modes),S,grid,e.sqrt_bounds,p,e.scalar_sensor_bound,g,q,d)

class RectangleTests(unittest.TestCase):
    def test_log_phase_remainders(self):
        for i in range(-100,101):
            u=i/100
            z=math.cos(u/2)*(math.cos(u/2)+1j*math.sin(u/2)/3)
            L=math.log(abs(z));theta=cmath.phase(z)-u/6
            self.assertLessEqual(abs(L+17*u*u/72-float(s.L4)*u**4),u**6/80+1e-14)
            self.assertLessEqual(abs(theta-float(s.P3)*u**3),abs(u)**5/300+1e-14)
    def test_site_tensor_norms(self):
        for modes,C in (([(1,'c')],1.5), ([(1,'c'),(1,'s')],4), ([(1,'c'),(2,'c')],5), ([(1,'c'),(2,'c'),(3,'s')],18)):
            N=96;p0=len(modes)
            a=[sum(2/N*(math.cos(2*math.pi*k*i/N) if typ=='c' else math.sin(2*math.pi*k*i/N))**2 for k,typ in modes) for i in range(N)]
            self.assertAlmostEqual(sum(a),p0)
            self.assertLessEqual(N*sum(v*v for v in a),C+1e-12)
            self.assertLessEqual(N*N*sum(v**3 for v in a),2*p0*C+1e-12)
    def test_boundary_integrals(self):
        # Integral of Gaussian derivatives telescopes over bins; compare finite differences.
        v=17/36
        def phi(x):return math.exp(-x*x/(2*v))/math.sqrt(2*math.pi*v)
        def H(x,k):
            if k==0:return phi(x)
            if k==1:return -x/v*phi(x)
            if k==2:return (x*x/v**2-1/v)*phi(x)
            if k==3:return (-x**3/v**3+3*x/v**2)*phi(x)
        for j in (1,2,3):
            for a,b in ((-2,0),(0,1),(-1,2)):
                self.assertAlmostEqual(sum(H(x,j)-H(y,j) for x,y in ((0,a),(b,0))),H(b,j)-H(a,j))
                self.assertAlmostEqual((H(b+1e-5,j-1)-H(b-1e-5,j-1))/(2e-5),H(b,j),places=6)
    def test_leading(self):
        a,b=s.leading_bound(384,[(1,'c'),(2,'c')],2,e.sqrt_bounds)
        self.assertGreater(a,0);self.assertGreater(b,0);self.assertLess(a+b,F(1,100))
        self.assertEqual(s.leading_bound(768,[(1,'c'),(2,'c')],2,e.sqrt_bounds),(a/2,b/2))
    def test_finite_reference(self):
        N=384;S=sum(map(abs,p.spin_covariance(m.PinnedRing(N,N//2,F(101,100)**2))))
        modes=[(1,'c'),(2,'c')]
        a=calc(N,modes,S);b=d.choose(N,modes,[1,1],F(1,2),S,grid,e.sqrt_bounds,p,e.scalar_sensor_bound,g,q)
        self.assertLess(a[0],b[0]);self.assertEqual(a[0],sum(a[-1]))
    def test_three_modes(self):
        z=calc(10**6,[(1,'c'),(2,'c'),(3,'s')],2)
        self.assertLess(z[0],F(1,1000))
    def test_rejections_and_constant(self):
        with self.assertRaises(ValueError):s.choose(384,[(1,'c'),(1,'c')],[1,1],2,grid,e.sqrt_bounds,p,e.scalar_sensor_bound,g,q,d)
        z=s.choose(384,[(1,'c'),(2,'c')],[0,0],2,grid,e.sqrt_bounds,p,e.scalar_sensor_bound,g,q,d)
        self.assertEqual(z[0],0)
