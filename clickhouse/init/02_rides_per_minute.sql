CREATE TABLE IF NOT EXISTS taxi.rides_per_minute_state
(
    minute_utc DateTime('UTC'),
    ride_count_state AggregateFunction(uniqExact, String)
)
ENGINE = AggregatingMergeTree
PARTITION BY toYYYYMM(minute_utc)
ORDER BY minute_utc;

CREATE MATERIALIZED VIEW IF NOT EXISTS taxi.rides_per_minute_mv
TO taxi.rides_per_minute_state
AS
SELECT
    toDateTime(toStartOfMinute(requested_at), 'UTC') AS minute_utc,
    uniqExactState(toString(ride_id)) AS ride_count_state
FROM taxi.rides
GROUP BY minute_utc;

INSERT INTO taxi.rides_per_minute_state (minute_utc, ride_count_state)
SELECT
    toDateTime(toStartOfMinute(requested_at), 'UTC') AS minute_utc,
    uniqExactState(toString(ride_id)) AS ride_count_state
FROM taxi.rides
GROUP BY minute_utc;

CREATE VIEW IF NOT EXISTS taxi.rides_per_minute AS
SELECT
    minute_utc,
    uniqExactMerge(ride_count_state) AS ride_count
FROM taxi.rides_per_minute_state
GROUP BY minute_utc;
