from fractions import Fraction as F
from itertools import product
from pathlib import Path
from math import log
import importlib.util
import unittest

root=Path(__file__).resolve().parents[1]/"research/csm-001"
def load(name):
    spec=importlib.util.spec_from_file_location(name,root/(name+".py"))
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    return m

s=load("spacetime_closure")
h=load("homogeneous_memory")
f=load("finite_density_replacement")
g=load("gradient_erasure")
t=load("typical_closure")
p=load("posterior_entropy")

class WP32Tests(unittest.TestCase):
    def test_marked_exchange_and_observation_entropy(self):
        A=F(4);n=4
        xs,P,K=s.line_model(n,2,A,(1,1))
        ys,Q,L=s.line_model(n,2,A,(0,0))
        self.assertEqual(xs,ys)
        for pi,M in ((P,K),(Q,L)):
            for i in range(len(xs)):
                self.assertEqual(sum(M[i]),1)
                for j in range(len(xs)):
                    self.assertEqual(pi[i]*M[i][j],pi[j]*M[j][i])
        H0=sum(float(a)*log(float(a/b)) for a,b in zip(P,Q))
        self.assertLessEqual(H0,4*log(float(A)))
        # Exact chain relative entropy of the unmarked, uniform-edge path.
        per=sum(float(P[i]*a)*log(float(a/b))
                for i in range(len(xs)) for a,b in zip(K[i],L[i]) if a)
        self.assertLessEqual(per,4*log(float(A))/3)
        sites=(0,2,1,3,0)
        for reveal in (F(1,3),F(1,2),F(1)):
            risk,ent=s.obs_stats(xs,P,Q,K,L,sites,reveal)
            self.assertGreater(sum(risk),0)
            for a,b in zip(risk,ent):
                self.assertGreaterEqual(b+1e-12,float(2*reveal*a/9))
            self.assertLessEqual(sum(ent),H0+(len(sites)-1)*per+1e-12)
    def test_causal_arithmetic_and_dependency_geometry(self):
        self.assertEqual(s.causal_bound(2,2,2,7,F(1,100)),F(2)*F(12,100)**4/24)
        self.assertEqual(s.causal_bound(1,2,2,1,0),0)
        self.assertEqual(s.causal_bound(1,2,2,1,1),1)
        # Radius three interior on a ten-site ring: one shared update
        # cannot read outside the retained region at the central query.
        N=10;V=set(range(7));site=3
        for j in ((site-1)%N,site):
            reads={(j-1)%N,j,(j+1)%N,(j+2)%N}
            self.assertTrue(reads<=V)
        self.assertEqual(s.entropy_budget(F(1,2),4,2,1,F(1,2),1000),F(216,1000))
    def test_block_poisson_and_full_sector_bound(self):
        N=6;a=[F(1),F(1,2),F(-1,2),F(-1),F(-1,2),F(1,2)]
        for root in (F(1),F(2),F(17,16),F(1,2)):
            lam=root*root;_,d,D=g.half_density_static(root)
            xs=h.sector(N,N//2);b=h.ring(N)
            G,pi=h.generator(xs,b,[1]*N,[(i,j,lam) for i,j in b])
            q,e=s.block_tables(lam,d,f.solve)
            def val(table,x,i):
                S,T=table
                return T[tuple(x[(j+i)%N] for j in S)]
            W=[sum(a[i]*(g.psi(x[(i-1)%N],x[i],x[(i+1)%N])-d*x[i]) for i in range(N)) for x in xs]
            R=[sum(a[i]*val(q,x,i) for i in range(N)) for x in xs]
            U=[w-r for w,r in zip(W,R)]
            _,E=f.poisson(G,W,pi);_,EU=f.poisson(G,U,pi)
            gap=t.gap_lower(N,N//2,lam)
            fast,slow,bound=s.block_certificate(t.IntegerRing(N,N//2,lam),a,lam,d,gap,f.solve,p.moments)
            self.assertEqual(slow,h.dot(R,R,pi))
            self.assertEqual(fast,2*sum(v*v for v in a)*sum(w*val(e,x,0) for w,x in zip(pi,xs)))
            self.assertGreaterEqual(fast,EU)
            self.assertGreaterEqual(bound,E)
    def test_large_local_block_and_invalid_inputs(self):
        N=24;root=F(17,16);lam=root*root;_,d,_=g.half_density_static(root)
        a=[F(1),F(1,2),F(-1,2),F(-1),F(-1,2),F(1,2)]*(N//6)
        fast,slow,bound=s.block_certificate(t.IntegerRing(N,N//2,lam),a,lam,d,t.gap_lower(N,N//2,lam),f.solve,p.moments)
        self.assertGreater(fast,0);self.assertGreaterEqual(slow,0);self.assertGreaterEqual(bound,fast)
        for fn in (lambda:s.causal_bound(1,2,2,0,1),lambda:s.entropy_budget(1,1,1,1,0,1),lambda:s.residual_upper(1,1,0)):
            with self.assertRaises(ValueError):fn()
