# AGENTS.md — libsim

## What this is
`libsim` — a composable, deterministic distributed-systems / swarm simulator.
No LLM, no cloud, no hidden global state.

## Operating principles
1. **Composable** — `World`, `Agent`, `Protocol`, `Channel`, `Clock`, `Recorder`, `Visualizer` are each usable in isolation.
2. **Model-agnostic** — no LLM or provider lock-in.
3. **Deployment-agnostic** — runs as `python -m src` or in Docker; the web viewer is an optional extra.
4. **Evals are the spec** — `evals/eval_sim.py` defines correct behavior before implementation.
5. **Determinism first** — every run with the same seed must produce the same trace.
6. **Surgical diffs** — one concern per PR.

## Layout
- `src/core.py` — simulator engine.
- `src/protocols/` — example algorithms (consensus, flocking, fusion).
- `src/channels/` — communication models.
- `src/web.py` — optional Starlette/Leaflet viewer.
- `evals/` — behavioral golden specs.
- `tests/` — unit tests for pure functions.

## Boundaries
- No outward network calls in core.
- Secrets via env only; `.env.example` lists optional viewer config.
