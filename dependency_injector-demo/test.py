from unittest.mock import Mock
from controller import DistanceController

if __name__ == "__main__":
    mock_calculator = Mock()
    mock_calculator.get_distance.return_value = 150

    controller = DistanceController(mock_calculator)

    result = controller.calculate(10,10,20,20)

    assert result == 150