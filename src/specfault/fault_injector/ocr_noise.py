"""OCR noise fault injector."""

from __future__ import annotations

import random
import string

from specfault.fault_injector import FaultInjector
from specfault.models import FaultType, InjectedTask, Severity, Task


class OCRNoiseInjector(FaultInjector):
    """Simulates OCR errors by introducing character-level noise."""

    COMMON_OCR_SUBSTITUTIONS = {
        "0": "O",
        "O": "0",
        "1": "l",
        "l": "1",
        "5": "S",
        "S": "5",
        "rn": "m",
        "m": "rn",
        "cl": "d",
        "fi": "fl",
    }

    @property
    def fault_type(self) -> FaultType:
        return FaultType.OCR_NOISE

    def inject(self, task: Task) -> InjectedTask:
        severity = self._severity_to_float()
        text = task.input_text
        chars = list(text)
        num_changes = max(1, int(len(chars) * severity))

        for _ in range(num_changes):
            idx = random.randint(0, len(chars) - 1)
            char = chars[idx]

            if char in self.COMMON_OCR_SUBSTITUTIONS:
                chars[idx] = self.COMMON_OCR_SUBSTITUTIONS[char]
            elif random.random() < 0.3:
                chars[idx] = random.choice(string.ascii_letters + string.digits)
            elif random.random() < 0.5:
                if idx < len(chars):
                    chars.pop(idx)
            else:
                chars.insert(idx, random.choice(string.ascii_letters))

        corrupted = "".join(chars)

        return InjectedTask(
            original_task=task,
            fault_type=self.fault_type,
            severity=self.severity,
            corrupted_input=corrupted,
            description=f"Injected OCR noise at {severity*100:.0f}% severity ({num_changes} changes)",
        )
