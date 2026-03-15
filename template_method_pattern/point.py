from dataclasses import dataclass


@dataclass(frozen=True)
class Point:
    lat: float
    long: float

    def __post_init__(self):
        if not (self.lat and self.long):
            raise ValueError("Invalid Point coordinates")