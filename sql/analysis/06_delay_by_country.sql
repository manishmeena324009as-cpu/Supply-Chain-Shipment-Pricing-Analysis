-- Delivery delay analysis by country (top 10 with highest delay)
SELECT TOP 10
    country,
    COUNT(*) AS shipment_count,
    AVG(delivery_delay) AS avg_delay_days,
    SUM(CASE WHEN is_on_time = 1 THEN 1 ELSE 0 END) AS on_time_count,
    CAST(SUM(CASE WHEN is_on_time = 1 THEN 1 ELSE 0 END) * 100.0 / COUNT(*) AS DECIMAL(5,2)) AS on_time_percentage,
    AVG(freight_cost_usd) AS avg_cost
FROM shipments
GROUP BY country
HAVING COUNT(*) > 10
ORDER BY avg_delay_days DESC;