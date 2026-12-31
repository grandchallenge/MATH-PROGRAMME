from fractions import Fraction as F
from pathlib import Path
import cmath
import importlib.util
import unittest

root=Path(__file__).resolve().parents[1]/"research/csm-001"
def load(name):
    spec=importlib.util.spec_from_file_location(name,root/(name+".py"))
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    return m
s=load("multiscale_readout")
h=load("homogeneous_memory")
f=load("finite_density_replacement")
g=load("gradient_erasure")

class WP33Tests(unittest.TestCase):
    def test_nested_exact_energy(self):
        N=6;a=[F(1),F(1,2),F(-1,2),F(-1),F(-1,2),F(1,2)]
        for root in (F(1,2),F(1),F(17,16),F(2)):
            lam=root*root;_,d,_=g.half_density_static(root)
            xs=h.sector(N,N//2);b=h.ring(N)
            G,pi=h.generator(xs,b,[1]*N,[(i,j,lam) for i,j in b])
            bounds,upper,W=s.hierarchy(xs,G,pi,a,d,[3,5,6],f)
            _,E=f.poisson(G,W,pi)
            self.assertLessEqual(E,upper)
            self.assertTrue(all(v>=0 for v in bounds))
            # Nested tower property on every translated interval.
            for i in range(N):
                w=[F(x[i]) for x in xs]
                a3=f.conditional(w,s.labels(xs,s.block(N,i,3)),pi)
                self.assertEqual(f.conditional(a3,s.labels(xs,s.block(N,i,5)),pi),
                                 f.conditional(w,s.labels(xs,s.block(N,i,5)),pi))
    def test_scale_schedule(self):
        for N in (6,8,16,64,1024,65536):
            ls=s.scale_lengths(N)
            self.assertLessEqual(ls[-1],N//2)
            self.assertGreater(ls[-1],(N//2-1)/2)
            self.assertTrue(all(b==2*a+1 for a,b in zip(ls,ls[1:])))
    def test_noise_moments(self):
        for t in (F(1,3),F(1,2),F(1)):
            for x in (0,1):
                m,v,m3=s.readout_moments(x,t)
                self.assertEqual(m,t*(2*x-1)/3)
                self.assertEqual(v,t-t*t/9)
                self.assertLessEqual(m3,8)
    def test_conditional_noise_characteristic(self):
        for N in (6,24,96,384):
            a=[F(1),F(1,2),F(-1,2),F(-1),F(-1,2),F(1,2)]*(N//6)
            t=F(1,2);v=t-t*t/9
            for xs in ([0]*(N//2)+[1]*(N//2),[0,1]*(N//2)):
                cf=1+0j
                for w,x in zip(a,xs):
                    m=t*(2*x-1)/3
                    probs={-1:t*F(2-x,3),0:1-t,1:t*F(1+x,3)}
                    cf*=sum(float(p)*cmath.exp(1j*float(w*(z-m))/N**.5) for z,p in probs.items())
                gauss=cmath.exp(-float(v*sum(w*w for w in a)/(2*N)))
                self.assertLessEqual(abs(cf-gauss),float(s.noise_cf_bound(a,t,N))+1e-13)
    def test_rejections(self):
        with self.assertRaises(ValueError):s.scale_lengths(7)
        with self.assertRaises(ValueError):s.readout_moments(1,0)
        with self.assertRaises(ValueError):s.noise_cf_bound([1],1,2)
