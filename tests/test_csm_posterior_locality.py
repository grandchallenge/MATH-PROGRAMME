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
s=load("posterior_locality")
h=load("homogeneous_memory")
g=load("gradient_erasure")
f=load("finite_density_replacement")
c=load("conditioned_fluctuations")

class WP29Tests(unittest.TestCase):
    def test_transfer_bruteforce(self):
        L=3;aligned=F(4);fields={(0,0):F(1,2),(2,2):F(2),(1,0):F(4)}
        for b in (0,1):
            z=p=F(0)
            for x in product((0,1),repeat=L*L):
                w=F(1)
                for i,j in product(range(L),repeat=2):
                    a=x[i*L+j];w*=fields.get((i,j),1)**a
                    for di,dj in ((1,0),(0,1),(-1,0),(0,-1)):
                        k,l=i+di,j+dj
                        if not (0<=k<L and 0<=l<L):w*=aligned**int(a==b)
                        elif di+dj==1:w*=aligned**int(a==x[k*L+l])
                z+=w;p+=w*x[4]
            self.assertEqual(s.box_prediction(L,aligned,fields,b), (1+p/z)/6)
    def test_nested_windows(self):
        for odds in (1,2,4,64):
            prev=(F(0),F(1))
            for L in (1,3,5):
                mid=L//2;fields={(i,j):odds for i,j in product(range(L),repeat=2) if (i,j)!=(mid,mid)}
                lo,hi=s.window_interval(L,16,fields)
                self.assertLessEqual(prev[0],lo);self.assertLessEqual(lo,hi)
                self.assertLessEqual(hi,prev[1]);prev=(lo,hi)
        lo,hi=s.window_interval(5,16,{})
        self.assertEqual(lo+hi,F(1,2));self.assertGreater(hi-lo,F(1,7))
    def test_strong_field_window(self):
        # All non-target sites have six concordant positive readings.
        L=5; fields={(i,j):64 for i,j in product(range(L),repeat=2) if (i,j)!=(2,2)}
        lo,hi=s.window_interval(L,16,fields)
        self.assertLessEqual(hi-lo,F(12,10**12))
    def test_separator(self):
        A=16;p=25;odds=2**p
        self.assertEqual(s.separator_bound(A,[odds]*4),F(1,128))
        self.assertEqual(s.separator_bound(A,[F(1,odds)]*4),F(1,128))
        self.assertLessEqual(s.separator_bound(A,[odds]*4),F(1,100))
        # Exact star target with the four separator neighbors, two remote boundaries.
        vals=s.window_interval(3,A,{(0,1):odds,(1,0):odds,(1,2):odds,(2,1):odds})
        self.assertLessEqual(vals[1]-vals[0],2*s.separator_bound(A,[odds]*4))
    def test_calibrated_data(self):
        N=6;a=[F(1),F(1,2),F(-1,2),F(-1),F(-1,2),F(1,2)]
        for root in (F(1),F(2),F(1,2)):
            lam=root*root;xs=h.sector(N,N//2);bonds=h.ring(N)
            G,p=h.generator(xs,bonds,[1]*N,[(i,j,lam) for i,j in bonds])
            _,deriv,D=g.half_density_static(root);chi=root/4;omega=F(1,2);A=N*N*D;v=chi/2
            W=[sum(a[i]*(g.psi(x[(i-1)%N],x[i],x[(i+1)%N])-deriv*x[i]) for i in range(N)) for x in xs]
            _,E=f.poisson(G,W,p)
            B2=sum(w*(c.local_bracket(x,a,a,lam)-2*A*v)**2 for w,x in zip(p,xs))
            delta=max(abs(a[(i+1)%N]-a[i]) for i in range(N))
            cc=(1-lam)/(2*(1+lam))
            constants=s.scalar_constants(N,omega,cc,A,E,B2,delta,v)
            d1,b,d,_=constants
            self.assertGreaterEqual(d1*d1,4*cc*cc*omega*omega*N*E/A)
            self.assertGreaterEqual(b*b,B2/(4*A*A));self.assertGreaterEqual(d*d,delta*delta/N)
            self.assertEqual(s.characteristic_bound(constants,0),0)
            self.assertLessEqual(s.characteristic_bound(constants,F(1,4)),2)
            if root==1:self.assertEqual(d1,0)
    def test_rejections(self):
        with self.assertRaises(ValueError):s.window_interval(9,16,{})
        with self.assertRaises(ValueError):s.separator_bound(16,[0])
        with self.assertRaises(ValueError):s.scalar_constants(6,1,0,0,0,0,0,0)
