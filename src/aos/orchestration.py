"""Minimal sequential workflow orchestration."""

from __future__ import annotations

from collections.abc import Callable, Iterable
from dataclasses import dataclass


@dataclass(slots=True)
class StepResult:
    name: str
    output: object


@dataclass(slots=True)
class WorkflowResult:
    steps: list[StepResult]


def run_pipeline(steps: Iterable[tuple[str, Callable[[object], object]]], initial: object) -> WorkflowResult:
    """Run named steps in order; exceptions propagate and stop the workflow."""
    value = initial
    results: list[StepResult] = []
    for name, operation in steps:
        if not name.strip():
            raise ValueError("Workflow step names must not be empty")
        value = operation(value)
        results.append(StepResult(name=name, output=value))
    return WorkflowResult(steps=results)
