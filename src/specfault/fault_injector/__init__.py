"""Fault injection base class and registry."""

from __future__ import annotations

import random
from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from specfault.models import FaultType, InjectedTask, Severity, Task


class FaultInjector(ABC):
    """Base class for all fault injectors."""

    def __init__(self, severity: Severity = "medium", seed: int | None = None) -> None:
        self.severity = severity
        self.seed = seed
        if seed is not None:
            random.seed(seed)

    @property
    @abstractmethod
    def fault_type(self) -> FaultType:
        ...

    @abstractmethod
    def inject(self, task: Task) -> InjectedTask:
        """Inject a fault into the task input and return the corrupted version."""
        ...

    def _severity_to_float(self) -> float:
        mapping = {"light": 0.15, "medium": 0.3, "severe": 0.5}
        return mapping.get(self.severity, 0.3)
