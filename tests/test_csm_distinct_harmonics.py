from fractions import Fraction as F
from pathlib import Path
from itertools import product
import importlib.util, math
import unittest

root=Path(__file__).resolve().parents[1]/"research/csm-001"
def load(name):
    spec=importlib.util.spec_from_file_location(name,root/(name+".py"))
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    return m
s=load("distinct_harmonics");p=load("sensor_phase");e=load("evidence_weighted");g=load("general_sensor");q=load("quadrature_sensor");m=load("multimode_calibration")
grid=[(R,r,w) for R in (3,4,5,6,7,8) for r in (F(1,8),F(1,4),F(1,2),F(1)) for w in (F(1,8),F(1,4),F(1,2),F(1))]
def calc(N,modes,t,S):
    return s.choose(N,modes,[1]*len(modes),t,S,grid,e.sqrt_bounds,p,e.scalar_sensor_bound,g,q)

class DistinctTests(unittest.TestCase):
    def test_geometry(self):
        a=s.geometry(384,[(1,'c'),(2,'s')],F(1,2),2,e.sqrt_bounds,p)
        self.assertTrue(a['special']);self.assertEqual(a['Q'],F(9,4));self.assertGreater(a['E'],18)
        b=s.geometry(384,[(1,'c'),(3,'s')],F(1,2),2,e.sqrt_bounds,p)
        self.assertFalse(b['special']);self.assertEqual(b['Q'],4)
        c=s.geometry(384,[(2,'c'),(4,'s')],F(1,2),2,e.sqrt_bounds,p)
        self.assertEqual(c['M'],192);self.assertEqual(c['K'],2)
        self.assertLess(c['T02'],a['T02'])
    def test_fourth_moments(self):
        for modes in ([(1,'c'),(2,'s')],[(2,'s'),(5,'s')],[(1,'c'),(3,'c')]):
            N=96;geo=s.geometry(N,modes,F(1,2),2,e.sqrt_bounds,p)
            if geo is None:continue
            for j in range(17):
                b=2*math.pi*j/17;coeff=[math.cos(b),math.sin(b)]
                f=[sum(math.sqrt(2)*a*(math.cos(2*math.pi*k*i/N) if typ=='c' else math.sin(2*math.pi*k*i/N)) for a,(k,typ) in zip(coeff,modes)) for i in range(N)]
                self.assertAlmostEqual(sum(x*x for x in f)/N,1)
                self.assertLessEqual(sum(x**4 for x in f)/N,float(geo['Q'])+1e-12)
                self.assertLessEqual(sum(x**6 for x in f)/N,4*float(geo['Q'])+1e-12)
    def test_damping_diagnostic(self):
        for N,modes,coeff in ((384,[(1,'c'),(2,'s')],[.6,.8]),(768,[(1,'c'),(2,'s'),(3,'c')],[1/3,2/3,2/3])):
            geo=s.geometry(N,modes,F(1,2),2,e.sqrt_bounds,p)
            self.assertIsNotNone(geo)
            f=[sum(math.sqrt(2)*a*(math.cos(2*math.pi*k*i/N) if typ=='c' else math.sin(2*math.pi*k*i/N)) for a,(k,typ) in zip(coeff,modes)) for i in range(N)]
            lo=1/math.sqrt(8*len(modes));hi=geo['M']/(4*geo['K']*math.sqrt(2*len(modes)))
            for j in range(101):
                A=lo+(hi-lo)*j/100
                self.assertGreaterEqual(sum(math.sin(A*x)**2 for x in f)/N,float(geo['mean'])-1e-12)
    def test_finite_reference(self):
        N=384;S=sum(map(abs,p.spin_covariance(m.PinnedRing(N,N//2,F(101,100)**2))))
        z=calc(N,[(1,'c'),(2,'c')],F(1,2),S)
        self.assertLess(z[0],F(1,4));self.assertEqual(z[0],sum(z[-1]))
    def test_general_reference(self):
        for t in (F(1,2),F(3,4),F(1)):
            z=calc(10**6,[(1,'c'),(2,'c'),(3,'s')],t,2)
            self.assertLess(z[0],F(1,10))
    def test_empty_quantizer(self):
        z=s.choose(384,[(1,'c'),(2,'c')],[0,0],F(1,2),2,grid,e.sqrt_bounds,p,e.scalar_sensor_bound,g,q)
        self.assertEqual(z[0],0)
    def test_rejections(self):
        with self.assertRaises(ValueError):s.geometry(384,[(1,'c')]*2,F(1,2),2,e.sqrt_bounds,p)
        with self.assertRaises(ValueError):s.geometry(384,[(1,'c'),(2,'s')],0,2,e.sqrt_bounds,p)
        with self.assertRaises(ValueError):s.parts(384,[(1,'c'),(2,'c')],[1,1],F(1,2),2,1,2,1,e.sqrt_bounds,p,e.scalar_sensor_bound,g,q)
