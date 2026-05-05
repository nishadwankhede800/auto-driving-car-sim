# tests/test_models.py
import pytest
from simulation.models import Car, Field, Position, Direction

def test_field_bounds():
    field = Field(10, 10)
    assert field.is_within_bounds(Position(0, 0))
    assert field.is_within_bounds(Position(9, 9))
    assert not field.is_within_bounds(Position(10, 10))
    assert not field.is_within_bounds(Position(-1, 0))

def test_car_next_command():
    car = Car("A", Position(0,0), Direction.N, "LFR")
    assert car.next_command() == "L"
    assert car.next_command() == "F"
    assert car.next_command() == "R"
    assert car.next_command() is None

def test_car_stop_flag():
    car = Car("A", Position(0,0), Direction.N, "")
    assert not car.stopped
    car.stopped = True
    assert car.stopped