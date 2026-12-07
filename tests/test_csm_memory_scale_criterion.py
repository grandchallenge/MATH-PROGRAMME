from fractions import Fraction as F
from pathlib import Path
import importlib.util,unittest
root=Path(__file__).resolve().parents[1]/"research/csm-001"
def load(n):
    s=importlib.util.spec_from_file_location(n,root/(n+".py"))
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
z=load("memory_scale_criterion");old=load("conserved_mode_retention")
class MemoryScaleTests(unittest.TestCase):
    def test_gap_and_corrector(self):
        atoms=[(F(1,100),F(1,5)),(2,F(1,4)),(100,F(1,8))]
        # Corrector and two-resolvent difference check for the same measure.
        gap,lo,hi,m=z.memory_certificate(1,atoms,1,4,10)
        a,h=z.corrector_gap(1,atoms,1);b,j=z.corrector_gap(1,atoms,4)
        self.assertEqual(gap,b-a)
        self.assertLessEqual(lo,gap);self.assertLessEqual(gap,hi)
        self.assertLessEqual(3*j,gap);self.assertLessEqual(gap,3*h)
        self.assertEqual(m,(F(1,5),F(1,4),F(1,8)))
    def test_three_scales(self):
        for M in (10,100,1000):
            g,lo,hi,m=z.memory_certificate(1,[(F(1,M),F(1,4)),(M,F(1,2))],1,2,F(M,2))
            self.assertEqual(m[1],0)
            self.assertLessEqual(g,hi)
            a,h=z.corrector_gap(1,[(F(1,M),F(1,4)),(M,F(1,2))],1)
            self.assertLess(abs(a-F(1,2)),F(1,M))
        g,lo,hi,m=z.memory_certificate(1,[(2,F(1,2))],1,2,10)
        self.assertEqual(g,F(1,12));self.assertGreater(lo,0)
    def test_four_transfer(self):
        for A in (1,2,4):
            chi,mu,c=z.transfer(4,A,(1,0,-1,0),True)
            v,e=old.finite_oracle(A)
            self.assertEqual((chi,2*mu),(v,e))
            self.assertTrue(0<c<=1)
    def test_six_uniform(self):
        chi,mu,c=z.transfer(6,1,(2,1,-1,-2,-1,1),True)
        self.assertEqual(chi,F(36,71));self.assertEqual(mu,chi/2)
    def test_marker_shift_and_rotation(self):
        a,mu,c=z.transfer(6,2,(2,1,-1,-2,-1,1),True)
        b,_,d=z.transfer(6,2,(1,2,1,-1,-2,-1))
        self.assertEqual((a,c),(b,d))
        self.assertGreater(a,F(9,10));self.assertLess(mu,F(1,10))
    def test_invalid(self):
        with self.assertRaises(ValueError):z.memory_certificate(1,[(1,2)],1,2,10)
        with self.assertRaises(ValueError):z.transfer(6,2,(1,)*6)
        with self.assertRaises(ValueError):z.corrector_gap(1,[(0,1)],1)
    def test_sqrt2(self):
        l,h=z.sqrt2_bounds()
        self.assertLess(l*l,2);self.assertGreater(h*h,2)
