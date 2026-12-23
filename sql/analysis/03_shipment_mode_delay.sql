-- Impact of shipment mode on delivery delay
SELECT 
    shipment_mode,
    COUNT(*) AS total_shipments,
    AVG(delivery_delay) AS avg_delay_days,
    MIN(delivery_delay) AS min_delay,
    MAX(delivery_delay) AS max_delay,
    SUM(CASE WHEN is_on_time = 1 THEN 1 ELSE 0 END) AS on_time_count,
    CAST(SUM(CASE WHEN is_on_time = 1 THEN 1 ELSE 0 END) * 100.0 / COUNT(*) AS DECIMAL(5,2)) AS on_time_percentage,
    AVG(freight_cost_usd) AS avg_cost
FROM shipments
GROUP BY shipment_mode
ORDER BY avg_delay_days ASC;