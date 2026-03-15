from point import Point
from bike import DistanceByBikeCalculator
from bird_fly import DistanceByBirdFlyCalculator
from car import DistanceByCarCalculator


if __name__ == "__main__":
    p1 = Point(10, 10)
    p2 = Point(20, 20)

    car_calculator = DistanceByCarCalculator()
    bird_fly_calculator = DistanceByBirdFlyCalculator()
    bike_calculator = DistanceByBikeCalculator()

    print("Distance by Car:", car_calculator.get_distance(p1, p2))
    print("Distance by Bird Fly:", bird_fly_calculator.get_distance(p1, p2))
    print("Distance by Bike:", bike_calculator.get_distance(p1, p2))