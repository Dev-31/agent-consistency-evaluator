import time
import logging

class FSMLLMAuditor:
    def __init__(self, fsm_state, llm_output):
        self.fsm_state = fsm_state
        self.llm_output = llm_output
        self.logger = logging.getLogger("FSM-LLM-Auditor")

    def audit(self):
        """
        Audits the interface between the FSM and LLM.
        Returns a dictionary of potential bottlenecks or state conflicts.
        """
        issues = []
        
        # Simple heuristic: check if FSM state is 'pending' while LLM is returning 'busy'
        if self.fsm_state == 'pending' and self.llm_output == 'busy':
            issues.append("Latency bottleneck detected: FSM stuck in pending while LLM is saturated.")
        
        # Simple heuristic: check for state-output mismatch
        if self.fsm_state == 'idle' and self.llm_output == 'none':
            issues.append("Efficiency alert: LLM still active during idle FSM state.")

        return issues

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    auditor = FSMLLMAuditor(fsm_state='pending', llm_output='busy')
    print(f"Audit results: {auditor.audit()}")
