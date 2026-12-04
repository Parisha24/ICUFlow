DROP TABLE IF EXISTS gold_readmission_split;

CREATE TABLE gold_readmission_split AS
WITH patient_list AS (
    SELECT DISTINCT
        patient_nbr
    FROM gold_readmission_cohort
),

numbered_patients AS (
    SELECT
        patient_nbr,
        NTILE(100) OVER (
            ORDER BY MD5(patient_nbr::TEXT)
        ) AS patient_bucket
    FROM patient_list
)

SELECT
    g.*,

    CASE
        WHEN p.patient_bucket <= 70
            THEN 'train'

        WHEN p.patient_bucket <= 85
            THEN 'validation'

        ELSE 'test'
    END AS dataset_split

FROM gold_readmission_cohort g

JOIN numbered_patients p
    ON g.patient_nbr = p.patient_nbr;


SELECT
    dataset_split,
    COUNT(*) AS encounter_count,
    COUNT(DISTINCT patient_nbr) AS patient_count
FROM gold_readmission_split
GROUP BY dataset_split
ORDER BY dataset_split;



SELECT
    patient_nbr,
    COUNT(DISTINCT dataset_split) AS split_count
FROM gold_readmission_split
GROUP BY patient_nbr
HAVING COUNT(DISTINCT dataset_split) > 1;



SELECT
    dataset_split,
    target_readmission_30d,
    COUNT(*) AS encounters
FROM gold_readmission_split
GROUP BY
    dataset_split,
    target_readmission_30d
ORDER BY
    dataset_split,
    target_readmission_30d;