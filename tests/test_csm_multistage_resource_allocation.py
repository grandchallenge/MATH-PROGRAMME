"""Independent algebra, covariance and allocation checks for WP43E."""
import math
import sys
import unittest
from fractions import Fraction as F
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"research/csm-001"))
import multistage_resource_allocation as m


class ResourceAllocationTests(unittest.TestCase):
    def test_exact_multistage_normal_equations(self):
        g=[F(1,7),F(2,9),F(3,11),F(5,13)]
        G=[sum(g[j:]) for j in range(len(g))]
        v=[F(1,20),F(1,30),F(1,40),F(1,50)]
        for lam in (F(0),F(1,8),F(2),F(9)):
            C=m.interval_coefficients(g,lam)
            for j in range(len(g)):
                alpha=-sum(C[l][j] for l in range(j,len(g)))
                self.assertEqual(alpha,2*G[j]/(lam+2*G[j]))
                for l in range(j,len(g)):
                    self.assertEqual(2*(1-alpha)+lam*C[l][j]/g[l],0)
                self.assertEqual(sum(C[l][j]**2/(2*g[l]) for l in range(j,len(g))),
                                 alpha**2/(2*G[j]))
            out=m.actuation(F(1,4),v,G,lam)
            self.assertEqual(out["J"],out["L"]+lam*out["A"])

    def test_gaussian_covariance_conditioning(self):
        # Direct two-by-two covariance regression with an O0 sensor and
        # independent noisy encoding of its conditional mean.
        for chi,r1,r2,x,y,b in ((.25,.9,.9,.5,.4,1.),(2.,.7,.4,1.2,.2,.3),
                               (.5,.3,.95,.05,2.,2.)):
            p=m.moments(chi,r1,r2,x,y,b)
            noise0=chi/math.expm1(2*x)
            gain=chi/(chi+noise0)
            varB=gain*chi
            varM=varB*(1+1/math.expm1(2*b))
            cov0M=gain*chi
            self.assertAlmostEqual(p["P0"],chi-cov0M**2/varM,places=12)
            cov1M=r1*cov0M
            prior1=chi-cov1M**2/varM
            noise1=prior1/math.expm1(2*y)
            varO1=chi+noise1
            covTM=r2*cov1M
            covTO1=r2*chi
            det=varM*varO1-cov1M**2
            both=(varO1*covTM**2-2*cov1M*covTM*covTO1+varM*covTO1**2)/det
            self.assertAlmostEqual(p["V0"],covTM**2/varM,places=12)
            self.assertAlmostEqual(p["V0"]+p["V1"],both,places=12)
            # Redundancy from archived O0 after accounting for M.
            covO0M=gain*(chi+noise0)
            residual0=chi+noise0-covO0M**2/varM
            residual1=varO1-cov1M**2/varM
            residualcross=r1*chi-covO0M*cov1M/varM
            redundancy=-.5*math.log1p(-residualcross**2/(residual0*residual1))
            self.assertAlmostEqual(x+y-p["archival"],redundancy,places=12)

    def test_penalized_global_grid(self):
        for r1,r2,i,b,d in ((.9,.9,1.,1.,.2),(.6,.95,1.5,.5,.08),
                            (.99,.4,.7,2.,.3),(.8,.85,.8,0.,.4)):
            G=m.gramian(.25,r1,r2)
            for lam in (0.,.01,.1,.5,2.):
                sol=m.penalized(.25,r1,r2,i,b,d,lam)
                self.assertLessEqual(sol["D"],d+1e-12)
                # Independent grid, including lower-than-cap memory/acquisition.
                for j in range(31):
                    x=i*j/30
                    for k in range(11):
                        mem=b*k/10
                        for y in ((i-x)/2,i-x):
                            p=m.moments(.25,r1,r2,x,y,mem)
                            if p["D"]<=d+1e-12:
                                other=m.actuation(.25,[p["V0"],p["V1"]],G,lam)
                                self.assertLessEqual(sol["J"],other["J"]+1e-12)

    def test_hard_budget_global_grid(self):
        args=(.25,.9,.9,1.,1.,.2)
        for cap in (.005,.05,.4,1.5,3.):
            sol=m.hard_budget(*args,cap)
            self.assertLessEqual(sol["A"],cap+1e-12)
            self.assertLessEqual(sol["D"],.2+1e-12)
            xmax=m.feasible_x(*args[3:])
            for k in range(101):
                other=m.hard_budget(*args,cap,allocation=xmax*k/100)
                self.assertLessEqual(sol["L"],other["L"]+1e-12)
            if math.isfinite(sol["lam"]):
                dual=m.penalized(*args,sol["lam"])["J"]-sol["lam"]*cap
                self.assertAlmostEqual(sol["L"],dual,places=12)

    def test_boundary_and_monotonicity(self):
        args=(.25,.9,.9,1.,1.,.2)
        lastA=math.inf
        for lam in (0.,.01,.05,.1,.5,1.,10.,100.,1000.):
            p=m.penalized(*args,lam)
            self.assertLessEqual(p["A"],lastA+1e-12)
            lastA=p["A"]
        self.assertEqual(m.hard_budget(*args,0.)["L"],.25)
        self.assertEqual(m.hard_budget(.25,.9,.9,0.,1.,.2,1.)["A"],0.)
        for b,d in ((0.,.2),(1.,0.)):
            self.assertEqual(m.hard_budget(.25,.9,.9,1.,b,d,.05)["x"],0.)
        tight=m.hard_budget(.25,.9,.9,1.,1.,.04,.05)
        self.assertAlmostEqual(tight["D"],.04,places=12)
        self.assertAlmostEqual(tight["x"],m.feasible_x(1.,1.,.04),places=12)

    def test_resource_frontier(self):
        losses=[m.hard_budget(.25,.9,.9,1.,b,.2,.05)["L"]
                for b in (0.,.25,.5,1.,2.)]
        self.assertEqual(losses,sorted(losses,reverse=True))
        p=m.hard_budget(.25,.9,.9,1.,1.,.2,.05)
        self.assertAlmostEqual(p["x"],.5881285044386223,places=12)
        self.assertAlmostEqual(p["L"],.19057426897858298,places=12)
        self.assertAlmostEqual(p["archival"],.956942509,places=9)

    def test_invalid_contracts(self):
        with self.assertRaises(ValueError):m.hard_budget(.25,.9,.9,1.,1.,.2,-1.)
        with self.assertRaises(ValueError):m.moments(.25,1.,.9,1.,1.,1.)
        with self.assertRaises(ValueError):m.interval_coefficients([0.],1.)
        with self.assertRaises(ValueError):m.feasible_x(1.,-1.,0.)


if __name__=="__main__":unittest.main()
