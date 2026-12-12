SELECT
    count() AS orders_last_60_seconds,
    maxOrNull(requested_at) AS latest_order_utc
FROM taxi.rides
WHERE status = 'new'
  AND requested_at >= now() - INTERVAL 60 SECOND
  AND requested_at <= now64(3);