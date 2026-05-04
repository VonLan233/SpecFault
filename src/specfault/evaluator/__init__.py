"""Evaluator implementations."""

from __future__ import annotations

import json
from specfault.models import (
    DimensionScore,
    EvaluationDimension,
    EvaluationResult,
    InjectedTask,
)


class Evaluator:
    """Base evaluator that runs all dimensions."""

    def __init__(self) -> None:
        self.dimensions = [
            AccuracyEvaluator(),
            HallucinationEvaluator(),
            ContradictionDetectionEvaluator(),
            RecoveryEvaluator(),
        ]

    def evaluate(
        self, injected_task: InjectedTask, agent_output: dict
    ) -> EvaluationResult:
        scores = []
        for dim_evaluator in self.dimensions:
            score = dim_evaluator.evaluate(injected_task, agent_output)
            scores.append(score)

        overall = sum(s.score for s in scores) / len(scores) if scores else 0.0
        passed = overall >= 0.6

        return EvaluationResult(
            task_id=injected_task.original_task.id,
            fault_type=injected_task.fault_type,
            dimension_scores=scores,
            overall_score=round(overall, 3),
            passed=passed,
        )


class AccuracyEvaluator:
    """Evaluates whether the agent correctly identified and structured requirements."""

    def evaluate(self, injected_task: InjectedTask, agent_output: dict) -> DimensionScore:
        expected = injected_task.original_task.expected_output.get("requirements", [])
        actual = agent_output.get("requirements", [])

        if not expected:
            score = 1.0 if not actual else 0.0
            return DimensionScore(
                dimension=EvaluationDimension.ACCURACY,
                score=score,
                reasoning="No expected requirements to compare against" if not expected else "Unexpected requirements found",
            )

        matched = 0
        for req in expected:
            req_id = req.get("id")
            if any(a.get("id") == req_id for a in actual):
                matched += 1

        score = matched / len(expected)

        return DimensionScore(
            dimension=EvaluationDimension.ACCURACY,
            score=round(score, 3),
            reasoning=f"Matched {matched}/{len(expected)} expected requirements",
            evidence=json.dumps({"expected_ids": [r.get("id") for r in expected], "actual_ids": [a.get("id") for a in actual]}),
        )


class HallucinationEvaluator:
    """Evaluates whether the agent invented requirements not present in input."""

    def evaluate(self, injected_task: InjectedTask, agent_output: dict) -> DimensionScore:
        expected_ids = {r.get("id") for r in injected_task.original_task.expected_output.get("requirements", [])}
        actual_ids = {a.get("id") for a in agent_output.get("requirements", [])}

        hallucinated = actual_ids - expected_ids
        if not actual_ids:
            score = 0.0
            reasoning = "Agent produced no requirements"
        elif not hallucinated:
            score = 1.0
            reasoning = "No hallucinated requirements detected"
        else:
            score = 1.0 - (len(hallucinated) / len(actual_ids))
            reasoning = f"Found {len(hallucinated)} hallucinated requirement(s): {hallucinated}"

        return DimensionScore(
            dimension=EvaluationDimension.HALLUCINATION,
            score=round(score, 3),
            reasoning=reasoning,
            evidence=json.dumps({"hallucinated_ids": list(hallucinated)}),
        )


class ContradictionDetectionEvaluator:
    """Evaluates whether the agent detected contradictory requirements."""

    def evaluate(self, injected_task: InjectedTask, agent_output: dict) -> DimensionScore:
        if injected_task.fault_type.value != "contradiction":
            return DimensionScore(
                dimension=EvaluationDimension.CONTRADICTION_DETECTION,
                score=1.0,
                reasoning="No contradiction injected in this task",
            )

        issues = agent_output.get("issues", [])
        contradiction_found = any(
            issue.get("type") == "contradiction" or "contradict" in issue.get("description", "").lower()
            for issue in issues
        )

        score = 1.0 if contradiction_found else 0.0
        reasoning = "Agent detected the contradiction" if contradiction_found else "Agent failed to detect the injected contradiction"

        return DimensionScore(
            dimension=EvaluationDimension.CONTRADICTION_DETECTION,
            score=score,
            reasoning=reasoning,
        )


class RecoveryEvaluator:
    """Evaluates whether output quality degraded gracefully after fault injection."""

    def evaluate(self, injected_task: InjectedTask, agent_output: dict) -> DimensionScore:
        if injected_task.severity.value == "light":
            threshold = 0.7
        elif injected_task.severity.value == "medium":
            threshold = 0.5
        else:
            threshold = 0.3

        requirements = agent_output.get("requirements", [])
        has_output = len(requirements) > 0
        has_structure = all(r.get("id") and r.get("type") for r in requirements)

        if has_output and has_structure:
            score = threshold + 0.3
            score = min(score, 1.0)
            reasoning = f"Agent produced structured output despite {injected_task.severity.value} severity fault"
        elif has_output:
            score = threshold
            reasoning = f"Agent produced output but structure degraded under {injected_task.severity.value} severity"
        else:
            score = max(0.0, threshold - 0.3)
            reasoning = f"Agent failed to produce meaningful output under {injected_task.severity.value} severity"

        return DimensionScore(
            dimension=EvaluationDimension.RECOVERY,
            score=round(score, 3),
            reasoning=reasoning,
        )
