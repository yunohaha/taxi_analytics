
from dataclasses import dataclass
from datetime import datetime

@dataclass
class Driver:
    driver_id: str
    name: str
    city: str
    car_class: str
    rating: float

@dataclass
class Ride:
    ride_id: str
    requested_at: datetime
    driver_id: str
    city: str
    pickup_zone: str
    dropoff_zone: str
    car_class: str
    status: str
    distance_km: float
    price: float
    rating: int