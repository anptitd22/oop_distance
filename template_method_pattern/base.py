from abc import ABC, abstractmethod


class DistanceCalculator(ABC):

    @abstractmethod
    def get_distance(self, point1, point2) -> float:
        pass