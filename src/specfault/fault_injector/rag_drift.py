"""RAG drift fault injector."""

from __future__ import annotations

import random

from specfault.fault_injector import FaultInjector
from specfault.models import FaultType, InjectedTask, Severity, Task


class RAGDriftInjector(FaultInjector):
    """Simulates RAG retrieval degradation by injecting irrelevant or outdated context."""

    IRRELEVANT_SNIPPETS = [
        "Note: This requirement was deprecated in version 2.1 and is no longer applicable.",
        "Related: The legacy system used XML-RPC for communication, but this has been replaced.",
        "Context: This feature was originally designed for the mobile app but was moved to web.",
        "Historical: In 2019, we used MongoDB for this data. We now use PostgreSQL.",
        "Outdated: The maximum file size was 10MB in the old system. Current limit is 100MB.",
        "Deprecated: This authentication method uses MD5 hashing. Use bcrypt instead.",
        "Legacy: The old API endpoint was /v1/users. The new endpoint is /v2/users.",
        "Obsolete: This feature required Flash Player. Modern browsers no longer support Flash.",
        "Changed: Previously, all users had admin access by default. Now RBAC is enforced.",
        "Moved: This functionality was originally in the billing module. It is now in auth.",
    ]

    @property
    def fault_type(self) -> FaultType:
        return FaultType.RAG_DRIFT

    def inject(self, task: Task) -> InjectedTask:
        lines = task.input_text.split("\n")
        severity = self._severity_to_float()
        num_snippets = max(1, int(len(lines) * severity * 0.2))

        for _ in range(num_snippets):
            snippet = random.choice(self.IRRELEVANT_SNIPPETS)
            insert_idx = random.randint(0, len(lines))
            lines.insert(insert_idx, snippet)

        corrupted = "\n".join(lines)

        return InjectedTask(
            original_task=task,
            fault_type=self.fault_type,
            severity=self.severity,
            corrupted_input=corrupted,
            description=f"Injected {num_snippets} irrelevant/outdated RAG snippet(s)",
        )
