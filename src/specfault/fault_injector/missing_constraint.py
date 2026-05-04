"""Missing constraint fault injector."""

from __future__ import annotations

import random
import re

from specfault.fault_injector import FaultInjector
from specfault.models import FaultType, InjectedTask, Severity, Task


class MissingConstraintInjector(FaultInjector):
    """Removes critical constraint sentences from the input."""

    CONSTRAINT_PATTERNS = [
        r"must not exceed \d+",
        r"maximum of \d+",
        r"minimum of \d+",
        r"within \d+ (seconds|minutes|hours|days)",
        r"at least \d+",
        r"no more than \d+",
        r"requires? (admin|authentication|authorization)",
        r"only (admin|user|manager) can",
        r"must be (encrypted|hashed|validated)",
    ]

    @property
    def fault_type(self) -> FaultType:
        return FaultType.MISSING_CONSTRAINT

    def inject(self, task: Task) -> InjectedTask:
        lines = task.input_text.split("\n")
        severity = self._severity_to_float()

        constraint_lines = []
        for i, line in enumerate(lines):
            for pattern in self.CONSTRAINT_PATTERNS:
                if re.search(pattern, line, re.IGNORECASE):
                    constraint_lines.append(i)
                    break

        num_to_remove = max(1, int(len(constraint_lines) * severity))
        to_remove = random.sample(constraint_lines, min(num_to_remove, len(constraint_lines)))

        kept_lines = [line for i, line in enumerate(lines) if i not in to_remove]
        corrupted = "\n".join(kept_lines)

        return InjectedTask(
            original_task=task,
            fault_type=self.fault_type,
            severity=self.severity,
            corrupted_input=corrupted,
            description=f"Removed {len(to_remove)} constraint(s) from input",
        )
