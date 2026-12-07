from fractions import Fraction as F
from itertools import product
from pathlib import Path
import sys
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"research/csm-001"))
import certificate_transport as m

class TransportTests(unittest.TestCase):
    def test_closure_and_coefficients(self):
        c=m.columns()
        base=m.Basis([m.ONE,*c.values()])
        contrast=m.Basis([m.ONE,*m.gaps(c).values()])
        self.assertEqual((len(base.vs),len(contrast.vs)),(7,5))
        for u in m.A:
            for b,r in ((base,10),(contrast,9)):
                self.assertEqual(len(m.Basis(b.vs+[m.apply(u,v) for v in b.vs]).vs),r)
        self.assertEqual(len(m.closure(base.vs).vs),10)
        self.assertEqual(len(m.closure(contrast.vs).vs),10)
        b,extras=m.transport_basis()
        self.assertEqual(len(extras),3)
        for v,u,z in product(b.vs,m.A,(None,0,1)):
            w=m.apply(u,v,z)
            coeff=b.coordinates(w)
            self.assertEqual(w,tuple(sum(a*x for a,x in zip(coeff,col)) for col in zip(*b.vs)))
        # Independence: rank via unrelated row elimination.
        rows=[list(row) for row in zip(*b.vs)]
        rank=0
        for j in range(len(b.vs)):
            k=next((i for i in range(rank,len(rows)) if rows[i][j]),None)
            if k is None:continue
            rows[rank],rows[k]=rows[k],rows[rank]
            rows[rank]=[x/rows[rank][j] for x in rows[rank]]
            for i in range(rank+1,len(rows)):
                a=rows[i][j]
                rows[i]=[x-a*y for x,y in zip(rows[i],rows[rank])]
            rank+=1
        self.assertEqual(rank,10)

    def test_opposite_decision_obstruction(self):
        p,q,fp,fq=m.opposing_contexts()
        self.assertEqual(sum(p),1)
        self.assertEqual(sum(q),1)
        self.assertGreaterEqual(min(*p,*q),0)
        c=m.columns()
        for v in c.values():self.assertEqual(m.expectation(p,v),m.expectation(q,v))
        self.assertEqual(max(range(3),key=fp.__getitem__),0)
        self.assertEqual(max(range(3),key=fq.__getitem__),2)
        self.assertEqual(fp[0]-fp[2],fq[2]-fq[0])
        self.assertGreater(fp[0]-fp[2],F(1,100))
        self.assertLess(fp[1],min(fp[0],fp[2]))
        self.assertLess(fq[1],min(fq[0],fq[2]))

    def test_residual_and_missing_relation(self):
        c=m.columns();b=m.Basis([m.ONE,*c.values()])
        v=m.apply(-1,m.sub(c[0,1],c[0,-1]))
        with self.assertRaises(ValueError):b.coordinates(v)
        for p in (m.model.prior(-1),m.model.prior(1)):
            bd=m.point_bounds(b,p,F(0))
            lo,hi=m.transport_with_residual(b,v,bd)
            self.assertLessEqual(lo,m.expectation(p,v))
            self.assertGreaterEqual(hi,m.expectation(p,v))
        with self.assertRaises(ValueError):m.interval([1],[])
        with self.assertRaises(ValueError):m.interval([1],[(1,0)])

    def test_direct_transport_and_regret(self):
        p=tuple((x+y)/2 for x,y in zip(m.model.prior(-1),m.model.prior(1)))
        b,_=m.transport_basis();c=m.columns()
        bounds=m.point_bounds(b,p,F(1,10000))
        for word in ((),(-1,),(0,),(1,),(-1,1,0)):
            q=m.context(p,word)
            for v in c.values():
                w=v
                for u in reversed(word):w=m.apply(u,w)
                lo,hi=m.interval(b.coordinates(w),bounds)
                self.assertLessEqual(lo,m.expectation(q,v))
                self.assertGreaterEqual(hi,m.expectation(q,v))
            best=sum(max(m.expectation(q,c[z,u]) for u in m.A) for z in (0,1))
            for pol in product(m.A,repeat=2):
                actual=best-sum(m.expectation(q,c[z,pol[z]]) for z in (0,1))
                self.assertLessEqual(actual,m.regret_bound(b,bounds,word,pol))
        self.assertEqual(m.regret_bound(b,bounds,(-1,),(1,0)),0)
        self.assertEqual(m.regret_bound(b,bounds,(0,),(1,0)),0)
        self.assertLess(m.regret_bound(b,bounds,(1,),(-1,0)),F(4,1000))

    def test_washout_contraction(self):
        for j in range(m.N):
            self.assertEqual(sum(m.model.P[0][i][j] for i in range(m.N)),1)
        self.assertLess(m.contraction64(),F(1,4))
        self.assertGreater(m.contraction64(),F(21,100))

    def test_single_path_calibration(self):
        k,bd,cost,r,eta=m.reset_free_calibration()
        self.assertEqual(k,[8192,856,633,976,3079,3442,3113,4108,4046,3749])
        self.assertEqual(cost,15859712)
        self.assertEqual(eta,F(1,1024))
        self.assertGreaterEqual(r*r,F(3,8192))
        b,_=m.transport_basis()
        p=tuple(F(1,m.N) for _ in range(m.N))
        for v,(l,h) in zip(b.vs,bd):
            self.assertLessEqual(l,m.expectation(p,v))
            self.assertGreaterEqual(h,m.expectation(p,v))
        self.assertGreater(m.regret_bound(b,bd,(0,),(1,0)),F(3,100))
        with self.assertRaises(ValueError):m.reset_free_calibration(0)

if __name__=="__main__":unittest.main()
