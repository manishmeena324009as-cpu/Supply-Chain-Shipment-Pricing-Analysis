-- Carrier performance analysis: cost + delivery time
SELECT 
    vendor AS carrier,
    COUNT(*) AS total_shipments,
    AVG(freight_cost_usd) AS avg_cost,
    AVG(delivery_delay) AS avg_delay_days,
    SUM(CASE WHEN is_on_time = 1 THEN 1 ELSE 0 END) AS on_time_count,
    CAST(SUM(CASE WHEN is_on_time = 1 THEN 1 ELSE 0 END) * 100.0 / COUNT(*) AS DECIMAL(5,2)) AS on_time_percentage,
    AVG(cost_per_kg) AS avg_cost_per_kg
FROM shipments
GROUP BY vendor
ORDER BY on_time_percentage DESC, avg_cost ASC;