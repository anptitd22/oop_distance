from base import DistanceCalculator
from point import Point


class DistanceByBikeCalculator(DistanceCalculator):

    def get_distance(self, point1: Point, point2: Point) -> float:
        # giả lập tính khoảng cách đi xe đạp
        return 15.0