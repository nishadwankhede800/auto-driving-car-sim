from simulation.models import *
from simulation.engine import SimulationEngine

def test_collision():
    field = Field(10, 10)

    car_a = Car("A", Position(1, 2), Direction.N, "FFRFFFFRRL")
    car_b = Car("B", Position(7, 8), Direction.W, "FFLFFFFFFF")

    engine = SimulationEngine(field, [car_a, car_b])
    _, collisions = engine.run()

    assert len(collisions) > 0
    assert collisions[0]["position"] == (5, 4)