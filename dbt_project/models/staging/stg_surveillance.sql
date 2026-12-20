
SELECT *
FROM {{ ref('raw_surveillance') }}
WHERE event_id IS NOT NULL
AND aircraft_id IS NOT NULL
