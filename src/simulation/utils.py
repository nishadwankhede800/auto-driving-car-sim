# src/simulation/utils.py
from simulation.models import Direction, Position, Field
from simulation.exceptions import InvalidCommandError, InvalidPositionError

VALID_COMMANDS = {"L", "R", "F"}

def validate_direction(d):
    if d not in Direction.__members__:
        raise ValueError(f"Invalid direction '{d}', must be one of {list(Direction.__members__.keys())}")

def validate_commands(commands):
    for c in commands:
        if c not in VALID_COMMANDS:
            raise InvalidCommandError(f"Invalid command '{c}', must be one of {VALID_COMMANDS}")

def validate_position(position: Position, field: Field):
    if not field.is_within_bounds(position):
        raise InvalidPositionError(f"Position {position} is out of field bounds ({field.width}x{field.height})")