from point import Point

from bike import DistanceByBikeCalculator
from bird_fly import DistanceByBirdFlyCalculator
from car import DistanceByCarCalculator


if __name__ == "__main__":
    point1 = Point(1, 2)
    point2 = Point(3, 4)

    calculator = DistanceByCarCalculator(
        DistanceByBikeCalculator(
            DistanceByBirdFlyCalculator()
        )
    )

    distance = calculator.get_distance(point1, point2)

    print(distance)