from dataclasses import astuple, fields
from datetime import UTC, date, datetime, timedelta, timezone
from random import Random
from time import sleep
from uuid import uuid4

import clickhouse_connect
from clickhouse_connect.driver.client import Client

from .config import get_settings
from .models import Driver, Ride


CITY = "Владивосток"
VLADIVOSTOK_TZ = timezone(timedelta(hours=10))


def demand_weight(requested_at: datetime) -> int:
    hour = requested_at.astimezone(VLADIVOSTOK_TZ).hour
    if 7 <= hour < 10 or 17 <= hour < 20:
        return 5
    if hour < 6:
        return 1
    return 2
DRIVERS = (
    Driver("drv-001", "Анна", CITY, "economy", 4.8, "Toyota Aqua", 6, date(2024, 5, 12), True),
    Driver("drv-002", "Илья", CITY, "economy", 4.7, "Honda Fit", 4, date(2025, 2, 4), True),
    Driver("drv-003", "Мария", CITY, "comfort", 4.9, "Toyota Corolla", 8, date(2023, 9, 7), True),
    Driver("drv-004", "Денис", CITY, "comfort", 4.8, "Toyota Camry", 10, date(2023, 6, 18), True),
)
ROUTES = (
    ("Центр", "Вторая Речка", 8.0),
    ("Центр", "Чуркин", 6.0),
    ("Первая Речка", "Центр", 4.0),
    ("Снеговая Падь", "Центр", 11.0),
    ("Чуркин", "ДВФУ", 16.0),
)


def generate_rides(
    count: int,
    seed: int,
    now: datetime,
    *,
    live: bool = False,
    anomaly_probability: float = 0.0,
    anomaly_strength: float = 1.0,
) -> list[Ride]:
    rng = Random(seed)
    rides = []
    historical_times = []
    weights = []
    if not live:
        historical_times = [
            now - timedelta(minutes=offset) for offset in range(120, 1560)
        ]
        weights = [demand_weight(timestamp) for timestamp in historical_times]

    for _ in range(count):
        driver = rng.choice(DRIVERS)
        pickup, dropoff, base_distance = rng.choice(ROUTES)
        if rng.random() < 0.5:
            pickup, dropoff = dropoff, pickup

        requested_at = now
        status = "new"
        if not live:
            requested_at = rng.choices(historical_times, weights=weights, k=1)[0]
        distance = round(base_distance * rng.uniform(0.9, 1.15), 2)
        if not live:
            status = "cancelled" if rng.random() < 0.08 else "completed"
        started_at = None
        finished_at = None
        duration = None
        rating = None
        price = 0.0
        surge_multiplier = 1.0

        if status == "completed":
            duration = round(5 + distance * rng.uniform(1.8, 3.0), 1)
            started_at = requested_at + timedelta(minutes=rng.randint(2, 10))
            finished_at = started_at + timedelta(minutes=duration)
            base_price, per_km = (150, 30) if driver.car_class == "economy" else (230, 40)
            if rng.random() < anomaly_probability:
                surge_multiplier = max(1.0, anomaly_strength)
            price = round((base_price + distance * per_km) * surge_multiplier, 2)
            rating = rng.choices([3, 4, 5, None], weights=[2, 18, 70, 10])[0]

        rides.append(
            Ride(
                ride_id=str(uuid4()),
                requested_at=requested_at,
                driver_id=driver.driver_id,
                city=driver.city,
                pickup_zone=pickup,
                dropoff_zone=dropoff,
                car_class=driver.car_class,
                status=status,
                distance_km=distance,
                price=price,
                rating=rating,
                started_at=started_at,
                finished_at=finished_at,
                duration_minutes=duration,
                passenger_count=rng.randint(1, 4),
                payment_method=rng.choice(("card", "cash")),
                surge_multiplier=surge_multiplier,
            )
        )

    return rides


def run_batch(*, live: bool = False) -> None:
    settings = get_settings()
    config = settings.clickhouse
    generator = settings.generator
    if live and generator.interval_seconds == 0:
        raise ValueError("Для режима --live задайте GENERATOR_INTERVAL_SECONDS больше 0.")

    client = clickhouse_connect.get_client(
        host=config.host,
        port=config.port,
        username=config.user,
        password=config.password,
        database=config.database,
    )

    try:
        existing_ids = {row[0] for row in client.query("SELECT driver_id FROM drivers").result_rows}
        new_drivers = [driver for driver in DRIVERS if driver.driver_id not in existing_ids]
        if new_drivers:
            client.insert(
                "drivers",
                [astuple(driver) for driver in new_drivers],
                column_names=[field.name for field in fields(Driver)],
            )

        if not live or not client.query("SELECT 1 FROM rides LIMIT 1").result_rows:
            history = generate_rides(
                generator.batch_size,
                generator.seed,
                datetime.now(UTC),
                anomaly_probability=generator.anomaly_probability,
                anomaly_strength=generator.anomaly_strength,
            )
            insert_rides(client, history)
            print(
                f"Добавлено водителей: {len(new_drivers)}. Записано поездок: {len(history)}.",
                flush=True,
            )

        if live:
            live_rng = Random(generator.seed)
            print("Живая генерация запущена. Для остановки нажмите Ctrl+C.", flush=True)
            while True:
                rides = generate_rides(1, live_rng.getrandbits(64), datetime.now(UTC), live=True)
                insert_rides(client, rides)
                print(f"Добавлен заказ: {rides[0].requested_at.isoformat()}", flush=True)
                sleep(generator.interval_seconds)
    finally:
        client.close()


def insert_rides(client: Client, rides: list[Ride]) -> None:
    client.insert(
        "rides",
        [astuple(ride) for ride in rides],
        column_names=[field.name for field in fields(Ride)],
    )
