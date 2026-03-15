from base import DistanceCalculator
from point import Point


class DistanceByBirdFlyCalculator(DistanceCalculator):

    def get_distance(self, point1: Point, point2: Point) -> float:
        # giả lập tính khoảng cách bay
        return 10.0