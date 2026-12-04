DROP TABLE IF EXISTS baseline_readmission_features;

CREATE TABLE baseline_readmission_features AS
SELECT
    encounter_id,
    patient_nbr,

    -- Demographic features
    race,
    gender,
    age,

    -- Administrative features
    payer_code,
    medical_specialty,

    -- Diagnosis features
    diag_1_family,
    diag_2_family,
    diag_3_family,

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

    -- Medication features
    total_medications_used,
    medications_changed,

    -- Laboratory features
    glucose_test_available,
    a1c_test_available,
    abnormal_glucose,
    abnormal_a1c,

    -- Encounter features
    admission_type_id,
    discharge_disposition_id,
    admission_source_id,
    admission_type_code,
    discharge_home,
    emergency_admission,

    -- Missingness features
    weight_missing,
    payer_code_missing,
    medical_specialty_missing,
    race_missing,
    gender_missing,

    -- Dataset split
    dataset_split,

    -- Target
    target_readmission_30d

FROM gold_readmission_split;




SELECT COUNT(*) AS total_rows
FROM baseline_readmission_features;



SELECT
    dataset_split,
    COUNT(*) AS rows
FROM baseline_readmission_features
GROUP BY dataset_split
ORDER BY dataset_split;



SELECT *
FROM baseline_readmission_features
LIMIT 5;