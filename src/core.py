"""libsim core — simulator engine (stubs for the evals-first design phase)."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class Clock:
    """Discrete-event simulation clock."""

    tick: int = 0

    def advance(self, ticks: int = 1) -> None:
        raise NotImplementedError


@dataclass
class Agent:
    """An agent with state, sensors, a mailbox, and a protocol."""

    id: str
    state: dict[str, Any] = field(default_factory=dict)
    mailbox: list[dict] = field(default_factory=list)
    protocol: Any = None


@dataclass
class World:
    """Container for agents, obstacles, and global state."""

    bounds: tuple[float, float] = (100.0, 100.0)
    agents: dict[str, Agent] = field(default_factory=dict)
    global_state: dict[str, Any] = field(default_factory=dict)

    def add(self, agent: Agent) -> None:
        raise NotImplementedError


class Channel:
    """Base communication model."""

    def deliver(self, sender: str, recipient: str, message: dict, clock: Clock) -> bool:
        raise NotImplementedError


class Recorder:
    """Append-only trace recorder."""

    def record(self, tick: int, snapshot: dict) -> None:
        raise NotImplementedError

    def trace(self) -> list[dict]:
        raise NotImplementedError


class Stepper:
    """Advances a world deterministically."""

    def __init__(
        self,
        world: World,
        channel: Channel,
        recorder: Recorder | None = None,
        seed: int = 42,
    ) -> None:
        raise NotImplementedError

    def run(self, ticks: int) -> list[dict]:
        raise NotImplementedError


def replay(world: World, trace: list[dict]) -> list[dict]:
    """Replay a trace and return the new trace for comparison."""
    raise NotImplementedError
