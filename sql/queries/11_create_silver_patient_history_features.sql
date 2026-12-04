ALTER TABLE silver_diabetes_data
ADD COLUMN patient_encounter_count INTEGER;

ALTER TABLE silver_diabetes_data
ADD COLUMN patient_inpatient_history INTEGER;

ALTER TABLE silver_diabetes_data
ADD COLUMN patient_emergency_history INTEGER;

ALTER TABLE silver_diabetes_data
ADD COLUMN patient_outpatient_history INTEGER;


UPDATE silver_diabetes_data s
SET
    patient_encounter_count = h.patient_encounter_count,
    patient_inpatient_history = h.patient_inpatient_history,
    patient_emergency_history = h.patient_emergency_history,
    patient_outpatient_history = h.patient_outpatient_history
FROM (
    SELECT
        patient_nbr,
        COUNT(*) AS patient_encounter_count,
        SUM(COALESCE(number_inpatient, 0)) AS patient_inpatient_history,
        SUM(COALESCE(number_emergency, 0)) AS patient_emergency_history,
        SUM(COALESCE(number_outpatient, 0)) AS patient_outpatient_history
    FROM silver_diabetes_data
    GROUP BY patient_nbr
) h
WHERE s.patient_nbr = h.patient_nbr;

SELECT
    patient_nbr,
    patient_encounter_count,
    patient_inpatient_history,
    patient_emergency_history,
    patient_outpatient_history
FROM silver_diabetes_data
LIMIT 10;