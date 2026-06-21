# libsim

A composable, deterministic simulator for distributed systems and swarms.

## Status

**Design phase.** See `SPEC.md` for the architecture and `evals/eval_sim.py` for
the behavioral contract. The evals currently fail because the implementation is
not yet written — this is intentional per the evals-first charter.

## Quickstart (when implemented)

```python
from src.core import World, Agent, Stepper
from src.channels import InMemoryChannel
from src.protocols import MajorityConsensus

world = World(bounds=(100, 100))
for i in range(5):
    world.add(Agent(id=f"a{i}", protocol=MajorityConsensus()))
trace = Stepper(world, channel=InMemoryChannel(), seed=42).run(ticks=100)
```

## Running the spec/evals

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
make eval   # expected to fail until implementation lands
```
