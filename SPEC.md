# libsim — Specification

A composable, deterministic, replayable simulator for distributed systems and
swarms. Model-agnostic (no LLM in core) and deployment-agnostic (process, Docker,
or tiny web viewer).

## Purpose

Turn the Salvage-catalog swarm/kinematic simulator seed into a reusable library:
- Simulate consensus, navigation fusion, sensor fusion, and message-passing.
- Reproduce the exact same trace given the same seed and inputs.
- Swap communication models, agent protocols, and worlds without changing core.
- Visualize live or recorded runs in a browser.

## Core abstractions

```text
World      → holds agents, obstacles, time, and global state.
Agent      → has id, state (pose, memory, sensors), protocol, and mailbox.
Protocol   → pure function: (agent, inbox, world_snapshot) → (actions, outbox).
Channel    → models communication: latency, jitter, drop, partition, range.
Clock      → discrete-event simulation time; deterministic stepping.
Recorder   → append-only log of every state change; enables replay.
Visualizer → optional Starlette/Leaflet viewer over a recorded or live run.
```

## Determinism contract

`run(world, protocol, channel, seed) -> trace` must be byte-for-byte reproducible.
All randomness comes from a seeded `random.Random` instance passed down.
No agent or protocol may read wall-clock time directly.

## Eval contract

`evals/eval_sim.py` defines the behavioral spec before code is written:

1. **Consensus under partition** — 5 agents with a simple majority protocol must
   converge to one value once the partition heals.
2. **Deterministic replay** — two runs with the same seed produce identical traces.
3. **GNSS-denied fusion** — agents with noisy local odometry and inter-agent range
   measurements reduce position uncertainty over time.
4. **Communication failure survivability** — a swarm with 30% message loss still
   maintains flock cohesion within a bound.

## Suggested first implementation order

1. `World`, `Agent`, `Clock` dataclasses.
2. `InMemoryChannel` (immediate, reliable) and `LatencyDropChannel`.
3. `Stepper` that advances the world one tick.
4. `Recorder` / `JsonlRecorder`.
5. Deterministic consensus protocol example.
6. Starlette viewer that serves a recorded trace as GeoJSON.

## Out of scope for v0.1

- Real-time physics integration (use simple kinematics).
- GPU acceleration.
- Cloud execution or persistence.
