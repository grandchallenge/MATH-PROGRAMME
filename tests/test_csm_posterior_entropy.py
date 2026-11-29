from fractions import Fraction as F
from itertools import product,combinations
from pathlib import Path
import importlib.util
import unittest

root=Path(__file__).resolve().parents[1]/"research/csm-001"
def load(name):
    spec=importlib.util.spec_from_file_location(name,root/(name+".py"))
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    return m
s=load("posterior_entropy")
h=load("homogeneous_memory")
f=load("finite_density_replacement")
g=load("gradient_erasure")
t=load("typical_closure")

def priors():
    xs=list(product((0,1),repeat=3))
    def law(b):
        w=[F(4)**(int(x[0]==x[1])+int(x[1]==x[2]))*b**(x[0]+x[2]) for x in xs]
        return [a/sum(w) for a in w]
    Q=law(F(1,4));R=law(F(4));P=[(a+3*b)/4 for a,b in zip(Q,R)]
    return xs,P,Q

class WP31Tests(unittest.TestCase):
    def test_reveal_monotonicity(self):
        xs,P,Q=priors()
        for i in range(3):
            other=[j for j in range(3) if j!=i]
            for k in range(3):
                for S in combinations(other,k):
                    a=s.delta(xs,P,Q,S,i)
                    self.assertGreaterEqual(a,0)
                    for j in other:
                        if j not in S:self.assertGreaterEqual(a,s.delta(xs,P,Q,S+(j,),i))
    def test_entropy_derivative(self):
        xs,P,Q=priors()
        for t0 in (F(1,4),F(1,2),F(3,4),F(1)):
            D,d,ds=s.mask_stats(xs,P,Q,t0)
            bound=2*float(sum(x*x for x in ds))/9
            self.assertGreaterEqual(d+1e-12,bound)
            self.assertGreaterEqual(D+1e-12,float(t0)*bound)
            if t0<1:
                e=F(1,10000)
                Dl=s.mask_stats(xs,P,Q,t0-e)[0]
                Dr=s.mask_stats(xs,P,Q,t0+e)[0]
                self.assertAlmostEqual((Dr-Dl)/float(2*e),d,places=7)
    def test_local_forms_against_full_generator(self):
        N=6;a=[F(1),F(1,2),F(-1,2),F(-1),F(-1,2),F(1,2)]
        for root in (F(1),F(2),F(17,16),F(1,2)):
            lam=root*root;_,d,D=g.half_density_static(root);c=(1-lam)/(2*(1+lam))
            xs=h.sector(N,N//2);b=h.ring(N);G,pi=h.generator(xs,b,[1]*N,[(i,j,lam) for i,j in b])
            tabs=s.local_tables(lam,d)
            vals=[[sum(a[i]*V[tuple(x[(j+i)%N] for j in S)] for i in range(N)) for x in xs] for S,V in tabs]
            M=s.moments(t.IntegerRing(N,N//2,lam),a,tabs)
            self.assertEqual(M,[[h.dot(v,w,pi) for w in vals] for v in vals])
            Fv,Wv,Lv,Rv=vals
            self.assertEqual(f.mv(G,Wv),[d*(D*x+c*y)+z+w for x,y,z,w in zip(*vals)])
            _,E=f.poisson(G,Wv,pi);gap=t.gap_lower(N,N//2,lam)
            _,U1=t.inverse_upper((M[0][0],M[0][1],M[1][1]),D,c,gap)
            _,U2=s.enriched_upper(M,D,c,d,gap,f.solve)
            self.assertEqual(U2,E);self.assertLessEqual(U2,U1)
    def test_larger_local_enrichment(self):
        N=24;a=[F(1),F(1,2),F(-1,2),F(-1),F(-1,2),F(1,2)]*(N//6)
        root=F(17,16);lam=root*root;_,d,D=g.half_density_static(root);c=(1-lam)/(2*(1+lam))
        M=s.moments(t.IntegerRing(N,N//2,lam),a,s.local_tables(lam,d));gap=t.gap_lower(N,N//2,lam)
        _,U1=t.inverse_upper((M[0][0],M[0][1],M[1][1]),D,c,gap)
        _,U2=s.enriched_upper(M,D,c,d,gap,f.solve)
        self.assertGreaterEqual(U2,0);self.assertLess(U2,U1)
    def test_singular_certificate(self):
        M=[[F(0)]*4 for _ in range(4)]
        self.assertEqual(s.enriched_upper(M,1,1,1,1,f.solve)[1],0)
