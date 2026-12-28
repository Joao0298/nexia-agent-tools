"""Descritor não executável de integração."""
from dataclasses import dataclass
from .gates import GateDecision, evaluate_gates

class WrapperBlockedError(RuntimeError):
    """Gates não autorizam prosseguir."""

@dataclass(frozen=True)
class ToolWrapperDescriptor:
    name: str
    version: str
    decisions: tuple[GateDecision, ...]

    def __post_init__(self) -> None:
        if not self.name.strip() or not self.version.strip():
            raise ValueError("name e version são obrigatórios")

    def validate_approval(self) -> None:
        result = evaluate_gates(self.decisions)
        if not result.allowed:
            raise WrapperBlockedError(
                f"bloqueado: missing={result.missing}, blocked={result.blocked}")

    def describe(self) -> dict[str, str]:
        return {"name": self.name, "version": self.version, "mode": "descriptor-only"}
