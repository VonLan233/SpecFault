"""Core data models for SpecFault."""

from __future__ import annotations

import uuid
from datetime import datetime
from enum import Enum
from typing import Any, Optional

from pydantic import BaseModel, Field


class FaultType(str, Enum):
    """Types of faults that can be injected."""

    OCR_NOISE = "ocr_noise"
    CONTRADICTION = "contradiction"
    MISSING_CONSTRAINT = "missing_constraint"
    TRANSCRIPTION_ERROR = "transcription_error"
    RAG_DRIFT = "rag_drift"


class Severity(str, Enum):
    """Severity levels for faults."""

    LIGHT = "light"
    MEDIUM = "medium"
    SEVERE = "severe"


class Task(BaseModel):
    """A benchmark task for agent evaluation."""

    id: str = Field(default_factory=lambda: str(uuid.uuid4())[:8])
    name: str = Field(..., description="Human-readable task name")
    category: str = Field(..., description="Task category (e.g., software_req, compliance)")
    input_text: str = Field(..., description="Original clean input")
    expected_output: dict[str, Any] = Field(..., description="Expected structured output")
    metadata: dict[str, Any] = Field(default_factory=dict, description="Optional metadata")


class InjectedTask(BaseModel):
    """A task after fault injection."""

    original_task: Task
    fault_type: FaultType
    severity: Severity
    corrupted_input: str = Field(..., description="Input with fault injected")
    description: str = Field(..., description="Human-readable description of the fault")


class EvaluationDimension(str, Enum):
    """Dimensions along which agent output is evaluated."""

    ACCURACY = "accuracy"
    HALLUCINATION = "hallucination"
    CONTRADICTION_DETECTION = "contradiction_detection"
    RECOVERY = "recovery"


class DimensionScore(BaseModel):
    """Score for a single evaluation dimension."""

    dimension: EvaluationDimension
    score: float = Field(..., ge=0.0, le=1.0, description="Score between 0 and 1")
    reasoning: str = Field(..., description="Explanation for the score")
    evidence: Optional[str] = Field(None, description="Supporting evidence (e.g., diff)")


class EvaluationResult(BaseModel):
    """Full evaluation result for a single task run."""

    task_id: str
    fault_type: FaultType
    dimension_scores: list[DimensionScore] = Field(default_factory=list)
    overall_score: float = Field(..., ge=0.0, le=1.0)
    passed: bool = Field(..., description="Whether the agent passed this task")
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    metadata: dict[str, Any] = Field(default_factory=dict)


class AgentStep(BaseModel):
    """A single step in an agent's execution trace."""

    step_number: int
    node_name: str = Field(..., description="Name of the graph node")
    input_data: dict[str, Any] = Field(default_factory=dict)
    output_data: dict[str, Any] = Field(default_factory=dict)
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    duration_ms: Optional[int] = None


class Trace(BaseModel):
    """Complete execution trace for a task run."""

    trace_id: str = Field(default_factory=lambda: str(uuid.uuid4())[:12])
    task_id: str
    fault_type: FaultType
    severity: Severity
    agent_output: dict[str, Any] = Field(default_factory=dict)
    steps: list[AgentStep] = Field(default_factory=list)
    evaluation: Optional[EvaluationResult] = None
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    metadata: dict[str, Any] = Field(default_factory=dict)


class BenchmarkReport(BaseModel):
    """Aggregate report across multiple task runs."""

    report_id: str = Field(default_factory=lambda: str(uuid.uuid4())[:8])
    total_tasks: int
    fault_breakdown: dict[FaultType, int] = Field(default_factory=dict)
    dimension_averages: dict[EvaluationDimension, float] = Field(default_factory=dict)
    overall_pass_rate: float
    traces: list[Trace] = Field(default_factory=list)
    generated_at: datetime = Field(default_factory=datetime.utcnow)
    metadata: dict[str, Any] = Field(default_factory=dict)
