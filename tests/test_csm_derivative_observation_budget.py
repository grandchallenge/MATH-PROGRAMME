from fractions import Fraction as F
from pathlib import Path
import importlib.util
import math
import unittest

path = Path(__file__).resolve().parents[1] / "research/csm-001/derivative_observation_budget.py"
spec = importlib.util.spec_from_file_location("derivative_observation_budget", path)
s = importlib.util.module_from_spec(spec)
spec.loader.exec_module(s)


class DerivativeObservationBudgetTests(unittest.TestCase):
    def test_exact_pair_integrals_and_overlap(self):
        for j in range(1, 12):
            for k in range(1, 12):
                for x, y in ((F(1), F(1)), (F(1, 8), F(1)), (F(1), F(3, 7))):
                    r = s.overlap_integral(j*j, k*k, x, y)
                    self.assertEqual(r*(j*j+k*k), x*y)
                    self.assertLessEqual(j*k*r, F(1, 2))
                    # Finite past integral at e^(-(a+b)T)=1/16.
                    self.assertEqual(r-r/16, F(15,16)*x*y/(j*j+k*k))

    def test_exact_gaussian_hermite_norms(self):
        def moment(k):
            return 0 if k % 2 else math.prod(range(1,k,2))
        for coeff, p in (({1:1},1),({2:1,0:-1},2),({3:1,1:-3},3)):
            self.assertEqual(sum(a*b*moment(i+j) for i,a in coeff.items()
                                 for j,b in coeff.items()), math.factorial(p))
            self.assertEqual(sum(a*moment(i) for i,a in coeff.items()),0)

    def test_budget_exponents_and_decay(self):
        prev = None
        for h in (1,2,3,4):
            n=2**(64*h)
            m=2**(4*h)
            eps=2.0**(-h)
            terms=s.polynomial_budget(n,m,m,m,eps)
            self.assertAlmostEqual(terms[0]/2.0**(-h),1)
            self.assertAlmostEqual(terms[1]/2.0**(-23*h),1)
            self.assertEqual(terms[1], terms[2])
            if prev is not None:
                self.assertTrue(all(x<y for x,y in zip(terms,prev)))
            prev=terms

    def test_evidence_broad_bins(self):
        for m in (1,16,256,4096):
            width=s.growing_width(m,0.5)
            self.assertAlmostEqual(s.union_evidence_lower(m,width,0.5),0.5)
            # Independent Gaussian comparator exact evidence for the example.
            self.assertGreaterEqual(math.erf(width)**m+1e-12,0.5)

    def test_fixed_width_intrinsic_limit(self):
        rho=s.fixed_width_rho(1,17/36)
        self.assertGreater(rho,0)
        self.assertLess(rho,1)
        self.assertAlmostEqual(rho,math.erf(1/math.sqrt(2*17/36)))
        for n in (2**16,2**64,2**128):
            threshold=math.log(n)/32/(-math.log(rho))
            self.assertLess(rho**(math.floor(threshold)+1),n**(-1/32))

    def test_invalid_inputs(self):
        for args in ((16,2,4,1), (16,2,1,3),(16,2,1,1,0)):
            with self.assertRaises(ValueError):
                s.polynomial_budget(*args)
        with self.assertRaises(ValueError):
            s.overlap_integral(1,1,F(1,2),F(1,2))
        with self.assertRaises(ValueError):
            s.growing_width(0,1)


if __name__ == "__main__":
    unittest.main()
