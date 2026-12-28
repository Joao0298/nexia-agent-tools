"""Validação fail-closed dos gates."""
from dataclasses import dataclass
from enum import Enum
from typing import Iterable

class GateStatus(str, Enum):
    PENDING = "PENDING"
    APPROVED = "APPROVED"
    REJECTED = "REJECTED"

REQUIRED_GATES = frozenset({"license", "sandbox", "human_approval"})

@dataclass(frozen=True)
class GateDecision:
    gate: str
    status: GateStatus
    rationale: str
    evidence: str
    approver: str

    def is_valid_approval(self) -> bool:
        return (self.gate in REQUIRED_GATES and self.status is GateStatus.APPROVED
                and bool(self.rationale.strip()) and bool(self.evidence.strip())
                and bool(self.approver.strip()))

@dataclass(frozen=True)
class GateEvaluation:
    allowed: bool
    missing: tuple[str, ...]
    blocked: tuple[str, ...]

def evaluate_gates(decisions: Iterable[GateDecision]) -> GateEvaluation:
    by_gate: dict[str, GateDecision] = {}
    for decision in decisions:
        if decision.gate in by_gate:
            return GateEvaluation(False, (), (f"duplicate:{decision.gate}",))
        by_gate[decision.gate] = decision
    missing = tuple(sorted(REQUIRED_GATES - by_gate.keys()))
    blocked = tuple(sorted(g for g in REQUIRED_GATES
                           if g in by_gate and not by_gate[g].is_valid_approval()))
    return GateEvaluation(not missing and not blocked, missing, blocked)
