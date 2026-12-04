-- 1. Total rows
SELECT COUNT(*) AS total_rows
FROM silver_diabetes_data;


-- 2. Unique patients
SELECT COUNT(DISTINCT patient_nbr) AS unique_patients
FROM silver_diabetes_data;


-- 3. Check for duplicate encounters
SELECT
    encounter_id,
    COUNT(*) AS duplicate_count
FROM silver_diabetes_data
GROUP BY encounter_id
HAVING COUNT(*) > 1
ORDER BY duplicate_count DESC;


-- 4. Check important NULL values
SELECT
    COUNT(*) FILTER (WHERE patient_nbr IS NULL) AS missing_patient_nbr,
    COUNT(*) FILTER (WHERE encounter_id IS NULL) AS missing_encounter_id,
    COUNT(*) FILTER (WHERE gender IS NULL) AS missing_gender,
    COUNT(*) FILTER (WHERE race IS NULL) AS missing_race
FROM silver_diabetes_data;


-- 5. Check utilization values
SELECT
    MIN(number_inpatient) AS min_inpatient,
    MAX(number_inpatient) AS max_inpatient,
    MIN(number_emergency) AS min_emergency,
    MAX(number_emergency) AS max_emergency,
    MIN(number_outpatient) AS min_outpatient,
    MAX(number_outpatient) AS max_outpatient
FROM silver_diabetes_data;


-- 6. Check missingness features
SELECT
    SUM(weight_missing) AS weight_missing_count,
    SUM(payer_code_missing) AS payer_missing_count,
    SUM(medical_specialty_missing) AS specialty_missing_count
FROM silver_diabetes_data;


-- 7. Check medication features
SELECT
    MIN(total_medications_used) AS min_medications,
    MAX(total_medications_used) AS max_medications,
    MIN(medications_changed) AS min_medications_changed,
    MAX(medications_changed) AS max_medications_changed
FROM silver_diabetes_data;