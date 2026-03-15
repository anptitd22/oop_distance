from abstract import AbstractDistanceCalculator
from point import Point


class DistanceByCarCalculator(AbstractDistanceCalculator):

    def _exec(self, point1: Point, point2: Point) -> float:
        # gọi Google Maps API với phương tiện car
        return 12.0