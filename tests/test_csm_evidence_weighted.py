from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path
from math import comb
import importlib.util
import unittest

path=Path(__file__).resolve().parents[1]/"research/csm-001/evidence_weighted.py"
spec=importlib.util.spec_from_file_location("evidence_weighted",path)
s=importlib.util.module_from_spec(spec);spec.loader.exec_module(s)

class EvidenceWeightedTests(unittest.TestCase):
    def test_score_moments(self):
        for t in (F(1,3),F(1,2),F(1)):
            a,b=s.score_moments(t,0),s.score_moments(t,1)
            self.assertEqual(a[0],-b[0])
            self.assertEqual(a[1:],b[1:])
            self.assertEqual(a[1],t-t*t/9)
            self.assertLessEqual(a[2],4*a[1]/3)
        self.assertEqual(s.score_moments(F(1,2),0)[1:],(F(17,36),F(149,324)))
    def test_uniform_bracket_counting(self):
        for N in (6,8,10):
            xs=[tuple(int(i in S) for i in range(N)) for S in combinations(range(N),N//2)]
            p,a,b,_,_=s.uniform_bracket_constants(N)
            def prob(*inds):
                return F(sum(all(x[i]!=x[(i+1)%N] for i in inds) for x in xs),len(xs))
            self.assertEqual(prob(0),p)
            self.assertEqual(prob(0,1),a)
            self.assertEqual(prob(0,2),b)
            self.assertLessEqual(a-p*p,0)
            self.assertEqual(b-p*p,F(N,2*(N-1)**2*(N-3)))
    def test_bracket_enclosure_exact_weights(self):
        for N in (6,8,10):
            p,a,b,b0,_=s.uniform_bracket_constants(N)
            weights=[F(2,N) if i<N//2 else F(0) for i in range(N)]
            e=F(0)
            for S in combinations(range(N),N//2):
                x=[int(i in S) for i in range(N)]
                q=sum(w*int(x[i]!=x[(i+1)%N]) for i,w in enumerate(weights))
                e+=(q-F(1,2))**2/comb(N,N//2)
            self.assertLessEqual(e/4,b0*b0)
    def test_signed_duality_and_zero_evidence(self):
        p=[F(1,1000),F(999,1000),0]
        q=[0,F(998,1000),F(2,1000)]
        u=[p[0],p[1]/2,0];z=[0,q[1]/3,-q[2]]
        err,rel,ef,e1=s.finite_word_budget(p,q,u,z)
        self.assertLessEqual(err,ef+e1);self.assertLessEqual(rel,e1)
        self.assertEqual(ef,max(abs(sum(h*(a-b) for h,a,b in zip(hs,u,z))) for hs in product((-1,1),repeat=3)))
    def test_rare_word_example(self):
        p=[F(1,10**6),1-F(1,10**6)];q=p
        err,rel,ef,e1=s.finite_word_budget(p,q,[p[0],0],[-p[0],0])
        self.assertEqual(err,F(2,10**6));self.assertEqual(err,ef);self.assertEqual(rel+e1,0)
    def test_calibration(self):
        last=F(2)
        for N in (10**4,10**6,10**8):
            eta,Tf,T1,total=s.uniform_reference(N)
            self.assertLess(total,last);last=total
            self.assertEqual(total,2*eta+Tf+T1)
            self.assertGreaterEqual(Tf,T1)
        self.assertLess(s.uniform_reference(10**6)[-1],F(11,1000))
        self.assertLess(s.uniform_reference(10**8)[-1],F(11,10000))
    def test_smoothing_budget(self):
        self.assertEqual(s.general_sensor_bound(100,[1,1],0,F(1,2),F(1,2)),0)
        self.assertLessEqual(s.general_sensor_bound(2**80,[1]*8,16,F(1,2),F(1,100)),2)
        self.assertLessEqual(s.general_sensor_bound(2**80,[1]*8,16,F(1,2),F(1,100)),s.general_sensor_bound(2**80,[8],16,F(1,2),F(1,100)))
        for n in (0,1,2,F(2,3)):
            lo,hi=s.sqrt_bounds(n);self.assertLessEqual(lo*lo,n);self.assertGreaterEqual(hi*hi,n)
    def test_rejections(self):
        with self.assertRaises(ValueError):s.uniform_bracket_constants(5)
        with self.assertRaises(ValueError):s.scalar_sensor_bound(0,2,1)
        with self.assertRaises(ValueError):s.derivative_transport(1,0,-1,1,1)
        with self.assertRaises(ValueError):s.finite_word_budget([1],[1],[2],[0])
