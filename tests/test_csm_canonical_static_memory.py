from pathlib import Path
from fractions import Fraction as F
from itertools import product
import importlib.util,unittest
root=Path(__file__).resolve().parents[1]/"research/csm-001"
sp=importlib.util.spec_from_file_location("canonical_static_memory",root/"canonical_static_memory.py")
z=importlib.util.module_from_spec(sp);sp.loader.exec_module(z)

class StaticMemoryTests(unittest.TestCase):
    def test_series(self):
        self.assertEqual(z.polynomial_sum(lambda r:r**2,F(1,2)),6)
        self.assertEqual(z.polynomial_sum(lambda r:r**6,F(1,2)),9366)
        V,U2,U4=z.constants()
        self.assertGreater(V,U2);self.assertGreater(U4,V)
    def test_bad_bound(self):
        for n in range(4,100,2):
            p=z.bad_probability(n,1024)
            self.assertLessEqual(p,3*n*n*F(1,2)**n)
        self.assertLess(z.bad_probability(100,1024),F(1,10**20))
    def test_dual_cuts(self):
        n=24;bits=[1]*(n*n);bits[0]=0;bits[12*n+12]=0
        self.assertEqual(tuple(map(len,z.cut_components(n,bits))),(4,4))
        self.assertEqual(z.cut_components(n,bits),z.cut_components(n,[1-x for x in bits]))
        n=4;bits=[int(i//n<2) for i in range(n*n)]
        self.assertEqual(tuple(map(len,z.cut_components(n,bits))),(4,4))
        for bits in product((0,1),repeat=4):
            x=[bits[(i//4)%2*2+(i%4)%2] for i in range(16)]
            comps=z.cut_components(4,x)
            self.assertEqual(sum(map(len,comps)),sum(x[i]!=x[i//4*4+(i+1)%4] for i in range(16))+sum(x[i]!=x[(i+4)%16] for i in range(16)))
    def test_two_copy_switch(self):
        P=[({0,1},{0},F(1,5)),({1,2},{1},F(1,7)),({2,3},{2},F(1,9))]
        law=z.gas(P)
        def bit(x,i):return (-1)**sum(bool(x>>k&1) and i in p[1] for k,p in enumerate(P))
        cov=F(0);disconnected=F(0);prob=F(0)
        for a,b in product(law,repeat=2):
            v=law[a]*law[b];d=F((bit(a,0)-bit(b,0))*(bit(a,2)-bit(b,2)),2)
            cov+=v*d
            if z.connected(P,a,b,0,2):prob+=v
            else:disconnected+=v*d
        self.assertEqual(disconnected,0);self.assertLessEqual(abs(cov),2*prob)
        self.assertNotEqual(cov,0)
    def test_canonical_bounds(self):
        v,u,f,h,r=z.canonical_bounds(1024)
        self.assertTrue(0<v<u and 1<h and 1<r)
        self.assertEqual(h*v*v,f)
        L,c,e=z.bounded_witness(h,F(1,2))
        self.assertEqual(c,2*e);self.assertGreater(e,0)
        self.assertGreaterEqual(L*L,64*h)
    def test_reflection_binary(self):
        n=4;sin=tuple((0,1,0,-1)[i//n] for i in range(n*n));cos=tuple((1,0,-1,0)[i//n] for i in range(n*n))
        self.assertEqual(z.reflection(n,sin),tuple(-x for x in sin))
        self.assertEqual(z.reflection(n,cos),cos)
        # Symmetric binary pairs conditional on a reflection-even middle record.
        for c in (F(-1,4),F(0),F(3,8)):
            p={(a,b):(1+a*b*c)/4 for a,b in product((-1,1),repeat=2)}
            self.assertEqual(sum(p.values()),1)
            self.assertEqual(sum(abs(v-F(1,4)) for v in p.values())/2,abs(c)/2)
    def test_invalid(self):
        with self.assertRaises(ValueError):z.canonical_bounds(4)
        with self.assertRaises(ValueError):z.bad_probability(3,1024)
        with self.assertRaises(ValueError):z.bounded_witness(1,0)
