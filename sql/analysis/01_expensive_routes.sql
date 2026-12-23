-- Top 10 most expensive routes by average freight cost
SELECT TOP 10
    country AS origin_country,
    vendor AS carrier,
    shipment_mode,
    AVG(freight_cost_usd) AS avg_freight_cost,
    COUNT(*) AS shipment_count
FROM shipments
GROUP BY country, vendor, shipment_mode
ORDER BY avg_freight_cost DESC;