"""Finite correspondence checks for the reservation and withdrawal projections."""
import unittest
from tempfile import TemporaryDirectory
from itertools import combinations, product
from pathlib import Path
from kernel import Run

class Projection(unittest.TestCase):
    def test_memo(self):
        def strict(v,ps):
            return v==1 and all(p==1 for p in ps)
        def sequence(tmp,memo):
            db=Run(Path(tmp)/str(memo),{'a':[],'b':['a']},{'a':0,'b':0},
                   {'x':['a','b']},5,'cache',{'a':strict,'b':strict},memo=memo)
            views=[]
            for r,k,parents,v in [('p','a',[],1),('q','a',[],1),('r','b',['p'],1),
                                  ('s','b',['q'],1),('t','b',['q'],0)]:
                db.step('start',r,'x',k,parents)
                db.step('return',r,'x',value=v)
                views.append(db.step())
            for r in ['p','q']:
                db.step('withdraw',r,'@host')
                views.append(db.step())
            return views
        with TemporaryDirectory() as tmp:
            baseline=sequence(tmp,False)
            self.assertEqual(baseline,sequence(tmp,True))
            self.assertEqual(baseline[-2]['live'],{'q':'a','s':'b'})
            self.assertFalse(baseline[-1]['live'])

    def test_changed_verifier(self):
        def yes(v,args):
            return True
        def no(v,args):
            return False
        with TemporaryDirectory() as tmp:
            def bind(fn):
                return Run(Path(tmp)/'db',{'x':[]},{'x':None},{'a':['x']},1,'fixed',{'x':fn})
            bind(yes)
            with self.assertRaisesRegex(ValueError,'contract changed'):
                bind(no)

    def test_all_four_node_dags_in_fixed_order(self):
        names = 'abcd'
        edges = list(combinations(names, 2))
        for mask in range(1 << len(edges)):
            parents = {k:[] for k in names}
            for i,(a,b) in enumerate(edges):
                if mask & (1<<i):
                    parents[b].append(a)
            closure = {k:{k} for k in names}
            for k in names:
                for p in parents[k]:
                    closure[k].update(closure[p])
            with TemporaryDirectory() as tmp:
                def resume():
                    return Run(Path(tmp)/'db',parents,dict.fromkeys(names,1),
                               {k:[k] for k in names},4,'projection')
                db=resume()
                for k in names:
                    db.step('start',k,k,k,parents[k])
                    db.step('return',k,k,value=1)
                # Separate suffixes from the same committed prefix.
                prefix=(Path(tmp)/'db').read_bytes()
                for dead in product([False,True],repeat=4):
                    (Path(tmp)/'db').write_bytes(prefix)
                    cut={k for k,flag in zip(names,dead) if flag}
                    for k in sorted(cut):
                        db.step('withdraw',k,'@host')
                    state=resume().step()
                    self.assertEqual(state['spent'],4)
                    self.assertEqual(set(state['live']),{k for k in names if closure[k].isdisjoint(cut)})
