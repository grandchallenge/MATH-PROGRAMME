#!/usr/bin/env python3
import importlib.util
import unittest
from pathlib import Path
p=Path(__file__).with_name('erdos_pv_queue.py')
spec=importlib.util.spec_from_file_location('pv_queue',p)
# command-line module import uses its same-directory validator
import sys
sys.path.insert(0,str(p.parent))
q=importlib.util.module_from_spec(spec);spec.loader.exec_module(q)

class QueueTests(unittest.TestCase):
    def test_first_runnable_reflects_protected_source_completion(self):
        x=q.candidates('A')
        self.assertTrue(x)
        first=x[0]
        self.assertEqual(first['queue_issue'],3212)
        self.assertGreater(first['problem_id'],1)
        row=q.read('governance/erdos_proof_verification/coverage/cohorts/0001-0100.json')['items'][first['problem_id']-1]
        self.assertTrue(q.permitted(row,'A'))
        self.assertEqual(row['stage_work_items']['A']['work_status'],'UNEXECUTED')
    def test_cohort_transition_exact(self):
        x=q.candidates('A',after=99,limit=2)
        self.assertEqual([r['problem_id'] for r in x],[100,101])
    def test_shard_filter(self):
        x=q.candidates('A',cohort='1201-1221',limit=30)
        self.assertEqual((len(x),x[0]['problem_id'],x[-1]['problem_id']),(21,1201,1221))
        self.assertTrue(all(r['queue_issue']==3224 for r in x))
    def test_protected_math_return_not_selected_again(self):
        x=q.candidates('B',limit=5)
        self.assertTrue(all(r['task_id']!='ERDOS-PV-0001-B' for r in x))
        self.assertTrue(all(r['problem_id']>1 for r in x))
        cohort=q.read('governance/erdos_proof_verification/coverage/cohorts/0001-0100.json')
        for candidate in x:
            if candidate['cohort']!='0001-0100':
                continue
            row=cohort['items'][candidate['problem_id']-1]
            self.assertTrue(q.permitted(row,'B'))
            self.assertIn(row['stage_work_items']['A']['work_status'],q.READY)
        self.assertTrue(all(r['problem_id']>1 for r in q.candidates('B',after=1,limit=5)))
    def test_formal_selection_is_scoped_to_reviewed_math(self):
        candidates=q.candidates('C',limit=5)
        self.assertTrue(all(x['problem_id']!=1 for x in candidates))
        for x in candidates:
            reg=q.read(q.REG)
            meta=reg['cohorts'][(x['problem_id']-1)//100]
            row=q.read(meta['packet'])['items'][(x['problem_id']-1)%100]
            self.assertTrue(q.permitted(row,'C'))
            self.assertIn(row['stage_work_items']['B']['work_status'],q.READY)
            self.assertEqual(row['stage_work_items']['C']['work_status'],'UNEXECUTED')
    def test_documentary_selection_after_exact_c_protected_admission(self):
        candidates=q.candidates('D',limit=5)
        self.assertTrue(all(r['task_id']!='ERDOS-PV-0560-D' for r in candidates))
        for candidate in candidates:
            if candidate['problem_id'] in (2,27,560,561,562,563,564):
                row=q.read('governance/erdos_proof_verification/coverage/cohorts/'+candidate['cohort']+'.json')['items'][(candidate['problem_id']-1)%100]
                stage=row['stage_work_items']['C']
                self.assertEqual(stage['work_status'],'PROTECTED_ADMITTED')
                self.assertTrue(stage['protected_admission_ref'].startswith('grandchallenge/MATH-PROGRAMME@'))

    def test_2_and_27_native_admission_gate_rejects_candidate_and_missing_ref(self):
        from copy import deepcopy
        for problem in (2,27):
            with self.subTest(problem=problem):
                row=deepcopy(q.read('governance/erdos_proof_verification/coverage/cohorts/0001-0100.json')['items'][problem-1])
                self.assertEqual(row['problem_id'],problem)
                stages=row['stage_work_items']
                for target,prior in [('C','B'),('D','C')]:
                    stages[target]['work_status']='UNEXECUTED'
                    stages[prior]['work_status']='VERIFIED_BOUNDED'
                    stages[prior]['protected_admission_ref']=None
                    self.assertFalse(q.permitted(row,target))
                    stages[prior]['work_status']='PROTECTED_ADMITTED'
                    self.assertFalse(q.permitted(row,target))
                    stages[prior]['protected_admission_ref']='grandchallenge/MATH-PROGRAMME@'+'a'*40
                    self.assertTrue(q.permitted(row,target))
    def test_pilot_reuse_does_not_run_duplicate_work(self):
        x=q.read('governance/erdos_proof_verification/coverage/cohorts/0201-0300.json')['items'][45]
        self.assertEqual(x['problem_id'],246)
        self.assertFalse(q.permitted(x,'B'))
        self.assertEqual(x['stage_work_items']['B']['issue_number'],3202)
    def test_566_567_formal_source_override_fails_closed(self):
        for problem, expected in q.RAMSEY_SOURCE_BLOBS.items():
            with self.subTest(problem=problem):
                row = q.read('governance/erdos_proof_verification/coverage/cohorts/0501-0600.json')['items'][problem-501]
                self.assertEqual(row['problem_id'], problem)
                x = q.checked_formal_source_override(problem)
                self.assertEqual(x['commit'], q.RAMSEY_SOURCE_COMMIT)
                self.assertEqual(x['git_blob_sha1'], expected)
                self.assertEqual(x['original_invariant'], 'SimpleGraph.graphRamsey')
                self.assertEqual(x['legacy_invariant_disallowed'], 'SimpleGraph.sizeRamsey')
        self.assertIsNone(q.checked_formal_source_override(564))

    def test_selected_560_562_enter_existing_phase_b_only(self):
        x=q.candidates('B',after=559,cohort='0501-0600',limit=10)
        self.assertEqual([r['problem_id'] for r in x],[])  # all three B tasks returned or protected
        row=q.read('governance/erdos_proof_verification/coverage/cohorts/0501-0600.json')['items'][61]
        self.assertFalse(q.permitted(row,'B'))
        self.assertEqual(q.permitted(row,'C'),row['stage_work_items']['B']['work_status']=='PROTECTED_ADMITTED' and row['stage_work_items']['C']['work_status']=='UNEXECUTED')
        self.assertTrue(all(r['queue_issue']==3230 for r in x))
        self.assertTrue(all(r['triage_decision']=='SELECTED_WITH_MANIFEST' for r in x))
        self.assertFalse(any(xi['problem_id'] in (563,564) for xi in x))

    def test_561_b_candidate_not_claimable_twice_or_formal_before_protected(self):
        row=q.read('governance/erdos_proof_verification/coverage/cohorts/0501-0600.json')['items'][60]
        b=row['stage_work_items']['B']
        self.assertIn(b['work_status'],('VERIFIED_BOUNDED','PROTECTED_ADMITTED'))
        self.assertFalse(q.permitted(row,'B'))
        self.assertEqual(q.permitted(row,'C'),b['work_status']=='PROTECTED_ADMITTED' and row['stage_work_items']['C']['work_status']=='UNEXECUTED')
        self.assertNotIn(561,[x['problem_id'] for x in
            q.candidates('B',after=559,cohort='0501-0600',limit=10)])

    def test_561_c_candidate_cannot_be_dispatched_or_bypass_d_gate(self):
        cohort=q.read('governance/erdos_proof_verification/coverage/cohorts/0501-0600.json')
        row=cohort['items'][60]
        c=row['stage_work_items']['C']
        self.assertIn(c['work_status'],('VERIFIED_BOUNDED','PROTECTED_ADMITTED'))
        self.assertEqual(c['review_status'],'ROLE_SCOPED_CRITICAL_PASS')
        self.assertFalse(q.permitted(row,'C'))
        self.assertEqual(q.permitted(row,'D'),c['work_status']=='PROTECTED_ADMITTED' and row['stage_work_items']['D']['work_status']=='UNEXECUTED')
        self.assertNotIn(561,[x['problem_id'] for x in
             q.candidates('C',after=560,cohort='0501-0600',limit=10)])

    def test_560_d_reviewed_candidate_not_dispatched_without_reclaiming_c(self):
        from copy import deepcopy
        cohort=q.read('governance/erdos_proof_verification/coverage/cohorts/0501-0600.json')
        row=cohort['items'][560-501]
        self.assertEqual(row['stage_work_items']['B']['work_status'],'PROTECTED_ADMITTED')
        self.assertEqual(row['stage_work_items']['C']['work_status'],'PROTECTED_ADMITTED')
        self.assertFalse(q.permitted(row,'B'))
        self.assertFalse(q.permitted(row,'C'))
        self.assertEqual(row['stage_work_items']['D']['work_status'],'PROTECTED_ADMITTED')
        self.assertFalse(q.permitted(row,'D'))
        can_claim_documentary=deepcopy(row)
        can_claim_documentary['stage_work_items']['D']['work_status']='UNEXECUTED'
        self.assertTrue(q.permitted(can_claim_documentary,'D'))
        self.assertNotIn(560,[x['problem_id'] for x in
                               q.candidates('C',after=559,cohort='0501-0600',limit=10)])
        premature_documentary=deepcopy(row)
        premature_documentary['stage_work_items']['C']['work_status']='VERIFIED_BOUNDED'
        premature_documentary['stage_work_items']['C']['protected_admission_ref']=None
        self.assertFalse(q.permitted(premature_documentary,'D'))
        premature=deepcopy(row)
        premature['stage_work_items']['C']['work_status']='UNEXECUTED'
        premature['stage_work_items']['B']['work_status']='VERIFIED_BOUNDED'
        premature['stage_work_items']['B']['protected_admission_ref']=None
        self.assertFalse(q.permitted(premature,'C'))

    def test_pending_triage_never_enters_phase_b(self):
        x=q.read('governance/erdos_proof_verification/coverage/cohorts/0501-0600.json')['items'][62]
        self.assertEqual(x['problem_id'],563)
        # Even if a future Phase A receipt becomes green, PENDING must not
        # convert source work automatically into mathematical-verification work.
        from copy import deepcopy
        lifted=deepcopy(x)
        lifted['stage_work_items']['A']['work_status']='VERIFIED_BOUNDED'
        self.assertFalse(q.permitted(lifted,'B'))

    def test_none_beyond_last(self):self.assertEqual(q.candidates('A',after=1221),[])
    def test_source_snapshots_are_not_claims(self):
        x=q.candidates('A')[0]
        self.assertTrue(x['requires_atomic_claim_and_live_readback'])
        self.assertNotIn('certified',x)

if __name__=='__main__':unittest.main()
