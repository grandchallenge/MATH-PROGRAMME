from pathlib import Path
import sys,unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"research/csm-001"))
import continuation_law_discovery as m

class LawDiscoveryTests(unittest.TestCase):
    def test_operator_normalization(self):
        from fractions import Fraction as F
        for (u,z),M in m.operators().items():
            for i,row in enumerate(M):
                for j,v in enumerate(row):
                    self.assertEqual(F(v,m.D),m.physical.P[u][i][j]*int(z==-1 or m.physical.K[j]==z))

    def test_horner_and_degrees(self):
        a=m.Law(m.operators())
        self.assertEqual(tuple(len(a.laws[g][0]) for g in m.KEYS),(20,9,7,13,5,7,20,9,7))
        for g,(c,p) in a.laws.items():
            M=a.ops[g]
            h=m.I
            for z in reversed(c):
                h=tuple(tuple(x+z*int(i==j) for j,x in enumerate(row)) for i,row in enumerate(a.m.mm(h,M)))
            self.assertTrue(all(not x for row in h for x in row))
        self.assertEqual(a.acquire[0],256960)
        self.assertEqual(a.acquire[2],14852)

    def test_independent_small_step(self):
        from fractions import Fraction as F
        a=m.Law(m.operators())
        for q in m.cohort("short",16):
            blocks,t,i=q
            v=tuple(map(F,m.TERMINALS[t]))
            for (u,z),n in reversed(blocks):
                for _ in range(n):
                    v=tuple(sum(p*x*int(z==-1 or m.physical.K[j]==z) for j,(p,x) in enumerate(zip(row,v))) for row in m.physical.P[u])
            actual=(sum(v) if i==-1 else v[i])*m.D**sum(n for _,n in blocks)
            self.assertEqual(a.query(q),actual)

    def test_frozen_economics(self):
        for name,expected in (("short",(160154,189666,350734)),("long",(948490,1629152,633359))):
            r=m.experiment(name)
            vals=tuple(r[k][2][-1][1] for k in ("Direct","Complete","Law"))
            self.assertEqual(vals,expected)
            self.assertEqual(r["Law"][0][2],14852)
            self.assertEqual(5*vals[2]<=4*min(vals[:2]),name=="long")

if __name__=="__main__":unittest.main()
