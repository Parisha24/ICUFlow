ALTER TABLE silver_diabetes_data
ADD COLUMN weight_missing INTEGER;

ALTER TABLE silver_diabetes_data
ADD COLUMN payer_code_missing INTEGER;

ALTER TABLE silver_diabetes_data
ADD COLUMN medical_specialty_missing INTEGER;

ALTER TABLE silver_diabetes_data
ADD COLUMN race_missing INTEGER;

ALTER TABLE silver_diabetes_data
ADD COLUMN gender_missing INTEGER;


UPDATE silver_diabetes_data
SET
    weight_missing =
        CASE
            WHEN weight IS NULL THEN 1
            ELSE 0
        END,

    payer_code_missing =
        CASE
            WHEN payer_code IS NULL THEN 1
            ELSE 0
        END,

    medical_specialty_missing =
        CASE
            WHEN medical_specialty IS NULL THEN 1
            ELSE 0
        END,

    race_missing =
        CASE
            WHEN race IS NULL THEN 1
            ELSE 0
        END,

    gender_missing =
        CASE
            WHEN gender IS NULL THEN 1
            ELSE 0
        END;

SELECT
    encounter_id,
    weight,
    weight_missing,
    payer_code,
    payer_code_missing,
    medical_specialty,
    medical_specialty_missing
FROM silver_diabetes_data
LIMIT 10;