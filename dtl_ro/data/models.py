from pydantic import BaseModel
from typing import Tuple

class Order(BaseModel):
    id: str
    pickup: Tuple[float, float]
    dropoff: Tuple[float, float]
    weight: float
    earliest: int
    latest: int
    service_time: int


class Vehicle(BaseModel):
    id: str
    capacity: float
    start: Tuple[float, float]
    end: Tuple[float, float]
