SELECT
    encounter_id,
    patient_nbr,
    NULLIF(race, '?') AS race,
    NULLIF(gender, '?') AS gender,
    NULLIF(age, '?') AS age
FROM raw_diabetes_data
LIMIT 30;