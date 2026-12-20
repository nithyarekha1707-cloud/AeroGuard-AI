
SELECT *
FROM {{ ref('raw_engine') }}
WHERE engine_id IS NOT NULL
AND cycle IS NOT NULL
