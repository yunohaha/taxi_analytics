SELECT
    pickup_zone,
    dropoff_zone,
    count() AS completed_rides,
    round(avg(distance_km), 2) AS avg_distance_km,
    round(sum(price), 2) AS revenue
FROM taxi.rides
WHERE status = 'completed'
GROUP BY pickup_zone, dropoff_zone
ORDER BY completed_rides DESC, pickup_zone, dropoff_zone
LIMIT 10;
