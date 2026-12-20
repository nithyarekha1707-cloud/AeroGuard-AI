
SELECT
    operational_zone,
    COUNT(*) AS total_events,
    ROUND(AVG(speed_kmh), 2) AS average_speed,
    ROUND(AVG(altitude_ft), 2) AS average_altitude,
    SUM(anomaly_flag) AS total_anomalies,
    ROUND(AVG(anomaly_flag) * 100, 2)
        AS anomaly_percentage
FROM {{ ref('stg_surveillance') }}
GROUP BY operational_zone
