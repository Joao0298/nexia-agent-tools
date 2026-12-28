"""Registro local em memória; sem acesso externo."""
from dataclasses import dataclass, field
from .gates import GateDecision, evaluate_gates

@dataclass(frozen=True)
class Candidate:
    name: str
    url: str
    version: str
    license_name: str = ""
    risks: tuple[str, ...] = ()
    decisions: tuple[GateDecision, ...] = ()

    def __post_init__(self) -> None:
        if not self.name.strip() or not self.url.strip() or not self.version.strip():
            raise ValueError("name, url e version são obrigatórios")

    @property
    def approved(self) -> bool:
        return evaluate_gates(self.decisions).allowed

@dataclass
class CandidateRegistry:
    _items: dict[str, Candidate] = field(default_factory=dict)

    def add(self, candidate: Candidate) -> None:
        key = candidate.name.casefold()
        if key in self._items:
            raise ValueError("candidato já registrado")
        self._items[key] = candidate

    def get(self, name: str) -> Candidate:
        return self._items[name.casefold()]

    def list_all(self) -> tuple[Candidate, ...]:
        return tuple(self._items.values())
