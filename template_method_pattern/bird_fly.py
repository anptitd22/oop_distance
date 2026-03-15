from point import Point
from abstract import AbstractDistanceCalculator


class DistanceByBirdFlyCalculator(AbstractDistanceCalculator):

    def _exec(self, point1: Point, point2: Point) -> float:
        # tính khoảng cách chim bay
        return 10.0