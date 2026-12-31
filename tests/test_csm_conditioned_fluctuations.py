from fractions import Fraction as F
from pathlib import Path
import importlib.util
import unittest

root=Path(__file__).resolve().parents[1]/"research/csm-001"
def load(name):
    spec=importlib.util.spec_from_file_location(name,root/(name+".py"))
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    return m
s=load("conditioned_fluctuations")
h=load("homogeneous_memory")
r=load("local_phase_time_correctors")

class WP27Tests(unittest.TestCase):
    def test_stationary_activity_and_einstein(self):
        for a in (F(1,5),F(1,2),F(1),F(2),F(5)):
            D,chi,k=s.parameters(a)
            self.assertEqual(k,2*D*chi)
            self.assertEqual(k,s.equilibrium_activity(a))
        self.assertEqual(s.parameters(1),(F(1,2),F(1,4),F(1,4)))
    def test_exact_micro_bracket(self):
        for N in (5,6,8):
            xs=h.sector(N,N//2);bonds=h.ring(N)
            a=[F(i%3)-1 for i in range(N)];b=[F((-1)**i) for i in range(N)]
            for lam in (F(1,4),F(4)):
                G,p=h.generator(xs,bonds,[1]*N,[(i,j,lam) for i,j in bonds])
                f=[sum(c*v for c,v in zip(a,x)) for x in xs]
                g=[sum(c*v for c,v in zip(b,x)) for x in xs]
                fg=[u*v for u,v in zip(f,g)]
                Gf=h.mv(G,f);Gg=h.mv(G,g);Gfg=h.mv(G,fg)
                exact=[N*(w-u*gg-v*ff) for u,v,w,ff,gg in zip(f,g,Gfg,Gf,Gg)]
                self.assertEqual(exact,[s.local_bracket(x,a,b,lam) for x in xs])
                self.assertEqual(sum(w*q for w,q in zip(exact,p)),
                                 -2*N*h.dot(f,Gg,p))
    def test_transfer_activity(self):
        # Compare exact transfer marginal against full generator in one small sector.
        N=6;lam=F(4);xs=h.sector(N,N//2);b=h.ring(N)
        G,p=h.generator(xs,b,[1]*N,[(i,j,lam) for i,j in b])
        R=r.Ring([1]*N,[lam]*N,N//2)
        self.assertEqual(s.ring_activity(R,lam),-sum(w*row[i] for i,(w,row) in enumerate(zip(p,G)))/N)
        # Larger sectors without enumeration; finite-size controls, not proof of rate.
        k=s.parameters(2)[2]
        for N in (16,32,64):
            R=r.Ring([1]*N,[lam]*N,N//2)
            self.assertLess(abs(s.ring_activity(R,lam)-k),F(1,16))
    def test_two_gaussian_observations(self):
        chi=F(1,2);a=F(3,4);r1=F(1,3);r2=F(1,5);y1=F(2);y2=F(-1)
        out=s.gaussian_filter(chi,[(1,y1,r1),(a,y2,r2)])
        # Direct batch Gaussian conditioning using the observation covariance.
        v1,v2,c=chi+r1,chi+r2,a*chi;det=v1*v2-c*c
        b1=(v2*y1-c*y2)/det;b2=(v1*y2-c*y1)/det
        mean=c*b1+chi*b2
        var=chi-(v2*c*c-2*c*c*chi+v1*chi*chi)/det
        self.assertEqual(out[-1],(mean,var))
        self.assertGreater(var,0)
    def test_one_site_insufficient(self):
        for erasure in (F(1,4),F(1,2),F(3,4)):
            a,b=s.component_patterns(erasure)
            self.assertEqual(a[0],b[0]);self.assertGreater(a[1],b[1])
            self.assertEqual(a[1]-b[1],(1-erasure)**2/36)
            self.assertNotEqual(s.component_conditional(a[1],a[0]),s.component_conditional(b[1],b[0]))
            # Erasure does not change component relative weights.
            for n in (1,8,20):
                weights=[F(2,5)*erasure**n,F(3,5)*erasure**n]
                self.assertEqual(weights[0]/sum(weights),F(2,5))
    def test_reject(self):
        with self.assertRaises(ValueError):s.parameters(0)
        with self.assertRaises(ValueError):s.component_conditional(1,0)
        with self.assertRaises(ValueError):s.gaussian_filter(1,[(1,0,0)])
