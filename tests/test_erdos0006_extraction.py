"""Replay the frozen bounded BFT extraction controls, not prime infinitude."""
import json
from pathlib import Path
import unittest
from experiments.erdos_proof_verification.erdos0006_extraction import run

ROOT = Path(__file__).resolve().parents[1]

class Erdos0006ExtractionTests(unittest.TestCase):
    def test_exact_replay(self):
        expected = json.loads((ROOT / 'governance/erdos_proof_verification/evidence/0006/B_EXTRACTION_CONTROLS_001.json').read_text())
        self.assertEqual(run(), expected)
        self.assertEqual(expected['counts']['k4_actual_isolated_cases'], 60)
        self.assertFalse(expected['kernel_replayed'])
        self.assertFalse(expected['prime_infinitude_proved_by_tests'])
