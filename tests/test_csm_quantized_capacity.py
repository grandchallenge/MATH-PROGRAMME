from fractions import Fraction as F
from pathlib import Path
import importlib.util
import math
import unittest

path=Path(__file__).resolve().parents[1]/"research/csm-001/quantized_capacity.py"
spec=importlib.util.spec_from_file_location("quantized_capacity",path)
s=importlib.util.module_from_spec(spec);spec.loader.exec_module(s)

class QuantizedCapacityTests(unittest.TestCase):
    def test_exact_kernel(self):
        for d in (F(1),F(1,3),F(7,2)):
            self.assertEqual(s.kernel_cdf(-d,d),0)
            self.assertEqual(s.kernel_cdf(d,d),1)
            self.assertEqual(s.kernel_cdf(0,d),F(1,2))
            vals=[s.kernel_cdf(d*F(i,20),d) for i in range(-21,22)]
            self.assertEqual(vals,sorted(vals))
            self.assertTrue(all(a+b==1 for a,b in zip(vals,reversed(vals))))
    def test_brackets_with_atoms(self):
        for l,r in [(F(-1),F(1)),(F(1,4),F(1,3)),(F(0),F(0))]:
            for d in [F(1,10),F(1)]:
                for x in [l,r,*[F(i,30) for i in range(-100,101)]]:
                    lo,hi=s.bracket(x,l,r,d)
                    for inside in [l<x<r,l<=x<=r,l<=x<r,l<x<=r]:
                        self.assertTrue(0<=lo<=int(inside)<=hi<=1)
                    if min(abs(x-l),abs(x-r))>2*d:self.assertEqual(lo,hi)
    def test_score_and_orthogonal_sensor(self):
        a=[F(1),F(1,2),F(-1,2),F(-1),F(-1,2),F(1,2)]
        b=[F(0),F(1),F(1),F(0),F(-1),F(-1)]
        for t in (F(1,3),F(1,2),F(1)):
            v=s.noise_variance(t)
            for x in (0,1):
                p=[t*F(2-x,3),1-t,t*F(1+x,3)]
                m=sum(z*w for z,w in zip((-1,0,1),p))
                self.assertEqual(m,t*(2*x-1)/3)
                self.assertEqual(sum(w*(z-m)**2 for z,w in zip((-1,0,1),p)),v)
            self.assertEqual(v*sum(x*y for x,y in zip(a,b)),0)
            # The rational cosine and sine directions are orthogonal before normalization.
            self.assertEqual(sum(x*x for x in a),3);self.assertEqual(sum(x*x for x in b),4)
        self.assertEqual(s.noise_variance(F(1,2)),F(17,36))
    def test_budget_and_evidence(self):
        for j in (64,128,256,512):
            N=2**j;m,q=s.example_evidence_lower(N)
            self.assertGreaterEqual(m,1)
            self.assertGreaterEqual(float(q),N**(-1/32))
            A,D,R,E=s.transport_budget(N,max(1,m),m,F(1,2),1)
            self.assertLess(A,2);self.assertLessEqual(A**m,N**(1/16))
            self.assertGreaterEqual(D,1);self.assertGreater(R,0)
        self.assertLess(s.sensor_bound(2**256,1,F(1,2)),s.sensor_bound(2**128,1,F(1,2)))
        self.assertEqual(s.ratio_bound(F(1,100),F(1,10)),F(1,5))
        self.assertIsNone(s.ratio_bound(F(1,10),F(1,10)))
    def test_likelihood(self):
        for y in (-2.,0.,2.):
            p=s.gaussian_bin_likelihood(y,-1,1,F(1,2))
            self.assertTrue(0<p<1)
            self.assertAlmostEqual(p,s.gaussian_bin_likelihood(-y,-1,1,F(1,2)))
        self.assertGreater(s.gaussian_bin_likelihood(0,-1,1,F(1,2)),s.gaussian_bin_likelihood(2,-1,1,F(1,2)))
    def test_rejections(self):
        with self.assertRaises(ValueError):s.bracket(0,1,0,1)
        with self.assertRaises(ValueError):s.noise_variance(0)
        with self.assertRaises(ValueError):s.transport_budget(8,2,1,1,1)
        with self.assertRaises(ValueError):s.sensor_bound(10,1,1,0)
