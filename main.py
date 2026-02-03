from data.world_state import WorldState
from simulation.simulator import Simulator
from counterfactual.scenario_builder import build
from evaluation.plausibility import plausibility
from narratives.historian import narrate

world = WorldState(1939)
sim = Simulator()

events = []

for year in range(1939, 1946):
    sim.step(world)
    events.append(type("E", (), {
        "description": f"Year {year}: tension={world.global_tension:.2f}"
    }))

alt = build({"tension": 0.9}, {"tension": 0.5})
score = plausibility(abs(0.9 - 0.5), 1.0)

print(narrate(events))
print("Plausibility:", score)