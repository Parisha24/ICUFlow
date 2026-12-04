SELECT
    encounter_id,
    diag_1,

    CASE
        -- Missing diagnosis
        WHEN diag_1 IS NULL OR TRIM(diag_1) = ''
            THEN 'Missing'

        -- ICD-9 V codes
        WHEN UPPER(TRIM(diag_1)) LIKE 'V%'
            THEN 'Supplementary'

        -- ICD-9 E codes
        WHEN UPPER(TRIM(diag_1)) LIKE 'E%'
            THEN 'ExternalCause'

        -- Non-numeric / unexpected codes
        WHEN TRIM(diag_1) !~ '^[0-9]+(\.[0-9]+)?$'
            THEN 'Other'

        -- Numeric ICD-9 diagnosis ranges
        WHEN CAST(TRIM(diag_1) AS NUMERIC) BETWEEN 1 AND 139
            THEN 'Infectious'

        WHEN CAST(TRIM(diag_1) AS NUMERIC) BETWEEN 140 AND 239
            THEN 'Neoplasm'

        WHEN CAST(TRIM(diag_1) AS NUMERIC) BETWEEN 240 AND 279
            THEN 'Endocrine'

        WHEN CAST(TRIM(diag_1) AS NUMERIC) BETWEEN 280 AND 289
            THEN 'Blood'

        WHEN CAST(TRIM(diag_1) AS NUMERIC) BETWEEN 290 AND 319
            THEN 'Mental'

        WHEN CAST(TRIM(diag_1) AS NUMERIC) BETWEEN 320 AND 389
            THEN 'Nervous'

        WHEN CAST(TRIM(diag_1) AS NUMERIC) BETWEEN 390 AND 459
            THEN 'Circulatory'

        WHEN CAST(TRIM(diag_1) AS NUMERIC) BETWEEN 460 AND 519
            THEN 'Respiratory'

        WHEN CAST(TRIM(diag_1) AS NUMERIC) BETWEEN 520 AND 579
            THEN 'Digestive'

        WHEN CAST(TRIM(diag_1) AS NUMERIC) BETWEEN 580 AND 629
            THEN 'Genitourinary'

        WHEN CAST(TRIM(diag_1) AS NUMERIC) BETWEEN 630 AND 679
            THEN 'Pregnancy'

        WHEN CAST(TRIM(diag_1) AS NUMERIC) BETWEEN 680 AND 709
            THEN 'Skin'

        WHEN CAST(TRIM(diag_1) AS NUMERIC) BETWEEN 710 AND 739
            THEN 'Musculoskeletal'

        WHEN CAST(TRIM(diag_1) AS NUMERIC) BETWEEN 740 AND 759
            THEN 'Congenital'

        WHEN CAST(TRIM(diag_1) AS NUMERIC) BETWEEN 760 AND 779
            THEN 'Perinatal'

        WHEN CAST(TRIM(diag_1) AS NUMERIC) BETWEEN 780 AND 799
            THEN 'Symptoms'

        WHEN CAST(TRIM(diag_1) AS NUMERIC) BETWEEN 800 AND 999
            THEN 'Injury'

        ELSE 'Other'
    END AS diag_1_family

FROM raw_diabetes_data
LIMIT 20;