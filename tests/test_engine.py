# tests/test_engine.py
import pytest
from simulation.models import Car, Field, Position, Direction
from simulation.engine import SimulationEngine

def test_single_car_movement():
    field = Field(5, 5)
    car = Car("A", Position(1, 1), Direction.N, "FRFLF")
    engine = SimulationEngine(field, [car])
    cars, collisions = engine.run()

    assert collisions == []
    # The final position and direction after executing F-R-F-L-F
    assert cars[0].position == Position(2, 3)
    assert cars[0].direction == Direction.N

def test_car_boundary():
    field = Field(3, 3)
    car = Car("A", Position(0,0), Direction.S, "F")
    engine = SimulationEngine(field, [car])
    cars, _ = engine.run()
    # Should not move outside the boundary
    assert cars[0].position == Position(0,0)