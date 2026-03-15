from container import Container
from controller import DistanceController


if __name__ == "__main__":
    container = Container()

    calculator = container.distance_calculator()

    print(calculator)
    
    controller = DistanceController(
        container.distance_calculator()
    )

    result = controller.calculate(10, 10, 20, 20)

    print(result)