import unittest
from fsm_llm_auditor import FSMLLMAuditor

class TestFSMLLMAuditor(unittest.TestCase):
    def test_latency_bottleneck(self):
        auditor = FSMLLMAuditor(fsm_state='pending', llm_output='busy')
        issues = auditor.audit()
        self.assertIn("Latency bottleneck detected: FSM stuck in pending while LLM is saturated.", issues)

    def test_efficiency_alert(self):
        auditor = FSMLLMAuditor(fsm_state='idle', llm_output='none')
        issues = auditor.audit()
        self.assertIn("Efficiency alert: LLM still active during idle FSM state.", issues)

if __name__ == '__main__':
    unittest.main()
