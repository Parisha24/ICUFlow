DROP TABLE IF EXISTS gold_readmission_cohort;

CREATE TABLE gold_readmission_cohort AS
SELECT
    s.*,

    CASE
        WHEN r.readmitted = '<30' THEN 1
        ELSE 0
    END AS target_readmission_30d

FROM silver_diabetes_data s
JOIN raw_diabetes_data r
    ON s.encounter_id = r.encounter_id
WHERE
    r.readmitted IN ('<30', '>30', 'NO');


SELECT COUNT(*) AS total_rows
FROM gold_readmission_cohort;


SELECT
    target_readmission_30d,
    COUNT(*) AS encounters
FROM gold_readmission_cohort
GROUP BY target_readmission_30d
ORDER BY target_readmission_30d;


SELECT
    encounter_id,
    COUNT(*) AS duplicate_count
FROM gold_readmission_cohort
GROUP BY encounter_id
HAVING COUNT(*) > 1;


SELECT DISTINCT target_readmission_30d
FROM gold_readmission_cohort
ORDER BY target_readmission_30d;


SELECT column_name
FROM information_schema.columns
WHERE table_name = 'gold_readmission_cohort'
ORDER BY ordinal_position;