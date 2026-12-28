import unittest
from nexia_agent_tools import GateDecision, GateStatus, ToolWrapperDescriptor, WrapperBlockedError, evaluate_gates

def approved(gate):
    return GateDecision(gate, GateStatus.APPROVED, "revisado", "evidence-1", "responsável")

class GateTests(unittest.TestCase):
    def test_missing_license_blocks(self):
        result = evaluate_gates([approved("sandbox"), approved("human_approval")])
        self.assertFalse(result.allowed)
        self.assertIn("license", result.missing)

    def test_missing_sandbox_blocks(self):
        result = evaluate_gates([approved("license"), approved("human_approval")])
        self.assertFalse(result.allowed)
        self.assertIn("sandbox", result.missing)

    def test_missing_human_approval_blocks(self):
        result = evaluate_gates([approved("license"), approved("sandbox")])
        self.assertFalse(result.allowed)
        self.assertIn("human_approval", result.missing)

    def test_pending_or_incomplete_evidence_blocks(self):
        pending = GateDecision("license", GateStatus.PENDING, "aguardando", "", "")
        result = evaluate_gates([pending, approved("sandbox"), approved("human_approval")])
        self.assertFalse(result.allowed)
        self.assertIn("license", result.blocked)

    def test_all_three_approved_allows_validation(self):
        decisions = (approved("license"), approved("sandbox"), approved("human_approval"))
        self.assertTrue(evaluate_gates(decisions).allowed)
        wrapper = ToolWrapperDescriptor("candidate", "1.0", decisions)
        wrapper.validate_approval()
        self.assertEqual(wrapper.describe()["mode"], "descriptor-only")

    def test_wrapper_blocks_without_all_gates(self):
        wrapper = ToolWrapperDescriptor("candidate", "1.0", (approved("license"),))
        with self.assertRaises(WrapperBlockedError):
            wrapper.validate_approval()

    def test_duplicate_gate_blocks(self):
        result = evaluate_gates([approved("license"), approved("license"),
                                 approved("sandbox"), approved("human_approval")])
        self.assertFalse(result.allowed)

if __name__ == "__main__":
    unittest.main()
