from base import DistanceCalculator
from point import Point


class DistanceByCarCalculator(DistanceCalculator):

    def get_distance(self, point1: Point, point2: Point) -> float:
        # giả lập tính khoảng cách đường bộ
        return 20.0