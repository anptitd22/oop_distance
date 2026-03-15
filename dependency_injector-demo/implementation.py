from interface import DistanceCalculator
from point import Point


class BirdFlyDistanceCalculator(DistanceCalculator):

    def get_distance(self, point1: Point, point2: Point) -> float:
        # giả lập tính khoảng cách đường chim bay
        return 10.0