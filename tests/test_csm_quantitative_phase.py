from fractions import Fraction as F
from itertools import product
from pathlib import Path
from math import log
import importlib.util
import unittest

root=Path(__file__).resolve().parents[1]/"research/csm-001"
spec=importlib.util.spec_from_file_location("wp28",root/"quantitative_phase.py")
s=importlib.util.module_from_spec(spec);spec.loader.exec_module(s)

class WP28Tests(unittest.TestCase):
    def test_fourier_product_moments(self):
        a={(0,0):F(1,2),(1,0):F(1,4),(-1,0):F(1,4)}
        b={(0,0):F(1,2),(0,2):F(1,4),(0,-2):F(1,4)}
        c={(1,1):F(1,2),(-1,-1):F(-1,2)}
        ms=[s.fourier_moments(v) for v in (a,b,c)]
        actual=s.fourier_moments(s.convolution(s.convolution(a,b),c))
        self.assertLessEqual(actual[0],ms[0][0]*ms[1][0]*ms[2][0])
        for p in (1,2,3):
            self.assertLessEqual(actual[p],3**(p-1)*sum(m[p] for m in ms))
    def test_budget_growth(self):
        vals=[s.budget(2**(16*j),2**j,2**j) for j in (1,2,3,4)]
        self.assertTrue(all(a>b for a,b in zip(vals,vals[1:])))
        self.assertEqual(s.budget(65536,2,2,F(1,8)),8*s.budget(65536,2,2))
    def test_ratio_certificate(self):
        for a,b,c,d in [(F(1,3),F(1,2),F(1,4),F(3,4)),
                        (F(-1,4),F(1,3),F(2,5),F(1,2))]:
            self.assertLessEqual(abs(a/b-c/d),(abs(a-c)+abs(b-d))/max(b,d))
    def test_collision_entropy(self):
        xs=list(product((0,1),repeat=6))
        w=[F(3)**sum(x[i]==x[(i+1)%6] for i in range(6)) for x in xs]
        p=[v/sum(w) for v in w];z,q=s.collision_marginal(p,[sum(x) for x in xs])
        self.assertGreaterEqual(z,F(1,7))
        self.assertLessEqual(s.relative_entropy(q,p),log(7))
        self.assertEqual(q,q[::-1])
        # Direct two-layer collision marginal, small finite reference only.
        ref=[a*sum(b for y,b in zip(xs,p) if sum(y)==sum(x))/z for x,a in zip(xs,p)]
        self.assertEqual(q,ref)
    def test_finite_annulus_tilts(self):
        xs=list(product((0,1),repeat=5))
        edges=[(0,i) for i in range(1,5)]
        for boundary in (F(1,4),F(4)):
            w=[F(4)**sum(x[i]==x[j] for i,j in edges)*boundary**sum(x[1:]) for x in xs]
            p=[v/sum(w) for v in w]
            plus=s.tilt(p,xs,{i:2 for i in range(1,5)})
            minus=s.tilt(p,xs,{i:F(1,2) for i in range(1,5)})
            self.assertEqual(s.tilt(plus,xs,{i:F(1,2) for i in range(1,5)}),p)
            self.assertGreater(s.observed_plus(plus,xs,F(1,2)),s.observed_plus(minus,xs,F(1,2)))
            self.assertEqual(sum(plus),1)
    def test_rejections(self):
        with self.assertRaises(ValueError):s.budget(16,5,1)
        with self.assertRaises(ValueError):s.tilt([F(1)],[(1,)],{0:0})
