from bird_fly import BirdFlyDistanceCalculator
from command import GetDistanceCommand
from point import Point

if __name__ == '__main__':

    p1 = Point(10, 10)
    p2 = Point(20, 20)

    calculator = BirdFlyDistanceCalculator()

    command = GetDistanceCommand(calculator)

    distance = command.execute(p1, p2)

    print(distance)