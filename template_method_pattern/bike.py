from point import Point
from abstract import AbstractDistanceCalculator


class DistanceByBikeCalculator(AbstractDistanceCalculator):

    def _exec(self, point1: Point, point2: Point) -> float:
        # gọi Google Maps API với phương tiện bike
        return 11.0