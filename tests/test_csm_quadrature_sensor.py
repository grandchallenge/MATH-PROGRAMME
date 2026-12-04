from fractions import Fraction as F
from pathlib import Path
import importlib.util, math, cmath
import unittest

root=Path(__file__).resolve().parents[1]/"research/csm-001"
def load(name):
    spec=importlib.util.spec_from_file_location(name,root/(name+".py"))
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    return m
s=load("quadrature_sensor");p=load("sensor_phase");e=load("evidence_weighted");g=load("general_sensor");m=load("multimode_calibration")
grid=[(R,r) for R in (3,4,5,6,7,8) for r in (F(1,8),F(1,4),F(1,2),F(1))]
jgrid=[(F(x,y),R) for x in (1,2,4,8) for y in (1,10,100,1000) for R in (4,6,8)]

class QuadratureTests(unittest.TestCase):
    def test_rotational_moments(self):
        for N,k in ((64,1),(96,2),(192,3),(384,1)):
            for phase in (0.,.234,math.pi/2):
                w=[math.sqrt(2/N)*math.cos(2*math.pi*k*i/N+phase) for i in range(N)]
                self.assertAlmostEqual(sum(x*x for x in w),1)
                self.assertAlmostEqual(N*sum(x**4 for x in w),1.5)
                self.assertAlmostEqual(N*N*sum(x**6 for x in w),2.5)
    def test_damping_diagnostic(self):
        for M in (32,48,96,192):
            for i in range(81):
                A=.5+(M/3-.5)*i/80
                for shift in (0.,.291,math.pi/2):
                    avg=sum(math.sin(A*math.cos(2*math.pi*j/M+shift))**2 for j in range(M))/M
                    self.assertGreaterEqual(17*avg/18,1/13)
                    self.assertGreaterEqual(avg/2,1/24)
    def test_complex_error_identity(self):
        for a in (.1,.5,1):
            for b in (.1,.5,1):
                for th in (-2.,0.,.7):
                    self.assertAlmostEqual(abs(a*cmath.exp(1j*th)-b)**2,(a-b)**2+2*a*b*(1-math.cos(th)))
                    self.assertLessEqual(abs(a*cmath.exp(1j*th)-b)**2,(a-b)**2+a*b*th*th+1e-14)
    def test_kernel_moments(self):
        # Numerical quadrature diagnostics, not the analytical normalization proof.
        n=40000;h=.01;mass=moment=0.
        for i in range(1,n+1):
            x=(i-.5)*h;f=(math.sin(x/4)/(x/4))**4*3/(8*math.pi)
            mass+=2*h*f;moment+=2*h*x*x*f
        self.assertAlmostEqual(mass,1,places=5)
        self.assertTrue(11.7<moment<12.01)
    def test_scalar_improvement(self):
        N=384;S=F(201,100)
        for t in (F(1,2),F(3,4),F(1)):
            D=s.scalar_cdf(N,1,t,S,e.sqrt_bounds,p,e.scalar_sensor_bound,g)
            self.assertLessEqual(D,g.scalar_cdf(N,1,t,S,e.sqrt_bounds,p,e.scalar_sensor_bound))
        self.assertLess(s.scalar_cdf(N,1,F(1,2),S,e.sqrt_bounds,p,e.scalar_sensor_bound,g),F(33,10000))
    def test_reference(self):
        N=384;S=sum(map(abs,p.spin_covariance(m.PinnedRing(N,N//2,F(101,100)**2))))
        z=s.choose_kernel(N,1,[1,1],F(1,2),S,grid,e.sqrt_bounds,p,e.scalar_sensor_bound,g)
        self.assertLess(z[0],F(6,100))
        self.assertEqual(z[0],sum(z[3]))
        self.assertEqual(s.joint_bound(N,1,[0,0],F(1,2),S,grid,jgrid,e.sqrt_bounds,p,e.scalar_sensor_bound,e.general_sensor_bound,g),0)
    def test_rejections(self):
        self.assertIsNone(s.constants(24,1,F(1,2),2))
        with self.assertRaises(ValueError):s.constants(384,96,F(1,2),2)
        with self.assertRaises(ValueError):s.kernel_parts(384,1,[1,1],F(1,2),2,1,2,e.sqrt_bounds,p,e.scalar_sensor_bound,g)
