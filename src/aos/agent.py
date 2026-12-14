"""Provider-neutral agent facade and deterministic offline runner."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Protocol

from aos.memory import MemoryStore
from aos.tools import ToolRegistry


@dataclass(slots=True)
class AgentResult:
    output: str
    agent: str
    input_text: str
    memories_used: list[str] = field(default_factory=list)


class Runner(Protocol):
    """Adapter contract implemented by model-provider integrations."""

    def generate(self, prompt: str) -> str: ...


class LocalRunner:
    """Offline runner for smoke tests and development; not an LLM."""

    def generate(self, prompt: str) -> str:
        return f"Local runner received: {prompt.strip()}"


class Agent:
    """Small agent facade; capabilities are supplied explicitly."""

    def __init__(
        self,
        name: str,
        runner: Runner,
        tools: ToolRegistry | None = None,
        memory: MemoryStore | None = None,
    ) -> None:
        if not name.strip():
            raise ValueError("Agent name must not be empty")
        self.name = name
        self.runner = runner
        self.tools = tools or ToolRegistry()
        self.memory = memory

    def run(self, task: str) -> AgentResult:
        if not task.strip():
            raise ValueError("Task must not be empty")
        recalled: list[str] = []
        if self.memory is not None:
            recalled = [record.content for record in self.memory.search(task, limit=5)]
        context = "\n".join(f"- {item}" for item in recalled)
        prompt = f"Agent: {self.name}\nRelevant memory:\n{context}\nTask: {task}".strip()
        output = self.runner.generate(prompt)
        return AgentResult(output=output, agent=self.name, input_text=task, memories_used=recalled)
