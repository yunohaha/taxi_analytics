from dataclasses import dataclass
from datetime import date, datetime


@dataclass
class Driver:
    driver_id: str
    name: str
    city: str
    car_class: str
    rating: float
    car_model: str
    driving_experience_years: int
    registered_on: date
    is_active: bool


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
    rating: int | None
    started_at: datetime | None
    finished_at: datetime | None
    duration_minutes: float | None
    passenger_count: int
    payment_method: str
    surge_multiplier: float