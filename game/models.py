from dataclasses import dataclass
from typing import Dict, List, Tuple

Economy = Dict[str, int]

@dataclass(frozen=True)
class Scenario:
    name: str
    setup: str
    success_commands: List[Tuple[str, int]]
    success_outcome: str
    failure_outcome: str
