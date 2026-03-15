from base import DistanceCalculator
from point import Point


class DistanceByBirdFlyCalculator(DistanceCalculator):

    def get_distance(self, point1: Point, point2: Point) -> float:
        return 10.0