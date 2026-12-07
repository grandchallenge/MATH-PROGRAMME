"""Exact finite reference checks; synthetic calibration is not a physics experiment."""
from fractions import Fraction as F
from pathlib import Path
import sys
import math
import itertools
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"research/csm-001"))
import recurrent_observer as m
import controlled_feedback_transport as ring


class RecurrentObserverTests(unittest.TestCase):
    def test_integer_kernels_and_conservation(self):
        self.assertEqual(len(m.STATES),20)
        self.assertTrue(all(sum(row)==128 for a in m.P for row in a))
        self.assertTrue(all(sum(row)==4 for a in m.K for row in a))
        for a,u in enumerate(m.ACTIONS):
            for i,x in enumerate(m.STATES):
                for j,y in enumerate(m.STATES):
                    self.assertEqual(F(int(m.P[a][i][j]),128),ring.skeleton(x,u).get(y,0))
                    if m.P[a][i][j] and i!=j:
                        self.assertEqual(len(set(x)^set(y)),2)

    def test_merge_and_transition_rational_reference(self):
        mass=[list(range(1,21)),list(range(21,41))]
        opts=((1,(1,0)),(2,(0,0)))
        fields=(0,2)
        actual,reads,acts=m.stage(mass,opts,fields)
        out=[[F(0) for _ in m.STATES] for _ in range(2)]
        den=sum(map(sum,mass))
        read=act=F(0)
        for c,(s,enc) in enumerate(opts):
            for i,x in enumerate(m.STATES):
                p=F(int(mass[c][i]),den)
                if s:read+=p
                for z in range(2):
                    q=p*F(int(m.K[s][i][z]),4)
                    d=enc[z];u=m.ACTIONS[fields[d]]
                    if u:act+=q
                    for y,k in ring.skeleton(x,u).items():
                        out[d][m.STATES.index(y)]+=q*k
        self.assertEqual(F(reads,den),read)
        self.assertEqual(F(acts,den*4),act)
        self.assertEqual(sum(map(sum,out)),1)
        for d,i in itertools.product(range(2),range(20)):
            self.assertEqual(F(int(actual[d][i]),den*m.D),out[d][i])

    def test_terminal_separability_exact(self):
        q=[list(range(1,21)),list(range(20,0,-1))]
        best=None
        for fields in m.FIELDS:
            tab=m.terminal_table(fields,10,10)
            scores=[[m.dot(row,t) for t in tab] for row in q]
            separable=int(min(scores[0])+min(scores[1]))
            direct=None
            for j,k in itertools.product(range(len(m.OPTIONS)),repeat=2):
                out,r,a=m.stage(q,(m.OPTIONS[j],m.OPTIONS[k]),fields)
                val=100*sum(m.dot(row,m.C) for row in out)+m.D*10*r+128*10*a
                direct=val if direct is None else min(direct,val)
            self.assertEqual(separable,direct)
            best=direct if best is None else min(best,direct)
        self.assertIsNotNone(best)

    def test_information_and_retention(self):
        p=m.solve(10,10)
        self.assertEqual(p["objective"],F(145479,40960))
        self.assertEqual(p["loss"],F(133191,40960))
        self.assertEqual(p["reads"],1)
        self.assertEqual(p["acts"],2)
        self.assertEqual(m.evaluate(p,10,10),p["objective"])
        self.assertEqual(m.solve(10,10,forget=True)["objective"],F(143,40))
        self.assertEqual(m.solve(10,10,allow=(0,2))["objective"],F(18,5))
        self.assertEqual(m.solve(10,10,allow=(0,))["objective"],F(18,5))
        self.assertEqual(m.solve(10,10,allow=(0,1))["objective"],p["objective"])
        infos=[]
        for s in (1,2):
            probs=[[p/4 for p in row] for row in m.K[s]]
            marg=[sum(col)/20 for col in zip(*probs)]
            infos.append(sum(p*math.log(p/marg[z])/20
                             for row in probs for z,p in enumerate(row) if p))
        self.assertAlmostEqual(infos[1],math.log(2),places=13)
        self.assertLess(infos[0],infos[1])

    def test_conditional_sensing(self):
        w=[2**(ring.coordinate(x)+4) for x in m.STATES]
        self.assertEqual(sum(w),721)
        p=m.solve(2,0,initial=w)
        self.assertEqual(p["objective"],F(97438181,18457600))
        self.assertEqual(p["reads"],F(913,721))
        self.assertNotEqual(p["second"][0][0],p["second"][1][0])
        self.assertEqual(m.evaluate(p,2,0,initial=w),p["objective"])
        self.assertEqual(m.solve(2,0,initial=w,adaptive=False)["objective"],F(97511277,18457600))
        self.assertEqual(m.solve(2,0,initial=w,forget=True)["objective"],F(97539277,18457600))

    def test_supervised_calibration(self):
        optimum=m.solve()["objective"]
        for n,expected in ((16,3),(64,8),(256,20),(1024,20)):
            vals=[]
            for seed in range(24):
                val,policy=m.calibration_trial(seed,n)
                self.assertGreaterEqual(val,optimum)
                self.assertEqual(val,m.evaluate(policy,10,10))
                vals.append(val)
            self.assertEqual(sum(v==optimum for v in vals),expected)

    def test_coupling_bound_numeric(self):
        pp,kk=m.calibrated(0,256)
        ep=max(sum(abs(x/256-y/128) for x,y in zip(a,b))/2 for aa,bb in zip(pp,m.P) for a,b in zip(aa,bb))
        es=max(sum(abs(x/256-y/4) for x,y in zip(a,b))/2 for aa,bb in zip(kk,m.K) for a,b in zip(aa,bb))
        opt=m.solve()["objective"]
        val,_=m.calibration_trial(0,256)
        B=max(m.C)+.4
        self.assertLessEqual(float(val-opt),2*B*min(1,2*(ep+es)))
        with self.assertRaises(ValueError):m.calibrated(0,0)


if __name__=="__main__":unittest.main()
