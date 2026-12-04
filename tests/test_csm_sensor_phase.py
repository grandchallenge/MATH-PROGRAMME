from fractions import Fraction as F
from itertools import combinations,product
from pathlib import Path
import importlib.util
import math,cmath
import unittest

root=Path(__file__).resolve().parents[1]/"research/csm-001"
def load(name):
    spec=importlib.util.spec_from_file_location(name,root/(name+".py"))
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    return m
s=load("sensor_phase");m=load("multimode_calibration");e=load("evidence_weighted")

class WP40Tests(unittest.TestCase):
    def test_factorization(self):
        for sig in (-1,1):
            law=s.binary_law(sig)
            self.assertEqual(law,{-1:F(3-sig,12),0:F(1,2),1:F(3+sig,12)})
            for u in (0,.2,1,2,7):
                phi=sum(float(p)*cmath.exp(1j*u*z) for z,p in law.items())
                self.assertAlmostEqual(abs(phi-math.cos(u/2)*(math.cos(u/2)+1j*sig*math.sin(u/2)/3)),0)
    def test_low_frequency_envelopes(self):
        for i in range(-100,101):
            u=i/100;t=u/2
            L=math.log(math.cos(t)*math.sqrt(1-8*math.sin(t)**2/9))
            theta=math.atan(math.tan(t)/3)-t/3
            self.assertLessEqual(abs(L+17*u*u/72),3*u**4/80+1e-14)
            self.assertLessEqual(L,-u*u/5+1e-14)
            self.assertLessEqual(abs(theta),abs(u)**3/63+1e-14)
    def test_orbit_tail(self):
        # Diagnostic numerical test; analytic proof uses angular Riemann sum.
        for N,k in ((64,1),(96,2),(128,3),(384,1),(384,2)):
            M=N//math.gcd(N,k)
            for j in range(101):
                A=.5+(M/32-.5)*j/100
                for shift in (0.,.321,math.pi/2):
                    H=sum(math.sin(A*math.cos(2*math.pi*k*i/N+shift))**2 for i in range(N))
                    self.assertGreaterEqual(17*H/18,N/22)
    def test_covariance_exact(self):
        for N in (6,8):
            for lam in (F(1,4),F(1),F(289,256),F(4)):
                ring=m.PinnedRing(N,N//2,lam);row=s.spin_covariance(ring)
                xs=[tuple(int(i in S) for i in range(N)) for S in combinations(range(N),N//2)]
                w=[lam**sum(a*b for a,b in zip(x,x[1:]+x[:1])) for x in xs]
                ref=[sum(p*(2*x[0]-1)*(2*x[j]-1) for x,p in zip(xs,w))/sum(w) for j in range(N)]
                self.assertEqual(row,ref);self.assertEqual(sum(row),0)
    def test_rational_enclosures(self):
        for n in (1,24,96,384):
            self.assertGreaterEqual(float(s.exp_upper(F(n,22))),math.exp(-n/22))
            self.assertGreaterEqual(float(s.log_upper(F(n))),math.log(n))
        self.assertIsNone(s.cdf_budget(24,4,2,e.sqrt_bounds))
        self.assertEqual(s.slot_budget(24,4,2,0,e.sqrt_bounds,e.scalar_sensor_bound),0)
    def test_reference(self):
        for N in (24,48,96,192,384):
            S,parts,slot=s.reference(N,F(101,100),m.PinnedRing,e.sqrt_bounds,e.scalar_sensor_bound)
            self.assertGreaterEqual(S,1)
            self.assertLessEqual(slot,e.scalar_sensor_bound(N,1,F(1,2)))
        self.assertLess(slot,F(3,100))
    def test_rejections(self):
        with self.assertRaises(ValueError):s.binary_law(0)
        with self.assertRaises(ValueError):s.cdf_budget(7,1,1,e.sqrt_bounds)
        with self.assertRaises(ValueError):s.exp_upper(-1)
