"""Trace collection and storage."""

from __future__ import annotations

import json
import uuid
from datetime import datetime
from pathlib import Path
from typing import Any

from specfault.models import AgentStep, EvaluationResult, Trace


class TraceStore:
    """Stores and retrieves execution traces."""

    def __init__(self, storage_dir: Path | None = None) -> None:
        self.storage_dir = storage_dir or Path("results/traces")
        self.storage_dir.mkdir(parents=True, exist_ok=True)
        self._traces: list[Trace] = []

    def save(self, trace: Trace) -> None:
        self._traces.append(trace)
        filepath = self.storage_dir / f"{trace.trace_id}.json"
        with open(filepath, "w") as f:
            f.write(trace.model_dump_json(indent=2))

    def load(self, trace_id: str) -> Trace | None:
        filepath = self.storage_dir / f"{trace_id}.json"
        if not filepath.exists():
            return None
        with open(filepath) as f:
            return Trace.model_validate_json(f.read())

    def load_all(self) -> list[Trace]:
        traces = []
        for filepath in self.storage_dir.glob("*.json"):
            with open(filepath) as f:
                traces.append(Trace.model_validate_json(f.read()))
        return traces

    def clear(self) -> None:
        self._traces.clear()
        for filepath in self.storage_dir.glob("*.json"):
            filepath.unlink()


class Tracer:
    """Collects execution steps during agent runs."""

    def __init__(self, task_id: str, fault_type: str, severity: str) -> None:
        self.trace_id = str(uuid.uuid4())[:12]
        self.task_id = task_id
        self.fault_type = fault_type
        self.severity = severity
        self.steps: list[AgentStep] = []
        self.agent_output: dict[str, Any] = {}
        self.evaluation: EvaluationResult | None = None
        self.start_time = datetime.utcnow()

    def add_step(self, node_name: str, input_data: dict, output_data: dict) -> None:
        step = AgentStep(
            step_number=len(self.steps) + 1,
            node_name=node_name,
            input_data=input_data,
            output_data=output_data,
        )
        self.steps.append(step)

    def set_output(self, output: dict[str, Any]) -> None:
        self.agent_output = output

    def set_evaluation(self, evaluation: EvaluationResult) -> None:
        self.evaluation = evaluation

    def to_trace(self) -> Trace:
        return Trace(
            trace_id=self.trace_id,
            task_id=self.task_id,
            fault_type=self.fault_type,
            severity=self.severity,
            agent_output=self.agent_output,
            steps=self.steps,
            evaluation=self.evaluation,
            timestamp=self.start_time,
        )
