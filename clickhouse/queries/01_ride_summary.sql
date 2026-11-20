SELECT
    city,
    car_class,
    count() AS total_orders,
    countIf(status = 'completed') AS completed_orders,
    countIf(status = 'cancelled') AS cancelled_orders,
    round(100.0 * countIf(status = 'cancelled') / count(), 1) AS cancellation_pct,
    round(
        sumIf(distance_km, status = 'completed')
        / nullIf(countIf(status = 'completed'), 0),
        2
    ) AS avg_completed_distance_km,
    round(sumIf(price, status = 'completed'), 2) AS revenue
FROM taxi.rides
GROUP BY city, car_class
ORDER BY total_orders DESC, city, car_class;