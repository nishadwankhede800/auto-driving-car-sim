# Auto Driving Car Simulation

## Features
- Multiple cars
- Step-by-step simulation
- Collision detection
- CLI interface
- Unit tested

## Run

pip install -e .
python -m simulation.cli

## Run tests

pytest

## Assumptions
- Grid is zero-indexed
- Cars stop permanently after collision
- Commands processed sequentially per step
- No diagonal movement

## Improvements
- Add visualization (GUI / web)
- Add obstacle support
- Add REST API
- Add persistence (save/load simulation)
- Smarter collision avoidance (AI)

## Future Ideas
- Integrate reinforcement learning
- Real-world map support