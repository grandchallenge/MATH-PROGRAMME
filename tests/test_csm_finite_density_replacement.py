from fractions import Fraction as F
from pathlib import Path
import importlib.util
import unittest

root=Path(__file__).resolve().parents[1]/"research/csm-001"
def load(name):
    spec=importlib.util.spec_from_file_location(name,root/(name+".py"))
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    return m
s=load("finite_density_replacement")
h=load("homogeneous_memory")
d=load("gradient_erasure")

def model(N,lam):
    xs=h.sector(N,N//2);b=h.ring(N)
    G,p=h.generator(xs,b,[1]*N,[(i,j,lam) for i,j in b])
    return xs,G,p

class WP26Tests(unittest.TestCase):
    def test_exact_block_poisson(self):
        for a in (F(1,2),F(2)):
            N=6;xs,G,p=model(N,a*a);_,deriv,_=d.half_density_static(a)
            coeff=[F(1),F(1,2),F(-1,2),F(-1),F(-1,2),F(1,2)]
            o=s.block_certificate(G,xs,p,coeff,deriv,[range(3),range(3,6)])
            self.assertEqual(o["W"],[u+r for u,r in zip(o["U"],o["R"])])
            self.assertLessEqual(o["fast"],o["energy"])
            self.assertGreater(o["whole"],0)
            self.assertTrue(all(e>=0 for *_,e in o["pieces"]))
            # Triangle inequality in the inverse-generator inner product, squared.
            excess=max(F(0),o["whole"]-o["fast"]-o["slow"])
            self.assertLessEqual(excess**2,4*o["fast"]*o["slow"])
    def test_exact_generator_remainder(self):
        N=6;a=F(2);lam=a*a;xs,G,p=model(N,lam)
        _,deriv,D=d.half_density_static(a)
        c=(1-lam)/(2*(1+lam));coeff=[F(1),F(1,2),F(-1,2),F(-1),F(-1,2),F(1,2)]
        v=[sum(x*y for x,y in zip(coeff,q)) for q in xs]
        z=[sum(coeff[i]*d.psi(q[(i-1)%N],q[i],q[(i+1)%N]) for i in range(N)) for q in xs]
        w=[a-deriv*b for a,b in zip(z,v)]
        # omega=1/2 for N=6
        self.assertEqual(h.mv(G,v),[-D*x-c*y for x,y in zip(v,w)])
    def test_pair_variance(self):
        for lam in (F(1,4),F(4)):
            xs,G,p=model(8,lam);coeff=[1,0,-1,0,-1,0,1,0]
            lo,hi=s.matching_lower(G,xs,p,coeff,[(0,2),(4,6)])
            self.assertGreater(lo,0);self.assertLessEqual(lo,hi)
            # Direct lower bound from pair placement odds and permutation comparison.
            r=max(lam,1/lam);pmin=F(4*4,8*7)/r**8
            active_var=2*pmin*r**2/(1+r**2)**2
            self.assertGreaterEqual(lo,active_var*8)
    def test_scale_and_static(self):
        for N in (16,256,4096,65536):
            l,_,_=s.block_scale(N)
            self.assertLessEqual(l**4,N**3)
            self.assertGreater((l+1)**4,N**3)
        self.assertEqual(d.half_density_static(1)[2],F(1,2))
        self.assertEqual(d.half_density_static(2)[2],F(2,15))
    def test_rejections(self):
        with self.assertRaises(ValueError):s.poisson([[0]],[1],[1])
        with self.assertRaises(ValueError):s.block_scale(4)
