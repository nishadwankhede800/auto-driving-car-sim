# src/simulation/exceptions.py
class SimulationError(Exception):
    pass

class InvalidCommandError(SimulationError):
    pass

class InvalidPositionError(SimulationError):
    pass

class DuplicateCarNameError(SimulationError):
    pass