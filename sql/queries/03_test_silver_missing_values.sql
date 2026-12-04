SELECT
    encounter_id,
    patient_nbr,
    race,
    gender,
    age,
    NULLIF(weight, '?') AS weight,
    NULLIF(payer_code, '?') AS payer_code,
    NULLIF(medical_specialty, '?') AS medical_specialty
FROM raw_diabetes_data;