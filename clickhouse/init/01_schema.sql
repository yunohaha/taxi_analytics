CREATE DATABASE IF NOT EXISTS taxi;

CREATE TABLE IF NOT EXISTS taxi.drivers
(
    driver_id String,
    name String,
    city LowCardinality(String),
    car_class LowCardinality(String),
    rating Float64,
    car_model String,
    driving_experience_years UInt16,
    registered_on Date,
    is_active Bool
)
ENGINE = MergeTree
ORDER BY driver_id;

CREATE TABLE IF NOT EXISTS taxi.rides
(
    ride_id String,
    requested_at DateTime64(3, 'UTC'),
    driver_id String,
    city LowCardinality(String),
    pickup_zone LowCardinality(String),
    dropoff_zone LowCardinality(String),
    car_class LowCardinality(String),
    status LowCardinality(String),
    distance_km Float64,
    price Float64,
    rating Nullable(UInt8),
    started_at Nullable(DateTime64(3, 'UTC')),
    finished_at Nullable(DateTime64(3, 'UTC')),
    duration_minutes Nullable(Float64),
    passenger_count UInt8,
    payment_method LowCardinality(String),
    surge_multiplier Float64
)
ENGINE = MergeTree
PARTITION BY toYYYYMM(requested_at)
ORDER BY (requested_at, ride_id);