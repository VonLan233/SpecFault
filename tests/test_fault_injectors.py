import pytest
from specfault.fault_injector.ocr_noise import OCRNoiseInjector
from specfault.fault_injector.contradiction import ContradictionInjector
from specfault.fault_injector.missing_constraint import MissingConstraintInjector
from specfault.models import Task, Severity


def test_ocr_noise_injection():
    task = Task(id="t1", name="test", category="test", input_text="Hello World 123", expected_output={})
    injector = OCRNoiseInjector(severity="medium", seed=42)
    injected = injector.inject(task)

    assert injected.corrupted_input != task.input_text
    assert injected.fault_type.value == "ocr_noise"
    assert injected.severity.value == "medium"


def test_contradiction_injection():
    task = Task(
        id="t2",
        name="test",
        category="test",
        input_text="The system must be fast.\nThe system must be scalable.",
        expected_output={},
    )
    injector = ContradictionInjector(severity="medium", seed=42)
    injected = injector.inject(task)

    assert len(injected.corrupted_input.split("\n")) > len(task.input_text.split("\n"))
    assert injected.fault_type.value == "contradiction"


def test_missing_constraint_injection():
    task = Task(
        id="t3",
        name="test",
        category="test",
        input_text="Users must authenticate.\nMaximum file size is 100MB.\nData must be encrypted.",
        expected_output={},
    )
    injector = MissingConstraintInjector(severity="medium", seed=42)
    injected = injector.inject(task)

    assert len(injected.corrupted_input.split("\n")) < len(task.input_text.split("\n"))
    assert injected.fault_type.value == "missing_constraint"
