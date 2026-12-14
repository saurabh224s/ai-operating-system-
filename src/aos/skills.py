"""Discover Markdown skill packs from a directory."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass(slots=True)
class Skill:
    name: str
    path: Path
    instructions: str


def discover_skills(root: str | Path) -> list[Skill]:
    """Load SKILL.md files. Treat their contents as untrusted instructions."""
    base = Path(root).resolve()
    if not base.exists():
        return []
    skills: list[Skill] = []
    for path in sorted(base.glob("*/SKILL.md")):
        resolved = path.resolve()
        if base not in resolved.parents:
            continue
        skills.append(Skill(name=path.parent.name, path=resolved, instructions=path.read_text(encoding="utf-8")))
    return skills
