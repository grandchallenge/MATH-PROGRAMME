from fractions import Fraction as F
from pathlib import Path
import importlib.util, math, cmath
import unittest

root=Path(__file__).resolve().parents[1]/"research/csm-001"
def load(name):
    spec=importlib.util.spec_from_file_location(name,root/(name+".py"))
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    return m
s=load("threshold_mass");r=load("rectangle_corrections");d=load("distinct_harmonics");p=load("sensor_phase");e=load("evidence_weighted");g=load("general_sensor");q=load("quadrature_sensor");m=load("multimode_calibration")
grid=[(R,r0,w) for R in (3,4,5,6,7,8) for r0 in (F(1,8),F(1,4),F(1,2),F(1)) for w in (F(1,8),F(1,4),F(1,2),F(1))]
def calc(N,modes,cuts,S):
    return s.choose(N,modes,cuts,S,grid,e.sqrt_bounds,p,e.scalar_sensor_bound,g,q,d,r)
class ThresholdTests(unittest.TestCase):
    def test_kernel_first_moment(self):
        h=.01
        z=sum(2*h*x*3/(8*math.pi)*(math.sin(x/4)/(x/4))**4 for x in ((i+.5)*h for i in range(40000)))
        self.assertAlmostEqual(z,12*math.log(2)/math.pi,places=3)
        self.assertLess(z,float(s.J1))
    def test_mass_integral(self):
        N=384;S=F(2);a=.2
        D,ex=s.scalar_mass_constants(N,1,S,e.sqrt_bounds,p,r.up)
        T=math.sqrt(2*N)*N/3
        low=(9/160*3/(8*math.sqrt(math.pi)*a**2.5)+math.sqrt(5*float(S)/2)/(126*math.pi*a*a))/N
        self.assertGreaterEqual(float(D),low+2*T/math.pi*math.exp(-N/13))
        self.assertGreaterEqual(float(ex),2*math.pi/T)
        self.assertIsNone(s.scalar_mass_constants(24,1,2,e.sqrt_bounds,p,r.up))
    def test_local_cut(self):
        args=(F(500**2),F(2),e.sqrt_bounds,p,r.up)
        center=s.gaussian_cross(0,*args)
        self.assertLess(s.gaussian_cross(5,*args),center/4)
        self.assertEqual(s.gaussian_cross(5,*args),s.gaussian_cross(-5,*args))
    def test_tensor(self):
        N=96
        a,b=s.tensor_leading(N,[(1,'c'),(2,'c')],2,e.sqrt_bounds,r)
        self.assertLess(a,r.leading_bound(N,[(1,'c'),(2,'c')],2,e.sqrt_bounds)[0])
        w=[[math.sqrt(2/N)*math.cos(2*math.pi*k*i/N) for k in (1,2)] for i in range(N)]
        from itertools import product
        norm=sum(sum(math.prod(x[j] for j in ix) for x in w)**2 for ix in product(range(2),repeat=4))
        self.assertAlmostEqual(N*N*norm,10.5)
    def test_boundary_formula(self):
        z=s.binary_boundary_correction([[.4,.2],[-.1,.3]],[1,-1],[0,1],[.2,-.1])
        self.assertAlmostEqual(sum(z.values()),0,places=14)
        self.assertTrue(any(abs(x)>1e-8 for x in z.values()))
        a=s.binary_boundary_correction([[.4],[-.1]],[1,-1],[0],[0])
        self.assertAlmostEqual(a[(0,)],-(.4**3+.1**3)/(81*float(s.V)*math.sqrt(2*math.pi*float(s.V))))
    def test_reference(self):
        N=384;S=sum(map(abs,p.spin_covariance(m.PinnedRing(N,N//2,F(101,100)**2))))
        modes=[(1,'c'),(2,'c')]
        a=calc(N,modes,[[0],[0]],S);b=r.choose(N,modes,[1,1],S,grid,e.sqrt_bounds,p,e.scalar_sensor_bound,g,q,d)
        self.assertLess(a[0],b[0]);self.assertLess(a[0],F(4,100))
        self.assertLess(calc(N,modes,[[5],[5]],S)[0],a[0])
        self.assertEqual(calc(N,modes,[[],[]],S)[0],0)
    def test_rejections(self):
        with self.assertRaises(ValueError):calc(384,[(1,'c'),(2,'c')],[[1,0],[0]],2)
        with self.assertRaises(ValueError):s.scalar_mass_constants(384,96,2,e.sqrt_bounds,p,r.up)
