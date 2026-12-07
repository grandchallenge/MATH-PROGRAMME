from pathlib import Path
from fractions import Fraction as F
from itertools import product
import importlib.util,unittest,math
root=Path(__file__).resolve().parents[1]/"research/csm-001"
sp=importlib.util.spec_from_file_location("conserved_mode_retention",root/"conserved_mode_retention.py")
z=importlib.util.module_from_spec(sp);sp.loader.exec_module(z)
class ConservedModeTests(unittest.TestCase):
    def test_variance_floor(self):
        self.assertEqual(z.variance_floor(4,1),F(64,465))
        self.assertGreater(z.variance_floor(128,4),F(1,2*(1+4**8)**2))
    def test_matching_identity(self):
        def matchings(xs):
            if not xs:yield [];return
            for j in range(1,len(xs)):
                for rest in matchings(xs[1:j]+xs[j+1:]):yield [(xs[0],xs[j])]+rest
        w=[-3,-1,1,3];ms=list(matchings(list(range(4))))
        v=sum(sum((w[i]-w[j])**2 for i,j in m) for m in ms)/F(len(ms))
        self.assertEqual(v,F(4,3)*sum(x*x for x in w))
    def test_conditional_pair_variance(self):
        # Four noninteracting bits conditioned on pair sums=1,1.
        weights=[F(1),F(2),F(3),F(5)]
        a=[-2,2,-1,1]
        law={}
        for i,j in product((0,1),(2,3)):law[i,j]=weights[i]*weights[j]
        Z=sum(law.values());mu=sum(v*(a[i]+a[j]) for (i,j),v in law.items())/Z
        V=sum(v*(a[i]+a[j]-mu)**2 for (i,j),v in law.items())/Z
        self.assertEqual(V,F(2,9)*16+F(15,64)*4)
    def test_uniform_oracle(self):
        v,e=z.finite_oracle(1)
        # 32 uniform half-filled occupations; physical weights have norm squared 2.
        self.assertEqual(v,F(16,31))
        # Degree-four cell Laplacian eigenvalue 2, rate 1/2 on active pairs.
        self.assertEqual(e,F(16,31))
    def test_interacting_oracle(self):
        v,e=z.finite_oracle(4)
        self.assertGreater(v,z.variance_floor(4,4));self.assertTrue(0<e<=1)
        rho,gain=z.finite_retention(v,e,F(1,20))
        self.assertGreater(rho,0);self.assertLessEqual(float(rho),math.exp(-float(F(4,5)*e/v))+1e-15)
        self.assertEqual(gain,rho*rho)
    def test_rank_and_noise(self):
        self.assertEqual(z.dimension_loss(8,3,F(1,2),1),(F(5,4),F(1)))
        self.assertEqual(z.dimension_loss(2,2,1),(0,2))
    def test_invalid(self):
        with self.assertRaises(ValueError):z.variance_floor(3,1)
        with self.assertRaises(ValueError):z.exp_lower(-1)
        with self.assertRaises(ValueError):z.dimension_loss(2,3,1)
