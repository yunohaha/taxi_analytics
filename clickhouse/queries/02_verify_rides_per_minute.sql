WITH
    source_counts AS
    (
        SELECT
            toDateTime(toStartOfMinute(requested_at), 'UTC') AS minute_utc,
            uniqExact(toString(ride_id)) AS expected_count
        FROM taxi.rides
        GROUP BY minute_utc
    ),
    per_minute AS
    (
        SELECT
            minute_utc,
            sum(expected_count) AS source_count,
            sum(actual_count) AS aggregate_count
        FROM
        (
            SELECT minute_utc, expected_count, toUInt64(0) AS actual_count
            FROM source_counts
            UNION ALL
            SELECT minute_utc, toUInt64(0) AS expected_count, ride_count AS actual_count
            FROM taxi.rides_per_minute
        )
        GROUP BY minute_utc
    )
SELECT
    sum(source_count) AS orders_in_rides,
    sum(aggregate_count) AS orders_in_summary,
    countIf(source_count != aggregate_count) AS mismatched_minutes
FROM per_minute
FORMAT Vertical;
