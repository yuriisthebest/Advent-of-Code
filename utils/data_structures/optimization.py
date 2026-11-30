import numpy as np
from typing import Any, Callable


class OptimizationVariable:
    def __init__(self, name: str, lower_bound: float = 0, upperbound: float = None):
        self.name = name
        self.lower_bound = lower_bound
        self.upper_bound = upperbound

    def __repr__(self) -> str:
        return self.name


class IntegerOptimization:
    def __init__(self, strategy: str = "default"):
        self.strategy = strategy
        self.objective = None
        self.objective_type = None

    def minimize(self, objective: Callable):
        self.objective = objective
        self.objective_type = "minimize"

    def maximize(self, objective: Callable):
        self.objective = objective
        self.objective_type = "maximize"

    def add_constraint(self, check):
        # The check is something like "function with variables" == | > | < "target". Parse and process this
        pass

    def solve(self):
        pass


class Simplex:
    """
    Find a vector **x** \n
    that maximizes **c** ^T **x** \n
    subject to A **x** <= **b** \n
    and **x** >= 0
    """
    pass


if __name__ == "__main__":
    var1 = OptimizationVariable("var1")
    var2 = OptimizationVariable("var2")
    minimize = 4 * var1 + var2
    print(minimize)
