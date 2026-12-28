"""Governança local de ferramentas; sem execução externa."""
from .gates import GateDecision, GateStatus, GateEvaluation, evaluate_gates
from .registry import Candidate, CandidateRegistry
from .wrapper import ToolWrapperDescriptor, WrapperBlockedError

__all__ = ["GateDecision", "GateStatus", "GateEvaluation", "evaluate_gates",
           "Candidate", "CandidateRegistry", "ToolWrapperDescriptor", "WrapperBlockedError"]
