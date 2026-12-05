from fractions import Fraction as F
from pathlib import Path
import sys
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"research/csm-001"))
import controlled_feedback_transport as m


class ControlledFeedbackTests(unittest.TestCase):
    def test_exact_reversible_field_tilt(self):
        for u in (-1,0,1):
            weights={x:F(4)**(u*m.coordinate(x)) for x in m.STATES}
            for x in m.STATES:
                for y,q in m.rates(x,u).items():
                    self.assertEqual(weights[x]*q,weights[y]*m.rates(y,u)[x])
                    self.assertEqual(len(x),len(y))
                    self.assertEqual(len(set(x)^set(y)),2)
                self.assertEqual(sum(m.skeleton(x,u).values()),1)

    def test_likelihood_matches_direct_feedback(self):
        for steps in (0,1,2):
            direct,_=m.controlled_law(steps)
            weighted,l2=m.controlled_law(steps,reweight=True)
            self.assertEqual(direct,weighted)
            self.assertEqual(sum(weighted.values()),1)
            self.assertGreaterEqual(l2,1)
            self.assertLessEqual(l2,m.worst_step_second_moment()**steps)

    def test_feedback_not_external_schedule(self):
        direct,_=m.controlled_law(1)
        external,_=m.controlled_law(1,external=True)
        # Marginalize the action itself: difference persists in physical state
        # conditional on the same positive observation, not merely the action label.
        def positive_mean(law):
            mass=sum(p for (h,x),p in law.items() if h[0][0]==1)
            return sum(p*m.coordinate(x) for (h,x),p in law.items() if h[0][0]==1)/mass
        self.assertGreater(positive_mean(direct),positive_mean(external))
        self.assertEqual(sum(p for (h,x),p in direct.items() if h[0][0]==1),F(1,2))

    def test_mobility_is_bracket(self):
        # Formal tilt exp(theta*z): first derivative of jump drift equals bracket.
        for x in m.STATES:
            drift,bracket,cubic=m.drift_bracket(x)
            coeffs=[sum(q*(m.coordinate(y)-m.coordinate(x))**(p+1)
                        / (1 if p<2 else 2)
                        for y,q in m.rates(x).items()) for p in range(3)]
            self.assertEqual(coeffs,[drift,bracket,cubic/2])
            self.assertGreaterEqual(bracket,0)
        # Canonical symmetry cancels mean reference drift.
        self.assertEqual(sum(m.drift_bracket(x)[0] for x in m.STATES),0)

    def test_likelihood_moment_bound(self):
        cap=m.worst_step_second_moment()
        self.assertGreater(cap,1)
        for x in m.STATES:
            ref=m.skeleton(x)
            for u in (-1,1):
                q=m.skeleton(x,u)
                ratios={y:q[y]/p for y,p in ref.items()}
                self.assertEqual(sum(ref[y]*ratios[y] for y in ref),1)
                self.assertLessEqual(sum(ref[y]*ratios[y]**2 for y in ref),cap)

    def test_exponents(self):
        for shared in (True,False):
            self.assertEqual(m.exponent_budget(shared=shared),
                             (F(1,10),F(1,10),F(1,10),F(1,20)))
        # Rational grid search: balance the leading path, jitter, bracket terms.
        for i in range(1,50):
            for j in range(1,50):
                self.assertLessEqual(m.exponent_budget(F(i,100),F(j,100))[-1],F(1,20))

    def test_invalid(self):
        with self.assertRaises(ValueError):m.rates(m.STATES[0],2)
        with self.assertRaises(ValueError):m.exponent_budget(0)


if __name__=="__main__":unittest.main()
