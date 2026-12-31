import unittest
import erdos_pv_0562_formal_replay as r
class ExactReplayTests(unittest.TestCase):
    def test_frozen(self): self.assertTrue(r.frozen()['finite_lower_bound_unconditional'])
    def test_hostile_report_mutations(self):
        d=r.frozen(); s=(r.E/'C_COMPLETE_RAMSEY_STDOUT_001.txt').read_text()
        for bad in (s.replace('Quot.sound','sorryAx',1),s+'\nerror: bad',s.replace('4 ≤ n','3 ≤ n'),s+'\n'+next(x for x in s.splitlines() if 'depends on axioms:' in x)):
            with self.assertRaises(ValueError): r.census(bad,d['axioms'])
if __name__=='__main__': unittest.main()
