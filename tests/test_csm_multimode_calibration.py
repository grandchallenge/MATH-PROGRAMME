from fractions import Fraction as F
from itertools import combinations,product
from pathlib import Path
import importlib.util
import math
import unittest

root=Path(__file__).resolve().parents[1]/"research/csm-001"
def load(name):
    spec=importlib.util.spec_from_file_location(name,root/(name+".py"))
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    return m
s=load("multimode_calibration")
t=load("typical_closure")
e=load("evidence_weighted")
h=load("homogeneous_memory")
f=load("finite_density_replacement")
g=load("gradient_erasure")

class WP37Tests(unittest.TestCase):
    def test_arc_partition(self):
        for N in (6,8,12):
            for lam in (F(1,4),F(1),F(289,256),F(4)):
                a=s.PinnedRing(N,N//2,lam);b=t.IntegerRing(N,N//2,lam)
                self.assertEqual(a.z,b.z)
                for S in ([0],[0,1,2,3],[0,2,4],[0,1,3,4],list(range(N))):
                    for bits in product((0,1),repeat=len(S)):
                        x=dict(zip(S,bits))
                        self.assertEqual(a.partition(x),b.partition(x))
    def test_local_covariances(self):
        for N in (6,8):
            for root in (F(1,2),F(1),F(17,16),F(2)):
                lam=root*root;_,d,D=g.half_density_static(root)
                xs=h.sector(N,N//2);bonds=h.ring(N);G,pi=h.generator(xs,bonds,[1]*N,[(i,j,lam) for i,j in bonds])
                mean,cw,cb=s.local_covariances(N,lam,d)
                def w(x,i):
                    return F(g.psi(x[(i-1)%N],x[i],x[(i+1)%N]))-F(1,2)-d*(F(x[i])-F(1,2))
                def b(x,i):
                    return abs(g.current(x[(i-1)%N],x[i],x[(i+1)%N],x[(i+2)%N],lam))
                self.assertEqual(mean,sum(p*b(x,0) for x,p in zip(xs,pi)))
                for j in range(N):
                    self.assertEqual(cw[j],sum(p*w(x,0)*w(x,j) for x,p in zip(xs,pi)))
                    self.assertEqual(cb[j],sum(p*b(x,0)*b(x,j) for x,p in zip(xs,pi))-mean*mean)
    def test_cosine_enclosures(self):
        pl,ph=s.pi_bounds();self.assertLess(pl,ph);self.assertLess(ph-pl,F(1,10**38))
        for N in (6,8,12,31,128):
            for k in range(N):
                l,u=s.cos_bounds(N,k)
                self.assertLessEqual(l,u);self.assertLessEqual(u-l,F(2,10**16))
                self.assertLessEqual(float(l)-2e-15,math.cos(2*math.pi*k/N))
                self.assertGreaterEqual(float(u)+2e-15,math.cos(2*math.pi*k/N))
    def test_spectral_pair_against_direct_covariance(self):
        for N in (8,12,16):
            root=F(17,16);_,d,D=g.half_density_static(root)
            mean,cw,C=s.local_covariances(N,root*root,d)
            modes=[(k,a) for k in range(1,(N+3)//4) if k<N/4 for a in ('c','s')]
            def wave(mode,i):
                k,a=mode;v=2*math.pi*k*(i+.5)/N
                return math.sqrt(2)*(math.cos(v) if a=='c' else math.sin(v))
            for j,k in product(modes,repeat=2):
                w=[wave(j,i)*wave(k,i) for i in range(N)]
                direct=sum(w[i]*w[l]*float(C[(l-i)%N]) for i in range(N) for l in range(N))/N
                exact=s.pair_variance(lambda q:s.spectrum_upper(C,q),j,k)
                self.assertAlmostEqual(float(exact),direct,places=12)
    def test_modewise_certificate(self):
        N=6;modes=[(1,'c'),(1,'s')]
        a=[F(1),F(1,2),F(-1,2),F(-1),F(-1,2),F(1,2)]
        for root in (F(1),F(17,16),F(2)):
            lam=root*root;_,d,D=g.half_density_static(root);c=(1-lam)/(2*(1+lam))
            gap=t.gap_lower(N,N//2,lam)
            cal=s.calibrate(N,root,modes,gap,e.sqrt_bounds)
            chi,drift,B,J=cal
            xs=h.sector(N,N//2);b=h.ring(N);G,pi=h.generator(xs,b,[1]*N,[(i,j,lam) for i,j in b])
            W=[sum(a[i]*(g.psi(x[(i-1)%N],x[i],x[(i+1)%N])-d*x[i]) for i in range(N)) for x in xs]
            _,E=f.poisson(G,W,pi)
            # Normalize squared inverse energy by factor two for mean-square-one cosine.
            self.assertGreaterEqual(drift[0]**2,2*c*c*F(1,2)*2*E/(N*D))
            self.assertEqual(drift[0],drift[1]);self.assertEqual(B[0][1],B[1][0])
            self.assertLessEqual(B[0][1],B[0][0])
            idx=[0,0,1];new=s.endpoint_budget(cal,idx)
            old=e.derivative_transport(len(idx),max(drift),max(map(max,B)),max(J),chi)
            self.assertLessEqual(new,old)
    def test_adaptive_pushforward(self):
        # Three binary menu slots; policy reads slot 0 then either slot 1 or 2.
        words=list(product((0,1),repeat=3));p=[F(i+1,36) for i in range(8)];q=[F(8-i,36) for i in range(8)]
        def policy(w):return (w[0],w[1+w[0]])
        for f in (lambda w:F(1),lambda w:F(2*w[2]-1)):
            diff=[(a-b)*f(w) for w,a,b in zip(words,p,q)]
            groups={}
            for w,z in zip(words,diff):groups[policy(w)]=groups.get(policy(w),0)+z
            self.assertLessEqual(sum(map(abs,groups.values())),sum(map(abs,diff)))
    def test_weighted_budget(self):
        N=24;root=F(101,100)
        cal=s.calibrate(N,root,[(1,'c'),(1,'s'),(2,'c')],t.gap_lower(N,N//2,root*root),e.sqrt_bounds)
        for idx,measured in (([0,1,2],{0,1}),([0,1],{0,1}),([0,0,1],{0,1})):
            terms=s.weighted_endpoint_budget(cal,idx,measured,F(1,2),e.sqrt_bounds)
            self.assertTrue(all(z>=0 for z in terms))
            self.assertLess(sum(terms),s.endpoint_budget(cal,idx))
            self.assertEqual(sum(s.weighted_endpoint_budget(cal,idx,set(),F(1,2),e.sqrt_bounds)),
                             s.endpoint_budget(cal,idx))
    def test_rejections(self):
        with self.assertRaises(ValueError):s.PinnedRing(5,2,1)
        with self.assertRaises(ValueError):s.calibrate(12,1,[(3,'c')],1,e.sqrt_bounds)
        with self.assertRaises(ValueError):s.calibrate(12,1,[(1,'c')]*2,1,e.sqrt_bounds)
