import unittest, tempfile, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from kernel import Run
from itertools import permutations,combinations

P={'a':[],'b':[],'c':['a','b'],'d':['c']}
G=dict(a=1,b=2,c=3,d=4)
A={k:[k] for k in P}

def open_run(path,cap=8): return Run(path,P,G,A,cap,'test')
def put(db,k,r=None,ps=()):
    r=r or k
    db.step('start',r,k,k,ps)
    db.step('return',r,k,value=G[k])

class Cases(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path=Path(tmp.name)/'test.db'
        self.db=open_run(self.path)
        self.s=self.db.step

    def test_policy(self):
        with self.assertRaises(ValueError): self.s('start','a','b','a')
        with self.assertRaises(ValueError): self.s('start','c','c','c')
        self.assertEqual(self.s()['spent'],0)
        self.s('start','a','a','a')
        with self.assertRaises(ValueError): self.s('return','a','b',value=1)
        with self.assertRaises(ValueError): self.s('withdraw','a','a')
        self.s('return','a','a',value=True)
        self.assertFalse(self.s()['live'])
        with self.assertRaises(ValueError): self.s('return','a','a',value=1)
        with self.assertRaises(ValueError): open_run(self.path,9)
        with self.assertRaises(ValueError): Run(self.path,P,G,A,8,'other')

    def test_race(self):
        def reserve(i):
            try: return self.s('start',str(i),'a','a')
            except ValueError as e:
                self.assertEqual(str(e),'budget')
                return False
        with ThreadPoolExecutor(12) as pool:
            self.assertEqual(sum(pool.map(reserve,range(25))),8)
        self.assertEqual(self.s()['spent'],8)

    def test_cut_sets(self):
        for order in permutations('ab'):
            for m in range(16):
                db=open_run(str(self.path)+''.join(order)+str(m))
                for k in order: put(db,k)
                put(db,'c',ps=['a','b'])
                put(db,'d',ps=['c'])
                cut={k for i,k in enumerate(P) if (m>>i)&1}
                for k in cut: db.step('withdraw',k,'@host')
                expected={k for k,anc in zip(P,['a','b','abc','abcd']) if not cut.intersection(anc)}
                self.assertEqual(set(db.step()['live']),expected)

    def test_alternative(self):
        for k in 'ab': put(self.db,k)
        put(self.db,'a','alt')
        put(self.db,'c',ps=['a','b'])
        self.s('start','d','d','d',['c'])
        self.s('withdraw','a','@host')
        self.assertEqual(self.s()['stale'],['d'])
        with self.assertRaises(ValueError): self.s('return','d','d',value=4)
        put(self.db,'c','new',['alt','b'])
        put(self.db,'d','last',['new'])
        self.assertEqual(self.s()['missing'],[])
        self.assertNotIn('c',self.s()['live'])

    def test_abrupt_exit(self):
        code="""from test_kernel import *
import os
db=open_run(sys.argv[1])
put(db,'a')
db.step('start','b','b','b')
os._exit(73)"""
        self.assertEqual(subprocess.run([sys.executable,'-c',code,str(self.path)]).returncode,73)
        db=open_run(self.path)
        self.assertEqual(db.step()['pending'],['b'])
        self.assertFalse(db.step('start','b','b','b'))
        db.step('return','b','b',value=2)
        self.assertFalse(db.step('return','b','b',value=2))
        put(db,'c',ps=['a','b'])
        put(db,'d',ps=['c'])
        self.assertEqual(db.step()['spent'],4)
        self.assertEqual(db.step()['missing'],[])

if __name__=='__main__': unittest.main()
