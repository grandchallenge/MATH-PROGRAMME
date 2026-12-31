"""Replay all bounded capacity certificates and compare the immutable result."""
import json
from pathlib import Path
import unittest
from experiments.erdos_proof_verification.erdos0007_capacity import run

ROOT = Path(__file__).resolve().parents[1]

class Erdos0007CapacityTests(unittest.TestCase):
    def test_exact_replay(self):
        expected = json.loads((ROOT / 'governance/erdos_proof_verification/evidence/0007/B_CAPACITY_REPLAY_001.json').read_text())
        self.assertEqual(run(), expected)
        self.assertEqual(len(expected['certificates']), 23)
        self.assertTrue(all(r['strict_deficit'] > 0 for r in expected['certificates']))
