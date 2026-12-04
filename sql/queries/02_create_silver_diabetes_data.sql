DROP TABLE IF EXISTS silver_diabetes_data;
CREATE TABLE silver_diabetes_data AS
SELECT
    encounter_id,
    patient_nbr,
    NULLIF(race, '?') AS race,
    NULLIF(gender, '?') AS gender,
    NULLIF(age, '?') AS age
FROM raw_diabetes_data;

SELECT COUNT(*) 
FROM silver_diabetes_data;

SELECT *
FROM silver_diabetes_data
LIMIT 30;