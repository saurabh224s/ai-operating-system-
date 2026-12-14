"""Explicit tool registry with small, dependency-free input validation."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from typing import Any


@dataclass(slots=True)
class Tool:
    name: str
    description: str
    handler: Callable[..., Any]
    required: tuple[str, ...] = ()


class ToolRegistry:
    def __init__(self) -> None:
        self._tools: dict[str, Tool] = {}

    def register(self, tool: Tool) -> None:
        if not tool.name or not tool.name.replace("_", "").isalnum():
            raise ValueError("Tool name must contain only letters, digits, and underscores")
        if tool.name in self._tools:
            raise ValueError(f"Tool already registered: {tool.name}")
        self._tools[tool.name] = tool

    def names(self) -> list[str]:
        return sorted(self._tools)

    def call(self, name: str, arguments: dict[str, Any], *, allowed: set[str]) -> Any:
        if name not in allowed:
            raise PermissionError(f"Tool is not allow-listed: {name}")
        tool = self._tools.get(name)
        if tool is None:
            raise KeyError(f"Unknown tool: {name}")
        if not isinstance(arguments, dict):
            raise TypeError("Tool arguments must be a dictionary")
        missing = set(tool.required) - arguments.keys()
        if missing:
            raise ValueError(f"Missing required arguments: {', '.join(sorted(missing))}")
        return tool.handler(**arguments)
