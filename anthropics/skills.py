"""A minimal skill registry to mimic anthropics.skills usage in demos.

This module intentionally stays lightweight so it can run in offline
training environments while mirroring how a skill system might be wired
in a real application.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Callable, Dict, Iterable, List


@dataclass
class Skill:
    """Represents a callable capability that can be exposed to an AI model."""

    name: str
    description: str
    handler: Callable[..., Any]

    def invoke(self, **kwargs: Any) -> Any:
        """Execute the skill with keyword arguments."""
        return self.handler(**kwargs)


class SkillRegistry:
    """A small registry for collecting and executing skills.

    It is deliberately simple but demonstrates the patterns you would use
    with ``anthropics.skills`` when hooking up real tools or APIs.
    """

    def __init__(self) -> None:
        self._skills: Dict[str, Skill] = {}

    def register(self, name: str, description: str) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
        """Decorator for registering a function as a named skill."""

        def decorator(func: Callable[..., Any]) -> Callable[..., Any]:
            self._skills[name] = Skill(name=name, description=description, handler=func)
            return func

        return decorator

    def names(self) -> List[str]:
        """Return the list of registered skill names."""
        return sorted(self._skills.keys())

    def get(self, name: str) -> Skill:
        """Fetch a single skill by name, raising ``KeyError`` if missing."""
        try:
            return self._skills[name]
        except KeyError as exc:  # pragma: no cover - defensive
            raise KeyError(f"Skill '{name}' is not registered") from exc

    def describe(self) -> Iterable[str]:
        """Yield human-readable lines describing the available skills."""
        for name in self.names():
            skill = self._skills[name]
            yield f"- {skill.name}: {skill.description}"

    def invoke(self, skill_name: str, **kwargs: Any) -> Any:
        """Execute a skill by name with the provided kwargs."""
        skill = self.get(skill_name)
        return skill.invoke(**kwargs)


__all__ = ["Skill", "SkillRegistry"]
