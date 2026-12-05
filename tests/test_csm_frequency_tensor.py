from fractions import Fraction as F
from pathlib import Path
from functools import lru_cache
import importlib.util, math
import unittest
root=Path(__file__).resolve().parents[1]/"research/csm-001"
def load(name):
    spec=importlib.util.spec_from_file_location(name,root/(name+".py"))
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    return m
s=load("frequency_tensor");h=load("threshold_mass");r=load("rectangle_corrections");d=load("distinct_harmonics");p=load("sensor_phase");e=load("evidence_weighted");g=load("general_sensor");q=load("quadrature_sensor");m=load("multimode_calibration")
grid=[(R,r0,w) for R in (3,4,5,6,7,8) for r0 in (F(1,8),F(1,4),F(1,2),F(1)) for w in (F(1,8),F(1,4),F(1,2),F(1))]
betas=[F(0),F(1,3),F(2,5),F(9,20),F(23,50)]
modes=[(1,'c'),(2,'c')]
def calc(N,S,spec=None,ms=modes,bs=betas,cuts=None):
    return s.choose(N,ms,[[0]]*len(ms) if cuts is None else cuts,S,spec,grid,bs,e.sqrt_bounds,p,e.scalar_sensor_bound,g,q,d,r,h)
class FrequencyTests(unittest.TestCase):
    def test_strip(self):
        N=384;geo=d.geometry(N,modes,F(1,2),2,e.sqrt_bounds,p)
        z=s.strip_geometry(N,modes,geo,F(2,5),e.sqrt_bounds,p,r.up)
        self.assertGreater(z['T02'],4*geo['T02'])
        self.assertGreater(z['E'],18)
        self.assertEqual(s.strip_geometry(N,modes,geo,0,e.sqrt_bounds,p,r.up),geo)
        for n in range(101):
            x=n/200
            self.assertLessEqual(math.sinh(x),1.05*x+1e-15)
    def test_spectral_exact_uniform(self):
        N=48;spec=lambda k:F(N,N-1)
        vv,mu=s.pair_spectral(N,spec,e.sqrt_bounds)
        for j in range(4):
            a=[(2/N)**1.5*math.cos(2*math.pi*i/N)**(3-j)*math.cos(4*math.pi*i/N)**j for i in range(N)]
            var=N/(N-1)*sum(x*x for x in a)-sum(a)**2/(N-1)
            self.assertAlmostEqual(float(vv[j]),var,places=14)
        self.assertGreaterEqual(float(mu[0]),math.sqrt(N/(N-1))/6)
    def test_interacting_spectrum(self):
        N=14;C=p.spin_covariance(m.PinnedRing(N,N//2,F(101,100)**2))
        sp=s.spin_spectrum(C,m.cos_bounds)
        self.assertEqual(sp(0),0)
        vv,_=s.pair_spectral(N,sp,e.sqrt_bounds)
        for j in range(4):
            a=[(2/N)**1.5*math.cos(2*math.pi*i/N)**(3-j)*math.cos(4*math.pi*i/N)**j for i in range(N)]
            var=sum(float(C[(l-i)%N])*x*y for i,x in enumerate(a) for l,y in enumerate(a))
            self.assertAlmostEqual(float(vv[j]),var,places=13)
            self.assertGreaterEqual(float(vv[j])+1e-15,var)
        self.assertEqual(sp(1),sp(N+1))
    def test_derivative_envelopes(self):
        for i in range(-500,501):
            y=i/50
            self.assertLessEqual(abs(y*y-1)*math.exp(-y*y/2),1+1e-14)
            self.assertLessEqual(abs(3-y*y)*math.exp(-y*y/2),3+1e-14)
    def test_smoothed_bin(self):
        N=384;sp=lambda k:F(N,N-1)
        z,G=s.bin_leading(N,sp,F(2000**2),e.sqrt_bounds,h,r)
        self.assertLess(z,G)
        self.assertLess(z,F(1,1000))
    def test_reference(self):
        N=384;C=p.spin_covariance(m.PinnedRing(N,N//2,F(101,100)**2));S=sum(map(abs,C))
        sp=s.spin_spectrum(C,m.cos_bounds)
        z=calc(N,S,sp);old=h.choose(N,modes,[[0],[0]],S,grid,e.sqrt_bounds,p,e.scalar_sensor_bound,g,q,d,r)
        self.assertLess(z[0],old[0]);self.assertLess(z[0],F(25,1000))
        self.assertEqual(z[0],sum(z[5]))
        self.assertLess(z[5][0],F(1,1000))
    def test_general_and_constant(self):
        z=calc(10000,2,None,[(1,'c'),(2,'c'),(3,'s')])
        self.assertLess(z[0],F(2,1000))
        self.assertEqual(calc(384,2,None,cuts=[[],[]])[0],0)
    def test_invalid(self):
        geo=d.geometry(384,modes,F(1,2),2,e.sqrt_bounds,p)
        with self.assertRaises(ValueError):s.strip_geometry(384,modes,geo,F(1,2),e.sqrt_bounds,p,r.up)
        with self.assertRaises(ValueError):s.pair_spectral(12,lambda k:1,e.sqrt_bounds)
