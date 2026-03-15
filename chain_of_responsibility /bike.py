from base import DistanceCalculator
from point import Point


class DistanceByBikeCalculator(DistanceCalculator):

    def __init__(self, fallback: DistanceCalculator | None = None):
        self.fallback = fallback

    def get_distance(self, point1: Point, point2: Point) -> float:
        try:
            return self._exec(point1, point2)
        except Exception as e:
            if self.fallback is not None:
                return self.fallback.get_distance(point1, point2)

            raise RuntimeError(str(e))

    def _exec(self, point1: Point, point2: Point) -> float:
        # gọi API Google Maps với phương tiện bike
        return 11.0