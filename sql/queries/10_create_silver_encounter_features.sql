DROP TABLE IF EXISTS silver_diabetes_data;

CREATE TABLE silver_diabetes_data AS
SELECT
    encounter_id,
    patient_nbr,

    -- Basic cleaned fields
    NULLIF(race, '?') AS race,
    NULLIF(gender, '?') AS gender,
    NULLIF(age, '?') AS age,
    NULLIF(weight, '?') AS weight,
    NULLIF(payer_code, '?') AS payer_code,
    NULLIF(medical_specialty, '?') AS medical_specialty,

    -- Diagnosis families
    CASE
        WHEN diag_1 IS NULL OR TRIM(diag_1) = '' OR TRIM(diag_1) = '?' THEN 'Missing'
        WHEN UPPER(TRIM(diag_1)) LIKE 'V%' THEN 'Supplementary'
        WHEN UPPER(TRIM(diag_1)) LIKE 'E%' THEN 'ExternalCause'
        WHEN TRIM(diag_1) !~ '^[0-9]+(\.[0-9]+)?$' THEN 'Other'
        WHEN CAST(TRIM(diag_1) AS NUMERIC) BETWEEN 1 AND 139 THEN 'Infectious'
        WHEN CAST(TRIM(diag_1) AS NUMERIC) BETWEEN 140 AND 239 THEN 'Neoplasm'
        WHEN CAST(TRIM(diag_1) AS NUMERIC) BETWEEN 240 AND 279 THEN 'Endocrine'
        WHEN CAST(TRIM(diag_1) AS NUMERIC) BETWEEN 280 AND 289 THEN 'Blood'
        WHEN CAST(TRIM(diag_1) AS NUMERIC) BETWEEN 290 AND 319 THEN 'Mental'
        WHEN CAST(TRIM(diag_1) AS NUMERIC) BETWEEN 320 AND 389 THEN 'Nervous'
        WHEN CAST(TRIM(diag_1) AS NUMERIC) BETWEEN 390 AND 459 THEN 'Circulatory'
        WHEN CAST(TRIM(diag_1) AS NUMERIC) BETWEEN 460 AND 519 THEN 'Respiratory'
        WHEN CAST(TRIM(diag_1) AS NUMERIC) BETWEEN 520 AND 579 THEN 'Digestive'
        WHEN CAST(TRIM(diag_1) AS NUMERIC) BETWEEN 580 AND 629 THEN 'Genitourinary'
        WHEN CAST(TRIM(diag_1) AS NUMERIC) BETWEEN 630 AND 679 THEN 'Pregnancy'
        WHEN CAST(TRIM(diag_1) AS NUMERIC) BETWEEN 680 AND 709 THEN 'Skin'
        WHEN CAST(TRIM(diag_1) AS NUMERIC) BETWEEN 710 AND 739 THEN 'Musculoskeletal'
        WHEN CAST(TRIM(diag_1) AS NUMERIC) BETWEEN 740 AND 759 THEN 'Congenital'
        WHEN CAST(TRIM(diag_1) AS NUMERIC) BETWEEN 760 AND 779 THEN 'Perinatal'
        WHEN CAST(TRIM(diag_1) AS NUMERIC) BETWEEN 780 AND 799 THEN 'Symptoms'
        WHEN CAST(TRIM(diag_1) AS NUMERIC) BETWEEN 800 AND 999 THEN 'Injury'
        ELSE 'Other'
    END AS diag_1_family,

    CASE
        WHEN diag_2 IS NULL OR TRIM(diag_2) = '' OR TRIM(diag_2) = '?' THEN 'Missing'
        WHEN UPPER(TRIM(diag_2)) LIKE 'V%' THEN 'Supplementary'
        WHEN UPPER(TRIM(diag_2)) LIKE 'E%' THEN 'ExternalCause'
        WHEN TRIM(diag_2) !~ '^[0-9]+(\.[0-9]+)?$' THEN 'Other'
        WHEN CAST(TRIM(diag_2) AS NUMERIC) BETWEEN 1 AND 139 THEN 'Infectious'
        WHEN CAST(TRIM(diag_2) AS NUMERIC) BETWEEN 140 AND 239 THEN 'Neoplasm'
        WHEN CAST(TRIM(diag_2) AS NUMERIC) BETWEEN 240 AND 279 THEN 'Endocrine'
        WHEN CAST(TRIM(diag_2) AS NUMERIC) BETWEEN 280 AND 289 THEN 'Blood'
        WHEN CAST(TRIM(diag_2) AS NUMERIC) BETWEEN 290 AND 319 THEN 'Mental'
        WHEN CAST(TRIM(diag_2) AS NUMERIC) BETWEEN 320 AND 389 THEN 'Nervous'
        WHEN CAST(TRIM(diag_2) AS NUMERIC) BETWEEN 390 AND 459 THEN 'Circulatory'
        WHEN CAST(TRIM(diag_2) AS NUMERIC) BETWEEN 460 AND 519 THEN 'Respiratory'
        WHEN CAST(TRIM(diag_2) AS NUMERIC) BETWEEN 520 AND 579 THEN 'Digestive'
        WHEN CAST(TRIM(diag_2) AS NUMERIC) BETWEEN 580 AND 629 THEN 'Genitourinary'
        WHEN CAST(TRIM(diag_2) AS NUMERIC) BETWEEN 630 AND 679 THEN 'Pregnancy'
        WHEN CAST(TRIM(diag_2) AS NUMERIC) BETWEEN 680 AND 709 THEN 'Skin'
        WHEN CAST(TRIM(diag_2) AS NUMERIC) BETWEEN 710 AND 739 THEN 'Musculoskeletal'
        WHEN CAST(TRIM(diag_2) AS NUMERIC) BETWEEN 740 AND 759 THEN 'Congenital'
        WHEN CAST(TRIM(diag_2) AS NUMERIC) BETWEEN 760 AND 779 THEN 'Perinatal'
        WHEN CAST(TRIM(diag_2) AS NUMERIC) BETWEEN 780 AND 799 THEN 'Symptoms'
        WHEN CAST(TRIM(diag_2) AS NUMERIC) BETWEEN 800 AND 999 THEN 'Injury'
        ELSE 'Other'
    END AS diag_2_family,

    CASE
        WHEN diag_3 IS NULL OR TRIM(diag_3) = '' OR TRIM(diag_3) = '?' THEN 'Missing'
        WHEN UPPER(TRIM(diag_3)) LIKE 'V%' THEN 'Supplementary'
        WHEN UPPER(TRIM(diag_3)) LIKE 'E%' THEN 'ExternalCause'
        WHEN TRIM(diag_3) !~ '^[0-9]+(\.[0-9]+)?$' THEN 'Other'
        WHEN CAST(TRIM(diag_3) AS NUMERIC) BETWEEN 1 AND 139 THEN 'Infectious'
        WHEN CAST(TRIM(diag_3) AS NUMERIC) BETWEEN 140 AND 239 THEN 'Neoplasm'
        WHEN CAST(TRIM(diag_3) AS NUMERIC) BETWEEN 240 AND 279 THEN 'Endocrine'
        WHEN CAST(TRIM(diag_3) AS NUMERIC) BETWEEN 280 AND 289 THEN 'Blood'
        WHEN CAST(TRIM(diag_3) AS NUMERIC) BETWEEN 290 AND 319 THEN 'Mental'
        WHEN CAST(TRIM(diag_3) AS NUMERIC) BETWEEN 320 AND 389 THEN 'Nervous'
        WHEN CAST(TRIM(diag_3) AS NUMERIC) BETWEEN 390 AND 459 THEN 'Circulatory'
        WHEN CAST(TRIM(diag_3) AS NUMERIC) BETWEEN 460 AND 519 THEN 'Respiratory'
        WHEN CAST(TRIM(diag_3) AS NUMERIC) BETWEEN 520 AND 579 THEN 'Digestive'
        WHEN CAST(TRIM(diag_3) AS NUMERIC) BETWEEN 580 AND 629 THEN 'Genitourinary'
        WHEN CAST(TRIM(diag_3) AS NUMERIC) BETWEEN 630 AND 679 THEN 'Pregnancy'
        WHEN CAST(TRIM(diag_3) AS NUMERIC) BETWEEN 680 AND 709 THEN 'Skin'
        WHEN CAST(TRIM(diag_3) AS NUMERIC) BETWEEN 710 AND 739 THEN 'Musculoskeletal'
        WHEN CAST(TRIM(diag_3) AS NUMERIC) BETWEEN 740 AND 759 THEN 'Congenital'
        WHEN CAST(TRIM(diag_3) AS NUMERIC) BETWEEN 760 AND 779 THEN 'Perinatal'
        WHEN CAST(TRIM(diag_3) AS NUMERIC) BETWEEN 780 AND 799 THEN 'Symptoms'
        WHEN CAST(TRIM(diag_3) AS NUMERIC) BETWEEN 800 AND 999 THEN 'Injury'
        ELSE 'Other'
    END AS diag_3_family,

    -- Healthcare utilization
    number_outpatient,
    number_emergency,
    number_inpatient,
    number_diagnoses,

    -- Care intensity
    time_in_hospital,
    num_lab_procedures,
    num_procedures,
    num_medications,

    -- Medication summary
    (
        CASE WHEN metformin NOT IN ('No', '?') THEN 1 ELSE 0 END +
        CASE WHEN repaglinide NOT IN ('No', '?') THEN 1 ELSE 0 END +
        CASE WHEN nateglinide NOT IN ('No', '?') THEN 1 ELSE 0 END +
        CASE WHEN chlorpropamide NOT IN ('No', '?') THEN 1 ELSE 0 END +
        CASE WHEN glimepiride NOT IN ('No', '?') THEN 1 ELSE 0 END +
        CASE WHEN glipizide NOT IN ('No', '?') THEN 1 ELSE 0 END +
        CASE WHEN glyburide NOT IN ('No', '?') THEN 1 ELSE 0 END +
        CASE WHEN pioglitazone NOT IN ('No', '?') THEN 1 ELSE 0 END +
        CASE WHEN rosiglitazone NOT IN ('No', '?') THEN 1 ELSE 0 END +
        CASE WHEN acarbose NOT IN ('No', '?') THEN 1 ELSE 0 END +
        CASE WHEN miglitol NOT IN ('No', '?') THEN 1 ELSE 0 END +
        CASE WHEN insulin NOT IN ('No', '?') THEN 1 ELSE 0 END
    ) AS total_medications_used,

    (
        CASE WHEN metformin IN ('Up', 'Down') THEN 1 ELSE 0 END +
        CASE WHEN repaglinide IN ('Up', 'Down') THEN 1 ELSE 0 END +
        CASE WHEN nateglinide IN ('Up', 'Down') THEN 1 ELSE 0 END +
        CASE WHEN chlorpropamide IN ('Up', 'Down') THEN 1 ELSE 0 END +
        CASE WHEN glimepiride IN ('Up', 'Down') THEN 1 ELSE 0 END +
        CASE WHEN glipizide IN ('Up', 'Down') THEN 1 ELSE 0 END +
        CASE WHEN glyburide IN ('Up', 'Down') THEN 1 ELSE 0 END +
        CASE WHEN pioglitazone IN ('Up', 'Down') THEN 1 ELSE 0 END +
        CASE WHEN rosiglitazone IN ('Up', 'Down') THEN 1 ELSE 0 END +
        CASE WHEN acarbose IN ('Up', 'Down') THEN 1 ELSE 0 END +
        CASE WHEN miglitol IN ('Up', 'Down') THEN 1 ELSE 0 END +
        CASE WHEN insulin IN ('Up', 'Down') THEN 1 ELSE 0 END
    ) AS medications_changed,

    -- Lab features
    CASE
        WHEN max_glu_serum IS NOT NULL
             AND TRIM(max_glu_serum) NOT IN ('?', 'None')
        THEN 1 ELSE 0
    END AS glucose_test_available,

    CASE
        WHEN A1Cresult IS NOT NULL
             AND TRIM(A1Cresult) NOT IN ('?', 'None')
        THEN 1 ELSE 0
    END AS a1c_test_available,

    CASE
        WHEN max_glu_serum IN ('>300', '>200')
        THEN 1 ELSE 0
    END AS abnormal_glucose,

    CASE
        WHEN A1Cresult IN ('>8', '7')
        THEN 1 ELSE 0
    END AS abnormal_a1c,

    -- Encounter information
    admission_type_id,
    discharge_disposition_id,
    admission_source_id,

    CASE
        WHEN admission_type_id = 1 THEN 'Emergency'
        WHEN admission_type_id = 2 THEN 'Urgent'
        WHEN admission_type_id = 3 THEN 'Elective'
        ELSE 'Other'
    END AS admission_type_code,

    CASE
        WHEN discharge_disposition_id = 1 THEN 1
        ELSE 0
    END AS discharge_home,

    CASE
        WHEN admission_type_id = 1 THEN 1
        ELSE 0
    END AS emergency_admission

FROM raw_diabetes_data;

SELECT
    encounter_id,
    admission_type_id,
    admission_type_code,
    discharge_disposition_id,
    discharge_home,
    emergency_admission
FROM silver_diabetes_data
LIMIT 10;