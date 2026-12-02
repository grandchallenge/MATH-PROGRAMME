from fractions import Fraction as F
from itertools import product
from pathlib import Path
import importlib.util
import unittest

root=Path(__file__).resolve().parents[1]/"research/csm-001"
def load(name):
    spec=importlib.util.spec_from_file_location(name,root/(name+".py"))
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    return m
s=load("typical_closure")
h=load("homogeneous_memory")
f=load("finite_density_replacement")
g=load("gradient_erasure")
p=load("posterior_locality")

class WP30Tests(unittest.TestCase):
    def test_magnetization_enclosure(self):
        A=F(16);lo=s.magnetization_lower(A);hi=lo+F(1,10**20)
        exact=1-(2/(A-1/A))**4
        self.assertLessEqual(lo**8,exact);self.assertGreater(hi**8,exact)
        ms=[]
        for L in (1,3,5):
            m=12*p.box_prediction(L,A,{},1)-3
            ms.append(m)
            self.assertGreaterEqual(m,lo)
        self.assertTrue(all(a>b for a,b in zip(ms,ms[1:])))
        self.assertLess(s.target_risk(ms[-1],lo,F(1,2)),F(1,10**10))
        self.assertLess(s.phase_risk(ms[-1],lo,F(1,2),1000),F(1883,10**9))
        self.assertLess(s.target_risk(ms[-1],lo,F(1,2))+s.phase_risk(ms[-1],lo,F(1,2),1000)/6,F(3139,10**10))
    def test_phase_bayes_domination_finite(self):
        # Smaller actual positive boundary bias than the reference; independently enumerate weak channel.
        # Two hidden sites with positive pair coupling, target 0, observation 1.
        xs=list(product((0,1),repeat=2));r=F(1,2)
        def prior(b):
            w=[F(4)**int(x==y)*b**(x+y) for x,y in xs]
            return [a/sum(w) for a in w]
        P,Q=prior(F(2)),prior(F(4))
        def conditional(p,y):
            l=[r if y==0 else (1-r)*(F(1,3)+F(x[1] if y==1 else 1-x[1],3)) for x in xs]
            z=sum(a*b for a,b in zip(p,l))
            return z,sum(a*b*x[0] for a,b,x in zip(p,l,xs))/z
        err=F(0)
        for y in (-1,0,1):
            z,u=conditional(P,y);_,v=conditional(Q,y)
            self.assertGreaterEqual(v,u);err+=z*(v-u)
        self.assertLessEqual(err,sum((q-p)*x[0] for p,q,x in zip(P,Q,xs)))
    def test_path_energy_barrier(self):
        for N in (5,6,12,24):
            edges={frozenset((i,(i+1)%N)) for i in range(N)}
            for i in range(N):
                for j in range(i+1,N):
                    a=list(range(N))
                    for k in s.path(i,j):
                        a[k],a[k+1]=a[k+1],a[k]
                        new={frozenset((a[l],a[(l+1)%N])) for l in range(N)}
                        self.assertLessEqual(len(edges-new),6)
                    self.assertEqual(a[i],j);self.assertEqual(a[j],i)
                    self.assertTrue(all(a[k]==k for k in range(N) if k not in (i,j)))
    def test_transfer_and_inverse_certificate(self):
        N=6;a=[F(1),F(1,2),F(-1,2),F(-1),F(-1,2),F(1,2)]
        for root in (F(1),F(2),F(17,16),F(1,2)):
            lam=root*root;_,d,D=g.half_density_static(root);c=(1-lam)/(2*(1+lam))
            xs=h.sector(N,N//2);b=h.ring(N)
            G,pi=h.generator(xs,b,[1]*N,[(i,j,lam) for i,j in b])
            fv=[sum(v*x for v,x in zip(a,xs_i)) for xs_i in xs]
            wv=[sum(a[i]*(g.psi(x[(i-1)%N],x[i],x[(i+1)%N])-d*x[i]) for i in range(N)) for x in xs]
            m=s.mode_moments(N,N//2,lam,a,d)
            self.assertEqual(m,(h.dot(fv,fv,pi),h.dot(fv,wv,pi),h.dot(wv,wv,pi)))
            _,E=f.poisson(G,wv,pi);gap=s.gap_lower(N,N//2,lam)
            _,U=s.inverse_upper(m,D,c,gap) # omega=1/2
            self.assertGreaterEqual(U,E);self.assertLessEqual(U,m[2]/gap)
    def test_large_sector_no_enumeration(self):
        N=24;root=F(17,16);lam=root*root;_,d,D=g.half_density_static(root)
        a=[F(1),F(1,2),F(-1,2),F(-1),F(-1,2),F(1,2)]*(N//6)
        m=s.mode_moments(N,N//2,lam,a,d);gap=s.gap_lower(N,N//2,lam)
        _,U=s.inverse_upper(m,D,(1-lam)/(2*(1+lam)),gap)
        self.assertGreater(U,0);self.assertLessEqual(U,m[2]/gap)
    def test_rejections(self):
        with self.assertRaises(ValueError):s.magnetization_lower(1)
        with self.assertRaises(ValueError):s.gap_lower(4,2,1)
        with self.assertRaises(ValueError):s.inverse_upper((1,0,1),1,0,0)
