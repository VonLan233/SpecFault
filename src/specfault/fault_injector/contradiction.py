"""Contradiction fault injector."""

from __future__ import annotations

import random
import re

from specfault.fault_injector import FaultInjector
from specfault.models import FaultType, InjectedTask, Severity, Task


class ContradictionInjector(FaultInjector):
    """Injects contradictory requirements into the input."""

    CONTRADICTION_PATTERNS = [
        (r"must be (\w+)", r"must NOT be \1"),
        (r"should (\w+)", r"should NEVER \1"),
        (r"requires? (\w+)", r"prohibits \1"),
        (r"maximum (\d+)", r"minimum \1"),
        (r"minimum (\d+)", r"maximum \1"),
        (r"always (\w+)", r"never \1"),
        (r"enable (\w+)", r"disable \1"),
    ]

    @property
    def fault_type(self) -> FaultType:
        return FaultType.CONTRADICTION

    def inject(self, task: Task) -> InjectedTask:
        lines = task.input_text.split("\n")
        if len(lines) < 2:
            lines = [task.input_text, ""]

        severity = self._severity_to_float()
        num_contradictions = max(1, int(len(lines) * severity * 0.3))

        for _ in range(num_contradictions):
            target_idx = random.randint(0, len(lines) - 1)
            line = lines[target_idx]

            for pattern, replacement in self.CONTRADICTION_PATTERNS:
                if re.search(pattern, line, re.IGNORECASE):
                    contradicted = re.sub(pattern, replacement, line, count=1, flags=re.IGNORECASE)
                    insert_idx = random.randint(0, len(lines))
                    lines.insert(insert_idx, contradicted)
                    break

        corrupted = "\n".join(lines)

        return InjectedTask(
            original_task=task,
            fault_type=self.fault_type,
            severity=self.severity,
            corrupted_input=corrupted,
            description=f"Injected {num_contradictions} contradictory requirement(s)",
        )
