from point import Point
from interface import DistanceCalculator


class DistanceController:

    def __init__(self, calculator: DistanceCalculator):
        self.calculator = calculator

    def calculate(self, lat1, long1, lat2, long2):

        p1 = Point(lat1, long1)
        p2 = Point(lat2, long2)

        return self.calculator.get_distance(p1, p2)