from implementation import BirdFlyDistanceCalculator
from dependency_injector import containers, providers


class Container(containers.DeclarativeContainer):

    distance_calculator = providers.Singleton(
        BirdFlyDistanceCalculator
    )