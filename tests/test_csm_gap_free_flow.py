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
s=load("gap_free_flow")
m=load("multimode_calibration")
l=load("local_energy_policy")
e=load("evidence_weighted")
f=load("finite_density_replacement")
g=load("gradient_erasure")
h=load("homogeneous_memory")

class WP39Tests(unittest.TestCase):
    def test_count_convolution(self):
        for N in (8,12):
            for lam in (F(1,4),F(1),F(289,256),F(4)):
                R=m.PinnedRing(N,N//2,lam)
                for L in (3,5):
                    mom,table=s.conditional_moments(R,lam,F(3,2),L)
                    q,_=l.block_level(lam,F(3,2),L,None,f.solve)
                    for x,v in q.items():self.assertEqual(table[x[0],x[-1],sum(x[1:-1])],v)
                    self.assertEqual(mom,l.window_mean(R,{x:v*v for x,v in q.items()},lam))
    def test_terminal_fiber(self):
        N=8;lam=F(289,256);_,d,_=g.half_density_static(F(17,16))
        R=m.PinnedRing(N,N//2,lam);v,q=s.conditional_moments(R,lam,d,N-1)
        xs=h.sector(N,N//2);G,pi=h.generator(xs,h.ring(N),[1]*N,[(i,j,lam) for i,j in h.ring(N)])
        for bit in (0,1):
            a=[(x,p) for x,p in zip(xs,pi) if x[4]==bit]
            mean=sum(p*(g.psi(x[-1],x[0],x[1])-F(1,2)-d*(F(x[0])-F(1,2))) for x,p in a)/sum(p for x,p in a)
            self.assertEqual(mean,q[bit,bit,N//2-bit])
        self.assertEqual(q[0,0,N//2],-q[1,1,N//2-1])
        self.assertEqual(v,q[1,1,N//2-1]**2)
    def test_gap_comparison(self):
        for L in (3,5,9,17):
            for lam in (F(1,4),F(1),F(4)):
                gap=s.interval_gap(L,lam,m.cos_bounds)
                self.assertGreater(gap,0)
                self.assertLessEqual(gap,2*(1-m.cos_bounds(2*L,1)[0])/(1+max(lam,1/lam)))
    def test_fiber_gap_psd(self):
        # Exact rational PSD of Dirichlet minus g times variance on small fibers.
        for L in (3,5):
            for lam in (F(1,4),F(1),F(289,256),F(4)):
                gap=s.interval_gap(L,lam,m.cos_bounds)
                for left,right in product((0,1),repeat=2):
                    for K in range(1,L):
                        xs=[x for x in product((0,1),repeat=L) if sum(x)==K]
                        w=[lam**sum(a*b for a,b in zip((left,*x),(*x,right))) for x in xs]
                        p=[v/sum(w) for v in w];ix={x:i for i,x in enumerate(xs)}
                        n=len(xs);A=[[gap*p[i]*p[j] for j in range(n)] for i in range(n)]
                        for i,x in enumerate(xs):
                            A[i][i]-=gap*p[i]
                            for j in range(L-1):
                                y=list(x);y[j],y[j+1]=y[j+1],y[j];k=ix[tuple(y)]
                                if k!=i:
                                    r=p[i]*w[k]/(w[i]+w[k]);A[i][i]+=r;A[i][k]-=r
                        self.assertTrue(all(A[i][j]==A[j][i] for i in range(n) for j in range(n)))
                        for i in range(n):
                            self.assertGreaterEqual(A[i][i],0)
                            if not A[i][i]:
                                self.assertTrue(all(A[i][j]==0 for j in range(i,n)))
                                continue
                            for j in range(i+1,n):
                                for k in range(i+1,n):A[j][k]-=A[j][i]*A[i][k]/A[i][i]
    def test_density_identity_exact(self):
        # N=6 cosine is rational, avoiding trigonometric floating comparisons.
        N=6;root=F(17,16);lam=root*root;_,d,D=g.half_density_static(root);c=(1-lam)/(2*(1+lam))
        xs=h.sector(N,N//2);b=h.ring(N);G,pi=h.generator(xs,b,[1]*N,[(i,j,lam) for i,j in b])
        a=[F(1),F(1,2),F(-1,2),F(-1),F(-1,2),F(1,2)]
        Fv=[sum(z*x[i] for i,z in enumerate(a)) for x in xs]
        W=[sum(z*(g.psi(x[(i-1)%N],x[i],x[(i+1)%N])-d*x[i]) for i,z in enumerate(a)) for x in xs]
        GF=h.mv(G,Fv)
        self.assertEqual(GF,[-D*v-c*w for v,w in zip(Fv,W)])
        _,table=s.conditional_moments(m.PinnedRing(N,N//2,lam),lam,d,N-1)
        coeff=-2*table[1,1,N//2-1]
        U=[w-coeff*v for w,v in zip(W,Fv)]
        self.assertEqual([(1+coeff*c/D)*w for w in W],[u-coeff*z/D for u,z in zip(U,GF)])
    def test_closed_hierarchy(self):
        N=8;root=F(17,16);lam=root*root;_,d,D=g.half_density_static(root)
        mean,cw,cb=m.local_covariances(N,lam,d)
        upper,rows,alpha=s.flow_hierarchy(m.PinnedRing(N,N//2,lam),root,s.dyadic_lengths(N),[1],mean,m,l,f.solve,e.sqrt_bounds)
        self.assertTrue(all(x[1]>=y[1] for x,y in zip(rows,rows[1:])))
        self.assertGreater(upper[1],0)
        self.assertEqual(rows[-1][1],alpha*alpha/4)
        self.assertEqual(rows[-1][0],N-1)
    def test_rejections(self):
        with self.assertRaises(ValueError):s.dyadic_lengths(7)
        with self.assertRaises(ValueError):s.conditional_moments(m.PinnedRing(8,4,1),1,1,4)
        with self.assertRaises(ValueError):s.interval_gap(1,1,m.cos_bounds)
