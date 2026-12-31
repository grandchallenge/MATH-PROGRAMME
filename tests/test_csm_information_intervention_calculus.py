from pathlib import Path
import math
import sys
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"research/csm-001"))
import information_intervention_calculus as m


class ObserverCostsTests(unittest.TestCase):
    def test_exact_path_mass_and_kl_accounting(self):
        for steps in (1,2):
            for feedback in (True,False):
                a=m.accounting(steps,feedback)
                for k in ("P","P0","base","hist","physical","R"):
                    self.assertEqual(sum(a[k].values()),1,k)
                self.assertAlmostEqual(a["total"],a["A"]+a["I"],places=12)
                self.assertAlmostEqual(a["total"],a["path_KL"]+a["path_MI"],places=12)
                self.assertGreaterEqual(min(a["A"],a["I"]),0)

    def test_action_created_information_is_not_acquisition(self):
        a=m.accounting(2,False,False)
        self.assertAlmostEqual(a["I"],0,places=13)
        self.assertGreater(a["path_MI"],0)
        self.assertAlmostEqual(a["A"],a["total"],places=12)

    def test_event_contraction(self):
        a=m.accounting(2)
        for cutoff in (-2,0,2):
            def event(k):
                r,x,z=k
                return z[0]*m.ctl.coordinate(x[-1])>=cutoff
            p=sum(v for k,v in a["P"].items() if event(k))
            q=sum(v for k,v in a["R"].items() if event(k))
            if 0<q<1:
                self.assertLessEqual(m.binary_kl(p,q),a["total"]+1e-12)
                self.assertLessEqual(p,m.ceiling(float(q),a["total"])+1e-12)

    def test_compression_value_bound(self):
        for steps in (1,2):
            d,vf,vc,tv=m.compression(m.accounting(steps)["P"])
            self.assertGreaterEqual(vf,vc)
            self.assertLessEqual(vf-vc,tv)
            self.assertLessEqual(float(tv),math.sqrt(d/2)+1e-12)

    def test_gaussian_alignment_and_quadrature(self):
        for t in (.1,.5,1.):
            for horizon in (.1,1.,3.):
                a=m.one_shot(t=t,rate_time=horizon)
                b=m.one_shot(t=t,rate_time=horizon,panels=8192)
                self.assertAlmostEqual(a["I"],b["I"],places=11)
                self.assertLessEqual(a["achieved"],a["optimal_one_shot"]+1e-12)
                self.assertLessEqual(a["optimal_one_shot"],min(a["combined"],a["split"])+1e-12)

    def test_binary_ceiling(self):
        for q in (.01,.05,.5,.95):
            self.assertAlmostEqual(m.ceiling(q,0),q,places=7)
            for c in (.1,.5,1.,2.):
                p=m.ceiling(q,c)
                self.assertGreaterEqual(p,q)
                self.assertLessEqual(m.binary_kl(p,q),c+1e-12)
            self.assertEqual(m.ceiling(q,-math.log(q)),1)

    def test_bad_contract(self):
        with self.assertRaises(ValueError):m.ceiling(0,1)
        with self.assertRaises(ValueError):m.one_shot(panels=3)


if __name__=="__main__":unittest.main()
