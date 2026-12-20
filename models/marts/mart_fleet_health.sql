
SELECT
    engine_id,
    COUNT(*) AS total_records,
    MAX(cycle) AS maximum_cycle,
    ROUND(AVG(sensor_2), 2) AS avg_sensor_2,
    ROUND(AVG(sensor_3), 2) AS avg_sensor_3,
    ROUND(AVG(sensor_4), 2) AS avg_sensor_4
FROM {{ ref('stg_engine') }}
GROUP BY engine_id
