from fractions import Fraction as F
from pathlib import Path
import importlib.util,unittest,math
root=Path(__file__).resolve().parents[1]/"research/csm-001"
def load(n):
    s=importlib.util.spec_from_file_location(n,root/(n+".py"))
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
z=load("current_memory");old=load("conserved_mode_retention")
class CurrentMemoryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.uniform=z.oracle(1);cls.interacting=z.oracle(2)
    def test_uniform(self):
        v,e,b,c,i,r=self.uniform
        self.assertEqual((v,e,b,c),(F(16,31),)*4)
        self.assertEqual(r,0)
        self.assertEqual(z.resolvent(1,1,1,2),((F(1,3),)*2,(0,0)))
    def test_interacting(self):
        v,e,b,c,i,r=self.interacting
        self.assertEqual((v,e),old.finite_oracle(2))
        self.assertEqual(c,i+r)
        self.assertGreater(r,0)
        a,h,q=z.moment_contract(e/v,b/v,c/v)
        self.assertGreater(h,0)
        self.assertGreaterEqual(q,h/a)
    def test_two_atom(self):
        a,b,c=F(1),F(2),F(4)
        for s in (F(1,10),1,5):
            exact=F(1,2)/s+F(1,2)/(s+2)
            bounds,memory=z.resolvent(a,b,c,s)
            self.assertEqual(bounds,(exact,exact))
            self.assertEqual(memory,(F(1)/(s+1),)*2)
    def test_three_atom(self):
        atoms=[F(1,4),F(2),F(9)];p=[F(1,4),F(1,2),F(1,4)]
        a,b,c=[sum(w*x**j for w,x in zip(p,atoms)) for j in (1,2,3)]
        for s in (F(1,100),1,100):
            exact=sum(w/(s+x) for w,x in zip(p,atoms))
            (lo,hi),(ml,mh)=z.resolvent(a,b,c,s)
            self.assertLess(lo,exact);self.assertLess(exact,hi)
            self.assertLess(ml,a+s-1/exact);self.assertLess(a+s-1/exact,mh)
        for t in (F(1,100),1,10):
            exact=sum(float(w)*math.exp(-float(t*x)) for w,x in zip(p,atoms))
            lo,hi=z.correlation(a,b,c,t)
            self.assertLessEqual(float(lo),exact);self.assertLessEqual(exact,float(hi))
    def test_diffusive_scaling(self):
        v,e,b,c,_,_=self.interacting
        a,b,c=16*e/v,256*b/v,4096*c/v
        (lo,hi),(ml,mh)=z.resolvent(a,b,c,10)
        self.assertGreater(lo,1/(10+a));self.assertLess(hi,F(1,10))
        self.assertTrue(0<ml<=mh<a)
        _,(m1lo,_)=z.resolvent(a,b,c,1)
        _,(_,m40hi)=z.resolvent(a,b,c,40)
        self.assertGreater(m1lo,m40hi) # disjoint certified diffusion intervals
        lo,hi=z.correlation(a,b,c,F(1,20))
        _,bare_hi=z.exp_bounds(a/20)
        self.assertGreater(lo,bare_hi)
    def test_hermite_enclosure(self):
        for x in (0,F(1,100),1,50,300):
            lo,hi=z.exp_bounds(x)
            self.assertLessEqual(float(lo),math.exp(-float(x))+1e-15)
            self.assertLessEqual(math.exp(-float(x)),float(hi)+1e-15)
    def test_reject(self):
        for vals in ((0,0,0),(1,0,1),(1,2,3),(1,1,2)):
            with self.assertRaises(ValueError):z.moment_contract(*vals)
        with self.assertRaises(ValueError):z.resolvent(1,1,1,0)
