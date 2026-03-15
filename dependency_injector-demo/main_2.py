from implementation import BirdFlyDistanceCalculator
from controller import DistanceController

if __name__ == "__main__":
    calculator = BirdFlyDistanceCalculator()

    controller = DistanceController(calculator)

    result = controller.calculate(10, 10, 20, 20)

    print(result)