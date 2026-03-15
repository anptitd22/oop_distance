from abc import ABC, abstractmethod

from point import Point


class DistanceCalculator(ABC):

    @abstractmethod
    def get_distance(self, point1: Point, point2: Point) -> float:
        pass
