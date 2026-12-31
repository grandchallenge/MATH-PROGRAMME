from pathlib import Path
from fractions import Fraction as F
from itertools import product
import importlib.util,unittest
root=Path(__file__).resolve().parents[1]/"research/csm-001"
s=importlib.util.spec_from_file_location("observable_algebra_closure",root/"observable_algebra_closure.py")
z=importlib.util.module_from_spec(s);s.loader.exec_module(z)

class ObservableAlgebraTests(unittest.TestCase):
    def test_eigenfunction_not_algebra(self):
        P,pi,c=z.toy();f=[0,0,1,-1];g=[0,0,1,1]
        self.assertEqual(z.mv(P,f),[F(x,4) for x in f])
        self.assertEqual(z.defect(P,pi,c,f),(0,0))
        self.assertEqual(z.defect(P,pi,c,g),(F(1,32),F(1,32)))
    def test_three_time_witness(self):
        P,pi,c=z.toy()
        words=list(product(range(3),repeat=3))
        true={w:z.word_prob(P,pi,c,w) for w in words}
        mark={w:z.reset_word(P,pi,c,w,[1,1]) for w in words}
        self.assertEqual(sum(true.values()),1);self.assertEqual(sum(mark.values()),1)
        gap=sum(true[w]-mark[w] for w in words if w[0]!=0 and w[2]!=0)
        self.assertEqual(gap,F(1,32))
        tv=sum(abs(true[w]-mark[w]) for w in words)/2
        self.assertGreaterEqual(tv,gap)
        # Conditional prediction given first and second retained values.
        err=F(0)
        for a,b in product(range(3),repeat=2):
            p=sum(true[a,b,d] for d in range(3))
            ref=sum(mark[a,b,d] for d in range(3))
            self.assertEqual(p,ref)
            err+=sum(abs(true[a,b,d]-mark[a,b,d]) for d in range(3))/2
        self.assertEqual(err,tv)
    def test_adaptive_gap(self):
        P,pi,c=z.toy();words=list(product(range(3),repeat=3))
        def gaps(w):return [1,1+w[0]]
        p={w:z.word_prob(P,pi,c,w,gaps(w)) for w in words}
        q={w:z.reset_word(P,pi,c,w,gaps(w)) for w in words}
        self.assertEqual(sum(p.values()),1);self.assertEqual(sum(q.values()),1)
        self.assertGreater(sum(abs(p[w]-q[w]) for w in words),0)
        # Branchwise telescope bound from leakage on retained indicators.
        for w in words:
            f=[F(i==w[-1]) for i in c];a=f
            for _ in range(gaps(w)[1]):a=z.mv(P,a)
            b=z.project(pi,c,a)
            err=abs(p[w]-q[w])
            # Only the last gap matters for three stationary observations.
            leak=z.inner(pi,[x-y for x,y in zip(a,b)],[x-y for x,y in zip(a,b)])
            self.assertLessEqual(err*err,leak)
    def test_exact_lump(self):
        P,pi,c=z.toy();c=[0,1,2,3]
        for f in ([0,1,0,0],[1,2,3,4]):
            self.assertEqual(z.defect(P,pi,c,f),(0,0))
    def test_matrix_trace(self):
        # Two independent current directions, spectral trace weights 1/4 and 1/2.
        mid,gap,norm2,lo=z.matrix_spectral_trace([(2,F(1,4)),(100,F(1,2))],1,4,10)
        self.assertEqual(mid,F(1,4));self.assertLessEqual(lo,gap)
        self.assertLessEqual(gap,3*norm2)
        self.assertEqual(gap,F(1,12)+F(150,10504))
        for M in (10,100,1000):
            mid,gap,_,_=z.matrix_spectral_trace([(F(1,M*M),F(1,4)),(M*M,F(1,2))],1,4,M)
            self.assertEqual(mid,0);self.assertLessEqual(gap,F(3,M))
    def test_bilayer(self):
        for n in (4,6,8):
            for A in (1,2,4):
                y,target,a,b,p=z.bilayer_pair(n,A)
                self.assertEqual(sum(y[0]),0);self.assertEqual(y[1],target[1])
                self.assertEqual((a,b),(F(1,1+A*A),F(1,2)))
                self.assertGreater(p,0)
                self.assertEqual(a==b,A==1)
    def test_invalid(self):
        P,pi,c=z.toy()
        with self.assertRaises(ValueError):z.defect(P,pi,c,[0,1,0,0])
        with self.assertRaises(ValueError):z.bilayer_pair(3,2)
        with self.assertRaises(ValueError):z.matrix_spectral_trace([(0,1)],1,2,10)
