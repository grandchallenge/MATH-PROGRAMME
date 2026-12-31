from fractions import Fraction as F
from itertools import combinations, product
from math import cos, sin, pi, sqrt, exp
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"research/csm-001"))
import multimode_adaptive as m


class MultimodeAdaptiveTests(unittest.TestCase):
    def test_signed_exact_activity_covariance(self):
        for n in (6, 8, 10):
            p,c0,c1,c2=m.edge_covariances(n)
            laws=[]
            for subset in combinations(range(n),n//2):
                bits=set(subset)
                laws.append([int((i in bits)!=((i+1)%n in bits)) for i in range(n)])
            mean=lambda xs:sum(xs,F(0))/len(laws)
            self.assertEqual(mean(row[0] for row in laws),p)
            for j,c in ((0,c0),(1,c1),(n-1,c1),(2,c2)):
                self.assertEqual(mean(row[0]*row[j] for row in laws)-p*p,c)
            for w in ([F((-1)**i*(i+1),n) for i in range(n)],
                      [F(1,n)]*n,[F(i%3-1,7) for i in range(n)]):
                vals=[sum(x*y for x,y in zip(w,row)) for row in laws]
                self.assertEqual(mean(x*x for x in vals)-mean(vals)**2,
                                 m.weighted_variance(n,w))

    def test_fourier_product_identities_and_enclosures(self):
        for n in (10,16,22,40):
            modes=list(product(range(1,(n-1)//4+1),("sin","cos")))
            p,c0,c1,c2=map(float,m.edge_covariances(n))
            def u(mode,i):
                k,phase=mode
                a=2*pi*k*(i+0.5)/n
                return sqrt(2/n)*(cos(a) if phase=="sin" else -sin(a))
            for a,b in product(modes, repeat=2):
                j,k=a[0],b[0]
                w=[u(a,i)*u(b,i) for i in range(n)]
                sq=sum(x*x for x in w)
                overlap=sum(w[i]*w[(i+1)%n] for i in range(n))
                if a==b:
                    S,R=3/(2*n),1/n+cos(4*pi*j/n)/(2*n)
                elif j==k:
                    S,R=1/(2*n),cos(4*pi*j/n)/(2*n)
                else:
                    S,R=1/n,(cos(2*pi*(j-k)/n)+cos(2*pi*(j+k)/n))/(2*n)
                self.assertAlmostEqual(sum(w),int(a==b),places=12)
                self.assertAlmostEqual(sq,S,places=12)
                self.assertAlmostEqual(overlap,R,places=12)
                var=(c0-c2)*sq+2*(c1-c2)*overlap+c2*sum(w)**2
                exact=sqrt(max(0,var+(p-.5)**2*int(a==b)))/2
                self.assertGreaterEqual(float(m.bracket_pair(n,a,b))+1e-14,exact)

    def test_kernel_enclosures(self):
        n=40
        es=[(F(0),1,"cos"),(F(1,16),4,"sin"),(F(1,8),7,"cos")]
        def rates(e):return 2*n*n*sin(pi*e[1]/n)**2
        for a,b in product(es,repeat=2):
            A,B=rates(a),rates(b)
            self.assertTrue(16*a[1]**2<=A<=20*a[1]**2)
            t=min(a[0],b[0])
            v=2*sqrt(A*B)/(A+B)*exp(-A*float(a[0]-t)-B*float(b[0]-t))
            self.assertGreaterEqual(float(m.pair_overlap(a,b))+1e-14,v)
        for eps in product(es,repeat=3):
            t=min(x[0] for x in eps); A=[rates(x) for x in eps]
            v=exp(-sum(a*float(x[0]-t) for a,x in zip(A,eps)))
            self.assertGreaterEqual(float(m.kernel_attenuation(eps))+1e-14,v)
            p=float(m.edge_covariances(n)[0])
            J=[66/7*x[1]/n**1.5 for x in eps]
            actual=min(p*sqrt(A[(i+1)%3]*A[(i+2)%3])*J[i]/sum(A)*v for i in range(3))
            self.assertGreaterEqual(float(m.triple_jump(n,*eps))+1e-14,actual)

    def test_menu_calibration(self):
        es=[(0,1,"cos"),(F(1,16),1,"sin"),(F(1,16),4,"cos"),(F(1,8),2,"cos")]
        eta,b,c,err=m.menu_certificate(10**6,es,[2]*4)
        raw=sum(m.transport(10**6,es,resolved=False))
        self.assertLess(b+c,F(42,100)*raw)
        self.assertLess(err,F(19895594,10**9))
        self.assertEqual(err,eta+b+c)
        self.assertLess(m.menu_certificate(10**8,es,[2]*4)[-1],F(198956,10**8))

    def test_adaptive_pushforward_and_conditional_tv(self):
        ws=list(product(range(3),repeat=4))
        p={w:F(i+1,sum(range(1,len(ws)+1))) for i,w in enumerate(ws)}
        q={w:F(1,len(ws)) for w in ws}
        def policy(w):
            j=1 if w[0]==1 else 2
            return ((0,w[0],j,w[j]),w[3])
        a,b=m.pushforward(p,policy),m.pushforward(q,policy)
        e=m.l1(a,b)
        self.assertLessEqual(e,m.l1(p,q))
        hs={h for h,z in a}
        risk=F(0)
        for h in hs:
            ph=sum(a.get((h,z),0) for z in range(3))
            qh=sum(b.get((h,z),0) for z in range(3))
            risk+=sum(abs(a.get((h,z),0)-ph*b.get((h,z),0)/qh)
                      for z in range(3))/2
        self.assertLessEqual(risk,e)
        # No minimum evidence: Q can assign zero to entire transcripts.
        q={ws[0]:F(1)}
        b=m.pushforward(q,policy)
        self.assertLessEqual(m.l1(a,b),m.l1(p,q))

    def test_reject_outside_contract(self):
        for bad in ((0,4,"cos"),(-1,1,"cos"),(0,1,"other")):
            with self.assertRaises(ValueError):m.menu_certificate(16,[bad],[2])
        with self.assertRaises(ValueError):m.menu_certificate(16,[(0,1,"cos")],[2],F(1,3))
        with self.assertRaises(ValueError):m.menu_certificate(16,[(0,1,"cos")],[-1])
        with self.assertRaises(ValueError):m.edge_covariances(7)


if __name__=="__main__":
    unittest.main()
