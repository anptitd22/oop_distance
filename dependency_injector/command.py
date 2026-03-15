from base import DistanceCalculator
from point import Point


class GetDistanceCommand:

    def __init__(self, calculator: DistanceCalculator):
        self.calculator = calculator

    def execute(self, point1: Point, point2: Point) -> float:
        return self.calculator.get_distance(point1, point2)