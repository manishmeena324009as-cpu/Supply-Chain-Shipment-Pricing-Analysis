-- Monthly cost trend analysis
SELECT 
    delivery_year_month,
    COUNT(*) AS shipment_count,
    AVG(freight_cost_usd) AS avg_freight_cost,
    SUM(freight_cost_usd) AS total_freight_cost,
    AVG(delivery_delay) AS avg_delay
FROM shipments
WHERE delivery_year_month IS NOT NULL
GROUP BY delivery_year_month
ORDER BY delivery_year_month;