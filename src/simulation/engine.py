# src/simulation/engine.py
from simulation.models import Car, Field, Position, Direction

class SimulationEngine:
    def __init__(self, field: Field, cars: list[Car]):
        self.field = field
        self.cars = cars

    def calculate_new_position(self, car: Car, cmd: str):
        x, y = car.position.x, car.position.y
        direction = car.direction

        if cmd == "L":
            direction = self.turn_left(direction)
        elif cmd == "R":
            direction = self.turn_right(direction)
        elif cmd == "F":
            if direction == Direction.N:
                y += 1
            elif direction == Direction.S:
                y -= 1
            elif direction == Direction.E:
                x += 1
            elif direction == Direction.W:
                x -= 1
        return Position(x, y), direction

    def turn_left(self, direction: Direction):
        mapping = {Direction.N: Direction.W, Direction.W: Direction.S,
                   Direction.S: Direction.E, Direction.E: Direction.N}
        return mapping[direction]

    def turn_right(self, direction: Direction):
        mapping = {Direction.N: Direction.E, Direction.E: Direction.S,
                   Direction.S: Direction.W, Direction.W: Direction.N}
        return mapping[direction]

    def run(self):
        max_steps = max(len(c.commands) for c in self.cars) if self.cars else 0
        collisions = []

        for step in range(max_steps):
            for car in self.cars:
                if car.stopped:
                    continue
                cmd = car.next_command()
                if not cmd:
                    continue

                new_pos, new_dir = self.calculate_new_position(car, cmd)

                if not self.field.is_within_bounds(new_pos):
                    continue

                # check collision with other cars
                for other_car in self.cars:
                    if other_car.name != car.name and not other_car.stopped and other_car.position == new_pos:
                        car.stopped = True
                        other_car.stopped = True
                        collisions.append({
                            "step": step + 1,
                            "cars": [car.name, other_car.name],
                            "position": (new_pos.x, new_pos.y)
                        })
                        break
                else:
                    car.position = new_pos
                    car.direction = new_dir

        return self.cars, collisions