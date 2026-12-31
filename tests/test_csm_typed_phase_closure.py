from fractions import Fraction as F
from pathlib import Path
from itertools import product
import importlib.util, unittest
root=Path(__file__).resolve().parents[1]/"research/csm-001"
def load(n):
    s=importlib.util.spec_from_file_location(n,root/(n+".py"))
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
z=load("typed_phase_closure");p=load("local_phase_time_correctors")
class TypedPhaseTests(unittest.TestCase):
    def test_exact_instrument(self):
        c=lambda x:x//2
        row={(0,'a'):F(1,4),(1,'a'):F(1,4),(2,'b'):F(1,2)}
        q={(0,'a'):F(1,2),(1,'b'):F(1,2)}
        self.assertEqual(z.instrument_defect(row,q,c),0)
        self.assertEqual(z.instrument_defect(row,{(0,'a'):1},c),F(1,2))
    def test_adaptive_composition(self):
        # Explicit branch-dependent finite instruments; enumerate actual and reference laws.
        initial={(0,0):F(1,2),(1,1):F(1,2)}
        def rows(x,slot,ref):
            w=F(1,2)+F(x-slot,10)
            if ref:w+=F(1 if x else -1,20)
            return {(x,1):w,(x,0):1-w}
        def advance(ref):
            out={};cost=F(0)
            for (x,c),mass in initial.items():
                first=rows(x,0,ref)
                if not ref:cost+=mass*z.instrument_defect(rows(x,0,False),rows(x,0,True),lambda v:v)
                for (_,y),a in first.items():
                    for (_,w),b in rows(x,y,ref).items():out[(y,w)]=out.get((y,w),0)+mass*a*b
                    if not ref:cost+=mass*a*z.instrument_defect(rows(x,y,False),rows(x,y,True),lambda v:v)
            return out,cost
        P,c=advance(False);Q,_=advance(True)
        self.assertLessEqual(z.tv(P,Q),c)
        val,bound=z.posterior_bound(P,Q);self.assertLessEqual(val,bound)
    def test_null_evidence(self):
        P={(0,0):F(1,2),(1,1):F(1,2)};Q={(0,0):1}
        self.assertEqual(z.posterior_bound(P,Q),(F(1,2),F(1)))
    def test_phase_filter(self):
        a,t=F(3,4),F(1,2)
        post,q=z.phase_filter(F(1,2),a,t,['+','e'])
        self.assertEqual(post,F(1,2)+a/6)
        self.assertEqual(q['+'],t*(F(1,2)+a*a/18))
        _,r=z.phase_filter(F(1,2),a,t,['-'])
        self.assertEqual(q['+']-r['+'],t*a*a/9)
        self.assertEqual(z.phase_channel(1,a,t)['+']-z.phase_channel(-1,a,t)['+'],t*a/3)
        for word in product(('+','-','e'),repeat=4):
            A=z.phase_channel(1,a,t);B=z.phase_channel(-1,a,t)
            w=v=F(1,2)
            for x in word:w*=A[x];v*=B[x]
            self.assertEqual(z.phase_filter(F(1,2),a,t,word)[0],w/(w+v))
    def test_band_boundary(self):
        m=16;dist=[F(0)]*(m+1);dist[0]=dist[-1]=F(49,100);dist[1]=dist[-2]=F(1,100)
        b,bad,joint,post=z.band_budget(dist,1,F(1,4),F(1,10),4,F(1,2))
        self.assertEqual(b,F(1,50));self.assertEqual(bad,F(13,250))
        self.assertEqual(joint,bad+F(1,12));self.assertEqual(post,2*joint)
    def test_saturated(self):
        counts=p.ising_torus_counts(4,16);_,law=p.collision([F(x,sum(counts)) for x in counts])
        b,rate,joint,post=z.saturated_budget(law,16,16,4)
        self.assertEqual(rate,F(16,1+16**8))
        self.assertEqual(joint,b+16*rate)
        self.assertLess(post,F(1,10**6))
    def test_rejections(self):
        with self.assertRaises(ValueError):z.band_budget([F(1,2),0,F(1,2)],1,F(1,4),1,1,1)
        with self.assertRaises(ValueError):z.instrument_defect({(0,'a'):2},{(0,'a'):1},lambda x:x)
