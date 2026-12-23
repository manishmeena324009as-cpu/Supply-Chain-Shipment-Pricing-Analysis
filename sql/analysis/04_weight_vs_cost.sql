-- Relationship between weight and freight cost (grouped by weight ranges)
WITH weight_groups AS (
    SELECT 
        CASE 
            WHEN weight_kilograms < 100 THEN '0-100 kg'
            WHEN weight_kilograms < 500 THEN '100-500 kg'
            WHEN weight_kilograms < 1000 THEN '500-1000 kg'
            WHEN weight_kilograms < 5000 THEN '1000-5000 kg'
            ELSE '5000+ kg'
        END AS weight_range,
        freight_cost_usd,
        cost_per_kg
    FROM shipments
)
SELECT 
    weight_range,
    COUNT(*) AS shipment_count,
    AVG(freight_cost_usd) AS avg_freight_cost,
    AVG(cost_per_kg) AS avg_cost_per_kg
FROM weight_groups
GROUP BY weight_range
ORDER BY 
    CASE weight_range
        WHEN '0-100 kg' THEN 1
        WHEN '100-500 kg' THEN 2
        WHEN '500-1000 kg' THEN 3
        WHEN '1000-5000 kg' THEN 4
        WHEN '5000+ kg' THEN 5
        ELSE 99
    END;