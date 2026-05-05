# src/simulation/models.py
from enum import Enum

class Direction(Enum):
    N = "N"
    S = "S"
    E = "E"
    W = "W"

class Position:
    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

    def __repr__(self):
        return f"({self.x},{self.y})"

class Car:
    def __init__(self, name: str, position: Position, direction: Direction, commands: str):
        self.name = name
        self.position = position
        self.direction = direction
        self.commands = commands
        self.command_index = 0
        self.stopped = False

    def next_command(self):
        if self.command_index < len(self.commands):
            cmd = self.commands[self.command_index]
            self.command_index += 1
            return cmd
        return None

class Field:
    def __init__(self, width: int, height: int):
        self.width = width
        self.height = height

    def is_within_bounds(self, position: Position):
        return 0 <= position.x < self.width and 0 <= position.y < self.height