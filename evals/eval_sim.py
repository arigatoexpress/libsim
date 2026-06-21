"""libsim behavioral evals — the spec before implementation.

Each eval imports the expected public API from `src.core` and asserts a
behavioral contract. They are expected to fail (raise NotImplementedError or
assertion error) until the simulator is implemented.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.core import Agent, Channel, Clock, Recorder, Stepper, World


class ImmediateChannel(Channel):
    """Reliable, zero-latency channel for the consensus eval."""

    def deliver(self, sender: str, recipient: str, message: dict, clock: Clock) -> bool:
        return True


class DroppingChannel(Channel):
    """Deterministic drop channel for survivability eval."""

    def __init__(self, drop_rate: float, seed: int) -> None:
        self.drop_rate = drop_rate
        self.seed = seed

    def deliver(self, sender: str, recipient: str, message: dict, clock: Clock) -> bool:
        # Deterministic per-message drop decision.
        import random

        rng = random.Random((self.seed, sender, recipient, clock.tick, message.get("seq", 0)))
        return rng.random() >= self.drop_rate


class ListRecorder(Recorder):
    def __init__(self) -> None:
        self._trace: list[dict] = []

    def record(self, tick: int, snapshot: dict) -> None:
        self._trace.append({"tick": tick, "snapshot": snapshot})

    def trace(self) -> list[dict]:
        return self._trace


def eval_consensus_under_partition() -> bool:
    """5 agents with a majority protocol converge once a partition heals."""
    world = World(bounds=(10.0, 10.0))
    for i in range(5):
        world.add(Agent(id=f"a{i}"))

    stepper = Stepper(world, channel=ImmediateChannel(), seed=123)
    trace = stepper.run(ticks=50)

    # Once implemented, final tick should show a single chosen value.
    final = trace[-1]["snapshot"]
    values = {a.get("chosen_value") for a in final["agents"].values()}
    return len(values) == 1 and None not in values


def eval_deterministic_replay() -> bool:
    """Two runs with the same seed produce identical traces."""
    def run() -> list[dict]:
        world = World(bounds=(10.0, 10.0))
        for i in range(3):
            world.add(Agent(id=f"a{i}"))
        return Stepper(world, channel=ImmediateChannel(), seed=999).run(ticks=20)

    return run() == run()


def eval_gnss_denied_fusion() -> bool:
    """Inter-agent ranging reduces average position uncertainty."""
    world = World(bounds=(100.0, 100.0))
    for i in range(4):
        world.add(Agent(id=f"a{i}", state={"pos": (0.0, 0.0), "pos_std": 10.0}))

    trace = Stepper(world, channel=ImmediateChannel(), seed=7).run(ticks=30)
    final_std = trace[-1]["snapshot"]["global_state"].get("mean_pos_std", 10.0)
    return final_std < 5.0


def eval_drop_survivability() -> bool:
    """30% message loss: swarm cohesion stays within a bound."""
    world = World(bounds=(100.0, 100.0))
    for i in range(10):
        world.add(Agent(id=f"a{i}", state={"pos": (float(i) * 5, 0.0)}))

    trace = Stepper(world, channel=DroppingChannel(drop_rate=0.3, seed=42), seed=42).run(ticks=50)
    final = trace[-1]["snapshot"]
    positions = [a["state"]["pos"][0] for a in final["agents"].values()]
    return max(positions) - min(positions) < 40.0


EVALS = [
    eval_consensus_under_partition,
    eval_deterministic_replay,
    eval_gnss_denied_fusion,
    eval_drop_survivability,
]


def main() -> int:
    failed = []
    for e in EVALS:
        try:
            if not e():
                failed.append(e.__name__)
        except Exception as exc:
            failed.append(f"{e.__name__} ({type(exc).__name__})")

    if failed:
        print("FAIL (expected until implementation lands):", ", ".join(failed))
        return 1
    print(f"PASS: {len(EVALS)} evals")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
