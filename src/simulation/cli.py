# src/simulation/cli.py
from simulation.models import Car, Field, Position, Direction
from simulation.engine import SimulationEngine
from simulation.utils import validate_direction, validate_commands, validate_position
from simulation.exceptions import DuplicateCarNameError

def run_cli():
    while True:
        print("Welcome to Auto Driving Car Simulation!")
        width, height = map(int, input(
            "Please enter the width and height of the simulation field in x y format:\n"
        ).split())
        field = Field(width, height)
        cars = []

        while True:
            print("\nPlease choose from the following options:")
            print("[1] Add a car to field")
            print("[2] Run simulation")

            choice = input()

            if choice == "1":
                name = input("Please enter the name of the car:\n")
                if any(c.name == name for c in cars):
                    print(f"Error: Car with name '{name}' already exists.")
                    continue

                x, y, d = input(f"Please enter initial position of car {name} in x y Direction format:\n").split()
                x, y = int(x), int(y)
                try:
                    validate_direction(d)
                except Exception as e:
                    print(e)
                    continue

                commands = input(f"Please enter the commands for car {name}:\n")
                try:
                    validate_commands(commands)
                except Exception as e:
                    print(e)
                    continue

                pos = Position(x, y)
                try:
                    validate_position(pos, field)
                except Exception as e:
                    print(e)
                    continue

                car = Car(name, pos, Direction[d], commands)
                cars.append(car)

                # Show current list
                print("\nYour current list of cars are:")
                for c in cars:
                    print(f"- {c.name}, ({c.position.x},{c.position.y}) {c.direction.value}, {c.commands}")

            elif choice == "2":
                if not cars:
                    print("No cars to simulate. Add at least one car.")
                    continue

                # Show current list before simulation
                print("\nYour current list of cars are:")
                for c in cars:
                    print(f"- {c.name}, ({c.position.x},{c.position.y}) {c.direction.value}, {c.commands}")

                engine = SimulationEngine(field, cars)
                cars, collisions = engine.run()

                print("\nAfter simulation, the result is:")
                if collisions:
                    for c in collisions:
                        print(f"- {c['cars'][0]} collides with {c['cars'][1]} at {c['position']} at step {c['step']}")
                else:
                    for car in cars:
                        print(f"- {car.name}, ({car.position.x},{car.position.y}) {car.direction.value}")

                print("\n[1] Start over\n[2] Exit")
                if input() == "2":
                    print("Thank you for running the simulation. Goodbye!")
                    return
                else:
                    break

if __name__ == "__main__":
    run_cli()